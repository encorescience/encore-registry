# vitale-2021 · claims · run 48180086225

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

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnagi.2021.668948.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnagi.2021.668948.txt",
 "offset": 312
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/vitale-2021.yaml 2>/dev/null; grep -l "archive: ebrains" claims/*.yaml | head -3; grep -rn "YJFW-HPY" --include=*.yaml --include=*.json -l . | head; sed -n 1,80p tools/claims_check.py | head -80
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnagi.2021.668948
title: Analysis of Age-Dependent Alterations in Excitability Properties of CA1 Pyramidal Neurons in an
  APPPS1 Model of Alzheimer’s Disease
datasets:
- archive: ebrains
  id: yjfw-hpy
  relation: primary
claims/nagelhus-2023.yaml
grep: ./.mcp.json: Permission denied
./targets/ebrains_choices.yaml
./targets/ebrains.json
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B2 -A12 "yjfw-hpy" targets/ebrains.json | head -60; sed -n 1,40p claims/nagelhus-2023.yaml
```

```
15719-  },
15720-  {
15721:   "id": "yjfw-hpy",
15722-   "kg_id": "bd5f91ff-e829-4b85-92eb-fc56991541f1",
15723-   "name": "Excitability profile of CA1 pyramidal neurons in APPPS1 Alzheimer disease mice and control littermates",
15724-   "url": "https://search.kg.ebrains.eu/instances/bd5f91ff-e829-4b85-92eb-fc56991541f1",
15725:   "doi": "10.25493/YJFW-HPY",
15726-   "published_version": "v1",
15727-   "latest": true,
15728-   "versions": [
15729:    "10.25493/YJFW-HPY"
15730-   ],
15731-   "released": "2020-04-21",
15732-   "license": "Creative Commons Attribution 4.0 International",
15733-   "description": "In this study we analyzed the intrinsic electrophysiological properties of CA1 excitatory hippocampal neurons in a mouse model of Alzheimer’s Disease (AD) at two age points: a presymptomatic age (3-4 months) and a symptomatic age: (9-10 months). At this latter age, this APPPS1 model harbors amyloid plaques and hippocampus-dependent cognitive alterations. Little is known about the excitability alterations in the hippocampus that correlate to these cognitive deficits. Using patch clamp electrophysiology we recorded CA1 pyramidal neurons from control littermates (Wild types) and APPPS1 slices of hippocampus at these two age points.",
15734-   "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/pc0a33-ext-d000001_ADNeuronModel_pub/HBP-DataDescriptor_ADNeuronModel_v2.pdf",
15735-   "asset_count": 78,
15736-   "size_gb": 0.0956,
15737-   "data_standards": [
15738-    "ABF",
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 30 https://humanbrainproject.github.io/hbp-bsp-live-papers/2021/vitale_et_al_2021/vitale_et_al_2021.html | sed 's/<[^>]*>/ /g' | tr -s ' \n' | head -c 5000; echo; curl -sL -m 30 "https://modeldb.science/api/v1/models/266848" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 -o m.zip "https://modeldb.science/download/266848" ; file m.zip; unzip -o -q m.zip -d m266848 && find m266848 -type f | head -50; curl -sL -m 30 https://raw.githubusercontent.com/HumanBrainProject/hbp-bsp-live-papers/master/2021/vitale_et_al_2021/vitale_et_al_2021.html | sed 's/<[^>]*>/ /g' | tr -s ' \n' | head -c 4000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && sed 's/<[^>]*>/ /g' m266848/Vitale2021_modelDB/readme.htm | tr -s ' \n' | head -c 1500; echo; head -40 m266848/Vitale2021_modelDB/Figure3D.hoc; curl -sL -m 30 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/contents/2021/vitale_et_al_2021" | grep -E '"(name|sha)"' | head; curl -sL -m 30 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/commits?path=2021/vitale_et_al_2021&per_page=1" | grep -m1 '"sha"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 30 https://raw.githubusercontent.com/HumanBrainProject/hbp-bsp-live-papers/master/2021/vitale_et_al_2021/vitale_et_al_2021.html -o lp.html; wc -c lp.html; grep -oE '(href|src)="[^"]+"' lp.html | sort -u | head -40; grep -oiE '[^<>]{0,80}(feature|efel|config|json)[^<>]{0,80}' lp.html | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && cat lp.html; echo; curl -sL -m 30 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/git/trees/master?recursive=1" | grep -i vitale | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 30 "https://validation-v2.brainsimulation.eu/livepapers-published/3dce6a30-b879-4393-9c38-2f5906f949ad" | head -c 4000; echo; curl -sL -m 30 "https://live-papers.brainsimulation.eu/api/livepapers-published/3dce6a30-b879-4393-9c38-2f5906f949ad" | head -c 300
```

Result: the fetched text is not kept.

**Agent**

The live paper's page redirects to a JS app I can't reach. ModelDB 266848 holds only the I_h model and the Figure 3D simulation. Next I'll check eFEL's definitions of the features the paper names.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --depth 1 https://github.com/BlueBrain/eFEL efel && cd efel && git log -1 --format='%H %cd' && grep -rn -i -A12 "^AP_width$\|^AP1_width\|^time_constant$\|^sag_amplitude$\|^spike_half_width$\|^spike_count$\|^inv_first_ISI\|^mean_frequency$\|^ohmic_input_resistance$" docs/source/eFeatures.rst | head -200
```

```
1b6c129dd0de1e782ee70777a92d642898af28b5 Wed Feb 26 13:49:38 2025 +0100
130:inv_first_ISI, inv_second_ISI, inv_third_ISI, inv_fourth_ISI, inv_fifth_ISI, inv_last_ISI
131-~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
132-
133-`ISI Python efeature`_ : 1.0 over first/second/third/fourth/fith/last ISI; returns 0 when no ISI
134-
135-- **Required features**: peak_time (ms)
136-- **Units**: Hz
137-- **Pseudocode**: ::
138-
139-    all_isi_values_vec = numpy.diff(peak_time)
140-
141-    if len(all_isi_values_vec) > 0:
142-        inv_first_ISI = 1000.0 / all_isi_values_vec[0]
--
321:spike_count
322-~~~~~~~~~~~
323-
324-`Python efeature`_ : Number of spikes in the trace, including outside of stimulus interval
325-
[... 79 more lines not kept]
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

**Agent**

Now I have the paper, supplement and code. One check remains: whether Table S1 (ELISA) in the supplement docx is only an image.

**Agent calls Bash**

```bash
unzip -l paper/10.3389-fnagi.2021.668948.supp-Table_1.docx | grep -i media; unzip -p paper/10.3389-fnagi.2021.668948.supp-Table_1.docx word/document.xml | sed 's/<[^>]*>/ /g' | tr -s ' ' | head -c 600
```

Result: not kept, because it reads the paper's text.

**Agent**

Table S1 (ELISA statistics) is an image inside the docx. I'll convert it so I can read it.

**Agent calls Bash**

```bash
cd $TMPDIR && unzip -o -q paper/10.3389-fnagi.2021.668948.supp-Table_1.docx -d supp && python -c "
from PIL import Image
im=Image.open('supp/word/media/image1.tif');print(im.size);im.convert('RGB').save('t1.png')"; unzip -p paper/10.3389-fnagi.2021.668948.supp-Table_1.docx word/_rels/document.xml.rels | tr '>' '>\n' | grep -o 'Id="rId[0-9]*"[^>]*media[^"]*"'; unzip -p paper/10.3389-fnagi.2021.668948.supp-Table_1.docx word/document.xml | grep -o 'r:embed="rId[0-9]*"'; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && (which convert magick tiffcp tiff2png ffmpeg; python -c "import imageio" ; python -c "import cv2") 2>&1 | head;
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import imageio
ModuleNotFoundError: No module named 'imageio'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import cv2
ModuleNotFoundError: No module named 'cv2'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv pv >/dev/null && pv/bin/pip -q install pillow 2>&1 | tail -1; pv/bin/python -c "
from PIL import Image
im=Image.open('supp/word/media/image1.tif');print(im.size);im.convert('RGB').save('t1.png')"
```

```
[notice] To update, run: /tmp/claude-1001/pv/bin/python -m pip install --upgrade pip
(689, 837)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t1.png"
}
```

Result: no output.

**Agent**

Table S1 is readable from the image. Now a quick look at the ModelDB files for the I_h parameters, then I'll write the file.

**Agent calls Bash**

```bash
cd $TMPDIR/m266848/Vitale2021_modelDB && sed -n 40,200p Figure3D.hoc; grep -n -i "kl\|vhalf\|a0t\|zetat\|gmt\|PARAMETER" -A0 h.mod | head -30; head -3 trace_WT10m_50.txt; wc -l trace_*.txt
```

```
proc value() {
	peack_cond= 1.3e-5
}

value()

proc def(){ 

//******AXON************
gpas_all=testcell.axon.g_pas
epas_all=testcell.axon.e_pas
Ra_somaaxon=testcell.axon.Ra


//******DEND-BASAL************
gpas_all=testcell.dend.g_pas
Ra_dend=testcell.dend.Ra
epas_all=testcell.dend.e_pas
peack_cond=testcell.dend.ghdbar_hd

[... 170 more lines not kept]
```

**Agent**

Writing the claims file now: about 30 claims covering Figures 1 to 6, Tables 2 and 3, and the supplementary tables.

**Agent calls Write**

```json
{
 "file_path": "claims/vitale-2021.yaml",
 "content": "# Claims for Vitale, Salgueiro-Pereira, Lupascu, Willem, Migliore, Migliore & Marie (2021),\n# \"Analysis of Age-Dependent Alterations in Excitability Properties of CA1 Pyramidal Neurons in an\n# APPPS1 Model of Alzheimer's Disease\", Front. Aging Neurosci. 13, 668948, on EBRAINS dataset\n# 10.25493/YJFW-HPY (\"Excitability profile of CA1 pyramidal neurons in APPPS1 Alzheimer disease mice\n# and control littermates\").\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read: the version of record (open access), from Europe PMC (PMC8230571, JATS), as extracted\n# to paper/10.3389-fnagi.2021.668948.txt: main text, Methods, figure and table legends, Tables 1 to 3,\n# and the Supplementary Material (Table_1.docx, holding Supplementary Tables S1 to S4 and the\n# Supplementary Figure 1 legend). Supplementary Table S1 (ELISA statistics) is an image in the docx\n# and is empty in the text; it was read from the image (word/media/image1.tif). The figures were not\n# needed; every value used here is printed in the text or in Tables S1 to S4. Supplementary Table 3,\n# cited for the phase-plot dV/dt test, does not hold that test; only the p-values printed in the\n# Results are available for it.\n#\n# Code read. The paper links no analysis code of its own. It names three resources.\n# (1) ModelDB accession 266848 (version 19, 2021-06-09), downloaded from modeldb.science. It holds\n# the I_h model only: h.mod (the I_h mechanism, from Migliore et al. 2018), cell_new.hoc (the\n# reconstructed CA1 morphology fx_CA1_8.CNG.swc), Figure3D.hoc (the WT-10m and AD-10m parameter\n# sets, which match Table 2, with 400 ms somatic steps from 88 ms and I_h density rising\n# sigmoidally along the apical dendrite), and six typical experimental traces (WT-10m and AD-10m at\n# -50, -100 and -150 pA). No 1-month or 4-month parameter sets or traces are there.\n# (2) eFEL (github.com/BlueBrain/eFEL), the feature library the HBP feature extraction tool uses;\n# read at commit 1b6c129 (2025-02-26) for the feature definitions. The paper does not give the eFEL\n# version or the tool's settings beyond the spike threshold (-10 mV).\n# (3) The EBRAINS live paper page (hbp-bsp-live-papers, 2021/vitale_et_al_2021) is a redirect to\n# a web application that could not be read here; no code was found through it.\n# No code is given for the statistics, the time-constant fit, the phase plots or the\n# classification (done in the Matlab Classification Learner app).\n#\n# Data the paper used, as it reports them. Male APPPS1 mice (human APP KM670/671NL and PS1 L166P\n# under the Thy1 promoter, C57BL/6J background) and WT male littermates at three ages, 1 month (3-4\n# weeks, labelled 1m), 3-4 months (4m) and 9-10 months (10m). Whole-cell current-clamp recordings\n# of CA1 pyramidal neurons in 250 um horizontal slices of dorsal hippocampus at 32 C (Multiclamp\n# 700B, Digidata 1440A, pCLAMP 10.2, so ABF files). Cells with a resting potential more positive\n# than -50 mV were excluded. Neurons were held at -65 mV and given 400 ms steps from -200 to +400 pA\n# in 50 pA steps (14 injections, no 0 pA step in the tables). 1200 traces in 92 sets of recordings\n# (one per neuron): WT-1m 14, WT-4m 12, WT-10m 19, AD-1m 11, AD-4m 15, AD-10m 21 neurons, from 10 WT\n# mice (3, 3, 4) and 9 APPPS1 mice (3, 3, 3). Features (14, by eFEL through the HBP tool, spike\n# threshold -10 mV): input resistance, resting membrane potential (measured during the experiment),\n# voltage_base, steady-state voltage, membrane time constant, sag amplitude, minimum voltage between\n# spikes, time to first spike, frequency of the first ISI, first AP width, first AP amplitude,\n# spike count, mean frequency, and instantaneous frequency of the first 10 ISIs at 300 pA. A separate\n# biochemistry cohort (hippocampi of 4 AD-1m, 6 AD-4m, 5 AD-10m and 4 WT-10m mice) gave the Abeta\n# immunoblots and ELISA of Figure 1. The dataset's description on EBRAINS names only the 3-4 month\n# and 9-10 month ages and patch-clamp recordings; whether it holds the 1-month recordings, the\n# resting potentials or holding currents, or any biochemistry is the author's to find.\n#\n# Method details used by several criteria, from the paper, and the details it leaves open.\n# - Unit and groups. One value per neuron per feature and current; WT and AD compared separately\n#   at each age and each current, with no correction for multiple comparisons (Methods,\n#   Statistical Analysis). Values in Tables S2 to S4 are printed as mean plus or minus a spread the\n#   paper does not name (with these n it is most likely the SEM); the tolerances below use it, as\n#   the paper's stated spread. Open, cannot change a test outcome: whether a neuron with more than\n#   one trace at a current is averaged (the counts, 1200 traces for 92 neurons and 14 currents,\n#   suggest about one trace each); the standard choice is the mean over its traces.\n# - The paper's per-comparison test (Methods, Statistical Analysis). \"a student t-test\" in the great\n#   majority of cases, and a Mann-Whitney rank-sum test for samples that were not normally\n#   distributed, p <= 0.05 significant. The normality test is not named, nor which comparisons used\n#   which test (Sigmaplot v13.0 or Graphprism). Readings for a claim of difference: (a) two-sided\n#   Student's t-test (equal variances) for every comparison; (b) the t-test unless a Shapiro-Wilk\n#   test (the normality test Sigmaplot runs by default, an assumption) rejects normality at 0.05 in\n#   either group, then a two-sided Mann-Whitney test. A difference is reproduced when it holds\n#   under either reading. A claim of absence is judged on reading (b), the one written in the\n#   Methods, except where the Results name the t-test; the other is shown as a variant.\n# - Features. eFEL with Threshold -10 mV (Methods, Feature Extraction), stimulus start and end\n#   from the 400 ms step. Spike features of the \"first AP\" use the first spike of the step.\n#   Neurons with no spike at a current have no AP or ISI features there and are left out of that\n#   comparison (open, a standard choice); spike count counts them as 0.\n#\n# Main numbers are from Tables S2 to S4 (text) and Table 3. Claims on 1-month neurons, the ELISA and\n# immunoblots, and the I_h model fits rest on data the dataset's description does not mention.\nschema_version: 2\npaper: doi:10.3389/fnagi.2021.668948\nclaims:\n- id: fig1b-abeta-load-rises\n  statement: In APPPS1 hippocampi Abeta rises with age. Abeta42 is higher at 4 months than at 1\n    month and much higher at 10 months; Abeta40 rises at 10 months only; Abeta38 does not change.\n  source: Results, paragraph 1 (before the first subsection); Figure 1B and its legend;\n    Supplementary Table S1\n  quote: As expected, the AD-1m did not exhibit any accumulation of Aβ. In AD-4m mice, Aβ load started\n    to rise, especially the Aβ42 form. In AD-10m, there was strong accumulation of Aβ, both of the\n    Aβ40 and Aβ42 forms\n  statistics:\n  - about: Abeta40, AD-10m against AD-1m and AD-4m (printed as p ≤ 0.0001)\n    test: two-way ANOVA (age by Abeta type) with Tukey's multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 4 AD-1m, 6 AD-4m and 5 AD-10m mice\n  - about: Abeta42, AD-4m against AD-1m (printed as p ≤ 0.01)\n    test: two-way ANOVA (age by Abeta type) with Tukey's multiple comparisons\n    p: 0.01\n    p_relation: \"<\"\n    n: 4 AD-1m and 6 AD-4m mice\n  - about: Abeta42, AD-10m against AD-1m and AD-4m (printed as p ≤ 0.0001)\n    test: two-way ANOVA (age by Abeta type) with Tukey's multiple comparisons\n    p: 0.0001\n    p_relation: \"<\"\n    n: 4 AD-1m, 6 AD-4m and 5 AD-10m mice\n  criterion: The paper's test (Methods, Statistical Analysis; Figure 1B legend; Table S1). An\n    ordinary two-way ANOVA of the FA-fraction ELISA values on age (1m, 4m, 10m) and Abeta type\n    (38, 40, 42), then Tukey's test comparing ages within each Abeta type (3 families of 3), alpha\n    0.05. Table S1 (image) gives the Tukey mean differences (younger minus older) as Abeta40 -36.5\n    (1m against 4m, not significant), -349.5 (1m against 10m) and -313 (4m against 10m); Abeta42\n    -212.1, -1183 and -970.5, all significant; Abeta38 none significant. Units are not printed.\n    Reproduced when the same five comparisons are significant, the four others are not, and each\n    significant difference has the printed sign; partially reproduced when the Abeta42 and Abeta40\n    rises at 10 months hold but the Abeta42 rise at 4 months does not.\n- id: fig1a-immunoblot\n  statement: No Abeta is detected by immunoblot in AD-1m or WT-10m hippocampi, while the signal is\n    clearly larger in AD-10m than in AD-4m.\n  source: Figure 1A legend\n  quote: While the increase in hippocampal Aβ is evident from the FA fractions obtained from AD-10m\n    mice compared to AD-4m mice, no signal can be detected in AD-1m mice and WT-10m mice\n  criterion: A qualitative reading of the 2D8 immunoblots of the FA fraction (three mice per\n    group). Reproduced when no Abeta band is seen in AD-1m and WT-10m lanes and the AD-10m bands are\n    stronger than the AD-4m bands. The ELISA of WT-10m was also reported as no Abeta detected (data\n    not shown).\n- id: fig2a-input-resistance-unchanged\n  statement: Input resistance does not differ between WT and AD neurons at any age.\n  source: Results, Membrane Time Constant Is Differentially Affected, paragraph 1; Figure 2A;\n    Supplementary Table S2\n  quote: In both cases, we did not observe significant differences between genotypes in each age\n    group ( p Rin = 0.133, 0.207, and 0.369\n  statistics:\n  - about: 1m\n    test: t-test\n    p: 0.133\n    n: 14 WT and 11 AD neurons\n  - about: 4m\n    test: t-test\n    p: 0.207\n    n: 12 WT and 15 AD neurons\n  - about: 10m\n    test: t-test\n    p: 0.369\n    n: 19 WT and 21 AD neurons\n  expected:\n  - quantity: input resistance WT-1m\n    value: 169\n    tolerance: 16\n    unit: MOhm\n  - quantity: input resistance AD-1m\n    value: 129\n    tolerance: 19\n    unit: MOhm\n  - quantity: input resistance WT-4m\n    value: 131\n    tolerance: 25\n    unit: MOhm\n  - quantity: input resistance AD-4m\n    value: 166\n    tolerance: 15\n    unit: MOhm\n  - quantity: input resistance WT-10m\n    value: 132\n    tolerance: 15\n    unit: MOhm\n  - quantity: input resistance AD-10m\n    value: 114\n    tolerance: 17\n    unit: MOhm\n  criterion: A claim of absence, judged on the test the Results name, a t-test (two-sided Student's)\n    of WT against AD at each age, p <= 0.05. Input resistance as in Figure 2A, method 1 of the\n    Results (Ohm's law from the native resting potential and the holding current needed to bring\n    the neuron to -65 mV, (RMP + 65 mV) divided by the holding current). The unit symbol is lost in\n    the text (\"(G )\"); the values read as MOhm. Method 2 (steady-state hyperpolarization during\n    small negative steps; the Results do not say which steps, so -50 pA and the slope over -200 to\n    -50 pA are both shown) is a variant; the Results say neither showed a difference. Reproduced\n    when no age shows p <= 0.05; the differences are reported either way.\n- id: fig2b-rmp-unchanged\n  statement: Resting membrane potential does not differ between WT and AD neurons at any age.\n  source: Results, Membrane Time Constant Is Differentially Affected, paragraph 1; Figure 2B;\n    Supplementary Table S2\n  quote: p RMP = 0.291, 0.516, and 0.06 after t -test, for 1, 3–4, and 9–10 months respectively\n  statistics:\n  - about: 1m\n    test: t-test\n    p: 0.291\n  - about: 4m\n    test: t-test\n    p: 0.516\n  - about: 10m\n    test: t-test\n    p: 0.06\n  expected:\n  - quantity: RMP WT-1m\n    value: -64.2\n    tolerance: 0.5\n    unit: mV\n  - quantity: RMP AD-1m\n    value: -63.3\n    tolerance: 0.6\n    unit: mV\n  - quantity: RMP WT-4m\n    value: -66.7\n    tolerance: 1.4\n    unit: mV\n  - quantity: RMP AD-4m\n    value: -65.5\n    tolerance: 1.2\n    unit: mV\n  - quantity: RMP WT-10m\n    value: -64.3\n    tolerance: 0.9\n    unit: mV\n  - quantity: RMP AD-10m\n    value: -66.2\n    tolerance: 0.8\n    unit: mV\n  criterion: A claim of absence, judged on a two-sided Student's t-test of WT against AD at each\n    age, p <= 0.05, as the Results name it. The RMP is the native resting potential measured in\n    the experiment without firing (Methods, Electrophysiology). If the dataset does not record it,\n    the claim cannot be tested from the traces (the held baseline is not the RMP). Reproduced when\n    no age shows p <= 0.05.\n- id: fig2e-tau-1m-slower\n  statement: In 1-month APPPS1 mice the membrane time constant is slower (larger) than in WT\n    littermates, at every hyperpolarizing current from -200 to -50 pA.\n  source: Results, Membrane Time Constant Is Differentially Affected, paragraph 1; Figure 2D and 2E;\n    Supplementary Table S2\n  quote: suggest that AD-1m mice exhibited a significantly slower membrane time constant compared to\n    WT-1m littermates\n  statistics:\n  - about: -200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.034\n    n: 14 WT and 11 AD neurons\n  - about: -150 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.004\n  - about: -100 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.009\n  - about: -50 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.039\n  expected:\n  - quantity: time constant WT-1m at -50 pA\n    value: 16.4\n    tolerance: 1.0\n    unit: ms\n  - quantity: time constant AD-1m at -50 pA\n    value: 20.1\n    tolerance: 1.4\n    unit: ms\n  - quantity: time constant WT-1m at -200 pA\n    value: 12.8\n    tolerance: 0.5\n    unit: ms\n  - quantity: time constant AD-1m at -200 pA\n    value: 15.8\n    tolerance: 1.0\n    unit: ms\n  criterion: Time constant per Results (paragraph 1) and Figure 2C legend, a single exponential\n    fitted to the voltage from the start of the current step to the peak of the sag (the voltage\n    minimum), for each of -200, -150, -100 and -50 pA. The fit is open in detail. Readings (a)\n    eFEL's time_constant feature (the HBP tool's feature, which starts the fit where the decay\n    begins and ends it at the flat); (b) a direct fit of V(t) = V_min + A exp(-t/tau) from step\n    onset to the voltage minimum. Tested with the paper's per-comparison test (header). Reproduced\n    when, under one reading and one test reading, AD is significantly slower at all four currents;\n    partially reproduced when it is at one to three currents and slower in mean at all four.\n- id: fig2e-tau-4m\n  statement: In 4-month APPPS1 mice the slowing of the time constant seen at 1 month is gone; the\n    time constant is instead faster than in WT at -50 pA.\n  source: Results, Membrane Time Constant Is Differentially Affected, paragraph 1; Discussion,\n    paragraph 1; Figure 2E; Supplementary Table S2\n  quote: Membrane time constant and AP width were increased in amyloidopathy-free (1 months old) APPS1\n    mice, but then decreased in mice with weak and strong amyloidopathy\n  statistics:\n  - about: -50 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.006\n    n: 12 WT and 15 AD neurons\n  - about: -200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.052\n  - about: -150 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.126\n  - about: -100 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.479\n  expected:\n  - quantity: time constant WT-4m at -50 pA\n    value: 17.4\n    tolerance: 0.8\n    unit: ms\n  - quantity: time constant AD-4m at -50 pA\n    value: 14.1\n    tolerance: 0.7\n    unit: ms\n  criterion: Fit readings as in fig2e-tau-1m-slower, test as in the header. The Results say the\n    alteration \"normalized in AD-4m mice\"; the Discussion and Table S2 say AD-4m is faster, at -50\n    pA only. Reproduced when no current shows AD-4m significantly slower than WT-4m and AD-4m is\n    significantly faster at -50 pA; partially reproduced when no current shows AD slower but the\n    -50 pA difference is not significant.\n- id: fig2e-tau-10m-faster\n  statement: In 10-month APPPS1 mice the membrane time constant is faster (smaller) than in WT\n    littermates, at every hyperpolarizing current from -200 to -50 pA.\n  source: Results, Membrane Time Constant Is Differentially Affected, paragraph 1; Figure 2D and 2E;\n    Supplementary Table S2\n  quote: This alteration normalized in AD-4m mice, and became significantly faster in AD-10m mice,\n    with respect to their aged-matched WT littermates\n  statistics:\n  - about: -200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.01\n    n: 19 WT and 21 AD neurons\n  - about: -150 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.004\n  - about: -100 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.048\n  - about: -50 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.041\n  expected:\n  - quantity: time constant WT-10m at -50 pA\n    value: 17.8\n    tolerance: 0.9\n    unit: ms\n  - quantity: time constant AD-10m at -50 pA\n    value: 15.3\n    tolerance: 0.6\n    unit: ms\n  - quantity: time constant WT-10m at -200 pA\n    value: 13.4\n    tolerance: 0.6\n    unit: ms\n  - quantity: time constant AD-10m at -200 pA\n    value: 11.3\n    tolerance: 0.4\n    unit: ms\n  criterion: Fit readings as in fig2e-tau-1m-slower, test as in the header. Reproduced when, under\n    one fit reading and one test reading, AD-10m is significantly faster at all four currents;\n    partially reproduced when it is at one to three currents and faster in mean at all four.\n- id: fig2e-tau-falls-with-hyperpolarization\n  statement: In every genotype and age the membrane time constant becomes about 20% faster with\n    stronger hyperpolarization, pointing to a hyperpolarization-activated shunting current.\n  source: Results, I h Current Is Affected, paragraph 1; Figure 2E; Supplementary Table S2\n  quote: for all genotypes and ages, the time constant becomes approximately 20% faster with stronger\n    hyperpolarization\n  criterion: Fit readings as in fig2e-tau-1m-slower. For each of the six groups, the mean time\n    constant at -200 pA against that at -50 pA. Table S2's means give reductions of 22% (WT-1m),\n    21% (AD-1m), 32% (WT-4m), 23% (AD-4m), 25% (WT-10m) and 26% (AD-10m); the claim holds inside\n    that range widened by 10% of each bound, 18.9% to 35.2%. Reproduced when, in all six groups,\n    the time constant falls monotonically in mean from -50 to -200 pA and the reduction is inside\n    that range; partially reproduced when it falls in all six but one to two reductions lie\n    outside. Each group's within-neuron change is also given with a paired t-test, as a variant\n    (the paper reports no test).\n- id: fig3a-sag-present\n  statement: A prominent sag is present in all hyperpolarizing current injections, in every\n    condition, and grows with the size of the hyperpolarizing step.\n  source: Results, I h Current Is Affected, paragraph 1; Figure 3A; Supplementary Table S2\n  quote: under all conditions, we also observed a prominent sag in all hyperpolarizing current\n    injections\n  criterion: Sag amplitude as the Results define it, the minimum voltage during the step minus...\n    the steady-state voltage at its end, taken as a positive number (eFEL sag_amplitude,\n    steady_state_voltage_stimend minus minimum_voltage). Reproduced when in every group and at\n    each of -200, -150, -100 and -50 pA the mean sag is above 0 and it increases in mean from -50\n    to -200 pA, as in Table S2 (means 1.4 to 2.3 mV at -50 pA, 4.5 to 6.5 mV at -200 pA).\n- id: fig3a-sag-1m-4m-unchanged\n  statement: Sag amplitude does not differ between WT and APPPS1 neurons at 1 or 4 months.\n  source: Results, I h Current Is Affected, paragraph 1; Figure 3A, left and middle; Supplementary\n    Table S2\n  quote: The AD-1m and AD-4m mice did not show any difference in the sag amplitude ( Figure 3A , left\n    and middle panels, p > 0.05 in all cases)\n  statistics:\n  - test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.05\n    p_relation: \">\"\n    n: 14 WT-1m, 11 AD-1m, 12 WT-4m and 15 AD-4m neurons, at -200, -150, -100 and -50 pA\n  criterion: A claim of absence, on the paper's per-comparison test (header, reading b), at each of\n    the four hyperpolarizing currents and each of the two ages, p <= 0.05 significant. Reproduced\n    when none of the eight comparisons is significant; the differences are given either way\n    (Table S2's smallest p is 0.060, 1m at -200 pA).\n- id: fig3a-sag-10m-smaller\n  statement: At 10 months APPPS1 neurons have a smaller sag than WT at -200 pA (4.5 against 5.6 mV)\n    and at -50 pA (1.4 against 1.7 mV), and not at -150 or -100 pA.\n  source: Results, I h Current Is Affected, paragraph 1; Figure 3A, right; Supplementary Table S2\n  quote: AD-10m mice ( Figure 3A , right panel) exhibited a significant difference for –200 pA (5.6 ±\n    0.3 in WT-10m vs. 4.5 ± 0.3 in AD-10m, p = 0.034) and at –50 pA (1.7 ± 0.1 in WT-10m vs. 1.4 ±\n    0.1 in AD-10m, p = 0.013)\n  statistics:\n  - about: -200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.034\n    n: 19 WT and 21 AD neurons\n  - about: -50 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.013\n    n: 19 WT and 21 AD neurons\n  expected:\n  - quantity: sag WT-10m at -200 pA\n    value: 5.6\n    tolerance: 0.3\n    unit: mV\n  - quantity: sag AD-10m at -200 pA\n    value: 4.5\n    tolerance: 0.3\n    unit: mV\n  - quantity: sag WT-10m at -50 pA\n    value: 1.7\n    tolerance: 0.1\n    unit: mV\n  - quantity: sag AD-10m at -50 pA\n    value: 1.4\n    tolerance: 0.1\n    unit: mV\n  criterion: Sag as in fig3a-sag-present, test as in the header. Reproduced when AD-10m is\n    significantly smaller at -200 and -50 pA under one test reading; partially reproduced when at\n    one of the two. The -150 and -100 pA comparisons (p 0.103 and 0.111 in Table S2) are reported.\n- id: table2-ih-model-10m\n  statement: Fitting a CA1 model with passive properties and I_h to typical traces, the AD-10m fit\n    has about 50% more peak I_h conductance and a 50% smoother activation curve (kl) than WT-10m,\n    and a faster activation time constant for small hyperpolarizations.\n  source: Results, I h Current Is Affected, paragraphs 3 and 4; Table 2; Figure 3D\n  quote: The model (see Table 2 ) for the AD-10m traces, suggested an approximately 50% increase in\n    the peak I h channel conductance and an activation kinetics ( kl ) 50% smoother than in WT-10m\n  data: with_inputs\n  expected:\n  - quantity: peak I_h conductance WT-10m\n    value: 1.55e-5\n    tolerance: 1.55e-6\n    unit: S/cm2\n  - quantity: peak I_h conductance AD-10m\n    value: 2.35e-5\n    tolerance: 2.35e-6\n    unit: S/cm2\n  - quantity: kl WT-10m\n    value: -10.0\n    tolerance: 1.0\n    unit: mV\n  - quantity: kl AD-10m\n    value: -15.62\n    tolerance: 1.56\n    unit: mV\n  criterion: The model is in ModelDB 266848 (Figure3D.hoc, h.mod, cell_new.hoc, morphology\n    NMO_60522), with the WT-10m and AD-10m parameters of Table 2 and six typical traces. The\n    paper's fit (Results, paragraph 3) used NEURON's Run Fitter to fit Rm, e_pas, peak I_h\n    conductance, kl, Vl1/2, Vt1/2, a0t, zetat and gmt simultaneously to typical traces at -150,\n    -100 and -50 pA, at 34 C, error below 0.3 mV. Which neurons' traces were \"typical\" is not\n    stated; the ModelDB traces are those used for 10m. Two parts are tested. (1) The ModelDB model\n    with the Table 2 parameters reproduces the ModelDB traces with an error below 0.3 mV, and the\n    ModelDB traces are found among the dataset's recordings (data from the dataset). (2) Refitting\n    with the same free parameters and starting values from h.mod, to those traces, gives the AD-10m\n    to WT-10m ratio of peak conductance 1.35 to 1.65 (about 1.5) and kl ratio 1.35 to 1.65, with a\n    faster activation time constant in AD-10m above -80 mV. Reproduced when both parts hold;\n    partially reproduced when (1) holds and (2) gives the same directions outside those ranges.\n    The fit is not unique, so a refit landing elsewhere with an equal error is reported as such.\n- id: table2-ih-model-1m-4m\n  statement: The model fits show no I_h change for AD-1m, while AD-4m has a higher peak I_h\n    conductance and smoother activation than WT-4m despite an unchanged sag.\n  source: Results, I h Current Is Affected, paragraph 4; Table 2; Figure 3B and 3C\n  quote: Of note, the model suggested no alterations in I h parameters for AD-1m mice, correlating\n    with normal sag amplitudes at this age. However, in AD-4m mice the model suggested an increase in\n    the peak I h channel conductance and a smoother I h activation kinetics\n  data: with_inputs\n  expected:\n  - quantity: peak I_h conductance WT-1m\n    value: 1.57e-5\n    tolerance: 1.57e-6\n    unit: S/cm2\n  - quantity: peak I_h conductance AD-1m\n    value: 1.55e-5\n    tolerance: 1.55e-6\n    unit: S/cm2\n  - quantity: peak I_h conductance WT-4m\n    value: 1.39e-5\n    tolerance: 1.39e-6\n    unit: S/cm2\n  - quantity: peak I_h conductance AD-4m\n    value: 2.47e-5\n    tolerance: 2.47e-6\n    unit: S/cm2\n  - quantity: kl WT-4m\n    value: -11.28\n    tolerance: 1.13\n    unit: mV\n  - quantity: kl AD-4m\n    value: -18.92\n    tolerance: 1.89\n    unit: mV\n  criterion: Fit as in table2-ih-model-10m, with the model and morphology of ModelDB 266848, which\n    holds no 1m or 4m parameter sets or traces; the \"typical\" traces are not identified, so the\n    author picks, per group, the neuron whose -150, -100 and -50 pA traces are nearest the group's\n    median (a choice the paper does not make; the outcome rests on it), and shows a second choice.\n    Reproduced when the AD-1m to WT-1m peak conductance ratio is within 0.9 to 1.1 and the AD-4m to\n    WT-4m ratio is above 1.35 with AD-4m kl more negative than WT-4m by at least 35%, the fit error\n    below 0.3 mV in each group.\n- id: fig4a-apwidth-1m-wider\n  statement: The first action potential is wider in 1-month APPPS1 neurons than in WT, at every\n    depolarizing current from 50 to 400 pA.\n  source: Results, Action Potential Width Is Differently Affected, paragraph 1; Figure 4A;\n    Supplementary Table S3\n  quote: while AD-1m mice exhibited significantly wider AP width\n  statistics:\n  - about: 50 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.016\n    n: 14 WT and 11 AD neurons\n  - about: 100 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.022\n  - about: 150 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.026\n  - about: 200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.006\n  - about: 250 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.004\n  - about: 300 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.002\n  - about: 350 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.004\n  - about: 400 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.012\n  expected:\n  - quantity: first AP width WT-1m at 300 pA\n    value: 0.92\n    tolerance: 0.03\n    unit: ms\n  - quantity: first AP width AD-1m at 300 pA\n    value: 1.06\n    tolerance: 0.03\n    unit: ms\n  criterion: AP width of the first spike of each step (Results, paragraph 1; \"First AP width\" in\n    Table S3), by eFEL with threshold -10 mV. Which eFEL width is meant is not stated. Readings (a)\n    eFEL AP_width (width at the spike's threshold, bounded by the AHP minimum); (b) the half-width\n    (eFEL spike_half_width or AP_duration_half_width) of the first spike. Table S3's values (0.85 to\n    1.10 ms) fit with both and are not used to choose. Tested with the paper's per-comparison test\n    (header). Reproduced when, under one width reading and one test reading, AD-1m is\n    significantly wider at six or more of the eight currents and wider in mean at all eight;\n    partially reproduced when significantly wider at one to five.\n- id: fig4a-apwidth-4m-narrower\n  statement: The first action potential is narrower in 4-month APPPS1 neurons than in WT, at\n    currents from 100 to 350 pA.\n  source: Results, Action Potential Width Is Differently Affected, paragraph 1; Figure 4A;\n    Supplementary Table S3\n  quote: this phenotype was opposite in AD-4m and AD-10m mice, where AP width was significantly\n    narrower than the respective WT control littermates\n  statistics:\n  - about: 100 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.003\n    n: 12 WT and 15 AD neurons\n  - about: 150 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.017\n  - about: 200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.01\n  - about: 250 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.001\n  - about: 300 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.016\n  - about: 350 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.032\n  expected:\n  - quantity: first AP width WT-4m at 300 pA\n    value: 1.02\n    tolerance: 0.02\n    unit: ms\n  - quantity: first AP width AD-4m at 300 pA\n    value: 0.93\n    tolerance: 0.03\n    unit: ms\n  criterion: Width readings as in fig4a-apwidth-1m-wider, test as in the header. Table S3 shows 50\n    and 400 pA not significant (p 0.089 and 0.208). Reproduced when, under one width reading and\n    one test reading, AD-4m is significantly narrower at four or more of the six currents from 100\n    to 350 pA and at none is it significantly wider; partially reproduced when at one to three.\n- id: fig4a-apwidth-10m-narrower\n  statement: The first action potential is narrower in 10-month APPPS1 neurons than in WT, at the\n    higher currents (200, 250, 300 and 400 pA).\n  source: Results, Action Potential Width Is Differently Affected, paragraph 1; Figure 4A;\n    Supplementary Table S3\n  quote: this phenotype was opposite in AD-4m and AD-10m mice, where AP width was significantly\n    narrower than the respective WT control littermates\n  statistics:\n  - about: 200 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.05\n    n: 19 WT and 21 AD neurons\n  - about: 250 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.033\n  - about: 300 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.021\n  - about: 400 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.046\n  expected:\n  - quantity: first AP width WT-10m at 300 pA\n    value: 1.06\n    tolerance: 0.02\n    unit: ms\n  - quantity: first AP width AD-10m at 300 pA\n    value: 0.95\n    tolerance: 0.04\n    unit: ms\n  criterion: Width readings as in fig4a-apwidth-1m-wider, test as in the header. Table S3 shows\n    350 pA at p 0.063 and 50 to 150 pA not significant. Reproduced when, under one width reading\n    and one test reading, AD-10m is significantly narrower at three or more of the five currents\n    from 200 to 400 pA and at none is it significantly wider; partially reproduced when at one or\n    two.\n- id: discussion-apwidth-narrowing-size\n  statement: With amyloidopathy (4 and 10 months) the AP width narrows by about 10 to 15%.\n  source: Discussion, paragraph 3\n  quote: The narrowing of this width (∼10–15%) with progression of amyloidopathy\n  criterion: Width readings as in fig4a-apwidth-1m-wider. The narrowing is 1 minus the AD mean\n    over the WT mean, per age (4m, 10m) and current. The paper does not say at which currents;\n    readings (a) at 300 pA, the current of Figure 4B and 4C; (b) the mean over the currents where\n    the difference is significant in Table S3 (100 to 350 pA at 4m; 200, 250, 300, 400 pA at 10m).\n    Table S3 gives about 9% (4m) and 10% (10m) at 300 pA. The claim holds inside the range widened\n    by 10% of each bound, 9% to 16.5%. Reproduced when, under one reading, both ages fall in it;\n    partially reproduced when one does.\n- id: fig4c-dvdt-unchanged\n  statement: Phase-plane analysis of the first AP at 300 pA shows no difference in dV/dt between\n    WT and APPPS1 at any age, suggesting sodium channel function is not altered.\n  source: Results, Action Potential Width Is Differently Affected, paragraph 2; Figure 4B and 4C\n  quote: No difference was observed in the different groups ( p = 0.548, 0.710, 0.955 after t -test\n    for 1, 3–4, and 9–10 months respectively), suggesting that sodium channel function is not\n    altered at any of these ages in this mouse model\n  statistics:\n  - about: 1m\n    test: t-test\n    p: 0.548\n  - about: 4m\n    test: t-test\n    p: 0.71\n  - about: 10m\n    test: t-test\n    p: 0.955\n  criterion: A claim of absence, judged on a two-sided Student's t-test, as the Results name it,\n    p <= 0.05. Phase plots of dV/dt against V for the first AP of the 300 pA step, \"calculated from\n    all traces at 300 pA\" (Figure 4C legend). The \"average dV/dt values\" compared are not defined,\n    and Table S3 does not hold them. Readings (a) per neuron, the maximum dV/dt of the first AP\n    (peak upstroke); (b) per neuron, the mean of dV/dt over the first AP, from the threshold\n    crossing (-10 mV) back to the onset and forward to the AHP minimum; (c) the maximum\n    repolarizing (most negative) dV/dt. Each is run; the claim is reproduced when no age shows p\n    <= 0.05 under readings (a) and (b) (readings that measure sodium-driven upstroke, as the\n    Results' inference needs); reading (c) is reported as a variant.\n- id: fig5b-spikecount-1m-lower\n  statement: At 1 month APPPS1 neurons fire fewer spikes than WT at high current steps (350 and 400\n    pA), but not at 50 to 300 pA.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 2; Discussion, paragraph 5;\n    Figure 5B; Supplementary Table S4\n  quote: We however observed that spike count was lower at high current steps in AD-1m mice,\n    suggesting lower excitability at this age\n  statistics:\n  - about: 350 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.046\n    n: 14 WT and 11 AD neurons\n  - about: 400 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.019\n  expected:\n  - quantity: spike count WT-1m at 400 pA\n    value: 28.3\n    tolerance: 1.0\n  - quantity: spike count AD-1m at 400 pA\n    value: 24.9\n    tolerance: 0.8\n  - quantity: spike count WT-1m at 350 pA\n    value: 26.9\n    tolerance: 1.0\n  - quantity: spike count AD-1m at 350 pA\n    value: 24.1\n    tolerance: 0.8\n  criterion: Spike count per 400 ms step (eFEL spike_count, threshold -10 mV; eFEL counts spikes\n    outside the step too, so the count within the step is shown as a variant). Test as in the\n    header. The Discussion (paragraph 5) places the phenotype at 350 and 400 pA only. Reproduced\n    when AD-1m is significantly lower at 350 and 400 pA and at no current from 50 to 300 pA\n    significantly different; partially reproduced when lower at one of 350 or 400 pA.\n- id: fig5b-spikecount-4m-normal\n  statement: At 4 months the high-current spike count phenotype is absent; APPPS1 and WT neurons\n    fire the same number of spikes at high current steps.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 2; Figure 5B; Supplementary Table\n    S4\n  quote: This phenotype normalized in AD-4m mice\n  statistics:\n  - about: 350 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.325\n    n: 12 WT and 15 AD neurons\n  - about: 400 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.591\n  criterion: A claim of absence about \"this phenotype\", the spike count at the high current steps\n    (350 and 400 pA, Discussion paragraph 5), on the paper's per-comparison test (header, reading\n    b). Reproduced when neither is significant. Table S4 also reports AD-4m firing fewer spikes at\n    50 pA (2.0 against 5.5, p < 0.001), which the text does not discuss; the 50 to 300 pA\n    comparisons are reported, and that one compared with the table.\n- id: fig5b-spikecount-10m-higher\n  statement: At 10 months APPPS1 neurons fire more spikes than WT at high current steps (350 and\n    400 pA), but not at 50 to 300 pA.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 2; Discussion, paragraph 5;\n    Figure 5B; Supplementary Table S4\n  quote: reversed AD-10m with spike count becoming higher at high current steps in these mice,\n    suggesting higher excitability\n  statistics:\n  - about: 350 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.015\n    n: 19 WT and 21 AD neurons\n  - about: 400 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.031\n  expected:\n  - quantity: spike count WT-10m at 400 pA\n    value: 22.5\n    tolerance: 0.9\n  - quantity: spike count AD-10m at 400 pA\n    value: 25.2\n    tolerance: 0.7\n  - quantity: spike count WT-10m at 350 pA\n    value: 21.5\n    tolerance: 0.9\n  - quantity: spike count AD-10m at 350 pA\n    value: 24.0\n    tolerance: 0.7\n  criterion: As fig5b-spikecount-1m-lower, with AD-10m higher. Reproduced when AD-10m is\n    significantly higher at 350 and 400 pA and at no current from 50 to 300 pA significantly\n    different; partially reproduced when higher at one of 350 or 400 pA.\n- id: fig6b-instfreq-1m-lower\n  statement: At 300 pA, the instantaneous frequency of 1-month APPPS1 neurons is lower than WT late\n    in the train (ISIs 7 to 10), and not for the first ISIs.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 2; Figure 6B; Supplementary Table\n    S4\n  quote: The instantaneous frequency was significantly lower than WT littermates in AD-1m mice from\n    pulse 7 to 10\n  statistics:\n  - about: ISI 7\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.044\n    n: 14 WT and 11 AD neurons\n  - about: ISI 9\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.027\n  - about: ISI 10\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.011\n  expected:\n  - quantity: instantaneous frequency WT-1m, ISI 10\n    value: 66.7\n    tolerance: 2.8\n    unit: Hz\n  - quantity: instantaneous frequency AD-1m, ISI 10\n    value: 57.4\n    tolerance: 2.4\n    unit: Hz\n  criterion: Instantaneous frequency is 1000 over each of the first 10 inter-spike intervals (ms)\n    of the 300 pA step (Results; Figure 6B legend), spikes by eFEL at -10 mV. Table S4 gives ISI 8 at\n    p 0.086, so \"from pulse 7 to 10\" holds at 7, 9 and 10 in the table. Open, could change the\n    outcome. Table S3's first-ISI frequency at 300 pA (WT-1m 127.0 Hz) differs from Table S4's ISI 1\n    (96.5 Hz), so the two are not computed alike and the paper does not say how. Readings (a)\n    per neuron, from all its spikes in the step, neurons with fewer than 11 spikes contributing the\n    ISIs they have; (b) only neurons with at least 11 spikes; (c) spikes counted from the step\n    onset with the first spike excluded as in eFEL's ISI_values (which drops the first ISI), so\n    \"ISI 1\" is the second interval. Test as in the header. Reproduced when, under one reading,\n    AD-1m is significantly lower at three or more of ISIs 7 to 10 and at none of ISIs 1 to 4;\n    partially reproduced when at one or two of ISIs 7 to 10.\n- id: fig6b-instfreq-4m-normal\n  statement: At 4 months the instantaneous frequency at 300 pA does not differ between APPPS1 and\n    WT neurons.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 2; Figure 6B; Supplementary Table\n    S4\n  quote: normalized in AD-4m mice\n  statistics:\n  - test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.425\n    p_relation: \">\"\n    n: 12 WT and 15 AD neurons, ISIs 1 to 10 (smallest p printed 0.425)\n  criterion: A claim of absence on the paper's per-comparison test (header, reading b), at each of\n    the 10 ISIs, measure as in fig6b-instfreq-1m-lower (all its readings run, since the measure is\n    open; if they differ, author step 1.6). Reproduced when no ISI shows p <= 0.05.\n- id: fig6b-instfreq-10m-lower\n  statement: At 10 months APPPS1 neurons have a lower instantaneous frequency than WT at 300 pA for\n    most of the first 10 ISIs.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 2; Figure 6B; Supplementary Table\n    S4\n  quote: then was significantly lower again in AD-10m mice, but this time for most pulses analyzed\n  statistics:\n  - about: ISI 2\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.049\n    n: 19 WT and 21 AD neurons\n  - about: ISI 3\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.027\n  - about: ISI 5\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.028\n  - about: ISI 6\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.018\n  - about: ISI 7\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.015\n  - about: ISI 8\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.023\n  - about: ISI 9\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.018\n  - about: ISI 10\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.008\n  expected:\n  - quantity: instantaneous frequency WT-10m, ISI 1\n    value: 90.2\n    tolerance: 6.7\n    unit: Hz\n  - quantity: instantaneous frequency AD-10m, ISI 1\n    value: 76.4\n    tolerance: 4.7\n    unit: Hz\n  - quantity: instantaneous frequency WT-10m, ISI 10\n    value: 51.5\n    tolerance: 2.8\n    unit: Hz\n  - quantity: instantaneous frequency AD-10m, ISI 10\n    value: 41.2\n    tolerance: 2.4\n    unit: Hz\n  criterion: Measure readings as in fig6b-instfreq-1m-lower, test as in the header. Reproduced\n    when, under one reading, AD-10m is significantly lower at six or more of the 10 ISIs (Table S4\n    has eight) and at none higher; partially reproduced when at three to five. Note that Table\n    S3's first-ISI frequency at 300 pA goes the other way at 10m (see tables3-first-isi-10m-higher).\n- id: tables3-first-isi-10m-higher\n  statement: At 10 months the frequency of the first ISI is higher in APPPS1 than in WT neurons at\n    300, 350 and 400 pA.\n  source: Supplementary Table S3, frequency of first ISI\n  inferred: Only Table S3 reports it; no sentence of the paper states it, and it runs against the\n    Results' lower instantaneous frequency at 10 months.\n  statistics:\n  - about: 300 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.043\n    n: 19 WT and 21 AD neurons\n  - about: 350 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.019\n  - about: 400 pA\n    test: t-test or Mann-Whitney rank-sum (Methods; which one not stated)\n    p: 0.001\n  expected:\n  - quantity: first-ISI frequency WT-10m at 300 pA\n    value: 118.5\n    tolerance: 9.7\n    unit: Hz\n  - quantity: first-ISI frequency AD-10m at 300 pA\n    value: 145.6\n    tolerance: 5.7\n    unit: Hz\n  - quantity: first-ISI frequency WT-10m at 400 pA\n    value: 134.8\n    tolerance: 10.2\n    unit: Hz\n  - quantity: first-ISI frequency AD-10m at 400 pA\n    value: 172.1\n    tolerance: 5.7\n    unit: Hz\n  criterion: eFEL inv_first_ISI (1000 over the first interval between spike peaks, threshold -10\n    mV), per neuron, for neurons with two or more spikes. Test as in the header. Reproduced when\n    AD-10m is significantly higher at 300, 350 and 400 pA; partially reproduced when at one or two.\n- id: supp-other-features-mostly-unchanged\n  statement: Most other extracted features (voltage base, steady-state voltage, minimum voltage\n    between spikes, time to first spike, first AP amplitude, mean frequency) are not altered in\n    APPPS1 neurons over the currents and ages tested, with a few isolated differences in the\n    supplementary tables.\n  source: Results, A Few Parameters of Firing Behavior, paragraph 1; Supplementary Tables S2 to S4\n  quote: We found that many electrophysiological features of this firing behavior, were not\n    perturbed in the AD model over the entire range of current and ages tested\n  criterion: The paper's per-comparison test (header) on each of the six features at each current\n    and age (Tables S2 to S4; 228 comparisons). The supplementary tables print p <= 0.05 at\n    voltage_base 4m -50 and 50 pA (0.050), steady-state voltage 4m -100 pA (0.017), time to first\n    spike 4m 50 pA (0.015), first AP amplitude 10m 350 pA (0.013), mean frequency 1m 350 and 400 pA\n    (0.037, 0.025) and 4m 50 pA (< 0.001): 8 of 228. Reproduced when 10% or fewer of the\n    comparisons are significant (at most 23, near the 5% expected by chance plus the table's 8);\n    partially reproduced at 11% to 20%. The matches with the table's eight are reported.\n- id: table3-classify-genotype-by-age\n  statement: Ensembles of bagged trees on 11 current-dependent features assign a trace to WT or AD\n    with about 75% accuracy at each age (75.1% at 1m, 73.3% at 4m, 75.1% at 10m).\n  source: Results, Trace Classification, paragraph 1; Table 3\n  quote: the Ensemble of Bagged Trees gave 75.1% classification accuracy for traces at 1 m, 73.3% at\n    4 m and 75.1% at 10 m\n  expected:\n  - quantity: accuracy WT or AD, 1m\n    value: 75.1\n    tolerance: 7.5\n    unit: '%'\n  - quantity: accuracy WT or AD, 4m\n    value: 73.3\n    tolerance: 7.3\n    unit: '%'\n  - quantity: accuracy WT or AD, 10m\n    value: 75.1\n    tolerance: 7.5\n    unit: '%'\n  criterion: From the Methods (Classification Analysis) and Results. Matlab Classification Learner,\n    Ensemble of Bagged Trees, 10-fold cross-validation with random folds. The 11 current-dependent\n    features are read as the 14 features less input resistance, RMP and the 300 pA instantaneous\n    frequency (the counts match; the paper does not list them). Open, could change the outcome.\n    (1) What a sample is. Readings (a) one sample per trace (one current step of one neuron), with\n    the features that trace has and the others missing (subthreshold features exist only for\n    negative steps, spike features only for positive); (b) one sample per trace with the current\n    as an extra predictor; (c) one sample per neuron, with every feature at every current as\n    predictors. (2) Folds by trace, as written, so traces of one neuron can fall in training and\n    validation; folds grouped by neuron are a variant. (3) Ensemble settings are not given; the\n    Classification Learner defaults for Bagged Trees (random forest bag, 30 learners, maximum splits\n    n - 1) are the standard choice. Reproduced when, under one sample reading, each age's\n    accuracy (mean over 10 repeats of the cross-validation with different seeds) is within\n    tolerance; partially reproduced when all three are above chance (the larger class's share)\n    but one or more is outside tolerance.\n- id: table3-classify-genotype-pooled\n  statement: With all ages pooled, the WT or AD classification accuracy is lower (69.5%) but still\n    above chance.\n  source: Results, Trace Classification, paragraph 1; Table 3\n  quote: We found that the classification accuracy was lower (69.5%), but still above chance level\n  depends_on:\n  - table3-classify-genotype-by-age\n  expected:\n    quantity: accuracy WT or AD, all ages pooled\n    value: 69.5\n    tolerance: 7.0\n    unit: '%'\n  criterion: As table3-classify-genotype-by-age, with the reading it found, on traces of all ages\n    together. \"Chance\" is not defined; readings (a) 50%; (b) the larger class's share of traces;\n    (c) the 95th percentile of the accuracy with shuffled labels (100 shuffles). Reproduced when\n    the accuracy is within tolerance, below each per-age accuracy, and above chance under all\n    three readings.\n- id: table3-classify-age\n  statement: The age of the animal can be predicted from a single trace, with 82.4% accuracy for WT\n    traces and 84.7% for AD traces.\n  source: Results, Trace Classification, paragraph 1; Table 3\n  quote: After training and validating on all the traces from control, using an Ensemble Boosted Tree\n    classifier, we obtained an accuracy of 82.4%, which raised to 84.7% in predicting the age using\n    all traces from the AD groups\n  depends_on:\n  - table3-classify-genotype-by-age\n  expected:\n  - quantity: accuracy 1m, 4m or 10m, WT traces\n    value: 82.4\n    tolerance: 8.2\n    unit: '%'\n  - quantity: accuracy 1m, 4m or 10m, AD traces\n    value: 84.7\n    tolerance: 8.5\n    unit: '%'\n  criterion: As table3-classify-genotype-by-age, three classes. The classifier for WT is named\n    two ways, Boosted Trees in the Results and Bagged Trees in Table 3 (Boosted Trees for AD in\n    both). Readings for WT (a) Ensemble Boosted Trees (Classification Learner defaults, AdaBoost,\n    30 learners, maximum 20 splits, learning rate 0.1); (b) Ensemble Bagged Trees. Reproduced when\n    both accuracies are within tolerance under one reading; partially reproduced when both are\n    above chance (the largest class's share) but one is outside tolerance.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
import re
p='vitale-2021.yaml'; s=open(p).read()
s=s.replace("""  criterion: Sag amplitude as the Results define it, the minimum voltage during the step minus...
    the steady-state voltage at its end, taken as a positive number (eFEL sag_amplitude,
    steady_state_voltage_stimend minus minimum_voltage).""","""  criterion: Sag amplitude as the Results define it, the difference between the minimum voltage
    during the step and the steady-state voltage at its end, taken as a positive number (eFEL
    sag_amplitude, steady_state_voltage_stimend minus minimum_voltage).""")
s=s.replace("and age (Tables S2 to S4; 228 comparisons)","and age (Tables S2 to S4; 168 comparisons)")
s=s.replace("(0.037, 0.025) and 4m 50 pA (< 0.001): 8 of 228. Reproduced when 10% or fewer of the\n    comparisons are significant (at most 23, near the 5% expected by chance plus the table's 8);","(0.037, 0.025) and 4m 50 pA (< 0.001), 8 of 168. Reproduced when 10% or fewer of the\n    comparisons are significant (at most 16, near the 5% expected by chance plus the table's 8);")
open(p,'w').write(s)
import yaml; d=yaml.safe_load(s); print(len(d['claims']))
for i,l in enumerate(s.splitlines(),1):
    if l.lstrip().startswith('#'): continue
    body=l.split(': ',1)[1] if re.match(r'\s*-?\s*[a-z_]+: ',l) else l
    if ': ' in body or '—' in l or 'rather' in l.lower(): print(i,l)
EOF
grep -n "—\|rather" vitale-2021.yaml; cd .. && python tools/claims_check.py claims/vitale-2021.yaml paper/10.3389-fnagi.2021.668948.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/vitale-2021.yaml'))['claims']
print(sum('criterion' in c for c in d), sum('statistics' in c for c in d), sum('expected' in c for c in d), [c['id'] for c in d if 'criterion' not in c])"; git status --short
```

```
29 19 19 []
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
?? claims/vitale-2021.yaml
?? scripts
```

**Agent**

I wrote `claims/vitale-2021.yaml`, and the quote checker passes it: 29 claims, 28 quotes, 66 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC8230571): main text, Methods, legends, Tables 1 to 3, and the supplement docx with Tables S2 to S4 and the Supplementary Figure 1 legend. Table S1 (the ELISA statistics) is an image in the docx and is empty in the text, so I read it from the image.

**Code.**
- **ModelDB 266848 (v19):** holds only the I_h model, the 10-month parameter sets (which match Table 2) and six typical 10-month traces.
- **eFEL at commit 1b6c129:** used for the feature definitions.
- **EBRAINS live paper:** a redirect to a web app I could not read.
- **No analysis code:** nothing for the statistics, the time-constant fit, the phase plots or the classification.

**Claims.** All 29 have a criterion, 19 have statistics and 19 have expected values. 28 have quotes; one is `inferred` (the first-ISI frequency at 10 months, which appears only in Table S3).
- **Coverage:** Aβ ELISA and immunoblot, input resistance and resting potential, time constant at each age and its fall with hyperpolarization, sag, the I_h model fits, AP width at each age and the size of the narrowing, phase-plot dV/dt, spike count, instantaneous frequency, the other features, and the three classification results.
- **Data:** the two model-fit claims are `with_inputs` (they use ModelDB 266848); the rest use the dataset.

**Details the paper leaves open, and the readings named:**
- **Statistical test:** the Methods say t-test, or Mann-Whitney for non-normal samples, without naming the normality test or which comparisons used which. Readings: (a) Student's t-test throughout; (b) Shapiro-Wilk-gated Mann-Whitney. Claims of absence are judged on (b), except where the Results name the t-test.
- **The ± spread** in the tables is not named; I used it as the tolerance.
- **Time-constant fit:** (a) eFEL `time_constant`; (b) a direct exponential fit from step onset to the voltage minimum.
- **AP width:** (a) eFEL `AP_width` (width at threshold); (b) half-width.
- **dV/dt "average":** (a) peak upstroke; (b) mean over the AP; (c) peak repolarization, as a variant.
- **Instantaneous frequency:** Table S3's first-ISI frequency at 300 pA and Table S4's ISI 1 differ (WT-1m 127.0 against 96.5 Hz), so they are computed differently. Readings: which neurons are included, and eFEL's ISI indexing.
- **Classification:**
  - What a sample is: per trace with missing features, per trace with the current added, or per neuron.
  - Whether folds are grouped by neuron, as a variant.
  - The default ensemble settings.
  - Whether the WT age classifier is Boosted (as the Results say) or Bagged (as Table 3 says).
  - What "chance" means for the pooled result.
- **Model fits:** which traces were "typical" for 1 and 4 months; ModelDB holds only the 10-month ones.
- **Size of the AP narrowing (~10–15%):** which currents it refers to.
- **Smaller choices:** how a neuron with several traces at one current is averaged, and leaving out neurons with no spike from spike-feature comparisons.

**Where the paper contradicts itself:**
- **Time constant at 4 months:** the Results say it "normalized", but Table S2 and the Discussion show AD faster at -50 pA (p = 0.006).
- **Spike count at 4 months:** called normal, but Table S4 shows fewer spikes at 50 pA (p < 0.001).
- **AP narrowing:** Table S3 gives about 9–10% at 300 pA, against the Discussion's ~10–15%.
- **Frequency at 10 months:** the first-ISI frequency (Table S3) is higher in AD, while the instantaneous frequency (Table S4) is lower.

**Missing or unlikely to be testable:**
- **Ages in the dataset:** its description names only the 3–4 and 9–10 month ages. The 1-month claims, the resting potentials and holding currents (needed for input resistance method 1), and the biochemistry may not be in it.
- **dV/dt:** Supplementary Table 3, cited for this test, does not hold it; only the p-values in the Results are available.
- **Model fits:** the 1- and 4-month fits have no deposited parameters or traces.

## End of run

27 turns, 6 minutes, $2.07 at API prices, result: success.
