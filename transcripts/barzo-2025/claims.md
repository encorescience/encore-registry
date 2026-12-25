# barzo-2025 · claims · run 48306687867

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls -la paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
ls -la paper/; ls tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.100390.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.100390.txt",
 "offset": 543,
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and both supplementary files are present, and the paper links no code. Next I'll look at the example claims format and the dataset listing.

**Agent calls Bash**

```bash
head -150 claims/fouke-2025.yaml; echo ----; cat papers/datasets/barzo-2025.yaml; ls targets 2>/dev/null | head -3; grep -rl "001281" --include=*.yaml . 2>/dev/null | grep -v claims | head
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
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/001281.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'));
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '001281' in json.dumps(x)[:300]: print(json.dumps(x,indent=1)[:3000])
"; grep -n "kind\|allowed\|KEYS\|keys" tools/claims_check.py | head -40
```

```
# Whether each paper DANDI:001281 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 001281
date: '2026-12-09'
papers:
- doi: 10.7554/elife.100390
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names DANDI:001281 and no other dataset.
```

**Agent calls Bash**

```bash
grep -n "001281" -A8 targets/description_papers.yaml | head -30; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
s=json.dumps(d)
i=s.find('001281'); print(s[max(0,i-200):i+1500])
E
sed -n 1,80p tools/claims_check.py
```

```
230:  "001281":
231-    - doi: 10.7554/elife.100390
232-      title: "Electrophysiology and morphology of human cortical supragranular pyramidal cells in a wide age range"
233-      note: The dandiset is named with the paper's exact title, and its contributors are the paper's authors.
234-  "001282":
235-    - doi: 10.1101/2023.10.24.563768
236-      title: "DREDge: robust motion correction for high-density extracellular recordings across species"
237-      note: The description says Fig. 4 and Supplementary Fig. 5 of this paper analyze these recordings.
238-  "001285":
: "Closed-loop modulation of remote hippocampal representations with neurofeedback", "relation": "IsReferencedBy", "resource_type": "Preprint", "preprint": true}], "catalystneuro": []}, {"dandiset": "001281", "name": "Electrophysiology and Morphology of Human Cortical Supragranular Pyramidal Cells in a Wide Age Range", "published_version": "0.251110.1752", "asset_count": 457, "size_gb": 12.06, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Homo sapiens - Human"], "approaches": ["electrophysiological approach"], "papers": [{"doi": "10.7554/elife.100390", "title": "Electrophysiology and morphology of human cortical supragranular pyramidal cells in a wide age range", "relation": "IsDescribedBy", "resource_type": null, "preprint": false, "source": "description"}], "catalystneuro": []}, {"dandiset": "001282", "name": "Neuropixels 1.0-NHP insertion datasets", "published_version": "0.260916.2113", "asset_count": 2, "size_gb": 59.0, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Macaca mulatta - Rhesus monkey"], "approaches": ["electrophysiological approach"], "papers": [{"doi": "10.1101/2023.10.24.563768", "title": "DREDge: robust motion correction for high-density extracellular recordings across species", "relation": "IsDescribedBy", "resource_type": null, "preprint": true, "source": "description"}], "catalystneuro": []}, {"dandiset": "001284", "name": "NG-CANCAN R
[... 80 more lines not kept]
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
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print(json.dumps({k:v for k,v in s['properties'].items() if k not in ('claims','dataset','paper')},indent=1)[:2000])"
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
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t claims | head -3; head -30 claims/$(ls -t claims | head -1); grep -l "runner \"GitHub Actions\"\|GitHub Actions" claims/*.yaml | head -2
```

```
zhuang-2025.yaml
zhu-2022.yaml
zynudheen-2026.yaml
# Claims for Zhuang, Lemak, Sridhar & Nelson (2025), Brain 149:238-251, on dandiset 001177.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-10-28,
# protocol pilot-12 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive were read. Claim fig1fg-delay-discounting
# was added by the check of 2026-10-28.
#
# Text read: the version of record (open access, CC BY), full text as served by Europe PMC
# (PMC12597312), with its one supplement, awaf312_supplementary_data.pdf (Figures S1 to S8 and
# legends, Supplementary Materials and methods, and Table 1, "Experimental analysis and
# statistics"). Figure panels of the main paper were not available as images; values in the main
# figure legends were read from the text. The pie-chart percentages of Figures S5D and S8A-B were
# read from the supplement PDF (pages 7 and 10), as the text holds only the legends.
#
# Code read. The paper links (1) UCSF-Nelson-Lab/ICD-Cognitive-Analysis, tag ICD, commit 5528e22
# (Zenodo doi:10.5281/zenodo.10703139, record 10703140): Python scripts that count task events per
# block of the delay discounting task (delay_discounting_task.py, phase2.py, phase3.py) and
# Summary_Cognitive.m, which averages each mouse's sessions within a condition, fits
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rhi "standard error of the mean\|SD/sqrt\|SEM computed\|s\.d\. as\|SD as the tolerance\|tolerance.*SEM\|spread of cells" claims/*.yaml | head -15
```

```
criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of
  criterion: Tolerances are the SEMs of Supplementary Table 5, the uncertainty of each weekly mean.
#   rounded up to two decimals). Means of scores are printed with their SD, the spread of cells,
    shown. The SEM is the regression's standard error. The tolerance is the paper's SEM. The
    the tolerance is the paper's SEM. The ratio uses the first-ramp slope under the same reading.
    the tolerance, and the SD and SEM over mice are both reported. Reproduced when the four means
# Tolerances. A mean printed with an SEM over mice or trials takes that SEM. A mean whose SEM is
    awake and then under KX. Expected value and its tolerance (SEM of differences) from Data S1
    Tolerances are the paper's SEM. VBN units come from DANDI:000713 (reference 29).
  criterion: All tolerances are 10%; the printed SDs are the spread of cells, not an uncertainty
    2.25 Hz), since the printed SDs are the spread of cells, not an uncertainty of the means, and
# Tolerances. The paper's SEM where it gives one; otherwise 10% of the reported value.
#   spread of preparations, not the uncertainty of the mean, so tolerances on means are the SEM
  - Open. Tolerances on means are the SEM from the printed SD and n, narrower than the stated spread the protocol names; the header gives the reason, and the values were checked against SD and n for every claim.
  criterion: Tolerances are the paper's SEMs. MUA aligned to all selected syllable onsets of a
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/b && cat > $TMPDIR/b/exp.py <<'E'
G=["infant","early childhood","late childhood","adolescence","young adulthood","middle adulthood","late adulthood"]
T={
"RMP":("resting Vm","mV",[-60.64,-65.44,-65.17,-67.86,-68.69,-65.14,-67.05]),
"RIN":("input resistance","MOhm",[257.25,75.27,74.61,64.79,70.45,90.14,81.14]),
"TAU":("tau","ms",[23.88,8.49,9.73,8.99,8.76,8.53,10.39]),
"SAG":("sag ratio",None,[0.079,0.075,0.082,0.086,0.09,0.092,0.12]),
"RHEO":("rheobase","pA",[104.51,218.1,252.8,306.22,262.9,219.07,207.71]),
"HW":("AP half-width","ms",[1.68,0.84,0.88,0.78,0.76,0.62,0.74]),
"UP":("AP up-stroke","mV/ms",[247.43,413.68,434.75,424.69,418.49,419.15,379.22]),
"AMP":("AP amplitude","mV",[74.62,90,88.82,86.31,88.81,87.28,82.02]),
"FI":("F-I slope","Hz/pA",[0.142,0.152,0.144,0.139,0.127,0.176,0.165]),
"LAT":("first AP latency","ms",[161.26,121.36,115.29,136.69,132.42,140.61,106.39]),
"ADA":("adaptation",None,[0.103,0.061,0.068,0.105,0.119,0.114,0.124]),
"MTOT":("total dendritic length","mm",[6.74,8.5,6.62,9.27,6.76,8.7,8.96]),
"MAP":("apical dendritic length","mm",[3.77,4.57,3.78,5.24,3.88,4.52,4.64]),
"MBA":("basal dendritic length","mm",[2.97,3.93,2.84,4.04,2.88,4.18,4.31]),
"MNO":("total number of nodes",None,[37.42,40.88,35.36,48.36,32.11,47.33,48.38]),
"MHO":("maximal horizontal extension","um",[403.33,455.24,417.2,472.2,448.3,393.7,420.93]),
"MVE":("maximal vertical extension","um",[498.12,521.21,463.83,529.58,447.41,488.02,490.45]),
"MAT":("apical terminal segment length","um",[182.42,204.83,162.47,189.59,199.68,151.23,174.62]),
"MBT":("basal terminal segment length","um",[142.54,142.69,138.7,150.32,155.29,131.6,148.96]),
"N1":("cells in Table 1",None,[72,28,45,54,89,56,113]),
"N2":("cells in Table 2",None,[51,21,25,45,63,43,83]),
"NP":("patients (Figure 1B)",None,[6,7,7,12,22,22,33]),
"NC":("cells (Figure 1B)",None,[74,33,51,63,92,66,120]),
}
def block(k,tab):
    q,u,vs=T[k]; out=[]
    for g,v in zip(G,vs):
        out.append(f"  - quantity: {q}, {g}, mean ({tab})" if not k.startswith("N") else f"  - quantity: {q}, {g}")
        out.append(f"    value: {v}")
        out.append(f"    tolerance: {round(abs(v)*0.1,4):g}")
        if u: out.append(f"    unit: {u}")
    return "\n".join(out)
import sys,re
src=open(sys.argv[1]).read()
def rep(m):
    k,tab=m.group(1),m.group(2)
    return block(k,tab)
src=re.sub(r"^  @@(\w+)\|([^@]*)@@$",rep,src,flags=re.M)
open(sys.argv[2],"w").write(src)
E
echo ok
```

