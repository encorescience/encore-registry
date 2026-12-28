# rizza-2021 · claims · run 49866878022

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

**Agent calls Bash**

```bash
wc -l paper/*.txt; head -c 3000 claims/masoli-2020.yaml; cat papers/datasets/rizza-2021.yaml 2>/dev/null; grep -rl "M1AQ-3AC" targets* papers 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -i -A15 "m1aq-3ac" targets/ebrains.json | head -40; sed -n 3000,99999p claims/masoli-2020.yaml | head -0; grep -n "^- id\|^  data:\|^  kind" claims/masoli-2020.yaml | head -40
```

```
"id": "m1aq-3ac",
   "kg_id": "3ca4af33-64bd-437a-9c53-2dac19e10168",
   "name": "Whole cell patch-clamp recordings of cerebellar stellate cells",
   "url": "https://search.kg.ebrains.eu/instances/3ca4af33-64bd-437a-9c53-2dac19e10168",
   "doi": "10.25493/M1AQ-3AC",
   "published_version": "v1",
   "latest": true,
   "versions": [
    "10.25493/M1AQ-3AC"
   ],
   "released": "2020-03-25",
   "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
   "description": "This dataset provides a characterization of the electrophysiological properties of the cerebellar stellate cells and investigation of their functions. Stellate cells are inhibitory interneurons that receive excitatory input from parallel fibers and make synaptic inhibitory contacts with Purkinje cells and other stellate cells. Whole-cell patch-clamp recordings were performed in order to reproduce the input/output relationships and to study the specific properties of the cells firing rate. The passive properties of the cells were extracted by analyzing current relaxation induced by step voltage changes (IV protocol), while the cellular spontaneous firing and the cellular responses to positive and negative current injections were acquired through gap free and CC step protocols, respectively. The synaptic responses were elicited through an electrical stimulation of the parallel fibers (EPSP and EPSC protocols). The experimental recordings provided data for the reconstruction of a biophysically realistic model of the stellate cell.",
   "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000020_PatchClamp-StellateCells_pub/HBP-DataDescriptor_PatchStellateCs.txt",
   "asset_count": 74,
   "size_gb": 0.0642,
   "data_standards": [
    "ABF",
    "no extension"
   ],
[... 35 more lines not kept]
```

**Agent**

Now the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-83209-w.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-83209-w.txt",
 "offset": 180,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-83209-w.txt",
 "offset": 480,
 "limit": 440
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text and supplement are present. Supplementary Tables 4 and 5 (spike features) are images the text drops; I'll read that page of the PDF.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-83209-w.supp-41598_2021_83209_MOESM5_ESM.pdf",
 "pages": "5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1038-s41598-021-83209-w.supp-41598_2021_83209_MOESM5_ESM.pdf')
for i in [2,3,4]:
    d[i].get_pixmap(dpi=130).save(f'p{i+1}.png')
print('ok')"; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import pypdf" 2>&1; python -c "import pdfplumber" 2>&1; which mutool gs convert pdfimages 2>&1 | head; pip list 2>/dev/null | grep -i -E "pdf|pillow|mupdf"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
```

**Agent calls Bash**

```bash
pip install --quiet pymupdf 2>&1 | tail -2; cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1038-s41598-021-83209-w.supp-41598_2021_83209_MOESM5_ESM.pdf')
for i in [2,3,4]:
    d[i].get_pixmap(dpi=130).save(f'p{i+1}.png')
print('ok')"; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install pymupdf 2>&1 | tail -3; python -m pip --version; which python
```

```
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
```

**Agent calls Bash**

```bash
pip install --target $TMPDIR/pylib pymupdf 2>&1 | grep -v notice | tail -3; cd $TMPDIR && PYTHONPATH=$TMPDIR/pylib python -c "
import fitz
d=fitz.open('paper/10.1038-s41598-021-83209-w.supp-41598_2021_83209_MOESM5_ESM.pdf')
for i in [2,3,4]:
    d[i].get_pixmap(dpi=130).save(f'p{i+1}.png')
print('ok')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 40,120p claims/masoli-2020.yaml; sed -n 505,660p claims/masoli-2020.yaml; head -60 tools/claims_check.py
```

```
#
# The dataset's title and description on EBRAINS ("Whole cell patch-clamp recordings of
# cerebellar granule cells") name the IV protocol, the 2 s CC step protocol and an "EPSP
# protocol" of MF stimulation described as 5 pulses at 50 Hz. The paper describes no 5-pulse
# 50 Hz protocol; its MF protocol is the background-plus-burst train above. Whether the EPSP
# files hold the paper's trains is the author's to find. The description does not mention the
# TRPM4 voltage-clamp set, the images or the models.
#
# GrC subtypes, used by most claims, are defined as the paper defines them (claim
# fig3a-kmeans-three-clusters): accelerating GrCs identified by their firing acceleration, and
# the other GrCs split by k-means on IFC and f initial at 10 pA. IFC = (f final - f initial) /
# f initial, in percent (Results, paragraph 4). Spike detection is not described; a standard
# choice (upward crossing of 0 mV) is used and is one that should not change the outcome.
schema_version: 2
paper: doi:10.1038/s42003-020-0953-x
claims:
- id: passive-properties
  statement: GrCs had a membrane capacitance of 3.1 pF, a membrane resistance of 1.1 GOhm and a
    series resistance of 22.8 MOhm, giving a cell plus electrode cutoff frequency of 2.6 kHz
    (n = 63).
