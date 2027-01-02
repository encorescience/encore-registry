# hemmerling-2023 · claims · run 53175731547

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools docs; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md; grep -n '^#' docs/protocol.md; ls claims/hemm*; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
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
head -c 38000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/datasets/hemmerling-2023.yaml; which pdftotext
```

```
Exit code 1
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
[... 324 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.26458.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,80p claims/atanas-2023.yaml; git ls-remote https://github.com/BrainMAPPeR/SpinalCord_HandGrasp 2>&1 | head; python -c "import pypdf" ; python -c "import fitz"
```

```
Exit code 1
# Claims for Atanas, Kim et al. (2023), Cell, "Brain-wide representations of behavior
# spanning multiple timescales and states in C. elegans", doi:10.1016/j.cell.2023.07.035, with
# data in DANDI:000776.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as deposited in PubMed Central (PMC10836760, JATS XML
# flattened to text), in paper/10.1016-j.cell.2023.07.035.txt: main text, STAR Methods, main
# figure legends, and the legends of Supplemental Figures 1 to 7 and Movie S1. There was no PDF, so
# no figure image was read: values and asterisks shown only in a figure are not recorded, and
# where a legend gives only a key of asterisks the key's weakest level is recorded. Table S1
# (encoding of every neuron class) is cited by the paper and is not in the text. Equation 1 and
# the table of priors are lost in the text; both were read from the code.
#
# Code read: https://github.com/flavell-lab/AtanasKim-Cell2023 at commit
# f08dbd2eb85fbb97b759aa900f2bfdb05e9f14d3 (notebooks and bundled Julia packages; deposited as
# doi:10.5281/zenodo.8151918), with https://github.com/flavell-lab/CePNEM.jl at commit
# e98e8a6df20eca6035aa1710504c9e5427adbda7 and
# https://github.com/flavell-lab/CePNEMAnalysis.jl at commit
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v; which mutool gs pdftoppm convert; pip download --no-deps -d $TMPDIR/v pymupdf 2>&1 | tail -2; pip install --target $TMPDIR/v pymupdf 2>&1 | tail -1
curl -s -m 30 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds004616\"){name latestSnapshot{tag description{Name}}}}"}'; echo
python - <<'E'
import statistics as s
t="""123.2 120.1 120.9 118.3
64.1 65.7 68.5 66.4
60.3 53.5 54.6 53.7
82.8 96.3 78.3 97.8
73.8 70.2 72.9 70.2
112.1 132.1 99.4 121
70.2 72.2 71.8 76.6
87.5 96.5 83.3 95.2
102.9 110 76.7 84.1
66.3 72.5 67.1 70.1
66.1 68.9 63.9 63.2
90.6 109.5 78.4 92.5
47.5 45.5 43.4 47.3
57.9 63.5 60.5 63.7
54.3 60.4 60.4 70.4
76.3 92.4 73.7 80.4
83.8 86 70.7 79.1
78.4 76.2 86.7 71.6
62.8 64.3 44.1 54.5
54.67 65.8 49.5 64.5
39.7 41.97 36.8 36.2
43.2 56.4 36.4 45.7
84.4 100.8 83.6 98.8
61.4 65.8 50.7 53.2
76.2 76.9 46.7 47.6
76.2 77.3 78.5 90.1"""
r=[list(map(float,l.split())) for l in t.split("\n")]
for n,a,b in(("L",0,2),("R",1,3)):
  d=[x[a]-x[b] for x in r]; print(n,len(d),s.mean(d),s.stdev(d),s.pstdev(d))