```
ok
```

**Agent calls Write**

```json
{
 "file_path": "tmp_barzo_template.yaml",
 "content": "# Claims for Barzo, Szocs, Tamas et al. (2025), eLife 13:RP100390, \"Electrophysiology and\n# morphology of human cortical supragranular pyramidal cells in a wide age range\", on dandiset\n# 001281.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or\n# files; only its title and description on the archive were read (title as the paper's, 457 NWB\n# assets, human, electrophysiological approach).\n#\n# Text read: the version of record (open access), full text as served by Europe PMC (PMC11952751,\n# JATS), with the Results, figure and figure-supplement legends, Tables 1 to 4, the Materials and\n# methods, and both supplementary files (Supplementary file 1, patients' age, sex, brain region,\n# hemisphere and surgical procedure, 109 rows; Supplementary file 2, spine counts of the six\n# spine-analysed cells). No PDF was available, so no figure panel was seen; values are from the\n# text and tables. In Supplementary file 2 two cells are garbled by spreadsheet date parsing (SD of\n# branched spines in late adulthood, SD of stubby spines in infant) and are not used.\n#\n# Code read. The paper links no code. The Methods say features were measured with Fitmaster (HEKA)\n# and custom MATLAB scripts, morphology with NeuroExplorer and Origin 9, and statistics with\n# custom R scripts (R 4.1.2, mgcv 1.8.38); none of these scripts is published. Every method below is\n# therefore from the Methods, Table 4 (definitions of the features) and the legends.\n#\n# Data the paper used. Neurosurgically resected human neocortex (frontal, temporal, parietal,\n# occipital) from 109 patients aged 1 month to 85 years (64 female, 45 male; tumor removal,\n# ventriculoperitoneal shunt for hydrocephalus, other). 320 um acute slices; somatic whole-cell\n# current clamp of layer 2/3 pyramidal cells at about 36 C, biocytin filled. Stimulus, 800 ms\n# current steps from -100 pA in 20 pA increments. 498 cells in all (Figure 1B); 457 recordings from\n# 99 patients with series resistance up to 63.77 MOhm used for the subthreshold features (Table 1);\n# 331 cells with series resistance up to 30 MOhm used for the action potential and firing features\n# (Table 2) and the UMAP. Soma distance from the L1 border is known for 36% of cells. 63 cells were\n# reconstructed in 3D (Table 3); spines were labelled on 6 of them (3 infant cells of one 83-day-old\n# patient, 3 late adulthood cells of 3 patients). Age groups (Results, first paragraph) are by\n# patient age: infant <1 y, early childhood 1-6 y, late childhood 7-12 y, adolescence 13-19 y,\n# young adulthood 20-39 y, middle adulthood 40-59 y, late adulthood >=60 y. Whether the dandiset\n# holds the morphology, the spine labels, the series resistance and the soma depths is the author's\n# to find; the Data availability statement says the source data are in DANDI 001281.\n#\n# Methods fixed by the paper, used by the criteria below.\n# M1 Unit of analysis. Cells, pooled across patients (n=457 and n=331 cells in the tests).\n# M2 Group comparisons. Kruskal-Wallis across the seven age groups, post-hoc Dunn test (Statistics;\n#    Figure 2 to 5 legends). Significance at p<0.05 (Statistics).\n# M3 Pairwise comparisons. Two-sample t-test or Mann-Whitney test as the text or legend names it;\n#    where a legend allows both, the Statistics section chooses by the Lilliefors normality test.\n# M4 Cell sets. Subthreshold features on the 457 recordings (Methods, In vitro recordings; Table 1).\n#    Rheobase, AP half-width, up-stroke and amplitude only on cells with series resistance <=30\n#    MOhm, n=331 (same paragraph); Table 2 and Figure 3F use the same 331 cells for all features.\n# M5 Feature definitions, Table 4. Resting Vm, measured right after break-in at zero current,\n#    compensated for any holding current. Input resistance, from the mean of all hyperpolarizing\n#    steps. Tau, from the mean of all hyperpolarizing steps, measured between 0 and 63%. Sag ratio,\n#    maximal deflection against steady state on the -100 pA step. Rheobase, the smallest step that\n#    elicits a spike. AP half-width, width at half amplitude. AP up-stroke, mean over all APs of the\n#    maximal dV/dt between onset and peak. AP amplitude, mean over all APs, threshold to peak. F-I\n#    slope, slope of a line fitted to firing frequency against current. First AP latency, step onset\n#    to first AP on the rheobase step. Adaptation, average adaptation of the interspike interval\n#    between consecutive APs.\n# M6 Spines (Histology and reconstruction). Density in spines per um on each dendritic segment\n#    between two bifurcations; the percentage of a type is its share of all spines on that branch;\n#    only fully visible spines classified; Mann-Whitney test across segments of the two groups.\n#\n# Open details and the readings named for them. A criterion that cites one of these is judged\n# under every reading listed; the outcome rests on an assumption where the readings disagree.\n# O1 Resting Vm when the dandiset holds no break-in value. (a) a resting potential the dandiset\n#    stores per cell; (b) the pre-step baseline of the step sweeps, corrected for holding current by\n#    subtracting holding current times input resistance.\n# O2 Input resistance. (a) steady-state deflection over current for each hyperpolarizing step\n#    (-100 to -20 pA), averaged; (b) the slope of the voltage-current line over those steps. The\n#    steady-state window is not given; the last 100 ms of the step is used as a standard choice.\n# O3 Tau. (a) the time from step onset to 63% of the steady-state deflection, per step, averaged\n#    (the \"0-63%\" wording); (b) a single exponential fitted to the onset of each step, averaged.\n# O4 Sag ratio. Table 1 values (about 0.08 to 0.12) rule out peak over steady state taken\n#    literally. (a) (peak deflection - steady-state deflection) / peak deflection; (b) (peak -\n#    steady state) / steady-state deflection; (c) peak membrane potential / steady-state membrane\n#    potential - 1, in mV.\n# O5 AP detection and threshold. Not given. (a) onset where dV/dt first exceeds 20 mV/ms; (b) 10\n#    mV/ms. Spike counting by crossing of 0 mV is used as a standard choice.\n# O6 AP half-width set. (a) mean over all APs of the cell, as Table 4 states for up-stroke and\n#    amplitude; (b) the first AP of the rheobase step.\n# O7 F-I slope steps. (a) all steps from rheobase up; (b) all depolarizing steps, counting zero\n#    rates below rheobase. Frequency is APs per 800 ms step.\n# O8 Adaptation. (a) the mean over consecutive ISI pairs of (ISI(n+1) - ISI(n)) / (ISI(n+1) +\n#    ISI(n)), averaged over all sweeps with at least three APs (as Table 4 states for \"ISI mean\");\n#    (b) the same on the highest step only.\n# O9 Dunn p-values. Not said whether adjusted. (a) unadjusted; (b) Bonferroni over the 21 pairs.\n# O10 Series resistance. If the dandiset does not hold it, the 331-cell set cannot be formed; the\n#    author records this and reports the features on all cells with APs as a variant.\n#\n# Tolerances. Means in Tables 1 to 3 and counts take 10% of the reported value: the printed SDs are\n# the spread of cells, not an uncertainty of the means, and no SEM is given. Other tolerances carry\n# their reason in the claim. The Table 1 infant sag ratio is printed 0.079+-0.87; the SD is\n# probably a misprint and is not used.\nschema_version: 2\npaper: doi:10.7554/elife.100390\nclaims:\n- id: fig1b-cohort\n  statement: Data were collected from 109 patients aged 1 month to 85 years and 498 layer 2/3\n    pyramidal cells, split into seven age groups with 6, 7, 7, 12, 22, 22 and 33 patients and 74,\n    33, 51, 63, 92, 66 and 120 cells from infant to late adulthood.\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 1; Figure 1B legend\n  quote: Data were collected from 109 patients aged 1 m to 85 y ( Figure 1B and C ) from 498 human\n    cortical layer 2/3 (L2/3) pyramidal cells ... Number of patients involved in age groups, (n=6,\n    7, 7, 12, 22, 22, 33 from infant to late adulthood, respectively). Dots show the number of\n    human layer 2/3 pyramidal cells in our dataset regarding the defined age groups (n=74, 33, 51,\n    63, 92, 66, 120 from infant to late adulthood, respectively)\n  expected:\n  - quantity: patients\n    value: 109\n    tolerance: 10.9\n  - quantity: cells\n    value: 498\n    tolerance: 49.8\n  @@NP|@@\n  @@NC|@@\n  criterion: Patients and cells are counted in the dandiset and assigned to the age groups of the\n    Results, paragraph 1, by patient age. The paper's 498 cells include cells not used in any\n    analysis (the 457 recordings of claim table1-sample-sizes are the largest analysed set), so\n    a dandiset holding only the analysed recordings may fall short of 498; the author reports\n    the counts and says which set the dandiset holds. Reproduced when all values are within\n    tolerance.\n- id: fig1s1-patient-metadata\n  statement: Of the 109 patients 64 were female and 45 male; tissue came from frontal (42),\n    temporal (35), parietal (22) and occipital (10) regions; children mostly had shunt surgery\n    for hydrocephalus and adults mostly tumor removal.\n  source: Materials and methods, Slice preparation; Figure 1—figure supplement 1; Supplementary\n    file 1\n  quote: (n=64 female n=45 male) ... tissue blocks were removed from parietal (n=22), temporal\n    (n=35), frontal (n=42), and occipital (n=10) regions\n  expected:\n  - quantity: female patients\n    value: 64\n    tolerance: 6.4\n  - quantity: male patients\n    value: 45\n    tolerance: 4.5\n  - quantity: frontal\n    value: 42\n    tolerance: 4.2\n  - quantity: temporal\n    value: 35\n    tolerance: 3.5\n  - quantity: parietal\n    value: 22\n    tolerance: 2.2\n  - quantity: occipital\n    value: 10\n    tolerance: 1\n  criterion: Counts per patient from the dandiset's subject metadata, compared with the Methods\n    and with Supplementary file 1. The paper is not consistent on regions: Figure 1—figure\n    supplement 1D sums to 19 parietal and 13 occipital, and Supplementary file 1 has mixed\n    regions (temporo-occipital, parieto-occipital, fronto-temporal). Readings for the region\n    counts are (a) the Methods numbers above; (b) the Figure 1—figure supplement 1D numbers.\n    Reproduced when sex counts are within tolerance and the region counts match under one\n    reading.\n- id: fig1e-soma-depth\n  statement: For the 36% of cells whose soma was recovered, the soma lay 129.69 +- 130.77 um from\n    the L1 border.\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 1; Figure 1E\n  quote: 36% of the cells recovered their soma, with a distance of 129.69±130.77 μm from the L1\n    border\n  expected:\n  - quantity: fraction of cells with recovered soma\n    value: 36\n    tolerance: 3.6\n    unit: percent\n  - quantity: mean soma distance from the L1 border\n    value: 129.69\n    tolerance: 12.97\n    unit: um\n  criterion: The denominator of the 36% is not given. Readings are (a) the 498 cells of Figure 1B;\n    (b) the 457 analysed recordings. Reproduced when both values are within tolerance under one\n    reading.\n- id: table1-sample-sizes\n  statement: Subthreshold features were measured in 457 cells from 99 patients (Table 1 group\n    sizes 72, 28, 45, 54, 89, 56, 113), and the action potential and firing features in 331 cells\n    with series resistance up to 30 MOhm (Table 2 group sizes 51, 21, 25, 45, 63, 43, 83).\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Materials and methods, In vitro electrophysiological recordings; Tables 1 and 2\n  quote: sag ratio in 457 cortical pyramidal cells from 99 patients ... For the analysis of the\n    electrophysiological recordings n=457 recordings with a series resistance (Rs) of\n    24.93±11.18 MΩ (max: 63.77 MΩ) were used ... cells with Rs >30 MΩ were excluded. This reduced\n    the data set to n=331 cells with Rs 19.42±6.2 MΩ\n  expected:\n  - quantity: cells with subthreshold features\n    value: 457\n    tolerance: 45.7\n  - quantity: patients with subthreshold features\n    value: 99\n    tolerance: 9.9\n  - quantity: cells with series resistance <=30 MOhm\n    value: 331\n    tolerance: 33.1\n  - quantity: mean series resistance, 457 cells\n    value: 24.93\n    tolerance: 2.49\n    unit: MOhm\n  @@N1|@@\n  @@N2|@@\n  criterion: Cells and patients counted in the dandiset, grouped by age as in the Results,\n    paragraph 1, and filtered by series resistance as in M4. Reproduced when all values are\n    within tolerance; if series resistance is not in the dandiset (O10), the Table 2 counts and\n    the 331 are recorded as untestable and the rest judged.\n- id: fig2-subthreshold-kruskal\n  statement: Resting membrane potential, input resistance, tau and sag ratio each differ across\n    the seven age groups, the infant group differing most from the others.\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Figure 2A-D\n  quote: We found that the subthreshold features from samples of infant significantly different\n    from those from other age groups ( Figure 2A, B, C and D ; resting membrane potential:\n    p=3.53 × 10 –8 , input resistance: p=1.29 × 10 –16 , tau: p=1.31 × 10 –15 , sag ratio: p=5.2 ×\n    10 –4 , Kruskal-Wallis test)\n  statistics:\n  - about: resting membrane potential\n    test: Kruskal-Wallis\n    p: 3.53e-8\n    n: 457 cells in seven age groups\n  - about: input resistance\n    test: Kruskal-Wallis\n    p: 1.29e-16\n    n: 457 cells in seven age groups\n  - about: tau\n    test: Kruskal-Wallis\n    p: 1.31e-15\n    n: 457 cells in seven age groups\n  - about: sag ratio\n    test: Kruskal-Wallis\n    p: 5.2e-4\n    n: 457 cells in seven age groups\n  data: dataset\n  criterion: Features per M5 under readings O1 to O4, on the 457 recordings (M4), one value per\n    cell (M1); Kruskal-Wallis across the seven groups (M2). Reproduced when all four tests give\n    p<0.05; partially reproduced when two or three do. The p-values are reported against the\n    paper's.\n- id: fig2a-resting-vm-infant\n  statement: The resting membrane potential is more positive in the first year of life than in\n    the other age groups (Table 1 means from -60.64 mV in infants to -68.69 mV in young\n    adulthood).\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Figure 2A; Table 1\n  quote: The resting membrane potential was significantly more positive in the first year of life\n    than in the other age groups.\n  expected:\n  @@RMP|Table 1@@\n  depends_on:\n  - fig2-subthreshold-kruskal\n  criterion: Resting Vm per M5 and O1, 457 recordings. Post-hoc Dunn test (M2) of infant against\n    each other group, under O9 (a) and (b). Reproduced when the infant mean is the least negative\n    of the seven and infant differs from all six other groups at p<0.05 under one reading;\n    partially reproduced when the infant mean is the least negative and infant differs from\n    three to five groups. The Table 1 means are reported with their tolerances.\n- id: resting-vm-shift-before-40\n  statement: Before adulthood the resting membrane potential shifts negative across the groups,\n    from about -60 to -68 mV over the first part of life (under 40 years).\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Discussion, Lifespan changes in electrophysiological properties, paragraph 1\n  quote: We found a progressive shift of the resting membrane potential from –60 to –68 mV in the\n    first part of the lifespan (<40 y)\n  expected:\n  - quantity: resting Vm, infant, mean (Table 1)\n    value: -60.64\n    tolerance: 6.06\n    unit: mV\n  - quantity: resting Vm, young adulthood, mean (Table 1)\n    value: -68.69\n    tolerance: 6.87\n    unit: mV\n  depends_on:\n  - fig2a-resting-vm-infant\n  criterion: Group means of resting Vm (M5, O1) for the five groups under 40 years. The paper\n    reports no trend test, and its own means are not strictly monotone (early childhood -65.44,\n    late childhood -65.17). Reproduced when the infant mean is the least negative and the young\n    adulthood mean the most negative of the five, with both values within tolerance.\n- id: fig2b-input-resistance\n  statement: Input resistance decreases with age, with the largest reduction after the first year\n    (Table 1 means 257.25 MOhm in infants against 64.79 to 90.14 MOhm in the other groups).\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Figure 2B; Table 1\n  quote: A significant decrease in input resistance ( Table 1 ) was observed with the largest\n    reduction after the first year of age (p=1.88 × 10 –6 , Kruskal–Wallis test with post-hoc Dunn\n    test)\n  statistics:\n  - about: input resistance, infant against early childhood (the pair is not named; read from\n      \"after the first year\")\n    test: Kruskal-Wallis test with post-hoc Dunn test\n    p: 1.88e-6\n    n: 457 cells\n  expected:\n  @@RIN|Table 1@@\n  depends_on:\n  - fig2-subthreshold-kruskal\n  criterion: Input resistance per M5 and O2 on the 457 recordings. The pair behind p=1.88e-6 is not\n    named; readings are (a) infant against early childhood, the step \"after the first year\"; (b)\n    infant against all older cells pooled. Dunn p under O9 (a) and (b). Reproduced when the infant\n    mean is the highest, the drop from infant to early childhood is the largest between adjacent\n    groups' means, and the Dunn test of infant against early childhood gives p<0.05.\n- id: fig2c-tau\n  statement: The membrane time constant is lower in all older groups than in infants (23.88 ms),\n    and is conserved after infancy (8.49 to 10.39 ms).\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Figure 2C; Table 1\n  quote: The membrane time constant also decreased significantly in the older groups compared to\n    the infant group, after infancy we found more conserved mean values of membrane time constant\n    into older age\n  expected:\n  @@TAU|Table 1@@\n  depends_on:\n  - fig2-subthreshold-kruskal\n  criterion: Tau per M5 and O3 on the 457 recordings. Dunn test (M2) of infant against each other\n    group under O9 (a) and (b). Reproduced when the infant mean is the highest and infant differs\n    from all six groups at p<0.05 under one reading; partially reproduced for three to five.\n    \"Conserved\" is judged on the means, which must be within tolerance of Table 1.\n- id: fig2d-sag-ratio\n  statement: The sag ratio is significantly higher in late adulthood (0.12) than in the early\n    stages of life.\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Figure 2D; Table 1\n  quote: The ratio of the maximal deflection and the steady-state membrane potential during a\n    negative current step (sag ratio) is significantly higher in late adulthood than in the early\n    stages of life\n  expected:\n  @@SAG|Table 1@@\n  depends_on:\n  - fig2-subthreshold-kruskal\n  criterion: Sag ratio per M5 on the -100 pA step under each reading of O4. \"Early stages of life\"\n    is read as (a) infant; (b) infant and early childhood; (c) the three groups under 13 years.\n    Dunn test (M2) of late adulthood against each group of the reading, under O9 (a) and (b).\n    Reproduced when, under one combination of readings, late adulthood has the highest mean and\n    differs at p<0.05 from every group of the reading.\n- id: sag-increase-with-age\n  statement: The sag ratio increases consistently with age and peaks in late adulthood.\n  source: Discussion, Lifespan changes in electrophysiological properties, paragraph 3; Table 1\n  quote: When we assessed the voltage sag ratio with age we found a consistent increase that\n    peaked in late adulthood.\n  depends_on:\n  - fig2d-sag-ratio\n  criterion: Group means of sag ratio (O4 readings). The paper reports no trend test; in Table 1\n    the means rise in order from early childhood (0.075) to late adulthood (0.12), with infant\n    (0.079) above early childhood. Reproduced when late adulthood has the highest mean and the six\n    group means from early childhood to late adulthood rise in order, with at most one adjacent\n    inversion (a tolerance chosen here, since the paper states no measure of consistency).\n- id: aging-rin-tau-increase\n  statement: After 40 years the earlier trends reverse, input resistance and time constant\n    increasing in the older groups.\n  source: Discussion, Lifespan changes in electrophysiological properties, paragraph 1; Table 1\n  quote: However, in our human samples at later ages (>40 y) that we associate with the aging\n    brain, the previous trends of changes in intrinsic characteristics are reversed. Input\n    resistance and time constant increase\n  depends_on:\n  - fig2b-input-resistance\n  - fig2c-tau\n  criterion: Group means of input resistance (O2) and tau (O3). No test is reported. In Table 1\n    input resistance is higher in middle (90.14) and late adulthood (81.14) than in young\n    adulthood (70.45); tau is higher in late adulthood (10.39) than in young adulthood (8.76) but\n    not in middle adulthood (8.53). Reproduced when both older groups' input resistance means and\n    the late adulthood tau mean exceed the young adulthood means.\n- id: figs2-2-infant-first-year\n  statement: Within the infant group, resting potential, input resistance and tau change over the\n    first year, cells from the first and second half of the year differing; this is the source of\n    the high variance of the infant group.\n  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,\n    paragraph 2; Figure 2—figure supplement 2 legend\n  quote: Note that the high variance of the infant group data (e.g. resting membrane potential,\n    input resistance, tau) are due to the dynamic change over the 0–1 y period\n  depends_on:\n  - fig2-subthreshold-kruskal\n  criterion: Infant cells split at 0.5 years of patient age (the legend's first and second half of\n    the first year). Two-sample t-test for resting Vm, input resistance and tau, Mann-Whitney test\n    for sag ratio (legend, panels A-D); Mann-Whitney for rheobase, half-width, up-stroke and\n    amplitude (panels E-H); M3 for F-I slope, latency and adaptation (panels I-K, no test named).\n    Feature readings O1 to O8. The legend shows which panels are significant only as asterisks,\n    which were not seen, and no direction is stated. Reproduced when resting Vm, input resistance\n    and tau each differ at p<0.05; partially reproduced when one or two do. Directions and the\n    other eight features are reported. Supplementary file 1 puts four infant patients in the\n    first half and two in the second.\n- id: fig3-suprathreshold-kruskal\n  statement: Rheobase, AP half-width, AP up-stroke velocity and AP amplitude each differ across the\n    age groups, the infant group differing most.\n  source: Results, Suprathreshold properties across age-groups, paragraph 1; Figure 3A-D\n  quote: We found that the infant group differs most from the other age groups in several of the\n    suprathreshold properties ( Figure 3 ), but other trends are also apparent (rheobase current:\n    p=8.71 × 10 –12 , AP half-width: p=9.57 × 10 –25 , AP up-stroke velocity: p=1.63 × 10 –12 , AP\n    amplitude: p=2.24 × 10 –11 , Kruskal-Wallis test)\n  statistics:\n  - about: rheobase\n    test: Kruskal-Wallis\n    p: 8.71e-12\n    n: 331 cells in seven age groups\n  - about: AP half-width\n    test: Kruskal-Wallis\n    p: 9.57e-25\n    n: 331 cells in seven age groups\n  - about: AP up-stroke velocity\n    test: Kruskal-Wallis\n    p: 1.63e-12\n    n: 331 cells in seven age groups\n  - about: AP amplitude\n    test: Kruskal-Wallis\n    p: 2.24e-11\n    n: 331 cells in seven age groups\n  criterion: Features per M5 under O5 and O6 on the 331 cells of M4 (O10 if series resistance is\n    missing). Kruskal-Wallis across the seven groups (M2). Reproduced when all four give p<0.05;\n    partially reproduced when two or three do.\n- id: fig3a-rheobase\n  statement: Rheobase is lowest in infants, rises to a maximum in adolescence (about three times\n    the infant value) and then declines to a significantly lower level in late adulthood (about\n    1.5 times lower).\n  source: Results, Suprathreshold properties across age-groups, paragraph 1; Figure 3A; Table 2;\n    Discussion, Lifespan changes in electrophysiological properties, paragraph 2\n  quote: the average rheobase current, the minimum current that can trigger an action potential,\n    is significantly lower in the early ages of life than in data collected from adolescence stage\n    ( Table 2 ) (infant vs. adolescence p=4.15 × 10 –13 , Kruskal–Wallis test with post-hoc Dunn\n    test). Further on the age scale, we found that rheobase current was increased with age\n    reaching a maximum value at the adolescent age and then declining to a significantly lower\n    level (adolescent vs. late adulthood, p=5.23 × 10 –4 , Kruskal–Wallis test with post-hoc Dunn\n    test, Figure 3A )\n  statistics:\n  - about: infant against adolescence\n    test: Kruskal-Wallis test with post-hoc Dunn test\n    p: 4.15e-13\n    n: 331 cells\n  - about: adolescence against late adulthood\n    test: Kruskal-Wallis test with post-hoc Dunn test\n    p: 5.23e-4\n    n: 331 cells\n  expected:\n  @@RHEO|Table 2@@\n  - quantity: rheobase ratio, adolescence over infant (Discussion, \"three times higher\")\n    value: 3\n    tolerance: 0.3\n  - quantity: rheobase ratio, adolescence over late adulthood (Discussion, \"1.5 times higher\")\n    value: 1.5\n    tolerance: 0.15\n  depends_on:\n  - fig3-suprathreshold-kruskal\n  criterion: Rheobase per M5 (20 pA steps) on the 331 cells, spike detection per O5. Dunn tests\n    (M2) of infant against adolescence and adolescence against late adulthood, under O9 (a) and\n    (b). Reproduced when adolescence has the highest mean, infant the lowest, and both Dunn tests\n    give p<0.05 under one reading. The Table 2 means and the two ratios are reported against\n    their tolerances.\n- id: fig3b-ap-half-width\n  statement: AP half-width declines across the age groups (1.68 ms in infants to 0.62 to 0.88 ms\n    later), with significant differences between childhood and adulthood.\n  source: Results, Suprathreshold properties across age-groups, paragraph 1; Figure 3B; Table 2\n  quote: The AP half-width averages among a declining trend through the groups of age ( Table 2 )\n    varied considerably across age groups forming significant differences between childhood and\n    adulthood ages ( Figure 3B )\n  expected:\n  @@HW|Table 2@@\n  depends_on:\n  - fig3-suprathreshold-kruskal\n  criterion: Half-width per M5 under O5 and O6 on the 331 cells. Dunn tests (M2) under O9 (a) and\n    (b). \"Childhood\" is read as (a) early and late childhood; (b) those and infant. Reproduced\n    when the infant mean is the highest and at least one pair of a childhood group (reading) and\n    an adulthood group (young, middle or late) differs at p<0.05. Each pair is reported.\n- id: fig3c-ap-upstroke\n  statement: AP up-stroke velocity is significantly slower in infants (247.43 mV/ms) than in every\n    other age group.\n  source: Results, Suprathreshold properties across age-groups, paragraph 1; Figure 3C; Table 2\n  quote: Action potential up-stroke velocities were significantly slower in the infant APs than in\n    all the other ages ( Table 2 ; Figure 3C )\n  expected:\n  @@UP|Table 2@@\n  depends_on:\n  - fig3-suprathreshold-kruskal\n  criterion: Up-stroke per M5 (mean over all APs) and O5 on the 331 cells. Dunn test of infant\n    against each other group under O9 (a) and (b). Reproduced when the infant mean is the lowest\n    and infant differs from all six groups at p<0.05 under one reading; partially reproduced for\n    three to five.\n- id: fig3d-ap-amplitude\n  statement: AP amplitude is significantly lower in infants than in the other age groups, and\n    decreases significantly with age within adulthood.\n  source: Results, Suprathreshold properties across age-groups, paragraph 1; Figure 3D; Table 2\n  quote: in the first year of life, the amplitude of APs were significantly lower than in other age\n    groups. In adulthood, a significant decrease with age was observed ( Figure 3D )\n  expected:\n  @@AMP|Table 2@@\n  depends_on:\n  - fig3-suprathreshold-kruskal\n  criterion: Amplitude per M5 (threshold to peak, mean over all APs) under O5 on the 331 cells.\n    Dunn tests (M2) under O9 (a) and (b). Part 1, infant has the lowest mean and differs from all\n    six groups at p<0.05. Part 2, the adulthood decrease, read as (a) young against late\n    adulthood; (b) middle against late adulthood; (c) young against middle adulthood, the older\n    group lower and p<0.05. Reproduced when part 1 holds and part 2 holds under one reading;\n    partially reproduced when one part holds.\n- id: fig3f-umap-infant-separate\n  statement: On a UMAP projection of eight electrophysiological features of 331 cells, the infant\n    cells are markedly separated from the older age groups.\n  source: Results, Suprathreshold properties across age-groups, paragraph 1; Figure 3F; Figure\n    3—figure supplement 2A\n  quote: Electrophysiological differences markedly separated the infant group from the older age\n    groups shown on UMAP projection ( Figure 3F , Figure 3—figure supplement 2 )\n  depends_on:\n  - fig2-subthreshold-kruskal\n  - fig3-suprathreshold-kruskal\n  criterion: UMAP of the eight features of the Figure 3F legend (resting Vm, input resistance, tau,\n    sag ratio, rheobase, AP half-width, up-stroke, amplitude) for the 331 cells. Open, the\n    feature scaling and the UMAP settings; readings are (a) z-scored features with the umap-learn\n    defaults (15 neighbours, min_dist 0.1); (b) the same on unscaled features; five seeds each.\n    The paper gives no measure of separation. Judged by eye from the plot, supported by the share\n    of each infant cell's 15 nearest neighbours in the embedding that are infant cells, against\n    the infant share of all cells (a description chosen here). Reproduced when infant cells\n    occupy a region where cells of other groups are rare, under one reading and most seeds. The\n    32-feature UMAP (Figure 3F top) is a variant.\n- id: fig4b-fi-slope-no-difference\n  statement: The slope of the firing frequency against current curve shows no significant\n    difference across the age groups.\n  source: Results, Suprathreshold properties across age-groups, paragraph 2; Figure 4B; Table 2\n  quote: The slope of the firing frequency versus the current curve (f-I slope) showed no\n    significant difference across the age groups (p=0.055, Kruskal-Wallis test)\n  statistics:\n  - test: Kruskal-Wallis\n    p: 0.055\n    n: 331 cells in seven age groups\n  expected:\n  @@FI|Table 2@@\n  criterion: A claim of absence, judged on the paper's test. F-I slope per M5 under O7 on the 331\n    cells; Kruskal-Wallis across the seven groups. Reproduced when p>=0.05, not reproduced when\n    p<0.05; the p-value and the group means are reported either way. Readings O7 (a) and (b) are\n    both shown; the main result is O7 (a).\n- id: fig4c-first-ap-latency\n  statement: The latency of the first AP on the rheobase step is significantly longer in infants\n    than in the other groups, most of all against the oldest group.\n  source: Results, Suprathreshold properties across age-groups, paragraph 2; Figure 4C; Table 2\n  quote: in the first year of life the latency of the first spike is significantly higher than all\n    the other groups of age (p=7.67 × 10 –4 , Kruskal-Wallis test), which is the most prominent\n    with the oldest age group (p=8.41 × 10 –6 , Kruskal–Wallis test with post-hoc Dunn test)\n  statistics:\n  - about: across the seven groups\n    test: Kruskal-Wallis\n    p: 7.67e-4\n    n: 331 cells\n  - about: infant against late adulthood\n    test: Kruskal-Wallis test with post-hoc Dunn test\n    p: 8.41e-6\n    n: 331 cells\n  expected:\n  @@LAT|Table 2@@\n  criterion: Latency per M5 (step onset to first AP on the rheobase step, O5) on the 331 cells.\n    Kruskal-Wallis across groups and Dunn tests (M2) under O9 (a) and (b). Reproduced when the\n    Kruskal-Wallis p<0.05, the infant mean is the highest, and infant against late adulthood\n    gives p<0.05 with the smallest p of the infant pairs. Infant against each other group is\n    reported; \"significantly higher than all the other groups\" holds in full when all six give\n    p<0.05.\n- id: fig4d-adaptation\n  statement: Spike frequency adaptation differs between the groups younger and older than 13\n    years, with the lowest adaptation in early childhood.\n  source: Results, Suprathreshold properties across age-groups, paragraph 2; Figure 4D; Table 2\n  quote: The adaptation of the AP frequency response to the same current injection stimulus also\n    showed differences (p=0.032, Kruskal-Wallis test) between the younger and the groups older\n    than 13 y patients, we found the lowest adaptation values in early childhood\n  statistics:\n  - test: Kruskal-Wallis\n    p: 0.032\n    n: 331 cells in seven age groups\n  expected:\n  @@ADA|Table 2@@\n  criterion: Adaptation per M5 under O8 on the 331 cells; Kruskal-Wallis across the seven groups\n    (M2). Reproduced when p<0.05 and early childhood has the lowest mean. The younger against\n    older difference is read as (a) at least one Dunn pair (O9) between a group under 13 years and\n    a group of 13 years or more at p<0.05, the older group higher; (b) the three younger groups'\n    means all below the four older groups' means, as in Table 2. Reported under both.\n- id: depth-control\n  statement: Electrophysiological features do not differ overall between cells whose soma lies\n    more or less than 200 um from the L1 border, with a few exceptions within age groups (input\n    resistance and up-stroke in middle adulthood, AP amplitude and adaptation in adolescence).\n  source: Results, Suprathreshold properties across age-groups, paragraph 3; Figure 4—figure\n    supplements 2 to 4\n  quote: We did not find any overall differences related to distance of the soma from the L1\n    border within the age groups with a few exceptions. For example, the values of input\n    resistance (p=0.02, Mann-Whitney test) and AP up-stroke velocity (p=0.04, Mann-Whitney test)\n    differ significantly in the middle adulthood group. We found a significant difference in AP\n    amplitude (p=0.02, Mann-Whitney test) and adaptation (p=0.009, Mann-Whitney test) in the\n    adolescence age group\n  statistics:\n  - about: input resistance, middle adulthood\n    test: Mann-Whitney\n    p: 0.02\n  - about: AP up-stroke, middle adulthood\n    test: Mann-Whitney\n    p: 0.04\n  - about: AP amplitude, adolescence\n    test: Mann-Whitney\n    p: 0.02\n  - about: adaptation, adolescence\n    test: Mann-Whitney\n    p: 0.009\n  depends_on:\n  - fig1e-soma-depth\n  criterion: Cells with a recovered soma split at 200 um from the L1 border (legends); Mann-Whitney\n    test (legends) for the eleven features of Figure 4—figure supplements 2 to 4, for all ages\n    pooled and within each group. Part 1, absence judged on the paper's test, no pooled\n    comparison at p<0.05. Part 2, the four named exceptions each at p<0.05. Reproduced when both\n    hold; partially reproduced when one does. The count of other significant group-by-feature\n    tests is reported; \"a few exceptions\" holds when it is small against the 77 within-group\n    tests (no more than 4 beyond the four named, about the 5% expected by chance, a threshold\n    chosen here).\n- id: pathology-control-passive\n  statement: Passive properties do not differ between tumor and hydrocephalus (shunt) patients\n    from infancy to middle adulthood, except a lower time constant in hydrocephalus patients in\n    young and late adulthood.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 3; Figure 6—figure supplement 2\n  quote: When comparing passive electrophysiological properties, we found no significant\n    differences between the different medical conditions in the age groups from infancy to middle\n    adulthood, only time constants were found to be significantly lower in the hydrocephalus\n    patients than in the tumor patients in the young adulthood (p=0.048, Mann-Whitney test) and\n    late adulthood groups (p=0.01, Mann-Whitney test)\n  statistics:\n  - about: tau, young adulthood, shunt against tumor\n    test: Mann-Whitney\n    p: 0.048\n  - about: tau, late adulthood, shunt against tumor\n    test: Mann-Whitney\n    p: 0.01\n  criterion: Cells of patients with tumor removal against shunt (Supplementary file 1; \"other\"\n    left out), Mann-Whitney test (legend) for resting Vm, input resistance, tau and sag ratio\n    within each group. Part 1, absence on the paper's test, no comparison at p<0.05 from infancy\n    to middle adulthood except the tau of young adulthood. Part 2, tau lower in shunt patients at\n    p<0.05 in young and late adulthood. Reproduced when both hold; partially reproduced when one\n    does. Every p-value is reported.\n- id: pathology-control-active\n  statement: Action potential and firing features show no overall differences between tumor and\n    hydrocephalus patients, with sporadic exceptions (half-width in young adulthood, rheobase in\n    early childhood, F-I slope, latency and adaptation in infancy and in late adulthood).\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 3; Figure 6—figure supplements 3 and 4\n  quote: Comparing the action potential kinetics and firing pattern-related parameters between the\n    different pathology groups we found no overall differences with some sporadic exceptions\n  statistics:\n  - about: AP half-width, young adulthood\n    test: Mann-Whitney\n    p: 0.01\n  - about: rheobase, early childhood\n    test: Mann-Whitney\n    p: 0.04\n  - about: F-I slope, infant\n    test: Mann-Whitney\n    p: 0.02\n  - about: first AP latency, infant\n    test: two-sample t-test\n    p: 0.006\n  - about: adaptation, infant\n    test: Mann-Whitney\n    p: 0.002\n  - about: F-I slope, late adulthood\n    test: Mann-Whitney\n    p: 0.04\n  - about: first AP latency, late adulthood\n    test: Mann-Whitney\n    p: 0.02\n  - about: adaptation, late adulthood\n    test: Mann-Whitney\n    p: 0.047\n  criterion: As in pathology-control-passive, for rheobase, half-width, up-stroke, amplitude, F-I\n    slope, latency and adaptation (tests as named in the text; M3 elsewhere). The text cites\n    Figure 6—figure supplement 2 for the action potential exceptions; supplement 3 is read as\n    meant. Part 1, absence on the paper's test, the pooled all-ages comparison not significant for\n    any of the seven features. Part 2, each of the eight named exceptions at p<0.05. Reproduced\n    when part 1 holds and at least six of the eight exceptions hold; partially reproduced when\n    one part holds. Every p-value is reported.\n- id: pathology-control-morphology\n  statement: Morphological features do not differ between tumor and hydrocephalus patients.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 3; Figure 6—figure supplement 5\n  quote: Further comparison of morphological features revealed no statistical difference between\n    tumor and hydrocephalus groups ( Figure 6—figure supplement 5 )\n  criterion: A claim of absence, judged on the paper's test. The eight Table 3 features of the 63\n    reconstructed cells, tumor against shunt, Mann-Whitney test (legend), pooled and within each\n    group the legend lists. Reproduced when no comparison gives p<0.05.\n- id: sex-control-passive\n  statement: Among passive properties, resting potential differs by sex in adolescence (higher in\n    females) and input resistance in late childhood (lower in females).\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 4; Figure 6—figure supplement 6\n  quote: we found higher resting membrane potential values in adolescent females than in males\n    (p=0.04, Two-sample t-test) and input resistance was lower in female patients in the late\n    childhood group (p=0.03, Mann-Whitney test)\n  statistics:\n  - about: resting Vm, adolescence, female against male\n    test: two-sample t-test\n    p: 0.04\n  - about: input resistance, late childhood, female against male\n    test: Mann-Whitney\n    p: 0.03\n  criterion: Cells by patient sex (Supplementary file 1), tests as named. \"Higher\" resting\n    potential is read as (a) less negative; (b) larger in magnitude. Reproduced when both\n    comparisons give p<0.05 in the stated direction under one reading; partially when one does.\n    Other group-by-feature comparisons (M3) are reported.\n- id: sex-control-active\n  statement: Some action potential and firing features differ by sex within single age groups\n    (half-width higher in males in early childhood and adolescence, amplitude higher in males in\n    early childhood and late adulthood, first AP latency higher in males in young and middle\n    adulthood, adaptation higher in males in adolescence and lower in middle adulthood, latency\n    and adaptation in infancy).\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 4; Figure 6—figure supplements 7 and 8\n  quote: AP half-with cells from male patient showed higher values in early childhood (p=0.036)\n    and adolescence (p=0.02) ... AP amplitude was significantly higher in male patients in early\n    childhood (p=0.003) and late adulthood (p=0.035) age groups\n  statistics:\n  - about: AP half-width, early childhood, male higher\n    p: 0.036\n  - about: AP half-width, adolescence, male higher\n    p: 0.02\n  - about: AP up-stroke, young adulthood, female higher (printed p=0.34, above the paper's 0.05\n      threshold though reported as a difference)\n    p: 0.34\n  - about: AP amplitude, early childhood, male higher\n    p: 0.003\n  - about: AP amplitude, late adulthood, male higher\n    p: 0.035\n  - about: F-I slope, infant (printed p=0.2, reported as a significant difference)\n    test: Mann-Whitney\n    p: 0.2\n  - about: first AP latency, infant\n    test: two-sample t-test\n    p: 0.0096\n  - about: adaptation, infant\n    test: Mann-Whitney\n    p: 0.002\n  - about: first AP latency, young adulthood, male higher\n    test: Mann-Whitney\n    p: 0.03\n  - about: first AP latency, middle adulthood, male higher\n    test: Mann-Whitney\n    p: 0.018\n  - about: adaptation, adolescence, male higher\n    test: Mann-Whitney\n    p: 0.027\n  - about: adaptation, middle adulthood, male lower\n    test: Mann-Whitney\n    p: 0.034\n  criterion: Cells by patient sex; tests as named, M3 where none is named (the legends allow\n    Mann-Whitney or two-sample t-test). The printed p=0.34 (up-stroke) and p=0.2 (infant F-I\n    slope) are not significant as printed and are reported but not judged. Reproduced when at\n    least 8 of the other 10 comparisons give p<0.05 in the stated direction (direction not stated\n    for the infant comparisons); partially reproduced for 4 to 7.\n- id: sex-control-morphology\n  statement: Total and apical dendritic length and the number of bifurcations differ by sex in\n    young adulthood, and the apical terminal segment length in middle adulthood.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 4; Figure 6—figure supplement 9\n  quote: we found differences in the young adulthood age group between cells from male and female\n    patients in total (p=0.03, Mann-Whitney test) and apical (p=0.03, Mann-Whitney test) dendritic\n    length and the total number of bifurcations (p=0.03, Mann-Whitney test), in the middle\n    adulthood group we found significant difference in the average apical terminal length across\n    males females(p=0.03, Mann-Whitney test)\n  statistics:\n  - about: total dendritic length, young adulthood\n    test: Mann-Whitney\n    p: 0.03\n  - about: apical dendritic length, young adulthood\n    test: Mann-Whitney\n    p: 0.03\n  - about: number of bifurcations, young adulthood\n    test: Mann-Whitney\n    p: 0.03\n  - about: apical terminal length, middle adulthood\n    test: Mann-Whitney\n    p: 0.03\n  criterion: Reconstructed cells by patient sex, Mann-Whitney test. No direction is stated. The\n    legend of Figure 6—figure supplement 9 lists infant, early and late childhood, adolescence\n    and late adulthood, not the groups the text names; the text is followed. Reproduced when all\n    four give p<0.05; partially reproduced for two or three.\n- id: fig5-morphology-no-change\n  statement: Total, apical and basal dendritic length, the number of dendritic nodes and the\n    maximal horizontal and vertical extent of 63 reconstructed cells do not change across the age\n    groups.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 1; Figure 5B-G; Table 3\n  quote: We did not detect significant change in total dendritic length (p=0.37, Kruskal-Wallis\n    test) ( Table 3 ; Figure 5B ), apical dendritic length (p=0.6, Kruskal-Wallis test) ( Table 3\n    ; Figure 5C ), or basal dendritic length (p=0.28, Kruskal-Wallis test) ( Table 3 ; Figure 5D )\n    at different ages ... found no significant developmental changes (p=0.18, Kruskal-Wallis\n    test) ( Table 3 ; Figure 5E ). We also did not observe significant differences in the size of\n    dendritic branching when we measured the maximum horizontal (p=0.64, Kruskal-Wallis test) (\n    Table 3 ; Figure 5F ) and vertical (p=0.51, Kruskal-Wallis test)\n  statistics:\n  - about: total dendritic length\n    test: Kruskal-Wallis\n    p: 0.37\n    n: 63 cells\n  - about: apical dendritic length\n    test: Kruskal-Wallis\n    p: 0.6\n    n: 63 cells\n  - about: basal dendritic length\n    test: Kruskal-Wallis\n    p: 0.28\n    n: 63 cells\n  - about: total number of dendritic nodes\n    test: Kruskal-Wallis\n    p: 0.18\n    n: 63 cells\n  - about: maximal horizontal extension\n    test: Kruskal-Wallis\n    p: 0.64\n    n: 63 cells\n  - about: maximal vertical extension\n    test: Kruskal-Wallis\n    p: 0.51\n    n: 63 cells\n  expected:\n  - quantity: reconstructed cells\n    value: 63\n    tolerance: 6.3\n  @@MTOT|Table 3@@\n  @@MAP|Table 3@@\n  @@MBA|Table 3@@\n  @@MNO|Table 3@@\n  @@MHO|Table 3@@\n  @@MVE|Table 3@@\n  criterion: A claim of absence, judged on the paper's test. The 63 reconstructions (group sizes 7,\n    8, 11, 11, 9, 9, 8), features as named in Table 3 (computed in NeuroExplorer in the paper; the\n    exact definitions of nodes and extents are those of that software). Kruskal-Wallis across the\n    seven groups for each of the six features. Reproduced when none gives p<0.05, not reproduced\n    when any does; the p-values and the Table 3 means are reported.\n- id: fig5h-apical-terminal-length\n  statement: The average length of apical terminal dendritic segments differs across age groups,\n    while that of basal terminal segments does not.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 1; Figure 5H-I; Table 3\n  quote: We found significant differences in the average length of the cut terminal segments of\n    apical (p=0.033, Kruskal-Wallis test) ( Table 3 ; Figure 5H ) but not of the basal dendrites\n    (p=0.85, Kruskal-Wallis test)\n  statistics:\n  - about: apical terminal segment length\n    test: Kruskal-Wallis\n    p: 0.033\n    n: 63 cells\n  - about: basal terminal segment length\n    test: Kruskal-Wallis\n    p: 0.85\n    n: 63 cells\n  expected:\n  @@MAT|Table 3@@\n  @@MBT|Table 3@@\n  criterion: Terminal segment length is measured from the terminal tip to the last branch point\n    before it (Histology and reconstruction), averaged per cell. The quote says \"cut terminal\n    segments\"; readings are (a) all terminal segments; (b) only those ending at a cut. Kruskal-\n    Wallis across groups. Reproduced when apical gives p<0.05 and basal p>=0.05 under one reading.\n- id: fig6b-spine-density\n  statement: Total, apical and basal spine density is higher on three infant cells (83-day-old\n    patient) than on three late adulthood cells (64.3 years).\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 2; Figure 6B\n  quote: We found that the total spine density was higher (p=7.57 × 10 –40 , Mann-Whitney test)\n    and also the spine density of both apical (p=2.02 × 10 –31 , Mann-Whitney test) and basal\n    (p=3.8 × 10 –12 , Mann-Whitney test) dendrites was higher in the infant than in the late\n    adult group\n  statistics:\n  - about: total spine density\n    test: Mann-Whitney\n    p: 7.57e-40\n    n: dendritic segments of 3 infant and 3 late adulthood cells\n  - about: apical spine density\n    test: Mann-Whitney\n    p: 2.02e-31\n    n: dendritic segments of 3 infant and 3 late adulthood cells\n  - about: basal spine density\n    test: Mann-Whitney\n    p: 3.8e-12\n    n: dendritic segments of 3 infant and 3 late adulthood cells\n  criterion: Spine density per M6 (spines per um on each segment between two bifurcations), the\n    segments of the three cells of each group pooled; Mann-Whitney test. The test unit is read\n    from M6 as segments; reading (b), the six cell means, is reported as a variant (it cannot\n    reach p<0.05 with 3 against 3 by Mann-Whitney). Reproduced when all three comparisons give\n    infant higher at p<0.05 under reading (a).\n- id: supp2-spine-counts\n  statement: The three infant cells carry 3039, 5883 and 4443 spines (mean 4455) and the three\n    late adulthood cells 1909, 2977 and 1553 (mean 2146.33), with mean counts by type as in\n    Supplementary file 2.\n  source: Supplementary file 2\n  inferred: Numbers from Supplementary file 2; no sentence of the text states them.\n  expected:\n  - quantity: total spines, infant, mean of 3 cells\n    value: 4455\n    tolerance: 445.5\n  - quantity: total spines, late adulthood, mean of 3 cells\n    value: 2146.33\n    tolerance: 214.63\n  - quantity: apical spines, infant, mean\n    value: 3058.67\n    tolerance: 305.87\n  - quantity: apical spines, late adulthood, mean\n    value: 1122.67\n    tolerance: 112.27\n  - quantity: basal spines, infant, mean\n    value: 1396.33\n    tolerance: 139.63\n  - quantity: basal spines, late adulthood, mean\n    value: 1023.67\n    tolerance: 102.37\n  - quantity: mushroom spines, infant, mean\n    value: 736.33\n    tolerance: 73.63\n  - quantity: mushroom spines, late adulthood, mean\n    value: 707\n    tolerance: 70.7\n  - quantity: thin spines, infant, mean\n    value: 1626\n    tolerance: 162.6\n  - quantity: thin spines, late adulthood, mean\n    value: 512.67\n    tolerance: 51.27\n  - quantity: filopodia, infant, mean\n    value: 1033\n    tolerance: 103.3\n  - quantity: filopodia, late adulthood, mean\n    value: 160.67\n    tolerance: 16.07\n  - quantity: branched spines, infant, mean\n    value: 48.67\n    tolerance: 4.87\n  - quantity: branched spines, late adulthood, mean\n    value: 2.67\n    tolerance: 0.27\n  - quantity: stubby spines, infant, mean\n    value: 83.33\n    tolerance: 8.33\n  - quantity: stubby spines, late adulthood, mean\n    value: 154.67\n    tolerance: 15.47\n  criterion: Spines counted per cell, by dendrite and type, from the dandiset's spine labels. The\n    per-cell totals (infant 3039, 5883, 4443; late adulthood 1909, 2977, 1553) are matched to the\n    dandiset's cells by total count. Reproduced when the per-cell totals match within 10% and at\n    least 13 of the 16 means are within tolerance.\n- id: fig6-spine-types-older\n  statement: Mushroom and stubby spines make up a higher percentage of spines on both apical and\n    basal dendrites in late adulthood than in infant cells.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 2; Figure 6C, G, H, L\n  quote: mushrooms are present at a higher percentage on apical branches in late adulthood cells\n    (p=4.4 × 10 –9 , Mann-Whitney test), and on the basal processes (p=9.04 × 10 –8 , Mann-Whitney\n    test) ... Stubby spines were also more prevalent on the elderly pyramidal cells, either on the\n    apical (p=7.19 × 10 –5 , Mann-Whitney test) or basal (p=6.97 × 10 –9 , Mann-Whitney test)\n    processes\n  statistics:\n  - about: mushroom, apical\n    test: Mann-Whitney\n    p: 4.4e-9\n  - about: mushroom, basal\n    test: Mann-Whitney\n    p: 9.04e-8\n  - about: stubby, apical\n    test: Mann-Whitney\n    p: 7.19e-5\n  - about: stubby, basal\n    test: Mann-Whitney\n    p: 6.97e-9\n  depends_on:\n  - fig6b-spine-density\n  criterion: Per M6, the percentage of each type among classified spines on each branch, branches\n    of the three cells per group pooled; Mann-Whitney test. Whether \"all the types\" in the\n    percentage includes the not-classified spines is open; readings (a) classified spines only\n    (Results, \"Only fully visible spines were included\"); (b) all spines. Reproduced when all\n    four comparisons give late adulthood higher at p<0.05 under one reading; partially for two\n    or three.\n- id: fig6-spine-types-infant\n  statement: Thin spines, filopodia and branched spines make up a higher percentage of spines on\n    both apical and basal dendrites in infant cells than in late adulthood cells.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 2; Figure 6D-F, I-K\n  quote: In contrast, thin spines and filopodia are present in significantly higher numbers on the\n    apical ( Figure 6D and E ) (thin spines: p=7.34 × 10 –14 ; filopodia: p=1.11 × 10 –39 ,\n    Mann-Whitney test) and basal (thin: p=2.46 × 10 –8 ; filopodia: p=2.14 × 10 –12 , Mann-Whitney\n    test) ( Figure 6I–J ) dendritic branches of the infant. Both apical and basal infant branches\n    had a significantly higher percentage of branched spines (apical: p=1.64 × 10 –11 ; basal:\n    p=8.9 × 10 –5 , Mann-Whitney test)\n  statistics:\n  - about: thin, apical\n    test: Mann-Whitney\n    p: 7.34e-14\n  - about: filopodia, apical\n    test: Mann-Whitney\n    p: 1.11e-39\n  - about: thin, basal\n    test: Mann-Whitney\n    p: 2.46e-8\n  - about: filopodia, basal\n    test: Mann-Whitney\n    p: 2.14e-12\n  - about: branched, apical\n    test: Mann-Whitney\n    p: 1.64e-11\n  - about: branched, basal\n    test: Mann-Whitney\n    p: 8.9e-5\n  depends_on:\n  - fig6b-spine-density\n  criterion: As in fig6-spine-types-older, with the same readings for the percentage. Reproduced\n    when all six comparisons give infant higher at p<0.05 under one reading; partially for three\n    to five.\n- id: figs6-1-spine-density-per-cell\n  statement: Comparing the six cells one by one, spine densities differ between the two age groups\n    as in the pooled comparison, with slight variation within each group.\n  source: Results, Morphological features of layer 2/3 pyramidal cells in different stages of\n    life, paragraph 2; Figure 6—figure supplement 1C\n  quote: Comparing the spine density of the six individual cells, we found differences across the\n    two age groups similar to those previously mentioned, alongside slight variation within age\n    groups.\n  depends_on:\n  - fig6b-spine-density\n  criterion: Segment spine densities (M6) of the six cells, apical and basal apart; Kruskal-Wallis\n    across the six cells with post-hoc Dunn test (legend), under O9 (a) and (b). Reproduced when,\n    for apical and for basal, every infant cell has a higher median than every late adulthood cell\n    and most of the nine cross-group Dunn pairs give p<0.05, while fewer of the six within-group\n    pairs do. Each pair is reported.\n- id: burst-firing-fraction\n  statement: About 10% of the pyramidal cells fire a burst at the start of the stimulus.\n  source: Discussion, Lifespan changes in electrophysiological properties, paragraph 5\n  quote: Note that in our sample only ~10% of pyramidal cells showed burst firing at the beginning\n    of stimulation\n  expected:\n    quantity: cells with burst firing at stimulus onset\n    value: 10\n    tolerance: 5\n    unit: percent\n  criterion: The paper gives no definition of a burst and no denominator; the tolerance is 5\n    percentage points because \"~10%\" is a rounded value. Readings named here, none fixed by the\n    paper, are (a) a first interspike interval under 10 ms on any suprathreshold step; (b) the\n    same on the rheobase step or the first step with at least three APs; denominators the 331 or\n    the 457 cells. The outcome rests on an assumption whichever reading is used; the author may\n    block the claim as methods_underspecified.\n"
}
```