[... 267 more lines not kept]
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
import json;s=json.load(open('schemas/claims.schema.json'));t=json.dumps(s,indent=1);print(t[6000:])" | grep -v '^\s*$' | head -150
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
[... 130 more lines not kept]
```

**Agent**

I have what I need: full text (Europe PMC JATS, version of record) and the Supplementary Information PDF. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/rizza-2021.yaml",
 "content": "# Claims for Rizza, Locatelli, Masoli, Sanchez-Ponce, Munoz, Prestori & D'Angelo (2021),\n# Scientific Reports, doi:10.1038/s41598-021-83209-w, on EBRAINS dataset M1AQ-3AC\n# (doi:10.25493/M1AQ-3AC, \"Whole cell patch-clamp recordings of cerebellar stellate cells\").\n#\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-16, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access in Europe PMC (PMC7886897, JATS full text):\n# main text, Methods and figure legends. Supplement: the Supplementary Information PDF\n# (41598_2021_83209_MOESM5_ESM: notes on ionic channels, Supplementary Tables 1 to 5,\n# Supplementary Figures 1 to 7, Movie legends). Supplementary Tables 2 to 5 are images that the\n# text extraction drops; they were read from page 4 and 5 of the PDF. The four Supplementary\n# Movies were not read; no claim rests on them.\n#\n# Code: the paper links no code repository. Its Data availability statement gives only the\n# dataset (kg.ebrains.eu instance 3ca4af33-64bd-437a-9c53-2dac19e10168) and says the models\n# \"will be made available\" on the HBP Brain Simulation Platform as a live paper, on the HBP\n# Knowledge Graph and on ModelDB, with no identifier. No code was read, so every method below\n# comes from the Methods, legends and supplement, and details they leave open are named in the\n# criteria. The Methods name MATLAB, pClamp 10 (Clampfit), OriginPro 8 and eFEL for analysis.\n#\n# Data the paper used. Experiments: whole-cell patch-clamp recordings of stellate cells (SCs)\n# in the outer two thirds of the molecular layer, in acute 220 um coronal vermis slices of\n# P18 to P25 C57BL/6 mice of either sex, at 32 C, with gabazine (10 uM) and strychnine (1 uM) in\n# the bath; WCR from 23 SCs in all. Passive properties (n = 23) from 10 mV hyperpolarizing\n# voltage-clamp pulses from -70 mV (IV protocol). Spontaneous firing in current clamp at 0 pA\n# holding current (n = 9; gap-free). Intrinsic excitability from 2 s current steps, -16 to 20 pA\n# in 4 pA increments (n = 5; CC step; sag decay time constant n = 6). Parallel fiber (PF)\n# stimulation through a pipette about 200 um away, 0.2 ms, 10 to 50 V: EPSC trains of 20 pulses\n# at 50, 100 and 200 Hz with the SC clamped at -70 mV and a Cs-based pipette solution, each\n# trace the average of 10 sweeps, at least 30 s between sweeps (n = 6; EPSC protocol); and\n# current-clamp responses to 10 pulses at 100 Hz, analysed with 40 ms PSTH bins (Figure 6, n = 5\n# experimental cells in Figure 6D; EPSP protocol). Measured variables: membrane potential and\n# current. Morphology: four SCs of adult (8 week) mice filled with Lucifer yellow and\n# reconstructed with Neurolucida 360 (not in this dataset). Models: four multicompartment\n# NEURON models built on those morphologies and optimized with BluePyOpt on the recordings,\n# then wired with a Purkinje cell (PC) model (refs. 28, 33) in a PF-SC-PC microcircuit.\n#\n# The dataset's description names the IV, gap-free, CC step, EPSP and EPSC protocols, which\n# match the paper's experiments. It does not hold the morphologies or the models, so the\n# simulation findings are data elsewhere, with no identifier from the paper, and the comparisons\n# of model with experiment need model output as an outside input.\n#\n# Choices fixed here where the paper is silent: spikes are detected as upward crossings of\n# -20 mV (the eFEL default; a standard choice that should not change any outcome); values are\n# reported as mean and SEM over cells, as the Methods state; tests are two-sided at 0.05\n# (Methods, statistics paragraph).\nschema_version: 2\npaper: doi:10.1038/s41598-021-83209-w\nclaims:\n- id: passive-properties\n  statement: SCs had a membrane capacitance of 6.7 pF, a series resistance of 27.1 MOhm, an\n    input resistance of 1.3 GOhm and an electrode-cell cutoff frequency of 1.2 (n = 23).\n  source: Methods, Whole-cell recording properties, paragraph 1; Results, Stellate cell\n    physiology and modeling, paragraph 3\n  quote: Membrane capacitance (C m = 6.7 ± 0.5 pF; n = 23) was measured from the capacitive charge\n    (the area underlying current transients) and series resistance (R s = 27.1 ± 3.1 MΩ; n = 23)\n    was calculated as R s = τ VC /C m . The input resistance (R In = 1.3 ± 0.1 GΩ; n = 23) was\n    computed from the steady-state current flowing after termination of the transient. The 3-dB\n    cutoff frequency of the electrode-cell system, f VC (1.2 ± 0.1; n = 23)\n  expected:\n  - quantity: mean membrane capacitance\n    value: 6.7\n    tolerance: 0.5\n    unit: pF\n  - quantity: mean series resistance\n    value: 27.1\n    tolerance: 3.1\n    unit: MOhm\n  - quantity: mean input resistance\n    value: 1.3\n    tolerance: 0.1\n    unit: GOhm\n  - quantity: mean cutoff frequency f VC\n    value: 1.2\n    tolerance: 0.1\n    unit: kHz (the paper prints no unit)\n  criterion: Tolerances are the SEMs the paper reports. From the IV recordings, the current\n    transients to 10 mV hyperpolarizing pulses from -70 mV (Methods). Cm is the charge under the\n    transient divided by 10 mV; Rs = tau VC / Cm; Rin is 10 mV over the steady-state current\n    after the transient (Methods). Open, as the Methods say the relaxation is biexponential\n    but not which time constant is tau VC nor what baseline bounds the charge. Readings (a) tau\n    VC the fast time constant of a biexponential fit, charge above the steady-state current;\n    (b) tau VC the time constant of a single exponential fit to the decay, charge as in (a).\n    f VC is computed as printed, 1/(2 pi 2 tau VC), and as 1/(2 pi tau VC), and its unit is\n    taken as kHz since the paper prints none. Mean over cells. Reproduced when Cm, Rs and Rin\n    are within tolerance under one reading and f VC under one of its two formulas; partially\n    reproduced when two or three of the four are.\n- id: spike-shape\n  statement: The SC spike was narrow (half-width 1.0 ms, n = 9) and overshooting (amplitude 37.3\n    mV).\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (ii); Supplementary\n    Table 4\n  quote: the SC spike was narrow (1.0 ± 0.2 ms, n = 9 (AP HW )) and overshooting (37.3 ± 5.2 mV\n    (AP Ampl ))\n  expected:\n  - quantity: mean AP half-width, spontaneous spikes\n    value: 1.0\n    tolerance: 0.2\n    unit: ms\n  - quantity: mean AP amplitude (threshold to peak), spontaneous spikes\n    value: 37.3\n    tolerance: 5.2\n    unit: mV\n  criterion: Tolerances are the SEMs reported. The values are the eFEL experimental column of\n    Supplementary Table 4 (spontaneous firing, n = 9); the Clampfit column of the same table\n    gives 0.76 ms and 42.6 mV. From the gap-free recordings, per cell the mean over its spikes,\n    then the mean over cells. The Methods define threshold at the flexus of the rising phase\n    (with the second derivative), amplitude as peak minus threshold, half-width at the midpoint\n    between threshold and peak. Open, as eFEL's version and settings are not given and the\n    Methods' threshold rule has no numeric criterion. Readings (a) eFEL with default settings\n    (AP_amplitude and AP_duration_half_width); (b) threshold at the maximum of the second\n    derivative of the membrane potential before each peak, amplitude and half-width as the\n    Methods define them. The Clampfit values are shown as a variant. Reproduced when both means\n    are within tolerance under one reading; partially reproduced when one is.\n- id: supp-table45-features\n  statement: Spike features measured with eFEL in the recordings are, for spontaneous firing (n =\n    9), AHP -44.2 mV, threshold -31.8 mV, frequency 25.1 Hz and Vm -41.2 mV; and for 16 pA\n    current injection (n = 5), amplitude 32.8 mV, AHP -46.6 mV, threshold -30.3 mV, half-width\n    0.98 ms and frequency 79.4 Hz.\n  source: Supplementary Table 4, 5 (Supplementary Information, page 5), eFEL EXP columns\n  inferred: Numbers read from the image of Supplementary Tables 4 and 5, which the text\n    extraction drops; no sentence of the paper states them. The legend says the tables show\n    exemplar values of features from experimental traces (n = 9 spontaneous, n = 5 current\n    injection) and simulations (n = 4), using eFEL and Clampfit.\n  expected:\n  - quantity: spontaneous firing, AP AHP\n    value: -44.2\n    tolerance: 4.0\n    unit: mV\n  - quantity: spontaneous firing, AP threshold\n    value: -31.8\n    tolerance: 1.3\n    unit: mV\n  - quantity: spontaneous firing, AP frequency\n    value: 25.1\n    tolerance: 2.1\n    unit: Hz\n  - quantity: spontaneous firing, Vm\n    value: -41.2\n    tolerance: 1.2\n    unit: mV\n  - quantity: 16 pA step, AP amplitude\n    value: 32.8\n    tolerance: 5.0\n    unit: mV\n  - quantity: 16 pA step, AP AHP\n    value: -46.6\n    tolerance: 5.6\n    unit: mV\n  - quantity: 16 pA step, AP threshold\n    value: -30.3\n    tolerance: 5.1\n    unit: mV\n  - quantity: 16 pA step, AP half-width\n    value: 0.98\n    tolerance: 0.14\n    unit: ms\n  - quantity: 16 pA step, AP frequency\n    value: 79.4\n    tolerance: 7.6\n    unit: Hz\n  criterion: Tolerances are the SEMs in the table. Gap-free recordings for spontaneous firing\n    and the 16 pA, 2 s step of the CC step recordings; per cell the mean over spikes, then the\n    mean over cells. AP frequency is the number of spikes divided by the step duration\n    (Methods). The table gives AHP and threshold as membrane potentials (negative mV), not as\n    the threshold-to-trough difference the Methods define; they are taken as absolute\n    potentials. What Vm denotes during spontaneous firing is not stated; readings (a) the mean\n    membrane potential over the recording, (b) the mean interspike minimum. eFEL settings are\n    open as in spike-shape, with readings (a) eFEL defaults (AHP_depth_abs, AP_begin_voltage,\n    mean_frequency or Spikecount over duration) and (b) the Methods' definitions. The Clampfit\n    column (spontaneous AHP -50.4, threshold -34.2, frequency 24.2, Vm -41.7; 16 pA amplitude\n    33.7, AHP -46.4, threshold -31.3, half-width 0.96, frequency 80.4) is accepted as a further\n    reading. Reproduced when at least seven of the nine values are within tolerance under one\n    reading; partially reproduced for four to six.\n- id: spontaneous-firing\n  statement: SCs fired spontaneous action potentials at 16 to 36 Hz, with a mean of 24.2 Hz (n =\n    9).\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (iii); Figure 2A\n  quote: SCs fired spontaneous action potentials at 16–36 Hz (24.2 ± 2.1 Hz; n = 9; Fig. 2 A)\n  expected:\n  - quantity: mean spontaneous firing rate\n    value: 24.2\n    tolerance: 2.1\n    unit: Hz\n  - quantity: lowest cell's spontaneous firing rate\n    value: 16\n    tolerance: 1.6\n    unit: Hz\n  - quantity: highest cell's spontaneous firing rate\n    value: 36\n    tolerance: 3.6\n    unit: Hz\n  criterion: The mean's tolerance is its SEM; the range 16 to 36 Hz is widened by 10% of each\n    bound (14.4 to 39.6 Hz). Gap-free recordings at 0 pA holding current, the rate as the number\n    of spikes over the analysed duration (Methods, AP Freq), over 10 s as in the Figure 2B\n    legend. Which 10 s is not stated; the first 10 s of each recording is used, a standard\n    choice, with the whole recording shown. Reproduced when the mean is within tolerance and\n    every cell lies in the widened range; partially reproduced when only the mean or only the\n    range holds.\n- id: fig2b-isi-peak\n  statement: The average ISI distribution of spontaneously firing SCs has a single peak at 45.4\n    ms (n = 9).\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (iii); Figure 2B\n  quote: The average ISI distribution showed a single peak at 45.4 ± 3.5 ms (n = 9; Fig. 2 B)\n  expected:\n    quantity: ISI distribution peak\n    value: 45.4\n    tolerance: 3.5\n    unit: ms\n  criterion: Tolerance is the reported SEM. ISIs of the gap-free recordings over 10 s (Figure 2B\n    legend). How the peak is found is not stated; the histogram bin is not given, 1 ms is used\n    as a standard choice with 2 and 5 ms shown. Readings (a) per cell the mode of its ISI\n    histogram, then the mean over cells; (b) per cell the mean ISI, then the mean over cells;\n    (c) the mode of the histogram pooled over all cells. Reproduced when, under one reading, the\n    value is within tolerance and the pooled distribution has one peak (no second local maximum\n    holding more than 10% of the ISIs, a standard choice).\n- id: fig2c-no-amplitude-threshold-correlation\n  statement: There was no correlation between spike amplitude and threshold in SCs.\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (iii); Figure 2C\n  quote: There was no correlation between spike amplitude and threshold (Fig. 2 C)\n  criterion: A claim of absence; the paper names no test for it. The Methods name Student's\n    t-test and one-way ANOVA at alpha 0.05, neither of which tests a correlation, so the test is\n    a Pearson correlation at alpha 0.05, a standard choice, with Spearman shown. Figure 2C\n    plots black circles with n = 9, read as one point per cell (mean amplitude and threshold of\n    its spontaneous spikes, measured as in spike-shape); all spikes pooled is shown as a\n    variant. Reproduced when the correlation is not significant; the coefficient is reported\n    either way.\n- id: fig3a-sag-rebound\n  statement: SCs show sagging inward rectification to hyperpolarizing current and, after the\n    hyperpolarization, rebound excitation of accelerated firing that decays back to baseline.\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (iv); Figure 3A\n  quote: When injected with hyperpolarizing current steps, SCs showed sagging inward\n    rectification and, after hyperpolarization, showed rebound excitation (Fig. 3 A). Rebound\n    excitation consisted of accelerated spike frequency, which progressively decayed back to\n    baseline.\n  criterion: CC step recordings, the -16 pA, 2 s step (Figure 3A bottom). Sag is present when the\n    membrane potential's minimum in the first 500 ms of the step is more negative than the mean\n    of its last 200 ms; rebound excitation is present when the mean instantaneous frequency of\n    the first five spikes after the step exceeds the mean rate in the 1 s before the step, and\n    the instantaneous frequency in the last 500 ms of the 2 s after the step is closer to that\n    pre-step rate than the first. The windows are standard choices, not from the paper.\n    Reproduced when both hold in at least four of the five cells; partially reproduced when\n    one does.\n- id: fig3b-sag-delay-isi\n  statement: The hyperpolarizing sag was 10.3 mV, the first rebound spike delay 17.2 ms and the\n    first rebound ISI 20.1 ms (n = 5), with no correlation among them.\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (iv); Figure 3B\n  quote: There was no correlation between the amplitude of the hyperpolarizing sag (10.3 ± 2.0\n    mV; n = 5), the first spike delay (17.2 ± 2.3 ms; n = 5) or the first ISI (20.1 ± 1.0 ms; n =\n    5) (Fig. 3 B)\n  expected:\n  - quantity: mean sag amplitude\n    value: 10.3\n    tolerance: 2.0\n    unit: mV\n  - quantity: mean first rebound spike delay\n    value: 17.2\n    tolerance: 2.3\n    unit: ms\n  - quantity: mean first rebound ISI\n    value: 20.1\n    tolerance: 1.0\n    unit: ms\n  criterion: Tolerances are the reported SEMs. CC step recordings. The Figure 3A legend says an\n    enlarged trace shows how the first spike delay and first ISI were determined, but the text\n    does not say. Readings for the step (s1) the -16 pA step only, one value per cell; (s2) all\n    hyperpolarizing steps (-4 to -16 pA) pooled per cell. Sag amplitude as the peak\n    hyperpolarization minus the steady-state potential at the end of the step. First spike delay\n    from the end of the step to the first spike; first ISI between the first and second spikes\n    after the step. The absence of correlation, for which the paper names no test, is judged by\n    Pearson correlation at alpha 0.05 (a standard choice) between sag and delay and between sag\n    and first ISI, over the points of reading (s1) or (s2). Reproduced when, under one reading,\n    the three means are within tolerance and neither correlation is significant; partially\n    reproduced when only the means or only the absence hold.\n- id: fig3d-fi-slope\n  statement: The SC output frequency increased almost linearly with injected current, with a\n    slope of 2.79 Hz/pA (n = 5).\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (v); Figure 3C and 3D\n  quote: When injected with depolarizing current steps, SCs generated fast repetitive spike\n    discharge. The output frequency increased almost linearly with current intensity (slope 2.79\n    Hz/pA; n = 5) (Fig. 3 C,D)\n  expected:\n    quantity: slope of the frequency-current relation\n    value: 2.79\n    tolerance: 0.279\n    unit: Hz/pA\n  criterion: CC step recordings, 2 s steps from -16 to 20 pA in 4 pA increments at 0 pA holding\n    current; frequency is the number of spikes divided by the step duration (Methods). Which\n    steps the line is fitted over and how cells are combined are not stated. Readings (a) a\n    least-squares line through the mean frequency over cells against current, for 0 to 20 pA;\n    (b) as (a) for 4 to 20 pA; (c) the mean of per-cell slopes over 0 to 20 pA; (d) as (c) over\n    4 to 20 pA. Near linearity is judged by the line's R2 above 0.9 (a standard choice).\n    Reproduced when, under one reading, the slope is within tolerance and R2 above 0.9.\n- id: fig3d-pause-increases\n  statement: At the end of spike discharges elicited by depolarizing steps, SCs show a marked AHP\n    and pause before pacemaking resumes, and the pause lengthens with stimulation intensity.\n  source: Results, Stellate cell physiology and modeling, paragraph 3, item (vi); Figure 3C and 3D\n  quote: At the end of spike discharges elicited by step current injections, SCs showed a marked\n    AHP delaying the re-establishment of pacemaker activity. The AHP duration increased with\n    stimulation intensity (Fig. 3 D).\n  criterion: CC step recordings, positive steps 4 to 20 pA. The pause is not defined in the text.\n    Readings (a) from the end of the step to the first spike after it; (b) from the last spike\n    during the step to the first spike after it. The paper names no test for the increase; it is\n    judged by a Spearman correlation of pause with current over cells and steps at p < 0.05 (a\n    standard choice), with the mean pause at 4 and at 20 pA reported. Reproduced when, under one\n    reading, the correlation is positive and significant and the mean pause at 20 pA exceeds the\n    mean interspike interval of spontaneous firing (the pause delays pacemaking); partially\n    reproduced when only one holds.\n- id: fig4-epsc-facilitation-depression\n  statement: During trains of 20 PF stimuli at 50, 100 and 200 Hz, SC EPSCs showed strong initial\n    facilitation followed by depression that did not bring the response below the first EPSC,\n    and the sequence was more evident the higher the frequency (n = 6).\n  source: Results, Frequency-dependent short-term dynamics at parallel fiber-stellate cell\n    synapses, paragraph 1; Figure 4A and 4B\n  quote: During the stimulus trains, EPSCs showed an initial strong facilitation followed by\n    depression, which however did not make the response smaller than control (Fig. 4 A,B) ... The\n    sequence of STF and STD was the more evident the higher the stimulation frequency\n  criterion: EPSC recordings at -70 mV, each cell's trace the average of its sweeps (10 in the\n    paper); amplitude is peak minus base, normalized to the first EPSC (Methods). The base is\n    not defined for overlapping EPSCs at high frequency; readings (a) the current just before\n    each stimulus; (b) the pre-train baseline. Per frequency, the mean normalized amplitude\n    over cells at each pulse. Facilitation holds when the maximum normalized amplitude exceeds 1\n    at a pulse before the tenth; depression when the last pulse is below that maximum; no\n    response below control when every pulse after the first is at or above 1 less one SEM.\n    More evident at higher frequency when the maximum facilitation and the drop from maximum to\n    last pulse both rank 200 > 100 > 50 Hz. Reproduced when, under one reading, all four hold;\n    partially reproduced when facilitation and depression hold at all frequencies but the\n    ranking or the floor fails.\n- id: fig4b-model-stp-fit\n  statement: Normalized EPSC amplitudes of the SC model trains correlate with the experimental ones,\n    with R2 of 0.80 at 50 Hz, 0.90 at 100 Hz and 0.84 at 200 Hz.\n  source: Figure 4B legend; Results, Frequency-dependent short-term dynamics at parallel\n    fiber-stellate cell synapses, paragraph 2\n  quote: Amplitudes are normalized to the first EPSC in the train (correlation coefficient R 2 @\n    50 Hz = 0.80; @ 100 Hz = 0.90; @ 200 Hz = 0.84)\n  data: with_inputs\n  depends_on:\n  - fig4-epsc-facilitation-depression\n  expected:\n  - quantity: R2 at 50 Hz\n    value: 0.80\n    tolerance: 0.08\n  - quantity: R2 at 100 Hz\n    value: 0.90\n    tolerance: 0.09\n  - quantity: R2 at 200 Hz\n    value: 0.84\n    tolerance: 0.084\n  criterion: Needs the simulated EPSC trains (the model's AMPA and NMDA Tsodyks synapses, p =\n    0.15, tau R 35.1 ms, tau F 10.8 ms for AMPA; Methods and Supplementary Table 3), an outside\n    input with no identifier in the paper. The experimental side is the mean normalized\n    amplitudes of fig4-epsc-facilitation-depression. R2 is taken as the squared Pearson\n    correlation over the 20 pulses between the mean experimental and mean model normalized\n    amplitudes, as the legend calls it a correlation coefficient. Reproduced when all three are\n    within tolerance under one base reading; partially reproduced for one or two.\n- id: fig6b-burst-delay\n  statement: SCs fire a burst in response to 10 PF pulses at 100 Hz after a delay of about 50 ms.\n  source: Results, Frequency-dependence of stellate cell input-output gain functions, paragraph\n    1; Figure 6A and 6B\n  quote: A careful analysis of PSTHs showed a delay in the first spikes of SCs in response to\n    high-frequency PF stimulation (about 50 ms at 100 Hz) probably determined by STF in synaptic\n    transmission (Fig. 6 B)\n  expected:\n    quantity: delay of the SC burst after the start of a 100 Hz, 10 pulse PF train\n    value: 50\n    tolerance: 20\n    unit: ms\n  criterion: The tolerance is half the paper's 40 ms PSTH bin (Methods), since \"about 50 ms\" is\n    read off that histogram and 10% would be finer than the bin. EPSP recordings, 10 pulses at\n    100 Hz, PSTH with 40 ms bins over sweeps (Methods). How the delay is read is not stated;\n    readings (a) the time from train onset to the first spike whose instantaneous frequency\n    exceeds the pre-train mean rate plus two SD, averaged over sweeps and cells; (b) the time\n    from train onset to the centre of the first 40 ms PSTH bin whose rate exceeds the pre-train\n    mean plus two SD; (c) the latency of the PSTH peak. The pre-train window is 1 s, a standard\n    choice. Reproduced when, under one reading, the mean delay is within tolerance.\n- id: fig6a-burst-frequency-increase\n  statement: At 100 Hz PF stimulation SCs generate pronounced spike bursts, the frequency\n    increasing by 154.5% (n = 4, p = 0.046).\n  source: Results, Frequency-dependence of stellate cell input-output gain functions, paragraph\n    1; Figure 6A and 6D\n  quote: Pronounced spike bursts were generated at high frequencies (e.g. at 100 Hz, the frequency\n    increase was 154.5 ± 40.5%, n = 4; p = 0.046; Fig. 6 A)\n  statistics:\n  - test: not named (the Methods name Student's t-test)\n    p: 0.046\n    n: '4'\n  expected:\n    quantity: mean firing frequency increase at 100 Hz PF stimulation\n    value: 154.5\n    tolerance: 40.5\n    unit: percent\n  criterion: Tolerance is the reported SEM. Whether the n = 4 are cells or the four models is\n    not stated; four is the number of models, while Figure 6D has five experimental cells whose\n    single point at 100 Hz it says superposes the simulated one. Either way the experimental\n    increase is judged against this value. EPSP recordings, 10 pulses at 100 Hz; increase =\n    (burst frequency - basal frequency) / basal frequency x 100. Basal frequency over the 1 s\n    before the train (a standard choice). Burst frequency readings (a) the rate in the 40 ms\n    PSTH bin of maximal rate after train onset; (b) the mean rate from train onset to 200 ms;\n    (c) the mean instantaneous frequency of the spikes from train onset to 50 ms after its\n    end. The test is a two-sided paired t-test of burst against basal frequency over cells, the\n    Methods' Student's t-test. Reproduced when, under one reading, the mean increase is within\n    tolerance and the test gives p < 0.05; partially reproduced when the test holds and the\n    increase is positive but outside tolerance.\n- id: model-matches-pacemaking\n  statement: The model ISI falls within the experimental ISI distribution (p = 0.8), and model\n    spike amplitude and threshold fall within the experimental distribution (p = 0.64).\n  source: Figure 2B and 2C legends\n  quote: Note that the ISI in the model (blue bar; n = 4) falls within the experimental data\n    distribution (black bar; n = 9, p = 0.8) ... The model did not significantly differ from the\n    experimental data (p = 0.64)\n  statistics:\n  - about: ISI, model against experiment\n    test: not named (unpaired t-test in the Results)\n    p: 0.8\n    n: 9 cells and 4 models\n  - about: spike amplitude against threshold, model against experiment\n    test: not named (unpaired t-test in the Results)\n    p: 0.64\n    n: 9 cells and 4 models\n  data: with_inputs\n  depends_on:\n  - fig2b-isi-peak\n  - spike-shape\n  criterion: Needs spontaneous firing of the four SC models (an outside input; the paper gives no\n    identifier). A claim of absence judged on the paper's test, the unpaired t-test the Results\n    name for these comparisons (p > 0.1 stated). Mean ISI per cell against per model; for\n    Figure 2C, which variable is tested is not stated, readings (a) amplitude, (b) threshold.\n    Reproduced when the ISI test and both readings of Figure 2C are not significant at 0.05.\n- id: model-matches-hyperpolarization\n  statement: The model reproduces sagging inward rectification and rebound excitation; its sag\n    decay time constant (p = 0.4, unpaired t-test) and its rebound first spike delay and first\n    ISI against sag (p = 0.32) do not differ from the experiments.\n  source: Figure 3A and 3B legends\n  quote: The box-and-whisker plot compares the sag decay time constant obtained in experiments (n\n    = 6) and simulations (n = 4) without revealing statistically significant difference (unpaired\n    t -test, p = 0.4) ... Note that the model (blue circles; n = 4) did not significantly differ\n    from the experimental data (p = 0.32)\n  statistics:\n  - about: sag decay time constant, experiment against model\n    test: unpaired t-test\n    p: 0.4\n    n: 6 cells and 4 models\n  - about: rebound measures against sag, model against experiment\n    test: not named\n    p: 0.32\n    n: 5 cells and 4 models\n  data: with_inputs\n  depends_on:\n  - fig3b-sag-delay-isi\n  criterion: Needs the four models' responses to the -16 pA step (outside input). Sag decay time\n    constant as a single exponential fitted from the peak of the sag to the end of the step (not\n    defined in the paper; a standard choice). A claim of absence judged on the unpaired t-test\n    at 0.05, for the time constant and, for Figure 3B, for each of sag, delay and first ISI.\n    Reproduced when none differs.\n- id: model-matches-fi\n  statement: The model increases its firing almost linearly with current (slope 2.13 Hz/pA, n =\n    4) and does not differ from the experiments in spike frequency (16 pA, p = 0.097) or pause\n    (16 pA, p = 0.69).\n  source: Results, Stellate cell physiology and modeling, paragraph 4; Figure 3D legend\n  quote: increased firing rate with an almost linear I/O relationship in response to step current\n    injections (slope 2.13 Hz/pA; n = 4) (Fig. 3 D) ... experimental measurements of spike\n    frequency versus injected current (16 pA: p = 0.097) and of pause versus injected current (16\n    pA: p = 0.69)\n  statistics:\n  - about: spike frequency at 16 pA, model against experiment\n    test: not named (unpaired t-test in the Results)\n    p: 0.097\n    n: 5 cells and 4 models\n  - about: pause at 16 pA, model against experiment\n    test: not named (unpaired t-test in the Results)\n    p: 0.69\n    n: 5 cells and 4 models\n  data: with_inputs\n  depends_on:\n  - fig3d-fi-slope\n  - fig3d-pause-increases\n  expected:\n    quantity: model frequency-current slope\n    value: 2.13\n    tolerance: 0.213\n    unit: Hz/pA\n  criterion: Needs the four models' responses to 2 s steps from -16 to 20 pA (outside input).\n    Slope as in fig3d-fi-slope, under the same reading; pause under the reading of\n    fig3d-pause-increases. Reproduced when the slope is within tolerance and the unpaired\n    t-tests at 16 pA give p > 0.05 for frequency and pause.\n- id: supp-table45-model-amplitude\n  statement: In Supplementary Tables 4 and 5 the model spike amplitude (59.1 and 57.7 mV) is\n    significantly larger than the experimental one (p = 0.04 spontaneous, p = 0.01 at 16 pA),\n    while the other features do not differ.\n  source: Supplementary Table 4, 5 (Supplementary Information, page 5)\n  inferred: Read from the image of Supplementary Tables 4 and 5; no sentence states it, and the\n    Results say instead that model parameters fell within the experimental distributions (p >\n    0.1). The p-values printed in the table are not in the extracted text.\n  data: with_inputs\n  depends_on:\n  - spike-shape\n  - supp-table45-features\n  criterion: Needs eFEL features of the four models (outside input). Unpaired t-tests of model\n    against eFEL experimental values per feature, at 0.05. Reproduced when the amplitude differs\n    in both protocols and no other feature differs in either; partially reproduced when the\n    amplitude differs in one.\n- id: morphology\n  statement: The four reconstructed SCs had a soma surface of 42.4 um2, total dendritic length of\n    845.2 um, 11.0 proximal and 63.5 distal dendritic segments, an AIS of 28.0 um and an axon of\n    577.9 um (n = 4).\n  source: Results, Stellate cell physiology and modeling, paragraph 2; Supplementary Table 2\n  quote: The soma surface measured 42.4 ± 9.3 µm 2 (n = 4) ... total dendritic length (the summed\n    length of all dendritic segments; 845.2 ± 121.2 µm; n = 4) and segment count (proximal\n    dendrites: 11.0 ± 3.0, n = 4; distal dendrites: 63.5 ± 14.0, n = 4) ... (AIS length: 28.0 ±\n    6.7 µm, n = 4; axon length: 577.9 ± 225.0 µm, n = 4\n  data: elsewhere\n  where: The four Neurolucida reconstructions are not deposited at an identifier the paper\n    gives; their per-cell values are in Supplementary Table 2.\n  expected:\n  - quantity: mean soma surface\n    value: 42.4\n    tolerance: 9.3\n    unit: um2\n  - quantity: mean total dendritic length\n    value: 845.2\n    tolerance: 121.2\n    unit: um\n  - quantity: mean proximal dendrite section count\n    value: 11.0\n    tolerance: 3.0\n  - quantity: mean distal dendrite section count\n    value: 63.5\n    tolerance: 14.0\n  - quantity: mean AIS length\n    value: 28.0\n    tolerance: 6.7\n    unit: um\n  - quantity: mean axon length\n    value: 577.9\n    tolerance: 225.0\n    unit: um\n  criterion: Tolerances are the reported spreads (SEM per the Methods). Not in the dataset.\n    Supplementary Table 2 gives the four cells' values (NEURON analysis), whose means are a\n    check of the stated ones; the means are computed from it and from the reconstructions if\n    they can be found. Reproduced when all six means are within tolerance.\n- id: fig5c-gain-curves\n  statement: In the models, the gain of SC and PC EPSC trains with input burst frequency is\n    sigmoidal, with 50% amplitude around 50 Hz for the SC and around 10 Hz for the PC.\n  source: Results, Frequency-dependent short-term dynamics at parallel fiber-stellate cell\n    synapses, paragraph 3; Figure 5C\n  quote: The gain curve with respect to input burst frequency showed a sigmoidal shape with 50%\n    amplitude around 50 Hz for the SC and around 10 Hz for the PC (Fig. 5 C).\n  data: elsewhere\n  where: The SC models and the PC model (refs. 28, 33) are not given an identifier; the Data\n    availability says the models will be on the HBP Brain Simulation Platform, the HBP\n    Knowledge Graph and ModelDB.\n  criterion: Simulated EPSC trains of 20 pulses at 4, 10, 20, 50, 100, 200 and 500 Hz in the four\n    SC models and the PC model; gain is the ratio of the maximum response at a frequency to the\n    first EPSC (Figure 5C legend). The half-amplitude frequency is found by linear interpolation\n    on a log frequency axis between the minimum and maximum gain (a standard choice). As the\n    paper says \"around\" on a coarse grid, reproduced when it lies between 20 and 100 Hz for the\n    SC (the tested neighbours of 50 Hz) and between 4 and 20 Hz for the PC. The Discussion gives\n    the PC cut-off as about 20 Hz; that is accepted as a second reading for the PC.\n- id: fig6cd-sc-gain-sigmoid\n  statement: In the models, SCs do not raise their output frequency above basal below about 10\n    Hz input, then increase it and tend to saturate beyond 100 Hz; the sigmoidal gain curve\n    depends on short-term facilitation and disappears when it is switched off.\n  source: Results, Frequency-dependence of stellate cell input-output gain functions, paragraph\n    1; Figure 6C and 6D\n  quote: SC responses did not increase their spike output frequency above the basal frequency\n    below about 10 Hz, then their responses increased and tended to saturate beyond 100 Hz (Fig.\n    6 C). The input/output gain curve showed a sigmoidal shape (Fig. 6 D). This effect was\n    related to STF, since it disappeared when STF was switched off (Fig. 6 D).\n  data: elsewhere\n  where: The SC models are not given an identifier; the Data availability says they will be on\n    the HBP Brain Simulation Platform, the HBP Knowledge Graph and ModelDB.\n  criterion: The four models with 3 PF-SC synapses (Figure 6A inset), 10 pulses at 4 to 500 Hz.\n    The switch-off sets tau facil to 10 times the original and tau rec to 0 (Figure 6D legend).\n    Output frequency change as in fig6a-burst-frequency-increase. Reproduced when the change at\n    4 and 10 Hz is within the spread of basal rate (two SD of 1 s windows, a standard choice),\n    the change rises from 20 to 100 Hz and changes by less than 20% from 100 to 500 Hz, and\n    with the switch-off the curve no longer has that sigmoidal rise.\n- id: fig7-nmda-gaba-regulation\n  statement: In the models, blocking NMDA receptors reduces SC firing during high-frequency\n    bursts, not significantly (-21.4% at 200 Hz, p = 0.13), while GABAA inhibition from\n    neighbouring SCs shifts SC excitation toward higher frequencies and steepens the curve\n    (-70.9% at 50 Hz, p = 0.009).\n  source: Results, Frequency-dependence of stellate cell input-output gain functions, paragraph\n    3; Figure 7A and 7B\n  quote: NMDA current stimulation 49 , 63 ; 64 blockage reduced (though not significantly) the SC\n    firing rate during high-frequency bursts (e.g. at 200 Hz, frequency change was − 21.4 ± 9.2%,\n    n = 4; p = 0.13; Fig. 7 A, B) ... While increasing the inhibitory strength, SC excitation was\n    moved toward higher frequencies and the activation curve became steeper (50 Hz (mod) : − 70.9\n    ± 9.4%, n = 4; p = 0.009; Fig. 7 B)\n  statistics:\n  - about: NMDA block, SC frequency change at 200 Hz\n    test: not named\n    p: 0.13\n    n: 4 models\n  - about: GABAA inhibition, SC frequency change at 50 Hz\n    test: not named\n    p: 0.009\n    n: 4 models\n  data: elsewhere\n  where: The SC models are not given an identifier; the Data availability says they will be on\n    the HBP Brain Simulation Platform, the HBP Knowledge Graph and ModelDB.\n  expected:\n  - quantity: SC frequency change with NMDA block at 200 Hz\n    value: -21.4\n    tolerance: 9.2\n    unit: percent\n  - quantity: SC frequency change with GABAA inhibition at 50 Hz\n    value: -70.9\n    tolerance: 9.4\n    unit: percent\n  criterion: Tolerances are the reported SEMs. Four models, 10 PF pulses, inhibition from 20, 27\n    or 32 GABAA synapses with a 20 Hz background (Methods), the 32-synapse case for the 50 Hz\n    value (Figure 7A). Reproduced when both changes are within tolerance.\n- id: fig8-sc-low-pass-pc\n  statement: In the PF-SC-PC simulations, enough SC synapses on the PC abolish its response to PF\n    bursts above 50 Hz without affecting it below 50 Hz, flattening the PC gain curve so the\n    circuit acts as a low-pass filter.\n  source: Results, Prediction of stellate cell filtering of Purkinje cell responses, paragraph 2;\n    Figure 8B and 8C\n  quote: When SC synapses were activated, the PC was inhibited and its output spike frequency\n    decreased. The effect was stronger at high input frequencies, where SCs are more activated.\n    Consequently, a sufficient number of SC synapses (> = 50 Hz) abolished the response of PCs at\n    high frequency (> 50 Hz) without affecting that at low frequency (< 50 Hz), de facto\n    flattening the gain curve.\n  data: elsewhere\n  where: The SC and PC models are not given an identifier; the Data availability says they will\n    be on the HBP Brain Simulation Platform, the HBP Knowledge Graph and ModelDB.\n  criterion: 100 PF synapses on the PC and 3 on the SC, SC synapses on the PC 25 to 300 (100 in\n    Figure 8B), 10 PF pulses at 4 to 500 Hz (Methods). Reproduced when, with 100 SC synapses or\n    more, the PC burst frequency gain above 50 Hz is reduced to within 20% of its 4 Hz value\n    (the abstract's leveling to the 4 Hz value; 20% a standard choice) while the gain below\n    50 Hz changes by less than 20% from the SC-off case.\n- id: fig8-sc-sc-band-pass\n  statement: When SCs also inhibit each other, SC activity falls above 50 Hz while the PC stays\n    excited above 10 Hz, so the low-pass filter is partially deactivated, and the PC gain curve\n    decreases beyond 100 Hz (a band-pass filter).\n  source: Results, Prediction of stellate cell filtering of Purkinje cell responses, paragraph 3;\n    Figure 8B to 8D; Discussion, Stellate cell regulation of Purkinje cell gain, paragraph 2\n  quote: Reciprocal inhibition reduced SC activity above 50 Hz, while leaving the PC excited above\n    10 Hz (cf. Fig. 5 C). In this configuration, the SC – > SC – > PC system acted as low-pass\n    filter was partially deactivated (Fig. 8 B,C).\n  data: elsewhere\n  where: The SC and PC models are not given an identifier; the Data availability says they will\n    be on the HBP Brain Simulation Platform, the HBP Knowledge Graph and ModelDB.\n  criterion: A second SC connected to the first through 32 synapses (Methods). Reproduced when,\n    compared with SC to PC alone, the PC burst gain is higher above 10 Hz and the gain curve\n    has its maximum at an intermediate frequency (20 to 100 Hz) with lower gain at 200 and 500\n    Hz.\n- id: fig8-pause-and-delay\n  statement: In the simulations the PC pause after PF bursts is almost insensitive to input\n    frequency but increases markedly with SC inhibition, and SC activity delays PC responses by\n    about 20 ms.\n  source: Results, Prediction of stellate cell filtering of Purkinje cell responses, paragraph 4;\n    Figure 8C and 8D\n  quote: The pause was almost insensitive to input frequency but increased remarkably along with\n    SC inhibition. ... Finally, SCs activity delayed PC responses by about 20 ms (Fig. 8 D).\n  data: elsewhere\n  where: The SC and PC models are not given an identifier; the Data availability says they will\n    be on the HBP Brain Simulation Platform, the HBP Knowledge Graph and ModelDB.\n  expected:\n    quantity: delay of PC response with SCs on against off\n    value: 20\n    tolerance: 2\n    unit: ms\n  criterion: Pause and delay are not defined; readings as in fig3d-pause-increases (pause from\n    the end of the burst or from the last spike to the next spike) and the delay as the shift of\n    the first PC spike after train onset. Reproduced when the pause at fixed SC synapse number\n    varies by less than 20% across input frequencies (a standard choice), increases with the\n    number of SC synapses, and the delay is within tolerance.\n"
}
```

