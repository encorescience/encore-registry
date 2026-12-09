# ramachandran-2026 · claims · run 48197174142

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; git log --stat -3 | head -40
```

```
<persisted-output>
Output too large (58.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3e65568c-6a3d-4a2e-a251-c936a83cea42/tool-results/bae2dpz3o.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper claims tools
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 447 more lines not kept]
```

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
wc -c paper/*.txt; cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3e65568c-6a3d-4a2e-a251-c936a83cea42/tool-results/bhxxrgd86.txt"
}
```

```
1	61116 paper/10.1038-s41378-026-01391-1.txt
2	DOI: 10.1038/s41378-026-01391-1
3	Version: as served by europe_pmc
4	Source: europe_pmc (PMC13402670, open access JATS)
5	Stored: 2026-12-08
6	Extracted: JATS XML flattened
7	------------------------------------------------------------------------
8	High pressure transcranial focused ultrasound stimulation induces parameter-dependent cell-type specific effects
9	
10	## Abstract
11	
12	Transcranial focused ultrasound (tFUS) is a promising technique that has been shown to have high spatial precision, deep brain penetration, and cell-type specificity. Intracranial electrophysiological recordings can measure neural responses to tFUS with high spatial and temporal resolution, but conventional silicon-based multi-electrode arrays cause vibration artifacts induced by increased tFUS pressure. In this study, using an ultraflexible nanoelectric thread electrode, we demonstrate the cell-type selective effects of tFUS under high acoustic pressure with a broad range of ultrasound parameters. We observe that their flexibility mitigates vibrations, eliminating artifacts even at high pressure levels. We observed a positive nonlinear relationship between pressure levels and both time-locked and delayed spiking responses in multiple cell types. We show that higher pressure levels produce distinct response curves across independently varied ultrasound pulse repetition frequency and duty cycle, suggesting the need for further investigation of pressure effects.
13	
14	Subject terms: Electrical and electronic engineering, Bionanoelectronics
15	
16	## Introduction
17	
18	Low-intensity transcranial focused ultrasound (tFUS) is a promising emerging neuromodulation 1 – 6 which makes use of focused ultrasound pressure waves to precisely stimulate brain tissue both in the cortex and in deep brain structures 7 , 8 with high spatial precision 2 , 9 . Initial work has shown its potential in treating neurological disorders in animal models 10 – 19 . S
[... 329 more lines not kept]
```

**Agent**

The full text, Methods and supplement are all here. The paper links no code. Next I'm checking the dataset listing and a recent claims file to match the format.

**Agent calls Bash**

```bash
cat papers/datasets/ramachandran-2026.yaml 2>/dev/null; ls papers/ | head; grep -rl "001363" papers/ targets* 2>/dev/null | head; head -60 claims/ramachandran-2025.yaml; sed -n 1,80p tools/claims_check.py
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41378-026-01391-1
title: High pressure transcranial focused ultrasound stimulation induces parameter-dependent cell-type
  specific effects
datasets:
- archive: dandi
  id: '001363'
  relation: primary
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
papers/match/001363.yaml
papers/manifest.yaml
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,400p claims/ramachandran-2025.yaml; cat papers/match/001363.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'));
x=[e for e in (d if isinstance(d,list) else d.values()) if '001363' in json.dumps(e)][:1];print(json.dumps(x,indent=1)[:3000])"
```

```
#    panel, then two-sided Wilcoxon rank-sum tests between conditions (the groups hold different
#    sessions, so a paired test does not apply), Bonferroni-corrected. Open, the groups: G1, the
#    parameter levels of the panel; G2, the levels plus the sham sessions of the same state and
#    window (the Results compare levels with sham). Bonferroni family: all pairs among the
#    groups of the Kruskal-Wallis (the paper does not give the number of comparisons). Methods
#    2.3 does not say whether the batch 2 sham was recorded in both states; if the dataset holds
#    no anesthetized sham, the parts of a criterion that compare with an anesthetized sham are
#    reported as untestable and the claim is judged on its other parts. The significance level is not stated; 0.05 after correction
#    is used, the level the paper calls significant in Results 3.2 paragraph 3; whether each
#    corrected p is also below the bound the paper prints is reported.
#  - Two-way ANOVA (Results 3.2). Factors anesthesia (awake, anesthetized) and PRF (five levels)
#    on the batch 1 PRF series, unit normalized rates, each state's own window. The model is not
#    given. A1, both main effects and their interaction, type II sums of squares; A2, main
#    effects only.
#  - Delayed-response latency (Methods 2.4; Figure 4H, 4I). A unit has a significant delayed
#    response when at least three consecutive PSTH bins are at or above baseline plus one SEM;
#    its latency is the time of the first of them. Open, the SEM: S1, the SEM over the 14
#    baseline bins of the trial-averaged PSTH; S2, the SEM over trials of the per-trial baseline
#    rate, in spikes per bin. Open, the first bin allowed ("any response after the ultrasound
#    duration"): D1, bins starting at or after 67 ms; D2, bins ending after 67 ms. Open, the time
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/dandisets.json'))
def walk(o):
  if isinstance(o,dict):
    if o.get('dandiset')=='001363': print(json.dumps(o,indent=1)); return
    for v in o.values(): walk(v)
  elif isinstance(o,list):
    for v in o: walk(v)
walk(d)"; grep -n "001363" -A8 targets/description_papers.yaml | head -30; ls schemas; python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
{
 "dandiset": "001363",
 "name": "Neural Spiking Data in the Rat Somatosensory Cortex Using a Flexible Electrode Responding to Transcranial Focused Ultrasound",
 "published_version": "0.260826.1943",
 "asset_count": 268,
 "size_gb": 181.2,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Rattus norvegicus - Norway rat"
 ],
 "approaches": [
  "electrophysiological approach"
 ],
 "papers": [
  {
   "doi": "10.1038/s41378-026-01391-1",
   "title": "High pressure transcranial focused ultrasound stimulation induces parameter-dependent cell-type specific effects",
   "relation": "IsDescribedBy",
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print([k for k in s['properties']])"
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
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf')
for i in [3,4,6]:
  d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
" && ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf",
 "pages": "4-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf",
 "pages": "7"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I can't render the supplement figures here: poppler and PyMuPDF are both missing. I'll try installing PyMuPDF once.

**Agent calls Bash**

```bash
pip install --quiet pymupdf 2>&1 | tail -2; python -c "import fitz; print('ok')"
```

```
Exit code 1
ERROR: Could not install packages due to an OSError: [Errno 30] Read-only file system: '/home/runner/.local/bin/tabulate'

Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print('ok')
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
```

**Agent calls Bash**

```bash
pip install --quiet --target $TMPDIR/pylib pymupdf 2>&1 | tail -2; cd $TMPDIR && PYTHONPATH=$TMPDIR/pylib python -c "
import fitz
d=fitz.open('paper/10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf')
for i in [3,4,6]:
  d[i].get_pixmap(dpi=100).save(f'p{i+1}.png')
print('done')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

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
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Write**

