# yang-2025-integrator · claims · run 48164421200

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; cat claims/fouke-2025.yaml
```

```
<persisted-output>
Output too large (73.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f12bc932-76ba-4d32-86cd-7cb8d59983f9/tool-results/batg45pwh.txt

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
grep -n "^#" docs/protocol.md | head -60; ls paper claims tools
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
[... 446 more lines not kept]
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
cat papers/datasets/yang-2025-integrator.yaml 2>/dev/null; grep -n "yang-2025-integrator" -r papers/keys.yaml | head; wc -l paper/*.txt; head -30 paper/*.txt; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09778-2.txt",
 "offset": 30,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09778-2.txt",
 "offset": 150,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09778-2.txt",
 "offset": 309,
 "limit": 170
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk 'NR>=309{print NR": "substr($0,1,300)}' *.txt
```

```
309: ## Supplementary information
310: 
311: Supplementary Discussion A supplementary discussion on modelling and tests distinguishing ‘pause’ versus ‘rewind’ effects, explanations of no-lick trials, alternative mechanisms for ramping activity, further characterization of the behaviour, striatum anatomy, PCA and mode comparisons, and summaries
312: 
313: A supplementary discussion on modelling and tests distinguishing ‘pause’ versus ‘rewind’ effects, explanations of no-lick trials, alternative mechanisms for ramping activity, further characterization of the behaviour, striatum anatomy, PCA and mode comparisons, and summaries of optogenetic effects o
314: 
315: A supplementary discussion on modelling and tests distinguishing ‘pause’ versus ‘rewind’ effects, explanations of no-lick trials, alternative mechanisms for ramping activity, further characterization of the behaviour, striatum anatomy, PCA and mode comparisons, and summaries of optogenetic effects o
316: 
317: Reporting Summary
318: 
319: Reporting Summary
320: 
321: Sample sizes ( n ) used across experiments.
322: 
323: Sample sizes ( n ) used across experiments.
324: 
325: Parameters used in the network models (Extended Data Fig. 1 and 9)
326: 
327: Parameters used in the network models (Extended Data Fig. 1 and 9)
328: 
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/inagaki-lab/Yang_et_al_2024 code 2>&1 | tail -3; cd code && git log -1 --format='%H %cd' && find . -type f | grep -v '^./.git/' | head -100 && find . -type f | grep -v '^./.git/' | wc -l
```

```
1d500d7d3192fde532f9bf5d716c34c56685e9cc Tue Nov 25 00:13:57 2025 -0500
./CodesToPlotNWBfile/plotNWBdata.m
./CodesToPlotNWBfile/ListOfAnimals.xlsx
./CodesToPlotNWBfile/ZY116_20220815_cell6.jpg
./CodesToPlotNWBfile/ZY78_20211014_cell12.jpg
./codeForEDF1_github/simulation.py
./codeForEDF1_github/__pycache__/network.cpython-38.pyc
./codeForEDF1_github/__pycache__/config.cpython-38.pyc
./codeForEDF1_github/__pycache__/analysis.cpython-38.pyc
./codeForEDF1_github/__pycache__/simulation.cpython-38.pyc
./codeForEDF1_github/__pycache__/fp_plots.cpython-38.pyc
./codeForEDF1_github/PlotLT.py
./codeForEDF1_github/analysis.py
./codeForEDF1_github/network.py
./codeForEDF1_github/fp_plots.py
./codeForEDF1_github/main.py
./codeForEDF1_github/config.py
./README.md
./codeForEDF15_github/codeForEDF15_github.m
18
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat README.md; echo ----; cat CodesToPlotNWBfile/plotNWBdata.m; echo ----; head -80 codeForEDF15_github/codeForEDF15_github.m; wc -l codeForEDF15_github/codeForEDF15_github.m codeForEDF1_github/*.py
```

```
# Yang_et_al_2024
Codes for Yang et al 2024
----
function [] = plotNWBdata()
% code to plot data in https://dandiarchive.org/dandiset/001610?pos=1
% modified the original code to plot NWB data @ https://neurodatawithoutborders.github.io/matnwb/tutorials/html/basicUsage.html
% modified by Hidehiko  11/22/2025 



% add matnwb to your path 
addpath('matnwb-2.4.0.0');

exampl_session = 'StrInhibition';

if strcmp(exampl_session,'ALMsilencing')
    nwb = nwbRead('sub-ZY78_ses-ZY78-20211014NP-ALM.nwb');
    plot_cell_id = 12;
elseif strcmp(exampl_session,'StrInhibition')
    nwb = nwbRead('sub-ZY116_ses-ZY116-20220815-ALM.nwb');
[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 -o art.html "https://www.nature.com/articles/s41586-025-09778-2" ; ls -la art.html; grep -oE 'https://static-content.springer.com/esm/[^"]+' art.html | sort -u | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; for n in 341 349 357 365 373 381; do echo "=== $n"; sed -n "${n}p" *.txt; done
```

```
=== 341
Multi-regional network models of ALM and striatum: both regions contain two neurons and exhibit ramping activity with temporal scaling as in Fig. 3 . Additionally, a step input mimicking the trial-history mode activity is provided to ALM (except for e ; most models yield consistent results even if we provide the input to the striatum, and thus only one configuration is shown). The network configuration, i.e., the connectivity matrix, varies across models, leading to different location(s) of integrator(s) and various responses to transient perturbations. ALM silencing was implemented by silencing both neurons in ALM, and striatal inhibition was implemented by silencing one of the striatal neurons (mimicking the silencing of D1-SPNs). Note that prolonged silencing does not distinguish between models (bottom row), underscoring that transient perturbation with concurrent multi-regional recording is essential to differentiate models. a . Externally driven model. 1st row, schema of the model (arrows indicate connections between ALM and striatum as in the corresponding connectivity matrix below), and the connectivity matrix used for the simulation. 2nd row, input (I) into the network. 3rd and 4th row, ALM and striatal ramp mode activity without perturbation. 5th and 6th row, ALM and striatal ramp mode activity during transient ALM silencing (the ALM activity along the ramp mode was cropped for visualization purposes. In all cases, ALM activity during ALM silencing decreased to 0). 7th and 8th row, ALM and striatal ramp mode activity during transient striatum inhibition. 9th and 10th row, ALM and striatal ramp mode activity during prolonged ALM silencing throughout the trial. Dashed lines, control conditions overlaid. b . Same as in a but for integration via interareal connections (distributed) model. c . Same as in a but for coupled local integrators (redundant) model. d . Same as in a but for ALM being the integrator and striatum being the follower (specialized) m
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for n in 389 397 405 413 421 429; do echo "=== $n"; sed -n "${n}p" *.txt; done
```

```
/bin/bash: line 1: cd: paper: No such file or directory
=== 389
In addition to the panels shown in Figs. 4 and 5 , here, we present additional quantifications of the timing dynamics across perturbation experiments. Firstly, we quantified the change in RM activity during and after transient perturbation. Upon ALM perturbation, the RM activity in both ALM and striatum showed a V-shaped profile, reflecting rapid silencing and rapid recovery of the activity ( a and e ). This contrasts with the linear decay profile observed in both areas upon D1-SPN inhibition ( i and m ). Secondly, the rank correlation of projection along the ramp mode collapsed in ALM during ALM silencing ( b ), but not in other conditions ( f , j , and n ). Thirdly, the decodability of lick time (based on kNN decoder) collapsed in ALM during ALM silencing ( c ), but not in other conditions ( g , k , and o ). Fourthly, the decoded time to lick was shifted during perturbation, and the shift persisted after the perturbation across conditions ( d , h , l , and p ). In contrast to silencing during the delay epoch, ALM silencing before the cue was followed by a recovery of decoded lick time ( r ). The rewind effect of D1-SPN inhibition is specific to dynamics after the cue as D1-SPN precue inhibition did not rewind ALM dynamics ( s ). a . Quantification of the change in RM activity during and after ALM silencing. RM activity at before (0.6 s after the cue, ‘Pre’), during (0.9 s after the cue, ‘Dur’), and after (1.25 s after the cue, ‘Post’) silencing is shown. Perturbed and unperturbed trials with matched T to lick at the silencing onset (0.6 s after the cue) are shown. Different colors, trials with different decoded T to lick relative to the median lick time in each session (to normalize for differences in median lick time across sessions). Dotted lines, unperturbed trials. Solid lines, perturbed trials. P -values, hierarchical bootstrap. **, p < 0.005; *, p < 0.05; n.s., non-significant. Mean ± 95% CI (hi
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  curl -s -m 60 https://api.dandiarchive.org/api/dandisets/001610/ | python3 -c "import json,sys;d=json.load(sys.stdin);m=d['most_recent_published_version'] or d['draft_version'];print(m)"; curl -s -m 60 https://api.dandiarchive.org/api/dandisets/001610/versions/draft/info/ | python3 -c "import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m['name']);print(m.get('description'));print(m.get('assetsSummary',{}).get('approach'), m.get('assetsSummary',{}).get('numberOfSubjects'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 -c "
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
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print([k for k in s['properties']])"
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
cd  git log --format=%h\ %s -5 -- claims/ ; ls -t claims | head -3; head -50 claims/$(ls -t claims | head -1)
```

```
e076d85 Paper match for DANDI:001610: matched
zhuang-2025.yaml
zhai-2025.yaml
zheng-2022.yaml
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
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l -i "model simulation\|simulat" claims/*.yaml | head; grep -h -B2 -A12 -i "where: .*\(github\|zenodo\).*code\|network model" claims/*.yaml | head -60
```

```
claims/aksenov-2026.yaml
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/athalye-2023.yaml
claims/bouchard-2013.yaml
claims/brudner-2026.yaml
claims/bruno-2017.yaml
claims/buccino-2020.yaml
claims/buccino-2024.yaml
claims/burman-2023.yaml
  source: Figure 6; Results, Dynamics of the currents at different temperatures, paragraph
    beginning "Different compensation mechanisms"
  quote: Figure 6 shows full currentscapes for two network models as they ‘crash’ at high
    temperature. Note that the complete loss of activity in the PD neurons results from
    different currents being active in the two examples.
  criterion: Models FGFKQS and 71G6LA at 10, 25 and 30 degrees C. Reproduced when both are
    triphasic at 10 and 25 degrees C, PD is quiescent at 30 degrees C in both (the Methods'
    quiescent class, no more than one ISI in the analysed window), and the current with the
    largest inward share and the current with the largest outward share in PD at 30 degrees
    C, averaged over the analysed window, are not both the same in the two models (a reading
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/codeForEDF1_github && cat main.py config.py PlotLT.py; grep -n "def \|stim\|-10\|0.6" simulation.py | head -60
```

```
import numpy as np
from config import h_init, I_adj, Inh, timePoints, network_type, I_dc, r
from network import configure_network
from simulation import run_silencing
from analysis import compute_correlation_matrix, plot_correlation_matrix
from fp_plots import perform_fixed_point_analysis

W, inputVector, cueVector, s1, s2 = configure_network(network_type)

Ithresh = -(-r + np.dot(W, r))
Inh_start = 1100 
Inh_dur = 300
# Run silencing
results = run_silencing(
    W, h_init, I_adj, I_dc, Inh, timePoints, inputVector, cueVector, Ithresh, Inh_start, Inh_dur, network_type)


# Save correlation matrices and vector space figs
for condition, data in results.items():
    correlation_matrix = compute_correlation_matrix(data['trajectory'][-1])
[... 74 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/yang-2025-integrator.yaml",
 "content": "# Claims for Yang, Inagaki and colleagues (2025), \"Integrator dynamics in the cortico-basal ganglia\n# loop for flexible motor timing\", Nature, doi:10.1038/s41586-025-09778-2, tested on dandiset 001610.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or\n# files; only its title and description on the archive were read (\"Integrator dynamics in\n# cortico-basal ganglia loop for flexible motor timing\", electrophysiological approach, 48\n# subjects, pointing to the paper's code).\n#\n# Text read: the version of record (open access), full text as served by Europe PMC (PMC12851927,\n# JATS flattened): main text, figure legends, Methods and all twelve Extended Data legends. Not\n# read: the Supplementary Information PDF (Supplementary Discussion, Supplementary Figs. 1 to 8,\n# Supplementary Table 1 of sample sizes per experiment, Supplementary Table 2 of model\n# parameters), which is not in the text supplied. The main and Extended Data findings do not rest\n# on it; the claims that cite it (fig2c-block-adaptation, fig2d-trial-history-regression,\n# suppfig7-d2-and-dms) say so. No PDF was supplied, so figure axes were not read.\n#\n# Code read: github.com/inagaki-lab/Yang_et_al_2024 at commit 1d500d7 (archived as Zenodo\n# doi:10.5281/zenodo.17343841). It holds (1) CodesToPlotNWBfile/plotNWBdata.m, an example that reads\n# a dandiset NWB file and plots one unit's raster and PSTH; it names the trial-table columns\n# CueOnset, DelayDuration, FirstLick, GoodTrials, Unrewarded, Rewarded, NoLick, NoCue, StimTrials and\n# PhotostimulationType (0 for control and 2 for delay stimulation in its ALM example), the unit\n# column trialsID, and the electrode columns spike_width, cell_type and ontology, and it keeps\n# trials with GoodTrials true and a cue; (2) codeForEDF1_github, Python, the two-neuron-per-area\n# positive-feedback network models of Extended Data Fig. 1; (3) codeForEDF15_github, MATLAB, the\n# feedforward network models of Extended Data Fig. 9. There is no code for the data analyses\n# (selection, modes, decoder, hierarchical bootstrap, hazard rate) nor for the timer (hourglass)\n# model of Fig. 6; those methods come from the Methods text alone.\n#\n# Data the paper used. Head-fixed adult male and female mice (C57BL/6J, Vgat-ChR2-eYFP, Drd1-Cre\n# FK150, Adora2-Cre KG126, R26-LNL-GtACR1-Fred-Kv2.1) in a flexible lick-timing task. An auditory\n# cue (3 kHz, 0.6 s) opens a delay of unsignalled duration; the first lick after the delay is\n# rewarded and a lick during the delay aborts the trial; ITI exponential, mean 3 s, 1-s offset, at\n# most 7 s; about 10% no-cue trials. Conditions are switching delay (1 against 3 s or 1 against\n# 1.8 s, blocks of 30 to 70 trials), random delay, constant delay (1.5 s) and cue intensity (plus\n# or minus 15 dB in about 20% of trials). Photostimulation in under 25% of trials. ALM silencing\n# (Vgat-ChR2, 488 nm, 1.5 mW per spot, or 0.3 mW in Extended Data Fig. 12) from 0.6 s after the cue\n# for 0.6 s with a 0.3-s ramp down, or 0.81 s before the cue (precue); the cortical screen of Fig.\n# 2e used 1.2-s silencing of seven areas through a clear skull. VLS D1-SPN inhibition (Drd1-Cre x\n# stGtACR1, 0.25 or 0.5 mW, bilateral, or unilateral with an optrode) from 0.6 s after the cue for\n# 0.6 s, or 0.6 s before the cue. Recordings with 64-channel two-shank silicon probes in the ALM\n# (4,467 putative pyramidal neurons, 45 mice), Neuropixels 1.0 in the striatum (1,972 neurons, 16\n# mice) and optrodes in the striatum (103 neurons, 5 mice); 19 sessions (14 mice) with ALM and\n# striatum together. The measured variables are first-lick times, trial outcomes, photostimulation\n# type and timing, and sorted spike times with spike width, cell type and Allen CCF location.\n#\n# Methods that apply to every claim, from the Methods unless said otherwise.\n# - Trials (Behavioural analysis). Lick time is the first lick after the cue. Engaged trials only,\n#   from the first run of five consecutive cue trials with licks to 20 trials before the last run\n#   of three consecutive no-lick trials without photostimulation; the code's GoodTrials column is\n#   read as this selection, and the selection recomputed from the Methods' rule is the variant.\n#   For optogenetic comparisons, control and stimulated trials both need the first lick after 0.6\n#   s. No-lick rate is the probability of no lick within 5 s of the cue. Delta lick time is based\n#   on the median lick time. Only the first (striatal manipulation) or first two (ALM\n#   manipulation) manipulation sessions per mouse are used.\n# - Units (Spike sorting and cell-type classification). Units with fewer than 75 trials excluded.\n#   ALM, mean rate above 0.5 Hz and spike width 0.5 ms or more (putative pyramidal). Striatum,\n#   units in \"striatum\", \"caudoputamen\" or \"fundus of striatum\" in the Allen CCF with mean rate\n#   above 0.1 Hz; all striatal types pooled.\n# - Statistics. Unless stated otherwise, a hierarchical bootstrap (mice, then sessions within mouse,\n#   then trials within session, each with replacement, 1,000 iterations) gives means, confidence\n#   intervals and p-values. Signed-rank and rank-sum tests are two-sided. Left open by the paper,\n#   with the readings each claim's outcome is checked under: (a) the confidence interval is the 2.5\n#   and 97.5 percentiles of the bootstrap distribution; (b) the p-value is the fraction of\n#   iterations on the null side of the stated null hypothesis, and for a two-sided null (\"no\n#   change\") either that fraction doubled or not doubled; (c) a median-based measure in an\n#   iteration is the median of the resampled trials pooled across sessions, or the mean over\n#   resampled sessions of per-session medians.\n# - Single-session analyses (Single-session analyses). Sessions with more than 300 trials and five\n#   neurons; 50-ms bins from 1 s before the cue to the first lick; modes per session; for decoding,\n#   sessions with kNN decodability above 0.35.\nschema_version: 2\npaper: doi:10.1038/s41586-025-09778-2\nclaims:\n- id: fig2c-block-adaptation\n  statement: In the switching delay condition mice, with no cue for the delay, shift their\n    lick-time distribution later in 3-s delay blocks than in 1-s blocks, and adjust it within\n    about 10 trials of a delay switch.\n  source: Results, Premotor cortex controls lick timing, paragraph 1; Figure 2b,c\n  quote: Despite no cue instructing delay duration or block transitions, mice dynamically adjusted\n    their lick-time distribution within approximately 10 trials after the delay switch\n  criterion: Switching delay sessions with 1-s and 3-s blocks (56 sessions, 10 mice in Fig. 2c),\n    cue trials without photostimulation, engaged trials, lick time as the first lick after the\n    cue including premature licks (Methods, Behavioural analysis). The block difference holds\n    when the median lick time in 3-s blocks exceeds that in 1-s blocks by hierarchical bootstrap,\n    p < 0.05. The paper's quantification of the switch time is in Supplementary Figs. 3 and 4,\n    not in the text read, so the measure is open; readings, for each switch direction with\n    trials aligned on the switch, (a) the mean lick time over trials 11 to 20 after the switch\n    has moved at least 80% of the way from the mean over the last 10 trials of the old block to\n    the mean over trials 21 to 30 of the new block, (b) an exponential fitted to the mean lick\n    time against trial number after the switch has a time constant of 10 trials or fewer.\n    Reproduced when the block difference holds and the switch time holds under one reading;\n    partially reproduced when only the block difference holds.\n- id: fig2d-trial-history-regression\n  statement: Under the switching delay condition upcoming lick time depends positively on previous\n    lick times and negatively on their interaction with previous reward, so mice lick earlier\n    after a reward and later after no reward; under a constant delay, previous trials have no\n    significant influence.\n  source: Results, Premotor cortex controls lick timing, paragraph 2; Figure 2d\n  quote: This analysis revealed upcoming lick times positively correlated with previous lick times,\n    whereas negatively correlated with previous reward outcomes ... By contrast, when delay\n    duration was constant across trials and sessions (‘constant delay condition’; n = 13 mice),\n    former trials had no significant influence on lick timing\n  statistics:\n  - about: switching delay\n    test: linear regression of lick time on previous lick time (T) and T x reward (T x R), lags 1\n      and 2\n    p: 0.05\n    p_relation: \"<\"\n    n: 30 mice\n  criterion: Linear regression of each trial's lick time on T and T x R at lags 1 and 2 with an\n    intercept (Fig. 2d legend; Methods, Dimensionality reduction, paragraph 2). The model\n    selection over 42 regressor sets with fivefold cross-validation is in Supplementary Fig. 3,\n    not read; the two-lag model of Fig. 2d is the one tested. Left open, with readings, (i) R\n    coded 1 for rewarded and 0 for unrewarded, or plus and minus 1; (ii) the fit per session with\n    coefficients averaged per mouse, or one fit per mouse on pooled sessions; (iii) the test\n    across mice, a hierarchical bootstrap (the Methods' default) or a two-sided signed-rank test\n    against 0 (the Statistics section's named test). Reproduced when, under one reading, in the\n    switching delay mice the lag-1 T coefficient is positive and the lag-1 T x R coefficient is\n    negative, each at p < 0.05, and in the constant delay mice no lag-1 or lag-2 coefficient\n    differs from 0 at p < 0.05 under the same test; partially reproduced when the switching delay\n    result holds and a constant delay coefficient is significant.\n- id: fig2e-cortical-screen-alm\n  statement: Among seven dorsal cortical areas silenced for 1.2 s during the delay, silencing the\n    ALM delays the median lick time most, by 0.79 s, with adjacent M1B and S1TJ showing weaker\n    effects.\n  source: Figure 2e legend; Results, Premotor cortex controls lick timing, paragraph 3\n  quote: With ALM silencing, median lick time was delayed by 0.79 s (0.59–0.97 s; mean, 95% CI)\n  statistics:\n  - about: ALM silencing against control, median lick time\n    test: hierarchical bootstrap, null hypothesis control >= silencing\n    p: 0.007\n    p_relation: \"<\"\n    corrected: Bonferroni\n    n: 9 sessions, 3 mice; 3,879 control trials, 172 +/- 5 silencing trials per region\n  - about: change in median lick time with ALM silencing\n    ci:\n      level: 0.95\n      low: 0.59\n      high: 0.97\n      unit: s\n  expected:\n  - quantity: change in median lick time with ALM silencing (1.2 s from 0.6 s after the cue)\n    value: 0.79\n    tolerance: 0.2\n    unit: s\n  criterion: Tolerance is the larger side of the paper's 95% CI. Clear-skull screening sessions\n    (Methods, Optogenetics, paragraph 2). Reproduced when the ALM change is within tolerance, is\n    significant against control at p < 0.05/7 (one-sided hierarchical bootstrap), and is larger\n    than the change for each of the other six areas; partially reproduced when the first two hold\n    but another area's change is as large.\n- id: ed2-single-cell-ramping\n  statement: By polynomial fitting, 59% of ALM neurons peak within 100 ms of cue or lick onset and\n    37% of these ramp monotonically; in the striatum 67% peak there and 37% of these ramp\n    monotonically.\n  source: Results, Similar dynamics in the ALM and striatum, paragraphs 1 and 3; Extended Data Fig.\n    2a-d\n  quote: polynomial fitting showed 59% of neurons peaked firing within 100 ms of cue or lick onset,\n    and 37% of these showed monotonic ramping ... 67% peak firing within 100 ms at cue or lick\n    onset, and 37% of these showed monotonic ramping\n  expected:\n  - quantity: ALM neurons peaking within 100 ms of cue or lick\n    value: 59\n    tolerance: 5.9\n    unit: percent\n  - quantity: ALM monotonic ramping among those\n    value: 37\n    tolerance: 3.7\n    unit: percent\n  - quantity: striatal neurons peaking within 100 ms of cue or lick\n    value: 67\n    tolerance: 6.7\n    unit: percent\n  - quantity: striatal monotonic ramping among those\n    value: 37\n    tolerance: 3.7\n    unit: percent\n  criterion: As in Methods, Single-cell ramping characterization. Neurons with more than 50 control\n    trials with lick between 1.25 and 1.5 s (2,418 ALM and 553 striatal neurons in Extended Data\n    Fig. 2b); PSTH with a 200-ms causal boxcar; trials split at random into halves; polynomials of\n    order 1 to 8 fitted from cue to lick on one half and scored by mean squared error on the\n    other; 10 repetitions, the most frequent best order kept; monotonic when the fit's derivative\n    keeps one sign from cue to lick; peak time the time of the fit's maximum. Open; the base of\n    \"37% of these\" is read (a) as the neurons peaking within 100 ms, or (b) as all neurons (the\n    Extended Data Fig. 2 legend says \"about a quarter of neurons exhibit monotonic ramping\");\n    and the time base of the fit, (i) the mean PSTH of the trials, or (ii) the PSTH up to each\n    trial's lick, which the Methods do not fix (the first reading is used for the main result).\n    Reproduced when all four values are within tolerance under one reading.\n- id: ed2-temporal-scaling-cells\n  statement: Temporal warping between cue and lick significantly reduces across-trial variability\n    in 68.1% of ALM neurons and 56% of striatal neurons, which thus show temporal scaling.\n  source: Results, Similar dynamics in the ALM and striatum, paragraphs 1 and 3; Extended Data Fig.\n    2e-g\n  quote: significantly reduced across-trial variability in spike rate in 68.1% of neurons ...\n    many striatal neurons exhibited temporal scaling (56% of cells\n  expected:\n  - quantity: ALM neurons with significant reduction after warping\n    value: 68.1\n    tolerance: 6.8\n    unit: percent\n  - quantity: striatal neurons with temporal scaling\n    value: 56\n    tolerance: 5.6\n    unit: percent\n  criterion: Neurons with more than 200 trials (2,139 ALM neurons, 31 mice; 595 striatal neurons,\n    10 mice; Extended Data Fig. 2f,g). Spike times after the cue warped as t x (1 s / lick time)\n    (Methods, Single-cell analyses); across-trial variance of spike rate in five 200-ms windows\n    after the cue, averaged, for original and warped data; a neuron is significant when the\n    reduction is above 0 at p < 0.05 by bootstrap of trials (Extended Data Fig. 2f legend). Open,\n    with readings; the trials, (a) all control cue trials with a lick after the delay, (b) all\n    control cue trials with a lick; whether the windows start at the cue (0 to 1 s) as the\n    Methods' wording implies, with that the main reading. Reproduced when both proportions are\n    within tolerance under one reading.\n- id: fig3bcd-population-scaling\n  statement: ALM and striatal population activity follow similar patterns that unfold faster in\n    trials with earlier licks and slower in trials with later licks.\n  source: Figure 3b-d and 3g-i; Results, Similar dynamics in the ALM and striatum, paragraphs 2 and\n    3\n  quote: Pearson’s correlations of population activity across trials with different lick times\n    revealed similar activity patterns unfolded at different speeds depending on lick time\n  criterion: Pseudo-population as in Methods (Dimensionality reduction, paragraph 3; Correlation in\n    neural population activity); neurons with more than 10 trials in each of the six lick-time\n    ranges 0.80-1.10, 1.10-1.25, 1.25-1.40, 1.40-1.55, 1.55-1.70 and 1.70-2.00 s (3,261 ALM\n    neurons, 45 mice; 1,073 striatal neurons, 16 mice); mean activity per range in 200-ms bins;\n    Pearson's correlation of population vectors between the reference range (1.40-1.55 s) and\n    each other range; for each time bin of a range the reference time with maximum correlation\n    (above 0.8). Reproduced when, in each area, the time from cue to the peak-correlation point\n    grows more slowly than elapsed time for the ranges later than the reference and faster for\n    those earlier (the slope of reference time on time is below 1 for every later range and above\n    1 for every earlier range, by least squares over the bins from cue to lick); partially\n    reproduced when this holds for at least four of the five ranges in each area.\n- id: ed3-three-modes-explain\n  statement: Cue, middle and ramp modes together explain most of the task-modulated activity\n    between cue and lick, 74% in the ALM, and around 80% in both areas.\n  source: Results, Similar dynamics in the ALM and striatum, paragraph 2; Extended Data Fig. 3e,j\n  quote: Together, these three modes explained most of the task-modulated activity (74%\n  expected:\n  - quantity: ALM square sum of task-modulated activity explained by cue, middle and ramp modes\n    value: 74\n    tolerance: 7.4\n    unit: percent\n  criterion: Modes as in Methods, Dimensionality reduction; for each neuron 50 unperturbed control\n    trials (lick 1 to 3 s after the cue, no lick in the 3 s before the cue) define the modes as\n    differences between baseline (0 to 1 s before the cue) and the window of each mode (cue mode 0\n    to 0.3 s after the cue, middle mode 0.5 to 0.8 s before lick, ramp mode 0.2 to 0.5 s before\n    lick), Gram-Schmidt in the order ramp, middle, cue; other trials are projected. Explained\n    fraction is the square sum along the modes over the square sum across neurons, both after\n    subtracting the 0 to 0.2 s pre-cue baseline, from 0.2 s after the cue to lick, per lick-time\n    range (means of at least 10 trials, 200-ms causal boxcar), averaged over ranges. Reproduced\n    when the ALM value is within tolerance and the striatal value is within 72 to 88% (around 80%,\n    10%).\n- id: ed3l-mode-temporal-scaling\n  statement: Activity along the middle and ramp modes scales in time with lick time in the ALM,\n    while cue-mode activity does not; in the striatum the middle mode scales significantly.\n  source: Results, Similar dynamics in the ALM and striatum, paragraph 2; Extended Data Fig. 3k,l\n  quote: Of note, population activity along the middle mode (middle mode activity) and ramp mode\n    (ramp mode activity) displayed temporal scaling\n  statistics:\n  - about: ALM cue mode\n    test: hierarchical bootstrap, null hypothesis data minus warped difference <= 0\n    p: 0.42\n  - about: ALM middle mode\n    test: hierarchical bootstrap\n    p: 0.001\n    p_relation: \"<\"\n  - about: ALM ramp mode\n    test: hierarchical bootstrap\n    p: 0.001\n    p_relation: \"<\"\n  - about: striatum cue mode\n    test: hierarchical bootstrap\n    p: 0.102\n  - about: striatum middle mode\n    test: hierarchical bootstrap\n    p: 0.002\n  - about: striatum ramp mode\n    test: hierarchical bootstrap\n    p: 0.057\n  criterion: As in Extended Data Fig. 3k,l, for each mode the area between the activity of trials\n    with licks at 1.10-1.25 s and at 1.55-1.70 s from cue to lick, in original and in temporally\n    warped time; scaling when the original minus warped difference is above 0 by one-sided\n    hierarchical bootstrap. Reproduced when ALM middle and ramp modes are significant at p < 0.01,\n    the ALM cue mode is not significant at p < 0.05, and the striatal middle mode is significant\n    at p < 0.01; the striatal cue and ramp results are reported. The warped time grid (how\n    warped traces are compared over different cue-to-lick spans) is not given; readings, (a)\n    resample each trace on a common normalized axis from cue to lick, (b) compare over the cue to\n    the earlier lick only.\n- id: str-cell-types\n  statement: Of 1,972 striatal neurons in 16 mice, 64% are putative SPNs and 30% fast-spiking\n    interneurons by spike features.\n  source: Results, Similar dynamics in the ALM and striatum, paragraph 3\n  quote: Most neurons were classified as putative striatal projection neurons (SPNs; 64%) or\n    fast-spiking interneurons (30%) based on spike features\n  expected:\n  - quantity: putative SPNs among striatal neurons\n    value: 64\n    tolerance: 6.4\n    unit: percent\n  - quantity: fast-spiking interneurons among striatal neurons\n    value: 30\n    tolerance: 3\n    unit: percent\n  - quantity: striatal neurons recorded with Neuropixels\n    value: 1972\n    tolerance: 197\n    unit: neurons\n  criterion: Classification as in Methods (spike width 0.4 ms or more with post-spike suppression\n    of 40 ms or less for SPNs; width below 0.4 ms with under 10% chance of a long ISI for\n    fast-spiking interneurons), or the dandiset's cell_type column where it holds the paper's\n    labels. Reproduced when the three values are within tolerance.\n- id: ed4-alm-str-coupling\n  statement: In simultaneous ALM and striatal recordings, decoded time to lick and ramp-mode slopes\n    are correlated between the two areas trial by trial in every session.\n  source: Results, Similar dynamics in the ALM and striatum, paragraph 4; Extended Data Fig. 4c-e,\n    h, j\n  quote: Decoded T to lick in these two brain areas was significantly correlated across trials, as\n    was ramping activity\n  statistics:\n  - about: decoded time, ALM against striatum, against trial shuffle, each session\n    test: hierarchical bootstrap\n    p: 0.05\n    p_relation: \"<\"\n    n: 19 sessions\n  - about: example session decoded-time correlation against trial shuffle\n    test: Pearson's correlation\n    statistic: r = 0.79, shuffle 0.51-0.62 (95% CI)\n    ci:\n      level: 0.95\n      low: 0.51\n      high: 0.62\n  expected:\n  - quantity: sessions with decoded-time correlation above trial shuffle\n    value: 19\n    tolerance: 1.9\n    unit: sessions of 19\n  - quantity: sessions with significant positive ALM-striatum ramp-slope correlation\n    value: 19\n    tolerance: 1.9\n    unit: sessions of 19\n  criterion: kNN regression as in Methods, Single-session analyses, paragraph 2 (test set 100\n    unperturbed trials, the rest training; Mahalanobis distance on the principal components\n    explaining 90% of variance; k = 30; 50-ms bins), per area; Pearson's correlation over all\n    time bins from cue to lick, against trials shuffled between areas. Ramp slope is the time for\n    ramp-mode activity to reach 75% of its peak after the cue (Extended Data Fig. 4g), correlated\n    across trials. Whether the 0.35 decodability selection applies to these sessions is not\n    stated; readings, with and without it. Reproduced when both counts are within tolerance (at\n    least 18 of 19 sessions, or the same share of the sessions found) under one reading.\n- id: ed4-trial-history-predicts-slope\n  statement: The amplitude of ALM activity along the trial-history mode before the cue predicts the\n    slope of striatal ramping trial by trial; higher trial-history activity goes with steeper\n    ramps (negative correlation with time to 75% of peak) in 16 of 19 sessions.\n  source: Results, Neural correlates of trial history, paragraph 5; Extended Data Fig. 4f,g,i\n  quote: Consistent with the integrator hypothesis, the amplitude of ALM activity along the\n    trial-history mode highly correlated with the slope of ramping activity in both the ALM and\n    striatum on a trial-by-trial basis\n  statistics:\n  - test: hierarchical bootstrap, null hypothesis correlation >= 0\n    p: 0.05\n    p_relation: \"<\"\n    n: 19 sessions, 14 mice\n  expected:\n  - quantity: sessions with significant negative correlation between ALM trial-history-mode\n      amplitude and striatal ramp-mode time to 75% of peak\n    value: 16\n    tolerance: 1.6\n    unit: sessions of 19\n  criterion: Trial-history mode per session as in Methods (Dimensionality reduction, paragraph 2);\n    predicted lick time from the two-lag regression of fig2d-trial-history-regression,\n    Spearman correlation of each neuron's 0 to 1 s pre-cue rate with it, the vector normalized.\n    Amplitude is the projection 0 to 1 s before the cue; slope as in ed4-alm-str-coupling.\n    Reproduced when the count is within tolerance.\n  depends_on:\n  - fig2d-trial-history-regression\n- id: ed4k-alm-str-ramp-timing\n  statement: ALM and striatal ramp-mode activity reach 75% of their maximum at times that do not\n    differ significantly.\n  source: Extended Data Fig. 4k\n  quote: Temporal difference between ALM and STR RM activity in reaching 75% of its maximum level.\n    Two-sided sign rank test. No significant difference was detected.\n  criterion: A claim of absence. Per session (19 simultaneous sessions), the time after the cue at\n    which mean ALM and striatal ramp-mode activity reach 75% of their maximum; the paper's test,\n    a two-sided signed-rank test across sessions at p < 0.05. Reproduced when it is not\n    significant; the median difference is reported either way. Whether trials are averaged\n    before the 75% point is found (the main reading) or per trial is not stated; the per-trial\n    reading is shown as a variant.\n- id: ed2k-iti-predicts-lick\n  statement: Before the cue, 22.8% of ALM neurons show tonic ITI activity whose rank correlation\n    with the upcoming lick time exceeds the trial-shuffle control.\n  source: Results, Neural correlates of trial history, paragraph 2; Extended Data Fig. 2k\n  quote: 22.8% (19.4–26.5%; mean, 95% CI) of neurons exhibited significant rank correlation of\n    spiking activity during the ITI versus upcoming lick time\n  statistics:\n  - ci:\n      level: 0.95\n      low: 19.4\n      high: 26.5\n      unit: percent\n    n: 3,966 ALM neurons, 42 mice\n  - about: every time window, proportion against 0\n    test: hierarchical bootstrap\n    p: 0.002\n    p_relation: \"<\"\n  expected:\n  - quantity: ALM neurons with ITI rank correlation to upcoming lick time above trial shuffle\n    value: 22.8\n    tolerance: 4.0\n    unit: percent\n  criterion: Tolerance is the larger side of the paper's 95% CI. Neurons with more than 100 trials\n    with lick after 1 s (Extended Data Fig. 2k); Spearman correlation of spike rate in a window\n    with upcoming lick time against a trial-shuffle null at alpha 0.05 (Methods, Single-cell\n    analyses, paragraph 5). The window is open; the text says the activity predicts lick time\n    \"even 2 s before cue onset\" and the Methods' ITI window is 0 to 1 s before the cue; readings,\n    (a) 0 to 1 s before the cue, (b) 1 to 2 s before the cue. Reproduced when the proportion is\n    within tolerance under one reading. The striatal proportion (Extended Data Fig. 2k, 1,419\n    neurons, 16 mice) is reported.\n- id: ed2l-trial-history-encoding\n  statement: ALM ITI activity encodes the previous trial's lick time beyond chance after\n    controlling for upcoming lick time, under the switching delay condition but not under a\n    constant delay.\n  source: Results, Neural correlates of trial history, paragraphs 2 and 3; Extended Data Fig. 2l\n  quote: These values were significantly higher than for trial shuffle and session permutation\n    controls ... Consistently, ALM activity showed no significant correlation with trial history\n    under the constant delay condition\n  statistics:\n  - about: switching against constant, trial-shuffle control, four windows (uncorrected)\n    test: hierarchical bootstrap\n    p: 0.045\n  - about: second window, trial shuffle\n    test: hierarchical bootstrap\n    p: 0.04\n  - about: third window, trial shuffle\n    test: hierarchical bootstrap\n    p: 0.005\n  - about: fourth window, trial shuffle\n    test: hierarchical bootstrap\n    p: 0.002\n  - about: first window, session permutation\n    test: hierarchical bootstrap\n    p: 0.016\n  - about: second window, session permutation\n    test: hierarchical bootstrap\n    p: 0.001\n  - about: third window, session permutation\n    test: hierarchical bootstrap\n    p: 0.145\n  - about: fourth window, session permutation\n    test: hierarchical bootstrap\n    p: 0.007\n  criterion: Partial Spearman correlation of a neuron's rate with the previous lick time,\n    controlling for upcoming lick time, in trials after rewarded trials (Methods, Single-cell\n    analyses, paragraph 5); neurons with more than 50 current trials with lick after 1 s (1,280\n    ALM neurons, 20 mice); proportion above chance from trial shuffle and session permutation\n    (1,000 iterations, alpha 0.05). The four time windows are on the figure's axis, which the\n    text does not hold; the author takes them from the published figure. Reproduced when, in the\n    switching delay ALM data, the proportion exceeds the control's chance level in at least three\n    of the four windows under both controls, and switching exceeds constant delay at p < 0.05\n    uncorrected in at least five of the eight comparisons, as the paper's p-values give;\n    partially reproduced when only the first part holds.\n- id: ed5d-trial-history-mode-predicts\n  statement: ALM activity along the trial-history mode before the cue predicts upcoming lick time\n    under the switching delay condition, while striatal activity under switching delay and ALM\n    activity under constant delay do not.\n  source: Extended Data Fig. 5a-d; Results, Neural correlates of trial history, paragraphs 4 and 6\n  quote: Thus, only under the switching delay condition in ALM, the trial-history mode activity\n    significantly predicts the upcoming lick time.\n  statistics:\n  - about: ALM, switching delay\n    test: hierarchical bootstrap, null hypothesis regression slope >= 0\n    p: 0.001\n    p_relation: \"<\"\n  - about: striatum, switching delay\n    test: hierarchical bootstrap\n    p: 0.3274\n  - about: ALM, constant delay\n    test: hierarchical bootstrap\n    p: 0.631\n  criterion: Pseudo-population trial-history mode (Methods, Dimensionality reduction, paragraphs\n    2 and 3); in each bootstrap iteration, a linear regression of trial-history-mode activity 0 to\n    1 s before the cue on upcoming lick time; one-sided test that the slope is below 0\n    (Methods, paragraph 5 of Dimensionality reduction). Reproduced when the ALM switching delay\n    slope is negative at p < 0.05 and the other two are not significant at p < 0.05.\n  depends_on:\n  - fig2d-trial-history-regression\n- id: ed3m-modes-orthogonal\n  statement: The ramp mode and the trial-history mode are orthogonal in both the ALM and the\n    striatum.\n  source: Extended Data Fig. 3m\n  quote: In both ALM and striatum, ramp mode and trial-history mode are orthogonal.\n  criterion: Cosine similarity between the two mode vectors per bootstrap iteration, against a\n    null from shuffling one vector's elements (Methods, Dimensionality reduction, paragraph 6).\n    A claim of absence of alignment, judged by the paper's test; reproduced when the observed\n    cosine similarity does not differ from the shuffled distribution at p < 0.05 (two-sided) in\n    either area. The mean angle is reported.\n  depends_on:\n  - ed5d-trial-history-mode-predicts\n- id: ed5k-cue-intensity\n  statement: Under switching delay, a fainter cue produces a shallower ALM ramp and later licks and\n    a louder cue the reverse; under a constant delay, cue intensity changes cue and trial-history\n    modes but not ramp-mode activity or decoded time.\n  source: Results, Neural correlates of trial history, paragraph 5; Extended Data Fig. 5e-p\n  quote: varying cue intensity in randomly interleaved trials altered step amplitude and produced\n    lasting changes in ramping dynamics and lick timing ... a fainter cue produced a shallower ramp\n    and delayed licking, and vice versa with a stronger cue\n  criterion: Cue-intensity sessions (switching delay, 22 sessions, 8 mice for lick time; 788 ALM\n    neurons, 15 sessions, 5 mice; constant delay 977 neurons, 15 sessions, 5 mice; cue plus or\n    minus 15 dB in about 20% of trials; Methods, Behaviour). Change in median lick time from\n    control by hierarchical bootstrap. Reproduced when, under switching delay, faint-cue lick\n    time is later and loud-cue lick time earlier than control, each at p < 0.05, and loud minus\n    faint ramp-mode activity is above 0 in the delay; and under constant delay the loud minus\n    faint ramp-mode difference and decoded-time difference have 95% CIs including 0 through the\n    delay. Partially reproduced when the switching delay part holds alone. The window for ramp\n    mode differences is not given; readings, (a) the mean over 0.6 s after the cue to 1 s, (b)\n    every 50-ms bin up to 1 s after the cue.\n- id: fig4ab-alm-delay-silencing-shift\n  statement: Silencing the ALM for 0.6 s during the delay shifts lick time later by 0.47 s, close to\n    the silencing duration, while silencing before the cue does not change the lick-time\n    distribution.\n  source: Results, ALM silencing pauses the timer, paragraph 3; Figure 4a,b\n  quote: Silencing the ALM during the delay epoch (0.6 s after cue) with this protocol shifted lick\n    time by 0.47 s (0.37–0.56 s; mean, 95% CI; n = 14 mice ... By contrast, silencing the ALM\n    before the cue did not alter lick-time distribution\n  statistics:\n  - about: delay silencing, change in median lick time\n    test: hierarchical bootstrap, null hypothesis no change\n    p: 0.005\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.37\n      high: 0.56\n      unit: s\n    n: 28 sessions, 14 mice\n  expected:\n  - quantity: change in median lick time with ALM delay silencing\n    value: 0.47\n    tolerance: 0.1\n    unit: s\n  criterion: Tolerance is the larger side of the paper's 95% CI. First two ALM silencing sessions\n    per mouse (Methods, Behavioural analysis), 1.5 mW, 0.6 s from 0.6 s after the cue; trials with\n    the first lick after 0.6 s in control and stimulated trials. Reproduced when the delay shift is\n    within tolerance with p < 0.005, and the precue change in median lick time is not significant\n    at p < 0.05 (the absence part judged on the paper's hierarchical bootstrap).\n- id: fig4c-str-decrease-alm-silencing\n  statement: During ALM silencing a majority (60%) of striatal neurons decrease their spike rates.\n  source: Results, Striatal dynamics during ALM silencing, paragraph 1; Figure 4c\n  quote: A majority of striatal neurons (60%) decreased spike rates during ALM silencing,\n    consistent with the ALM providing major excitatory drive\n  expected:\n  - quantity: striatal neurons significantly inhibited during ALM delay silencing\n    value: 60\n    tolerance: 6\n    unit: percent\n  criterion: Spikes 50 to 250 ms after photostimulation onset, control against stimulated trials,\n    two-sided rank-sum test at p < 0.05, neurons above 1 Hz in this window with more than 10\n    trials per condition, trials with a lick before 0.6 s excluded (Methods, Single-cell\n    analyses, paragraph 4; 238 neurons, 7 mice). Open; the base of 60%, (a) the 238 analysed\n    neurons, (b) the 372 recorded neurons. Reproduced when the fraction is within tolerance under\n    one reading.\n- id: fig4fghi-alm-recovery\n  statement: After ALM silencing, ALM population activity rapidly returns to its pre-silencing\n    pattern and level and resumes ramping in parallel with unperturbed trials; single-trial ramp\n    order and slope before silencing are kept afterwards.\n  source: Results, ALM silencing pauses the timer, paragraph 4; Figure 4f-i; Extended Data Fig. 8a-e\n  quote: Once silencing ceased, population activity resembling pre-silencing patterns rapidly\n    reemerged and ALM dynamics unfolded in parallel with unperturbed conditions\n  statistics:\n  - about: ramp-mode activity after against before silencing, across trials\n    test: two-sided signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    n: 28 sessions, 18 mice\n  criterion: Per session, ALM ramp mode (Methods, Single-session analyses); ramp-mode activity of\n    each silenced trial at 0.6 s (before), 0.9 s (during) and 1.25 s (after) after the cue\n    (Extended Data Fig. 7a, 8b). Reproduced when (1) the across-trial Pearson correlation between\n    after and before is significantly above 0 across sessions (two-sided signed-rank, p < 0.05),\n    (2) the mean after minus before difference across sessions is not different from 0 by\n    two-sided signed-rank at p < 0.05 (Extended Data Fig. 8c; absence judged on this test), and\n    (3) the correlation of ramp slope before and after silencing (Extended Data Fig. 8d, slope\n    over the first 0.6 s against the rise from the end of silencing to ramp-mode value 2) is\n    significantly above 0. Partially reproduced when two of the three hold.\n- id: ed7c-alm-decodability-recovers\n  statement: ALM population activity predicts lick time on single trials before and after ALM\n    silencing, loses this during silencing and recovers it afterwards, with decoded time shifted in\n    parallel with unperturbed trials.\n  source: Results, ALM silencing pauses the timer, paragraph 5; Extended Data Fig. 7c,d\n  quote: ALM population activity before and after silencing significantly predicted lick time on\n    single trials, whereas this predictability was lost during silencing but recovered afterwards\n  criterion: kNN decoder as in ed4-alm-str-coupling, sessions with decodability above 0.35 (17\n    sessions, 14 mice; 308 neurons). Pearson correlation of decoded lick time with actual lick\n    time at each time bin in silenced trials. Reproduced when its 95% CI (hierarchical bootstrap)\n    is above 0 at 0.6 s and at 1.25 s after the cue and includes 0 at 0.9 s, and decoded T to\n    lick of silenced trials, matched to control trials on decoded time at 0.6 s (Methods,\n    Single-session analyses, paragraph 3), is later than matched controls at 1.25 s with the\n    difference not shrinking from 1.25 s to 1.5 s (difference at 1.5 s at least 80% of that at\n    1.25 s, a threshold fixed here as the paper gives none).\n  depends_on:\n  - ed4-alm-str-coupling\n- id: fig4jm-str-during-alm-silencing\n  statement: During ALM silencing striatal ramp-mode activity decays rapidly but residual activity\n    keeps its trial order and predicts lick time; after silencing striatal activity recovers to\n    near pre-silencing levels and unfolds in parallel with unperturbed trials.\n  source: Results, Striatal dynamics during ALM silencing, paragraph 1; Figure 4j-m; Extended Data\n    Figs. 7e-h and 8f-j\n  quote: Consistently, striatal ramp mode activity decayed rapidly during ALM silencing ...\n    This residual activity preserved rank order and predicted lick time at the single-trial level\n  criterion: Striatal recordings during ALM silencing (12 sessions, 7 mice; 297 neurons in Extended\n    Data Fig. 7e-h; 23 sessions, 15 mice in Extended Data Fig. 8f-j). Reproduced when (1)\n    ramp-mode activity at 0.9 s is below that at 0.6 s in silenced trials (hierarchical bootstrap,\n    p < 0.05), (2) the across-trial correlation of ramp-mode activity between 0.6 and 0.9 s is\n    above 0 across sessions (two-sided signed-rank, p < 0.05), (3) the decoded-against-actual\n    lick time correlation stays above 0 (95% CI) through silencing, and (4) the after minus\n    before ramp-mode difference is not different from 0 (two-sided signed-rank). Partially\n    reproduced when (1) to (3) hold.\n  depends_on:\n  - ed4-alm-str-coupling\n- id: fig5cd-d1-inhibition-behaviour\n  statement: Bilateral VLS D1-SPN inhibition for 0.6 s during the delay increases the no-lick rate\n    by 38% and, in trials with licks, shifts lick time later by 1.0 s, longer than the inhibition\n    and than the ALM silencing effect; inhibition before the cue has no effect.\n  source: Results, Striatal inhibition rewinds the timer, paragraphs 3 and 4; Figure 5c,d\n  quote: increased the no-lick rate by 38% (5.7–41%; mean, 95% CI; n = 6 mice ... In trials with\n    licks, lick time was shifted later by 1.0 s (0.69–1.4 s; mean, 95% CI), significantly longer\n    than the photostimulation duration and the effect of ALM silencing\n  statistics:\n  - about: change in median lick time, bilateral delay inhibition\n    ci:\n      level: 0.95\n      low: 0.69\n      high: 1.4\n      unit: s\n    n: 6 sessions, 6 mice\n  - about: change in no-lick rate, bilateral delay inhibition\n    ci:\n      level: 0.95\n      low: 5.7\n      high: 41\n      unit: percent\n  - about: unilateral delay inhibition, lick time\n    test: hierarchical bootstrap, null hypothesis no change\n    p: 0.002\n    p_relation: \"<\"\n    n: 5 sessions, 5 mice\n  - about: unilateral precue inhibition, lick time\n    test: hierarchical bootstrap\n    p: 0.052\n  - about: unilateral delay inhibition, no-lick rate\n    test: hierarchical bootstrap\n    p: 0.018\n  - about: unilateral precue inhibition, no-lick rate\n    test: hierarchical bootstrap\n    p: 0.23\n  expected:\n  - quantity: change in median lick time, bilateral D1-SPN delay inhibition\n    value: 1.0\n    tolerance: 0.4\n    unit: s\n  - quantity: change in no-lick rate, bilateral D1-SPN delay inhibition\n    value: 38\n    tolerance: 32.3\n    unit: percentage points\n  criterion: Tolerances are the larger sides of the paper's 95% CIs. First D1-SPN inhibition\n    session per mouse; trials with the first lick after 0.6 s for lick time; no-lick within 5 s\n    (Methods, Behavioural analysis). Reproduced when both values are within tolerance, the lick\n    time shift exceeds 0.6 s and exceeds the ALM delay-silencing shift of\n    fig4ab-alm-delay-silencing-shift (hierarchical bootstrap, p < 0.05, one-sided), and the\n    bilateral precue changes are not significant at p < 0.05. Whether \"38%\" is a difference of\n    rates in percentage points (the main reading) or a relative increase is not stated; both are\n    shown.\n  depends_on:\n  - fig4ab-alm-delay-silencing-shift\n- id: fig5cd-unilateral-half\n  statement: Unilateral D1-SPN inhibition produces about half the effect of bilateral inhibition.\n  source: Results, Striatal inhibition rewinds the timer, paragraph 4; Figure 5c,d\n  quote: Unilateral inhibition produced approximately half the effect of bilateral inhibition,\n    suggesting additive effects\n  criterion: Unilateral sessions (5 sessions, 5 mice) against bilateral (6 sessions, 6 mice), same\n    measures as fig5cd-d1-inhibition-behaviour. \"Approximately half\" has no stated bound; fixed\n    here as a ratio of unilateral to bilateral shift in median lick time between 0.3 and 0.7.\n    Reproduced when the ratio of lick-time shifts is in that range; the no-lick ratio is\n    reported.\n  depends_on:\n  - fig5cd-d1-inhibition-behaviour\n- id: fig5e-inhibition-efficacy\n  statement: Optrode recordings show 9 of 25 SPNs (36%) significantly inhibited by D1-SPN\n    photoinhibition; bilateral VLS D1-SPN inhibition inhibits 16.7% and excites 18.0% of ALM\n    neurons during the delay and lowers ALM activity in the ITI by only 0.17 spikes per second.\n  source: Results, Striatal inhibition rewinds the timer, paragraph 2; Results, The striatum\n    supports ALM timing dynamics, paragraph 1; Figure 5e\n  quote: 9 out of 25 SPNs (36%) significantly reduced spike rates without axonal excitation ...\n    Inhibiting VLS D1-SPN during the ITI reduced ALM activity just by 0.17 ± 0.14 spikes per second\n    (mean ± s.e.m.). During delay inhibition, only 16.7% and 18.0% of ALM neurons were\n    significantly inhibited and excited, respectively\n  expected:\n  - quantity: SPNs significantly inhibited (optrode)\n    value: 9\n    tolerance: 0.9\n    unit: neurons of 25\n  - quantity: ALM neurons inhibited during bilateral D1-SPN delay inhibition\n    value: 16.7\n    tolerance: 1.67\n    unit: percent\n  - quantity: ALM neurons excited during bilateral D1-SPN delay inhibition\n    value: 18.0\n    tolerance: 1.8\n    unit: percent\n  - quantity: reduction of ALM rate by D1-SPN inhibition in the ITI\n    value: 0.17\n    tolerance: 0.14\n    unit: spikes/s\n  criterion: Classification as in fig4c-str-decrease-alm-silencing (Methods, Single-cell\n    analyses, paragraph 4; 25 SPNs, 5 mice; 156 ALM neurons, 6 mice). The ITI reduction tolerance\n    is the paper's s.e.m. The ITI measure is open; readings, (a) precue inhibition trials, mean\n    rate over the 0.6-s inhibition against the same window in control trials, (b) the same over\n    50 to 250 ms from onset. Reproduced when all values are within tolerance under one reading.\n- id: fig5hk-str-rewind\n  statement: During unilateral D1-SPN inhibition striatal population patterns stop unfolding and\n    slightly recede along the normal pattern, ramp-mode activity and decoded time decay gradually,\n    and after inhibition the ramp restarts from the post-inhibition level without rapid recovery.\n  source: Results, Striatal inhibition rewinds the timer, paragraphs 5 and 6; Figure 5h-k;\n    Extended Data Fig. 7i-l\n  quote: striatal ramp mode activity and decoded T to lick gradually decayed during photoinhibition\n    ... after inhibition, the ramp restarted from the post-inhibition level without a rapid recovery\n  criterion: Optrode sessions with unilateral inhibition (Fig. 5k, 10 sessions, 5 mice; Extended\n    Data Fig. 7i-l, 133 neurons, 7 sessions, 5 mice). Matched trials as in\n    ed7c-alm-decodability-recovers. Reproduced when, in inhibited trials, ramp-mode activity at\n    0.9 s is below 0.6 s and at 1.2 s (end of inhibition) below 0.9 s (a decay continuing through\n    inhibition, against the rapid drop of ALM silencing), and at 1.25 s it stays below matched\n    controls by at least as much as at 0.9 s (no rapid recovery), each by hierarchical bootstrap\n    at p < 0.05; partially reproduced when the decay holds and the recovery test does not.\n  depends_on:\n  - ed7c-alm-decodability-recovers\n- id: fig5lo-alm-rewind\n  statement: During bilateral VLS D1-SPN inhibition ALM ramp-mode activity and decoded time decay\n    gradually and then resume in near-parallel with controls without rapid recovery; the return of\n    decoded time to its pre-perturbation level is significantly slower than after ALM silencing.\n  source: Results, The striatum supports ALM timing dynamics, paragraphs 2 and 3; Figure 5l-o;\n    Extended Data Figs. 7m-p, t, u and 8k-o\n  quote: ALM ramp mode activity and decoded T to lick gradually decayed during VLS D1-SPN inhibition\n    but resumed ramping in near-parallel with controls after inhibition ended, without rapid\n    recovery ... Consistently, the recovery of T to lick to the pre-perturbation level was\n    significantly slower than that after ALM silencing\n  statistics:\n  - about: time for decoded time to return to pre-perturbation level, D1-SPN inhibition against\n      ALM silencing\n    test: hierarchical bootstrap, null hypothesis equal\n    p: 0.05\n    p_relation: \"<\"\n  criterion: ALM recordings during bilateral D1-SPN inhibition (Fig. 5o, 6 sessions, 6 mice;\n    Extended Data Fig. 7m-p, 243 neurons, 5 sessions, 5 mice). Reproduced when (1) the increase in\n    ramp-mode activity from the middle (0.9 s) to the end (1.2 s) of the perturbation is\n    significantly larger for ALM silencing than for D1-SPN inhibition (Extended Data Fig. 7t),\n    (2) the time for matched decoded T to lick to return to its pre-perturbation level after the\n    perturbation ends is longer for D1-SPN inhibition than for ALM silencing at p < 0.05\n    (Extended Data Fig. 7u), and (3) the after minus before ramp-mode difference is below 0 after\n    D1-SPN inhibition (Extended Data Fig. 8m). Partially reproduced when two hold. The\n    return-time measure is not defined in the text; readings, (a) first time the matched\n    difference in decoded time stops changing (slope within 10% of control), (b) first time the\n    normalized decoded time regains its value at perturbation onset.\n  depends_on:\n  - fig4fghi-alm-recovery\n  - ed7c-alm-decodability-recovers\n- id: ed11-rewind-direction\n  statement: In the ramp-middle mode plane, ALM activity during D1-SPN inhibition tends to evolve\n    against the normal trajectory, whereas during ALM silencing it moves towards zero.\n  source: Results, The striatum supports ALM timing dynamics, paragraph 3; Figure 5g; Extended Data\n    Fig. 11\n  quote: ALM dynamics in the two-dimensional space defined by ramp mode and middle mode tended to\n    evolve opposing to the normal trajectory during VLS D1-SPN inhibition ... unlike ALM silencing,\n    which drove activity towards zero\n  criterion: Vector fields as in Methods, Single-session analyses, paragraph 4 (50-ms bins,\n    projections normalized by control SD without mean subtraction, spatial bins of 0.5, at least\n    30 points, inhibition 100 to 400 ms after onset, states within pi/6 of the zero direction\n    excluded); 28 ALM-silencing and 9 D1-inhibition sessions. Reproduced when, pooled over\n    sessions, the median angle between control and inhibition vectors exceeds 90 degrees for\n    D1-SPN inhibition, and for ALM silencing the median angle to the zero direction is smaller\n    than the median angle to the reversed control vector, while for D1-SPN inhibition it is not.\n    The comparison test is not named; a two-sided rank-sum test of the angle distributions\n    between conditions at p < 0.05 is reported.\n- id: fig6-onset-and-hazard\n  statement: ALM silencing at 0.6 s and 0.9 s onsets shifts lick time similarly with full recovery\n    of the hazard rate, whereas D1-SPN inhibition gives larger onset-dependent shifts and drives\n    the hazard rate to zero at inhibition offset.\n  source: Results, The striatum supports ALM timing dynamics, paragraph 5; Figure 6d-m\n  quote: Consistently, ALM silencing at different onsets during delay produced state-independent\n    shifts with full hazard rate recovery ... whereas D1-SPN inhibition produced larger,\n    state-dependent shifts and drove the hazard rate to zero at inhibition offset\n  statistics:\n  - about: ALM silencing, sessions with significant difference between onsets\n    test: Kolmogorov-Smirnov test\n    p: 0.05\n    p_relation: \"<\"\n    n: 15 sessions, 8 mice\n  - about: D1-SPN inhibition, sessions with significant difference between onsets\n    test: Kolmogorov-Smirnov test\n    p: 0.05\n    p_relation: \"<\"\n    n: 7 sessions, 7 mice\n  expected:\n  - quantity: ALM sessions with significant positive onset difference\n    value: 3\n    tolerance: 0.3\n    unit: sessions of 15\n  - quantity: ALM sessions with significant negative onset difference\n    value: 1\n    tolerance: 0.1\n    unit: sessions of 15\n  - quantity: D1-SPN sessions with significant positive onset difference\n    value: 6\n    tolerance: 0.6\n    unit: sessions of 7\n  criterion: Sessions with both 0.6-s and 0.9-s onsets. Per session, two-sample KS test between\n    lick times of the two onsets; the sign of the maximum vertical difference (0.6 minus 0.9 s\n    CDF) is the direction. Hazard rate h = f/(1 - F) of lick times in 20-ms bins, 5-bin boxcar\n    (Methods, Timer model and hazard rate analyses). Reproduced when the counts are within\n    tolerance (in practice exact) and, for 0.9-s onset trials, the hazard rate after\n    manipulation is not below pre-manipulation for ALM silencing but is below it, near 0, for\n    D1-SPN inhibition (bootstrap, p < 0.05). The \"post\" time of Fig. 6h,m is not defined in the\n    text; readings, (a) at offset (1.5 s), (b) the 100 ms after offset. Partially reproduced when\n    the counts hold and the hazard comparison does not, or the reverse.\n- id: fig6bc-timer-model\n  statement: In a timer modelled as an accumulator, a pause or slowdown shifts the lick-time\n    distribution and hazard rate equally regardless of onset with hazard above 0 at offset,\n    whereas a rewind produces larger, onset-dependent shifts and drops the hazard rate to 0.\n  source: Results, The striatum supports ALM timing dynamics, paragraph 5; Figure 6a-c; Methods,\n    Timer model and hazard rate analyses\n  quote: This produces an equal-magnitude, parallel shift in the lick-time distribution and its\n    hazard rate ... and produces large, state-dependent shifts in the lick-time distribution due\n    to a floor effect\n  data: elsewhere\n  where: none deposited; the timer model is specified in the Methods (Timer model and hazard rate\n    analyses) and the paper's repository has no code for it\n  criterion: Simulate as in the Methods; threshold 1, per-trial rate r set so that lick times\n    follow IG(1.3, 12), 10,000 trials, manipulation of 600 ms from 0.6 s or 0.9 s with linear\n    decay over the last 300 ms; pause c = 0 and slowdown c = 0.5; rewind with negative r_decay,\n    T floored at 0 and fixed at 0 after 320 ms at 0. The r_decay value is not given; readings,\n    values giving a rewind of 25%, 50% and 100% of the state reached at onset. Reproduced when,\n    under each reading, the pause and slowdown shift the two onsets' median lick times by\n    amounts within 10% of each other with hazard above 0 at offset, and the rewind shifts them\n    by amounts differing by more than 10% with hazard 0 at offset.\n- id: ed10-duration-and-no-lick\n  statement: Longer D1-SPN inhibition shifts lick time more than ALM silencing of the same duration\n    and increases no-lick trials, while longer ALM silencing shifts lick time without more\n    no-lick trials; no-lick trials can be predicted from ALM activity before inhibition.\n  source: Results, The striatum supports ALM timing dynamics, paragraph 4; Extended Data Fig. 10\n  quote: No-lick trials can be predicted based on ALM activity preceding the perturbation ...\n    Consistent with a rewind effect, prolonged D1-SPN inhibition caused a longer decay of ALM\n    timing dynamics, shifting lick time more, and leading to more no-lick trials ... In contrast,\n    prolonged ALM silencing shifted lick time more without increasing no-lick trials\n  statistics:\n  - about: lick-time shift, D1-SPN against ALM, 0.3 s duration\n    test: hierarchical bootstrap, null hypothesis ALM shift >= D1-SPN shift\n    p: 0.013\n    n: 4 sessions, 4 mice each\n  - about: 0.6 s duration\n    test: hierarchical bootstrap\n    p: 0.021\n  - about: 0.9 s duration\n    test: hierarchical bootstrap\n    p: 0.019\n  criterion: D1-SPN inhibition at 0.15 mW and ALM silencing at 1.5 mW for 0.3, 0.6 and 0.9 s from\n    0.6 s after the cue (4 sessions, 4 mice each). Reproduced when (1) the D1-SPN shift exceeds\n    the ALM shift at each duration at p < 0.05, (2) the slope of no-lick rate on inhibition\n    duration is above 0 for D1-SPN inhibition (one-sided hierarchical bootstrap, p < 0.05) and\n    not for ALM silencing, and (3) in the bilateral D1-SPN sessions of Extended Data Fig. 10b (8\n    sessions, 8 mice), decoded time to lick at 0.6 s is later in no-lick than in lick inhibition\n    trials at p < 0.05. Partially reproduced when two of the three hold.\n  depends_on:\n  - ed4-alm-str-coupling\n- id: ed12-weak-alm-silencing\n  statement: Weaker ALM silencing (0.3 mW) gives a weak but rapid decay and recovery of ALM ramping\n    and a mild behavioural effect, and inhibits fewer SPNs (15%, 25 of 169) than D1-SPN inhibition\n    does (36%, 9 of 25).\n  source: Results, The striatum supports ALM timing dynamics, paragraph 4; Extended Data Fig. 12a-f\n  quote: Even weaker ALM inhibition (0.3 mW) caused a weak yet rapid decay in ramp mode activity at\n    photostimulation onset, followed by a recovery of ramping during photostimulation\n  statistics:\n  - about: SPNs inhibited, weak ALM silencing against D1-SPN inhibition\n    test: chi-square test\n    p: 0.04\n    n: 169 and 25 SPNs\n  expected:\n  - quantity: SPNs significantly inhibited by weak ALM silencing\n    value: 25\n    tolerance: 2.5\n    unit: neurons of 169\n  criterion: Sessions with interleaved 0.3 and 1.5 mW ALM silencing (23 sessions, 12 mice; 256 ALM\n    cells; 169 SPNs). Reproduced when the count is within tolerance, the chi-square test against\n    9 of 25 gives p < 0.05, the weak-silencing lick-time shift is positive and smaller than the\n    strong one (hierarchical bootstrap, p < 0.05), and weak-silencing ramp-mode activity at the end\n    of silencing (1.2 s) does not differ from matched controls at p < 0.05. Partially reproduced\n    when the count and test hold alone.\n- id: ed6-effect-attenuation\n  statement: Optogenetic effects attenuate over days; ALM post-silencing rebound and licks grow and\n    the lick-time shift weakens after the first days, and the behavioural effect of D1-SPN\n    inhibition declines sharply over sessions.\n  source: Results, ALM silencing pauses the timer, paragraph 2; Extended Data Fig. 6a-c, f-i\n  quote: We noticed that for ALM silencing, post-silencing rebound activity increased over days ...\n    Third, we observed that the behavioral effect of D1-SPN inhibition showed a drastic decline\n    over sessions\n  criterion: All manipulation sessions per mouse in order of date (14 ALM mice, 6 D1-SPN mice).\n    Reproduced when the ALM delay-silencing shift in session 1 exceeds that of a later session at\n    p < 0.05 and the D1-SPN shift in session 1 exceeds that of session 2 at p < 0.05 (one-sided\n    bootstrap, Extended Data Fig. 6f,h); partially reproduced when one holds.\n- id: suppfig7-d2-and-dms\n  statement: Inhibiting D2-SPNs or both SPN types with stGtACR1 triggers licking during\n    photostimulation, and D1-SPN inhibition has a stronger behavioural effect in the VLS than in\n    the dorsomedial striatum.\n  source: Results, Striatal inhibition rewinds the timer, paragraphs 1 and 4; Supplementary Fig. 7\n    (not in the text read)\n  quote: inhibiting D2-SPN or both SPN types with the soma-targeted light-dependent chloride\n    channel, stGtACR1, triggered licking during photostimulation ... The behavioural effect of\n    inhibition was stronger in the VLS than in the dorsomedial striatum\n  criterion: The figure and its statistics are in Supplementary Fig. 7, which was not supplied.\n    From the text, reproduced when, in D2-SPN (Adora2-Cre) and pan-SPN (CamKII-stGtACR1)\n    sessions, the probability of a lick during photostimulation exceeds that in the same window of\n    control trials (hierarchical bootstrap, p < 0.05), and the D1-SPN lick-time shift in VLS\n    sessions exceeds that in dorsomedial sessions (p < 0.05).\n- id: ed1-network-models\n  statement: Among two-region positive-feedback network models, only the one with the striatum as\n    the integrator and the ALM as its input and follower reproduces both the pause after ALM\n    silencing and the rewind after striatal inhibition; prolonged silencing does not distinguish\n    the models.\n  source: Methods, Network models, paragraphs 3 and 4; Extended Data Fig. 1\n  quote: The model that best matched the neural dynamics observed in our data featured the\n    striatum as a perfect integrator and the ALM as a crucial input region\n  data: elsewhere\n  where: GitHub inagaki-lab/Yang_et_al_2024 at commit 1d500d7d3192fde532f9bf5d716c34c56685e9cc,\n    codeForEDF1_github (model code, rerun; Zenodo doi:10.5281/zenodo.17343841)\n  criterion: Run main.py with each network_type of config.py (externally_driven_1input,\n    two_region_integrator_1input, two_integrator_1input, one_integrator_follower_opposite_1input,\n    one_integrator_follower_opposite_leaky_1input, data). Lick time is when ramp-mode activity\n    reaches 1 (Methods, Network models, last paragraph). Reproduced when only the \"data\" model\n    (Extended Data Fig. 1f) gives an ALM-silencing lick-time shift between 0.3 and 0.9 s (near the\n    0.6-s silencing) together with a striatal-inhibition shift longer than the ALM-silencing\n    shift, and prolonged ALM silencing abolishes ramping in every model.\n- id: ed9-feedforward-models\n  statement: In multi-regional feedforward networks, only the model with a striatal\n    quasi-integrator and the ALM as input and follower reproduces the pause of time representation\n    by ALM silencing and the decay by striatal inhibition.\n  source: Results, Striatal dynamics during ALM silencing, paragraph 5; Extended Data Fig. 9\n  quote: We modelled the ALM as the input and follower to a subcortical feedforward network; in\n    this configuration, ALM perturbation reproduced the pause in time representation (but not in\n    alternative models\n  data: elsewhere\n  where: GitHub inagaki-lab/Yang_et_al_2024 at commit 1d500d7d3192fde532f9bf5d716c34c56685e9cc,\n    codeForEDF15_github/codeForEDF15_github.m (model code, rerun)\n  criterion: Run codeForEDF15_github.m for STRintegrator, ALMintegrator, distributed and redundant.\n    Reproduced when, for STRintegrator only, the ALM-silencing lick-time shift is between 0.3 and\n    0.9 s and the striatal-inhibition shift exceeds it, and in the other three ALM silencing\n    resets integration (shift above 0.9 s).\n"
}
```

```
File created successfully at: claims/yang-2025-integrator.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/yang-2025-integrator.yaml paper/10.1038-s41586-025-09778-2.txt; grep -n "—\|rather" claims/yang-2025-integrator.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -nE '^[^#]*\S: \S' claims/yang-2025-integrator.yaml | grep -vE '^[0-9]+:\s*(- )?[a-z_]+: ' | head
```

```
(Bash completed with no output)
```

**Agent**

I wrote `claims/yang-2025-integrator.yaml` with 36 claims. The quote checker passes with no problems. Nothing is committed.

**Text read**
- **Version:** the version of record, open access, full text from Europe PMC (PMC12851927). It includes the main text, the figure legends, the Methods and all 12 Extended Data legends.
- **Supplement:** the Supplementary Information PDF was not under `paper/`. That covers the Supplementary Discussion, Supplementary Figs. 1–8, Table 1 (sample sizes per experiment) and Table 2 (model parameters). No PDF of the paper was supplied either, so I could not read figure axes. I went ahead because the main and Extended Data findings do not rest on the supplement. The three claims that touch it say so.
- **Code:** `inagaki-lab/Yang_et_al_2024` at commit 1d500d7. It has one example script that plots data from an NWB file, which names the trial and unit columns including `GoodTrials`. It also has the model code for Extended Data Figs. 1 and 9. It has no data-analysis code and no code for the Fig. 6 timer model.

**Counts**
- 36 claims, all with quotes. None needed an `inferred` note.
- 25 claims record statistics (47 values in all); 19 have expected values; 36 have criteria.
- 33 claims use the dataset; 3 are model claims marked `data: elsewhere` (Extended Data Figs. 1 and 9, and the Fig. 6 timer).

**Details the paper leaves open, and the readings named**
- **Hierarchical bootstrap:**
  - CI from percentiles.
  - p-value as the one-sided fraction of iterations, or that fraction doubled for "no change" nulls.
  - Medians on trials pooled across sessions, or per-session medians averaged.
- **Trial selection:** the code's `GoodTrials` column, or the Methods' engagement rule recomputed.
- **Block adaptation "within ~10 trials":** 80% of the way to the new level by trials 11–20, or an exponential with a time constant of 10 trials or fewer.
- **Fig. 2d regression:**
  - Reward coded 1/0 or ±1.
  - Fit per session or per mouse.
  - Tested by hierarchical bootstrap or by signed-rank test.
- **"37% of these" ramping neurons:** 37% of the neurons that peak near cue or lick, or 37% of all neurons.
- **Fit time base for the ramping analysis:** the mean PSTH, or the PSTH up to each trial's lick.
- **Temporal-warping trial set:** control trials with a lick after the delay, or all control trials with a lick.
- **Warped-time comparison grid for mode scaling:** a common normalized axis, or up to the earlier lick only.
- **Window for the 22.8% ITI result:** 0–1 s or 1–2 s before the cue.
- **Base of the 60% of striatal neurons:** the 238 analysed or the 372 recorded.
- **"38%" no-lick increase:** percentage points or a relative increase.
- **0.17 spikes/s ITI reduction window:** the full inhibition window, or 50–250 ms from onset.
- **"Post" time for the Fig. 6 hazard rate:** at offset or in the 100 ms after.
- **Return-time measure for decoded time (Extended Data Fig. 7u):** two readings.
- **Ramp-mode difference window in the cue-intensity experiment:** two readings.
- **Timer model:** the rewind rate is not given; readings of 25%, 50% and 100% rewind.
- **0.35 decodability cutoff for simultaneous-recording sessions:** applied or not.
- **Thresholds I fixed because the paper gives none, each stated as such in its criterion:**
  - "Approximately half": a unilateral-to-bilateral ratio of 0.3 to 0.7.
  - Decoded-time offset "persists": at least 80% of it remains from 1.25 s to 1.5 s.
  - Model lick-time shift "near the silencing duration": 0.3 to 0.9 s.

**Missing from the paper text that claims needed**
- **Supplementary Figs. 3–4:** the switch-adaptation measure and the regression model selection.
- **Supplementary Fig. 7:** D2-SPN inhibition and VLS versus dorsomedial striatum. The claim rests only on the main-text sentences.
- **Supplementary Table 1:** which mice and sessions belong to each experiment.
- **Figure axes:** the four time windows of Extended Data Fig. 2l. The author has to read them from the published figure.

## End of run

24 turns, 7 minutes, $2.58 at API prices, result: success.