```
File created successfully at: tmp_barzo_template.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python $TMPDIR/b/exp.py tmp_barzo_template.yaml claims/barzo-2025.yaml && sed -i 's/—/-/g' claims/barzo-2025.yaml && rm tmp_barzo_template.yaml && grep -c "—" claims/barzo-2025.yaml; grep -n -i "rather\|@@" claims/barzo-2025.yaml; python tools/claims_check.py claims/barzo-2025.yaml paper/10.7554-elife.100390.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n ": [^ ]" claims/barzo-2025.yaml | grep -v "^[0-9]*:#" | grep -vE "^[0-9]+: *(- )?[a-z_]+: " | head -30
```

```
187:    and with Supplementary file 1. The paper is not consistent on regions: Figure 1-figure
220:    24.93±11.18 MΩ (max: 63.77 MΩ) were used ... cells with Rs >30 MΩ were excluded. This reduced
289:    p=3.53 × 10 –8 , input resistance: p=1.29 × 10 –16 , tau: p=1.31 × 10 –15 , sag ratio: p=5.2 ×
561:    p=8.71 × 10 –12 , AP half-width: p=9.57 × 10 –25 , AP up-stroke velocity: p=1.63 × 10 –12 , AP
1536:    apical ( Figure 6D and E ) (thin spines: p=7.34 × 10 –14 ; filopodia: p=1.11 × 10 –39 ,
1537:    Mann-Whitney test) and basal (thin: p=2.46 × 10 –8 ; filopodia: p=2.14 × 10 –12 , Mann-Whitney
1539:    had a significantly higher percentage of branched spines (apical: p=1.64 × 10 –11 ; basal:
```