```json
{
 "file_path": "claims/ramachandran-2026.yaml",
 "content": "# Claims for Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026),\n# \"High pressure transcranial focused ultrasound stimulation induces parameter-dependent\n# cell-type specific effects\", Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-09, protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read. The version of record, open access, as served by Europe PMC (PMC13402670, JATS\n# flattened to text): Abstract, Introduction, Results, figure legends, Discussion, Conclusion,\n# Materials and methods. The supplement (41378_2026_1391_MOESM1_ESM.pdf, from the publisher)\n# was read as extracted text; its pages 4, 5 and 7 (Supplementary Figures 2, 3 and 5) were also\n# looked at as images, to see what the panels plot. No PDF of the main article was supplied,\n# so Figures 1 to 7 were read only from their legends and the Results. The paper links no\n# analysis code (it names \"custom code\" in MATLAB with the FieldTrip toolbox), so no code was\n# read.\n#\n# Data the paper used, as it reports them (Materials and methods). Ten adult male Wistar rats\n# (about 300 g), each chronically implanted with a 32-channel flexible nanoelectronic thread\n# (NET) electrode in the left or right S1 (ML -2.5 mm, AP -2 mm, depth 1 mm; 8 groups of 4\n# contacts over 1 mm of shank), recorded under 2% isoflurane at least a week after surgery.\n# tFUS from an H276 128-element random array (f0 1.5 MHz), 67 ms ultrasound duration, a\n# trial every 2 s with 10% jitter, 505 trials per recording (legends say \"over 500 trials\").\n# Predicted peak-to-peak pressures 100, 400, 700, 1000 and 1300 kPa. Three series:\n#  - Pressure series (Figure 3A, Figure 4). Each pressure at PRF 1500 Hz, 30% DC (TBD 200 us),\n#    and at PRF 30 Hz, 0.6% DC (TBD 300 us... as printed; 0.6% of a 33.3 ms period is 200 us).\n#  - DC series (Figure 3B, Figure 5). PRF 1500 Hz, TBD 4, 40, 200 and 400 us (DC 0.6, 6, 30\n#    and 60%), at 1300 kPa and at 100 kPa.\n#  - PRF series (Figure 3C, Figure 6). DC 30%, PRF 30, 300, 1500, 3000 and 4500 Hz (TBD 10000,\n#    1000, 200, 100 and 67.7 us), at 1300 kPa and at 100 kPa.\n# Each series of 5 recordings was made on one day in random order, and a sham was tested with\n# ultrasound aimed at the front of the skull, off target; the sham's parameters and how many\n# sham recordings there are are not given. TDT recordings at 24 kHz, bandpass 300 Hz to 5 kHz,\n# notch at 60, 120 and 180 Hz; spikes detected and sorted in Plexon Offline Sorter\n# (Expectation-Maximization). Measured variables are the sorted units' spike times and\n# waveforms and the ultrasound trigger times. The paper also reports recordings with a rigid\n# silicon electrode at 150 and 1400 kPa (Figure 1G to 1J, 1M, 1N), signal-to-noise over six\n# weeks in one animal (Supplementary Figure 1C), Sim4Life simulations of electrode\n# displacement and acoustic radiation force (ARF, Figure 2), and brain temperature measured\n# with a fiber-optic probe in four other rats (Supplementary Figure 5). The dandiset is titled\n# \"Neural Spiking Data in the Rat Somatosensory Cortex Using a Flexible Electrode Responding to\n# Transcranial Focused Ultrasound\"; whether it holds the rigid-electrode, signal-quality or\n# temperature data is the author's to find. The simulations are computations whose model and\n# output the paper does not deposit.\n#\n# Methods shared by the claims, from Materials and methods (Electrophysiology, Statistical\n# analysis) and the legends of Figures 4 to 7. Where the paper leaves a detail open, the\n# readings it allows are named with a label. A reading of which number or subset the paper\n# means is satisfied when any reading matches; a reading of method follows the protocol (the\n# outcome is the one all readings give; when they differ, the author adopts the reading the\n# paper best supports as an assumption, or blocks the claim), with every result shown.\n#  - Units. Every sorted single unit of a recording is one observation of that recording's\n#    condition; \"The total number of single units across all channels, recordings, and animals\n#    in each group was the N used in each test\" (Statistical analysis). Units are not selected\n#    for responsiveness. A unit with no spike in the baseline window cannot be normalized and\n#    is left out (a standard choice, reported with its count).\n#  - Cell type (Electrophysiology, paragraph 2; Figure 7A, 7B). From each unit's average\n#    waveform, the initial phase (onset to first baseline crossing) and after-hyperpolarization\n#    phase (first to second baseline crossing) durations; k-means with two clusters; the\n#    cluster of shorter durations is FSU, the other RSU (Introduction, RSU and FSU are putative\n#    excitatory and inhibitory neurons). Open, the set clustered. K0, the dataset's own RSU and\n#    FSU labels if it carries them (K1 and K2 are then variants); K1, k-means per recording\n#    (Figure 7A clusters \"a representative recording\"); K2, k-means over all units pooled.\n#  - Trials. The Methods give 505 trials per recording and the legends of Figures 4 to 6\n#    \"over 500 trials\"; which 500 is not said. T1, trials 6 to 505; T2, all 505.\n#  - Response (Electrophysiology, paragraph 3; Figure 4 to 6 legends). Time 0 is the\n#    ultrasound trigger. PSTH from -0.5 to 1.5 s, bin 35.7 ms (Figure 7 legend), divided by the\n#    number of trials. Baseline is the mean rate in [-0.5, 0) s. The response is the average\n#    rate in a window as a percent of baseline (legends, \"average normalized spike rate ...\n#    computed within the specified time window and normalized to a baseline period\").\n#    Windows: time-locked 0 to 67 ms, delayed 201 to 268 ms. Open, how a window is measured,\n#    since 67, 201 and 268 ms do not fall on edges of the 35.7 ms bins. W1, the spikes in the\n#    exact window; W2, the PSTH bins that overlap the window.\n#  - Group tests (Statistical analysis; Figure 4 to 6 legends). Per panel (one cell type, one\n#    window, one series at one pressure), a Kruskal-Wallis test across the panel's conditions,\n#    the sham included (the Figure 5 and 6 legends list the sham among the conditions, and the\n#    Figure 4 Results compare pressures with sham); then post hoc two-sided Wilcoxon rank-sum\n#    tests between conditions (the groups hold units of different recordings, so no pairing\n#    is defined; if the dataset matches units across the recordings of a series, a\n#    signed-rank test on matched units is a variant), Bonferroni-corrected. Open, the\n#    Bonferroni level. B1, 0.05 divided by the number of pairs among the panel's groups; B2,\n#    uncorrected p below 0.005, the bound the Results print for post hoc tests. A level\n#    \"significantly higher than sham\" also needs its mean above the sham mean. The Kruskal-\n#    Wallis without the sham is shown as a variant.\n#  - Sham. The paper does not say which sham recording belongs to which series. S1, the sham\n#    recording(s) the dataset ties to the series, day or animal of the panel; S2, all sham\n#    recordings pooled.\n#  - Two-way ANOVA (Results, Neuronal responses to pressure increases). On unit responses of\n#    the pressure series, factors PRF/DC condition (2 levels) and pressure (5 levels), sham\n#    left out as it has no on-target pressure. The model is not given. A1, main effects and\n#    interaction, type II sums of squares; A2, main effects only.\nschema_version: 2\npaper: doi:10.1038/s41378-026-01391-1\nclaims:\n- id: fig1-flexible-no-artifact\n  statement: At about 1400 kPa, multi-unit activity recorded with a rigid electrode shows severe\n    artifacts that prevent waveform extraction, whereas with the flexible NET electrode at about\n    1300 kPa (same input voltage) the artifact is absent and clear neural waveforms can be\n    extracted.\n  source: Results, Vibrational artifact in rigid vs. flexible electrodes, paragraph 1; Figure 1G\n    to 1L\n  quote: At an estimated pressure level of 1400 kPa, recordings of multi-unit activity (MUA)\n    exhibited severe artifacts, preventing reliable waveforms extraction ... we observed complete\n    elimination of the artifact from the MUA ... and restoration of the ability to extract clear\n    neural waveforms\n  criterion: The paper shows example traces only and gives no measure. Judged with the spectral\n    measure of fig1m-vibration-peak; in addition the mean MUA (bandpassed trace) of the 0 to 67\n    ms window is compared with that of the baseline window, as the peak-to-peak amplitude of the\n    trial-averaged trace. Reproduced when the rigid 1400 kPa recording has a 1500 Hz peak and a\n    trial-averaged peak-to-peak amplitude in 0 to 67 ms at least twice its baseline value, and\n    the flexible 1300 kPa, 1500 Hz PRF recording has neither, and sorted units exist in the\n    flexible recording. The factor of two is a standard choice named here (the paper gives no\n    threshold); the ratios are reported. Not testable if the rigid recordings are not in the\n    dataset; the flexible half is then reported alone.\n- id: fig1m-vibration-peak\n  statement: The single-sided amplitude spectrum of the rigid electrode recording shows a\n    prominent peak at 1500 Hz, the applied PRF, which is absent in the flexible electrode\n    recording.\n  source: Figure 1M legend; Supplementary Figure 1A and 1B\n  quote: A prominent vibration artifact at 1500 Hz, corresponding to the applied PRF, is observed\n    in the rigid electrode recording (red arrow)\n  criterion: The paper names a single-sided amplitude spectrum and does not give the segment\n    transformed. Readings F1, the whole recording; F2, the 0 to 67 ms stimulation windows\n    concatenated. The peak is measured as the amplitude at 1500 Hz (the largest bin within 5 Hz)\n    over the median amplitude between 1000 and 2000 Hz; \"prominent\" is not quantified, so the\n    readings are a ratio above 3 and above 10. Reproduced when the rigid recording at 1400 kPa\n    passes and the flexible recording at 1300 kPa, 1500 Hz PRF, does not; the ratios are\n    reported. Not testable if the rigid recordings are not in the dataset.\n- id: fig1n-artifact-linear\n  statement: The peak-to-peak amplitude of the vibration artifact in rigid electrode recordings\n    increases linearly with the delivered pressure.\n  source: Results, Vibrational artifact in rigid vs. flexible electrodes, paragraph 1; Figure 1N\n  quote: The artifact magnitude was observed to increase linearly with the pressure delivered,\n    determined by the input voltage used to drive the transducer\n  criterion: The pressures of Figure 1N are not given in the text. Artifact amplitude per rigid\n    recording as the peak-to-peak amplitude of the trial-averaged bandpassed trace in 0 to 67 ms\n    (the paper does not define it; a standard choice). Reproduced when the amplitude rises with\n    pressure across the rigid recordings and a linear fit gives r above 0.9 (a threshold named\n    here, as the paper gives none); the fit and residuals are reported. Not testable if the\n    rigid recordings are not in the dataset.\n- id: figs1c-snr-over-weeks\n  statement: In one animal, the signal-to-noise ratio of NET recordings decreases each week after\n    implantation but the signal stays clearly separable from noise up to six weeks.\n  source: Results, Vibrational artifact in rigid vs. flexible electrodes, paragraph 1;\n    Supplementary Figure 1C\n  quote: although decreases are observed each week, signal remains clearly separable from noise\n    until the end\n  criterion: The paper does not define the signal-to-noise ratio. Readings N1, the peak-to-peak\n    amplitude of each unit's mean waveform over twice the SD of the bandpassed trace; N2, the\n    same over the RMS of the trace; averaged over units of a recording. Reproduced when, in the\n    animal with weekly recordings, the weekly averages decrease week to week (at most one\n    increase allowed, as \"decreases are observed each week\" is read from a plot of averages)\n    and every week's value stays above 1. Not testable if the weekly recordings are not in the\n    dataset.\n- id: fig2i-peak-displacement\n  statement: In the simulation, peak electrode displacement rises monotonically with pressure and\n    is larger for the flexible polyimide electrode (0.66 to 8.72 nm from 100 to 1300 kPa) than\n    for the silicon electrode (0.59 to 7.71 nm).\n  source: Results, Computer simulation and evaluation of electrode displacement, paragraph 1;\n    Figure 2I\n  quote: peak displacements for the flexible electrode were 0.66, 2.70, 4.74, 6.73, and 8.72 nm at\n    100, 400, 700, 1000, and 1300 kPa, respectively, compared with 0.59, 2.39, 4.19, 5.95, and 7.71\n    nm for the silicon electrode\n  expected:\n  - quantity: flexible peak displacement, 100 kPa\n    value: 0.66\n    tolerance: 0.066\n    unit: nm\n  - quantity: flexible peak displacement, 1300 kPa\n    value: 8.72\n    tolerance: 0.872\n    unit: nm\n  - quantity: silicon peak displacement, 100 kPa\n    value: 0.59\n    tolerance: 0.059\n    unit: nm\n  - quantity: silicon peak displacement, 1300 kPa\n    value: 7.71\n    tolerance: 0.771\n    unit: nm\n  criterion: A Sim4Life V9.2.1 simulation result, not a recording; the paper deposits neither\n    the model nor its output, and the dataset is not expected to hold them. Testable only if\n    the simulation output is found.\n- id: fig2m-relative-displacement\n  statement: Relative to brain tissue 0.3 mm away, the silicon electrode moves up to 4.43 nm more\n    than the flexible electrode, a greater mechanical mismatch.\n  source: Results, Computer simulation and evaluation of electrode displacement, paragraph 1;\n    Figure 2M\n  quote: the silicon electrode exhibited a maximum of 4.43 nm more relative movement than the\n    flexible electrode\n  expected:\n    quantity: maximum excess relative displacement, silicon over flexible\n    value: 4.43\n    tolerance: 0.443\n    unit: nm\n  criterion: A simulation result, as fig2i-peak-displacement; testable only if the simulation\n    output is found.\n- id: fig2no-arf-scales-with-pressure\n  statement: Simulated peak ARF rises monotonically with pressure in both materials, from 2.66e-3\n    to 4.58e-1 uN/mm3 in polyimide and from 2.98e-7 to 5.15e-5 uN/mm3 in silicon, between 100\n    and 1300 kPa.\n  source: Results, Computer simulation of ARF, paragraph 1; Figure 2N and 2O\n  quote: In both materials, ARF increased monotonically with pressure.\n  expected:\n  - quantity: polyimide peak ARF, 100 kPa\n    value: 0.00266\n    tolerance: 0.000266\n    unit: uN/mm3\n  - quantity: polyimide peak ARF, 1300 kPa\n    value: 0.458\n    tolerance: 0.0458\n    unit: uN/mm3\n  - quantity: silicon peak ARF, 100 kPa\n    value: 2.98e-7\n    tolerance: 2.98e-8\n    unit: uN/mm3\n  - quantity: silicon peak ARF, 1300 kPa\n    value: 5.15e-5\n    tolerance: 5.15e-6\n    unit: uN/mm3\n  criterion: A simulation result, as fig2i-peak-displacement; testable only if the simulation\n    output is found.\n- id: figs2-arf-spike-rate-correlation\n  statement: Simulated peak ARF across the five pressures correlates strongly with the RSU spike\n    rates recorded at those pressures, r = 0.9991 at 1500 Hz PRF and r = 0.9878 at 30 Hz PRF.\n  source: Results, Computer simulation of ARF, paragraph 1; Supplementary Figure 2\n  quote: strong correlation was observed between the simulated peak ARF and the experimental RSU\n    spike rates described (r = 0.9991 in 1500 Hz, r = 0.9878 in 30 Hz)\n  statistics:\n  - about: 1500 Hz PRF, 30% DC\n    test: Pearson correlation\n    statistic: r = 0.9991\n    n: five pressure levels\n  - about: 30 Hz PRF, 0.6% DC\n    test: Pearson correlation\n    statistic: r = 0.9878\n    n: five pressure levels\n  data: with_inputs\n  depends_on:\n  - fig4a-rsu-time-locked-pressure\n  expected:\n  - quantity: Pearson r, ARF against RSU spike rate, 1500 Hz\n    value: 0.9991\n    tolerance: 0.0999\n  - quantity: Pearson r, ARF against RSU spike rate, 30 Hz\n    value: 0.9878\n    tolerance: 0.0988\n  criterion: The ARF values are the paper's simulated peak ARF per pressure printed in Results,\n    Computer simulation of ARF (an input from the paper's text). The silicon values are the\n    polyimide values times a near constant, so either gives the same r; the polyimide values\n    are used. Spike rate per pressure is the mean RSU normalized response over units of the\n    pressure series (Supplementary Figure 2 min-max normalizes both series to 0 to 100%, which\n    leaves Pearson r unchanged). The window is not named; R1, time-locked (Supplementary Figure\n    3A plots RSU time-locked means against pressure); R2, delayed. Reproduced when both r are\n    within tolerance under a reading (the tolerance is 10% of r, so in effect r above 0.899 and\n    0.889). The r on per-animal means is reported as a variant.\n- id: fig4-cell-type-pattern\n  statement: Across pressures, RSUs show both time-locked and delayed responses and FSUs show only\n    delayed responses, in both PRF/DC conditions, as in the authors' earlier work.\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Figure 4A to 4H\n  quote: We observed time-locked and delayed responses from RSU (Fig. 4 A, B, E, F), and only\n    delayed responses from FSU (Fig. 4 C, D, G, H), keeping to previously observed patterns of\n    cell type specificity.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests on the pressure series. A response is present when at\n    least one pressure is significantly higher than sham. Reproduced when, in each PRF/DC\n    condition, RSU time-locked, RSU delayed and FSU delayed responses are present and no\n    pressure gives an FSU time-locked response significantly higher than sham. Partially\n    reproduced when this holds in one condition only. Absence of the FSU time-locked response\n    is judged on the paper's post hoc test as written; the Kruskal-Wallis of each FSU\n    time-locked panel and the largest FSU time-locked mean are reported.\n- id: fig4a-rsu-time-locked-pressure\n  statement: Pressure is a significant factor for RSU time-locked responses (p < 0.0001), and at\n    1500 Hz PRF nearly every pressure level differs significantly from all others, sham\n    included (p < 0.005).\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Figure 4A and 4B\n  quote: We found that pressure was a significant factor for RSU time-locked responses ( p <\n    0.0001). Using post hoc tests, we found that using 1500 Hz PRF, nearly every pressure level\n    induced a significant difference from all others including sham ( p < 0.005)\n  statistics:\n  - about: pressure as a factor, RSU time-locked\n    test: Kruskal-Wallis\n    p: 0.0001\n    p_relation: \"<\"\n  - about: pairs among pressures and sham, 1500 Hz PRF\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests, RSU, 0 to 67 ms. The Kruskal-Wallis is taken in each\n    condition (Figure 4A and 4E); \"a significant factor\" is read as holding in both (R1) or at\n    1500 Hz, the condition the next sentence is about (R2). Post hoc at 1500 Hz over the 15\n    pairs among sham and the five pressures; \"nearly every\" is not quantified and is read as at\n    least 13 of the 15 pairs significant, with every pressure differing from sham. Reproduced\n    when the Kruskal-Wallis has p < 0.0001 and the post hoc part holds; partially reproduced\n    when the Kruskal-Wallis has p < 0.0001 and at least 10 pairs are significant. The count of\n    significant pairs and the mean per pressure are reported.\n- id: figs3a-rsu-nonlinear-pressure\n  statement: Mean RSU time-locked responses increase with pressure in a nonlinear manner, fitted\n    by a quadratic curve.\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Supplementary Figure 3A\n  quote: Mean time-locked responses from RSU appear to increase in a nonlinear manner with\n    increased pressure (Supplementary Fig. 3A ).\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: Means over RSUs of the time-locked response per pressure, 1500 Hz PRF, 30% DC (the\n    condition of the sentence before; the 30 Hz condition is shown). Supplementary Figure 3A\n    fits a quadratic; no test is reported. Reproduced when the five means increase with\n    pressure and the least-squares quadratic fit of mean response on pressure has a positive\n    second-order coefficient (convex, as the figure's curve and the abstract's \"positive\n    nonlinear relationship\"). The coefficient and the R2 of linear and quadratic fits are\n    reported.\n- id: fig4efh-30hz-high-pressures-only\n  statement: At 30 Hz PRF, 0.6% DC, the effect of pressure is much smaller; only 1000 and 1300 kPa\n    give significant time-locked responses, and only 700, 1000 and 1300 kPa give significant\n    delayed responses.\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Figure 4E, 4F and 4H\n  quote: In the 30 Hz PRF condition however, the effect size was much smaller. Only 1000 kPa and\n    1300 kPa induced significant time-locked responses ... and only 700, 1000, and 1300 kPa for\n    delayed responses\n  statistics:\n  - test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests at 30 Hz; a significant response is a pressure\n    significantly higher than sham. Time-locked is RSU, 0 to 67 ms (Figure 4E). The delayed\n    sentence cites Figure 4H, the FSU delayed panel, inside an RSU passage; readings D1, FSU\n    delayed (Figure 4H); D2, RSU delayed (Figure 4F). Reproduced when, at 30 Hz, exactly 1000 and\n    1300 kPa are significant for RSU time-locked responses and, under a D reading, exactly 700,\n    1000 and 1300 kPa for delayed responses. Partially reproduced when the significant sets\n    differ by one pressure in total. \"Much smaller\" is reported as the mean RSU time-locked\n    response per pressure at 30 Hz against 1500 Hz.\n- id: fig4ae-prf-dc-factor-time-locked\n  statement: The PRF/DC condition (1500 Hz, 30% against 30 Hz, 0.6%) is a significant factor for\n    RSU time-locked responses by two-way ANOVA, with 1500 Hz PRF giving the larger time-locked\n    responses.\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Figure 4A and 4E\n  quote: The PRF/DC condition was found to be a significant factor in RSU time-locked responses\n    ( p < 0.05) using two-way ANOVA ... 1500 Hz PRF caused larger time-locked responses\n  statistics:\n  - test: two-way ANOVA\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's two-way ANOVA (A1 and A2) on RSU time-locked responses. Reproduced when\n    the PRF/DC effect has p < 0.05 and the mean over all units of all pressures is higher at\n    1500 Hz than at 30 Hz. Per-pressure means of each condition are reported.\n- id: fig4bf-prf-dc-not-factor-delayed\n  statement: The PRF/DC condition is not a significant factor for RSU delayed responses; 30 Hz\n    PRF gives larger delayed responses but the mean delayed responses of the two conditions are\n    similar.\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Figure 4B and 4F;\n    Discussion, paragraph 2\n  quote: Interestingly, PRF/DC condition was not found to be a significant factor in the delayed\n    responses ... 30 Hz PRF caused larger delayed responses, but the mean delayed responses were\n    similar between them.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: A claim of absence, judged on the paper's test, the header's two-way ANOVA (A1 and\n    A2) on RSU delayed responses (201 to 268 ms) of the pressure series, at p < 0.05. Reproduced\n    when the PRF/DC effect is not significant; not reproduced when it is. The effect size (the\n    difference of the condition means, and of the medians) is reported either way; \"30 Hz\n    caused larger delayed responses\" is not a tested part, and whether the 30 Hz median\n    exceeds the 1500 Hz median is reported. The same test on FSU delayed responses is shown as a\n    variant, as the sentence does not name the cell type and Figure 4B and 4F are RSU panels.\n- id: disc-30hz-delayed-dominant\n  statement: At 30 Hz PRF, 0.6% DC, RSU time-locked responses are substantially weaker than\n    their delayed responses, while at 1500 Hz PRF, 30% DC, time-locked responses are comparable\n    to or stronger than delayed ones.\n  source: Discussion, paragraph 2\n  quote: Under these conditions, RSUs exhibited substantially weaker time-locked responses relative\n    to delayed responses, in contrast to the first parameter set, which produced comparable or\n    stronger time-locked activity.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: RSUs of the pressure series. No test is reported. Per pressure, the mean RSU\n    time-locked response and the mean RSU delayed response, each minus 100% (the change from\n    baseline). Reproduced when at 30 Hz the time-locked change is smaller than the delayed\n    change at most pressures (at least 4 of 5) and over all pressures pooled, and at 1500 Hz the\n    time-locked change is at least that of the delayed change over all pressures pooled. \"Comparable\"\n    is not quantified; a time-locked change within 10% of the delayed change counts as\n    comparable (a choice named here). A paired Wilcoxon signed-rank test of time-locked against\n    delayed per unit is reported for each condition.\n- id: fig4dh-fsu-delayed-pressure\n  statement: FSU delayed responses depend significantly on pressure (p < 0.0001), higher pressures\n    giving significantly higher responses (p < 0.005).\n  source: Results, Neuronal responses to pressure increases, paragraph 1; Figure 4D and 4H\n  quote: The FSU delayed response also showed significant responses to pressure ( p < 0.0001) ...\n    As expected, post-hoc tests showed that higher pressure levels resulted in significantly\n    higher responses for FSU ( p < 0.005).\n  statistics:\n  - about: pressure as a factor\n    test: Kruskal-Wallis\n    p: 0.0001\n    p_relation: \"<\"\n  - about: higher against lower pressures\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests on FSU delayed responses in each condition (the text cites\n    Figure 4D and \"3H\", read as 4H, the FSU delayed panel at 30 Hz). Reproduced when, in both\n    conditions, the Kruskal-Wallis has p < 0.0001 and 1300 kPa is significantly higher than 100\n    kPa and than sham, and the means rise with pressure (Spearman rho of the five means against\n    pressure above 0.8, a threshold named here). Partially reproduced when this holds in one\n    condition. All significant pairs are reported.\n- id: fig5-dc-1300-factor\n  statement: At 1300 kPa, DC is a significant factor for RSU time-locked and delayed responses and\n    FSU delayed responses (p < 0.0001); 30% and 60% DC give significantly higher responses, and\n    every DC is significantly higher than sham (p < 0.005).\n  source: Results, Neuronal responses to varying duty cycle with constant pulse repetition\n    frequency, paragraph 1; Figure 5A, 5B and 5D\n  quote: At 1300 kPa, we found that DC was a significant factor for RSU responses, and for delayed\n    responses for FSU ( p < 0.0001). Post hoc tests found that 30% and 60% all resulted in\n    significantly higher responses ( p < 0.005), with all ultrasound conditions being found to be\n    significantly higher than sham ( p < 0.005)\n  statistics:\n  - about: DC as a factor\n    test: Kruskal-Wallis\n    p: 0.0001\n    p_relation: \"<\"\n  - about: 30% and 60% higher; every DC higher than sham\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests on the 1300 kPa DC series, for RSU 0 to 67 ms, RSU 201 to\n    268 ms and FSU 201 to 268 ms. \"Significantly higher\" for 30% and 60% does not name the\n    comparison; readings H1, each of 30% and 60% above each of 0.6% and 6%; H2, each of 30% and\n    60% above 0.6%. Parts per panel - (1) Kruskal-Wallis p < 0.0001; (2) the H reading; (3) each\n    of 0.6, 6, 30 and 60% significantly higher than sham. Reproduced when all parts hold in all\n    three panels; partially reproduced when (1) and (3) hold in all three and (2) in at least\n    one.\n- id: fig5-dc-1300-60-highest\n  statement: At 1300 kPa the highest mean response comes from 60% DC, for both RSUs and FSUs, and\n    responses generally increase with DC, while the difference from 30% DC is not significant.\n  source: Results, Neuronal responses to varying duty cycle with constant pulse repetition\n    frequency, paragraph 1; Supplementary Figure 3B; Figure 5A; Discussion, paragraph 3\n  quote: The highest mean response came from 60% for both RSU (Supplementary Fig. 3B ) and FSU\n    ... whereas at 1300 kPa, 60% showed the highest mean response, but it should be noted that\n    differences between these parameters were not statistically significant\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: Means of the 1300 kPa DC series. RSU is the time-locked response (Supplementary\n    Figure 3B plots time-locked means; the delayed means are reported); FSU is the delayed\n    response, FSUs having no time-locked response. Parts - (1) the 60% mean is the highest of the\n    four DCs for RSU and for FSU; (2) the RSU time-locked means increase from 0.6 to 6 to 30 to\n    60% (Discussion, \"responses generally increased with DC\"); (3) a claim of absence on the\n    paper's post hoc test, 30% against 60% for RSU time-locked responses, not significant.\n    Reproduced when all three hold; partially reproduced when two do. The 30 against 60% p is\n    reported either way.\n- id: fig5-dc-100\n  statement: At 100 kPa responses are much lower; DC is a significant factor for delayed responses\n    (p < 0.05); only 6% and 30% DC are significantly above sham for RSU time-locked and FSU\n    delayed responses, while most DCs give significant RSU delayed responses.\n  source: Results, Neuronal responses to varying duty cycle with constant pulse repetition\n    frequency, paragraph 1; Figure 5E, 5F and 5H\n  quote: At 100 kPa, responses were much lower. DC was still found to be a significant factor for\n    delayed responses ( p < 0.05). Only 6% and 30% were significantly greater than sham in time\n    locked responses and FSU delayed responses, although most conditions showed significant RSU\n    delayed responses ( p < 0.005)\n  statistics:\n  - about: DC as a factor, delayed responses\n    test: Kruskal-Wallis\n    p: 0.05\n    p_relation: \"<\"\n  - about: DC levels against sham\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests on the 100 kPa DC series. Parts - (1) the Kruskal-Wallis on\n    delayed responses has p < 0.05, for RSU and for FSU (\"delayed responses\" names no cell\n    type; both are required, and each is reported); (2) for RSU time-locked responses, exactly\n    6% and 30% are significantly above sham; (3) the same for FSU delayed responses; (4) at\n    least three of the four DCs are significantly above sham for RSU delayed responses; (5) the\n    mean of each RSU time-locked and FSU delayed group is lower at 100 than at 1300 kPa for the\n    same DC. Reproduced when all hold; partially reproduced when (1) and at least two others\n    hold.\n- id: fig5-dc-pressure-factor\n  statement: Comparing the 1300 and 100 kPa DC series, pressure is a significant factor (p <\n    0.05).\n  source: Results, Neuronal responses to varying duty cycle with constant pulse repetition\n    frequency, paragraph 1\n  quote: Pressure was found to be a significant factor ( p < 0.05) when comparing the 1300 and 100\n    kPa groups.\n  statistics:\n  - test: not named\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The paper names neither the test nor the response. Test readings P1, a two-way\n    ANOVA of pressure (2) by DC (4) on unit responses, sham left out (as the header's two-way\n    ANOVA, A1 and A2); P2, a Kruskal-Wallis of all 1300 kPa against all 100 kPa units, DC pooled.\n    Response readings, as no cell type or window is named, RSU time-locked, RSU delayed or FSU\n    delayed. Reproduced when the pressure effect has p < 0.05 with the 1300 kPa mean higher for\n    some response under the test readings.\n- id: disc-dc-profile-shift\n  statement: The DC response profile depends on pressure; at 100 kPa it is curved with a peak\n    around 30% DC (30% having the highest mean), while at 1300 kPa responses increase with DC,\n    and 60% DC is significantly stronger than 6% at 1300 kPa but not at 100 kPa.\n  source: Discussion, paragraph 3 and paragraph beginning 'Neuronal responses did not show';\n    Figure 5A and 5E\n  quote: At 100 kPa, varying DC produced a similar curved response profile to that previously\n    reported, with a peak around 30% DC ... For example, at 60% DC, responses at 1300 kPa were\n    significantly stronger than at 6% DC, a pattern not observed at 100 kPa.\n  depends_on:\n  - fig7a-cell-type-sorting\n  - fig5-dc-1300-60-highest\n  criterion: RSU time-locked responses of the DC series (Figure 5A and 5E, the panels the Results\n    cite for the highest means). Parts - (1) at 100 kPa the 30% mean is the highest of the four\n    and the 60% mean is below it; (2) at 1300 kPa the means increase with DC (part (2) of\n    fig5-dc-1300-60-highest); (3) the header's post hoc test of 60% against 6% is significant\n    with 60% higher at 1300 kPa and not significant at 100 kPa (a claim of absence for 100\n    kPa, on the paper's test). Reproduced when all three hold; partially reproduced when two\n    do. RSU delayed and FSU delayed are shown as variants.\n- id: fig5cg-fsu-no-time-locked-dc\n  statement: FSUs show no significant time-locked responses at any DC, at either pressure.\n  source: Results, Neuronal responses to varying duty cycle with constant pulse repetition\n    frequency, paragraph 1; Figure 5C and 5G\n  quote: FSU were not found to have any significant time-locked responses (Fig. 5 C, G).\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: A claim of absence, judged on the paper's test, the header's post hoc rank-sum of\n    each DC against sham for FSU, 0 to 67 ms, at 1300 and 100 kPa. Reproduced when no DC is\n    significantly higher than sham at either pressure; not reproduced when any is. The\n    Kruskal-Wallis of each panel and the largest FSU time-locked mean are reported.\n- id: fig6-prf-factor\n  statement: With DC held at 30%, PRF is a significant factor for both RSU and FSU responses at\n    both 1300 and 100 kPa.\n  source: Results, Neural responses to varying pulse repetition frequency with constant duty\n    cycle, paragraph 1; Figure 6\n  quote: PRF was a significant factor influencing both RSU and FSU responses for both pressure\n    conditions.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's Kruskal-Wallis on each panel of the PRF series. The responses meant are\n    not named; as FSUs have no time-locked response (same paragraph), readings Q1, RSU\n    time-locked, RSU delayed and FSU delayed; Q2, RSU time-locked and FSU delayed. Reproduced\n    when, under a reading, every named panel at both pressures has p < 0.05; partially\n    reproduced when this holds at one pressure. The Kruskal-Wallis of the FSU time-locked\n    panels is reported.\n- id: fig6-prf-1300-highest\n  statement: At 1300 kPa, 1500, 3000 and 4500 Hz PRF give the highest responses (p < 0.005), and\n    RSUs prefer 1500 or 3000 Hz.\n  source: Results, Neural responses to varying pulse repetition frequency with constant duty\n    cycle, paragraph 1; Figure 6A, 6B and 6D; Supplementary Figure 3C\n  quote: At the 1300 kPa condition, 1500, 3000, and 4500 Hz resulted in the highest responses ( p\n    < 0.005) ... RSU showed a preference for 1500 or 3000 Hz ( p < 0.005)\n  statistics:\n  - about: 1500, 3000 and 4500 Hz against lower PRFs\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: RSU preference for 1500 or 3000 Hz\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests on the 1300 kPa PRF series, RSU 0 to 67 ms, RSU 201 to 268\n    ms and FSU 201 to 268 ms. Part (1), in each panel each of 1500, 3000 and 4500 Hz is\n    significantly higher than each of 30 and 300 Hz and than sham. Part (2), RSU preference,\n    with readings U1, in an RSU panel the highest mean is at 1500 or 3000 Hz and that PRF is\n    significantly higher than 4500 Hz; U2, the highest RSU time-locked mean is at 1500 or 3000 Hz\n    (Supplementary Figure 3C) and that PRF is significantly higher than 30 and 300 Hz.\n    Reproduced when (1) holds in all three panels and (2) under a U reading; partially\n    reproduced when (1) holds in at least two panels.\n- id: fig6-prf-100\n  statement: At 100 kPa, only 1500 Hz PRF gives an RSU time-locked response significantly above\n    sham, while RSU and FSU delayed responses are significant at 1500, 3000 and 4500 Hz; pressure\n    is a significant factor (p < 0.05).\n  source: Results, Neural responses to varying pulse repetition frequency with constant duty\n    cycle, paragraph 1; Figure 6E, 6F and 6H\n  quote: In the 100 kPa condition pressure level was also a significant factor ( p < 0.05). Only\n    1500 Hz was significantly higher than sham ( p < 0.005) however for RSU time-locked responses\n    (Fig. 6E ). Delayed responses in both RSU and FSU showed significant delayed responses to\n    1500, 3000 and 4500 Hz PRF\n  statistics:\n  - about: pressure as a factor\n    test: not named\n    p: 0.05\n    p_relation: \"<\"\n  - about: 1500 Hz against sham, RSU time-locked\n    test: post hoc Wilcoxon\n    p: 0.005\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's group tests on the 100 kPa PRF series. Parts - (1) for RSU time-locked\n    responses, 1500 Hz and no other PRF is significantly higher than sham; (2) for RSU delayed\n    and for FSU delayed responses, each of 1500, 3000 and 4500 Hz is significantly higher than\n    sham (\"showed significant delayed responses to\" is read as against sham, as in part (1)); (3)\n    pressure as a factor, with the test readings of fig5-dc-pressure-factor (P1, a two-way\n    ANOVA of pressure by PRF; P2, a Kruskal-Wallis of 1300 against 100 kPa, PRF pooled) on the\n    PRF series, for some response. Reproduced when all three hold; partially reproduced when\n    two do.\n- id: fig6cg-fsu-no-time-locked-prf\n  statement: FSUs have no time-locked response at any PRF, at either pressure.\n  source: Results, Neural responses to varying pulse repetition frequency with constant duty\n    cycle, paragraph 1; Figure 6C and 6G\n  quote: In all conditions FSUs had no time-locked response (Fig. 6 C, G).\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: A claim of absence, judged as fig5cg-fsu-no-time-locked-dc on the PRF series at\n    1300 and 100 kPa. Reproduced when no PRF is significantly higher than sham at either\n    pressure; not reproduced when any is.\n- id: disc-prf-rise-then-rsu-decline\n  statement: Responses generally increase with PRF at 30% DC, although RSU responses decrease\n    beyond 1500 Hz.\n  source: Discussion, paragraph 4; Supplementary Figure 3C\n  quote: Responses generally increased with PRF, although decreases in RSU activity were observed\n    beyond 1500 Hz.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: Means of the PRF series at 1300 kPa (Supplementary Figure 3C, the RSU time-locked\n    means), and at 100 kPa as a variant. No test is reported. Reproduced when, for RSU\n    time-locked responses, the means rise from 30 to 300 to 1500 Hz and the 3000 and 4500 Hz\n    means are below the 1500 Hz mean, and for FSU delayed responses the 4500 Hz mean exceeds the\n    30 Hz mean. Partially reproduced when the RSU part holds alone.\n- id: disc-high-pressure-makes-effective\n  statement: Parameter regimes that are ineffective at low pressure become effective at high\n    pressure; 0.6% DC (at 1500 Hz) and 30 Hz PRF (at 30% DC) give significant responses at\n    1300 kPa but not at 100 kPa.\n  source: Discussion, paragraph 3; Figure 5 and Figure 6\n  quote: Notably, we also observed significant responses at 0.6% DC at high pressure, in contrast\n    to lower-pressure conditions. Similarly, when varying PRFs while holding DC constant at 30%,\n    the 30 Hz PRF, minimally effective at low pressure, elicited significant responses at high\n    pressure.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The header's post hoc test against sham, for RSU time-locked, RSU delayed and FSU\n    delayed responses. Parts - (1) 0.6% DC is significantly above sham at 1300 kPa in at least\n    one response, and at 100 kPa in fewer responses than at 1300 kPa; (2) 30 Hz PRF likewise in\n    the PRF series. The paper does not say which responses; the count of significant responses\n    at each pressure is the measure, the responses being those the Results test. Reproduced when\n    both parts hold; partially reproduced when one does.\n- id: disc-sham-no-response\n  statement: Off-target sham stimulation of the front of the skull, which preserves skull\n    vibration, produces no significant responses, so indirect auditory activation is unlikely to\n    explain the findings.\n  source: Discussion, paragraph beginning 'One potential confound'\n  quote: As no significant responses were observed under these conditions, indirect auditory\n    activation is unlikely to account for our findings.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: A claim of absence for which the paper names no test of the sham against its own\n    baseline. Readings Z1, a two-sided Wilcoxon signed-rank test of the sham responses (percent\n    of baseline) against 100%, per cell type and window, Bonferroni-corrected over the four;\n    Z2, each sham group against the lowest-pressure group of its series is not significantly\n    lower (the sham being no more responsive than the weakest stimulus). Reproduced when no\n    sham group shows a significant increase under Z1; not reproduced when one does under Z1;\n    Z2 and the sham means are reported. The sham recordings of every series are tested.\n- id: disc-no-cumulative-trend\n  statement: Raster plots show no systematic trend in neural responses over the trials of a\n    recording, suggesting minimal cumulative effects.\n  source: Discussion, paragraph 6 and paragraph beginning 'Neuronal responses did not show';\n    Figure 7C\n  quote: Raster plots (e.g., Fig. 7C ) did not reveal systematic trends in neural responses over\n    time, suggesting minimal cumulative effects under these conditions.\n  depends_on:\n  - fig7a-cell-type-sorting\n  criterion: The paper judges this by eye; no test is given. Per unit of the 1300 kPa, 1500 Hz,\n    30% DC recordings (Figure 7C), the spike count in each window per trial; readings Y1, the\n    Spearman correlation with trial number, then a two-sided Wilcoxon signed-rank test of the\n    unit correlations against 0; Y2, the first 100 against the last 100 trials, the per-unit\n    difference tested by two-sided signed-rank. Reproduced when neither finds a trend at p <\n    0.05 in the time-locked or delayed window for RSU or FSU; the median correlation and\n    change are reported either way. The same on the 60% DC, 1300 kPa recordings (the hottest)\n    is shown as a variant.\n- id: fig7a-cell-type-sorting\n  statement: Units are sorted into RSUs and FSUs by k-means clustering on initial phase and\n    after-hyperpolarization durations; a representative recording gives 24 RSUs and 17 FSUs.\n  source: Figure 7A and 7B legend; Materials and methods, Electrophysiology, paragraph 2\n  quote: K-means clustering of detected neurons from a representative recording, identifying 24\n    RSUs and 17 FSUs.\n  expected:\n  - quantity: RSUs in the representative recording\n    value: 24\n    tolerance: 2.4\n  - quantity: FSUs in the representative recording\n    value: 17\n    tolerance: 1.7\n  criterion: The header's cell type method. The recording is not named. Reproduced when some\n    recording gives both counts within tolerance under K1 (or the dataset's labels, K0) and,\n    across all recordings, the FSU cluster has the shorter median initial phase and\n    after-hyperpolarization durations. Partially reproduced when the clusters separate so but no\n    recording matches the counts. The agreement of K1 and K2 with K0 is reported when the\n    dataset carries labels.\n- id: figs5-temperature\n  statement: In four rats, PRF has a negligible effect on brain heating (below 0.5 C at all\n    PRFs), while DC and pressure heat in a dose-dependent manner, up to 0.53 C with DC and 2.1 C\n    with pressure.\n  source: Discussion, paragraph beginning 'We monitored temperature'; Supplementary Figure 5A to\n    5C\n  quote: PRF had a negligible effect on thermal elevation, with cumulative temperature increases\n    remaining below 0.5 °C across all tested PRFs ... Increasing DC produced a moderate\n    temperature rise of up to 0.53 °C ... whereas increasing acoustic pressure resulted in\n    elevations of up to 2.1 °C\n  expected:\n  - quantity: largest cumulative temperature rise, DC series (1500 Hz, 400 kPa)\n    value: 0.53\n    tolerance: 0.053\n    unit: degrees C\n  - quantity: largest cumulative temperature rise, pressure series (1500 Hz, 30% DC)\n    value: 2.1\n    tolerance: 0.21\n    unit: degrees C\n  criterion: Temperature from the fiber-optic probe after 500 trials (Supplementary Figure 5\n    legend), mean over the four rats. Parts - (1) every PRF (30% DC, 400 kPa) gives a rise below\n    0.5 C, and the one-way ANOVA with Tukey's test (Statistical analysis) finds no PRF effect\n    at 0.05; (2) the two expected values; (3) the rise increases with DC and with pressure.\n    Reproduced when all hold. Not testable if the temperature recordings are not in the dataset.\n- id: figs5d-temperature-time-course\n  statement: Over 17 min of stimulation (500 trials at 1500 Hz, 60% DC, 1300 kPa) brain\n    temperature rose from 34.9 to 36.6 C, far below the 43 C that activates TRPV1.\n  source: Discussion, paragraph beginning 'We also considered'; Supplementary Figure 5D\n  quote: our protocol increased brain temperature to only 36.6 °C from 34.9 °C over 17 min\n  expected:\n  - quantity: brain temperature at stimulation onset\n    value: 34.9\n    tolerance: 3.49\n    unit: degrees C\n  - quantity: brain temperature at the end of stimulation\n    value: 36.6\n    tolerance: 3.66\n    unit: degrees C\n  criterion: Mean over rats of the probe temperature at onset and after the 500th trial. The\n    10% tolerances on absolute temperatures are too wide to test the rise, so the rise is also\n    judged against 1.7 C with the 10% default (1.53 to 1.87 C). Reproduced when both values and\n    the rise are within tolerance. Not testable if the temperature recordings are not in the\n    dataset.\n"
}
```