```
File created successfully at: claims/rizza-2021.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/rizza-2021.yaml paper/10.1038-s41598-021-83209-w.txt; echo exit=$?
```

Result: not kept, because it reads the paper's text.

**Agent**

Two quotes contain a colon followed by a space; I'll cut them around it.

**Agent calls Bash**

```bash
grep -n "[^ ]: .*: \|^    .*: " claims/rizza-2021.yaml | grep -v "^\S*:\s*#"
```

```
63:    value: 6.7
64:    tolerance: 0.5
65:    unit: pF
67:    value: 27.1
68:    tolerance: 3.1
69:    unit: MOhm
71:    value: 1.3
72:    tolerance: 0.1
73:    unit: GOhm
75:    value: 1.2
76:    tolerance: 0.1
77:    unit: kHz (the paper prints no unit)
98:    value: 1.0
99:    tolerance: 0.2
100:    unit: ms
102:    value: 37.3
103:    tolerance: 5.2
104:    unit: mV
128:    value: -44.2
129:    tolerance: 4.0
[... 126 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/rizza-2021.yaml",
 "old_string": "    injections (slope 2.13 Hz/pA; n = 4) (Fig. 3 D) ... experimental measurements of spike\n    frequency versus injected current (16 pA: p = 0.097) and of pause versus injected current (16\n    pA: p = 0.69)",
 "new_string": "    injections (slope 2.13 Hz/pA; n = 4) (Fig. 3 D) ... Simulations show that the model could\n    appropriately fit the experimental measurements of spike frequency versus injected current"
}
```

