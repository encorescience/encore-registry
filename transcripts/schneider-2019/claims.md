# schneider-2019 · claims · run 48180958466

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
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
cd  grep -l "archive: ebrains" claims/*.yaml | head -3; grep -A3 "^dataset:" $(grep -l "archive: ebrains" claims/*.yaml | head -1); cat papers/datasets/schneider-2019.yaml 2>/dev/null; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1814504116.txt",
 "offset": 30,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text and supplement are present. Reading the rest of the SI.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.1814504116.txt",
 "offset": 430,
 "limit": 1010
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper and SI are complete. Next I'm looking up the dataset's description and the paper's linked code.

**Agent calls Bash**

```bash
cd  grep -ril "wqq0-psr" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v transcripts | head;
```

```
./targets/ebrains_choices.yaml
./targets/ebrains.json
./papers/match/ebrains-wqq0-psr.yaml
./papers/manifest.yaml
./papers/datasets/schneider-2019.yaml
```

**Agent calls Bash**

```bash
cd  cat papers/match/ebrains-wqq0-psr.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'wqq0' in json.dumps(t).lower(): print(json.dumps(t,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:wqq0-psr names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: wqq0-psr
date: '2026-12-08'
papers:
- doi: 10.1073/pnas.1814504116
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others:
    - Zenodo:1489227
    - Zenodo:1401465
    - Zenodo:1401468
  verdict: primary
  by: agent
  reason: The dataset is the EBRAINS copy of the paper's Zenodo deposit (its data descriptor points to Zenodo 1489228), with the same title and the five analysed subjects (sub-01, 03, 07, 08, 09) and the ambiguous, unambiguous and motion localizer runs the main findings rest on. The control sessions in the SI appendix do not appear in the file list, but the main results do not rest on them.
[... 84 more lines not kept]
```

**Agent**

Now finding the paper's code (refs 43, 44; the reference list is not in the text).

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://zenodo.org/api/records/1489227" | python3 -c "import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m['title']);print([r for r in m.get('related_identifiers',[])])" ; curl -s "https://api.github.com/users/MSchnei/repos?per_page=100" | python3 -c "import json,sys;[print(r['full_name'],r['description']) for r in json.load(sys.stdin)]" | grep -i -E "quartet|motion|column"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/MSchnei/motion_quartet_scripts && cd motion_quartet_scripts && git log -1 --format="%H %cd" && find . -type f -not -path './.git/*' | sort && cat README* | head -60
```

```
68aa2c40b00cd66d78f1c6f73f02d5ddc1e8237a Wed Feb 27 11:18:49 2019 +0100
./.gitignore
./AnalysisCode/MetaScript/01_createFolders.sh
./AnalysisCode/MetaScript/02_downloadData_copyToFolders.sh
./AnalysisCode/MetaScript/03_downloadTools_copyToFolders.sh
./AnalysisCode/P1/Session01/b_01_createFmrFiles.txt
./AnalysisCode/P1/Session01/b_01a_BV_printFolderNames.py
./AnalysisCode/P1/Session01/b_02_BV_SCS.js
./AnalysisCode/P1/Session01/b_03_BV_fmr2nii.m
./AnalysisCode/P1/Session01/b_04a_createFuncMask.txt
./AnalysisCode/P1/Session01/b_05a_MotCor.m
./AnalysisCode/P1/Session01/b_06_BV_nii2fmr.m
./AnalysisCode/P1/Session01/b_07_BV_HPF.js
./AnalysisCode/P1/Session01/b_08_TU/acqparams_readout.txt
./AnalysisCode/P1/Session01/b_08_TU/acqparams_unwarp_readout.txt
./AnalysisCode/P1/Session01/b_08_TU/b0_MQ.cnf
./AnalysisCode/P1/Session01/b_08_TU/b_01_BV_createFmrFiles_4TU.js
./AnalysisCode/P1/Session01/b_08_TU/b_02_BV_correct_FMR_4TU.js
./AnalysisCode/P1/Session01/b_08_TU/b_03b_BV_topup_linux.m
./AnalysisCode/P1/Session01/b_08_TU/b_04b_BV_applytopup_linux.m
[... 171 more lines not kept]
```

**Agent**

The repo holds only preprocessing and stimulus scripts, no statistical analysis. A quick look at the stimulus and HPF scripts for details the claims touch:

**Agent calls Bash**

```bash
cd $TMPDIR/motion_quartet_scripts; grep -n -i -E "key|button|log|duration|nr.*block|TR|vol" StimulusScripts/MotionQuartet/ambiguous.py | head -50; echo ----; grep -n -i -E "cycle|hpf|filter|lin" AnalysisCode/P1/Session01/b_07_BV_HPF.js | head
```

```
7:from psychopy import visual, event, core, monitors, logging, gui, data, misc
18:# specify TR
19:TR = 2.0
21:# %% SAVING and LOGGING
31:expInfo['date'] = data.getDateStr()  # add a simple timestamp
46:# Name and create specific folder for logging results
47:logFolderName = dataFolderName + os.path.sep + 'Logging'
48:if not os.path.isdir(logFolderName):
49:    os.makedirs(logFolderName)
50:logFileName = logFolderName + os.path.sep + '%s_%s_Run%s_%s' % (
65:# save a log file and set level for msg to be received
66:logFile = logging.LogFile(logFileName+'.log', level=logging.INFO)
67:logging.console.setLevel(logging.WARNING)  # set console to receive warnings
79:# log monitor info
80:logFile.write('MonitorDistance=' + unicode(distanceMon) + 'cm' + '\n')
81:logFile.write('MonitorWidth=' + unicode(widthMon) + 'cm' + '\n')
82:logFile.write('PixelWidth=' + unicode(PixW) + '\n')
83:logFile.write('PixelHeight=' + unicode(PixH) + '\n')
91:                      fullscr=True,  # for psychoph lab: fullscr = True
106:logFile.write('Conditions=' + unicode(Conditions) + '\n')
[... 35 more lines not kept]
```

**Agent**

Now the schema keys used across claims files, and the checker:

**Agent calls Bash**

```bash
cd  cat claims/*.yaml | grep -oE "^[a-z_]+:|^  [a-z_]+:|^- [a-z_]+:" | sort | uniq -c | sort -rn | head -40; sed -n 1,60p tools/claims_check.py
```

```
11478 - id:
  11478   statement:
  11478   source:
  11250   quote:
  11088   criterion:
   5181   expected:
   5117   depends_on:
   4969   statistics:
   2043   data:
    853   where:
    513   datasets:
    438   kind:
    371 schema_version:
    371 paper:
    371 claims:
    335 - date:
    335   ready:
    335   model:
    335   changes:
    333 checks:
[... 65 more lines not kept]
```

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
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:5000])"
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

I have everything needed: full text, Methods, and SI (pages 1 to 28, with Tables S1 to S4 as text). The linked code is preprocessing and stimulus scripts only. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/schneider-2019.yaml",
 "content": "# Claims for Schneider, Kemper, Emmerling, De Martino & Goebel (2019), PNAS 116(13), \"Columnar\n# clusters in the human motion complex reflect consciously perceived motion axis\".\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record as served by Europe PMC (PMC6421420, open access JATS), main\n# text, figure legends and Materials and Methods, with the SI Appendix (pnas.1814504116.sapp.pdf,\n# 28 pages, SI Materials and Methods, SI Results, SI Discussion, Figs. S1 to S13 legends, Tables\n# S1 to S4) from PMC's open-data files. The main-text reference list is not in the text; refs 43\n# and 44 (data and scripts) were identified from the SI and the code repository's README. The main\n# PDF is not under paper/, so numbers drawn only in main figures (Fig. 3B intervals, Fig. 4D\n# intervals) cannot be read.\n#\n# Code read: github.com/MSchnei/motion_quartet_scripts at commit 68aa2c40b00cd66d78f1c6f73f02d5ddc1e8237a\n# (2019-02-27), archived as Zenodo record 1489246. It holds the PsychoPy stimulus scripts\n# (MotionQuartet/ambiguous.py and unambiguous.py, the hMT+ localizer, the random dot motion\n# scripts for control experiments I and II) and the preprocessing scripts per subject and\n# session (BrainVoyager slice scan time correction and high-pass filtering with a GLM Fourier\n# basis of 5 cycles, SPM12 motion correction, FSL topup, FLIRT and FNIRT). It holds no code for\n# the statistics (GLMs, permutation tests, correlations, grid sampling, Meng's test). The pRF\n# analysis uses the authors' pyprf_feature (Zenodo 10.5281/zenodo.1401465) and ViFiCov (Zenodo\n# 10.5281/zenodo.1401468). The SI states that \"Where not specified otherwise, default settings\n# were used\" for BrainVoyager 20.0, SPM 12 and FSL 5.0; criteria below take software defaults\n# from that sentence where the Methods are silent.\n#\n# Data the paper used (SI Materials and Methods). Nine participants were scanned at 7 T; S2, S4,\n# S5 and S6 were excluded, leaving five analysed subjects, S1, S3, S7, S8 and S9 (3 females,\n# 23 to 28 years). Per subject, over two sessions on separate days, 3 hMT+ localizer runs\n# (1.6 mm isotropic, TR 2 s, 240 volumes; moving against static dots in left, central and right\n# apertures), 5 to 6 runs of the ambiguous motion quartet (Experiment 1; 0.8 mm isotropic, TR\n# 2 s, 300 volumes; 40 s quartet blocks and 16 s flicker baseline; the subject reports the\n# perceived axis, horizontal or vertical, by button press, the button mapping swapped between\n# sessions) and 5 to 6 runs of the physical motion quartet (Experiment 2; 300 volumes; 40 s\n# blocks in which the motion axis alternates every 10 s, subjects again pressing buttons), with\n# T1w and PDw MPRAGE anatomicals (0.6 mm). Control experiment I (axis-of-motion tuning, S1 and\n# S3, 3 runs of 204 volumes, four motion axes), control experiment II (horizontal and vertical\n# dot motion in a matched square annulus aperture, S1, S3 and S9, third session, 5 to 8 runs of\n# 222 volumes) and control experiment III (pRF mapping, S3 and S7, fourth session, 6 runs of 172\n# volumes, TR 3 s). The measured variables are BOLD time series, the button-press times that\n# define horizontal and vertical perceptual periods, and stimulus timing.\n#\n# The paper deposited its data as BIDS nifti files on Zenodo (10.5281/zenodo.1489227). EBRAINS\n# WQQ0-PSR (doi 10.25493/WQQ0-PSR) carries the paper's title and abstract and names the Zenodo\n# record as its data descriptor; it is meant to hold the same deposit. Whether it holds the\n# control sessions, the button-press logs and the anatomical segmentations is the author's to\n# find. The hMT+ delineation was drawn by hand on the inflated surface and the segmentation was\n# polished by hand (SI, ROI definitions; Structural data analysis); the paper does not say those\n# images were deposited.\n#\n# Method shared by several claims, from the paper. Clusters for Experiment 1 are the voxels of\n# the subject's hMT+ ROI with a significant [q(FDR) < 0.05] preference for horizontal over\n# vertical (horizontal cluster) or vertical over horizontal (vertical cluster) motion in a GLM\n# of the physical motion runs (Results, paragraph 2; SI, Event-related signal modulations).\n# Perceptual periods come from the button presses. Details the paper leaves open, used by more\n# than one claim, are named in the criteria: the HRF (BrainVoyager's default two-gamma, by the\n# SI's default-settings sentence), serial correlation in the Experiment 1 and 2 GLMs (the SI\n# names AR(2) only for the localizer GLM, so the default, none, is the first reading and AR(2)\n# the variant), the set over which FDR is controlled (the ROI, or all voxels of the slab), and\n# how condition labels are permuted.\nschema_version: 2\npaper: doi:10.1073/pnas.1814504116\nclaims:\n- id: hmt-localizer-bilateral\n  statement: Every analysed subject showed significant bilateral responses to moving dots, q(FDR)\n    < 0.05, at the posterior/dorsal limb of the inferior temporal sulcus, from which a bilateral\n    hMT+ ROI of 7361 to 10267 voxels was delineated.\n  source: Results, paragraph 1; SI Materials and Methods, ROI definitions; Table S1\n  quote: All subjects showed significant [corrected for multiple comparisons using false discovery\n    rate, q(FDR) < 0.05] bilateral responses to moving dots at the posterior/dorsal limb of the\n    inferior temporal sulcus\n  expected:\n  - quantity: localizer FDR threshold, S1\n    value: 3.00\n    tolerance: 0.30\n    unit: t(474)\n  - quantity: localizer FDR threshold, S3\n    value: 2.80\n    tolerance: 0.28\n    unit: t(474)\n  - quantity: localizer FDR threshold, S7\n    value: 2.68\n    tolerance: 0.268\n    unit: t(474)\n  - quantity: localizer FDR threshold, S8\n    value: 2.81\n    tolerance: 0.281\n    unit: t(474)\n  - quantity: localizer FDR threshold, S9\n    value: 2.75\n    tolerance: 0.275\n    unit: t(474)\n  - quantity: ROI voxels, S1\n    value: 8341\n    tolerance: 834\n    unit: voxels\n  - quantity: ROI voxels, S3\n    value: 10267\n    tolerance: 1027\n    unit: voxels\n  - quantity: ROI voxels, S7\n    value: 8394\n    tolerance: 839\n    unit: voxels\n  - quantity: ROI voxels, S8\n    value: 7923\n    tolerance: 792\n    unit: voxels\n  - quantity: ROI voxels, S9\n    value: 7361\n    tolerance: 736\n    unit: voxels\n  criterion: As in SI, ROI definitions. A single-subject voxelwise GLM of the localizer runs with\n    AR(2) correction and one predictor each for moving dots in the left, central and right\n    aperture (two-gamma HRF, the BrainVoyager default the SI's default-settings sentence implies);\n    voxels with a significant response to the central condition at q(FDR) < 0.05. The FDR set is\n    open, (a) all voxels of the functional slab mask or (b) all brain voxels of the localizer\n    volume; both are run. Reproduced when, in every subject, significant central-aperture voxels\n    form a cluster in each hemisphere at the posterior/dorsal limb of the inferior temporal\n    sulcus and the FDR threshold is within tolerance. The voxel counts rest on a manual drawing\n    and a hand-polished grey matter segmentation (SI, ROI definitions) and are compared only\n    when the authors' ROI masks are available; otherwise they are reported against Table S1\n    without deciding the claim.\n- id: physical-clusters\n  statement: In each subject, the physical motion experiment revealed hMT+ voxels with a\n    significant preference, q(FDR) < 0.05, for horizontal or for vertical motion, from which a\n    horizontal and a vertical cluster were formed.\n  source: Results, paragraph 2; SI Fig. S3\n  quote: In response to this physical motion, we observed voxels in area hMT+ with a significant\n    [q(FDR) < 0.05] preference for either horizontal or vertical motion\n  depends_on:\n  - hmt-localizer-bilateral\n  expected:\n  - quantity: FDR threshold for the horizontal against vertical contrast, S1\n    value: 2.80\n    tolerance: 0.28\n    unit: t(1492)\n  - quantity: FDR threshold, S3\n    value: 3.01\n    tolerance: 0.301\n    unit: t(1492)\n  - quantity: FDR threshold, S7\n    value: 2.69\n    tolerance: 0.269\n    unit: t(1492)\n  - quantity: FDR threshold, S8\n    value: 2.94\n    tolerance: 0.294\n    unit: t(1492)\n  - quantity: FDR threshold, S9\n    value: 2.71\n    tolerance: 0.271\n    unit: t(1792)\n  criterion: A GLM over all physical motion runs of a subject, with predictors for the horizontal\n    and vertical motion periods (10 s each within the 40 s blocks; flicker baseline implicit)\n    convolved with the BrainVoyager default two-gamma HRF, on the preprocessed data (SI,\n    Pre-processing steps). The reported degrees of freedom (1492 for five runs, 1792 for six)\n    are compared with the model's as a check that the design matches. Horizontal cluster are\n    the ROI voxels with t > threshold for horizontal > vertical, vertical cluster those with\n    t > threshold for vertical > horizontal, the threshold set by FDR at q < 0.05. The FDR set\n    is open, (a) the ROI voxels or (b) all voxels of the slab mask; both are run. Reproduced\n    when every subject has a non-empty horizontal and vertical cluster and the thresholds are\n    within tolerance under one reading.\n- id: fig1b-group-modulation\n  statement: Averaged across subjects, a reported switch to horizontal motion raised the signal in\n    horizontal clusters and lowered it in vertical clusters, and a switch to vertical motion did\n    the reverse.\n  source: Figure 1B, Top; Results, paragraph 3\n  quote: When subjects indicated a perceptual switch from vertical to horizontal motion, the\n    response increased in horizontal clusters and decreased in the vertical ones. Conversely, when\n    subjects reported a switch from horizontal to vertical motion, signal increased in the vertical\n    clusters and decreased in the horizontal ones\n  depends_on:\n  - physical-clusters\n  criterion: Event-related averages as in Materials and Methods, Functional Data and Statistical\n    Analyses. Each voxel's time series in percent signal change against its run mean; the\n    cluster mean taken per volume; for each perceptual period the six volumes from the switch\n    (0 to 10 s, TR 2 s); averaged per subject over horizontal and over vertical periods, and\n    across subjects with the inverse-variance weighted mean of equation 1. Which volume is\n    time 0 is open, (a) the volume during which the press falls or (b) the first volume after\n    it; which periods count is open, (a) only periods that follow a switch from the other axis,\n    as SI, Event-related signal modulations, says, or (b) also the first period of each 40 s\n    block. The trough-to-peak measure of SI (maximum of volumes 5 and 6 minus minimum of volumes\n    1 and 2 where a rise is expected, minimum of 5 and 6 minus maximum of 1 and 2 where a fall\n    is expected) is applied to the four weighted averages. Reproduced when, under one reading,\n    the horizontal cluster rises for horizontal and falls for vertical percepts and the vertical\n    cluster rises for vertical and falls for horizontal percepts.\n- id: fig2a-horizontal-clusters-permutation\n  statement: During ambiguous motion, amplitude modulations reflected the perceived motion axis\n    in four of five horizontal clusters (all but S8), by 1,000-fold permutation testing of the\n    horizontal > vertical contrast.\n  source: Results, paragraph 3; Figure 2A; SI Fig. S4\n  quote: Our permutation testing revealed that in four out of five horizontal clusters\n  statistics:\n  - about: S1 horizontal cluster\n    test: 1,000-fold permutation test of GLM t, horizontal > vertical\n    statistic: t = 3.86\n    p: 0.036\n  - about: S3 horizontal cluster\n    test: 1,000-fold permutation test of GLM t, horizontal > vertical\n    statistic: t = 9.90\n    p: 0.001\n    p_relation: \"<\"\n  - about: S7 horizontal cluster\n    test: 1,000-fold permutation test of GLM t, horizontal > vertical\n    statistic: t = 4.21\n    p: 0.022\n  - about: S8 horizontal cluster\n    test: 1,000-fold permutation test of GLM t, horizontal > vertical\n    statistic: t = 1.63\n    p: 0.444\n  - about: S9 horizontal cluster\n    test: 1,000-fold permutation test of GLM t, horizontal > vertical\n    statistic: t = 2.73\n    p: 0.042\n  depends_on:\n  - physical-clusters\n  expected:\n  - quantity: empirical t, S1\n    value: 3.86\n    tolerance: 0.386\n  - quantity: empirical t, S3\n    value: 9.90\n    tolerance: 0.99\n  - quantity: empirical t, S7\n    value: 4.21\n    tolerance: 0.421\n  - quantity: empirical t, S8\n    value: 1.63\n    tolerance: 0.163\n  - quantity: empirical t, S9\n    value: 2.73\n    tolerance: 0.273\n  criterion: As in Materials and Methods, Functional Data and Statistical Analyses. A GLM of the\n    ambiguous motion runs with predictors for horizontal and vertical perceptual periods (from\n    the button presses, two-gamma HRF), the t value of horizontal > vertical in the horizontal\n    cluster; null distribution from 1,000 permutations of the condition labels; significant\n    when the empirical t exceeds the 97.5th percentile of the null. Open, each run as a\n    reading. Whether the GLM is fit (a) to the cluster-mean time course, as SI, Control\n    experiment II, states for the analogous test, or (b) voxelwise with t averaged over the\n    cluster. What is permuted, (a) the horizontal or vertical label of each perceptual period,\n    keeping its timing, or (b) the labels of individual volumes. Serial correlation, (a) none\n    or (b) AR(2). The reported P is read as twice the fraction of permuted t at or above the\n    empirical t (two-sided, as the Methods say the 97.5th percentile rule amounts to). Reproduced\n    when, under one reading, four of five horizontal clusters are significant, S8 being the one\n    that is not; partially reproduced when three or four are significant with another subject\n    failing. The t values are compared with the expected values and reported.\n- id: fig2a-vertical-clusters-permutation\n  statement: During ambiguous motion, amplitude modulations reflected the perceived motion axis\n    in four of five vertical clusters (all but S1, P = 0.054), by 1,000-fold permutation testing\n    of the vertical > horizontal contrast.\n  source: Results, paragraph 3; Figure 2A; SI Fig. S4\n  quote: in four out of five vertical clusters\n  statistics:\n  - about: S1 vertical cluster\n    test: 1,000-fold permutation test of GLM t, vertical > horizontal\n    statistic: t = 3.59\n    p: 0.054\n  - about: S3 vertical cluster\n    test: 1,000-fold permutation test of GLM t, vertical > horizontal\n    statistic: t = 3.15\n    p: 0.046\n  - about: S7 vertical cluster\n    test: 1,000-fold permutation test of GLM t, vertical > horizontal\n    statistic: t = 4.20\n    p: 0.018\n  - about: S8 vertical cluster\n    test: 1,000-fold permutation test of GLM t, vertical > horizontal\n    statistic: t = 7.09\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9 vertical cluster\n    test: 1,000-fold permutation test of GLM t, vertical > horizontal\n    statistic: t = 6.09\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - physical-clusters\n  expected:\n  - quantity: empirical t, S1\n    value: 3.59\n    tolerance: 0.359\n  - quantity: empirical t, S3\n    value: 3.15\n    tolerance: 0.315\n  - quantity: empirical t, S7\n    value: 4.20\n    tolerance: 0.42\n  - quantity: empirical t, S8\n    value: 7.09\n    tolerance: 0.709\n  - quantity: empirical t, S9\n    value: 6.09\n    tolerance: 0.609\n  criterion: As for fig2a-horizontal-clusters-permutation, with the contrast vertical >\n    horizontal in the vertical cluster, under the same readings. Reproduced when, under one\n    reading, four of five vertical clusters are significant, S1 being the one that is not;\n    partially reproduced when three or four are significant with another subject failing. S1's\n    reported P of 0.054 lies near the threshold, so its result under each reading is reported.\n- id: figs5-robust-voxel-number\n  statement: The modulation of cluster amplitude with the perceived axis during ambiguous motion\n    was robust in 7 of 10 clusters when the number of voxels in each cluster was varied (100,\n    200, 300, 400, 500 and 1,000).\n  source: Results, paragraph 3; SI Fig. S5\n  quote: This finding was robust in 7 out of 10 clusters also when we varied the number of voxels\n    included in the horizontal and vertical clusters\n  depends_on:\n  - fig2a-horizontal-clusters-permutation\n  - fig2a-vertical-clusters-permutation\n  expected:\n  - quantity: clusters with a robust effect\n    value: 7\n    tolerance: 0\n    unit: of 10 clusters\n  criterion: The permutation test of fig2a-horizontal-clusters-permutation, rerun with clusters\n    of 100, 200, 300, 400, 500 and 1,000 voxels (Materials and Methods). How the voxels are\n    chosen is not stated for this analysis; the paper's analogous step (SI, Control experiment\n    II) takes the voxels with the largest absolute t for horizontal > vertical, so the first\n    reading takes the N voxels with the largest t for horizontal > vertical (horizontal cluster)\n    and for vertical > horizontal (vertical cluster) from the physical motion GLM; the\n    variant takes them from the FDR-significant voxels only, capped at their number. What counts\n    as robust is open, (a) significant at all six sizes or (b) significant at a majority (four\n    or more) of the six. Reproduced when, under one pairing of readings, 7 of 10 clusters are\n    robust; partially reproduced for 6 or 8. Fig. S5 is shown only as a figure, so which\n    clusters are robust is not compared.\n- id: fig2b-physical-similar-pattern\n  statement: During physical motion, with clusters assigned by leave-one-run-out\n    cross-validation, the horizontal and vertical clusters showed the same qualitative pattern\n    as during ambiguous motion.\n  source: Results, paragraph 4; Figure 2B\n  quote: Comparison of responses during the two experiments revealed a similar qualitative pattern\n  depends_on:\n  - physical-clusters\n  criterion: As in Materials and Methods and SI, Event-related signal modulations. For each\n    left-out physical motion run, clusters formed from a GLM of the other runs (as in\n    physical-clusters), and event-related averages of the left-out run's periods taken as in\n    fig1b-group-modulation, then averaged across folds. Periods are open, (a) from the button\n    presses, as the SI says, or (b) from the times the stimulus axis changed, 10 s apart.\n    Reproduced when, under one reading, in every subject the trough-to-peak change has the\n    expected sign in all four cluster and percept combinations (rise for the preferred axis,\n    fall for the other).\n- id: tables2-ambiguous-modulation\n  statement: During ambiguous motion, the mean trough-to-peak signal change after a switch was\n    positive for each cluster's preferred percept and negative for the other percept in every\n    subject, except the S3 vertical cluster during horizontal percepts (+0.11).\n  source: SI Table S2, Ambiguous Motion columns\n  inferred: The numbers are in Table S2; no sentence of the text states them one by one. The\n    legend defines them (\"Mean trough-to-peak differences ± standard error of the mean\").\n  depends_on:\n  - physical-clusters\n  expected:\n  - quantity: S1 H cluster, H percept\n    value: 1.07\n    tolerance: 0.17\n    unit: percent signal change\n  - quantity: S1 H cluster, V percept\n    value: -0.42\n    tolerance: 0.26\n    unit: percent signal change\n  - quantity: S1 V cluster, H percept\n    value: -0.15\n    tolerance: 0.17\n    unit: percent signal change\n  - quantity: S1 V cluster, V percept\n    value: 0.68\n    tolerance: 0.22\n    unit: percent signal change\n  - quantity: S3 H cluster, H percept\n    value: 1.27\n    tolerance: 0.16\n    unit: percent signal change\n  - quantity: S3 H cluster, V percept\n    value: -0.89\n    tolerance: 0.15\n    unit: percent signal change\n  - quantity: S3 V cluster, H percept\n    value: 0.11\n    tolerance: 0.15\n    unit: percent signal change\n  - quantity: S3 V cluster, V percept\n    value: 0.30\n    tolerance: 0.13\n    unit: percent signal change\n  - quantity: S7 H cluster, H percept\n    value: 0.89\n    tolerance: 0.16\n    unit: percent signal change\n  - quantity: S7 H cluster, V percept\n    value: -0.65\n    tolerance: 0.19\n    unit: percent signal change\n  - quantity: S7 V cluster, H percept\n    value: -0.37\n    tolerance: 0.15\n    unit: percent signal change\n  - quantity: S7 V cluster, V percept\n    value: 0.46\n    tolerance: 0.18\n    unit: percent signal change\n  - quantity: S8 H cluster, H percept\n    value: 0.77\n    tolerance: 0.17\n    unit: percent signal change\n  - quantity: S8 H cluster, V percept\n    value: -0.43\n    tolerance: 0.18\n    unit: percent signal change\n  - quantity: S8 V cluster, H percept\n    value: -0.12\n    tolerance: 0.14\n    unit: percent signal change\n  - quantity: S8 V cluster, V percept\n    value: 0.29\n    tolerance: 0.20\n    unit: percent signal change\n  - quantity: S9 H cluster, H percept\n    value: 0.24\n    tolerance: 0.13\n    unit: percent signal change\n  - quantity: S9 H cluster, V percept\n    value: -0.75\n    tolerance: 0.16\n    unit: percent signal change\n  - quantity: S9 V cluster, H percept\n    value: -0.53\n    tolerance: 0.14\n    unit: percent signal change\n  - quantity: S9 V cluster, V percept\n    value: 0.79\n    tolerance: 0.16\n    unit: percent signal change\n  criterion: Tolerances are the standard errors Table S2 gives. As in SI, Event-related signal\n    modulations. For each perceptual period, the cluster-mean percent signal change over the six\n    volumes after the reported switch; where a rise is expected (the cluster's preferred\n    percept) the maximum of volumes 5 and 6 minus the minimum of volumes 1 and 2, where a fall\n    is expected the minimum of 5 and 6 minus the maximum of 1 and 2; mean and standard error\n    over periods. The time-0 volume and the periods counted are open as in\n    fig1b-group-modulation, and the unit of the mean is open, (a) per period, mean and standard\n    error over periods, or (b) the measure on the event-related average with the standard error\n    from the across-period spread; all are run. Reproduced when, under one reading, at least 16\n    of the 20 values are within tolerance and every sign matches the table; partially reproduced\n    when every sign matches but fewer values are within tolerance.\n- id: tables2-physical-modulation\n  statement: During physical motion, the mean trough-to-peak change was positive for each\n    cluster's preferred axis and negative for the other axis in every subject and cluster.\n  source: SI Table S2, Physical Motion columns\n  inferred: The numbers are in Table S2; no sentence of the text states them one by one.\n  depends_on:\n  - physical-clusters\n  expected:\n  - quantity: S1 H cluster, H percept\n    value: 1.92\n    tolerance: 0.20\n    unit: percent signal change\n  - quantity: S1 H cluster, V percept\n    value: -1.23\n    tolerance: 0.21\n    unit: percent signal change\n  - quantity: S1 V cluster, H percept\n    value: -0.50\n    tolerance: 0.25\n    unit: percent signal change\n  - quantity: S1 V cluster, V percept\n    value: 1.73\n    tolerance: 0.16\n    unit: percent signal change\n  - quantity: S3 H cluster, H percept\n    value: 1.85\n    tolerance: 0.18\n    unit: percent signal change\n  - quantity: S3 H cluster, V percept\n    value: -1.08\n    tolerance: 0.16\n    unit: percent signal change\n  - quantity: S3 V cluster, H percept\n    value: -0.96\n    tolerance: 0.26\n    unit: percent signal change\n  - quantity: S3 V cluster, V percept\n    value: 1.51\n    tolerance: 0.21\n    unit: percent signal change\n  - quantity: S7 H cluster, H percept\n    value: 2.09\n    tolerance: 0.12\n    unit: percent signal change\n  - quantity: S7 H cluster, V percept\n    value: -1.23\n    tolerance: 0.15\n    unit: percent signal change\n  - quantity: S7 V cluster, H percept\n    value: -1.13\n    tolerance: 0.19\n    unit: percent signal change\n  - quantity: S7 V cluster, V percept\n    value: 1.91\n    tolerance: 0.20\n    unit: percent signal change\n  - quantity: S8 H cluster, H percept\n    value: 1.82\n    tolerance: 0.12\n    unit: percent signal change\n  - quantity: S8 H cluster, V percept\n    value: -0.97\n    tolerance: 0.12\n    unit: percent signal change\n  - quantity: S8 V cluster, H percept\n    value: -0.79\n    tolerance: 0.15\n    unit: percent signal change\n  - quantity: S8 V cluster, V percept\n    value: 1.42\n    tolerance: 0.13\n    unit: percent signal change\n  - quantity: S9 H cluster, H percept\n    value: 2.11\n    tolerance: 0.13\n    unit: percent signal change\n  - quantity: S9 H cluster, V percept\n    value: -0.98\n    tolerance: 0.13\n    unit: percent signal change\n  - quantity: S9 V cluster, H percept\n    value: -0.66\n    tolerance: 0.15\n    unit: percent signal change\n  - quantity: S9 V cluster, V percept\n    value: 2.14\n    tolerance: 0.12\n    unit: percent signal change\n  criterion: Tolerances are the standard errors Table S2 gives. The measure of\n    tables2-ambiguous-modulation, applied to the physical motion runs with clusters from\n    leave-one-run-out cross-validation (SI, Event-related signal modulations), under the\n    readings named there and in fig2b-physical-similar-pattern for the periods. Reproduced when,\n    under one reading, at least 16 of the 20 values are within tolerance and every sign matches;\n    partially reproduced when every sign matches but fewer values are within tolerance.\n- id: physical-larger-than-ambiguous\n  statement: Amplitude modulations were larger for physical than for ambiguous motion.\n  source: Results, paragraph 4; SI Table S2; SI Discussion, paragraph 1\n  quote: Quantitatively, the amplitude modulations were larger for physical than for ambiguous\n    motion\n  depends_on:\n  - tables2-ambiguous-modulation\n  - tables2-physical-modulation\n  criterion: The paper reports no test; Table S2 has the absolute physical value larger than the\n    ambiguous one in all 20 subject, cluster and percept cells. With the values of the two\n    Table S2 claims, under the reading each matched with, reproduced when the absolute physical\n    modulation exceeds the absolute ambiguous modulation in at least 16 of 20 cells and in the\n    mean over the four cells of every subject; partially reproduced when it holds in the mean of\n    at least three subjects. The threshold of 16 is fixed here, as the paper gives no criterion.\n- id: fig3b-preference-consistency\n  statement: Voxel preferences (t for horizontal > vertical) during physical and ambiguous motion\n    were positively and significantly correlated across localizer-selected voxels in every\n    subject (r = 0.21 to 0.27, P < 0.001).\n  source: Results, paragraph 6; Figure 3B\n  quote: To assess the consistency in preference we computed correlations between preferences\n    during the two experiments and found significant, positive correlations\n  statistics:\n  - about: S1\n    test: Pearson correlation, two-sided\n    statistic: r = 0.25\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3\n    test: Pearson correlation, two-sided\n    statistic: r = 0.27\n    p: 0.001\n    p_relation: \"<\"\n  - about: S7\n    test: Pearson correlation, two-sided\n    statistic: r = 0.27\n    p: 0.001\n    p_relation: \"<\"\n  - about: S8\n    test: Pearson correlation, two-sided\n    statistic: r = 0.21\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9\n    test: Pearson correlation, two-sided\n    statistic: r = 0.22\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - hmt-localizer-bilateral\n  expected:\n  - quantity: r, S1\n    value: 0.25\n    tolerance: 0.025\n  - quantity: r, S3\n    value: 0.27\n    tolerance: 0.027\n  - quantity: r, S7\n    value: 0.27\n    tolerance: 0.027\n  - quantity: r, S8\n    value: 0.21\n    tolerance: 0.021\n  - quantity: r, S9\n    value: 0.22\n    tolerance: 0.022\n  criterion: As in Materials and Methods, third paragraph. For each selected voxel a GLM with\n    predictors for horizontal and vertical motion, the t of horizontal > vertical, separately for\n    the ambiguous (periods from button presses) and physical runs; Pearson's r across voxels,\n    two-sided test at 0.05; 20,000 bootstrap resamples of voxels for the 2.5th and 97.5th\n    percentiles. The voxel set is open, (a) the hMT+ ROI of hmt-localizer-bilateral, which the\n    legend calls voxels \"selected based on independent data from the hMT+ localizer\", or (b) all\n    voxels responding to the central aperture at q(FDR) < 0.05 without the anatomical and grey\n    matter restriction; both are run. Fig. 3B plots the median of the bootstrap distribution\n    while the text gives r; both are reported. The tolerance is 10% of r, as the paper's\n    intervals are only drawn. Reproduced when, under one reading, r is positive with p < 0.05 in\n    every subject and within tolerance in at least four; partially reproduced when positive and\n    significant in every subject but within tolerance in fewer.\n- id: figs6-consistency-voxel-number\n  statement: The consistency between physical and ambiguous preferences often stayed stable when\n    the number of voxels in the ROI was varied over a larger range (100 to 1,000 voxels).\n  source: Results, paragraph 6; SI Fig. S6\n  quote: This consistency often stayed stable even when we varied the number of voxels included in\n    our region of interest (ROI) over a larger range\n  depends_on:\n  - fig3b-preference-consistency\n  criterion: The correlation and bootstrap of fig3b-preference-consistency, rerun on 100, 200,\n    300, 400, 500 and 1,000 voxels (Materials and Methods). How the voxels are chosen is not\n    stated; readings are (a) the N voxels with the largest localizer t for the central\n    aperture, (b) the N voxels with the largest absolute t for horizontal > vertical in the\n    physical motion GLM, by analogy with SI, Control experiment II. \"Often stayed stable\" is read\n    as the 2.5th bootstrap percentile above zero at the majority of the 30 subject and size\n    combinations. Reproduced when this holds under one reading; the full table is reported.\n- id: figs7a-axis-tuning-control1\n  statement: In control experiment I (S1 and S3), horizontal clusters responded most to\n    horizontal, less to diagonal and least to vertical motion, and vertical clusters the\n    reverse, with rank correlations to the ideal tuning of tau = 0.91 (P < 0.001) in each.\n  source: SI Results, Control experiment I; SI Fig. S7A\n  quote: The permutation testing showed significant correlation for ranks in the horizontal cluster\n    and an idealized horizontally tuned cluster (S1\n  statistics:\n  - about: S1 horizontal cluster\n    test: Kendall tau-b against idealized ranks, 1000-fold permutation\n    statistic: tau = 0.91\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3 horizontal cluster\n    test: Kendall tau-b against idealized ranks, 1000-fold permutation\n    statistic: tau = 0.91\n    p: 0.001\n    p_relation: \"<\"\n  - about: S1 vertical cluster\n    test: Kendall tau-b against idealized ranks, 1000-fold permutation\n    statistic: tau = 0.91\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3 vertical cluster\n    test: Kendall tau-b against idealized ranks, 1000-fold permutation\n    statistic: tau = 0.91\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - physical-clusters\n  expected:\n  - quantity: Kendall tau-b, each of the four clusters\n    value: 0.91\n    tolerance: 0.091\n  criterion: As in SI, Control experiment I. A GLM with four motion-axis predictors, four\n    contrasts (each axis against baseline) giving four t per voxel, t demeaned per voxel (the\n    reading of \"demeaned\" taken; demeaning across voxels per axis is the variant), averaged per\n    axis and cluster; responses ranked high to low and compared by Kendall tau-b with the\n    idealized ranks [1, 2.5, 3, 2.5] (horizontal) or [3, 2.5, 1, 2.5] (vertical), axes ordered\n    0, 45, 90, 135 degrees; 1000 permutations of condition labels, significant above the 97.5th\n    percentile, ties by scipy percentileofscore kind 'weak'. Clusters are those of\n    physical-clusters. Reproduced when all four clusters have tau within tolerance and are\n    significant.\n- id: figs7b-axis-tuning-control2\n  statement: In control experiment II (S1, S3, S9), with retinotopically identical horizontal and\n    vertical dot motion, horizontal clusters had larger t for horizontal than vertical motion\n    and vertical clusters the reverse, all significant by permutation.\n  source: SI Results, Control experiment II; SI Fig. S7B\n  quote: The permutation testing showed significant differences between average t-values for the\n    horizontal and vertical motion condition in both the horizontal\n  statistics:\n  - about: S1 horizontal cluster\n    test: 1000-fold permutation of the t difference\n    statistic: Δt = 0.43\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3 horizontal cluster\n    test: 1000-fold permutation of the t difference\n    statistic: Δt = 0.25\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9 horizontal cluster\n    test: 1000-fold permutation of the t difference\n    statistic: Δt = 0.27\n    p: 0.001\n    p_relation: \"<\"\n  - about: S1 vertical cluster\n    test: 1000-fold permutation of the t difference\n    statistic: Δt = -0.65\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3 vertical cluster\n    test: 1000-fold permutation of the t difference\n    statistic: Δt = -1.21\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9 vertical cluster\n    test: 1000-fold permutation of the t difference\n    statistic: Δt = -0.68\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - physical-clusters\n  expected:\n  - quantity: Δt, S1 horizontal\n    value: 0.43\n    tolerance: 0.043\n  - quantity: Δt, S3 horizontal\n    value: 0.25\n    tolerance: 0.025\n  - quantity: Δt, S9 horizontal\n    value: 0.27\n    tolerance: 0.027\n  - quantity: Δt, S1 vertical\n    value: -0.65\n    tolerance: 0.065\n  - quantity: Δt, S3 vertical\n    value: -1.21\n    tolerance: 0.121\n  - quantity: Δt, S9 vertical\n    value: -0.68\n    tolerance: 0.068\n  criterion: As in SI, Control experiment II, first analysis. A GLM with horizontal and vertical\n    dot motion predictors, two contrasts (each against baseline) giving two t per voxel; per\n    cluster the mean horizontal t minus the mean vertical t; 1000 permutations of condition\n    labels, significant beyond the 97.5th percentile (for vertical clusters, the difference\n    taken in the vertical direction). Clusters are those of physical-clusters. Reproduced when\n    all six differences have the expected sign and are significant and at least four are within\n    tolerance; partially reproduced when signs and significance hold but fewer values are within\n    tolerance.\n- id: figs7cd-retinotopically-matched-clusters\n  statement: With clusters selected from retinotopically identical horizontal and vertical motion\n    conditions (control experiment II, 100 voxels), the ambiguous-motion amplitude reflected the\n    perceived axis in three of three horizontal and two of three vertical clusters (S3's\n    vertical cluster showed t = -4.44).\n  source: Results, paragraph 7; SI Materials and Methods, Control experiment II, second\n    analysis; SI Fig. S7C and S7D\n  quote: In three out of three horizontal clusters (S1\n  statistics:\n  - about: S1 horizontal cluster\n    test: 1,000-fold permutation\n    statistic: t = 4.22\n    p: 0.002\n  - about: S3 horizontal cluster\n    test: 1,000-fold permutation\n    statistic: t = 9.35\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9 horizontal cluster\n    test: 1,000-fold permutation\n    statistic: t = 5.26\n    p: 0.001\n    p_relation: \"<\"\n  - about: S1 vertical cluster\n    test: 1,000-fold permutation\n    statistic: t = 3.86\n    p: 0.048\n  - about: S3 vertical cluster\n    test: 1,000-fold permutation\n    statistic: t = -4.44\n    p: 0.018\n  - about: S9 vertical cluster\n    test: 1,000-fold permutation\n    statistic: t = 3.44\n    p: 0.014\n  depends_on:\n  - hmt-localizer-bilateral\n  expected:\n  - quantity: t, S1 horizontal\n    value: 4.22\n    tolerance: 0.422\n  - quantity: t, S3 horizontal\n    value: 9.35\n    tolerance: 0.935\n  - quantity: t, S9 horizontal\n    value: 5.26\n    tolerance: 0.526\n  - quantity: t, S1 vertical\n    value: 3.86\n    tolerance: 0.386\n  - quantity: t, S3 vertical\n    value: -4.44\n    tolerance: 0.444\n  - quantity: t, S9 vertical\n    value: 3.44\n    tolerance: 0.344\n  criterion: As in SI, Control experiment II, second analysis. Within the hMT+ ROI, a GLM of the\n    control experiment II runs; the 100 voxels with the largest absolute t for horizontal >\n    vertical, split by sign into a horizontal and a vertical cluster (the reading the text\n    supports; 100 voxels per cluster is the variant). On the cluster-mean ambiguous-motion time\n    course, t for horizontal > vertical (horizontal cluster) or vertical > horizontal (vertical\n    cluster), with 1,000 permutations as in fig2a-horizontal-clusters-permutation and its\n    readings. The S3 vertical cluster's negative t with P = 0.018 is counted by the paper as not\n    reflecting the percept; the reproduction counts it the same way when its t is negative.\n    Reproduced when, under one reading, all three horizontal clusters and the S1 and S9 vertical\n    clusters are significant with positive t, and S3's vertical t is negative; the robustness\n    over 25, 50, 75, 100, 250 and 500 voxels (Fig. S7D) is reported.\n- id: figs8-prf-no-coverage-difference\n  statement: Horizontal and vertical clusters did not differ in how much their pRFs overlapped the\n    horizontal against the vertical motion trajectory (S3 and S7).\n  source: Results, paragraph 7; SI Results, Control experiment III; SI Fig. S8\n  quote: we estimated the visual field coverage for both horizontal and vertical clusters and did\n    not find a difference in their coverage of the horizontal and vertical motion trajectory\n  statistics:\n  - about: S3, horizontal against vertical cluster, R2 > 0.05\n    test: independent samples t-test\n    statistic: t(205) = 0.066\n    p: 0.948\n  - about: S7, horizontal against vertical cluster, R2 > 0.05\n    test: independent samples t-test\n    statistic: t(729) = 1.26\n    p: 0.209\n  - about: S3, all voxels\n    test: independent samples t-test\n    statistic: t(549) = -1.56\n    p: 0.119\n  - about: S7, all voxels\n    test: independent samples t-test\n    statistic: t(1213) = 1.40\n    p: 0.163\n  depends_on:\n  - physical-clusters\n  criterion: A claim of absence, judged on the paper's test (SI, Control experiment III). pRFs\n    fitted as isotropic 2D Gaussians convolved with a canonical double-gamma HRF on a grid of 48\n    eccentricities (0 to 12 degrees), 24 polar angles and 40 sizes (0 to 22 degrees), with\n    leave-one-run-out cross-validation, as in pyprf_feature; for each voxel the overlap of its\n    peak-normalised Gaussian with binary images of the horizontal and the vertical trajectory;\n    the per-voxel difference of the two overlaps compared between horizontal and vertical\n    clusters by an independent samples t-test at 0.05, with voxels of R2 below 0.05 excluded,\n    and with all voxels as the variant. The trajectory images need the subject's quartet\n    geometry (Table S4, horizontal 3 degrees). Reproduced when the test is not significant in\n    either subject; not reproduced when it is. The difference and t are reported either way.\n- id: figs8-vertical-trajectory-bias\n  statement: All four clusters (S3 and S7) had pRFs overlapping the vertical trajectory more than\n    the horizontal one, significantly in each cluster.\n  source: SI Results, Control experiment III; SI Fig. S8B\n  quote: We found that clusters had more coverage of the vertical than the horizontal trajectory\n  statistics:\n  - about: S3 horizontal cluster\n    test: paired samples t-test\n    statistic: t(165) = -4.21\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3 vertical cluster\n    test: paired samples t-test\n    statistic: t(40) = -6.35\n    p: 0.001\n    p_relation: \"<\"\n  - about: S7 horizontal cluster\n    test: paired samples t-test\n    statistic: t(522) = -22.15\n    p: 0.001\n    p_relation: \"<\"\n  - about: S7 vertical cluster\n    test: paired samples t-test\n    statistic: t(207) = -9.40\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - figs8-prf-no-coverage-difference\n  criterion: The overlaps of figs8-prf-no-coverage-difference (R2 > 0.05), compared within each\n    cluster by a paired samples t-test (horizontal minus vertical overlap). Reproduced when all\n    four clusters have more vertical overlap at p < 0.05; partially reproduced for two or three.\n    The degrees of freedom are reported against the paper's as a check of the voxel counts.\n- id: fig4d-columnarity-physical\n  statement: Physical motion preferences at corresponding deep and superficial grid points were\n    more correlated than preferences at deep grid points about 2 mm apart along the cortex, in\n    every subject (Meng's z = 3.80 to 18.11, P < 0.001).\n  source: Results, paragraph 8; Figure 4C and 4D; SI Fig. S9\n  quote: we found that physical motion preferences at corresponding points along the cortical\n    depth were more correlated to each other than preferences at grid points separated by a\n    similar distance along the cortical plane\n  statistics:\n  - about: S1\n    test: Meng's z-test, two-sided\n    statistic: z = 12.76\n    p: 0.001\n    p_relation: \"<\"\n  - about: S3\n    test: Meng's z-test, two-sided\n    statistic: z = 11.54\n    p: 0.001\n    p_relation: \"<\"\n  - about: S7\n    test: Meng's z-test, two-sided\n    statistic: z = 18.11\n    p: 0.001\n    p_relation: \"<\"\n  - about: S8\n    test: Meng's z-test, two-sided\n    statistic: z = 3.80\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9\n    test: Meng's z-test, two-sided\n    statistic: z = 8.33\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - hmt-localizer-bilateral\n  expected:\n  - quantity: z, S1\n    value: 12.76\n    tolerance: 1.276\n  - quantity: z, S3\n    value: 11.54\n    tolerance: 1.154\n  - quantity: z, S7\n    value: 18.11\n    tolerance: 1.811\n  - quantity: z, S8\n    value: 3.80\n    tolerance: 0.38\n  - quantity: z, S9\n    value: 8.33\n    tolerance: 0.833\n  criterion: As in Materials and Methods, last paragraph. The t of horizontal > vertical from a\n    GLM of all physical motion runs, sampled on regular grids at relative depths 0.9 (deep) and\n    0.1 (superficial) built from the cortical thickness map over the hMT+ ROI (BrainVoyager grid\n    sampling); profiles with thickness above 1.6 mm only; r1 the Pearson correlation of deep\n    against corresponding superficial points, r2 that of each deep point against a randomly\n    chosen deep point about 2.0 mm away on average; r1 and r2 compared by Meng's z-test for\n    correlated correlations (the third correlation, superficial against the random deep point,\n    taken from the same points), two-sided at 0.05. Open, each run. The grid spacing, (a)\n    BrainVoyager's default or (b) the functional voxel size, 0.8 mm. How the random partner is\n    drawn, (a) uniformly among deep points within a distance band centred on 2.0 mm, (b) the\n    nearest-neighbour pairing that gives a 2.0 mm mean. Hemispheres, (a) pooled per subject,\n    which gives one z per subject as Fig. 4D shows, or (b) per hemisphere, as Fig. S9 plots, as a\n    variant. The random draw uses a fixed seed and is repeated to show its spread. Reproduced\n    when, under one reading, z is positive with p < 0.05 in every subject; z values are\n    compared with tolerance and reported.\n- id: figs10-directional-autocorrelation\n  statement: Spatial autocorrelation (Moran's I) of physical motion preferences was higher in the\n    cortical depth direction than along the cortical plane, across subjects and most distances\n    from 1 to 4 mm, except at small distances in S9.\n  source: Results, paragraph 8; SI Results, Directional spatial autocorrelation; SI Fig. S10\n  quote: Spatial autocorrelation is consistently higher in the cortical depth than in the\n    cortical plane direction, across participants and across a wide range of cortical distances\n    (with the exception of small distances for participant S9)\n  depends_on:\n  - fig4d-columnarity-physical\n  criterion: As in SI, Calculation of directional spatial autocorrelation. Moran's I of the\n    physical motion preference over the grid points of fig4d-columnarity-physical, in distance\n    bins from 1 to 4 mm of width 0.6 mm (five bins), with binary weights inside the bin;\n    depth-direction I using only pairs in the same grid column, plane-direction I only pairs on\n    the same depth level. Which depth levels form the grid is open, (a) the two levels of\n    fig4d-columnarity-physical or (b) several levels between 0.1 and 0.9, as the SI's spacing of\n    0.4 to 0.8 of thickness suggests; both are run. Reproduced when, under one reading, depth I\n    exceeds plane I in at least four of five bins in at least four of five subjects; partially\n    reproduced in three subjects.\n- id: ambiguous-columnarity-weaker\n  statement: Ambiguous motion preferences showed smaller and less consistent differences between\n    within-column and across-column correlations than physical motion preferences (positive and\n    significant in S3, S7 and S8, negative in S1, not significant in S9).\n  source: Results, paragraph 8\n  quote: Preferences during ambiguous motion showed smaller and less consistent correlation\n    differences\n  statistics:\n  - about: S1\n    test: Meng's z-test, two-sided\n    statistic: z = -3.26\n    p: 0.001\n  - about: S3\n    test: Meng's z-test, two-sided\n    statistic: z = 6.09\n    p: 0.001\n    p_relation: \"<\"\n  - about: S7\n    test: Meng's z-test, two-sided\n    statistic: z = 3.08\n    p: 0.002\n  - about: S8\n    test: Meng's z-test, two-sided\n    statistic: z = 7.73\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9\n    test: Meng's z-test, two-sided\n    statistic: z = -0.21\n    p: 0.837\n  depends_on:\n  - fig4d-columnarity-physical\n  expected:\n  - quantity: z, S1\n    value: -3.26\n    tolerance: 0.326\n  - quantity: z, S3\n    value: 6.09\n    tolerance: 0.609\n  - quantity: z, S7\n    value: 3.08\n    tolerance: 0.308\n  - quantity: z, S8\n    value: 7.73\n    tolerance: 0.773\n  - quantity: z, S9\n    value: -0.21\n    tolerance: 0.021\n  criterion: The test of fig4d-columnarity-physical, under the same readings, on the t of\n    horizontal > vertical from a GLM of the ambiguous motion runs with perceptual periods from\n    the button presses. The tolerance of 10% on S9's z of -0.21 is narrower than any sampling\n    spread, so S9 is judged on its sign and non-significance. Reproduced when, under one reading,\n    the mean z over subjects is below that for physical motion and the subjects do not all show a\n    positive significant z (at least one negative or not significant); the z values are compared\n    with tolerance and reported.\n- id: behaviour-perceptual-periods\n  statement: All subjects switched regularly between horizontal and vertical percepts; mean\n    perceptual periods ranged from 7.2 to 13.3 s, horizontal and vertical periods averaged 10.8 s\n    (SD 1.9 and 2.4 s across subjects), and there was no bias toward one axis consistent across\n    subjects.\n  source: SI Results, Behavioral results; SI Fig. S13\n  quote: Across all participants, mean perceptual periods ranged from 7.2s to 13.3s. The average\n    length of horizontal and vertical perceptual periods was 10.8s ± 1.9s and 10.8s ± 2.4s\n  expected:\n  - quantity: range of subject mean perceptual periods, lower bound\n    value: 7.2\n    tolerance: 0.72\n    unit: s\n  - quantity: range of subject mean perceptual periods, upper bound\n    value: 13.3\n    tolerance: 1.33\n    unit: s\n  - quantity: mean horizontal period across subjects\n    value: 10.8\n    tolerance: 1.9\n    unit: s\n  - quantity: mean vertical period across subjects\n    value: 10.8\n    tolerance: 2.4\n    unit: s\n  criterion: As in SI, Behavioral data analysis. Periods are the intervals between successive\n    button presses reporting different axes in the ambiguous motion runs. Open, each run. Whether\n    the last period of each 40 s block, cut off by the flicker baseline, counts, (a) yes or (b)\n    no; whether repeated presses of the same button start a new period, (a) no, merged, or (b)\n    yes. Whether the range is over subjects' means of all periods or over their horizontal and\n    vertical means separately (both are read). The tolerances on the means are the across-subject\n    SDs the paper gives; the range bounds are widened by 10%. Reproduced when, under one reading,\n    all four values are within tolerance.\n- id: behaviour-axis-bias-per-subject\n  statement: Horizontal and vertical period lengths differed in S3 (t(249) = -3.78) and S9\n    (t(336) = 4.80) and not in S1, S7 and S8.\n  source: SI Results, Behavioral results; SI Fig. S13\n  quote: For subjects S3 and S9 we found a statistical difference between the length of horizontal\n    and vertical periods\n  statistics:\n  - about: S3\n    test: independent-samples t-test, two-sided\n    statistic: t(249) = -3.78\n    p: 0.001\n    p_relation: \"<\"\n  - about: S9\n    test: independent-samples t-test, two-sided\n    statistic: t(336) = 4.80\n    p: 0.001\n    p_relation: \"<\"\n  - about: S1\n    test: independent-samples t-test, two-sided\n    statistic: t(252) = -0.41\n    p: 0.685\n  - about: S7\n    test: independent-samples t-test, two-sided\n    statistic: t(223) = -0.07\n    p: 0.947\n  - about: S8\n    test: independent-samples t-test, two-sided\n    statistic: t(179) = 1.14\n    p: 0.255\n  depends_on:\n  - behaviour-perceptual-periods\n  criterion: Per subject, an independent-samples t-test (two-sided, p < 0.05) of horizontal\n    against vertical period lengths (horizontal minus vertical gives the reported signs), under\n    the period readings of behaviour-perceptual-periods. The degrees of freedom are compared with\n    the paper's to pick out the reading that matches its period count. For S3 and S9 reproduced\n    when the test is significant with the reported sign; for S1, S7 and S8 (claims of absence,\n    on the same test) reproduced when it is not significant. The claim is reproduced when all\n    five hold under one reading, partially when three or four do.\n- id: tables3-cortical-thickness\n  statement: Mean cortical thickness of the hMT+ ROIs ranged from 2.56 to 2.97 mm across\n    subjects.\n  source: Materials and Methods, last paragraph; SI Table S3\n  quote: Mean cortical thickness values were between 2.56 and 2.97 mm\n  depends_on:\n  - hmt-localizer-bilateral\n  expected:\n  - quantity: lowest subject mean thickness, both hemispheres\n    value: 2.56\n    tolerance: 0.256\n    unit: mm\n  - quantity: highest subject mean thickness, both hemispheres\n    value: 2.97\n    tolerance: 0.297\n    unit: mm\n  criterion: Cortical thickness over the hMT+ ROI from the segmentation in voxel space (SI,\n    Structural data analysis and segmentation; Registration to functional images), measured as\n    BrainVoyager's thickness map; the paper's segmentation was polished by hand, so an automatic\n    segmentation of the deposited T1w and PDw images is a variant whose outcome rests on that\n    choice. Reproduced when the lowest and highest subject means (both hemispheres) are within\n    tolerance; the per-hemisphere values of Table S3 are reported alongside.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/schneider-2019.yaml paper/10.1073-pnas.1814504116.txt; echo EXIT $?
```

Result: not kept, because it reads the paper's text.

**Agent**

The SI text interleaves line numbers, so quotes crossing a line break need "..." cuts. Fixing the six:

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/schneider-2019.yaml'
s=open(p).read()
rep=[
("""  quote: The permutation testing showed significant correlation for ranks in the horizontal cluster
    and an idealized horizontally tuned cluster (S1""",
"""  quote: The permutation testing showed significant correlation for ranks in the horizontal cluster
    ... and an idealized horizontally tuned cluster"""),
("""  quote: The permutation testing showed significant differences between average t-values for the
    horizontal and vertical motion condition in both the horizontal""",
"""  quote: The permutation testing showed significant ... differences between average t-values for
    the horizontal and vertical motion condition in both the horizontal"""),
("""  quote: We found that clusters had more coverage of the vertical than the horizontal trajectory""",
"""  quote: We found that ... clusters had more coverage of the vertical than the horizontal trajectory"""),
("""  quote: Spatial autocorrelation is consistently higher in the cortical depth than in the
    cortical plane direction, across participants and across a wide range of cortical distances
    (with the exception of small distances for participant S9)""",
"""  quote: Spatial autocorrelation is consistently higher in the ... cortical depth than in the
    cortical plane direction, across participants and across a wide range of cortical distances
    (with the ... exception of small distances for participant S9)"""),
("""  quote: Across all participants, mean perceptual periods ranged from 7.2s to 13.3s. The average
    length of horizontal and vertical perceptual periods was 10.8s ± 1.9s and 10.8s ± 2.4s""",
"""  quote: Across all participants, mean perceptual periods ranged from 7.2s to 13.3s. The average
    length ... of horizontal and vertical perceptual periods was 10.8s ± 1.9s and 10.8s ± 2.4s"""),
("""  quote: For subjects S3 and S9 we found a statistical difference between the length of horizontal
    and vertical periods""",
"""  quote: For subjects ... S3 and S9 we found a statistical difference between the length of
    horizontal and vertical periods"""),
]
for a,b in rep:
    assert a in s, a[:40]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/schneider-2019.yaml paper/10.1073-pnas.1814504116.txt; echo EXIT $?
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='claims/schneider-2019.yaml'
s=open(p).read()
a="""  quote: The permutation testing showed significant correlation for ranks in the horizontal cluster
    ... and an idealized horizontally tuned cluster"""
b="""  quote: The permutation ... testing showed significant correlation for ranks in the horizontal
    cluster and an idealized horizontally tuned cluster"""
assert a in s; s=s.replace(a,b); open(p,'w').write(s)
EOF
python tools/claims_check.py claims/schneider-2019.yaml paper/10.1073-pnas.1814504116.txt; echo EXIT $?; grep -n "—\|rather" claims/schneider-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -nE "^\s{4,}[^-#].*: " claims/schneider-2019.yaml | grep -vE "^\S+\s+(test|statistic|about|p|p_relation|value|tolerance|unit|quantity):" | head; grep -nE "^\s+(statement|criterion|source|quote|inferred): .*: " claims/schneider-2019.yaml; git status --short
```

```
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
?? claims/schneider-2019.yaml
?? scripts
```

**Agent**

I wrote `claims/schneider-2019.yaml`, and the quote checker passes: 23 claims, 0 problems. Nothing is committed.

**Text read**
- The version of record from Europe PMC (PMC6421420, open access JATS): main text, figure legends and Materials and Methods.
- The SI Appendix (`pnas.1814504116.sapp.pdf`, 28 pages): SI Methods, SI Results, SI Discussion, the legends of Figs. S1 to S13, and Tables S1 to S4 as text.
- The SI text has line numbers mixed into it, so quotes that cross a line break are cut with "...".
- Code read: `github.com/MSchnei/motion_quartet_scripts` at commit 68aa2c4. It holds only the PsychoPy stimulus scripts and the preprocessing scripts (BrainVoyager, SPM12, FSL). There is no code for the statistics. For settings the Methods leave out, I used the software defaults, on the strength of the SI's sentence "Where not specified otherwise, default settings were used".

**Counts**
- 23 claims: 21 have quotes, and the two Table S2 claims use `inferred` because no sentence states those numbers.
- 54 statistical values are recorded.
- 21 claims have expected values, mostly with 10% tolerance. Table S2 values use the paper's standard errors as tolerance, and the behavioural means use the across-subject SDs.
- All 23 claims have a criterion.
- Coverage: the hMT+ localizer and the ROI, the physical-motion clusters, the group and per-subject modulation with the perceived axis (permutation tests, the voxel-number robustness, both halves of Table S2), physical against ambiguous motion, the voxel preference correlations (Fig. 3B and S6), control experiments I to III, columnarity (Meng's z, Moran's I, and the weaker effect for ambiguous motion), behaviour, and cortical thickness.

**Details the paper leaves open, with the readings named**
- **FDR set:** ROI voxels, or all voxels in the slab or the brain.
- **Serial correlation in the experiment GLMs:** none (the default), or AR(2). The SI names AR(2) only for the localizer.
- **Permutation test:**
  - What is permuted: the label of each perceptual period, or the label of each volume.
  - P is read as two-sided, twice the share of permuted t at or above the empirical t.
- **GLM for the cluster test:** fit to the cluster-mean time course (as control II states), or voxelwise with t averaged over the cluster.
- **Event-related windows:**
  - Time 0: the volume during which the button press falls, or the next volume.
  - Periods counted: only those after a switch from the other axis, or also the first period of each block.
  - For physical motion: periods from the button presses, or from the times the stimulus axis changed.
  - Table S2 means: taken per period, or from the event-related average.
- **Voxel-number analyses (Figs. S5 and S6):**
  - How the top N voxels are chosen: largest physical-motion t (as control II does), or largest localizer t.
  - "Robust": significant at all six sizes, or at a majority of them.
- **Voxel set for Fig. 3B:** the hMT+ ROI, or every voxel passing the localizer threshold.
- **Columnarity:**
  - Grid spacing: BrainVoyager's default, or 0.8 mm.
  - How the random partner point about 2 mm away is drawn: two schemes are named.
  - Hemispheres pooled per subject, with per-hemisphere results as a variant.
  - Depth levels for Moran's I: only the two levels used for Meng's z, or several levels between them.
- **Control I:** which way t is demeaned (per voxel, or across voxels per axis).
- **Behaviour:** whether a period cut off by the baseline counts, whether repeated presses of the same button start a new period, and how the range of period lengths is taken.
- **Cortical thickness:** the paper's segmentation was polished by hand, so an automatic one is a variant.
- **Physical larger than ambiguous:** the paper reports no test, so I fixed a threshold for it (16 of 20 table cells).

**Missing from the paper or inputs**
- **Main reference list:** the main-text references are not in the text. I identified refs 43 and 44 (data and scripts) from the SI and the repository's README.
- **Main PDF:** it is not under `paper/`, so the values in Figs. 3B and 4D can only be described, not read.
- **Hand-made inputs:** the ROIs were drawn by hand and the segmentation corrected by hand, and the paper does not say either was deposited. So the ROI voxel counts (Table S1) are reported but don't decide their claim, and the thickness claim may rest on an assumption.
- **Software:** the columnarity claims need BrainVoyager's grid sampling, which is commercial software.
- **Data location:**
  - The paper deposited its data on Zenodo (10.5281/zenodo.1489227). The EBRAINS dataset names that record as its source.
  - The registry's match record says the control sessions are not in the dataset's file list. Checking that is left to the author.

## End of run

21 turns, 5 minutes, $1.90 at API prices, result: success.