E
```

**Agent calls Bash**

```bash
git log --oneline -3; python - <<'E'
import json
d=json.load(open('schemas/claims.schema.json'))
p=d['properties']['claims']['items']['properties']
print(json.dumps({k:p[k] for k in p if k in('data','datasets','where')},indent=1))
E
```

Result: the fetched text is not kept.

```
1f1712b0 Paper match for OPENNEURO:ds004616: matched
{
 "data": {
  "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
  "enum": [
   "dataset",
   "with_labels",
   "with_inputs",
   "elsewhere"
  ]
 },
 "where": {
  "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
  "type": "string",
  "minLength": 1
 },
 "datasets": {
  "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
  "type": "array",
  "items": {
[... 5 more lines not kept]
```

**Agent**

Table S2 gives the two MVC decreases with the hands swapped relative to the text, so the criterion has to handle that. Next, the dense supplementary figures.

**Agent calls Bash**

```bash
cd $TMPDIR/v && PYTHONPATH=$TMPDIR/v python - paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf <<'E'
import sys,pymupdf
d=pymupdf.open(sys.argv[1]);p=d[5]
p.get_pixmap(dpi=250,clip=pymupdf.Rect(75,85,360,215)).save('s5.png')
p.get_pixmap(dpi=420,clip=pymupdf.Rect(75,295,345,540)).save('s6a.png')
p.get_pixmap(dpi=420,clip=pymupdf.Rect(340,295,615,540)).save('s6b.png')
d[4].get_pixmap(dpi=170,clip=pymupdf.Rect(75,80,330,660)).save('s34.png')
E
echo $TMPDIR; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/s5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/s6a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/s6b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/s34.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -lE "PAM50|spinal cord" claims/*.yaml | head; grep -hnE -i "atlas|template" claims/*.yaml | grep -iE "with_inputs|with_labels|outside|input" | head -20
```

```
claims/hubscher-2026.yaml
claims/ofner-2019.yaml
claims/panzeri-2025.yaml
claims/su-2026.yaml
claims/wang-2019.yaml
claims/zaimi-2018.yaml
270:    Atlas, verified by the neurosurgeon, and the data descriptor adds that a label outside the
38:# Outside data the paper relies on: the neuropil atlas of Ito et al.
56:# Outside data. None. The electrode labels come from the Paxinos and Watson (2007) atlas through
1471:  - edf12-model-template. Named the paper's inconsistency on the input lengths (Methods, Inputs, paragraph 2, factors 2, 3, 4, 8 against lengths 120, 60, 40, 30 s; Extended Data Fig. 12c legend, 400, 120 and 30 s) and that the Methods' listed lengths are run.
704:  - fig4b-restraint-blunts-voxelwise. Added data with_inputs, since the criterion locates clusters in cortex and subcortex with the atlas of M4, as in the other voxel-wise claims.
122:# author lists the templates used under inputs. The group FFA mask can also be rebuilt from the
89:# OUTSIDE DATA. M2 needs a brain atlas to name the tissue at each contact, unless the dataset itself
498:    onset (0 to 3, up to 12 to 15). Outside inputs are the Colin atlas and AtlasViewer, which the
51:# - Single-cell RNA-seq of VMHvl from an outside atlas (Kim et al. 2019, doi:10.1016/j.cell.2019.09.020)
89:  criterion: Uses the outside atlas of Kim et al. 2019 (doi:10.1016/j.cell.2019.09.020), analysed
38:# Outside data. Regions and networks come from a 2D version of the Allen CCFv3 atlas that the
41:# atlas for its seeds or regions, so every claim is data with_inputs.
671:    readings. Inter-SPWR templates use only signal components of all SWS bins outside SPWR bins
36:# Outside data. The parcellation uses the Allen Institute Mouse Brain Atlas (www.brain-map.org)
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/hemmerling-2023.yaml <<'E'
# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
# supplement's figures were read as images. The main figures were not supplied, so values printed
# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
#
# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
#
# Data the paper used, as it reports them.
# - 30 healthy adults scanned, 4 excluded (image artifacts, an incidental finding, technical issues
#   with force recordings), 26 analysed (25.8 +/- 4.5 years, 9 M). Two sessions each, S1 before and
#   S2 after a 30 min acute intermittent hypoxia (AIH) protocol, so 52 task scans.
# - 3 T Siemens Prisma, 64-channel head/neck coil. Sagittal T2-weighted anatomical scan (0.8 mm
#   slices). Spinal cord fMRI, gradient-echo EPI with ZOOMit, TR/TE 2000/30 ms, 1 mm2 in plane, 3 mm
#   axial slices, 25 ascending interleaved slices, 300 volumes (10 min), about C5 to C8 segments.
# - Task: 24 isometric grasps of 15 s, left and right in pseudo-random order, target 25% of maximum
#   voluntary contraction (MVC), with visual feedback. Force of both hands recorded throughout.
# - Exhaled CO2 and O2, respiratory belt (missing in one subject), pulse on the foot, scanner trigger.
# - MVC per hand before each session, in lbs (all values are in Table S2).
#
# Outside data: none of measurement. The PAM50 template, its cord, gray matter and white matter
# maps and its probabilistic spinal segments (Cadotte et al., 2015) ship with the Spinal Cord Toolbox
# (SCT), which the paper uses. They are public and are to be pinned with the software.
#
# SHARED METHODS, cited by name in the criteria. Each comes from the Methods section named.
# - M1, preprocessing (Motion correction; Registration). Slicewise 2D motion correction with Neptune
#   1.211227 and AFNI 22.0.05 (3dWarpDrive, 3dAllineate), weighted by a Gaussian cord mask, target
#   the temporal median image, no temporal median filter, output slicewise X and Y traces. A "not
#   cord" mask (around cord and CSF) and a cord mask are drawn by hand in functional space. SCT
#   5.3.0 segments the T2 image (sct_deepseg_sc), registers it to PAM50 (sct_register_to_template)
#   and registers the functional data to PAM50 (sct_register_multimodal). Warps are applied only
#   after the subject-level model. No smoothing in the main analysis.
# - M2, nuisance regressors (Additional nuisance regressors; Subject-level analysis), 25 per slice: 8
#   respiratory and 8 cardiac slicewise RETROICOR, end-tidal CO2 convolved with the canonical HRF,
#   mean CSF signal of the top 20% variance voxels of each slice in "not cord" minus cord, and 5
#   SpinalCompCor components per slice from a ring made by dilating the "not cord" mask by 18
#   voxels and removing it. The paper lists these 23; the count of 25 is reached with the two motion
#   traces. Cardiac terms only for the subject without belt data.
# - M3, task regressors (Modeling the hand-grasping task; Figure 1C legend). Ideal: left and right
#   grasps each a binary block, onset at the visual cue (Discussion, Differences in idealized vs.
#   participant-specific models, paragraph 2), convolved with the canonical HRF, demeaned. %MVC: the
#   absolute force of each hand divided by that participant's MVC, convolved with the same HRF,
#   demeaned.
# - M4, subject level (Subject-level analysis). FSL 6.0.3 FEAT, both task regressors and M2, FILM
#   prewhitening, high-pass 100 s. Contrasts R > 0, L > 0, R > L, L > R. COPEs warped to PAM50 and
#   averaged over S1 and S2.
# - M5, group level (Group-level analysis; legend of Figure 2). Within the consensus region of the
#   registered subject results, FSL randomise, one-sample t-test, threshold-free cluster enhancement
#   (TFCE), 5000 permutations, FWE-corrected p < 0.05. Voxels that pass are the active voxels.
# - M6, regions (Assessing the distribution of group-level activation), all from the template. Left
#   and right hemicords leaving out a 3-voxel midline; dorsal and ventral halves with a gap between
#   them (Discussion, distribution in other ROIs, paragraph 2); segments C5 to C8, the
#   probabilistic maps thresholded at 0.02 and binarized. Percentages are of all active cord voxels.
#   Laterality index LI = (I - C)/(I + C) over active voxels of the ipsilateral and contralateral
#   hemicords. Ventral-dorsal index VDI = (V - D)/(V + D).
#
# DETAILS LEFT OPEN by the paper, with the readings its text allows. A criterion that uses the
# method concerned names them by letter; every reading is run.
# - O1, canonical HRF, no function or parameters named. (a) the SPM double gamma, peak 6 s,
#   undershoot 16 s, ratio 1/6; (b) FSL's own canonical double gamma.
# - O2, TFCE setting of randomise. (a) 3D TFCE (-T, the default for volumes); (b) the 2D setting
#   (--T2). The paper names neither.
# - O3, dorsal and ventral masks: where the line lies and how wide the gap is. (a) a horizontal
#   line through the central canal of the template, slice by slice; (b) the middle of the cord mask's
#   front to back extent in each slice. Each with a gap of 3 voxels, as for the hemicords.
# - O4, which subjects form the samples of 14, 18 and 22. (a) the first n in the dataset's
#   order, nested; (b) random nested subsets, judged on the median over draws of the seeded generator.
# - O5, the hand-drawn masks cannot be repeated exactly. If the dataset holds the authors' masks they
#   are used. If not, a substitute is an assumption of the author.
# - O6, the consensus region. (a) voxels covered by every scan's registered result; (b) voxels covered
#   by every subject after averaging the two sessions where both exist. Likely the same.
# The defaults that cannot be settled and are less likely to matter (Neptune's internal settings, the
# interpolation of warps, the SCT registration parameters) are deviations to be recorded.
#
# Tolerances of LI and VDI. Ten percent of a value near zero (VDI -0.002) would be meaningless, so
# every index has an absolute tolerance of 0.1, which is 10% of its largest magnitude (1).
#
# Inconsistencies inside the paper that bear on claims.
# - MVC decrease: the Results give 5.35 +/- 9.13 lbs for the right and 4.95 +/- 9.51 for the left
#   hand. Table S2 gives exactly these values with the hands exchanged (left 5.35 +/- 9.13, right
#   4.95 +/- 9.51, computed by the reader). See mvc-decrease-after-aih.
# - VDI of the %MVC model, R > L: 0.202 in the text, but the bars of Figure S2B (37% dorsal, 50%
#   ventral) give 0.15. The text's value is used.
# - Two runs against more subjects: the text's example names the R > 0 C7 segment and Figure 6C, 6F,
#   but Figure 6 shows L > 0. See two-runs-versus-more-subjects.
#
# Not made into claims: the remark that ipsilateral ventral and dorsal activation prefers no segment
# (Figure S3), for which the paper gives no measure or test, and the interpretations of the Discussion.
schema_version: 2
paper: doi:10.1002/hbm.26458
claims:
- id: ideal-mvc-regressor-correlation
  statement: The Ideal and %MVC task regressors are strongly correlated across participants and
    scans, with a Pearson correlation of 0.81 +/- 0.03 for right and 0.81 +/- 0.02 for left grasps.
  source: Materials and Methods, Modeling the hand-grasping task
  quote: The Pearson correlation between the Ideal and %MVC regressors across participants and scans is
    0.81 ± 0.03 and 0.81 ± 0.02 for the right and left hand‐grasp regressors, respectively
  expected:
  - quantity: mean Pearson correlation of Ideal and %MVC regressors, right grasp
    value: 0.81
    tolerance: 0.03
  - quantity: mean Pearson correlation of Ideal and %MVC regressors, left grasp
    value: 0.81
    tolerance: 0.02
  criterion: Regressors built as in M3 for every scan of the 26 analysed participants; the Pearson
    correlation per scan and hand; the mean over scans (the Methods say "across participants and
    scans"). The tolerance is the paper's stated spread. Open details are the HRF (O1) and the sampling
    of the regressors when correlated, either (a) at the TR of 2 s, as they enter the model, or
    (b) at the sampling rate of the force recording. Reproduced when both means are within tolerance
    under one reading of these. Partially reproduced when one hand is.
- id: time-to-target-delay
  statement: The recorded force lags the binary task block by more than one TR on average, by 2.62 +/-
    0.24 s for right and 2.59 +/- 0.22 s for left grasps.
  source: Discussion, Differences in idealized vs. participant-specific models of motor activation,
    paragraph 2; Supplementary Figure S9
  quote: The time‐to‐target delay in task onset between the binary and force trace is 2.62 ± 0.24 s and
    2.59 ± 0.22 s for right and left hand‐grasping trials, respectively. Thus, on average, the
    hand‐grasp trials are delayed by more than one TR
  expected:
  - quantity: mean time-to-target delay, right grasp
    value: 2.62
    tolerance: 0.24
    unit: s
  - quantity: mean time-to-target delay, left grasp
    value: 2.59
    tolerance: 0.22
    unit: s
  criterion: Per grasp, the time from the cue (the onset of the binary trace) until the force of that
    hand, normalized to MVC, reaches the target; then the mean over grasps and scans. The tolerance is
    the paper's stated spread. The paper describes the delay as the time "to begin grasping and
    reach the target force" but not how the moment of reaching it is found. The readings are (a) the
    first sample at or above the 25% MVC target given in the Methods (Hand-grasp motor task); (b) the
    first sample at or above the level achieved in that grasp, the mean of its middle 10 s (Discussion,
    same paragraph). Reproduced when both hands are within tolerance under one reading.
    Partially reproduced when they are not but both means exceed one TR (2 s) under every reading.
- id: achieved-mvc
  statement: Participants grasped at 31.42 +/- 2.36% of MVC with the right and 31.63 +/- 2.61% with the
    left hand.
  source: Discussion, Differences in idealized vs. participant-specific models of motor activation,
    paragraph 2; Supplementary Figure S9
  quote: The achieved %MVC for each grasping trial is 31.42 ± 2.36% and 31.63 ± 2.61%, for the right and
    left grasping task, respectively
  expected:
  - quantity: mean achieved force, right grasp
    value: 31.42
    tolerance: 2.36
    unit: "% MVC"
  - quantity: mean achieved force, left grasp
    value: 31.63
    tolerance: 2.61
    unit: "% MVC"
  criterion: Per grasp, the mean over the middle 10 s of the 15 s trial of the force trace normalized to
    MVC (Discussion, same paragraph; Figure S9 legend), then the mean over all grasps of a hand in all
    scans of the 26 participants. The tolerance is the paper's stated spread. The middle 10 s are taken as
    2.5 to 12.5 s after the cue. Reproduced when both are within tolerance, partially reproduced when
    one is. What the spread is taken over (grasps, scans or participants) is not stated, and the
    spread under each is reported without deciding the outcome.
- id: regressor-cross-correlation-lag
  statement: The normalized cross-correlation of the Ideal and %MVC regressors peaks at 0.86 +/- 0.01
    (right) and 0.87 +/- 0.01 (left), at a lag of 3.69 +/- 0.74 s for both hands.
  source: Discussion, Differences in idealized vs. participant-specific models of motor activation,
    paragraph 2
  quote: A normalized cross‐correlation between the Ideal and %MVC regressors achieves maximum
    correlation (0.86 ± 0.01 and 0.87 ± 0.01) at 3.69 ± 0.74 s and 3.69 ± 0.74 s for the right and left
    hand‐grasp regressors, respectively
  expected:
  - quantity: maximum normalized cross-correlation, right grasp
    value: 0.86
    tolerance: 0.01
  - quantity: maximum normalized cross-correlation, left grasp
    value: 0.87
    tolerance: 0.01
  - quantity: lag of the maximum, right grasp
    value: 3.69
    tolerance: 0.74
    unit: s
  - quantity: lag of the maximum, left grasp
    value: 3.69
    tolerance: 0.74
    unit: s
  criterion: Regressors as in M3, demeaned; per scan and hand the normalized cross-correlation, its
    maximum over lags and the lag at the maximum, with a positive lag meaning that %MVC is later; means
    over scans. Tolerances are the paper's stated spreads. Open details are the HRF (O1) and the
    sampling, either (a) at the TR of 2 s or (b) at the sampling rate of the force recording.
    Reproduced when all four values are within tolerance under one reading. Partially reproduced when
    both lags are within tolerance and both maxima exceed the unlagged correlation of the same
    regressors, but a maximum is outside its tolerance.
- id: mvc-decrease-after-aih
  statement: The average MVC decreased from S1 to S2 in both hands, by 5.35 +/- 9.13 lbs and 4.95 +/- 9.51
    lbs, given in the text for the right and left grasps.
  source: Results, Impact of the AIH intervention; Supplementary Table S2
  quote: The average MVC decreased from S1 to S2 by 5.35 ± 9.13 lbs and 4.95 ± 9.51 lbs for the right and
    left grasps, respectively
  expected:
  - quantity: mean MVC decrease S1 to S2, right hand as the text has it
    value: 5.35
    tolerance: 0.54
    unit: lbs
  - quantity: mean MVC decrease S1 to S2, left hand as the text has it
    value: 4.95
    tolerance: 0.5
    unit: lbs
  criterion: Per participant and hand, MVC at S1 minus MVC at S2, then the mean over the 26
    participants. The tolerance is 10% of the value, because the paper's spread (about 9 lbs) is
    that of participants and would admit no decrease at all. Two readings of which hand has which value
    are allowed, since the paper disagrees with itself: (a) the text, right 5.35 and left 4.95; (b)
    Table S2, whose columns give left 5.35 and right 4.95. Reproduced when both values match under one
    reading; the notes say which. Partially reproduced when both hands decrease but the values match
    under neither. The values tested are those held by the dataset; Table S2 itself is the paper's, and
    recomputing from it alone does not test the dataset.
- id: group-activation-hand-grasp
  statement: Hand-grasping produces significant group-level activation in the spinal cord for right and
    left grasps, with both the Ideal and the %MVC task regressors.
  source: Results, Motor activation in the spinal cord; Figure 2
  quote: Significant group‐level spinal cord motor task activation is observed for the hand‐grasping task.
    Figure 2 presents group‐level motor activation mapped for the Ideal and %MVC task regressors for the
    Right Grasp (R > 0) and Left Grasp (L > 0) task
  statistics:
  - about: active voxels for R > 0 and L > 0, Ideal and %MVC models
    test: nonparametric one-sample t-test (randomise, TFCE, 5000 permutations)
    p: 0.05
    p_relation: "<"
    corrected: FWE
    n: 26 participants, two sessions averaged
  criterion: The pipeline M1 to M5 on 26 participants without smoothing. Reproduced when each of the four
    maps (R > 0 and L > 0, Ideal and %MVC) has active voxels at FWE-corrected p < 0.05. Partially
    reproduced when one to three do. Open details are the HRF (O1), the TFCE setting (O2), the masks
    (O5) and the consensus region (O6). The number of active voxels per map is reported.
- id: no-deactivation
  statement: No voxel shows significant group-level deactivation during hand-grasping.
  source: Materials and Methods, Group-level analysis
  quote: We performed equivalent modeling to look for deactivation, however, no voxels reached the
    significance threshold
  depends_on:
  - group-activation-hand-grasp
  criterion: A claim of absence, judged on the paper's test, which is M5 applied to the negative of the
    COPE maps ("equivalent modeling"), at FWE-corrected p < 0.05. The contrasts are R > 0 and L > 0,
    negated, for both models; the negatives of R > L and L > R are each other and are not deactivation.
    Reproduced when none of the four negated maps has a significant voxel, not reproduced when any does.
    The largest negative t and the number of voxels are reported either way. Settings are those
    of group-activation-hand-grasp.
- id: laterality-index-ideal
  statement: With the Ideal regressor activation is almost wholly in the hemicord ipsilateral to the
    grasping hand, with laterality indices of 0.977 (R > 0), 0.957 (L > 0), 1.00 (R > L) and 1.00 (L >
    R).
  source: Results, Distribution of motor activation, paragraph 1; Figure 4A; Supplementary Figure S2A
  quote: The Ideal model laterality indices are 0.977, 0.957, 1.00, and 1.00 for R > 0, L > 0, R > L, and L >
    R, respectively
  depends_on:
  - group-activation-hand-grasp
  expected:
  - quantity: laterality index, Ideal, R > 0
    value: 0.977
    tolerance: 0.1
  - quantity: laterality index, Ideal, L > 0
    value: 0.957
    tolerance: 0.1
  - quantity: laterality index, Ideal, R > L
    value: 1.0
    tolerance: 0.1
  - quantity: laterality index, Ideal, L > R
    value: 1.0
    tolerance: 0.1
  criterion: LI as in M6 on the active voxels of M5, Ideal model. Ipsilateral is the right hemicord for R >
    0 and R > L, the left for L > 0 and L > R. Reproduced when all four are within tolerance.
    Partially reproduced when all maps with active voxels have LI above 0 but one or more is outside
    tolerance. A map without active voxels has no LI and counts as outside. Open details as in
    group-activation-hand-grasp.
- id: laterality-index-mvc
  statement: With the %MVC regressor activation is almost wholly ipsilateral too, with laterality indices
    of 0.994 (R > 0), 0.996 (L > 0), 1.00 (R > L) and 1.00 (L > R).
  source: Results, Distribution of motor activation, paragraph 1; Figure 4A; Supplementary Figure S2A
  quote: The %MVC model laterality indices are 0.994, 0.996, 1.00, and 1.00 for R > 0, L > 0, R > L, and L >
    R, respectively
  depends_on:
  - group-activation-hand-grasp
  expected:
  - quantity: laterality index, %MVC, R > 0
    value: 0.994
    tolerance: 0.1
  - quantity: laterality index, %MVC, L > 0
    value: 0.996
    tolerance: 0.1
  - quantity: laterality index, %MVC, R > L
    value: 1.0
    tolerance: 0.1
  - quantity: laterality index, %MVC, L > R
    value: 1.0
    tolerance: 0.1
  criterion: As laterality-index-ideal, with the %MVC model.
- id: laterality-higher-direct-contrasts
  statement: Activation is lateralized even more strongly for the direct contrasts between hands (R > L, L
    > R) than for each hand against baseline (R > 0, L > 0).
  source: Results, Distribution of motor activation, paragraph 1; Supplementary Figure S2
  quote: The degree of lateralization is even higher for the R > L and L > R contrasts
  depends_on:
  - laterality-index-ideal
  - laterality-index-mvc
  criterion: LI as in M6. For each model, R > L is compared with R > 0 and L > R with L > 0, four pairs.
    Reproduced when LI is higher for the direct contrast in all four pairs, a pair in which both equal 1
    counting as neither for nor against, with at least one pair strictly higher. Partially
    reproduced when two or more pairs are higher and at least one is lower. The paper gives no test of
    the difference.
- id: tsnr-drop-c8
  statement: Group average temporal signal-to-noise is similar across C5 to C7 and drops in C8, in gray
    matter (20.14, 20.18, 20.07 and 17.80 for C5 to C8) and in white matter (18.30, 18.65, 18.64 and
    16.92).
  source: Figure 3 and its legend; Results, Motor activation in the spinal cord
  quote: "The average gray matter tSNR across spinal cord segments is C5: 20.14, C6: 20.18, C7: 20.07, and C8:
    17.80. The average white matter tSNR across spinal cord segments is C5: 18.30, C6: 18.65, C7: 18.64,
    and C8: 16.92"
  expected:
  - quantity: gray matter tSNR, C5
    value: 20.14
    tolerance: 2.01
  - quantity: gray matter tSNR, C6
    value: 20.18
    tolerance: 2.02
  - quantity: gray matter tSNR, C7
    value: 20.07
    tolerance: 2.01
  - quantity: gray matter tSNR, C8
    value: 17.8
    tolerance: 1.78
  - quantity: white matter tSNR, C5
    value: 18.3
    tolerance: 1.83
  - quantity: white matter tSNR, C6
    value: 18.65
    tolerance: 1.87
  - quantity: white matter tSNR, C7
    value: 18.64
    tolerance: 1.86
  - quantity: white matter tSNR, C8
    value: 16.92
    tolerance: 1.69
  criterion: tSNR per scan from the unsmoothed motion-corrected data after regressing out the variance
    explained by task (Ideal) and nuisance regressors (Calculation of temporal signal-to-noise ratio;
    Figure 3 legend), as the temporal mean over the standard deviation of the residual, warped to PAM50,
    averaged over scans and subjects, then averaged over the voxels of each segment mask (M6) in gray
    and in white matter. Reproduced when all eight values are within tolerance and, in each tissue, C8 is
    lower than each of C5, C6 and C7. Partially reproduced when C8 is the lowest in both tissues but
    values are outside tolerance. Open details are the tissue masks, either (a) the PAM50 gray and
    white matter maps thresholded at 0.5 or (b) each voxel given to the tissue of higher probability;
    and the residual, either (a) that of the FEAT model of M4, high-pass filtered and prewhitened, or
    (b) that of an ordinary regression on the same regressors.
- id: ventral-dorsal-index-ideal
  statement: With the Ideal regressor there is more activation in the ventral than in the dorsal cord, with
    ventral-dorsal indices of 0.744 (R > 0), 0.325 (L > 0), 0.230 (R > L) and 0.087 (L > R).
  source: Results, Distribution of motor activation, paragraph 2; Figure 4B; Supplementary Figure S2B
  quote: Motor activation is higher in the ventral cord compared to the dorsal cord for the Ideal model ...
    The Ideal model ventral‐dorsal indices are 0.744, 0.325, 0.230, and 0.087 for R > 0, L > 0, R > L, and L
    > R, respectively
  depends_on:
  - group-activation-hand-grasp
  expected:
  - quantity: ventral-dorsal index, Ideal, R > 0
    value: 0.744
    tolerance: 0.1
  - quantity: ventral-dorsal index, Ideal, L > 0
    value: 0.325
    tolerance: 0.1
  - quantity: ventral-dorsal index, Ideal, R > L
    value: 0.23
    tolerance: 0.1
  - quantity: ventral-dorsal index, Ideal, L > R
    value: 0.087
    tolerance: 0.1
  criterion: VDI as in M6 on the active voxels of M5, Ideal model. Reproduced when all four are within
    tolerance and the indices of R > 0 and L > 0 are above 0. Partially reproduced when the indices of R > 0
    and L > 0 are above 0 but any value is outside tolerance. Open details are the dorsal and ventral
    masks (O3) and those of group-activation-hand-grasp.
- id: ventral-dorsal-index-mvc
  statement: With the %MVC regressor activation is about equally divided between the ventral and dorsal
    cord for each hand, with ventral-dorsal indices of 0.062 (R > 0) and -0.002 (L > 0), and 0.202 (R > L)
    and 0.189 (L > R) for the direct contrasts.
  source: Results, Distribution of motor activation, paragraph 2; Figure 4B; Supplementary Figure S2B
  quote: the distribution is approximately equal for the %MVC model (Figure 4b ) ... The %MVC model
    ventral‐dorsal indices are 0.062, −0.002, 0.202, and 0.189 for R > 0, L > 0, R > L, and L > R,
    respectively
  depends_on:
  - group-activation-hand-grasp
  expected:
  - quantity: ventral-dorsal index, %MVC, R > 0
    value: 0.062
    tolerance: 0.1
  - quantity: ventral-dorsal index, %MVC, L > 0
    value: -0.002
    tolerance: 0.1
  - quantity: ventral-dorsal index, %MVC, R > L
    value: 0.202
    tolerance: 0.1
  - quantity: ventral-dorsal index, %MVC, L > R
    value: 0.189
    tolerance: 0.1
  criterion: VDI as in M6 on the active voxels of M5, %MVC model. Reproduced when all four are within
    tolerance. Partially reproduced when those of R > 0 and L > 0 are both within tolerance and one of
    the direct contrasts is not, or when for both hands the index is closer to 0 than with the Ideal
    model. Open details are the dorsal and ventral masks (O3) and those of group-activation-hand-grasp.
- id: c7-most-active-segment
  statement: Of the segments C5 to C8, C7 holds the largest share of the active voxels overall.
  source: Results, Distribution of motor activation, paragraph 2; Figure 4C
  quote: Overall, activation appears to be the most concentrated in the C7 spinal cord segment
  depends_on:
  - group-activation-hand-grasp
  criterion: The percent of all active voxels inside each segment mask (M6), for R > 0 and L > 0 and both
    models, the four bar groups of Figure 4C. The text says "overall" and does not say that it holds in
    every group. Reproduced when C7 has the largest percentage in at least three of the four and the
    largest mean percentage over the four. Partially reproduced when it has the largest mean only, or
    is largest in two. The boundary of three of four is the reader's, as the paper gives none. Open
    details as in group-activation-hand-grasp.
- id: c8-increase-mvc
  statement: Activation in C8 is minimal but greater with the %MVC than with the Ideal regressor, for both
    right and left grasps.
  source: Results, Distribution of motor activation, paragraph 2; Results, Motor activation in the spinal
    cord; Figure 4C
  quote: There is an increase in C8 activation in the %MVC compared to the Ideal model for both contrasts
  depends_on:
  - group-activation-hand-grasp
  criterion: Active voxels in the C8 mask (M6), for R > 0 and L > 0. The increase can be read as (a) the
    percent of all active voxels, the measure of Figure 4C, or (b) the number of active voxels.
    Reproduced when C8 is higher with %MVC than with Ideal for both contrasts under one reading, and C8
    has the smallest share of the four segments in at least one contrast of each model ("minimal").
    Partially reproduced when the increase holds for one contrast. The C8 mask is cut by the field of
    view (Figure 4 legend), so its coverage in the group mask is reported. Open details as in
    group-activation-hand-grasp.
- id: rostrocaudal-peak-c7
  statement: Along the length of the cord the number of active voxels per axial slice peaks in the C7
    segment for both hands and both models, with substantial activation in the other segments.
  source: Results, Distribution of motor activation, paragraph 3; Figure 5
  quote: Figure 5 shows the total distribution of active voxels along the length of the spinal cord. For
    each plot, as expected, there is a peak in the C7 spinal cord segment. There is also substantial
    activation in other spinal cord segments across the rostrocaudal length of the imaged region
  depends_on:
  - group-activation-hand-grasp
  criterion: Active voxels counted in each axial slice of the template, for R > 0 and L > 0 and both models.
    The slice with the highest count is located (the Figure 5 legend says "the activation peak is in the C7
    spinal cord segment"). Reproduced when in all four plots it lies in C7 and active voxels are also
    present in C5 and in C6. Partially reproduced when that holds in two or three. Two details are open.
    The curve, drawn as a density plot, has an unstated bandwidth, so the peak is taken (a) from the raw
    counts and (b) from counts smoothed with a Gaussian kernel of Silverman's bandwidth. A slice is in C7
    when (a) the thresholded C7 mask of M6 covers it or (b) C7 is its most probable segment. Other open
    details as in group-activation-hand-grasp.
- id: direct-contrasts-peak-c7
  statement: For the direct contrasts R > L and L > R activation is still densest in C7, but less distinctly
    than for each hand against baseline.
  source: Results, Distribution of motor activation, paragraph 3; Supplementary Figures S4 and S2C
  quote: When evaluating the R > L and L > R contrasts, the activation is still most densely, but less
    distinctly, localized to C7
  depends_on:
  - group-activation-hand-grasp
  - rostrocaudal-peak-c7
  criterion: The measures are the slice counts (Figure S4) and segment percentages (Figure S2C) for R > L and L
    > R, both models. Densest in C7 is read as (a) the slice with the highest count lies in C7, as in
    rostrocaudal-peak-c7, or (b) C7 has the largest percentage of active voxels of the four segments, which
    the bars of Figure S2C show for all four (29, 35, 27 and 32%). Less distinctly is not defined; it is
    measured as the C7 percentage minus that of the next highest segment, averaged over the four maps,
    being smaller than the same average for R > 0 and L > 0. Reproduced when all four maps are densest in
    C7 under one reading and the margin is smaller. Partially reproduced when C7 is densest in all four
    but the margin is not smaller, or C7 is densest in two or three.
- id: active-voxels-gray-and-white
  statement: Active voxels lie in both gray and white matter, with more of them in white matter (61% and 61%
    with the Ideal, 72% and 63% with the %MVC regressor, for R > 0 and L > 0).
  source: Discussion, The distribution of activation throughout other spinal cord ROIs is less conclusive,
    paragraph 2; Supplementary Figure S8
  quote: Although white matter activation is not expected, active spinal cord voxels are found in both the
    spinal cord gray and white matter
  depends_on:
  - group-activation-hand-grasp
  expected:
  - quantity: percent of active voxels in white matter, Ideal, R > 0
    value: 61
    tolerance: 6.1
    unit: "%"
  - quantity: percent of active voxels in white matter, Ideal, L > 0
    value: 61
    tolerance: 6.1
    unit: "%"
  - quantity: percent of active voxels in white matter, %MVC, R > 0
    value: 72
    tolerance: 7.2
    unit: "%"
  - quantity: percent of active voxels in white matter, %MVC, L > 0
    value: 63
    tolerance: 6.3
    unit: "%"
  criterion: The percent of active voxels (M5) in the gray and white matter of the template; in Figure S8 the
    two add to 100. The values are printed on its bars. Reproduced when all four values are within
    tolerance. Partially reproduced when both tissues hold active voxels in every map but a value is
    outside tolerance. The tissue masks are not described, so the readings are (a) each cord voxel given to
    the tissue of higher probability in PAM50, or (b) gray matter thresholded at 0.5 and the rest of the
    cord white. Other open details as in group-activation-hand-grasp.
- id: sample-size-increases-activation
  statement: Increasing the sample from 14 to 26 participants increases the number of active voxels, along
    the cord and towards the contralateral hemicord (left grasp, Ideal regressor).
  source: Results, Quantity of fMRI data and spatial smoothing, paragraph 1; Figure 6A and 6D; Figure 7
  quote: Increasing sample size from 14 to 26 participants noticeably increases the amount and size of
    activated regions across the rostrocaudal extent of the cord and toward the contralateral hemicord
  depends_on:
  - group-activation-hand-grasp
  criterion: M5 repeated on 14, 18, 22 and 26 participants with S1 and S2 averaged (Sample size and number of
    fMRI runs), L > 0, Ideal model, without and with smoothing. Smoothing is a 2 x 2 mm2 FWHM Gaussian in
    plane within the cord mask, applied to the motion-corrected data with 3dBlurInMask before the
    subject level (Spatial smoothing). Reproduced when, both without and with smoothing, 26 participants
    give more active voxels than 14 in each of C5, C6 and C7, and more active voxels outside the
    ipsilateral hemicord mask (midline and contralateral). Partially reproduced when the total number
    increases but one of these parts fails. Counts need not rise at every step, which the paper does not
    claim. How the smaller samples are chosen is open (O4). The other three combinations of contrast and
    model (Figure 7) are shown as well. Other open details as in group-activation-hand-grasp.
- id: smoothing-increases-activation
  statement: In-plane smoothing multiplies the number of active voxels, above all at small sample sizes.
  source: Results, Quantity of fMRI data and spatial smoothing, paragraph 1; Figure 7
  quote: Smoothing increases the number of active voxels many times over, especially at lower sample sizes
  depends_on:
  - group-activation-hand-grasp
  criterion: The number of active voxels with and without smoothing (as in
    sample-size-increases-activation) for R > 0 and L > 0, both models, n = 14, 18, 22 and 26, S1 and S2, the
    16 pairs of Figure 7. Reproduced when smoothing gives more active voxels in all 16 and the ratio of
    smoothed to unsmoothed counts is larger at n = 14 than at n = 26 for at least three of the four
    combinations of contrast and model (a zero unsmoothed count with a nonzero smoothed count is the
    largest ratio). "Many times over" has no number; the ratios are reported, and at n = 14 their
    median must be at least 2. Partially reproduced when smoothing gives more voxels in all 16 but the
    ratio conditions fail. The boundaries of three of four and of 2 are the reader's. The choice of
    smaller samples is open (O4). S1 alone (Figure S5) is shown as a variant.
- id: beta-peak-decreases-with-n
  statement: The peak of the distribution of parameter estimates in significant voxels tends to move to
    lower values as the sample grows (left grasp, Ideal regressor).
  source: Results, Quantity of fMRI data and spatial smoothing, paragraph 1; Figure 6B and 6E
  quote: the group‐level parameter estimate ( β ) peak (summarizing “significantly activated voxels”) tends
    to decrease as sample size is increased
  depends_on:
  - sample-size-increases-activation
  criterion: The group mean of the COPE in each active voxel (M4, M5), L > 0, Ideal model, S1 and S2, in each of
    C5, C6 and C7, without and with smoothing, as in Figure 6B and 6E. In each of the six panels the
    summary at n = 26 is compared with that at the smallest n that has active voxels there. The summary is
    (a) the location of the maximum of a Gaussian kernel density, the "peak" of the text, its bandwidth
    being unstated (Silverman's is used), or (b) the mean, since the Discussion (Sample size and data
    length, paragraph 3) says "lower average parameter estimates". Reproduced when under one reading it is
    lower at n = 26 in at least five of the six panels; partially reproduced for four. These
    boundaries for "tends to" are the reader's. A panel with active voxels at n = 26 only cannot be
    compared and is left out, keeping the same fractions. The choice of smaller samples is open (O4).
- id: second-run-increases-activation
  statement: Using two runs per participant (S1 and S2) in place of one (S1 only) greatly increases the
    number of active voxels across segments, sometimes from none to hundreds (left grasp, Ideal
    regressor).
  source: Results, Quantity of fMRI data and spatial smoothing, paragraph 1; Figure 6C and 6F; Supplementary
    Figure S6
  quote: Doubling the amount of data from one to two 10‐min runs (i.e., S1 only vs. combining S1 and S2) vastly
    increases the number of active voxels across spinal cord segments, sometimes from zero voxels to
    hundreds
  depends_on:
  - group-activation-hand-grasp
  criterion: M5 with S1 COPEs only and with S1 and S2 averaged, at n = 14, 18, 22 and 26, L > 0, Ideal model,
    without and with smoothing; active voxels in C5, C6 and C7, 24 pairs, as in Figure 6C and 6F. Reproduced
    when two runs give more active voxels in every pair where either count is above zero, and at
    least one pair goes from 0 to 100 or more. Partially reproduced when two runs give more in at least
    three quarters of those pairs (a boundary set by the reader) or the step from zero is missing.
    Figure S6 shows the other contrast and model, which are reported. The choice of smaller samples is
    open (O4).
- id: mvc-right-detectable-small-n
  statement: With the %MVC regressor right-grasp activation is already detected at low sample sizes, so that
    more fMRI data has less impact there.
  source: Results, Quantity of fMRI data and spatial smoothing, paragraph 2; Supplementary Figure S6
  quote: Notably, for %MVC R > 0, activation is already detectable with low sample sizes, so increasing the
    fMRI data is not as impactful
  depends_on:
  - group-activation-hand-grasp
  criterion: Active voxels in C5, C6 and C7 together, as in second-run-increases-activation, for the four
    combinations of contrast and model. The first part holds when %MVC R > 0 has active voxels at n = 14
    with S1 and S2, without and with smoothing. The second part compares the gain from more data in
    %MVC R > 0 with that in the other three combinations. More data is read as (a) a second run, the ratio
    of S1 and S2 to S1 only counts at n = 14, or (b) more participants, the ratio of n = 26 to n = 14 with S1
    and S2. Reproduced when the first part holds and, under one reading, the ratio is smallest for %MVC R
    > 0 in the smoothed or in the unsmoothed data. Partially reproduced when only the first part holds.
    The paper gives no number for "low" or "not as impactful". The choice of smaller samples is open (O4).
- id: two-runs-versus-more-subjects
  statement: Doubling the runs per participant can add more active voxels than nearly doubling the
    participants, as in C7, where 14 participants with two runs give more active voxels than 26 with one.
  source: Results, Quantity of fMRI data and spatial smoothing, paragraph 2; Figure 6C and 6F;
    Supplementary Figure S6
  quote: it is sometimes more impactful on the number of active voxels to collect double the amount of fMRI
    runs per subject (i.e., combining S1 and S2) instead of collecting data from nearly double the number of
    participants (i.e., n = 14 vs. n = 26). For example, this effect can be seen by comparing the n = 14 S1
    and S2 bar (red, solid outline) to the n = 26 S1 only bar (purple, dotted outline) in the R > 0 C7
    spinal cord segment
  depends_on:
  - second-run-increases-activation
  criterion: The number of active voxels in C7 for n = 14 with S1 and S2 against n = 26 with S1 only. The
    contrast of the example is ambiguous, as the text says R > 0 but cites Figure 6C and 6F, which show L >
    0 with the Ideal model. The readings are (a) R > 0, Ideal; (b) L > 0, Ideal; each (i) with and (ii)
    without smoothing. In the paper's own Figure S6, (a)(i), (b)(i) and (b)(ii) show the effect and (a)(ii)
    does not, so the claim, which says "sometimes", is not that all do. Reproduced when the first count is
    larger under at least one of the four. Not reproduced when under none. The result of all four, and
    of the %MVC model, is shown. The choice of the 14 is open (O4).
- id: lateralization-sustained-across-n
  statement: Activation stays lateralized to the ipsilateral hemicord at every sample size, although more
    central and contralateral activation appears as the sample grows.
  source: Discussion, Sample size and data length affect sensitivity and interpretation of BOLD fMRI
    activation, paragraph 2; Figure 6A and 6D
  quote: Although increasing sample size increases activation observed in the central and contralateral
    cord, lateralization of motor activation is sustained across sample sizes
  depends_on:
  - sample-size-increases-activation
  criterion: LI (M6) for L > 0, Ideal model (the maps of Figure 6A and 6D), at n = 14, 18, 22 and 26, S1 and S2,
    without and with smoothing. The paper prints no index for the smaller samples and no bound for
    "sustained". Reproduced when in every map with active voxels LI is at least 0.5, that is, at least three
    ipsilateral voxels for each contralateral one (a boundary set by the reader). Partially reproduced
    when LI is above 0 in every map but below 0.5 in one or more. R > 0 and the %MVC model are shown as
    well. The choice of smaller samples is open (O4).
- id: aih-minimal-effect
  statement: Hand-grasp activation hardly differs between the sessions before and after AIH; only four
    voxels, in C5 for left grasps with the %MVC model, differ significantly, and no other contrast or
    model shows any.
  source: Results, Impact of the AIH intervention; Supplementary Figure S7
  quote: Comparing scans (S2–S1), there were only four significant voxels ( p < 0.05) observed in the C5 segment
    for the %MVC model of the L > 0 contrast (Supplementary Figure S7 ). No other statistical contrasts for
    either model showed significant voxels
  statistics:
  - about: S2 against S1, %MVC, L > 0, four voxels in C5
    test: two-tailed paired t-test
    p: 0.05
    p_relation: "<"
    n: 26 participants
  depends_on:
  - group-activation-hand-grasp
  criterion: A claim of near absence, judged on the paper's test, a two-tailed paired t-test of the S2 and S1
    COPE maps (Impact of AIH) for R > 0 and L > 0, Ideal and %MVC, the maps Figure S7 names. Reproduced when
    each of the four maps has either no significant voxel or fewer than 1% of the voxels of the group mask
    (a boundary set by the reader, since an exact four voxels is not a stable target). Not
    reproduced when any map has more. Whether the significant voxels, if any, are in C5 for %MVC L > 0 is
    reported. The paper does not say how the test was run or corrected. It is taken as randomise with TFCE, 5000
    permutations and FWE correction within the group mask, as in the paper's other group tests (M5), on
    the within-subject differences. Two tails are read as (a) both signs each at 0.025 or (b) both signs
    each at 0.05; as an absence is judged on one test, (a), a two-tailed test at 0.05, decides and (b) is
    a variant.
- id: unit-mvc-dice
  statement: Activation for right grasps with a %MVC regressor scaled to unit amplitude overlaps closely
    with that of the %MVC model (Dice coefficient 0.89) and little with that of the Ideal model (0.32),
    which itself overlaps little with the %MVC model (0.34).
  source: Discussion, Differences in idealized vs. participant-specific models of motor activation,
    paragraph 3
  quote: For R > 0, the Unit %MVC–%MVC DSC is 0.89 while the Unit %MVC–Ideal DSC is 0.32 (the %MVC–Ideal DSC is
    0.34), signifying the high spatial similarity between active voxels in the Unit %MVC and %MVC models
  depends_on:
  - group-activation-hand-grasp
  expected:
  - quantity: Dice coefficient, Unit %MVC and %MVC, R > 0
    value: 0.89
    tolerance: 0.089
  - quantity: Dice coefficient, Unit %MVC and Ideal, R > 0
    value: 0.32
    tolerance: 0.032
  - quantity: Dice coefficient, %MVC and Ideal, R > 0
    value: 0.34
    tolerance: 0.034
  criterion: M2 to M5 repeated with the Unit %MVC regressor, and the Dice coefficient of the binary masks of
    active voxels (3ddot, same paragraph). The Unit %MVC regressor keeps the variation between grasps and is
    "scaled to unit amplitude" to match the Ideal regressor; how is not stated. The readings are (a) the
    normalized force divided by its maximum in the scan, before convolution; (b) the normalized force
    divided by the mean achieved level of the grasps in the scan (the middle 10 s), before convolution; (c)
    the convolved %MVC regressor divided by its maximum. Each is applied per hand and scan. Reproduced
    when all three values are within tolerance under one reading. Partially reproduced when the
    coefficient of Unit %MVC with %MVC is at least twice each of the other two but a value is outside
    tolerance (a boundary set by the reader). Other open details as in group-activation-hand-grasp.
- id: unit-mvc-ventral-dorsal-equal
  statement: With the Unit %MVC regressor activation is about equally divided between the ventral and dorsal
    cord, as with the %MVC regressor (43% ventral and 42% dorsal for R > 0, 40% and 42% for L > 0).
  source: Discussion, Differences in idealized vs. participant-specific models of motor activation,
    paragraph 3; Supplementary Figure S11B
  quote: The Unit %MVC model activation maps and spatial distribution are very similar to that of the %MVC
    model (Supplementary Figures S10 and S11 ). Most notably, the ventral‐dorsal distribution is about
    equal
  depends_on:
  - unit-mvc-dice
  expected:
  - quantity: percent of active voxels in ventral cord, Unit %MVC, R > 0
    value: 43
    tolerance: 4.3
    unit: "%"
  - quantity: percent of active voxels in dorsal cord, Unit %MVC, R > 0
    value: 42
    tolerance: 4.2
    unit: "%"
  - quantity: percent of active voxels in ventral cord, Unit %MVC, L > 0
    value: 40
    tolerance: 4.0
    unit: "%"
  - quantity: percent of active voxels in dorsal cord, Unit %MVC, L > 0
    value: 42
    tolerance: 4.2
    unit: "%"
  criterion: The percent of all active voxels in the ventral and dorsal masks (M6) for the Unit %MVC model
    of unit-mvc-dice, under each of its readings. The expected values are printed on the bars of Figure
    S11B. Reproduced when all four are within tolerance under one reading. Partially reproduced when a
    value is outside tolerance but the ventral-dorsal index is within 0.1 of 0 for both hands. Open
    details are the dorsal and ventral masks (O3) and the scaling (unit-mvc-dice).
E
python tools/claims_check.py claims/hemmerling-2023.yaml paper/10.1002-hbm.26458.txt
grep -nE "—|–|[Rr]ather" claims/hemmerling-2023.yaml; python -c "
import yaml;c=yaml.safe_load(open('claims/hemmerling-2023.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])"; git status --short; rm -rf $TMPDIR/v
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/the paper disagrees with itself: (a) the text/the paper disagrees with itself, (a) the text/;s/since the paper disagrees with itself, (a)/since the paper disagrees with itself. They are (a)/' claims/hemmerling-2023.yaml
sed -n 212,219p claims/hemmerling-2023.yaml
python tools/claims_check.py claims/hemmerling-2023.yaml paper/10.1002-hbm.26458.txt 2>&1 | tail -8
python -c "
import yaml,re;c=yaml.safe_load(open('claims/hemmerling-2023.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c}
for x in c:
  for d in x.get('depends_on',[]): assert d in ids
  for k in ('statement','criterion','source'):
    if re.search('[—–]|rather',x[k]): print('style',x['id'],k)"; ls -la $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/hemmerling-2023.yaml` with 28 claims. The quote checker finds 0 problems, and nothing is committed.

**Text read**
- I read the article as served by PubMed Central (PMC10619382), with its full Methods and main figure legends.
- I also read the supplement PDF (Tables S1 and S2, Figures S1 to S11), including its figures as images.
- The paper links no code.
- From the archive I read only the dataset's title and its latest version number. The paper cites 1.0.0; the archive is now at 1.1.1.

**Counts**

| Claims | With quotes | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 28 | 28 | 2 | 13 | 28 |

**Details the paper leaves open, and the readings named**
- **Canonical HRF:** the SPM or the FSL double gamma.
- **Cluster enhancement (TFCE) in `randomise`:** the 3D or the 2D setting.
- **Dorsal/ventral split:** the central canal or the middle of the cord, each with a 3-voxel gap (my assumption, matching the hemicord gap).
- **Subjects in the n = 14, 18 and 22 samples:** the first n, or random nested subsets.
- **Group consensus mask:** coverage in every scan or in every subject.
- **Gray/white matter masks:** threshold 0.5 or the more probable tissue.
- **tSNR residual:** from the FEAT model or an ordinary regression.
- **Time-to-target:** first reaching 25% MVC, or first reaching the level achieved in that grasp.
- **Regressor sampling for correlations:** at the TR or at the force recording's rate.
- **Unit %MVC scaling:** three readings.
- **C7 peak along the cord:** raw or smoothed slice counts, and two ways of assigning a slice to C7.
- **S2 against S1 test:** correction is not stated, so I took it as the paper's other group tests; the tail threshold has two readings, one of which decides.
- **Hand-drawn masks:** these cannot be repeated exactly. Use the authors' masks if they were deposited; any substitute is an assumption.

The paper gives no numbers for words such as "tends to", "sustained" and "many times over". I set those boundaries myself, and most are marked as the reader's in the criteria. The absolute tolerance of 0.1 on the laterality and ventral-dorsal indices is also mine, because 10% of a value near zero means nothing.

**Inconsistencies in the paper**
- **MVC decrease:** Table S2 gives the same two values as the text, but with the hands swapped. Both readings are allowed.
- **Two runs against more subjects:** the text's example says R > 0 but cites a figure that shows L > 0. Figure S6 shows the R > 0 effect only with smoothing. Both contrasts are allowed.
- **Ventral-dorsal index, %MVC, R > L:** the text gives 0.202, but the bars in Figure S2 give about 0.15. I used the text's value.

**Missing**
- The main figures were not supplied, so values printed only on them, such as the Figure 4 percentages, are not recorded. The claims on those panels use the text and indices instead.
- No claim covers the remark on Figure S3 (no segment preference), because the paper gives no measure or test for it.

## End of run

21 turns, 4 minutes, $1.83 at API prices, result: success.