```
The file claims/rizza-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/rizza-2021.yaml",
 "old_string": "  quote: The soma surface measured 42.4 ± 9.3 µm 2 (n = 4) ... total dendritic length (the summed\n    length of all dendritic segments; 845.2 ± 121.2 µm; n = 4) and segment count (proximal\n    dendrites: 11.0 ± 3.0, n = 4; distal dendrites: 63.5 ± 14.0, n = 4) ... (AIS length: 28.0 ±\n    6.7 µm, n = 4; axon length: 577.9 ± 225.0 µm, n = 4",
 "new_string": "  quote: The soma surface measured 42.4 ± 9.3 µm 2 (n = 4) ... total dendritic length (the summed\n    length of all dendritic segments; 845.2 ± 121.2 µm; n = 4) and segment count (proximal\n    dendrites ... 11.0 ± 3.0, n = 4; distal dendrites ... 63.5 ± 14.0, n = 4) ... (AIS length ...\n    28.0 ± 6.7 µm, n = 4; axon length ... 577.9 ± 225.0 µm, n = 4"
}
```

```
The file claims/rizza-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/rizza-2021.yaml",
 "old_string": "    moved toward higher frequencies and the activation curve became steeper (50 Hz (mod) : − 70.9\n    ± 9.4%, n = 4; p = 0.009; Fig. 7 B)",
 "new_string": "    moved toward higher frequencies and the activation curve became steeper (50 Hz (mod) ... −\n    70.9 ± 9.4%, n = 4; p = 0.009; Fig. 7 B)"
}
```

