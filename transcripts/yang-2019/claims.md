# yang-2019 · claims · run 49526008177

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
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
cat claims/fouke-2025.yaml; wc -c paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhz324.txt",
 "offset": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhz324.txt",
 "offset": 30,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text plus a supplementary .docx are present. Reading the rest of the main text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhz324.txt",
 "offset": 90,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "supplement\|github\|code\|data avail\|ebrains\|knowledge graph" paper/10.1093-cercor-bhz324.txt | cut -c1-300; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhz324.txt",
 "offset": 150,
 "limit": 180
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete and includes the supplement. The paper links no code. Next I'll look at how the registry describes the dataset.

**Agent calls Bash**

```bash
cat papers/datasets/yang-2019.yaml 2>/dev/null; grep -rl "93YQ-6QM" --include=*.yaml --include=*.json . 2>/dev/null | grep -v "^./transcripts" | head; ls datasets 2>/dev/null | grep -i 93yq
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhz324
title: Muscarinic and Nicotinic Modulation of Neocortical Layer 6A Synaptic Microcircuits Is Cooperative
  and Cell-Specific
datasets:
- archive: ebrains
  id: 93yq-6qm
  relation: primary
./targets/ebrains_choices.yaml
./targets/ebrains.json
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  s=json.dumps(t)
  if '93yq' in s.lower(): print(json.dumps(t,indent=1)[:3000])
"; grep -n -i -B2 -A8 "93yq" targets/ebrains_choices.yaml | head -40; grep -rn "ebrains" claims/*.yaml | grep "archive" | head -3
```

```
{
 "id": "93yq-6qm",
 "kg_id": "5b55cc01-8eb2-48fa-967d-d0c6c2c0e67d",
 "name": "Electrophysiological data of cortical layer 6 neurons and synaptically coupled neuronal pairs",
 "url": "https://search.kg.ebrains.eu/instances/5b55cc01-8eb2-48fa-967d-d0c6c2c0e67d",
 "doi": "10.25493/93YQ-6QM",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/93YQ-6QM"
 ],
 "released": "2020-05-01",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "Electrophysiological characterisation of cortical neurons and synaptically coupled neuronal pairs is essential to understand their functions in brain microcircuits. Electrophysiological data were collected by using single or dual patch-clamp recordings from primary somatosensory (barrel) cortical layer 6 neurons in acute rat brain slices. These data are used for analysing neuronal and synaptic properties and could also be reused for modelling the electrical behaviour of individual neurons and synaptic transmission between them.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p22717-hbp-d002323_NeuromodNeocortex-EPhys_pub/NeuromodNeocortex-EPhys_Data-descriptor.pdf",
 "asset_count": 3415,
 "size_gb": 30.7728,
 "data_standards": [
  "Excel",
  "Igor",
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p claims/nagelhus-2023.yaml | head -20; grep -n -A4 "^dataset" claims/nagelhus-2023.yaml; grep -l "archive: ebrains" claims/*.yaml | head -3; sed -n 1,80p tools/claims_check.py
```

```
# Claims for Nagelhus, Andersson, Gonzalo Cogno, Moser & Moser (2023), "Object-centered population
# coding in CA1 of the hippocampus", Neuron 111, 2091-2104, on EBRAINS dataset 10.25493/Q0FG-1X8.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-20, protocol
# as stated in docs/protocol.md (pilot-10).
#
# Text read: the version of record (open access, CC BY), from the PDF supplied by a person, as
# extracted to paper/10.1016-j.neuron.2023.04.008.txt: main text, figure legends, STAR Methods and
# the Supplemental information (Supplementary Figures 1 to 8 and Supplementary Table 1). The legend
# of Supplementary Figure 7 is an image in the PDF and is missing from the text; it was read from
# PDF page 46. The CA3 p-values of Supplementary Figure 3F were read from PDF page 35. Supplementary
# Table 1 is garbled in the text (exponents of some p-values are lost); its values were read from PDF
# page 49.
#
# Code read: the paper's code on Zenodo (doi:10.5281/zenodo.7797252, "v1.0"), a snapshot of GitHub
# sebasoa/Object-centered-population-coding at tag v1.0, commit 4e4f5ac. It holds MATLAB functions
# for the object-tuning score (objectTuningScore.m, templateMatchingScore.m,
# shuffledTemplateMatchingScore.m, rateMapData.m, compareThreshold.m) and for the distance decoder
# (distanceDecoder.m, divideTrainingTesting.m, binningSpikeMatrix.m, equalDistanceEdges.m,
# calculateDistanceMap.m, calculateDecodingAccuracy.m), with a rate-map function (calculateRateMap.m,
# from the Behavioural Neurology Toolbox). Two functions they call are not in the repository:
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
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
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:4000])"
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
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "± SD\|mean ± SD\|standard error" claims/*.yaml | head; grep -h -i "tolerance.*SD\|SD.*tolerance\|standard error of the mean.*tolerance\|tolerance.*standard error" claims/*.yaml | head -15
```