```
File created successfully at: claims/ramachandran-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

The draft is written. Now running the quote checker and scanning for banned words and colon-space in scalars.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/ramachandran-2026.yaml paper/10.1038-s41378-026-01391-1.txt; echo "exit $?"; grep -n "rather\|—" claims/ramachandran-2026.yaml; grep -v "^ *#" claims/ramachandran-2026.yaml | grep -n ": .*: "
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker needs a p-value or a CI for each statistics entry, and the paper gives neither for the two Pearson r. I'll drop that statistics block; the r values stay under `expected`.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2026.yaml",
 "old_string": "  statistics:\n  - about: 1500 Hz PRF, 30% DC\n    test: Pearson correlation\n    statistic: r = 0.9991\n    n: five pressure levels\n  - about: 30 Hz PRF, 0.6% DC\n    test: Pearson correlation\n    statistic: r = 0.9878\n    n: five pressure levels\n  data: with_inputs",
 "new_string": "  data: with_inputs"
}
```

```
The file claims/ramachandran-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2026.yaml",
 "old_string": "    leaves Pearson r unchanged). The window",
 "new_string": "    leaves Pearson r unchanged; the paper gives r with no p-value, over five points). The window"
}
```

```
The file claims/ramachandran-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/ramachandran-2026.yaml paper/10.1038-s41378-026-01391-1.txt; echo "exit $?"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. One fix to the header: I wrote "left or right S1", but the paper doesn't give a side.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2026.yaml",
 "old_string": "# (NET) electrode in the left or right S1 (ML -2.5 mm,",
 "new_string": "# (NET) electrode in S1 (hemisphere not stated; ML -2.5 mm,"
}
```