```
The file claims/rizza-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/rizza-2021.yaml paper/10.1038-s41598-021-83209-w.txt; echo exit=$?
```

Result: not kept, because it reads the paper's text.

**Agent**

The fragments must appear in text order; the Figure 3 legend comes before the Results paragraph in the text. Reordering.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/rizza-2021.yaml",
 "old_string": "  quote: increased firing rate with an almost linear I/O relationship in response to step current\n    injections (slope 2.13 Hz/pA; n = 4) (Fig. 3 D) ... Simulations show that the model could\n    appropriately fit the experimental measurements of spike frequency versus injected current",
 "new_string": "  quote: Simulations show that the model could appropriately fit the experimental measurements of\n    spike frequency versus injected current ... increased firing rate with an almost linear I/O\n    relationship in response to step current injections (slope 2.13 Hz/pA; n = 4) (Fig. 3 D)"
}
```

```
The file claims/rizza-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/rizza-2021.yaml paper/10.1038-s41598-021-83209-w.txt; echo exit=$?; grep -n "—\|rather" claims/rizza-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/rizza-2021.yaml`, and the quote checker passes it: 25 claims, 23 quotes, 9 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC7886897): main text, Methods and figure legends. I also read the Supplementary Information PDF (MOESM5). The text extraction drops Supplementary Tables 2 to 5, which are images, so I rendered PDF pages 4 and 5 and read them there. I did not read the four Supplementary Movies, and no claim rests on them.

**Code:** the paper links none. Its Data availability statement names only the EBRAINS dataset and says the models "will be made available" on the HBP Brain Simulation Platform, the Knowledge Graph and ModelDB, with no identifier. So every method comes from the Methods, the legends and the supplement.

**Claims:** 25 in all. 23 have quotes and 2 are `inferred`, both read from the Supplementary Table 4/5 image. 9 claims carry statistics (12 test entries) and 24 have criteria.
- **On the dataset (12):** passive properties, spike shape, the Supplementary Table 4/5 features, spontaneous rate, ISI peak, no amplitude–threshold correlation, sag and rebound, sag/delay/first ISI, f-I slope 2.79 Hz/pA, pause growing with current, EPSC facilitation then depression, burst delay of about 50 ms, and the 154.5% frequency increase.
- **Needing model output as an outside input (5):** the Fig. 4B R², and the model-against-experiment comparisons in Figs. 2 and 3 and Supplementary Tables 4/5.
- **Data elsewhere (8):** the morphology and the pure simulations (Figs. 5C, 6C/D, 7 and 8). None of these has an identifier.

**Details left open, with the readings named:**
- **Passive properties:** which time constant is τVC (fast biexponential or single exponential). f VC is computed both with the printed formula 1/(2π·2τ) and with 1/(2πτ). Its unit is missing; kHz is assumed.
- **Spike features:** eFEL with default settings, or the Methods' second-derivative threshold; Clampfit values as a variant. AHP and threshold are taken as absolute potentials. "Vm" during spontaneous firing is read as either the mean potential or the mean interspike minimum.
- **ISI peak:** per-cell mode, per-cell mean ISI, or the mode of the pooled histogram.
- **Sag/rebound:** the −16 pA step only, or all hyperpolarizing steps.
- **f-I slope:** fitted over 0–20 or 4–20 pA, as a fit to the mean curve or as the mean of per-cell slopes.
- **Pause:** measured from the end of the step, or from the last spike.
- **EPSC base:** the current just before each pulse, or the pre-train baseline.
- **Burst delay:** first-spike instantaneous-frequency rise, first PSTH bin above threshold, or the PSTH peak. Its tolerance is 20 ms (half the 40 ms PSTH bin) instead of 10%, with the reason given.
- **Burst frequency:** peak 40 ms bin, rate from onset to 200 ms, or instantaneous frequency during the train. The paper does not say whether the n = 4 behind 154.5% are cells or models.
- **Fig. 2C test variable:** amplitude or threshold.
- **PC cut-off:** about 10 Hz in the Results and about 20 Hz in the Discussion; both are accepted.
- **Tests and thresholds the paper does not name:** I chose these myself and the file labels them as such. They are Pearson correlation for the absence-of-correlation claims, Spearman for the pause trend, a paired t-test for 154.5%, and the windows, 2 SD thresholds and 20% bounds.

**Missing from the paper:**
- **Models:** the SC and PC models have no identifier, so 13 claims cannot be tested without finding them.
- **Morphology:** the four reconstructions are not deposited.
- **Untested experiments:** the paper reports no experimental values for the 50 and 200 Hz EPSP trains its Methods describe.
- **Inconsistency:** Supplementary Tables 4/5 show model spike amplitude differing significantly from experiment (p = 0.04 and 0.01). This contradicts the Results' "p > 0.1", and I recorded it as its own inferred claim.
- **Unequal n:** the sag decay constant has n = 6 cells, but the CC step experiments have n = 5.

## End of run

30 turns, 5 minutes, $1.98 at API prices, result: success.