```
claims/aimon-2019.yaml
claims/arbabi-2023.yaml
claims/armstrong-2026.yaml
claims/ashworth-2025.yaml
claims/bech-2026.yaml
claims/bennett-2024.yaml
claims/bouabid-2026.yaml
claims/brinke-2017.yaml
claims/carrier-2026.yaml
claims/chan-2024.yaml
  criterion: Tolerances are the paper's SDs. Per fly, the mean fluorescence over the reconstructed
  criterion: Tolerance is the paper's SD. Per fly, the mean Delta F/F over brain voxels at each
  criterion: Tolerances are the paper's SDs. Turning regressors are the ball optic flow left and
  criterion: Tolerances are the paper's SDs. Counted on the components the data set holds, or
    The tolerance of the surrogate mean is the SD Table 1 gives, and that of the MAP is the
    same SD over 43. Reproduced when the three values are within tolerance and p < 0.05/7
    as 4.55 with a tolerance of 0.95. The paper's own SDs give 4.5 (acute) and 3.9 (chronic). Sample SDs (n - 1) of per-squid CFF under the readings of
  - {quantity: SD of lateral distance at t = 0, value: 0.55, tolerance: 0.055, unit: cm}
  - {quantity: SD of lateral distance at t = 3 s, value: 2.30, tolerance: 0.23, unit: cm}
  - {quantity: SD of lateral distance at t = 2 s, value: 1.49, tolerance: 0.149, unit: cm}
[... 5 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/yang-2019.yaml",
 "content": "# Claims for Yang, Günter, Qi, Radnikow & Feldmeyer (2020), \"Muscarinic and Nicotinic Modulation of\n# Neocortical Layer 6A Synaptic Microcircuits Is Cooperative and Cell-Specific\", Cerebral Cortex 30,\n# 3528-3542, doi:10.1093/cercor/bhz324, on EBRAINS dataset 10.25493/93YQ-6QM (\"Electrophysiological\n# data of cortical layer 6 neurons and synaptically coupled neuronal pairs\").\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read: the version of record, open access, from Europe PMC (PMC7233001, JATS flattened to\n# paper/10.1093-cercor-bhz324.txt): main text, Materials and Methods, figure legends, and the\n# supplementary materials file (cerebral_cortex_manuscript_supplementary_materials_06122019_bhz324.docx,\n# from the PMC open-data files), whose text is appended to the same file. It holds Supplementary\n# Table 1 and the legends of Supplementary Figures 1 to 5. No PDF was supplied; no figure was read.\n#\n# Code read: none. The paper links no code. It says the recordings were analysed with custom macros\n# for Igor Pro 6 and that miniature events were analysed with SpAcAn\n# (https://www.wavemetrics.com/project/SpAcAn); neither is a repository of the paper's analysis.\n#\n# Data the paper used. Wistar rats, P17 to 21, either sex; 350 um thalamocortical slices of\n# barrel cortex; whole-cell recordings at 30 to 33 C from layer 6A neurons (upper 60% of L6),\n# sampled at 10 kHz, filtered at 2.9 kHz (HEKA EPC10, Patchmaster), with biocytin filling and\n# later 3D reconstruction (Neurolucida). Pyramidal cells (PCs) are classed as corticocortical (CC)\n# or corticothalamic (CT) by their axonal projection pattern (Results, Cholinergic Responses in L6A\n# PCs Are Cell-Type Specific); interneurons by firing and morphology. Exclusion: series resistance\n# above 40 MOhm (50 MOhm in paired recordings) or resting potential above -50 mV at break-in.\n# Experiments: (1) current clamp, bath ACh 100 uM and 30 uM, with 1 s current steps (rheobase +100\n# pA); (2) voltage clamp, ACh currents with 20 uM atropine (ATRO); (3) puff ACh (100 uM, about 1 s)\n# with tropicamide (TRO, 1 uM, M4) or pirenzepine (PIR, 0.5 uM, M1); (4) dose-response curves of\n# muscarinic responses (with 1 uM mecamylamine and 0.5 uM TTX) and of the nicotinic response of CT\n# cells (with 200 nM ATRO); (5) 1 mM ACh in ATRO, and DHbE (10 uM); (6) mEPSCs at -70 mV in TTX and\n# gabazine, under control, 30 uM ACh, and ACh with TRO or DHbE; (7) paired recordings of\n# synaptically coupled L6A neurons (presynaptic CC or CT; postsynaptic CC, CT or interneuron), paired\n# APs at 10 Hz, control against 30 uM ACh, then with TRO, DHbE, PIR or MLA; (8) FoxP2 and M4\n# immunostaining, and morphology. Measured variables are membrane potential, holding current,\n# firing, mEPSC frequency and amplitude, uEPSP amplitude, paired-pulse ratio (PPR), CV, failure\n# rate, rise time, latency, decay time, intrinsic properties, and morphological measures.\n#\n# The dataset's archive description is general (single and dual patch-clamp recordings from layer 6\n# of rat barrel cortex, keyword acetylcholine) and it also names three other papers of the same lab\n# (two on adenosine, one on layer 4), so which experiments it holds is for the author to find.\n# Morphology and immunostaining may not be in it. Most claims need each cell's class (CC or CT); the\n# paper sets it from axonal morphology, so the author takes the class from the dataset's labels or\n# reconstructions, never from the ACh response itself, which would make claims circular.\n#\n# Rules from the Methods that apply to all claims. Values are mean +- SD. Paired comparisons use the\n# Wilcoxon signed-rank test; a paired Student's t-test when n = 4; the Mann-Whitney U test for\n# groups of different size; significance at P < 0.05; n is neurons or pairs.\n# Tolerances are the paper's stated SDs (its own spread), as the protocol asks; where an SD exceeds\n# the mean, the direction and the paper's test decide the claim.\n#\n# Details the paper leaves open, used in many criteria:\n# - Sidedness of the Wilcoxon test. Not stated. The printed exact p-values mix both: P = 0.0078\n#   (n = 7, Fig. 3D), P = 0.156 (n = 5, Fig. 3B), P = 6.1e-5 (n = 14, Fig. 2C) and P = 0.0002\n#   (n = 12, Fig. 3B) are only possible one-sided, while P = 0.188 (n = 5, Fig. 3A) and P = 0.0781\n#   (n = 7, Fig. 4F) fit two-sided. Readings are (a) exact two-sided and (b) exact one-sided in the\n#   direction reported. Note that with n = 5 an exact two-sided test cannot reach P < 0.05 (its\n#   smallest p is 0.0625), so claims with n = 5 and P < 0.05 can only hold under (b) or under a\n#   normal approximation (c).\n# - Windows for \"control\" and \"ACh\" values (membrane potential, mEPSC, uEPSP). Not stated beyond\n#   \"persisted until the end of bath application\". Readings are (a) the mean over the baseline\n#   before application against the mean over the last part of the application (steady state), and\n#   (b) baseline against the peak change. The window lengths are a standard choice the author states.\n# - Rise time, latency and decay time are not defined in the paper. The paper cites Feldmeyer et al.\n#   1999 for synaptic analysis; the author states the definitions used.\nschema_version: 2\npaper: doi:10.1093/cercor/bhz324\nclaims:\n- id: fig1ab-ach100-hp-dp\n  statement: Bath application of 100 uM ACh hyperpolarizes one subset of L6A PCs by -2.0 +- 1.0 mV\n    (n = 14) and depolarizes another by +9.5 +- 6.1 mV (n = 15).\n  source: Results, ACh Either Depolarizes or Hyperpolarizes L6A PCs through Activation of mAChRs,\n    paragraph 1; Figure 1A,B\n  quote: Following the bath application of 100 μM ACh, one subset of L6A PCs showed a membrane\n    potential HP by on average −2.0 ± 1.0 mV ( n = 14), whereas another was depolarized by +9.5 ±\n    6.1 mV ( n = 15; Fig. 1 A )\n  expected:\n  - quantity: mean hyperpolarization to 100 uM ACh\n    value: -2.0\n    tolerance: 1.0\n    unit: mV\n  - quantity: number of hyperpolarizing cells\n    value: 14\n    tolerance: 1.4\n  - quantity: mean depolarization to 100 uM ACh\n    value: 9.5\n    tolerance: 6.1\n    unit: mV\n  - quantity: number of depolarizing cells\n    value: 15\n    tolerance: 1.5\n  criterion: Cells recorded in current clamp with bath 100 uM ACh, split by the sign of the change in\n    resting membrane potential, as the Results do (the cell class is not named for this experiment).\n    The change is measured under the window readings of the opening comment. Reproduced when, under\n    one reading, both means and both counts are within tolerance.\n- id: fig1ab-firing-change\n  statement: During a suprathreshold 1 s step (rheobase +100 pA), ACh decreases the firing frequency\n    of hyperpolarizing L6A PCs and increases that of depolarizing L6A PCs.\n  source: Results, ACh Either Depolarizes or Hyperpolarizes L6A PCs through Activation of mAChRs,\n    paragraph 1; Figure 1A,B\n  quote: During the suprathreshold stimulus (100 pA above the rheobase current), the firing frequency\n    was decreased by ACh in L6A PCs indicating an ACh-induced hyperpolarization but increased in PCs\n    that exhibit a depolarizing ACh response\n  depends_on:\n  - fig1ab-ach100-hp-dp\n  criterion: The paper shows representative traces only and reports no test. Firing frequency is the\n    spike count in the 1 s step at rheobase +100 pA (Results), before and during 100 uM ACh, in the\n    cells of fig1ab-ach100-hp-dp that have both. Readings are (a) a Wilcoxon signed-rank test (the\n    Methods' paired test) at P < 0.05, with the sidedness readings of the opening comment, showing a\n    decrease in hyperpolarizing and an increase in depolarizing cells; (b) the change has the stated\n    sign in a majority of cells of each group. Reproduced when one reading holds for both groups;\n    partially reproduced when it holds for one.\n- id: fig1-persistent-monophasic\n  statement: The ACh-induced hyperpolarization and depolarization of L6A PCs are persistent, lasting\n    to the end of bath application, and puff application of ACh evokes a monophasic response with\n    no initial transient hyperpolarization.\n  source: Results, ACh Either Depolarizes or Hyperpolarizes L6A PCs through Activation of mAChRs,\n    paragraph 1; Supplementary Figure 1\n  quote: Notably, both ACh-induced hyperpolarization and depolarization were not transient but\n    persisted until the end of bath application ... however, ACh puff application onto L6A PCs\n    always resulted in a monophonic M 1 R-mediated response\n  criterion: No test is reported. Persistence holds when, in cells with bath ACh, the membrane\n    potential change in the last part of the application has the same sign as, and at least half\n    the size of, the peak change; the one-half fraction is a choice made here, since the paper gives\n    none, and the ratio is reported. Monophasic holds when no puff response of an L6A PC that\n    depolarizes shows a hyperpolarization preceding the depolarization beyond the baseline noise\n    (2 SD of the pre-puff baseline, a standard choice). Reproduced when both hold in every cell\n    tested, partially reproduced when both hold in a majority.\n- id: fig1cdg-atropine-block\n  statement: 20 uM atropine strongly blocks both the ACh-induced outward and inward currents of L6A\n    PCs, so both response types are mediated almost exclusively by mAChRs.\n  source: Results, ACh Either Depolarizes or Hyperpolarizes L6A PCs through Activation of mAChRs,\n    paragraph 2; Figure 1C,D,G\n  quote: Both the ACh-induced outward ( I out ) and I in currents were found to be strongly blocked\n    by ATRO (20 μM; Fig. 1 C,D ), suggesting that both ACh response types in L6A excitatory neurons\n    are almost exclusively mediated by mAChRs\n  statistics:\n  - about: I out group\n    test: Mann-Whitney U test\n    p: 0.0006\n    n: 7 neurons\n  - about: I in group\n    test: Mann-Whitney U test\n    p: 0.0022\n    n: 7 neurons\n  criterion: Voltage-clamp currents to bath ACh without and with 20 uM ATRO. The legend gives the\n    percentage block and a Mann-Whitney U test but does not say what is compared. Readings are (a)\n    ACh current amplitudes without against with ATRO, as two unpaired groups of the cells of each\n    type; (b) the percentage of the current remaining with ATRO against 100%. Reproduced when, under\n    one reading, both groups (I out and I in) give P < 0.05 with the current reduced by ATRO.\n- id: fig1efh-m4-m1-block\n  statement: The puff-evoked ACh hyperpolarization is abolished by the M4 antagonist tropicamide (1\n    uM) and the depolarization is blocked by the M1 antagonist pirenzepine (0.5 uM).\n  source: Results, ACh Either Depolarizes or Hyperpolarizes L6A PCs through Activation of mAChRs,\n    paragraph 2; Figure 1E,F,H\n  quote: In the presence of 1 μM TRO (a selective M 4 R antagonist), the ACh-induced hyperpolarization\n    was abolished ( Fig. 1 E,G ). Conversely, the ACh-induced depolarization was blocked by 0.5 μM\n    pirenzepine\n  statistics:\n  - about: hyperpolarization group, TRO\n    test: Mann-Whitney U test\n    p: 0.029\n    n: 4 neurons\n  - about: depolarization group, PIR\n    test: Mann-Whitney U test\n    p: 0.0022\n    n: 6 neurons\n  criterion: Puff 100 uM ACh responses without and with TRO (hyperpolarizing cells) or PIR\n    (depolarizing cells), compared with the Mann-Whitney U test as the legend says, under the two\n    readings of fig1cdg-atropine-block. Reproduced when, under one reading, both groups give P < 0.05\n    with the response reduced by the antagonist.\n- id: fig1ij-muscarinic-ec50\n  statement: In the presence of mecamylamine and TTX, the ACh dose-response curves fitted with the\n    Hill equation give an EC50 of 6.2 +- 1.3 uM for hyperpolarizing L6A PCs (n = 5) and 26.7 +- 5.4\n    uM for depolarizing L6A PCs (n = 8).\n  source: Results, ACh Either Depolarizes or Hyperpolarizes L6A PCs through Activation of mAChRs,\n    paragraph 3; Figure 1I,J\n  quote: For hyperpolarizing L6A PCs, the ACh concentration for a half-maximum response (EC 50 ) was\n    6.2 ± 1.3 μM, while for depolarizing neurons, the EC 50 was 26.7 ± 5.4 μM\n  expected:\n  - quantity: EC50, hyperpolarizing PCs\n    value: 6.2\n    tolerance: 1.3\n    unit: uM\n  - quantity: EC50, depolarizing PCs\n    value: 26.7\n    tolerance: 5.4\n    unit: uM\n  criterion: Hill equation with Emin, Emax, Ehalf and Hill coefficient (Methods, Drug Application),\n    concentrations 0.3 to 300 uM (Results). The paper does not say whether the curve is fitted to\n    the mean response at each concentration (the legend plots means as filled circles) or to each\n    cell with EC50 then averaged, nor what the +- is. Readings are (a) a fit to the means, (b) the\n    mean of per-cell fits, (c) a fit to all cells' points pooled. Reproduced when, under one\n    reading, both EC50 values are within tolerance and the hyperpolarizing EC50 is the lower.\n- id: fig2-class-counts\n  statement: Of 105 morphologically reconstructed excitatory L6A neurons, 74 (70.5%) are putative CT\n    PCs and 31 (29.5%) putative CC PCs.\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraph 1\n  quote: Here, a total of 105 excitatory L6A neurons were recorded and morphologically reconstructed\n    ... Of all excitatory cells, 74 (70.5%) were identified as putative CT PCs, while 31 (29.5%) were\n    putative CC PCs\n  expected:\n  - quantity: reconstructed excitatory L6A neurons\n    value: 105\n    tolerance: 10.5\n  - quantity: fraction CT\n    value: 0.705\n    tolerance: 0.0705\n  - quantity: fraction CC\n    value: 0.295\n    tolerance: 0.0295\n- id: fig2b-cc-ct-morphology\n  statement: CC L6A PCs have a larger axonal length (15523 +- 5013 against 5209 +- 1462 um), a wider\n    horizontal axonal field span (1714 +- 350 against 358 +- 111 um), a wider dendritic field span\n    (361 +- 58 against 232 +- 28 um), more first-order axon collaterals and fewer dendrites than CT\n    PCs.\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraph 1; Figure 2B\n  quote: CC PCs have a significantly larger axonal length (15 523 ± 5013 vs. 5209 ± 1462 μm, P <\n    0.001) and horizontal axonal field span (1714 ± 350 vs. 358 ± 111 μm, P < 0.001) compared with\n    CT PCs ... 361 ± 58 vs. 232 ± 28 μm, P < 0.001, respectively, for CC vs. CT L6A PCs ... CC L6A\n    PCs have more first-order axon collaterals ( P < 0.001) but fewer dendrites ( P < 0.001) than CT\n    PCs\n  statistics:\n  - about: dendritic length\n    test: Mann-Whitney U test\n    p: 0.0015\n    n: 21 CC and 54 CT neurons\n  - about: dendritic field span\n    test: Mann-Whitney U test\n    p: 1.4e-10\n    n: 21 CC and 54 CT neurons\n  - about: number of dendritic main nodes\n    test: Mann-Whitney U test\n    p: 1.7e-6\n    n: 21 CC and 54 CT neurons\n  - about: axonal length\n    test: Mann-Whitney U test\n    p: 9.6e-8\n    n: 21 CC and 54 CT neurons\n  - about: axonal field span (printed as a second \"dendritic field span\" in the legend)\n    test: Mann-Whitney U test\n    p: 4.8e-11\n    n: 21 CC and 54 CT neurons\n  - about: number of axonal main nodes\n    test: Mann-Whitney U test\n    p: 8.5e-11\n    n: 21 CC and 54 CT neurons\n  expected:\n  - quantity: axonal length, CC\n    value: 15523\n    tolerance: 5013\n    unit: um\n  - quantity: axonal length, CT\n    value: 5209\n    tolerance: 1462\n    unit: um\n  - quantity: horizontal axonal field span, CC\n    value: 1714\n    tolerance: 350\n    unit: um\n  - quantity: horizontal axonal field span, CT\n    value: 358\n    tolerance: 111\n    unit: um\n  - quantity: dendritic field span, CC\n    value: 361\n    tolerance: 58\n    unit: um\n  - quantity: dendritic field span, CT\n    value: 232\n    tolerance: 28\n    unit: um\n  depends_on:\n  - fig2-class-counts\n  criterion: Measures from the 3D reconstructions (Neurolucida, shrinkage corrected by 1.1 in x and y\n    and 2.1 in z; Methods). The sample is open, as the legend gives n = 21 CC and 54 CT while the text\n    counts 31 and 74. Readings are (a) the reconstructions in the dataset that match the legend's\n    counts, (b) all classified reconstructions. Reproduced when, under one reading, the six means are\n    within tolerance and the six Mann-Whitney tests give P < 0.001 in the stated directions (CC\n    larger for axonal length, both field spans and axonal main nodes; CC fewer dendritic main nodes).\n    The text does not say in which direction dendritic length differs; it is reported.\n- id: supp2-cc-ct-intrinsic\n  statement: Compared with CT PCs, CC PCs have a lower input resistance, a longer onset time of the\n    first AP at rheobase, a longer AP half-width, and a smaller adaptation ratio (2nd ISI over 10th\n    ISI), owing to an initial spike burst.\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraph 2;\n    Supplementary Figure 2D\n  quote: Compared with CT PCs, CC PCs showed a significantly lower R in ( P < 0.05), a longer onset\n    time ( P < 0.01) for the first AP evoked by injecting a rheobase current and a longer AP\n    half-width ( P < 0.05) ... The AP adaptation ratio (2:10 ISI) of CC PCs was smaller ( P < 0.05)\n    than that of CT cells because they exhibited an initial spike burst\n  statistics:\n  - about: input resistance\n    test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 11 CC and 9 CT neurons\n  - about: onset time of first AP\n    test: Mann-Whitney U test\n    p: 0.01\n    p_relation: \"<\"\n    n: 11 CC and 9 CT neurons\n  - about: AP half-width\n    test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 11 CC and 9 CT neurons\n  - about: adaptation ratio\n    test: Mann-Whitney U test\n    p: 0.05\n    p_relation: \"<\"\n    n: 11 CC and 9 CT neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: Morphologically identified CC and CT cells, compared with the Mann-Whitney U test\n    (Supplementary Figure 2 legend). The paper does not define the measures beyond their names. Input\n    resistance is read as the steady-state voltage change over the injected current of a small\n    hyperpolarizing step; AP onset time as the time from step onset to the first AP peak at rheobase;\n    half-width as the AP width at half its amplitude from threshold; adaptation ratio as 2nd ISI over\n    10th ISI of the train, as the legend writes it. The train's current is not stated; readings are\n    the first step with at least 11 spikes, and the step used for Figure 1 (rheobase +100 pA).\n    Reproduced when, under one reading, all four differences have the stated direction and P < 0.05\n    (P < 0.01 for onset time); partially reproduced when two or three do.\n- id: supp3-foxp2\n  statement: CT L6A PCs are FoxP2-positive and CC PCs FoxP2-negative, and M4 receptor-positive\n    neurons in L6A are FoxP2-negative.\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraphs 3 and 4;\n    Supplementary Figure 3\n  quote: We found that CT L6A PCs were FoxP2-positive, while CC PCs are FoxP2-negative ( Supplementary\n    Figure 3 A,B ) ... We found that M 4 R-positive neurons were FoxP2-negative, while virtually no\n    FoxP2-positive neuron expressed M 4 Rs\n  criterion: Immunofluorescence images (n = 14 recorded neurons for FoxP2). Reproduced when every\n    recorded cell with a FoxP2 image and a class has FoxP2 positive for CT and negative for CC, and\n    the M4 and FoxP2 co-staining shows no or almost no double-labelled cell. Positivity is judged by\n    eye from the images, as the paper does not give a threshold.\n- id: fig2c-cc-hyperpolarized-30um\n  statement: 30 uM ACh hyperpolarizes CC L6A PCs by -1.76 +- 4.28 mV (from -61.9 +- 5.6 to -63.6 +-\n    7.0 mV, n = 35).\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraph 4; Figure 2C\n  quote: CC L6A PCs showed a hyperpolarizing response with a mean amplitude of −1.76 ± 4.28 mV (from\n    −61.9 ± 5.6 to −63.6 ± 7.0 mV; P < 0.05, n = 35)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 0.019\n    n: 35 CC neurons\n  expected:\n  - quantity: mean change in Vm, CC\n    value: -1.76\n    tolerance: 4.28\n    unit: mV\n  - quantity: Vm control, CC\n    value: -61.9\n    tolerance: 5.6\n    unit: mV\n  - quantity: Vm in ACh, CC\n    value: -63.6\n    tolerance: 7.0\n    unit: mV\n  depends_on:\n  - fig2-class-counts\n  criterion: CC cells with bath 30 uM ACh, control against ACh resting potential, Wilcoxon\n    signed-rank test (Figure 2C legend), under the window and sidedness readings of the opening\n    comment. Reproduced when, under one reading, the mean change is negative, the three values are\n    within tolerance and P < 0.05.\n- id: fig2c-ct-depolarized-30um\n  statement: 30 uM ACh depolarizes CT L6A PCs without exception, by +11.4 +- 4.6 mV (from -70.3 +-\n    5.1 to -58.8 +- 7.4 mV, n = 14).\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraph 4; Figure 2C\n  quote: In contrast, ACh (30 μM) induced a strong depolarization with a mean amplitude of +11.4 ±\n    4.6 mV (from −70.3 ± 5.1 to −58.8 ± 7.4 mV; P < 0.001, n = 14) in CT PCs without exception\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 6.1e-5\n    n: 14 CT neurons\n  expected:\n  - quantity: mean change in Vm, CT\n    value: 11.4\n    tolerance: 4.6\n    unit: mV\n  - quantity: Vm control, CT\n    value: -70.3\n    tolerance: 5.1\n    unit: mV\n  - quantity: Vm in ACh, CT\n    value: -58.8\n    tolerance: 7.4\n    unit: mV\n  depends_on:\n  - fig2-class-counts\n  criterion: As fig2c-cc-hyperpolarized-30um, for CT cells. Reproduced when, under one reading, every\n    CT cell depolarizes, the three values are within tolerance and P < 0.001. The printed P = 6.1e-5\n    is the smallest exact one-sided p for n = 14.\n- id: fig2d-response-vs-axon-span\n  statement: The ACh-induced change in membrane potential is strongly correlated with the horizontal\n    axonal field span across the two L6A PC types.\n  source: Results, Cholinergic Responses in L6A PCs Are Cell-Type Specific, paragraph 4; Figure 2D\n  quote: In Fig. 2 D , ACh-induced membrane potential changes are plotted against the horizontal\n    axonal field span revealing a strong correlation between axonal morphology and cholinergic\n    response for the two L6A PC types\n  depends_on:\n  - fig2c-cc-hyperpolarized-30um\n  - fig2c-ct-depolarized-30um\n  criterion: Cells with both a 30 uM ACh response and a reconstruction (legend, 27 CC and 13 CT). The\n    paper reports no coefficient or test. Readings are (a) Spearman and (b) Pearson correlation over\n    all cells pooled. Reproduced when, under one reading, the correlation is negative (wider axonal\n    span, more hyperpolarized) with P < 0.05, the Methods' level. \"Strong\" is not quantified; the\n    coefficient is reported.\n- id: fig3a-atropine-30um-no-effect\n  statement: In 200 nM atropine, 30 uM ACh has no effect on the membrane potential of CC (n = 5) or\n    CT (n = 5) PCs.\n  source: Results, CT PCs Are Selectively Activated by High Concentrations of ACh via a4b2 nAChRs,\n    paragraph 1; Figure 3A\n  quote: Under this condition, 30 μM ACh had no effect on both CC and CT PCs ( P > 0.05 for CC cells,\n    n = 5; P > 0.05 for CT cells, n = 5; Fig. 3 A )\n  statistics:\n  - about: CC\n    test: Wilcoxon signed-rank test\n    p: 0.188\n    n: 5 CC neurons\n  - about: CT\n    test: Wilcoxon signed-rank test\n    p: 0.0625\n    n: 5 CT neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: A claim of absence, judged on the paper's test, the Wilcoxon signed-rank test at P <\n    0.05 on control against ACh resting potential, in each class. The printed P = 0.188 for n = 5 is\n    an exact two-sided value, so the test is run exact two-sided. Reproduced when neither class gives\n    P < 0.05; not reproduced when either does. The mean change in each class is reported.\n- id: fig3b-ct-depolarized-1mm\n  statement: In 200 nM atropine, 1 mM ACh depolarizes CT PCs by 7.7 +- 3.0 mV (n = 12).\n  source: Results, CT PCs Are Selectively Activated by High Concentrations of ACh via a4b2 nAChRs,\n    paragraph 1; Figure 3B\n  quote: application of 1 mM ACh, however, strongly depolarized CT PCs by 7.7 ± 3.0 mV ( P < 0.001, n\n    = 12)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 0.0002\n    n: 12 CT neurons\n  expected:\n    quantity: depolarization to 1 mM ACh in ATRO, CT\n    value: 7.7\n    tolerance: 3.0\n    unit: mV\n  depends_on:\n  - fig2-class-counts\n  criterion: Bath 1 mM ACh for 50 s (legend) in 200 nM ATRO, control against ACh resting potential,\n    Wilcoxon signed-rank test, under the window and sidedness readings of the opening comment (the\n    printed P = 0.0002 is the smallest exact one-sided p for n = 12). Reproduced when, under one\n    reading, the mean change is within tolerance and P < 0.001.\n- id: fig3b-cc-no-response-1mm\n  statement: In 200 nM atropine, 1 mM ACh produces no response in CC PCs (n = 5).\n  source: Results, CT PCs Are Selectively Activated by High Concentrations of ACh via a4b2 nAChRs,\n    paragraph 1; Figure 3B\n  quote: while CC PCs showed no response ( P > 0.05, n = 5; Fig. 3 B )\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 0.156\n    n: 5 CC neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: A claim of absence, judged on the paper's test, the Wilcoxon signed-rank test at P <\n    0.05 on control against ACh resting potential. The printed P = 0.156 for n = 5 is an exact\n    one-sided value, so the test is run exact one-sided in the direction of the observed mean change\n    (two-sided shown as a variant). Reproduced when P >= 0.05; not reproduced otherwise. The mean\n    change is reported.\n- id: fig3c-nicotinic-ec50\n  statement: The nicotinic ACh response of CT PCs (in 200 nM atropine) has an EC50 of 1.2 +- 0.3 mM\n    (n = 5), about two orders of magnitude above the muscarinic EC50s.\n  source: Results, CT PCs Are Selectively Activated by High Concentrations of ACh via a4b2 nAChRs,\n    paragraph 1; Figure 3C\n  quote: A fit of dose–response relationship to the Hill equation gave an EC 50 of 1.2 ± 0.3 mM ( n\n    = 5) for the nicotinic ACh response ( Fig. 3 C )\n  expected:\n    quantity: nicotinic EC50, CT PCs\n    value: 1.2\n    tolerance: 0.3\n    unit: mM\n  criterion: Hill fit as in fig1ij-muscarinic-ec50, with its three readings (fit to means, mean of\n    per-cell fits, pooled points). Reproduced when, under one reading, the EC50 is within tolerance.\n- id: fig3d-dhbe-blocks-nicotinic\n  statement: The depolarization of CT PCs by 1 mM ACh in atropine is blocked by the a4b2 nAChR\n    antagonist DHbE (10 uM).\n  source: Results, CT PCs Are Selectively Activated by High Concentrations of ACh via a4b2 nAChRs,\n    paragraph 2; Figure 3D\n  quote: In the presence of DHßE (10 μM), a nicotinic antagonist specific for α 4 β 2 * nAChRs, the\n    ACh-dependent DP in CT PCs was eliminated\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 0.0078\n    n: 7 CT neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: Depolarization to 1 mM ACh in ATRO alone against in ATRO with DHbE, paired, Wilcoxon\n    signed-rank test (legend). The printed P = 0.0078 is the smallest exact one-sided p for n = 7.\n    Reproduced when, under a sidedness reading, the depolarization is smaller with DHbE in every\n    cell or with P < 0.05.\n- id: fig4b-cc-mepsc-frequency-down\n  statement: 30 uM ACh decreases the mEPSC frequency of CC L6A PCs from 2.8 +- 0.8 to 2.2 +- 1.0 Hz\n    (n = 7), and this is reversed by the M4 antagonist tropicamide (2.2 +- 1.0 to 2.8 +- 1.0 Hz).\n  source: Results, ACh Differentially Modulate Miniature Spontaneous Activity of CC and CT L6A PCs,\n    paragraph 2; Figure 4A,B\n  quote: The frequency but not the amplitude of mEPSCs in CC L6A PCs decreased significantly in the\n    presence of 30 μM ACh (2.8 ± 0.8 vs. 2.2 ± 1.0 Hz; n = 7, P < 0.01), an effect that was blocked\n    by the M 4 Rs antagonist TRO (2.2 ± 1.0 vs. 2.8 ± 1.0 Hz; n = 7, P < 0.01)\n  statistics:\n  - about: control against ACh\n    test: Wilcoxon signed-rank test\n    p: 0.01\n    p_relation: \"<\"\n    n: 7 CC neurons\n  - about: ACh against ACh with TRO\n    test: Wilcoxon signed-rank test\n    p: 0.01\n    p_relation: \"<\"\n    n: 7 CC neurons\n  expected:\n  - quantity: mEPSC frequency control, CC\n    value: 2.8\n    tolerance: 0.8\n    unit: Hz\n  - quantity: mEPSC frequency ACh, CC\n    value: 2.2\n    tolerance: 1.0\n    unit: Hz\n  - quantity: mEPSC frequency ACh and TRO, CC\n    value: 2.8\n    tolerance: 1.0\n    unit: Hz\n  depends_on:\n  - fig2-class-counts\n  criterion: mEPSCs at -70 mV in 0.5 uM TTX and 10 uM gabazine, detected with SpAcAn at a 5 pA\n    threshold with no filtering (Methods); frequency is events over the analysed time in each\n    condition, whose window is open (opening comment). Wilcoxon signed-rank tests (legend). With n =\n    7, P < 0.01 needs every cell to change in the same direction under an exact two-sided test, or\n    at most one smaller rank against under one-sided. Reproduced when, under a sidedness reading,\n    the three means are within tolerance and both tests give P < 0.01 in the stated directions;\n    partially reproduced when both give P < 0.05.\n- id: fig4c-cc-mepsc-amplitude-unchanged\n  statement: ACh does not change the mEPSC amplitude of CC L6A PCs, nor does tropicamide added to\n    ACh.\n  source: Results, ACh Differentially Modulate Miniature Spontaneous Activity of CC and CT L6A PCs,\n    paragraph 2; Figure 4C\n  quote: The frequency but not the amplitude of mEPSCs in CC L6A PCs decreased significantly\n  statistics:\n  - about: control against ACh\n    test: Wilcoxon signed-rank test\n    p: 0.8125\n    n: 7 CC neurons\n  - about: ACh against ACh with TRO\n    test: Wilcoxon signed-rank test\n    p: 0.9375\n    n: 7 CC neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: A claim of absence, judged on the paper's test, the Wilcoxon signed-rank test at P <\n    0.05 on mean mEPSC amplitude per cell, control against ACh and ACh against ACh with TRO, exact\n    two-sided (the printed values fit it). Reproduced when neither gives P < 0.05. The mean changes\n    are reported.\n- id: fig4e-ct-mepsc-frequency-up\n  statement: 30 uM ACh increases the mEPSC frequency of CT L6A PCs from 0.95 +- 0.36 to 2.12 +- 0.68\n    Hz (n = 7), and DHbE returns it to control level (1.01 +- 0.55 Hz).\n  source: Results, ACh Differentially Modulate Miniature Spontaneous Activity of CC and CT L6A PCs,\n    paragraph 3; Figure 4D,E\n  quote: application of 30 μM ACh significantly decreased the interevent interval of mEPSCs in CT\n    PCs, reflecting an increase in mEPSC frequency (0.95 ± 0.36 vs. 2.12 ± 0.68 Hz; n = 7, P < 0.01)\n    ... In the presence of DHßE, the ACh-induced increase of mEPSCs frequency in CT L6A PCs was\n    reduced to control level (2.12 ± 0.68 vs. 1.01 ± 0.55; n = 7, P < 0.05\n  statistics:\n  - about: control against ACh\n    test: Wilcoxon signed-rank test\n    p: 0.01\n    p_relation: \"<\"\n    n: 7 CT neurons\n  - about: ACh against ACh with DHbE\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 7 CT neurons\n  expected:\n  - quantity: mEPSC frequency control, CT\n    value: 0.95\n    tolerance: 0.36\n    unit: Hz\n  - quantity: mEPSC frequency ACh, CT\n    value: 2.12\n    tolerance: 0.68\n    unit: Hz\n  - quantity: mEPSC frequency ACh and DHbE, CT\n    value: 1.01\n    tolerance: 0.55\n    unit: Hz\n  depends_on:\n  - fig2-class-counts\n  criterion: As fig4b-cc-mepsc-frequency-down, for CT cells with ACh and then ACh with 10 uM DHbE.\n    The text gives P < 0.05 for the DHbE comparison and the Figure 4E legend marks P < 0.01; the\n    text's bound is used. Reproduced when, under a sidedness reading, the three means are within\n    tolerance, control against ACh gives P < 0.01 and ACh against ACh with DHbE gives P < 0.05, in\n    the stated directions.\n- id: fig4f-ct-mepsc-amplitude-unchanged\n  statement: The mEPSC amplitude of CT L6A PCs is not changed by ACh, nor by DHbE added to ACh.\n  source: Results, ACh Differentially Modulate Miniature Spontaneous Activity of CC and CT L6A PCs,\n    paragraph 3; Figure 4F\n  quote: while the mEPSc amplitude remained unaffected\n  statistics:\n  - about: control against ACh\n    test: Wilcoxon signed-rank test\n    p: 0.4258\n    n: 7 CT neurons\n  - about: ACh against ACh with DHbE\n    test: Wilcoxon signed-rank test\n    p: 0.0781\n    n: 7 CT neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: A claim of absence, as fig4c-cc-mepsc-amplitude-unchanged, for CT cells (exact\n    two-sided; P = 0.0781 for n = 7 is a two-sided value). Reproduced when neither comparison gives\n    P < 0.05.\n- id: ct-mepsc-atropine-no-effect\n  statement: Atropine does not affect the mEPSC frequency of CT L6A PCs.\n  source: Results, ACh Differentially Modulate Miniature Spontaneous Activity of CC and CT L6A PCs,\n    paragraph 3\n  quote: Because ATRO did not affect the mEPSC frequency, we argued that the cholinergic effects on\n    spontaneous mEPSCs in CT L6A PCs were not mediated by mAChRs\n  depends_on:\n  - fig2-class-counts\n  criterion: The paper shows no data, n or test for this. A claim of absence, judged on the Methods'\n    paired test, the Wilcoxon signed-rank test at P < 0.05 (exact two-sided), on mEPSC frequency of\n    CT cells with ACh against ACh with ATRO, in whatever CT cells the dataset holds with that\n    condition. Reproduced when P >= 0.05; not reproduced otherwise; the change is reported.\n- id: supp4-cc-mepsc-dhbe\n  statement: In CC PCs, adding DHbE to ACh and tropicamide reduces mEPSC frequency without changing\n    mEPSC amplitude (n = 5), so a4b2 nAChRs also take part in the cholinergic modulation of\n    excitatory transmission onto CC PCs.\n  source: Results, ACh Differentially Modulate Miniature Spontaneous Activity of CC and CT L6A PCs,\n    paragraph 2; Supplementary Figure 4\n  quote: Similarly, when DHßE was coapplied with TRO and ACh, a reduction of mEPSC frequency without\n    a change in mEPSC amplitude was observed ( Supplementary Figure 4 )\n  statistics:\n  - about: mEPSC frequency\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 5 CC neurons\n  depends_on:\n  - fig2-class-counts\n  criterion: mEPSC frequency and amplitude under control, ACh, ACh with TRO, and ACh with TRO and\n    DHbE (Supplementary Figure 4). The legend does not say which pair of conditions gives P < 0.05;\n    the text reads as ACh with TRO against ACh with TRO and DHbE, the comparison used. With n = 5\n    an exact two-sided test cannot reach P < 0.05; readings are exact one-sided and normal\n    approximation. Reproduced when, under one reading, frequency falls with DHbE at P < 0.05 and\n    amplitude does not differ at P < 0.05 (two-sided, the absence part judged as written).\n- id: fig5-cc-uepsp-amplitude-down\n  statement: 30 uM ACh decreases the uEPSP amplitude of all connections with a presynaptic CC PC,\n    CC-CC from 0.45 +- 0.32 to 0.19 +- 0.14 mV (n = 20), CC-CT from 0.35 +- 0.22 to 0.19 +- 0.13 mV\n    (n = 5), and CC-interneuron from 0.90 +- 0.90 to 0.52 +- 0.58 mV (n = 9).\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 1; Figure 5D; Supplementary Table 1\n  quote: For CC–CC connections, the uEPSP amplitude decreased from 0.45 ± 0.32 to 0.19 ± 0.14 mV ( n\n    = 20 pairs, P < 0.001), and for CC–CT connections, it changed from 0.35 ± 0.22 to 0.19 ± 0.13 mV\n    ( n = 5 pairs, P < 0.05). For CC–interneuron connections, the mean uEPSP was reduced from 0.90 ±\n    0.90 to 0.52 ± 0.58 mV ( n = 9 pairs, P < 0.05)\n  statistics:\n  - about: CC-CC\n    test: Wilcoxon signed-rank test\n    p: 0.001\n    p_relation: \"<\"\n    n: 20 pairs\n  - about: CC-CT\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 5 pairs\n  - about: CC-interneuron\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 9 pairs\n  expected:\n  - quantity: uEPSP amplitude CC-CC control\n    value: 0.45\n    tolerance: 0.32\n    unit: mV\n  - quantity: uEPSP amplitude CC-CC ACh\n    value: 0.19\n    tolerance: 0.14\n    unit: mV\n  - quantity: uEPSP amplitude CC-CT control\n    value: 0.35\n    tolerance: 0.22\n    unit: mV\n  - quantity: uEPSP amplitude CC-CT ACh\n    value: 0.19\n    tolerance: 0.13\n    unit: mV\n  - quantity: uEPSP amplitude CC-interneuron control\n    value: 0.90\n    tolerance: 0.90\n    unit: mV\n  - quantity: uEPSP amplitude CC-interneuron ACh\n    value: 0.52\n    tolerance: 0.58\n    unit: mV\n  depends_on:\n  - fig2-class-counts\n  criterion: Paired recordings; sweeps aligned to presynaptic AP peaks and averaged; amplitude is the\n    maximum of the mean uEPSP minus the mean baseline (Methods, Data Analysis, after Feldmeyer et al.\n    1999). The baseline window and the sweeps forming each phase are open (opening comment).\n    Wilcoxon signed-rank test per connection type. Reproduced when, under one reading, the six means\n    are within tolerance and the three tests reach their bounds with amplitude reduced; partially\n    reproduced when two of three types do. The CC-CT bound (P < 0.05 at n = 5) is reachable only\n    one-sided or with a normal approximation.\n- id: fig5-cc-ppr-up\n  statement: ACh increases the paired-pulse ratio of CC-CC (1.0 +- 0.4 to 1.5 +- 0.7), CC-CT (1.2 +-\n    0.7 to 2.1 +- 1.6) and CC-interneuron (1.0 +- 0.5 to 1.2 +- 0.5) connections.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 1; Figure 5D; Supplementary Table 1\n  quote: ACh also significantly increased the PPR of CC–CC (1.0 ± 0.4 vs. 1.5 ± 0.7, P < 0.01),\n    CC–CT (1.2 ± 0.7 vs. 2.1 ± 1.6, P < 0.05), and CC–interneuron (1.0 ± 0.5 vs. 1.2 ± 0.5, P <\n    0.01) connections\n  statistics:\n  - about: CC-CC\n    test: Wilcoxon signed-rank test\n    p: 0.01\n    p_relation: \"<\"\n    n: 20 pairs\n  - about: CC-CT\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 5 pairs\n  - about: CC-interneuron\n    test: Wilcoxon signed-rank test\n    p: 0.01\n    p_relation: \"<\"\n    n: 9 pairs\n  expected:\n  - quantity: PPR CC-CC control\n    value: 1.0\n    tolerance: 0.4\n  - quantity: PPR CC-CC ACh\n    value: 1.5\n    tolerance: 0.7\n  - quantity: PPR CC-CT control\n    value: 1.2\n    tolerance: 0.7\n  - quantity: PPR CC-CT ACh\n    value: 2.1\n    tolerance: 1.6\n  - quantity: PPR CC-interneuron control\n    value: 1.0\n    tolerance: 0.5\n  - quantity: PPR CC-interneuron ACh\n    value: 1.2\n    tolerance: 0.5\n  depends_on:\n  - fig2-class-counts\n  criterion: PPR is the second over the first uPSP amplitude of the mean response to paired APs at 10\n    Hz (Methods). Tests and readings as fig5-cc-uepsp-amplitude-down. Reproduced when, under one\n    reading, the six means are within tolerance and the three tests reach their bounds with PPR\n    increased; partially reproduced when two of three types do.\n- id: fig5e-cc-cv-failure-up\n  statement: After ACh, CC-CC and CC-interneuron connections show an increased CV, and CC-interneuron\n    connections an increased failure rate.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 1; Supplementary Table 1\n  quote: Following the ACh application, CC–CC connections and CC–interneuron connections showed an\n    increase in the CV; at CC–interneuron connections, the failure rate was also significantly\n    increased\n  statistics:\n  - about: CV, CC-CC (Supplementary Table 1)\n    test: Wilcoxon signed-rank test\n    p: 0.001\n    p_relation: \"<\"\n    n: 20 pairs\n  - about: failure rate, CC-CC (Supplementary Table 1)\n    test: Wilcoxon signed-rank test\n    p: 0.001\n    p_relation: \"<\"\n    n: 20 pairs\n  - about: failure rate, CC-interneuron (Supplementary Table 1)\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 9 pairs\n  expected:\n  - quantity: CV CC-CC control\n    value: 0.7\n    tolerance: 0.3\n  - quantity: CV CC-CC ACh\n    value: 0.9\n    tolerance: 0.3\n  - quantity: CV CC-interneuron control\n    value: 0.8\n    tolerance: 0.5\n  - quantity: CV CC-interneuron ACh\n    value: 1.0\n    tolerance: 0.4\n  - quantity: failure rate CC-CC control\n    value: 25.2\n    tolerance: 22.3\n    unit: \"%\"\n  - quantity: failure rate CC-CC ACh\n    value: 56.8\n    tolerance: 29.8\n    unit: \"%\"\n  - quantity: failure rate CC-interneuron control\n    value: 34.3\n    tolerance: 34.8\n    unit: \"%\"\n  - quantity: failure rate CC-interneuron ACh\n    value: 49.3\n    tolerance: 32.5\n    unit: \"%\"\n  depends_on:\n  - fig2-class-counts\n  criterion: CV is the SD over the mean of uEPSP amplitudes; failures are events below 1.5 times the\n    SD of the baseline noise, and the failure rate their percentage (Methods). The text and\n    Supplementary Table 1 differ, as the table marks the CC-CC failure rate as changed (P < 0.001)\n    and does not mark the CC-interneuron CV. Readings are (a) the text's set (CV up in CC-CC and\n    CC-interneuron, failure rate up in CC-interneuron) and (b) the table's set (CV up in CC-CC,\n    failure rate up in CC-CC and CC-interneuron). Wilcoxon signed-rank test at P < 0.05 per\n    measure. Reproduced when, under one reading, every change of its set is an increase at P < 0.05\n    and the means are within tolerance. CC-CT CV and failure rate are reported.\n- id: supp-table1-kinetics-unchanged\n  statement: ACh does not affect uEPSP rise time, latency or decay time at connections with a\n    presynaptic CC or CT PC.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraphs 1 and 2; Supplementary Table 1\n  quote: Other synaptic properties, like rise time, latency, and decay time, were not affected by ACh\n    ( Supplementary Table 1 ) ... No significant differences were detected in rise time, decay time,\n    and latency\n  depends_on:\n  - fig2-class-counts\n  criterion: A claim of absence, judged on the paper's test, the Wilcoxon signed-rank test at P <\n    0.05 (exact two-sided), control against ACh, for rise time, latency and decay time in the four\n    groups of Supplementary Table 1. The definitions are open (opening comment); rise time is read\n    as 20 to 80% of peak, latency as presynaptic AP peak to uEPSP onset, decay time as the time\n    constant of a single exponential fit, the usual definitions of the cited Feldmeyer et al. 1999.\n    Supplementary Table 1 itself marks CC-CC rise time as changed (1.5 +- 0.5 to 1.2 +- 0.6 ms, P <\n    0.01), against the text. Reproduced when no comparison other than CC-CC rise time gives P <\n    0.05; the CC-CC rise time result is reported against both the text and the table.\n- id: fig6-ct-uepsp-enhanced\n  statement: At the seven connections with a presynaptic CT PC (two CT-CT, one CT-CC, four\n    CT-interneuron), 30 uM ACh increases uEPSP amplitude from 0.10 +- 0.08 to 0.15 +- 0.10 mV and\n    reduces the PPR from 3.0 +- 1.7 to 0.8 +- 0.6.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 2; Figure 6D\n  quote: In all synaptic connections established by CT PCs, ACh significantly enhanced the EPSP\n    amplitude (0.10 ± 0.08 vs. 0.15 ± 0.10 mV; n = 7 pairs, P < 0.05) and reduced the PPR (3.0 ±\n    1.7 vs. 0.8 ± 0.6; n = 7 pairs, P < 0.05; Fig. 6 )\n  statistics:\n  - about: uEPSP amplitude\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 7 pairs\n  - about: PPR\n    test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 7 pairs\n  expected:\n  - quantity: uEPSP amplitude CT connections control\n    value: 0.10\n    tolerance: 0.08\n    unit: mV\n  - quantity: uEPSP amplitude CT connections ACh\n    value: 0.15\n    tolerance: 0.10\n    unit: mV\n  - quantity: PPR CT connections control\n    value: 3.0\n    tolerance: 1.7\n  - quantity: PPR CT connections ACh\n    value: 0.8\n    tolerance: 0.6\n  depends_on:\n  - fig2-class-counts\n  criterion: Measures and readings as fig5-cc-uepsp-amplitude-down and fig5-cc-ppr-up, over the seven\n    CT connections pooled. \"In all synaptic connections\" reads as (a) the pooled test or (b) every\n    connection changes in the stated direction. Reproduced when, under one reading of each, the four\n    means are within tolerance and both changes hold at P < 0.05 (pooled) or in every connection.\n- id: fig7ab-tropicamide-blocks-cc\n  statement: At connections with a presynaptic CC PC (n = 6), tropicamide (1 uM) added to ACh fully\n    reverses the ACh-induced fall in uEPSP amplitude (1.0 +- 0.8 to 0.3 +- 0.2 mV in ACh, back to\n    1.0 +- 0.8 mV), and CV and failure rate in ACh with TRO do not differ from control.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 3; Figure 7A,B\n  quote: The EPSP amplitude decreased from 1.0 ± 0.8 to 0.3 ± 0.2 mV during ACh application and fully\n    recovered to 1.0 ± 0.8 mV during coapplication of ACh and TRO. Moreover, TRO also blocked the\n    ACh effects on the CV (0.8 ± 0.2 for control vs. 0.9 ± 0.3 for ACh and TRO; n = 6 pairs, P =\n    0.75) and failure rate (27.0 ± 17.6% for control vs. 26.3 ± 19.6% for ACh and TRO; n = 6 pairs,\n    P = 1.00\n  statistics:\n  - about: CV, control against ACh and TRO\n    test: Wilcoxon signed-rank test\n    p: 0.75\n    n: 6 pairs\n  - about: failure rate, control against ACh and TRO\n    test: Wilcoxon signed-rank test\n    p: 1.0\n    n: 6 pairs\n  expected:\n  - quantity: uEPSP amplitude control\n    value: 1.0\n    tolerance: 0.8\n    unit: mV\n  - quantity: uEPSP amplitude ACh\n    value: 0.3\n    tolerance: 0.2\n    unit: mV\n  - quantity: uEPSP amplitude ACh and TRO\n    value: 1.0\n    tolerance: 0.8\n    unit: mV\n  - quantity: CV control\n    value: 0.8\n    tolerance: 0.2\n  - quantity: CV ACh and TRO\n    value: 0.9\n    tolerance: 0.3\n  - quantity: failure rate control\n    value: 27.0\n    tolerance: 17.6\n    unit: \"%\"\n  - quantity: failure rate ACh and TRO\n    value: 26.3\n    tolerance: 19.6\n    unit: \"%\"\n  depends_on:\n  - fig2-class-counts\n  criterion: Six CC-presynaptic pairs (2 CC-CC, 1 CC-CT, 3 CC-interneuron) with control, ACh, then\n    ACh with TRO. Measures as fig5-cc-uepsp-amplitude-down and fig5e-cc-cv-failure-up. The recovery\n    of amplitude has no test in the paper; it holds when the ACh with TRO mean is within tolerance\n    of control and above the ACh mean in at least five of six pairs (a choice made here). The CV and\n    failure-rate parts are claims of absence judged on the Wilcoxon signed-rank test at P < 0.05,\n    exact two-sided (P = 0.75 and 1.00 fit it). Reproduced when the means are within tolerance, the\n    recovery holds, and neither absence test gives P < 0.05.\n- id: fig7b-tropicamide-ppr-below-control\n  statement: With ACh and tropicamide together, the PPR of CC-presynaptic connections is smaller\n    than in control (1.1 +- 0.3 against 1.3 +- 0.4, n = 6).\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 3; Figure 7B\n  quote: Coapplication of ACh and TRO resulted in a smaller PPR than control (1.1 ± 0.3 vs. 1.3 ±\n    0.4; n = 6 pairs, P < 0.05; Fig. 7 B )\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 6 pairs\n  expected:\n  - quantity: PPR ACh and TRO\n    value: 1.1\n    tolerance: 0.3\n  - quantity: PPR control\n    value: 1.3\n    tolerance: 0.4\n  depends_on:\n  - fig7ab-tropicamide-blocks-cc\n  criterion: Same six pairs. The preceding sentence of the paper says that TRO \"increased\" the PPR,\n    against the numbers given; the claim follows the numbers. Wilcoxon signed-rank test, with the\n    sidedness readings of the opening comment (n = 6 exact two-sided reaches P < 0.05 only when all\n    six pairs fall). Reproduced when, under one reading, both means are within tolerance and the PPR\n    is lower with ACh and TRO at P < 0.05.\n- id: supp5-cc-ct-pair-pir-tro\n  statement: In one CC-CT pair, the ACh-induced reduction of release recovers only when tropicamide\n    is added with pirenzepine, not with pirenzepine alone.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 3; Supplementary Figure 5\n  quote: The ACh-induced reduction in synaptic release probability recovered only after coapplication\n    of TRO together with PIR but not when PIR (0.5 μM) was applied alone ( Supplementary Figure 5 )\n  criterion: A single pair, with phases control, ACh, ACh with PIR, ACh with PIR and TRO\n    (Supplementary Figure 5B). Reproduced when the mean first uEPSP amplitude in ACh with PIR stays\n    below half of the way back from the ACh level to control, and in ACh with PIR and TRO returns to\n    at least half of the way (the one-half mark is a choice made here; the paper gives none). The\n    phase means and PPRs are reported.\n- id: fig7c-dhbe-blocks-ct-enhancement\n  statement: At connections with a presynaptic CT PC (n = 4), DHbE blocks the ACh-induced increase of\n    uEPSP amplitude and decrease of PPR, while pirenzepine and MLA have no effect, so the\n    enhancement is mediated by presynaptic a4b2 nAChRs.\n  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but\n    an Increase in CT PCs, paragraph 4; Figure 7C\n  quote: While PIR and MLA had no effect, DHßE blocked the increase of EPSP amplitude and the decrease\n    of PPR ( Fig. 7 C )\n  statistics:\n  - about: ACh against ACh with DHbE, first uEPSP amplitude and PPR\n    test: paired Student's t-test\n    p: 0.05\n    p_relation: \"<\"\n    n: 4 pairs\n  depends_on:\n  - fig6-ct-uepsp-enhanced\n  criterion: CT-presynaptic pairs with ACh then ACh with 10 uM DHbE, paired Student's t-test (legend,\n    and Methods for n = 4). The legend does not say which comparison is starred; readings are (a)\n    ACh against ACh with DHbE and (b) control against ACh. Reproduced when, under one reading,\n    amplitude falls and PPR rises with DHbE (from the ACh level) at P < 0.05 for both. The PIR and\n    MLA parts have no n, data or test in the paper; they are reported where the dataset holds those\n    conditions, judged as claims of absence with the paired test at P < 0.05 (paired t-test when n\n    = 4, Wilcoxon otherwise).\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/yang-2019.yaml paper/10.1093-cercor-bhz324.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "rather\|—" claims/yang-2019.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/yang-2019.yaml'));c=d['claims']
print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"; git status --short
```