**Agent**

Found YAML errors where text contains a colon followed by a space; fixing those.

**Agent calls Bash**

```bash
cd claims && python - <<'E'
import re
s=open('barzo-2025.yaml').read()
s=s.replace("The paper is not consistent on regions: Figure 1-figure","The paper is not consistent on regions, as Figure 1-figure")
# convert quote: fields containing ': ' into double-quoted scalars
lines=s.split('\n'); out=[]; i=0
while i<len(lines):
    l=lines[i]
    m=re.match(r'^(  quote: )(.*)$',l)
    if m:
        j=i+1; parts=[m.group(2)]
        while j<len(lines) and lines[j].startswith('    ') and not re.match(r'^  [a-z_]+:',lines[j]):
            parts.append(lines[j].strip()); j+=1
        text=' '.join(parts)
        if ': ' in text:
            esc=text.replace('\\','\\\\').replace('"','\\"')
            # wrap at ~95 chars
            words=esc.split(' '); cur='  quote: "'; buf=[]
            for w in words:
                if len(cur)+len(w)+1>98 and cur.strip()!='quote: "':
                    buf.append(cur.rstrip()); cur='    '+w+' '
                else: cur+=w+' '
            buf.append(cur.rstrip()+'"')
            out+=buf
        else:
            out+=lines[i:j]
        i=j; continue
    out.append(l); i+=1
open('barzo-2025.yaml','w').write('\n'.join(out))
E
cd .. && python - <<'E'
import yaml
d=yaml.safe_load(open('claims/barzo-2025.yaml'))
def walk(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,p+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,p+f'[{i}]')
    elif isinstance(x,str) and ': ' in x and not p.endswith('quote'): print(p,x[:80])
walk(d); print(len(d['claims']))
E
python tools/claims_check.py claims/barzo-2025.yaml paper/10.7554-elife.100390.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 280,300p claims/barzo-2025.yaml; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/barzo-2025.yaml'));c=d['claims']
print(sum('statistics' in x for x in c), sum('criterion' in x for x in c), sum('expected' in x for x in c), sum(len(x.get('statistics',[])) for x in c))"
```