```
The file claims/ramachandran-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/ramachandran-2026.yaml paper/10.1038-s41378-026-01391-1.txt; grep -c "rather\|—" claims/ramachandran-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/ramachandran-2026.yaml` with 33 claims, and the quote checker passes with 0 problems. Nothing is committed.

**Text read**
- The version of record, open access through Europe PMC (PMC13402670), with the full main text, figure legends and Methods.
- The publisher's supplement PDF (ESM1), read as extracted text. I also looked at the pages for Supplementary Figs 2, 3 and 5 as images, after installing PyMuPDF into the temp directory to render them.
- The PDF of the main article was not supplied, so Figures 1 to 7 were read from their legends and the Results only. No claim needed the figures themselves.
- The paper links no code (it mentions custom MATLAB code and FieldTrip), so I read none.

**Counts**
- **Quotes:** all 33 claims have one; none is `inferred`.
- **Statistics:** 15 entries across 9 claims. Most are Kruskal-Wallis, post hoc Wilcoxon (Bonferroni) and two-way ANOVA results, as printed bounds. The Pearson r values of 0.9991 and 0.9878 come with no p-value, so they are under `expected` instead.
- **Criteria:** all 33 claims have one.
- **Expected values:** 8 claims have them: the simulation numbers, the r values, the 24 RSU / 17 FSU counts, and the temperatures.
- **Data:** one claim (the ARF to spike-rate correlation) is `with_inputs`, using the ARF values printed in the paper.