```
33 22 32 16
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/yang-2019.yaml
?? scripts
```

**Agent**

I wrote `claims/yang-2019.yaml`. The quote checker passes it: 33 claims, 33 quotes, 45 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC7233001). It has the main text, Methods and figure legends, plus the supplementary .docx, which holds Supplementary Table 1 and the legends of Supplementary Figures 1 to 5. Nothing the claims needed was missing. There was no PDF and I read no figures. The paper links no code: it names only its own Igor Pro macros and the SpAcAn tool, so no code was read.

**Claims:** 33, all with quotes and none inferred. 22 have statistics, 32 have criteria and 16 have expected values. Tolerances are the paper's stated SDs. Where an SD is larger than the mean (for example −1.76 ± 4.28 mV), the direction of the change and the paper's test decide the claim. The dataset's archive record also names three other papers from the same lab, so which experiments it holds, including whether it has morphology or staining, is left for the author to find. Each cell's CC or CT class has to come from the dataset's labels or reconstructions, never from its ACh response, which would make the claims circular.

**Details the paper leaves open, with the readings named:**
- **Wilcoxon sidedness:** the paper never says. Its printed exact p-values mix both kinds: 0.0078 (n=7), 0.156 (n=5), 6.1e-5 (n=14) and 0.0002 (n=12) are only possible one-sided, while 0.188 (n=5) and 0.0781 (n=7) are two-sided. The readings are exact two-sided and exact one-sided. With n = 5, a two-sided exact test cannot reach P < 0.05, so for those claims a normal approximation is added as a third reading. Absence claims use the sidedness that the printed p-value shows, where it can be told.
- **Control and ACh windows:** the readings are the steady-state mean against the peak change.
- **Hill fits for the EC50s:** a fit to the mean at each concentration, the mean of per-cell fits, or one fit to all points pooled.
- **Figure 1G,H Mann–Whitney comparisons:** response amplitudes without against with the antagonist, or the percentage remaining against 100%.
- **Morphology sample:** the legend gives 21 CC and 54 CT cells; the text gives 31 and 74.
- **CV and failure rate:** the text and Supplementary Table 1 name different significant changes (the table marks the CC–CC failure rate but not the CC–interneuron CV). Both sets are readings.
- **Synaptic kinetics:** the text says ACh does not affect them, but Supplementary Table 1 marks the CC–CC rise time at P < 0.01. Rise time, latency and decay are not defined, so the usual definitions from the cited Feldmeyer et al. 1999 are used.
- **Intrinsic properties:** the current for the spike train is not stated. The readings are the first step with at least 11 spikes, or rheobase +100 pA.
- **Figure 2D correlation:** Spearman or Pearson, with no coefficient given.
- **"In all connections" (Figure 6):** a pooled test, or every connection changing in the stated direction.
- **Figure 7C:** which comparison is starred.
- **Supplementary Figure 4:** which pair of conditions gives P < 0.05.
- **Mixed-up text:**
  - The paper says tropicamide "increased" the PPR, but its numbers show a decrease; the claim follows the numbers.
  - For the CT DHβE comparison the text gives P < 0.05 and the Figure 4E legend P < 0.01; the text's bound is used.
- **Thresholds I set myself:** the paper gives none for these, and each is labelled in its criterion as a choice made here. They cover persistence and monophasic responses, recovery under tropicamide, and the single pair in Supplementary Figure 5.

**Stated without data:** three findings have no n, data or test in the paper: that atropine has no effect on CT mEPSC frequency, and that pirenzepine and MLA have no effect on CT synapses. Each is judged by the Methods' paired test on whatever cells the dataset holds for that condition.

## End of run

19 turns, 5 minutes, $1.73 at API prices, result: success.