```
within tolerance; if series resistance is not in the dandiset (O10), the Table 2 counts and
    the 331 are recorded as untestable and the rest judged.
- id: fig2-subthreshold-kruskal
  statement: Resting membrane potential, input resistance, tau and sag ratio each differ across
    the seven age groups, the infant group differing most from the others.
  source: Results, Age-dependent differences in intrinsic subthreshold membrane properties,
    paragraph 2; Figure 2A-D
  quote: "We found that the subthreshold features from samples of infant significantly different
    from those from other age groups ( Figure 2A, B, C and D ; resting membrane potential: p=3.53
    × 10 –8 , input resistance: p=1.29 × 10 –16 , tau: p=1.31 × 10 –15 , sag ratio: p=5.2 × 10 –4
    , Kruskal-Wallis test)"
  statistics:
  - about: resting membrane potential
    test: Kruskal-Wallis
    p: 3.53e-8
    n: 457 cells in seven age groups
  - about: input resistance
    test: Kruskal-Wallis
    p: 1.29e-16
    n: 457 cells in seven age groups
[... 14 more lines not kept]
```

**Agent**

I've written `claims/barzo-2025.yaml` and the quote checker passes it: 37 claims, 36 quotes, 68 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record (eLife, PMC11952751, the JATS text from Europe PMC): main text, legends of all figures and figure supplements, Tables 1 to 4, the Methods, and both supplementary files. Supplementary file 1 gives each patient's age, sex, region, hemisphere and surgery; Supplementary file 2 gives the spine counts of the six cells. There is no PDF, so I saw no figure panels. Two cells of Supplementary file 2 are garbled into dates and are not used. The paper links no code: its MATLAB and R scripts and the Fitmaster, NeuroExplorer and Origin steps are not published, so every method comes from the Methods, Table 4 and the legends.