**Details the paper leaves open, and the readings named**
- **Cell-type clustering:** K0, the dataset's own labels if it has them; K1, k-means per recording; K2, k-means over all units pooled.
- **Trials:** the Methods say 505 per recording, the legends "over 500". T1 uses trials 6 to 505, T2 all 505.
- **Windows:** 67, 201 and 268 ms don't fall on the 35.7 ms bin edges. W1 counts spikes in the exact window; W2 uses the PSTH bins that overlap it.
- **Bonferroni level:** B1 is 0.05 divided by the number of pairs; B2 is the printed p < 0.005.
- **Which sham:** S1, the sham tied to the series or day; S2, all shams pooled.
- **Two-way ANOVA model:** A1 includes the interaction (type II); A2 has main effects only.
- **"Pressure was a significant factor"** in the DC and PRF series: no test is named. P1 is a two-way ANOVA, P2 a Kruskal-Wallis on pooled units; the response type is open too.
- **Delayed panel cited for 30 Hz:** the text points to Figure 4H, the FSU delayed panel, inside an RSU passage. D1 reads it as FSU, D2 as RSU.
- **Correlation window:** R1 uses time-locked responses, R2 delayed.
- **Wording read as a reading:** "nearly every", "30% and 60% significantly higher", "RSU preference", "both RSU and FSU", and "prominent" spectral peak each have a named reading.
- **No test in the paper:** the sham's lack of response (Z1/Z2), the absence of a cumulative trend across trials (Y1/Y2), and the SNR definition (N1/N2).
- **Thresholds I set:** a few criteria use thresholds the paper doesn't give (artifact ratio, linear-fit r, Spearman rho). Each is labelled in the file as a choice made here.

**Missing from the paper that some claims need**
- Simulation output: Sim4Life's model and results are not deposited, so the Figure 2 claims are testable only if that output turns up.
- Data that may not be in the dandiset, whose title names the flexible electrode only:
  - the rigid-electrode recordings (Fig. 1G–J, 1M, 1N);
  - the six weeks of signal-quality recordings (Supp. Fig. 1C);
  - the temperature-probe data (Supp. Fig. 5).
- Sham parameters and how sham recordings map to the series.
- Which recording is the "representative" one in Figure 7A.
- The Methods give a 300 µs tone-burst duration for 30 Hz with 0.6% duty cycle; that combination works out to 200 µs. I noted this in the header; no claim depends on it.

## End of run

26 turns, 6 minutes, $1.92 at API prices, result: success.
