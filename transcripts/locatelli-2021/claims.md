# locatelli-2021 · claims · run 50776780497

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -50; ls paper/ claims/ | head; ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,200p docs/protocol.md; ls -la paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat claims/fouke-2025.yaml | head -150; cat papers/datasets/locatelli-2021.yaml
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
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.3013-19.2020.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.3013-19.2020.txt",
 "offset": 671,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "extended data|supplement|github|code avail|data avail|ebrains|knowledge graph" paper/*.txt | head; python tools/claims_check.py --help 2>&1 | head -20; ls paper/ | grep -i desc
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -ril "jnfa-hdp" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v transcripts | head;
```

```
./targets/ebrains_choices.yaml
./targets/ebrains.json
./papers/manifest.yaml
./papers/match/ebrains-jnfa-hdp.yaml
./papers/datasets/locatelli-2021.yaml
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'jnfa' in json.dumps(t).lower(): print(json.dumps(t,indent=1)[:3000])
"; cat papers/match/ebrains-jnfa-hdp.yaml | head -40
```

```
{
 "id": "jnfa-hdp",
 "kg_id": "17196b79-04db-4ea4-bb69-d20aab6f1d62",
 "name": "Whole cell patch-clamp recordings of cerebellar Golgi cells",
 "url": "https://search.kg.ebrains.eu/instances/17196b79-04db-4ea4-bb69-d20aab6f1d62",
 "doi": "10.25493/JNFA-HDP",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/JNFA-HDP"
 ],
 "released": "2020-03-26",
 "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
 "description": "The Golgi cells, together with granule cells and mossy fibers, form a neuronal microcircuit regulating information transfer at the cerebellum input stage. In order to further investigate the Golgi cells properties and their excitatory synapses, whole-cell patch-clamp recordings were performed on acute parasagittal cerebellar slices obtained from juvenile GlyT2-GFP mice (p16-p21). Passive Golgi cells parameters were extracted in voltage-clamp mode by analyzing current relaxation induced by step voltage changes (IV protocol). Excitatory synaptic transmission properties were investigated by electrical stimulation of the mossy fibers bundle (5 pulses at 50 Hz, EPSC protocol, voltage-clamp mode).",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000018_PatchClamp-GolgiCells_pub/HBP-DataDescriptor_PatchGolgCs.txt",
 "asset_count": 26,
 "size_gb": 0.0193,
 "data_standards": [
  "ABF",
  "no extension"
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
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
cd  python -c "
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
cd  python -c "
import fitz;d=fitz.open('paper/10.1523-jneurosci.3013-19.2020.pdf')
for i in [1,4,5]:
  t=d[i].get_text()
  import re
  for k in ['246.4','square pulses','7.8','0.2 mM Oregon','200 m','2.03','10.4','fsEPSC','3.4']:
    for m in re.finditer(re.escape(k),t): print(i,repr(t[max(0,m.start()-40):m.end()+40]))
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftoppm pdftotext; mkdir -p $TMPDIR/pg; pdftoppm -r 110 -f 5 -l 5 -png paper/*.pdf $TMPDIR/pg/p; pdftoppm -r 110 -f 4 -l 4 -png paper/*.pdf $TMPDIR/pg/p; ls $TMPDIR/pg
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.3013-19.2020.pdf",
 "pages": "4-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "import pypdf" 2>&1; python -c "import pdfplumber" 2>&1; python -c "import pdfminer" 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfminer
ModuleNotFoundError: No module named 'pdfminer'
```

**Agent calls Bash**

```bash
cd  grep -h -i "sem" claims/*.yaml | grep -i toler | head -8; grep -l "ebrains" claims/*.yaml | head -3
```

```
criterion: Tolerance is the paper's SEM. For each pair (a V-shaped and a claw-like component of
  criterion: Tolerances are the SEMs of Supplementary Table 5, the uncertainty of each weekly mean.
    shown. The SEM is the regression's standard error. The tolerance is the paper's SEM. The
    the tolerance is the paper's SEM. The ratio uses the first-ramp slope under the same reading.
# the spread of cells, not an uncertainty of the means, and no SEM is given. Other tolerances carry
    the tolerance, and the SD and SEM over mice are both reported. Reproduced when the four means
# Tolerances. A mean printed with an SEM over mice or trials takes that SEM. A mean whose SEM is
    awake and then under KX. Expected value and its tolerance (SEM of differences) from Data S1
claims/domhof-2021.yaml
claims/jacobsen-2022.yaml
claims/modi-2019.yaml
```

**Agent**

The paper text is complete: version of record, with no supplement cited and no code linked. The EBRAINS dataset holds IV and 50 Hz EPSC voltage-clamp recordings. Next I'm writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/locatelli-2021.yaml",
 "content": "# Claims for Locatelli, Soda, Montagna, Tritto, Botta, Prestori & D'Angelo (2021), J Neurosci\n# 41(15):3307-3319, doi:10.1523/jneurosci.3013-19.2020, tested on EBRAINS JNFA-HDP.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol as stated in docs/protocol.md (version pilot-20).\n#\n# Text read. The version of record (PDF supplied by a person, text extracted with PyMuPDF), main\n# text, Materials and Methods, figure legends and Table 1. The paper cites no supplement or\n# extended data, and links no analysis code; analyses were done in pClamp10, MiniAnalysis,\n# OriginPro 8 and AIW-5.2 (Materials and Methods). The PDF could not be rendered here, so no\n# figure was read beyond its legend.\n#\n# Glyphs in the extracted text. A plus-minus sign prints as \"6\" and a minus sign as an unreadable\n# glyph; the micro sign is lost, so micrometres, micromolar and microseconds print as \"mm\", \"mM\"\n# and \"ms\" (for example \"220mm-thick\" slices, \"10 mM\" gabazine, \"200-ms\" stimulus pulses). Values\n# below are read accordingly; where the unit stays in doubt the criterion says so.\n#\n# Data the paper used. Whole-cell patch-clamp recordings from the soma of Golgi cells in acute\n# parasagittal cerebellar vermis slices (220 um) of GlyT2-GFP mice, P16 to P21, either sex, at\n# 32 C, with gabazine (10 uM) and strychnine (1 uM) in the bath. 119 cells in all (passive\n# properties, resting potential, sEPSC frequency and Rs are given for n = 119). Recordings at\n# 50 kHz, filtered at 10 kHz; EPSCs evoked by stimulation of the mossy fibre bundle in the white\n# matter (200 us pulses), at 0.1 Hz test frequency, holding at -70 mV. Responses are monosynaptic\n# (m-EPSC, latency about 2 ms) or disynaptic (d-EPSC, later peaks). Plasticity experiments: 10 to\n# 15 min control at 0.1 Hz, then theta-burst stimulation (TBS; eight 100 ms bursts at 100 Hz\n# every 250 ms) in current clamp from Vhold near -55 mV (TBShyp, LTP) or -40 mV (TBSdep, LTD),\n# then voltage clamp again; change measured after 30 min. Conditions are control (0.2 mM EGTA),\n# isolated m-EPSCs or d-EPSCs, 10 mM EGTA, 0.2 mM BAPTA, D-APV 50 uM, mibefradil 10 uM,\n# nifedipine 20 uM, D-APV with NBQX, and Ca2+ imaging with 200 uM Oregon Green BAPTA-1 (50 ms\n# frames). Measured variables are EPSC amplitude (and its % change), PPR at 20 ms, CV, Vhold,\n# Vjump, fTBS, (dF/F0)max, EPSC latency, input resistance and tau_vc, and soma and dendrite\n# sizes from confocal images.\n#\n# The dataset, from its archive title and description only (\"Whole cell patch-clamp recordings of\n# cerebellar Golgi cells\"), holds voltage-clamp recordings from GlyT2-GFP mice (p16-p21) of an IV\n# protocol (step voltage changes, for passive parameters) and an EPSC protocol (5 pulses at 50 Hz\n# on the mossy fibre bundle). It describes no TBS, drug, imaging or morphology experiment. The\n# claims on those are kept, as the paper's main findings; whether the dataset holds their data is\n# the author's to find. The paper's latency analysis used single stimuli at 0.1 Hz; the\n# dataset's EPSC protocol is a 50 Hz train, which the paper does not describe.\n#\n# Methods common to the plasticity claims, from Materials and Methods (EPSC and TBS analysis)\n# and the legends of Figures 2 to 7. EPSCs averaged and filtered at 1.5 kHz off-line; amplitude\n# is peak minus baseline; time courses average 15 contiguous EPSCs per point (5 in the\n# drug-perfusion panels 6A and 7A, read after 10 min of perfusion); changes measured after 30 min.\n# Vmean is the mean over the 100 ms of each burst of traces filtered at 100 Hz, averaged over\n# bursts; Vjump is Vmean minus Vhold (signed, as LTD values are negative). Cells were rejected\n# when the basal current at -70 mV was more negative than -150 pA or Rs changed by more than 20%.\n# Statistics are two-sided Student's t tests (paired within cells, unpaired between groups),\n# one-way ANOVA with Tukey post hoc where appropriate, alpha 0.05, means +- SEM. Left open by\n# the paper, for every amplitude change: (a) which baseline window (the whole 10 to 15 min\n# control, or its last minutes) and which post window (a 2.5 min point at 30 min, or the\n# minutes around 30 min) are compared; (b) whether the paired t test compares each cell's\n# baseline and post-TBS mean amplitudes, or tests the per-cell % changes against zero (the two\n# readings named in each criterion below).\n#\n# Tolerances. A mean printed with an SEM takes that SEM. Other reported numbers take 10%.\n# Inconsistencies in the paper itself. Control LTD Vhold is -40.9 +- 3.4 mV in the Results and\n# -41.2 +- 3.4 mV in Table 1; control LTP Vhold -57.2 +- 1.2 against +- 1.1; D-APV LTD Vhold\n# -40.2 +- 1.7 against -40.5 +- 2.0 mV. The Fig. 2D regression p is 0.0018 in the Results and\n# 0.002 in the legend.\nschema_version: 2\npaper: doi:10.1523/jneurosci.3013-19.2020\nclaims:\n- id: golgi-passive-properties\n  statement: Recorded Golgi cells had a voltage-clamp relaxation time constant (tau_vc) of 246.4\n    +- 11.8 us and an input resistance of 176.7 +- 10.8 MOhm (n = 119), indicating large neurons.\n  source: Results, paragraph 1 (identification of Golgi cells, observation 3)\n  quote: The passive properties of recorded cells, analyzed using responses to voltage steps (t vc\n    = 246.4 6 11.8 ms; Rin = 176.7 6 10.8 MV, n = 119), denounced a large neuronal size\n  expected:\n  - quantity: tau_vc, mean over cells\n    value: 246.4\n    tolerance: 11.8\n    unit: us\n  - quantity: input resistance, mean over cells\n    value: 176.7\n    tolerance: 10.8\n    unit: MOhm\n  criterion: From the IV (voltage-step) recordings in voltage clamp at a holding potential of -70\n    mV (Materials and Methods, Electrophysiological recordings), excluding cells whose basal\n    current at -70 mV is more negative than -150 pA. The paper says only that these were\n    \"analyzed using responses to voltage steps\"; it does not give the step, the fit or the\n    formula. Open, with readings. tau_vc is (a) the time constant of a single exponential fitted\n    to the decay of the capacitive current transient, or (b) the fast time constant of a double\n    exponential fit; Rin is (c) the step amplitude divided by the steady-state current change at\n    the end of the step, or (d) the same less the series resistance; the step is (e) the\n    smallest hyperpolarizing step from -70 mV, or (f) the mean over hyperpolarizing steps. The\n    unit of tau_vc prints as \"ms\" with the micro sign lost elsewhere in the text; the value is\n    read in microseconds, and the millisecond reading is reported as a variant. Reproduced when\n    under one combination of readings both means over cells fall within tolerance; partially\n    reproduced when one does.\n- id: golgi-resting-potential-firing\n  statement: Golgi cells showed spontaneous single-spike rhythmic firing at 1 to 10 Hz from an\n    average membrane potential of -50.0 +- 0.6 mV (n = 119).\n  source: Results, paragraph 1; Figure 1B\n  quote: typical single-spike rhythmic firing (1–10 Hz; Fig. 1B; Forti et al., 2006; Cesana et al.,\n    2013) from an average membrane potential\n  expected:\n  - quantity: average membrane potential\n    value: -50.0\n    tolerance: 0.6\n    unit: mV\n  - quantity: lower bound of spontaneous firing frequency range\n    value: 1\n    tolerance: 0.1\n    unit: Hz\n  - quantity: upper bound of spontaneous firing frequency range\n    value: 10\n    tolerance: 1\n    unit: Hz\n  criterion: Needs current-clamp recordings of spontaneous firing with gabazine and strychnine in\n    the bath. The paper does not say how the average membrane potential is measured during\n    firing; readings are (a) the mean voltage over a period of spontaneous firing, (b) the\n    interspike trough or the potential between spikes. Reproduced when every cell's firing rate\n    lies within 0.9 to 11 Hz and the mean potential is within tolerance under one reading.\n- id: golgi-morphology\n  statement: Eight best-preserved Alexa Fluor 594-filled cells had a soma diameter of 17.0 +- 0.8\n    um, basolateral dendrites 30.8 +- 6.1 um long and apical dendrites 70.1 +- 9.7 um long.\n  source: Results, paragraph 1 (observation 5); Figure 1B\n  quote: These cells showed a soma diameter of 17.0 6 0.8 mm (n = 8) with several basolateral\n    dendrites remaining in the granular layer (30.8 6 6.1 mm long; n = 8) and apical dendrites\n    (70.1 6 9.7 mm long; n = 8)\n  expected:\n  - quantity: soma diameter\n    value: 17.0\n    tolerance: 0.8\n    unit: um\n  - quantity: basolateral dendrite length\n    value: 30.8\n    tolerance: 6.1\n    unit: um\n  - quantity: apical dendrite length\n    value: 70.1\n    tolerance: 9.7\n    unit: um\n  criterion: Needs confocal z-stacks of filled cells reconstructed with Neurolucida (Materials and\n    Methods, Post hoc visualization). The paper does not say how the eight cells were chosen\n    beyond \"best-preserved\" or how dendrite length is summed (per dendrite or per cell).\n    Reproduced when all three means are within tolerance.\n- id: sepsc-frequency-poisson\n  statement: Spontaneous EPSCs occurred at 3.4 +- 0.3 Hz (n = 119), so that the Poisson probability\n    of one sEPSC falling by chance in the 2.5 to 15 ms window after a stimulus is 0.04, too low\n    for late evoked events to be spontaneous.\n  source: Materials and Methods, EPSC and theta-burst stimulation analysis, paragraph 2\n  quote: the frequency of sEPSCS is fsEPSC = 3.4 6 0.3 Hz, n = 119)]. In histograms shown in Figure\n    1, the probability of having one sEPSCs per trial was therefore p(1) = 0.04\n  expected:\n  - quantity: sEPSC frequency, mean over cells\n    value: 3.4\n    tolerance: 0.3\n    unit: Hz\n  - quantity: Poisson probability of one sEPSC in a 12.5 ms window\n    value: 0.04\n    tolerance: 0.004\n  criterion: sEPSCs detected with a threshold-above-baseline detector (MiniAnalysis, as for the\n    evoked events in the same section), at -70 mV with gabazine and strychnine. Open, with\n    readings. The detection threshold is not given (readings are 3 and 5 times the baseline noise\n    SD, a standard choice stated as one); the stretch counted is (a) the recording outside the\n    15 ms windows after stimuli, or (b) stimulus-free sweeps or intervals only. p(1) is\n    mu exp(-mu) with mu = fsEPSC times 0.0125 s, as the Methods give it. Reproduced when the mean\n    frequency is within tolerance under one reading and the resulting p(1) is within tolerance.\n- id: fig1c-isolated-mepsc-latency\n  statement: In 26 of 119 Golgi cells, mossy fibre stimulation evoked an isolated short-latency\n    EPSC whose latency histogram had a single narrow peak at 2.03 +- 0.1 ms, taken to be a\n    monosynaptic EPSC.\n  source: Results, EPSCs evoked in Golgi cells by mossy fiber stimulation, paragraph 1; Figure 1C\n  quote: evoked in a group of Golgi cells (26 out of 119) an isolated EPSC with short latency (Fig.\n    1C), with histograms showing a single narrow peak at 2.036 0.1 ms (n = 26)\n  expected:\n  - quantity: fraction of cells with an isolated m-EPSC\n    value: 0.218\n    tolerance: 0.022\n  - quantity: latency of the single peak\n    value: 2.03\n    tolerance: 0.1\n    unit: ms\n  criterion: Method from Materials and Methods (EPSC and TBS analysis) and Figure 1C legend.\n    Responses at -70 mV, stimulus set for 50 to 250 pA responses; events detected with a\n    threshold-above-baseline detector in the 15 ms after each stimulus, latency from stimulus\n    onset to event; latency histograms fitted with Gaussians (OriginPro, \"Gauss\"); a cell has an\n    isolated m-EPSC when its histogram shows one narrow peak. Open, with readings. The detection\n    threshold and histogram bin width are not given (a standard choice, stated as one, of 3 times\n    baseline noise SD and 0.2 ms bins, with 5 times SD as a variant); the latency is to (a) the\n    event onset, or (b) the event peak. The paper used single stimuli at 0.1 Hz; with a 50 Hz\n    train the readings are (c) the first pulse of each train only, or (d) every pulse. The\n    number of Gaussians per cell is chosen as the number of peaks visible, as the legend\n    describes. Reproduced when under one reading the peak latency is within tolerance; the\n    fraction is reported, and it is tested only if the cells are a comparable sample.\n- id: fig1c-multimodal-latency\n  statement: In the other 93 of 119 cells stimulation evoked multiple EPSCs, with a first narrow\n    latency peak at 2.04 +- 0.05 ms (n = 85) followed by later peaks at 4.3 +- 0.1 ms (n = 70),\n    6.7 +- 0.2 ms (n = 46) and 10.4 +- 0.9 ms (n = 7), of disynaptic origin (d-EPSCs).\n  source: Results, EPSCs evoked in Golgi cells by mossy fiber stimulation, paragraph 1; Figure 1C\n  quote: The latency histograms of multimodal distributions showed a first narrow peak at 2.04 6\n    0.05ms (n = 85), followed by further peaks [at 4.3 6 0.1 ms (n = 70), 6.7 6 0.2 ms (n = 46),\n    10.4 6 0.9 (n = 7), respectively]. The later peaks suggested a disynaptic origin (dEPSCs).\n  depends_on:\n  - fig1c-isolated-mepsc-latency\n  expected:\n  - quantity: first peak latency\n    value: 2.04\n    tolerance: 0.05\n    unit: ms\n  - quantity: second peak latency\n    value: 4.3\n    tolerance: 0.1\n    unit: ms\n  - quantity: third peak latency\n    value: 6.7\n    tolerance: 0.2\n    unit: ms\n  - quantity: fourth peak latency\n    value: 10.4\n    tolerance: 0.9\n    unit: ms\n  criterion: Same detection, histogram and fitting method and the same open readings as\n    fig1c-isolated-mepsc-latency. Peaks are assigned to the first, second, third or fourth\n    position in order of latency within each cell, and the mean over cells having that peak is\n    compared. Reproduced when under one reading the first and second peak means are within\n    tolerance and the later peaks, where present, are within tolerance; partially reproduced when\n    only the first two are.\n- id: fig2ab-ltd-tbsdep\n  statement: TBS delivered from a depolarized Vhold (-40.9 +- 3.4 mV) induced LTD; m-EPSC amplitude\n    decreased by 35.2 +- 8.6% (n = 7) and d-EPSC amplitude by 47.1 +- 12.82% (n = 6).\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 2; Figure 2A,B\n  quote: both m-EPSC and d-EPSC amplitude decreased by\n  statistics:\n  - about: m-EPSC amplitude after against before TBSdep\n    test: Student's paired t test\n    p: 0.036\n    n: 7 cells\n  - about: d-EPSC amplitude after against before TBSdep\n    test: Student's paired t test\n    p: 0.048\n    n: 6 cells\n  expected:\n  - quantity: m-EPSC amplitude change after TBSdep\n    value: -35.2\n    tolerance: 8.6\n    unit: '%'\n  - quantity: d-EPSC amplitude change after TBSdep\n    value: -47.1\n    tolerance: 12.82\n    unit: '%'\n  - quantity: Vhold for TBSdep\n    value: -40.9\n    tolerance: 3.4\n    unit: mV\n  criterion: Change after 30 min against the 10 to 15 min control at 0.1 Hz and -70 mV (Materials\n    and Methods, EPSC and TBS analysis), m-EPSC and d-EPSC separated by latency as in Figure 1.\n    The windows and the form of the paired test are open (see the opening comment, readings a\n    and b). Reproduced when both mean changes are within tolerance and both paired tests give p\n    < 0.05 under one reading.\n- id: fig2ab-ltp-tbshyp\n  statement: TBS delivered from a hyperpolarized Vhold (-57.2 +- 1.2 mV, significantly different\n    from the LTD Vhold) induced LTP; m-EPSC amplitude increased by 46.2 +- 7.2% and d-EPSC\n    amplitude by 30.6 +- 8.2% (n = 6 each).\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 2; Figure 2A,B\n  quote: m-EPSC and dEPSC amplitude increased by 46.2 6 7.2% (n = 6; Student’s paired t test, p =\n    0.007) and 30.6 6 8.2% (n = 6; Student’s paired t test, p = 0.049; Fig. 2A,B)\n  statistics:\n  - about: m-EPSC amplitude after against before TBShyp\n    test: Student's paired t test\n    p: 0.007\n    n: 6 cells\n  - about: d-EPSC amplitude after against before TBShyp\n    test: Student's paired t test\n    p: 0.049\n    n: 6 cells\n  - about: Vhold of TBShyp against TBSdep\n    test: Student's unpaired t test\n    p: 0.002\n    n: 6 and 7 cells\n  expected:\n  - quantity: m-EPSC amplitude change after TBShyp\n    value: 46.2\n    tolerance: 7.2\n    unit: '%'\n  - quantity: d-EPSC amplitude change after TBShyp\n    value: 30.6\n    tolerance: 8.2\n    unit: '%'\n  - quantity: Vhold for TBShyp\n    value: -57.2\n    tolerance: 1.2\n    unit: mV\n  criterion: As fig2ab-ltd-tbsdep, with the same open readings. Reproduced when both mean changes\n    are within tolerance, both paired tests give p < 0.05 and the unpaired test of Vhold between\n    the TBShyp and TBSdep cells gives p < 0.05 under one reading.\n- id: fig2c-vjump\n  statement: During TBS, cells showing LTP had a depolarizing hump (Vjump 10.0 +- 1.9 mV, n = 6),\n    while cells showing LTD had none (Vjump -0.99 +- 0.54 mV, n = 7), a significant difference.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 3; Figure 2C\n  quote: TBS was unable to generate a clear depolarizing hump (Vjump = �0.99 6 0.54 mV, n = 7;\n    Student’s unpaired t test, p = 0.0016)\n  statistics:\n  - about: Vjump in LTP against LTD cells\n    test: Student's unpaired t test\n    p: 0.0016\n    n: 6 and 7 cells\n  expected:\n  - quantity: Vjump, LTP cells\n    value: 10.0\n    tolerance: 1.9\n    unit: mV\n  - quantity: Vjump, LTD cells\n    value: -0.99\n    tolerance: 0.54\n    unit: mV\n  criterion: Vmean is the mean of the per-burst averages over the 100 ms of each of the eight\n    bursts, on traces filtered at 100 Hz; Vjump is Vmean minus Vhold (Materials and Methods, EPSC\n    and TBS analysis). Open, with readings. Vhold is (a) the mean potential just before the\n    first burst, or (b) the mean over a longer pre-TBS stretch; the window length is not given.\n    Reproduced when both means are within tolerance and the unpaired t test gives p < 0.05\n    under one reading.\n- id: fig2c-ftbs-not-different\n  statement: Spike frequency during TBS was 33.7 +- 8.7 Hz in LTP cells and 20.0 +- 4.7 Hz in LTD\n    cells, a difference that was not significant.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 3; Figure 2C\n  quote: Although the average action potential discharge frequency was higher in Golgi cells\n    showing LTP than in those showing LTD, the difference was not statistically significant\n    (Student’s unpaired t test, p = 0.2)\n  statistics:\n  - test: Student's unpaired t test\n    p: 0.2\n    n: 6 and 7 cells\n  expected:\n  - quantity: fTBS, LTP cells\n    value: 33.7\n    tolerance: 8.7\n    unit: Hz\n  - quantity: fTBS, LTD cells\n    value: 20.0\n    tolerance: 4.7\n    unit: Hz\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's unpaired t test\n    at alpha 0.05 between LTP and LTD cells. fTBS is the spike count during TBS divided by\n    time; open, with readings, whether the time is (a) the summed burst duration (8 x 100 ms) or\n    (b) the whole TBS from first to last burst. Reproduced when the test gives p >= 0.05; the\n    difference is reported either way.\n- id: fig2c-no-spikes-apv-nbqx\n  statement: With D-APV and NBQX in the bath, TBS (Vhold -45.1 +- 1.6 mV, n = 4) generated no\n    spikes, so the Golgi cell was activated through synaptic receptors and not directly.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 3; Figure 2C\n  quote: In this condition, no spike generation occurred (Fig. 2C), indicating that the Golgi cell\n    was normally activated through synaptic receptor stimulation\n  inferred: null\n  criterion: Reproduced when no action potential occurs during TBS in any of the D-APV plus NBQX\n    recordings. Spikes are counted with the same detection as fTBS.\n- id: fig2d-vhold-correlation\n  statement: m-EPSC change was negatively and linearly related to Vhold (R2 = 0.57, n = 13), with\n    LTD at depolarized and LTP at hyperpolarized Vhold.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 4; Figure 2D\n  quote: The m-EPSC changes obtained at different Vhold showed a significant negative linear\n    correlation (R2 = 0.57; one-way ANOVA, p = 0.0018)\n  statistics:\n  - test: linear regression, F test (one-way ANOVA of the regression)\n    statistic: R2 = 0.57\n    p: 0.0018\n    n: 13 cells\n  expected:\n  - quantity: R2 of m-EPSC change on Vhold\n    value: 0.57\n    tolerance: 0.057\n  criterion: Ordinary least-squares regression of each cell's % m-EPSC change on its Vhold over\n    the 13 control cells of fig2ab-ltd-tbsdep and fig2ab-ltp-tbshyp (Figure 2D legend). Reproduced\n    when the slope is negative, the F test gives p < 0.05 and R2 is within tolerance.\n  depends_on:\n  - fig2ab-ltd-tbsdep\n  - fig2ab-ltp-tbshyp\n- id: fig2d-ratio-no-correlation\n  statement: The m-EPSC/d-EPSC ratio was not correlated with the magnitude of plasticity, in LTP\n    (n = 8) or LTD (n = 12) cells, implying that the two induction processes are independent.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 4; Figure 2D\n  quote: we did not observe any correlation between the mEPSC/d-EPSC ratio and the magnitude of\n    d-EPSC plasticity\n  statistics:\n  - about: LTP cells\n    test: linear regression, F test\n    statistic: R2 = -0.045 (as printed)\n    p: 0.43\n    n: 8 cells\n  - about: LTD cells\n    test: linear regression, F test\n    statistic: R2 = -0.08 (as printed)\n    p: 0.7\n    n: 12 cells\n  criterion: A claim of absence, judged on the paper's test, a linear regression with its F test\n    at alpha 0.05, separately in LTP and LTD cells. Open, with readings. The Results say the\n    plasticity measured is that of the d-EPSC and the Figure 2D legend says the m-EPSC; both are\n    run, and (a) the m-EPSC reading follows the legend's axis, (b) the d-EPSC the Results. The\n    ratio is the baseline m-EPSC amplitude over the baseline d-EPSC amplitude. The negative R2\n    printed suggests an adjusted R2, which is reported alongside. Reproduced when neither\n    regression gives p < 0.05 under the reading run; the slopes are reported either way.\n  depends_on:\n  - fig2ab-ltd-tbsdep\n  - fig2ab-ltp-tbshyp\n- id: fig3ab-isolated-inputs\n  statement: Isolated m-EPSCs and isolated d-EPSCs each showed LTP after TBShyp and LTD after\n    TBSdep (m-EPSC 42.9 +- 17.6% and -28.4 +- 7.3%; d-EPSC 40.5 +- 11.1% and -34.9 +- 7.7%; n = 4\n    each).\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 5; Figure 3A,B\n  quote: Both m-EPSCs and d-EPSCS showed LTP (m-EPSC, 42.9 6 17.6%, n = 4; Student’s paired t test,\n    p = 0.04; d-EPSC, 40.5 6 11.1%, n = 4; Student’s paired t test, p = 0.01) and LTD\n  statistics:\n  - about: isolated m-EPSC LTP\n    test: Student's paired t test\n    p: 0.04\n    n: 4 cells\n  - about: isolated d-EPSC LTP\n    test: Student's paired t test\n    p: 0.01\n    n: 4 cells\n  - about: isolated m-EPSC LTD\n    test: Student's paired t test\n    p: 0.01\n    n: 4 cells\n  - about: isolated d-EPSC LTD\n    test: Student's paired t test\n    p: 0.04\n    n: 4 cells\n  expected:\n  - quantity: isolated m-EPSC change after TBShyp\n    value: 42.9\n    tolerance: 17.6\n    unit: '%'\n  - quantity: isolated d-EPSC change after TBShyp\n    value: 40.5\n    tolerance: 11.1\n    unit: '%'\n  - quantity: isolated m-EPSC change after TBSdep\n    value: -28.4\n    tolerance: 7.3\n    unit: '%'\n  - quantity: isolated d-EPSC change after TBSdep\n    value: -34.9\n    tolerance: 7.7\n    unit: '%'\n  criterion: Cells with isolated m-EPSCs or isolated d-EPSCs as classified in Figure 1; amplitude\n    change as fig2ab-ltd-tbsdep, with the same open readings. Reproduced when all four means are\n    within tolerance and all four paired tests give p < 0.05 under one reading; partially\n    reproduced when two or three do.\n  depends_on:\n  - fig1c-isolated-mepsc-latency\n- id: fig3c-cv-ppr-within\n  statement: Neither the m-EPSC CV nor the PPR changed significantly during LTP (CV -20.8 +- 9.9%,\n    PPR -24.8 +- 8.2%) or LTD (CV 6.0 +- 7.4%, PPR 1.3 +- 5.7%), n = 4 each.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 6; Figure 3C\n  quote: although the m-EPSC changes in CV and PPR were non statistically significant\n  statistics:\n  - about: CV change during LTP\n    test: Student's paired t test\n    p: 0.18\n    n: 4 cells\n  - about: PPR change during LTP\n    test: Student's paired t test\n    p: 0.13\n    n: 4 cells\n  - about: CV change during LTD\n    test: Student's paired t test\n    p: 0.3\n    n: 4 cells\n  - about: PPR change during LTD\n    test: Student's paired t test\n    p: 0.9\n    n: 4 cells\n  expected:\n  - quantity: CV change, LTP\n    value: -20.8\n    tolerance: 9.9\n    unit: '%'\n  - quantity: PPR change, LTP\n    value: -24.8\n    tolerance: 8.2\n    unit: '%'\n  - quantity: CV change, LTD\n    value: 6.0\n    tolerance: 7.4\n    unit: '%'\n  - quantity: PPR change, LTD\n    value: 1.3\n    tolerance: 5.7\n    unit: '%'\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's paired t test\n    at alpha 0.05 before against after TBS, for each of the four measures. PPR is the second over\n    the first m-EPSC of a pair at 20 ms interval (Results, same paragraph); CV is the SD over\n    the mean of m-EPSC amplitudes. Open, with readings. PPR is (a) the ratio of the mean\n    amplitudes, or (b) the mean of per-sweep ratios; CV is computed over the sweeps of (c) the\n    whole baseline and post window, or (d) matched numbers of sweeps. Reproduced when none of\n    the four tests gives p < 0.05; the changes are reported either way.\n  depends_on:\n  - fig3ab-isolated-inputs\n- id: fig3c-cv-ppr-ltp-vs-ltd\n  statement: The CV and PPR changes differed significantly between LTP and LTD, suggesting that\n    LTP and LTD expression mechanisms are not symmetric.\n  source: Results, Voltage-dependent plasticity at mf-Golgi cell synapses, paragraph 6; Figure 3C\n  quote: they significantly differed from LTP to LTD (p = 0.047 for CV and p = 0.044 for PPR,\n    Student’s unpaired t test)\n  statistics:\n  - about: CV change, LTP against LTD\n    test: Student's unpaired t test\n    p: 0.047\n    n: 4 and 4 cells\n  - about: PPR change, LTP against LTD\n    test: Student's unpaired t test\n    p: 0.044\n    n: 4 and 4 cells\n  criterion: Per-cell % changes of CV and PPR as in fig3c-cv-ppr-within, with the same readings,\n    compared between LTP and LTD cells by a two-sided Student's unpaired t test. Reproduced when\n    both give p < 0.05 with CV and PPR decreasing more in LTP, under one reading; partially\n    reproduced when one does.\n  depends_on:\n  - fig3c-cv-ppr-within\n- id: fig4ab-egta-blocks-plasticity\n  statement: With 10 mM EGTA in the pipette neither LTP (m-EPSC -4.2 +- 4.4%, n = 5; d-EPSC -7.5 +-\n    6.0%, n = 7) nor LTD (m-EPSC 0.78 +- 6.8%, n = 5; d-EPSC 6.7 +- 15.2%, n = 5) was induced.\n  source: Results, LTP and LTD require an elevation of postsynaptic Ca2+, paragraph 1; Figure 4A,B\n  quote: The 10 mM EGTA prevented both LTP\n  statistics:\n  - about: m-EPSC after TBShyp\n    test: Student's paired t test\n    p: 0.53\n    n: 5 cells\n  - about: d-EPSC after TBShyp\n    test: Student's paired t test\n    p: 0.35\n    n: 7 cells\n  - about: m-EPSC after TBSdep\n    test: Student's paired t test\n    p: 0.8\n    n: 5 cells\n  - about: d-EPSC after TBSdep\n    test: Student's paired t test\n    p: 0.3\n    n: 5 cells\n  expected:\n  - quantity: m-EPSC change after TBShyp, 10 mM EGTA\n    value: -4.2\n    tolerance: 4.4\n    unit: '%'\n  - quantity: d-EPSC change after TBShyp, 10 mM EGTA\n    value: -7.5\n    tolerance: 6.0\n    unit: '%'\n  - quantity: m-EPSC change after TBSdep, 10 mM EGTA\n    value: 0.78\n    tolerance: 6.8\n    unit: '%'\n  - quantity: d-EPSC change after TBSdep, 10 mM EGTA\n    value: 6.7\n    tolerance: 15.2\n    unit: '%'\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's paired t test at\n    alpha 0.05 for each of the four changes, after about 15 min of EGTA perfusion before TBS\n    (Results, same paragraph). Windows and test form as in the opening comment. Reproduced when\n    none of the four tests gives p < 0.05; the changes are reported either way.\n- id: fig4c-egta-excitation\n  statement: With 10 mM EGTA, TBShyp gave weaker excitation (Vjump 4.4 +- 1.1 mV, fTBS 7.5 +- 6.3\n    Hz) and TBSdep stronger excitation (Vjump 3.8 +- 1.6 mV, fTBS 39.0 +- 3.4 Hz) than in control\n    (n = 5 each).\n  source: Results, LTP and LTD require an elevation of postsynaptic Ca2+, paragraph 1; Figure 4C\n  quote: TBShyp (�59.3 6 0.8 mV, n = 5; Table 1) showed a weaker Golgi cell excitation (Vjump = 4.4\n    6 1.1 mV, n = 5; Student’s unpaired t test, p = 0.035) accompanied by reduced action potential\n    discharge\n  statistics:\n  - about: Vjump, TBShyp, EGTA against control\n    test: Student's unpaired t test\n    p: 0.035\n  - about: fTBS, TBShyp, EGTA against control\n    test: Student's unpaired t test\n    p: 0.038\n  - about: Vjump, TBSdep, EGTA against control\n    test: Student's unpaired t test\n    p: 0.034\n  - about: fTBS, TBSdep, EGTA against control\n    test: Student's unpaired t test\n    p: 0.008\n  expected:\n  - quantity: Vjump, TBShyp, EGTA\n    value: 4.4\n    tolerance: 1.1\n    unit: mV\n  - quantity: fTBS, TBShyp, EGTA\n    value: 7.5\n    tolerance: 6.3\n    unit: Hz\n  - quantity: Vjump, TBSdep, EGTA\n    value: 3.8\n    tolerance: 1.6\n    unit: mV\n  - quantity: fTBS, TBSdep, EGTA\n    value: 39.0\n    tolerance: 3.4\n    unit: Hz\n  criterion: Vjump and fTBS as in fig2c-vjump and fig2c-ftbs-not-different, with the same\n    readings; each compared with the control cells of Figure 2 by a two-sided Student's unpaired\n    t test. Reproduced when all four means are within tolerance and all four tests give p < 0.05\n    in the stated direction, under one reading.\n  depends_on:\n  - fig2c-vjump\n- id: fig5a-calcium-hyp-greater\n  statement: The dendritic Ca2+ rise in basolateral dendrites was larger with TBShyp than with\n    TBSdep, (dF/F0)max 0.23 +- 0.02 against 0.13 +- 0.02 (n = 6 cells, 13 dendrites).\n  source: Results, Voltage dependence of intracellular Ca2+ changes during induction, paragraph 1;\n    Figure 5A,B\n  quote: was significantly higher with TBShyp than TBSdep\n  statistics:\n  - test: Student's paired t test\n    p: 3.7e-6\n    n: 6 cells, 13 dendrites\n  expected:\n  - quantity: (dF/F0)max with TBShyp\n    value: 0.23\n    tolerance: 0.02\n  - quantity: (dF/F0)max with TBSdep\n    value: 0.13\n    tolerance: 0.02\n  criterion: dF/F0 per ROI from background-subtracted fluorescence, F0 the mean of four images\n    before the stimulus, ROIs drawn by eye on basolateral dendrites (Materials and Methods,\n    Calcium imaging); the maximum over the frames after TBS onset. The p-value with n = 6\n    implies the paired test pairs the 13 dendrites; open, with readings, (a) pairing per\n    dendrite, (b) per cell. Reproduced when both means are within tolerance and the paired test\n    gives p < 0.05 with TBShyp larger, under one reading.\n- id: fig5cd-bapta-same-plasticity\n  statement: With 0.2 mM BAPTA in the pipette (matching the dye's Ca2+ affinity), TBShyp still\n    induced LTP and TBSdep LTD, indistinguishable from control with 0.2 mM EGTA.\n  source: Results, Voltage dependence of intracellular Ca2+ changes during induction, paragraph 1;\n    Figure 5C,D\n  quote: These LTP and LTD were indistinguishable from those observed using 200 mM EGTA\n  statistics:\n  - about: m-EPSC LTP, BAPTA against control\n    test: Student's unpaired t test\n    p: 0.98\n  - about: d-EPSC LTP, BAPTA against control\n    test: Student's unpaired t test\n    p: 0.31\n  - about: m-EPSC LTD, BAPTA against control\n    test: Student's unpaired t test\n    p: 0.45\n  - about: d-EPSC LTD, BAPTA against control\n    test: Student's unpaired t test\n    p: 0.65\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's unpaired t test\n    at alpha 0.05 of the % changes with BAPTA (n = 6 per protocol, Table 1) against the control\n    cells of Figure 2. Reproduced when none of the four tests gives p < 0.05 and the BAPTA mean\n    changes have the sign of LTP and LTD; the differences are reported either way.\n  depends_on:\n  - fig2ab-ltd-tbsdep\n  - fig2ab-ltp-tbshyp\n- id: fig5e-bapta-same-excitation\n  statement: With 0.2 mM BAPTA instead of 0.2 mM EGTA, Golgi cell excitation and spike discharge\n    during TBShyp and TBSdep were not significantly different.\n  source: Results, Voltage dependence of intracellular Ca2+ changes during induction, paragraph 1;\n    Figure 5E\n  quote: were not significantly different when using 200 mM BAPTA instead of 200 mM EGTA\n  statistics:\n  - about: Vjump, TBShyp\n    test: Student's unpaired t test\n    p: 0.12\n  - about: Vjump, TBSdep\n    test: Student's unpaired t test\n    p: 0.5\n  - about: fTBS, TBShyp\n    test: Student's unpaired t test\n    p: 0.2\n  - about: fTBS, TBSdep\n    test: Student's unpaired t test\n    p: 0.54\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's unpaired t test\n    at alpha 0.05 of Vjump and fTBS (as in fig2c-vjump and fig2c-ftbs-not-different) with BAPTA\n    against control. Reproduced when none of the four tests gives p < 0.05.\n  depends_on:\n  - fig2c-vjump\n- id: fig6ab-apv-basal\n  statement: Bath D-APV (50 uM) did not change basal transmission (m-EPSC -3.3 +- 3.1%, d-EPSC -9.7\n    +- 4.9%, n = 13).\n  source: Results, The role of NMDA receptors in LTP and LTD induction, paragraph 1; Figure 6A,B\n  quote: Bath application of D-APV (50 mM) did not produce any remarkable changes in basal\n    transmission\n  statistics:\n  - about: m-EPSC\n    test: Student's paired t test\n    p: 0.16\n    n: 13 cells\n  - about: d-EPSC\n    test: Student's paired t test\n    p: 0.13\n    n: 13 cells\n  expected:\n  - quantity: m-EPSC change with D-APV\n    value: -3.3\n    tolerance: 3.1\n    unit: '%'\n  - quantity: d-EPSC change with D-APV\n    value: -9.7\n    tolerance: 4.9\n    unit: '%'\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's paired t test at\n    alpha 0.05, before against 10 min after the start of perfusion (Figure 6A legend; points of\n    5 EPSCs). Reproduced when neither test gives p < 0.05.\n- id: fig6cd-apv-blocks-ltp\n  statement: D-APV prevented LTP by TBShyp (Vhold -54.6 +- 1.4 mV); m-EPSC changed by -8.2 +- 7.4%\n    (n = 6) and d-EPSC by -3.0 +- 20.0% (n = 7).\n  source: Results, The role of NMDA receptors in LTP and LTD induction, paragraph 1; Figure 6C,D\n  quote: but prevented the induction of LTP by TBShyp\n  statistics:\n  - about: m-EPSC\n    test: Student's paired t test\n    p: 0.18\n    n: 6 cells\n  - about: d-EPSC\n    test: Student's paired t test\n    p: 0.7\n    n: 7 cells\n  expected:\n  - quantity: m-EPSC change after TBShyp in D-APV\n    value: -8.2\n    tolerance: 7.4\n    unit: '%'\n  - quantity: d-EPSC change after TBShyp in D-APV\n    value: -3.0\n    tolerance: 20.0\n    unit: '%'\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's paired t test\n    at alpha 0.05 before against 30 min after TBShyp. Reproduced when neither test gives p <\n    0.05; the changes are reported either way.\n- id: fig6e-apv-weaker-hyp-excitation\n  statement: In D-APV, TBShyp gave weaker excitation than control (Vjump 3.6 +- 0.8 mV) and\n    reduced discharge (fTBS 2.5 +- 1.6 Hz), n = 6.\n  source: Results, The role of NMDA receptors in LTP and LTD induction, paragraph 1; Figure 6E\n  quote: TBShyp showed a weaker Golgi cell excitation compared with control\n  statistics:\n  - about: Vjump against control\n    test: Student's unpaired t test\n    p: 0.018\n  - about: fTBS against control\n    test: Student's unpaired t test\n    p: 0.015\n  expected:\n  - quantity: Vjump, TBShyp in D-APV\n    value: 3.6\n    tolerance: 0.8\n    unit: mV\n  - quantity: fTBS, TBShyp in D-APV\n    value: 2.5\n    tolerance: 1.6\n    unit: Hz\n  criterion: As fig4c-egta-excitation. Reproduced when both means are within tolerance and both\n    tests give p < 0.05 with lower values than control.\n  depends_on:\n  - fig2c-vjump\n- id: fig6cd-apv-ltd-intact\n  statement: In D-APV, TBSdep still induced LTD (m-EPSC reduced by 26.1 +- 9.5%, d-EPSC by 19.4 +-\n    6.7%, n = 7), of a magnitude not different from control, with excitation and discharge also\n    not different from control; NMDA receptors are required for LTP but not LTD.\n  source: Results, The role of NMDA receptors in LTP and LTD induction, paragraph 1; Figure 6C,D,E\n  quote: The magnitude of LTD in the presence of D-APV was not significantly different from control\n  statistics:\n  - about: m-EPSC change after TBSdep\n    test: Student's paired t test\n    p: 0.037\n    n: 7 cells\n  - about: d-EPSC change after TBSdep\n    test: Student's paired t test\n    p: 0.05\n    n: 7 cells\n  - about: LTD magnitude, D-APV against control\n    test: Student's unpaired t test\n    p: 0.49\n  - about: Golgi cell excitation, D-APV against control\n    test: Student's unpaired t test\n    p: 0.7\n  - about: fTBS, D-APV against control\n    test: Student's unpaired t test\n    p: 0.73\n  expected:\n  - quantity: m-EPSC reduction after TBSdep in D-APV\n    value: 26.1\n    tolerance: 9.5\n    unit: '%'\n  - quantity: d-EPSC reduction after TBSdep in D-APV\n    value: 19.4\n    tolerance: 6.7\n    unit: '%'\n  criterion: The text says amplitudes \"were reduced to\" 26.1 and 19.4%. Readings are (a) reduced by\n    that amount, a change of -26.1 and -19.4% (supported by the statement that LTD did not differ\n    from the -35.2% of control), or (b) reduced to that fraction of baseline. The d-EPSC paired\n    test is printed at p = 0.05, on the threshold; it is counted as significant, as the paper\n    counts it. Reproduced when under one reading both reductions are within tolerance, the\n    m-EPSC paired test gives p < 0.05, and the unpaired tests against control (LTD magnitude,\n    Vjump, fTBS) give p >= 0.05.\n  depends_on:\n  - fig2ab-ltd-tbsdep\n  - fig2c-vjump\n- id: fig7ab-blockers-basal\n  statement: Neither mibefradil (10 uM, n = 6) nor nifedipine (20 uM, n = 5) significantly changed\n    basal transmission.\n  source: Results, The role of voltage-gated calcium channels in LTP and LTD induction, paragraphs 2\n    and 3; Figure 7A,B\n  quote: Note that neither mibefradil or nifedipine produced any remarkable changes in basal\n    transmission.\n  statistics:\n  - about: m-EPSC, mibefradil\n    test: Student's paired t test\n    p: 0.16\n    n: 6 cells\n  - about: d-EPSC, mibefradil\n    test: Student's paired t test\n    p: 0.17\n    n: 6 cells\n  - about: m-EPSC, nifedipine\n    test: Student's paired t test\n    p: 0.7\n    n: 5 cells\n  - about: d-EPSC, nifedipine\n    test: Student's paired t test\n    p: 0.7\n    n: 5 cells\n  expected:\n  - quantity: m-EPSC change, mibefradil\n    value: -6.5\n    tolerance: 1.5\n    unit: '%'\n  - quantity: d-EPSC change, mibefradil\n    value: -15.3\n    tolerance: 8.8\n    unit: '%'\n  - quantity: m-EPSC change, nifedipine\n    value: -0.1\n    tolerance: 4.1\n    unit: '%'\n  - quantity: d-EPSC change, nifedipine\n    value: -16.8\n    tolerance: 1.36\n    unit: '%'\n  criterion: A claim of absence, judged on the paper's test, a two-sided Student's paired t test\n    at alpha 0.05, before against 10 min after the start of perfusion (Figure 7A legend). The\n    printed values are read with the text's glyph for plus-minus (\"-0.16 4.1\" as -0.1 +- 4.1, and\n    \"-16.86 1.36\" as -16.8 +- 1.36); a -16.8 +- 1.36% change in 5 cells with p = 0.7, and -6.5\n    +- 1.5% in 6 cells with p = 0.16, do not agree with a paired t test, so the printed numbers\n    may be garbled. Reproduced when none of the four tests gives p < 0.05; the changes are\n    reported either way.\n- id: fig7cd-mibefradil-blocks-ltp\n  statement: Mibefradil prevented LTP by TBShyp (Vhold -58.2 +- 0.9 mV); m-EPSC changed by -22.2 +-\n    9.2% and d-EPSC by -4.4 +- 10.0% (n = 6), and TBS gave weaker excitation (Vjump 3.9 +- 0.3 mV)\n    and reduced discharge (fTBS 8.3 +- 5.06 Hz) than control.\n  source: Results, The role of voltage-gated calcium channels in LTP and LTD induction, paragraph 2;\n    Figure 7C,D,E\n  quote: but prevented the induction of LTP by TBShyp (Vhold = �58.2 6 0.9 mV; n = 6; Table 1)\n  statistics:\n  - about: m-EPSC change\n    test: Student's paired t test\n    p: 0.16\n    n: 6 cells\n  - about: d-EPSC change\n    test: Student's paired t test\n    p: 0.47\n    n: 6 cells\n  - about: Vjump against control\n    test: Student's unpaired t test\n    p: 0.024\n  - about: fTBS against control\n    test: Student's unpaired t test\n    p: 0.035\n  expected:\n  - quantity: m-EPSC change after TBShyp in mibefradil\n    value: -22.2\n    tolerance: 9.2\n    unit: '%'\n  - quantity: d-EPSC change after TBShyp in mibefradil\n    value: -4.4\n    tolerance: 10.0\n    unit: '%'\n  - quantity: Vjump, TBShyp in mibefradil\n    value: 3.9\n    tolerance: 0.3\n    unit: mV\n  - quantity: fTBS, TBShyp in mibefradil\n    value: 8.3\n    tolerance: 5.06\n    unit: Hz\n  criterion: LTP blockade is a claim of absence, judged on the paper's test, a two-sided Student's\n    paired t test at alpha 0.05 for m-EPSC and d-EPSC. Reproduced when neither paired test gives\n    p < 0.05 and both Vjump and fTBS are lower than control with unpaired t test p < 0.05\n    (readings as fig2c-vjump); the changes are reported either way.\n  depends_on:\n  - fig2c-vjump\n- id: fig7cd-nifedipine-blocks-ltd\n  statement: Nifedipine blocked LTD by TBSdep (Vhold -43.5 +- 1.1 mV); m-EPSC changed by -1.2 +-\n    7.5% and d-EPSC by -6.5 +- 9.9% (n = 5); TBS gave stronger excitation than control (Vjump 5.1\n    +- 2.3 mV) with discharge not different (fTBS 26.5 +- 5.4 Hz).\n  source: Results, The role of voltage-gated calcium channels in LTP and LTD induction, paragraph 3;\n    Figure 7C,D,E\n  quote: but blocked the induction of LTD by TBSdep\n  statistics:\n  - about: m-EPSC change\n    test: Student's paired t test\n    p: 0.37\n    n: 5 cells\n  - about: d-EPSC change\n    test: Student's paired t test\n    p: 0.42\n    n: 5 cells\n  - about: Vjump against control\n    test: Student's unpaired t test\n    p: 0.05\n  - about: fTBS against control\n    test: Student's unpaired t test\n    p: 0.42\n  expected:\n  - quantity: m-EPSC change after TBSdep in nifedipine\n    value: -1.2\n    tolerance: 7.5\n    unit: '%'\n  - quantity: d-EPSC change after TBSdep in nifedipine\n    value: -6.5\n    tolerance: 9.9\n    unit: '%'\n  - quantity: Vjump, TBSdep in nifedipine\n    value: 5.1\n    tolerance: 2.3\n    unit: mV\n  - quantity: fTBS, TBSdep in nifedipine\n    value: 26.5\n    tolerance: 5.4\n    unit: Hz\n  criterion: LTD blockade and the unchanged discharge are claims of absence, judged on the paper's\n    tests, two-sided Student's paired (m-EPSC, d-EPSC) and unpaired (fTBS against control) t tests\n    at alpha 0.05. The Vjump difference is printed at p = 0.05 and called stronger; it is counted\n    as significant at p <= 0.05, as the paper counts it. Reproduced when neither paired test nor\n    the fTBS test gives p < 0.05 and Vjump is higher than control with p <= 0.05; partially\n    reproduced when only the LTD blockade holds.\n  depends_on:\n  - fig2c-vjump\n- id: table1-vhold-not-different\n  statement: Vhold before TBS did not differ between conditions, for LTP or for LTD.\n  source: Table 1 and its footnote\n  quote: LTP and LTD Vhold were not significantly different between different conditions.\n  statistics:\n  - about: LTP Vhold across conditions\n    test: one-way ANOVA\n    statistic: F(7, 37) = 1.39\n    p: 0.23\n  - about: LTD Vhold across conditions\n    test: one-way ANOVA\n    statistic: F(8, 40) = 1.26\n    p: 0.29\n  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA at alpha 0.05 of Vhold\n    across the conditions of Table 1, separately for LTP (control, control m-EPSC, control\n    d-EPSC, EGTA, APV, BAPTA, Ca2+ imaging, nifedipine column empty) and LTD (the same, plus\n    mibefradil column empty, and nifedipine and APV+NBQX). The table assigns nifedipine and\n    mibefradil each to one column only; as printed, nifedipine (-58.2) sits under LTP and\n    mibefradil (-43.5) under LTD, while the Results give mibefradil for TBShyp at -58.2 and\n    nifedipine for TBSdep at -43.5, so the rows read swapped and are taken from the Results.\n    Reproduced when neither ANOVA gives p < 0.05.\n"
}
```

```
File created successfully at: claims/locatelli-2021.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/locatelli-2021.yaml'
s=open(p).read()
s=s.replace("""    was normally activated through synaptic receptor stimulation
  inferred: null
""","""    was normally activated through synaptic receptor stimulation
""")
i=s.index("  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA at alpha 0.05 of Vhold")
s=s[:i]+"""  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA at alpha 0.05 of Vhold
    across the conditions of Table 1, separately for LTP (eight groups, matching F(7, 37); control,
    control m-EPSC, control d-EPSC, EGTA, APV, BAPTA, Ca2+ imaging and the drug at -58.2 mV) and
    LTD (nine groups, matching F(8, 40); the same six control and buffer groups, Ca2+ imaging, the
    drug at -43.5 mV and APV+NBQX). In the extracted table the drug at -58.2 mV is labelled
    nifedipine and the one at -43.5 mV mibefradil, while the Results give mibefradil for TBShyp at
    -58.2 mV and nifedipine for TBSdep at -43.5 mV; the groups are formed by the Results. Reproduced
    when neither ANOVA gives p < 0.05.
"""
open(p,'w').write(s)
EOF
grep -n -E "—|rather" claims/locatelli-2021.yaml; python tools/claims_check.py claims/locatelli-2021.yaml paper/10.1523-jneurosci.3013-19.2020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/locatelli-2021.yaml'
s=open(p).read()
s=s.replace("""  quote: In this condition, no spike generation occurred (Fig. 2C), indicating that the Golgi cell
    was normally activated through synaptic receptor stimulation
""","""  quote: In this condition, no spike generation occurred
""")
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/locatelli-2021.yaml paper/10.1523-jneurosci.3013-19.2020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('claims/locatelli-2021.yaml'))
for c in d['claims']:
  for k,v in c.items():
    if isinstance(v,str) and ': ' in v: print(c['id'],k)
print(sum('criterion' in c for c in d['claims']), sum('statistics' in c for c in d['claims']), sum(len(c.get('statistics',[])) for c in d['claims']))
"; git status --short
```

```
29 22 62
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
?? claims/locatelli-2021.yaml
?? scripts
```

**Agent**

I wrote `claims/locatelli-2021.yaml`. The quote checker finds every quote word for word. It reports one leftover problem, a p-value it cannot match: 3.7e-6 for Fig. 5A. The text prints it with a garbled minus sign ("3.7e�6", line 496), and I confirmed it there by reading.

**Text read:** the version of record (a PDF supplied by a person, plus its extracted text). That covers the main text, Materials and Methods, the figure legends and Table 1. The paper cites no supplement and links no code; its analyses were done in pClamp10, MiniAnalysis, OriginPro 8 and AIW-5.2. I could not render the PDF here, so I read no figure image, only the legends.

**Counts:** 29 claims, all quoted, none inferred. 22 claims carry statistics (62 entries in all), and all 29 have a criterion.

**Which claims the dataset can likely test:** going by the archive description, the dataset holds only IV-step and 50 Hz EPSC voltage-clamp recordings. So these claims are probably testable:
- passive properties (tau_vc and input resistance)
- sEPSC frequency and the Poisson argument
- EPSC latency peaks

The plasticity, drug, Ca²⁺-imaging and morphology claims are kept as the paper's main findings. Whether the dataset holds their data is for the author to check.

**Details the paper leaves open, and the readings named:**
- **Amplitude change (all plasticity claims):**
  - Which baseline and post-TBS windows are compared: the whole 10–15 min control or its last minutes, against one 2.5 min point at 30 min or the minutes around 30 min.
  - Whether the paired t test compares each cell's before and after means, or tests the % changes against zero.
- **tau_vc and input resistance:**
  - The fit: one exponential, or the fast term of two.
  - Input resistance as step over steady-state current, with or without subtracting series resistance.
  - The step: the smallest hyperpolarizing step, or the mean over hyperpolarizing steps.
  - The tau_vc unit: the extraction drops the micro sign throughout, so "246.4 ms" is read as µs, with ms run as a variant.
- **Latencies:**
  - Detection threshold and bin width are a stated standard choice (3 times the noise SD, 0.2 ms bins; 5 times SD as a variant).
  - Latency measured to event onset or to event peak.
  - The paper used single stimuli at 0.1 Hz but the dataset has 50 Hz trains, so: first pulse of each train only, or every pulse.
- **sEPSC frequency:** detection threshold (a stated choice), and which stretch is counted (outside the 15 ms post-stimulus windows, or stimulus-free stretches only).
- **Resting potential:** the mean voltage over firing, or the potential between spikes.
- **fTBS:** spikes divided by the summed burst time, or by the whole TBS duration.
- **Vhold window:** just before the first burst, or a longer pre-TBS stretch.
- **Fig. 2D ratio regression:** the Results say it is against d-EPSC plasticity, the legend says m-EPSC; both are run. The negative R² printed suggests an adjusted R².
- **PPR and CV:** ratio of means or mean of per-sweep ratios; all sweeps or matched numbers of sweeps.
- **Ca²⁺ imaging test:** paired per dendrite or per cell.
- **D-APV LTD:** "reduced to 26.1%" read as reduced by that amount (the reading the text supports), or reduced to that fraction of baseline.
- **Two p = 0.05 results counted as significant, as the paper counts them:** the D-APV d-EPSC LTD test and the nifedipine Vjump test.

**Problems in the paper itself, noted in the file:**
- Some Vhold values differ between the Results and Table 1.
- The Fig. 2D regression p is 0.0018 in the Results and 0.002 in the legend.
- Table 1's labels for nifedipine and mibefradil read swapped against the Results; the claim groups them by the Results.
- Two basal-transmission values do not fit their paired-test p-values (nifedipine d-EPSC −16.8 ± 1.36% at p = 0.7; mibefradil m-EPSC −6.5 ± 1.5% at p = 0.16). They may be garbled in print.

**Missing from the paper:** no claim lacked text it needed. The figures could not be viewed, but every claim is stated in the text or a legend.

## End of run

21 turns, 4 minutes, $1.52 at API prices, result: success.