**Counts.**
- **Claims:** 37. 36 have quotes; `supp2-spine-counts` is marked `inferred` because no sentence states those numbers.
- **Statistics:** 18 claims carry them, 68 entries in all. These are Kruskal–Wallis, Dunn, Mann–Whitney and t-test p-values.
- **Expected values:** 20 claims carry them, including every group mean in Tables 1 to 3. The tolerance is 10%, because the printed SDs are the spread across cells, not an uncertainty of the mean.
- **Criteria:** all 37 claims have one.
- **Claims of absence:** five, each judged on the paper's own test: F-I slope, morphology, the depth control, and the pathology controls for passive features and for morphology.

**Details the paper leaves open, with the readings named** (labelled O1 to O10 in the file header):
- **O1, resting Vm:** (a) a value the dataset stores; (b) the pre-step baseline corrected for holding current.
- **O2, input resistance:** (a) ΔV/I for each step, averaged; (b) the slope of the voltage–current line. The last 100 ms is used as the steady-state window, a standard choice.
- **O3, tau:** (a) the time to 63% of the steady-state deflection; (b) a fitted exponential.
- **O4, sag ratio:** the Table 1 values rule out peak over steady state taken literally. (a) (peak − ss)/peak; (b) (peak − ss)/ss; (c) Vpeak/Vss − 1.
- **O5, AP onset:** a dV/dt threshold of 20 or 10 mV/ms.
- **O6, AP half-width:** (a) all APs; (b) the first AP at rheobase.
- **O7, F-I slope:** (a) steps from rheobase up; (b) all depolarizing steps.
- **O8, adaptation:** an IPFX-style ISI index over (a) all sweeps with at least 3 APs or (b) the highest step.
- **O9, Dunn correction:** unadjusted or Bonferroni.
- **O10, series resistance:** if the dataset lacks it, the 331-cell set cannot be formed.
- **Other details named in individual claims:**
  - the denominator for the 36% of cells with a recovered soma;
  - the pair behind input resistance p = 1.88 × 10⁻⁶;
  - what "early stages", "childhood" and "adulthood decrease" cover;
  - the UMAP scaling and settings;
  - "cut" terminal segments;
  - whether unclassified spines count in the spine-type percentages;
  - the direction of "higher" resting potential;
  - which region counts to use (the Methods and Figure 1–S1D disagree).

**Missing from the paper:**
- **Burst firing:** the paper defines no burst and gives no denominator for "~10% burst firing". I named readings of my own; the claim may need blocking as `methods_underspecified`.
- **Separation thresholds:** the paper gives no measure of separation for the UMAP and no threshold for "a few exceptions" in the depth control. I chose a nearest-neighbour description for the UMAP and a threshold for the exceptions, and both are flagged as my choices.
- **Infant first- versus second-half-year comparison:** the asterisks showing which panels of Figure 2–S2 are significant could not be seen without the PDF.
- **Paper errors:** two sex-comparison p-values are printed as non-significant (0.34 and 0.2) but described as differences, so they are reported but not judged. The text cites Figure 6–S2 where it means supplement 3, and the Figure 6–S9 legend lists different age groups from the text. Table 1's infant sag SD of 0.87 is probably a misprint.
- **Dataset contents:** whether the dandiset holds the morphology, the spine labels, series resistance and soma depths is left for the author to find.

## End of run

20 turns, 7 minutes, $2.13 at API prices, result: success.
