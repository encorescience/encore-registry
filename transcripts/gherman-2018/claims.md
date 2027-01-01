# gherman-2018 · claims · run 52939661567

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -n "^#" docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 45000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 28000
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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; ls claims | grep -i -E "gherman|philiast|ds002739"; wc paper/*.txt; grep -n "^#" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 164
}
```

```
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 42000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cd $TMPDIR/s; python3 - <<'E' "$OLDPWD/paper/10.7554-elife.38293.supp-elife-38293-supp1.docx"
import sys,zipfile,re
z=zipfile.ZipFile(sys.argv[1]);print(z.namelist())
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>',' ',x)
open('supp.txt','w').write(re.sub(r'<[^>]+>','',x))
E
wc supp.txt; head -c 20000 supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.38293.txt",
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.38293.txt",
 "offset": 131,
 "limit": 262
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rl "ds002739" papers targets 2>/dev/null | head; cat papers/datasets/gherman-2018.yaml; ls claims | wc -l; grep -l "gherman\|Gherman" -r claims papers/*.yaml | head
```

```
papers/manifest.yaml
papers/match/openneuro-ds002739.yaml
papers/datasets/gherman-2018.yaml
targets/openneuro.json
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.38293
title: Human VMPFC encodes early signatures of confidence in perceptual decisions
datasets:
- archive: openneuro
  id: ds002739
  relation: primary
752
papers/keys.yaml
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds002739.yaml; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
s=json.dumps(d)
def f(o):
    if isinstance(o,dict):
        if any(v=='ds002739' for v in o.values() if isinstance(v,str)): print(json.dumps(o,indent=1)[:4000])
        else: [f(v) for v in o.values()]
    elif isinstance(o,list): [f(v) for v in o]
f(d)
E
```

```
# Whether each paper OpenNeuro:ds002739 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds002739
date: '2026-12-31'
papers:
- doi: 10.7554/elife.38293
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others:
    - OpenNeuro:ds001512
  verdict: primary
  by: agent
  reason: The paper names OpenNeuro ds001512 as its full EEG-fMRI dataset, and the archive says ds002739 is that dataset
    uploaded again under a new number for privacy reasons. The title, the two authors, the 24 subjects, the two runs and
    the task also agree.
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 -L -A "research-client/1.0" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.3dn0045" | head -c 5000; echo; curl -sS -m 60 -L -A "research-client/1.0" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.3dn0045/versions" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls claims | grep -i -E "2018|2019|2017" | head -40; head -c 14000 claims/aerts-2018.yaml; grep -l -i "openneuro" claims/*.yaml | head
```

```
adams-2017.yaml
aerts-2018.yaml
agarwal-2018.yaml
aimon-2019.yaml
arsenault-2019.yaml
bardsley-2018.yaml
bayles-2018.yaml
bayles-2019.yaml
beest-2019.yaml
behar-2018.yaml
berg-2018.yaml
bhogal-2017.yaml
boran-2019.yaml
brinke-2017.yaml
bruno-2017.yaml
cavanagh-2019.yaml
chen-2017.yaml
chen-2018.yaml
ciliberti-2018.yaml
danish-2017.yaml
[... 221 more lines not kept]
```

**Agent**

Dryad holds one zip with the figure code and derived data. I'll download it and open only the `.m` file.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dl; cd $TMPDIR/dl; curl -sS -m 60 -L "https://datadryad.org/api/v2/versions/22585/files" | head -c 2500; echo; curl -sS -m 300 -L -A "Mozilla/5.0 research-client" -o a.zip -w "%{http_code} %{size_download} %{url_effective}\n" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.3dn0045/download"; file a.zip; unzip -l a.zip | head -60
```

Result: the fetched text is not kept.

**Agent**

The API download needs a login. I'll try the public web page's own download link once, and look for a copy the authors posted elsewhere.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; curl -sS -m 300 -L -A "research-client/1.0" -o b.zip -w "%{http_code} %{size_download} %{content_type}\n" "https://datadryad.org/downloads/file_stream/78125"; file b.zip; head -c 600 b.zip | strings | head; curl -sS -m 60 "https://zenodo.org/api/records?q=%22early+signatures+of+confidence+in+perceptual+decisions%22&size=5" | head -c 1500; echo; curl -sS -m 60 "https://api.github.com/search/code?q=plot_code_Sep2018" | head -c 400; curl -sS -m 60 "https://api.github.com/search/repositories?q=gherman+confidence" | head -c 600
```

Result: the fetched text is not kept.

**Agent**

Zenodo openly hosts the same deposit under the same DOI. I'll download that copy, check its md5 against Dryad's, and extract only the code.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; curl -sS -m 60 https://zenodo.org/api/records/4976944 | python3 -c "
import sys,json;d=json.load(sys.stdin)
for f in d['files']: print(f['key'],f['size'],f['checksum'],f['links']['self'])
print(d['metadata'].get('access_right'))"
curl -sS -m 300 -L -o z.zip -w "%{http_code} %{size_download}\n" "https://zenodo.org/api/records/4976944/files/data_and_code.zip/content"; md5sum z.zip; unzip -l z.zip
mkdir -p code; unzip -o -q z.zip '*.m' -d code; find code -name '*.m' -not -path '*__MACOSX*' -exec wc {} +
```

Result: the fetched text is not kept.

**Agent**

The checksum matches Dryad's.

**Agent calls Bash**

```bash
cat "$TMPDIR/dl/code/Data and code/plot_code_Sep2018.m"
```

```
% DATA.mat is a 1x24(subjects) structure array, with the following fields: 

% Behaviour:
% accuracy     [1 x n_trials]: accuracy on the perceptual decision task (1=correct, 0=error)
% ratings      [1 x n_trials]: reported confidence (1 through 9)
% RT           [1 x n_trials]: response time on the perceptual decision task (ms)
% ConfGroup    [1 x n_trials]: confidence group label for each trial (1=low, 2=medium, 3=high) 

% EEG:
% YConf              [1 x n_trials]: confidence-discriminating component Y
% PrestimAlpha       [1 x n_trials]: prestimulus alpha power (dB)
% offset         [1 x time windows]: centred times of the confidence discrimination sliding windows, relative to stimulus onset (ms)
% Az             [1 x time windows]: discriminator performance across time (at the centres of each 60ms discrimination window between -100ms and 1000ms, relative to stimulus onset)  
% PeakAZ                           : subject-specific Az value at time of peak confidence discrimination
% PeakAZtime                       : subject-specific time of peak confidence discrimination (ms)
% P_repeat [Y_bin x n_permutations]: subject-specific (mean) probability of a choice repetition following Low, Medium, and High YConf trials, respectively 
% YConf_outofsample  [1 x n_trials]: confidence-discriminating component Y obtained fully out of sample using a leave-one-out cross-validation procedure

% Model:
% model_RT [1 x n_trials (simulated)]      : single-trial response time resulting from model simulations
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/gherman-2018.yaml <<'EOF'
# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader).
#
# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
# figure was seen.
#
# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
# settle only the details cited to them below. The same zip holds DATA.mat (per subject: accuracy,
# ratings, RT, confidence group, y_CONF, out-of-sample y_CONF, alpha power, Az, peak Az time,
# P_repeat, model output, convolved regressors) and ten group maps (.nii). These were listed by name
# and size, not opened. They are the authors' derived data, not the dataset. A result computed from
# them may be shown as a variant, never as the outcome of a claim marked `data: dataset`.
#
# THE DATASET, by its title and description only. The paper names OpenNeuro ds001512. The archive
# says ds002739 is that dataset, uploaded again for privacy reasons. No file of it was opened.
#
# DATA THE PAPER USED, as it reports them.
# - 30 people scanned, 24 analysed (ages 20 to 32, right-handed). Removed: 3 near chance and 1 near
#   ceiling on the task, 1 who used little of the rating scale, 1 whose EEG decoder was at chance.
# - Task: left or right motion of random dots, at one coherence per subject set for about 75% correct.
#   Dots shown up to 1.2 s or until the response, response limit 1.5 s, delay 1.5 to 4 s, then a
#   9-point confidence rating for 3 s, then 1.5 to 4 s blank. Two runs of 160 trials with the same
#   stimulus sequence, each with two 30 s rest breaks. Trials lacking a choice or a rating are
#   invalid (a fraction of .04) and are left out.
# - EEG inside the scanner: 64 channels, 5000 Hz, with event markers.
# - fMRI: 3T Siemens Trio, 2 runs of 794 volumes, TR 2000 ms, 32 slices, 3 mm voxels. T1 at 1 mm.
# - Measured variables: choice, accuracy, response time (RT), confidence rating.
#
# METHOD BLOCKS, cited by the criteria. If the dataset holds data already taken through some of these
# steps, the remaining steps are applied and this is said.
#
# M1 Trials and tests. All valid trials of both runs of a subject. "Subject-averaged R" is a
#    correlation computed over the trials of each subject and then averaged over the 24 subjects
#    (Results, Behaviour), with a one-sample t-test of the subjects' values against 0. All tests are
#    two-sided. The paper states no significance level. It calls p = .019 significant and p = 0.19 not,
#    and 0.05 is taken as the usual level between them.
#
# M2 EEG preprocessing (Methods, EEG data processing). Gradient artifact templates from 80
#    volumes, subtracted; 12 ms median filter; 0.5 to 40 Hz band-pass; downsampled to 1000 Hz; blink and
#    saccade components from the calibration task removed by PCA; ballistocardiogram (BCG)
#    components found by PCA on data low-passed at 4 Hz and projected out of the broadband data (on
#    average 1.8 per subject); baseline of the 100 ms before the stimulus removed.
#
# M3 Confidence groups (Methods, Single-trial EEG analysis, paragraph 1). Low and High pool each
#    subject's three lowest and three highest ratings, Medium is the rest. When Low or High has
#    fewer than 50 trials, neighbouring ratings are added to it until it has 50.
#
# M4 Decoder and y_CONF (Methods, Single-trial EEG analysis, paragraphs 2 and 3). Per subject,
#    logistic regression by reweighted least squares of High (positive) against Low (negative) on all
#    channels, in 60 ms windows centred every 10 ms from -100 to 1000 ms after stimulus onset. Az is
#    the area under the ROC curve of leave-one-trial-out values. y_CONF is the component amplitude of
#    each valid trial, Medium included, under the weights trained on all High and Low trials at the
#    subject's peak window. The peak is the highest Az in the windows that end at least 100 ms before
#    the subject's mean RT (Figure 2A legend; Methods, Simultaneous EEG-fMRI analysis).
#
# M5 Decision model (Methods, Modelling decision confidence). Two independent accumulators L and R
#    start at 0 and add a sample N(mu, sigma) every 1 ms, with mu 0.1 for the stimulus-congruent one and
#    0.1/r for the other. The first to reach theta gives the choice. RT is that time plus nDT.
#    delta-e is the absolute difference of L and R at that time. Grid: sigma 0.6 to 1 by 0.1, theta 55
#    to 97 by 7, nDT 250 to 450 by 50, r 1.2 to 1.6 by 0.05; 500 trials per point. The point chosen per
#    subject maximises log(KS) - ((accuracy of data - accuracy of model)/0.1)^2, with KS the p-value
#    of the two-sample Kolmogorov-Smirnov test on RTs, error RTs made negative (equation 4).
#
# M6 fMRI (Methods, fMRI preprocessing, fMRI analysis, GLM analysis). FSL FEAT: first 10 and last 13
#    volumes dropped (771 kept), MCFLIRT, slice timing, BET, 8 mm FWHM smoothing, 100 s high-pass,
#    boundary-based registration to the T1, then nonlinear to MNI with 10 mm warp. Double-gamma HRF. Runs combined by fixed effects within subject, subjects by FLAME 1. Ten regressors:
#    locked to stimulus onset, 0.1 s long: (1) y_CONF, (2) Ratings_DEC, (3) prestimulus alpha power,
#    (4) accuracy 1/0, (5) unmodulated, valid and missed trials; locked to the response, 0.1 s:
#    (6) RT; locked to the rating prompt: (7) ratings, 0.1 s (called Ratings_RAT in the code), (8) a
#    boxcar as long as the subject's active rating, (9) unmodulated, 0.1 s; (10) a boxcar for the
#    rest breaks. Motion parameters are added.
#
# M7 Thresholds and location. Voxels with |Z| >= 2.57 in clusters of at least 162 voxels (Methods,
#    Resampling procedure). The deposited maps have the byte size of a 91 x 109 x 91 float volume, so
#    the 162 voxels are counted on the 2 mm MNI grid. The paper's own cluster size is used; the 200
#    permutations are not repeated for the main outcome. A region with a printed peak is "found"
#    when a cluster of the right sign that passes the threshold has a voxel within 8 mm of that peak.
#    The paper gives no margin for location. 8 mm is this file's, set to the smoothing kernel. Where
#    the paper names a region without coordinates, the region is taken from the Harvard-Oxford
#    atlas that comes with FSL (the paper names no atlas).
#    For a table of peaks, this file calls the pattern reproduced when at least three quarters of the
#    listed peaks are found, and partially reproduced when at least half are. The paper gives no such
#    rule.
#
# M8 Alpha power (Methods, Single-trial power analysis). 8 to 12 Hz power from -500 to -100 ms,
#    multitaper (FieldTrip), two Slepian tapers, +/- 4 Hz smoothing, at the occipitoparietal sensor
#    with the highest overall alpha power, in dB.
#
# M9 Percentage bend correlation (Wilcox, 1994), named by the paper for the model fits and for Figure
#    3D. Bend constant 0.2, a standard choice, as the paper gives none.
#
# TOLERANCES. 10% of the reported value unless a claim says otherwise. The SDs printed with the group
# means are spreads between subjects, not the uncertainty of a mean, and the same subjects are used
# again, so the smaller of the SD and 10% is taken.
#
# DETAILS THE PAPER LEAVES OPEN, cited by the criteria. Where a claim cites one, each of its
# readings is run.
# O1 Correlation type for "R" over trials. (a) Pearson; (b) Spearman. The t-test can be on (i) the R
#    values or (ii) their Fisher z.
# O2 "Three highest and three lowest ratings" of each subject. (a) ratings 7 to 9 and 1 to 3 of the
#    scale; (b) the three highest and three lowest ratings that the subject used.
# O3 Penalty of the logistic regression. None is mentioned. (a) no penalty; (b) a small ridge
#    penalty, only as large as needed for the fit to converge.
# O4 From samples to one value per trial. Equation 1 gives y at each time sample. (a) every sample
#    of the window is a training example and a trial's y is the mean of y over the window; (b) the
#    EEG is averaged over the window first. The Methods' "combination of EEG sensor linear weights"
#    for a window fits both.
# O5 The peak window. (a) the 60 ms window ends at least 100 ms before the subject's mean RT; (b) its
#    centre does. Windows centred before stimulus onset are not candidates (the paper gives no
#    lower limit; the component is described as following the stimulus).
# O6 Number of BCG components per subject. Only the mean, 1.8, is given. Matters only if the
#    dataset's EEG still has the BCG. (a) two for every subject; (b) for each subject, the number
#    from 1 to 3 with the highest peak Az, as the paper "relied on the single-trial classifiers".
# O7 The test for differences between confidence groups is not named. (a) paired t-tests over
#    subjects, as the paper uses for alpha power; (b) the same with Bonferroni correction for two
#    comparisons.
# O8 Out-of-sample y of Medium trials, which are in no training set. (a) weights trained on all High
#    and Low trials; (b) the mean of y over the leave-one-out weights.
# O9 Trials before the current one in the autocorrelation. (a) the five preceding presented trials
#    in the same run, all of them valid; (b) the five preceding valid trials in the same run; (c) as b
#    over the two runs joined. R2 is the ordinary one (adjusted R2 is shown as a variant).
# O10 GLM amplitudes. (a) y_CONF, ratings, alpha and RT demeaned over valid trials of the run; (b) as
#    a, and also scaled to unit SD; (c) as they are. No orthogonalisation, as the paper relies on
#    each regressor's unique variance.
# O11 "Active behavioural engagement in confidence rating". (a) from the rating prompt to the
#    confidence response; (b) from the first to the last button press of the rating; (c) the whole 3 s
#    if neither time is in the dataset.
# O12 Temporal derivatives. Not mentioned, so (a) none; (b) one for each regressor.
# O13 Occipitoparietal sensors. (a) O and PO sites; (b) O, PO and P sites. The dB baseline is not
#    given either. The mean over the subject's trials is used, and it cannot change the order of
#    trials within a subject.
# O14 Model details. The paper gives no response deadline and no lower bound for the accumulators,
#    so neither is used. A 1.5 s limit on simulated RTs is shown as a variant. The random seed is
#    free, so the fit is repeated with at least 10 seeds and the median result is the outcome.
# Standard choices, not expected to change an outcome: FSL's prewhitening, 26-neighbour clusters,
# the seed of trial removals.
#
# INCONSISTENT IN THE PAPER.
# - The selected window is 271 +/- 162 ms before the mean RT in the Figure 2A legend and 287 ms (SD
#   171) in the Methods. 994 - 708 is 286.
# - Results lists the amygdala/hippocampus among regions rising with confidence in the decision
#   phase. Supplementary Table 1 does not. The table is followed.
# - Results names the anterior insula/frontal operculum for the negative effect in the decision phase.
#   Supplementary Table 1 has only an inferior frontal peak there, at [50 16 2].
#
# NOT GIVEN A CLAIM. The VMPFC BOLD time course (Figure 5, "for illustration purposes only"); the 162
# voxel limit (a method); the likeness of the EEG component to the authors' 2015 study (other data).
schema_version: 2
dataset:
  archive: openneuro
  id: ds002739
paper: doi:10.7554/elife.38293
claims:
- id: link-design
  kind: link
  statement: The dataset holds the 24 analysed subjects of the paper, each with two runs of 160
    trials, simultaneous EEG and fMRI, and about 4% invalid trials.
  source: Methods, Participants; Methods, Main task, paragraphs 2 and 3; Methods, EEG data
    acquisition; Methods, MRI data acquisition
  quote: All results presented here are based on the remaining 24 subjects ... This resulted in a
    total fraction of .04 (.02 and. 02, respectively) of trials being discarded ... Subjects
    performed two experimental blocks of 160 trials each, corresponding to two separate fMRI runs
  criterion: A check of the dataset for the registry, not a finding of the paper. The link holds
    (reproduced) when there are 24 subjects with two runs of 160 trials, EEG of 64 scalp channels and
    fMRI for both runs, the fraction of trials lacking a choice or a rating rounds to between .03
    and .05 (a margin of one unit of the printed precision, this file's), and ages, if given,
    lie between 20 and 32. Partially reproduced when the subjects agree but up to three runs
    lack a data type or have another number of trials.
- id: link-dryad-behaviour
  kind: link
  statement: The dataset's subjects are those of the per-subject values the authors deposited at
    Dryad, trial by trial.
  source: Data availability; header comment of plot_code_Sep2018.m in doi:10.5061/dryad.3dn0045
  data: with_inputs
  criterion: A check for the registry, not a finding of the paper. DATA.mat at Dryad (same file at
    Zenodo record 4976944) holds accuracy, ratings and RT per trial for 24 subjects, by its code's
    header. Subjects are matched by content, as the order may differ. The link holds (reproduced)
    when each of the 24 deposited subjects has the same sequence of accuracy and ratings as exactly
    one subject of the dataset over valid trials, partially reproduced when 12 to 23 do. Which
    trials are left out of DATA.mat is reported. If it holds, the deposited y_CONF can be compared
    with the recomputed one as a variant.
- id: behaviour-rt-accuracy
  statement: On average subjects respond 994 ms after stimulus onset (SD 172 ms) and are correct on
    75% of trials (SD 5.2%).
  source: Results, Behaviour, paragraph 1
  quote: We found that on average, subjects indicated their direction decision 994 ms (SD = 172 ms)
    after stimulus onset and performed correctly on 75% (SD = 5.2%) of the trials
  expected:
  - quantity: mean over subjects of the mean response time
    value: 994
    tolerance: 99.4
    unit: ms
  - quantity: mean over subjects of the percentage of correct trials
    value: 75
    tolerance: 5.2
    unit: percent
  criterion: Trials as in M1. The mean per subject, then over the 24 subjects. For accuracy the
    printed SD is the tolerance, as it is smaller than 10%. Reproduced when both means are within
    tolerance. The SDs are reported.
- id: fig1b-full-scale
  statement: Subjects tend to use the whole 9-point confidence scale, so that confidence varies from
    trial to trial although the stimulus strength is constant.
  source: Figure 1B; Results, Behaviour, paragraph 1
  quote: In providing behavioural confidence reports, subjects tended to employ the entire rating
    scale, showing that subjective confidence varied from trial-to-trial despite perceptual evidence
    remaining constant throughout the task
  criterion: Trial counts per rating and subject, as in Figure 1B (the code counts the trials at each
    rating from 1 to 9). The paper gives no measure of "tended to". This file reads it as
    more than half. Reproduced when more than 12 of the 24 subjects used all nine ratings at least
    once; partially reproduced when not, but more than 12 used at least eight.
- id: fig1c-confidence-accuracy
  statement: Confidence ratings correlate positively with choice accuracy within subjects (mean R =
    0.30).
  source: Figure 1C; Results, Behaviour, paragraph 2
  quote: we found a positive correlation with accuracy (subject-averaged R = 0.30; one-sample t-test,
    t(23) = 13.9, p<0.001)
  expected:
    quantity: subject-averaged R between rating and accuracy
    value: 0.30
    tolerance: 0.03
  statistics:
  - test: one-sample t-test
    statistic: t(23) = 13.9
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: Per subject, the correlation over trials of rating (1 to 9) with accuracy (1 or 0), M1,
    in the readings of O1. Reproduced when the mean R is within tolerance and the t-test gives R above 0 at p <
    0.05; partially reproduced when only the test holds.
- id: fig1d-confidence-rt
  statement: Confidence ratings correlate negatively with response time within subjects (mean R =
    -0.27).
  source: Figure 1D; Results, Behaviour, paragraph 2
  quote: a negative correlation with response time (subject-averaged R = −0.27; one-sample t-test,
    t(23) = −7.8, p<0.001)
  expected:
    quantity: subject-averaged R between rating and response time
    value: -0.27
    tolerance: 0.027
  statistics:
  - test: one-sample t-test
    statistic: t(23) = -7.8
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: Per subject, the correlation over trials of rating with RT, M1, in the readings of O1.
    Reproduced when the mean R is within tolerance and the t-test gives R below 0 at p < 0.05;
    partially reproduced when only the test holds.
- id: ratings-autocorrelation
  statement: The ratings of the preceding five trials explain only a small part of the variance of
    the current rating (mean R2 = 0.07).
  source: Results, Behaviour, paragraph 3
  quote: we performed a serial autocorrelation regression analysis on a single subject basis, which
    predicted confidence ratings on the current trial from ratings given on the immediately
    preceding five trials. On average, this model accounted for only a minimal fraction of the
    variance in confidence ratings (subject-averaged R 2 = 0.07)
  expected:
    quantity: subject-averaged R2 of the five-lag regression of ratings
    value: 0.07
    tolerance: 0.007
  criterion: Per subject, a linear regression of the rating on the ratings of the five preceding
    trials (five predictors and an intercept), with the readings of O9; R2 averaged over subjects.
    Reproduced when the mean is within tolerance under one reading.
- id: ratings-identical-blocks
  statement: Ratings of the same stimulus in the two blocks are not correlated (mean R = 0.02), so
    the details of the stimulus do not explain confidence.
  source: Results, Behaviour, paragraph 3
  quote: we compared subjects’ confidence reports on the two experimental blocks (consisting of
    identical sequences of random-dot kinematograms), and found no significant correlation between
    these (subject-averaged R = 0.02, one-sample t-test, p=0.44)
  statistics:
  - test: one-sample t-test
    p: 0.44
    n: 24 subjects
  criterion: A claim of absence, judged on the paper's test. Per subject, the correlation of ratings
    between trial k of run 1 and trial k of run 2 (the sequences are identical), over pairs where both
    trials are valid; one-sample t-test of the R values against 0. The main result uses Pearson R
    without transformation; the other forms in O1 are variants. Reproduced when p > 0.05, not
    reproduced when p < 0.05. The mean R is reported beside 0.02.
- id: fig2a-peak-time
  statement: Discrimination of High from Low confidence in the stimulus-locked EEG peaks on average
    708 ms after stimulus onset (SD 162 ms), before the response.
  source: Figure 2A; Results, EEG-derived measure of confidence, paragraph 4; Methods, Simultaneous
    EEG-fMRI analysis, paragraph 1
  quote: We found that discrimination performance (Az) between the two confidence trial groups peaked,
    on average, 708 ms after stimulus onset (SD = 162 ms
  expected:
    quantity: mean over subjects of the time of peak pre-response Az (window centre)
    value: 708
    tolerance: 70.8
    unit: ms
  criterion: M2, M3 and M4, with the readings of O2 to O6. The window centre is the time, as the
    code's header says. Reproduced when the mean peak time is within tolerance and, at the peak, the
    subjects' Az exceeds 0.5 on average. The number of subjects whose peak Az passes the paper's
    label-shuffling threshold (500 shuffles, p < 0.01; Methods, Single-trial EEG analysis,
    paragraph 3), the SD, and the mean distance from the mean RT (271 or 287 ms in the paper) are
    reported.
- id: fig2a-topography
  statement: The scalp map of the confidence component is diffuse and includes several centroparietal
    electrodes.
  source: Figure 2A, inset; Results, fMRI correlates of confidence, paragraph 7 (after the Figure 5
    supplements)
  quote: the scalp map associated with our confidence discriminating EEG component showed a diffused
    topography including contributions from several centroparietal electrode sites
  criterion: The forward model a = Xy/(y'y) (equation 2) at each subject's peak window, normalised
    and averaged over subjects (Figure 2A legend). How it is normalised is not said. The readings are
    division by (a) the vector's norm and (b) its largest absolute value. The paper gives no measure
    of "contributions". This file counts the centroparietal sites (C, CP and P rows) among the
    quarter of electrodes with the largest absolute mean weight. Reproduced when at least three
    are there, not reproduced when none is, partially reproduced otherwise. The map is shown.
  depends_on:
  - fig2a-peak-time
- id: fig2s1-rating-locked
  statement: Confidence is poorly discriminated in EEG locked to the rating prompt.
  source: Figure 2, figure supplement 1
  quote: Accordingly, poor confidence discrimination can be observed during this stage of the trial
  criterion: The decoder of M4 on EEG locked to the onset of the rating prompt, windows centred from
    -100 to 1000 ms (axis of the figure in the code). The baseline for these epochs is not given. The
    readings are (a) the 100 ms before the stimulus and (b) the 100 ms before the prompt. The paper
    gives no test. "Poor" is read as lower than for stimulus-locked data. Reproduced
    when the highest value of the subject-averaged Az curve is lower than that of the
    stimulus-locked curve (Figure 2A). Both curves are shown.
  depends_on:
  - fig2a-peak-time
- id: fig2b-medium-between
  statement: Component amplitudes of Medium-confidence trials, not used to train the decoder, lie
    between those of Low and High trials and differ from both.
  source: Figure 2B; Results, EEG-derived measure of confidence, paragraph 5
  quote: found that the mean component amplitudes for Medium-confidence trials were situated between,
    and significantly different from, those in the High- and Low-confidence trial groups (both
    p<0.001
  statistics:
  - about: Medium against High
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  - about: Medium against Low
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: Mean y_CONF (M4) per subject and group (M3), compared over subjects with the tests of O7.
    Reproduced when Low < Medium < High in the means and both differences have p < 0.05; partially
    reproduced when the order holds and one does.
  depends_on:
  - fig2a-peak-time
- id: fig2s2-medium-between-out-of-sample
  statement: The graded difference between Low, Medium and High trials remains with component
    amplitudes obtained fully out of sample.
  source: Figure 2, figure supplement 2; Results, EEG-derived measure of confidence, paragraph 5
  quote: we also repeated the above comparisons using fully out-of-sample discriminant component
    amplitudes obtained from our leave-one-out cross-validation procedure (see Materials and
    methods), and found that differences remained significant (both p<0.001
  statistics:
  - about: Medium against High, out of sample
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  - about: Medium against Low, out of sample
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: As fig2b-medium-between, with leave-one-trial-out y for High and Low trials and the
    readings of O8 for Medium trials.
  depends_on:
  - fig2a-peak-time
- id: out-of-sample-agreement
  statement: Out-of-sample component amplitudes correlate highly with those from the full fit (mean R
    = .93).
  source: Methods, Single-trial EEG analysis, paragraph 3
  quote: these out-of-sample y values were highly correlated with the y values resulting from the
    original High- vs. Low-confidence discrimination described above (subject-averaged R=.93)
  expected:
    quantity: subject-averaged R between out-of-sample and original y
    value: 0.93
    tolerance: 0.093
  criterion: At each subject's peak window (M4), the correlation (O1) over the High and Low trials,
    which are the trials the sentence names. Reproduced when the mean is within tolerance (at most 1).
  depends_on:
  - fig2a-peak-time
- id: fig2c-component-predicts-accuracy
  statement: Component amplitudes are positively related to choice accuracy from trial to trial.
  source: Figure 2C; Results, EEG-derived measure of confidence, paragraph 6
  quote: We found that component amplitudes were positively correlated with decision accuracy
    (one-sample t-test on logistic regression coefficients, t(23)=8.6, p<0.001
  statistics:
  - test: one-sample t-test on logistic regression coefficients
    statistic: t(23) = 8.6
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: Per subject, a logistic regression of accuracy (1 or 0) on y_CONF over all valid trials;
    one-sample t-test of the 24 slopes against 0. The paper does not say whether y_CONF was
    scaled first. The readings are (a) as it is and (b) z-scored within subject. Reproduced when the
    mean slope is positive with p < 0.05.
  depends_on:
  - fig2a-peak-time
- id: fig2d-correct-above-error
  statement: Component amplitudes are higher on correct than on error trials.
  source: Figure 2D; Results, EEG-derived measure of confidence, paragraph 6
  quote: were consistently higher for correct vs. incorrect responses across subjects (t(23)=7.58,
    p<0.001
  statistics:
  - test: t-test, correct against error
    statistic: t(23) = 7.58
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: Mean y_CONF of correct and of error trials per subject (as in the code), compared by a
    paired t-test, which the 23 degrees of freedom imply. Reproduced when correct is higher with p <
    0.05. The number of subjects showing the difference is reported.
  depends_on:
  - fig2a-peak-time
- id: fig2e-correct-trials-only
  statement: Medium-confidence trials still differ from Low and High trials in component amplitude
    when only correct trials are used.
  source: Figure 2E; Results, EEG-derived measure of confidence, paragraph 6
  quote: we compared component amplitudes for Medium-confidence against High-/Low-confidence using
    only trials associated with correct responses, and showed that differences between these trial
    groups remained significant (both p<0.001
  statistics:
  - about: Medium against High, correct trials
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  - about: Medium against Low, correct trials
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: As fig2b-medium-between, on correct trials, with the same decoder (the code selects
    correct trials from the same y_CONF).
  depends_on:
  - fig2a-peak-time
- id: error-trials-only
  statement: The same graded pattern across confidence groups is found on error trials alone.
  source: Results, EEG-derived measure of confidence, paragraph 6
  quote: The same pattern was found when repeating the analysis separately on error trials (both
    p<0.001)
  statistics:
  - about: Medium against High, error trials
    p: 0.001
    p_relation: "<"
  - about: Medium against Low, error trials
    p: 0.001
    p_relation: "<"
  criterion: As fig2b-medium-between, on error trials, with the same decoder. A subject with no error
    trial in a group is left out of that comparison, and this is reported.
  depends_on:
  - fig2a-peak-time
- id: component-stimulus-duration
  statement: Component amplitude correlates only weakly with how long the stimulus was shown (mean R =
    -.15).
  source: Results, EEG-derived measure of confidence, paragraph 7
  quote: we found that this correlation was weak (subject-averaged R = -.15), suggesting that our
    classification results could not have been solely driven by this factor
  expected:
    quantity: subject-averaged R between stimulus duration and y_CONF
    value: -0.15
    tolerance: 0.015
  criterion: Stimulus duration is the RT, cut at 1.2 s, when the dots went off (Methods, Main task,
    paragraph 1). Correlation over trials per subject (O1), averaged. Reproduced when within
    tolerance under one reading. Partially reproduced when it is outside but negative and weaker than
    the -0.27 found between ratings and RT.
  depends_on:
  - fig2a-peak-time
- id: component-autocorrelation
  statement: The component amplitudes of the preceding five trials explain only a small part of the
    variance of the current one (mean R2 = 0.03).
  source: Results, EEG-derived measure of confidence, paragraph 8
  quote: We found that this model only explained a small fraction of the variance in component
    amplitudes (subject-averaged R 2 = 0.03)
  expected:
    quantity: subject-averaged R2 of the five-lag regression of y_CONF
    value: 0.03
    tolerance: 0.005
  criterion: As ratings-autocorrelation, on y_CONF, with the readings of O9. The tolerance is half a unit
    of the printed precision, as 10% would be finer than the paper prints. Reproduced when within
    tolerance under one reading.
  depends_on:
  - fig2a-peak-time
- id: fig2f-alpha-no-effect
  statement: Component amplitudes do not differ between trials of high and low prestimulus alpha
    power.
  source: Figure 2F; Results, EEG-derived measure of confidence, paragraph 9
  quote: we separated trials into High vs. Low alpha power groups, individually for each subject, and
    compared the corresponding average discriminant component amplitudes. We found that these did not
    differ significantly between the two groups (paired t-test, p=0.19
  statistics:
  - test: paired t-test
    p: 0.19
    n: 24 subjects
  criterion: A claim of absence, judged on the paper's test. Alpha power per trial by M8, main result
    with sensors O13 a, and O13 b as a variant. Trials sorted by power and split in two halves
    (the code puts the lower half, rounded down, in Low). Paired t-test over subjects of mean
    y_CONF. Reproduced when p > 0.05, not reproduced when p < 0.05. The mean difference is reported.
  depends_on:
  - fig2a-peak-time
- id: component-identical-blocks
  statement: Component amplitudes for the same stimulus in the two blocks are not correlated (mean R =
    0.02).
  source: Results, EEG-derived measure of confidence, paragraph 9
  quote: discriminant component amplitudes for the two identical-stimulus experimental blocks were not
    significantly correlated (subject-averaged R = 0.02; one-sample t-test, p=0.39)
  statistics:
  - test: one-sample t-test
    p: 0.39
    n: 24 subjects
  criterion: A claim of absence, judged on the paper's test, as in ratings-identical-blocks, on y_CONF.
    Reproduced when p > 0.05, not reproduced when p < 0.05. The mean R is reported.
  depends_on:
  - fig2a-peak-time
- id: fig2g-repeat-same-direction
  statement: When the next stimulus moves in the same direction, a choice is more likely to be repeated
    after a trial with a high component amplitude than after one with a low amplitude.
  source: Figure 2G; Results, Confidence-dependent influences on behaviour, paragraph 1; Methods,
    Assessing the influence of neural confidence on behaviour
  quote: we found a positive relationship between y CONF and P REPEAT if stimulus motion on the
    immediately subsequent trial was in the same direction as in the current trial (F(2,46)=5.89,
    p=.005, with post-hoc tests showing a significant difference in P REPEAT following Low vs. High y
    CONF trials, p=.015, Bonferroni corrected)
  statistics:
  - about: effect of y_CONF bin on the probability of repeating the choice
    test: one-way repeated measures ANOVA
    statistic: F(2,46) = 5.89
    p: 0.005
    n: 24 subjects
  - about: Low against High y_CONF
    test: post-hoc test
    p: 0.015
    corrected: Bonferroni
    n: 24 subjects
  criterion: Per subject, y_CONF in three equal bins. Within each bin the excess of correct or error
    trials is removed at random, 500 times, and the probability that the next choice is the same is
    averaged over the 500 draws (Methods). One-way repeated measures ANOVA over bins, then paired
    t-tests with Bonferroni correction for three pairs (the post-hoc test is not named). Open, with
    readings. The bins are made (a) over all valid trials or (b) over the trials followed by the same
    direction only. A pair is (i) two adjacent presented trials of a run, both valid, or (ii) two
    consecutive valid trials of a run. Reproduced when the ANOVA has p < 0.05 and High exceeds
    Low with corrected p < 0.05; partially reproduced when only the ANOVA holds with High above Low.
  depends_on:
  - fig2a-peak-time
- id: repeat-no-overall-effect
  statement: Over all trials, component amplitude has no significant link with repeating the choice on
    the next trial.
  source: Results, Confidence-dependent influences on behaviour, paragraph 1
  quote: we observed no overall significant links between y CONF and subsequent choice behaviour when
    considering the entire data set
  criterion: A claim of absence, judged on the ANOVA of fig2g-repeat-same-direction over all pairs of
    trials, whatever the next direction, with adjacent valid pairs (reading i). Reproduced when p
    > 0.05, not reproduced when p < 0.05. Reading ii is a variant. The paper prints no statistic.
  depends_on:
  - fig2a-peak-time
- id: repeat-no-effect-opposite-direction
  statement: Component amplitude does not affect repeating or switching the choice when the motion
    direction changes between the two trials.
  source: Results, Confidence-dependent influences on behaviour, paragraph 2
  quote: we did not find any modulatory effect of y CONF on choice repetition/alternation behaviour
    when motion on the current trial was in the opposite direction from that of the previous trial
  criterion: A claim of absence, judged on the ANOVA of fig2g-repeat-same-direction over pairs whose
    directions differ, with bins over all valid trials (reading a) and adjacent valid pairs (reading
    i). Reproduced when p > 0.05, not reproduced when p < 0.05. The other readings are variants. The
    paper prints no statistic.
  depends_on:
  - fig2a-peak-time
- id: fig3b-model-accuracy
  statement: The race model's accuracy correlates with the subjects' accuracy (R = 0.76).
  source: Figure 3B; Results, Dynamic model of decision making, paragraph 2
  quote: "Overall, we found that this model provided a good fit to the behavioural data (Accuracy: R =
    0.76, p<0.001"
  expected:
    quantity: percentage bend correlation over subjects of observed and model accuracy
    value: 0.76
    tolerance: 0.076
  statistics:
  - test: percentage bend correlation
    statistic: R = 0.76
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  criterion: M5, M9 and O14. Reproduced when R is within tolerance and p < 0.05; partially
    reproduced when only p < 0.05 with R positive.
- id: fig3c-model-rt
  statement: The race model reproduces each subject's response time distribution (mean R = 0.965 over
    quantiles).
  source: Figure 3C; Figure 3, figure supplements 1 and 2; Results, Dynamic model of decision making,
    paragraph 2
  quote: "RT: subject-averaged R = 0.965, all p<=0.0016"
  expected:
    quantity: subject-averaged correlation of observed and model RT quantiles
    value: 0.965
    tolerance: 0.0965
  statistics:
  - about: largest p over subjects (printed as p<=0.0016)
    test: percentage bend correlation
    statistic: subject-averaged R = 0.965
    p: 0.0016
    p_relation: "<"
    n: 24 subjects
  criterion: M5, M9 and O14. Per subject, the correlation of observed with model RT quantiles for
    correct and error responses (Methods, Modelling decision confidence, last paragraph), at 10, 30,
    50, 70 and 90% (Figure 3C legend and code). Correct and error quantiles are taken as one set of
    ten pairs, as one R per subject is reported. Error RTs positive, as in the code for these
    quantiles. Reproduced when the mean R is within tolerance (at most 1) and every subject has p <
    0.05; partially reproduced when only the mean is.
- id: fig3d-model-neural-confidence
  statement: Subjects with a larger difference in neural confidence between correct and error trials
    also have a larger one in the model's confidence (R = .48).
  source: Figure 3D; Results, Dynamic model of decision making, paragraph 3
  quote: subjects who showed stronger difference in y CONF between correct and error trials also showed
    a higher difference in Δe, R=.48, p=.019, robust correlation coefficient obtained using the
    percentage bend correlation analysis
  expected:
    quantity: percentage bend correlation over subjects of the correct minus error differences in
      y_CONF and delta-e
    value: 0.48
    tolerance: 0.048
  statistics:
  - test: percentage bend correlation
    statistic: R = .48
    p: 0.019
    n: 24 subjects
  criterion: Per subject, mean y_CONF on correct minus error trials, and mean delta-e on correct minus
    error simulated trials of the best model (M5, as in the code). M9 and O14. Reproduced when R is
    within tolerance and p < 0.05; partially reproduced when R is positive with p < 0.05 but outside
    tolerance.
  depends_on:
  - fig2a-peak-time
  - fig3b-model-accuracy
- id: mediation
  statement: Over subjects, neural confidence mediates the link between the model's confidence and the
    reported ratings, each as the difference between correct and error trials.
  source: Results, Exploratory mediation analysis, paragraph 2; Methods, Exploratory mediation analysis
  quote: "we found that: 1) Δe DIFF was a significant predictor of y CONF_DIFF (p=.01), 2) y CONF_DIFF
    reliably predicted Ratings DIFF after accounting for the effect of predictor Δe DIFF (p<.001), and
    3) the indirect effect of y CONF_DIFF , defined as the coefficient product of effects 1) and 2),
    was also significant (p=.004)"
  statistics:
  - about: delta-e difference predicts y_CONF difference
    test: bootstrap test, 5000 samples
    p: 0.01
    n: 24 subjects
  - about: y_CONF difference predicts ratings difference, given delta-e difference
    test: bootstrap test, 5000 samples
    p: 0.001
    p_relation: "<"
    n: 24 subjects
  - about: indirect effect
    test: bootstrap test, 5000 samples
    p: 0.004
    n: 24 subjects
  criterion: Three-variable path model with linear regressions, predictor delta-e difference, mediator
    y_CONF difference, outcome ratings difference, and 5000 bootstrap samples of subjects (Methods; M3
    toolbox). The type of bootstrap p-value is not given. The readings are (a) bias-corrected and (b)
    percentile. O14 for the model. Reproduced when all three effects are positive with p < 0.05, the
    three conditions the Methods set; not reproduced when the indirect effect is not significant;
    partially reproduced otherwise.
  depends_on:
  - fig3d-model-neural-confidence
- id: ycon-rating-correlation
  statement: Component amplitudes are only moderately correlated with reported confidence (mean R =
    .39, SD .07).
  source: Results, fMRI correlates of confidence, paragraph on fMRI correlates of EEG-derived
    confidence signals
  quote: these signals were only moderately correlated with reported confidence (subject-averaged
    R=.39, SD=.07)
  expected:
    quantity: subject-averaged R between y_CONF and rating
    value: 0.39
    tolerance: 0.039
  criterion: Over all valid trials of each subject, Medium included, ratings from 1 to 9 (O1).
    Reproduced when the mean is within tolerance under one reading. The SD is reported.
  depends_on:
  - fig2a-peak-time
- id: fig4a-ratings-positive-decision
  statement: In the decision phase the BOLD response rises with reported confidence in the striatum,
    lateral orbitofrontal cortex, anterior cingulate, right anterior middle frontal gyrus and visual
    areas.
  source: Figure 4A; Supplementary file 1A (Supplementary Table 1); Results, fMRI correlates of
    behavioural confidence reports
  quote: We found that the BOLD response increased with reported confidence in the striatum, lateral
    orbitofrontal cortex (OFC), the ventral anterior cingulate cortex (ACC) ... as well as the right
    anterior middle frontal gyrus, amygdala/hippocampus, and visual association areas
  statistics:
  - about: clusters with Z above 2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: GLM of M6, regressor Ratings_DEC, positive effect, thresholds and location by M7, readings
    O10 to O12. Peaks of Supplementary Table 1, 12 in all, are [-10 4 -10], [12 4 -10], [-28 46 -8],
    [32 38 -6], [2 36 6], [-42 -68 -10], [48 -82 8], [40 62 10], [-28 -18 2], [4 -102 8], [22 -46
    -22] and [54 -46 -16]. Reproduced when at least 9 are found, partially reproduced for 6 to 8, not
    reproduced below 6. The amygdala/hippocampus, in the text but not in the table, is reported
    apart.
  depends_on:
  - fig2a-peak-time
- id: ratings-negative-decision
  statement: In the decision phase the BOLD response rises as reported confidence falls in the right
    supplementary motor area, dorsomedial prefrontal cortex and right inferior frontal gyrus.
  source: Supplementary file 1A (Supplementary Table 1); Results, fMRI correlates of behavioural
    confidence reports
  quote: Negative activations (i.e., regions showing increasing BOLD response with decreasing reported
    confidence) were found in the right supplementary motor area, dorsomedial prefrontal cortex, right
    inferior frontal gyrus (IFG), anterior insula/frontal operculum
  statistics:
  - about: clusters with Z below -2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: As fig4a-ratings-positive-decision, negative effect. The 5 peaks are [14 12 64], [-6 12
    52], [50 16 2], [50 4 46] and [-44 2 38]. Reproduced when at least 4 are found, partially
    reproduced for 3, not reproduced below 3.
  depends_on:
  - fig2a-peak-time
- id: fig4b-ratings-negative-rating-phase
  statement: In the rating phase the BOLD response rises as reported confidence falls in a wide network
    with the rostrolateral prefrontal cortex, frontal gyri, angular gyrus, precuneus and posterior
    cingulate cortex.
  source: Figure 4B; Supplementary file 1B (Supplementary Table 2); Results, fMRI correlates of
    behavioural confidence reports, second paragraph
  quote: we found negative correlations with confidence ratings in extended networks ... which included
    regions of the rostrolateral prefrontal cortex (bilateral, right lateralised), middle frontal
    gyrus, superior frontal gyrus (extending along the cortical midline and into the medial prefrontal
    cortex), orbital regions of the IFG, angular gyrus, precuneus, posterior cingulate cortex (PCC),
    and regions of the occipital and middle temporal cortices
  statistics:
  - about: clusters with Z below -2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: GLM of M6, the ratings regressor locked to the rating prompt, negative effect, M7,
    readings O10 to O12. The 25 peaks of Supplementary Table 2 are [-58 -56 34], [60 -54 36], [24 58
    26], [-20 52 26], [-44 24 -8], [42 22 -6], [44 20 42], [-40 20 42], [0 42 34], [-50 22 6], [58 30
    8], [-2 -68 38], [-38 -62 -22], [-2 -26 32], [50 2 -34], [10 -10 2], [-12 -10 6], [-2 -80 0], [16
    -90 2], [-12 -92 2], [56 -34 -12], [-54 -30 -8], [28 -90 -10], [44 -74 20] and [-40 -88 20].
    Reproduced when at least 19 are found, partially reproduced for 13 to 18, not reproduced below 13.
  depends_on:
  - fig2a-peak-time
- id: ratings-positive-rating-phase
  statement: In the rating phase the BOLD response rises with reported confidence in the striatum,
    amygdala/hippocampus and motor cortices.
  source: Supplementary file 1B (Supplementary Table 2); Results, fMRI correlates of behavioural
    confidence reports, second paragraph
  quote: positive correlations were observed in the striatum and amygdala/hippocampus, as well as motor
    cortices
  statistics:
  - about: clusters with Z above 2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: As fig4b-ratings-negative-rating-phase, positive effect. The 5 peaks are [28 -10 -14],
    [-28 -12 -12], [-22 18 2], [-38 -10 70] and [38 -14 70]. Reproduced when at least 4 are found,
    partially reproduced for 3, not reproduced below 3.
  depends_on:
  - fig2a-peak-time
- id: fig5-vmpfc
  statement: The BOLD response in the ventromedial prefrontal cortex rises with the EEG-derived
    confidence signal in the decision phase, over and above reported confidence.
  source: Figure 5; Results, fMRI correlates of EEG-derived confidence signals, second paragraph
  quote: This EEG-informed fMRI analysis revealed a large cluster in the ventromedial prefrontal cortex
    (VMPFC, peak MNI coordinates [−8 40 – 14]), extending into the subcallosal region and ventral
    striatum ... where the BOLD response correlated positively with the EEG-derived confidence
    discriminating component
  statistics:
  - about: clusters with Z above 2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: GLM of M6 with all ten regressors, regressor y_CONF, positive effect, M7, readings O10 to
    O12. Reproduced when the region with peak [-8 40 -14] is found. Not reproduced otherwise. The
    cluster's size, its own peak, its distance from the paper's, and whether it reaches the
    subcallosal cortex and ventral striatum are reported.
  depends_on:
  - fig2a-peak-time
- id: fig5-precentral
  statement: A smaller cluster in the right precentral gyrus also rises with the EEG-derived confidence
    signal.
  source: Figure 5; Results, fMRI correlates of EEG-derived confidence signals, second paragraph
  quote: and a smaller cluster in the right precentral gyrus (peak MNI coordinates [30 -20 64]), where
    the BOLD response correlated positively with the EEG-derived confidence discriminating component
  statistics:
  - about: clusters with Z above 2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: As fig5-vmpfc, for the peak [30 -20 64]. Whether the cluster is smaller than the VMPFC
    cluster is reported.
  depends_on:
  - fig2a-peak-time
- id: vmpfc-not-in-ratings
  statement: Reported confidence does not reach significance in the VMPFC cluster in the decision
    phase, even when the EEG regressor is left out of the model.
  source: Results, fMRI correlates of confidence, paragraph after the Figure 5 supplements
  quote: correlation of the Ratings DEC regressor with activity in the relevant VMPFC cluster
    (including in a supplementary GLM analysis whereby the y CONF regressor was removed) failed to
    pass statistical thresholding
  criterion: A claim of absence, judged on the paper's threshold (M7), in two models, that of M6 and the
    same without y_CONF. Amplitudes demeaned (O10 a), no derivatives (O12 a), other readings as
    variants. Reproduced when, in both models, no cluster of the positive Ratings_DEC effect that
    passes the threshold overlaps the VMPFC cluster of fig5-vmpfc (if that is not found, an 8 mm
    sphere at [-8 40 -14]). Not reproduced when one does in either model. The highest Z and the
    number of overlapping voxels are reported.
  depends_on:
  - fig5-vmpfc
- id: fig5s1-pcc-without-ratings
  statement: When reported confidence in the decision phase is left out of the model, the EEG-derived
    signal also explains activity in the precuneus and posterior cingulate cortex, which it does not in
    the full model.
  source: Figure 5, figure supplement 1; Results, fMRI correlates of confidence, paragraph on the control
    GLM without Ratings_DEC
  quote: we ran a separate control GLM analysis where the confidence ratings regressor (Ratings DEC )
    was removed, and found that with this model the y CONF regressor explained additional variability of
    the BOLD signal within several regions, including precuneus/PCC regions of the parietal cortex
  criterion: GLM of M6 without Ratings_DEC, regressor y_CONF, positive effect, M7, readings O10 to O12.
    No coordinates are given, so the region is the posterior cingulate and precuneus of the atlas in
    M7. Reproduced when a cluster that passes the threshold has voxels there and none does in the full
    model (figure legend); partially reproduced when both models have one.
  depends_on:
  - fig5-vmpfc
- id: rating-phase-no-vmpfc
  statement: Locked to the rating phase, the EEG-derived signal does not correlate with activity in the
    VMPFC.
  source: Results, fMRI correlates of confidence, last paragraph; Figure 5, figure supplement 2
  quote: We found no correlation with y CONF in the VMPFC, suggesting confidence-related activation in
    this region was specific to the earlier stages of the decision
  criterion: A claim of absence, judged on the paper's threshold (M7). A GLM with regressors at the time
    of rating only (Results), that is regressors 7 to 9 of M6 and y_CONF locked to the rating prompt
    (0.1 s), with the rest breaks and motion parameters. O10 a, O11 a and O12 a, other readings as
    variants. Reproduced when no cluster of the y_CONF effect, of either sign, that passes the threshold
    overlaps the VMPFC cluster of fig5-vmpfc (if that is not found, an 8 mm sphere at [-8 40 -14]). Not
    reproduced when one does. The highest absolute Z there is reported.
  depends_on:
  - fig5-vmpfc
- id: fig5s2-rating-phase-clusters
  statement: Locked to the rating phase, the EEG-derived signal correlates positively with activity in
    bilateral motor cortex, left planum temporale, putamen/pallidum and lateral occipital cortex, and
    negatively nowhere.
  source: Figure 5, figure supplement 2; Results, fMRI correlates of confidence, last paragraph
  quote: Clusters showing positive correlation with y CONF were found in the (bilateral) motor cortex,
    left planum temporale, putamen/pallidum, and lateral occipital cortex ... We found no clusters
    showing negative correlation with y CONF at this stage of the trial
  criterion: The GLM of rating-phase-no-vmpfc, M7, readings O10 to O12. No coordinates are given, so
    regions are those of the atlas in M7 (left and right precentral gyrus, left planum temporale,
    putamen or pallidum of either side, lateral occipital cortex of either side), five in all, each
    found when a positive cluster that passes the threshold has voxels in it. Reproduced when at least
    four are found and no negative cluster passes the threshold; partially reproduced when three
    are, or when four are and a negative cluster passes. The counts are this file's.
  depends_on:
  - fig2a-peak-time
- id: fig5s3-regressor-correlation
  statement: The two ratings regressors, locked to the decision and to the rating phase, are only weakly
    correlated after convolution (mean R = -.13).
  source: Figure 5, figure supplement 3; Methods, GLM analysis, paragraph 3
  quote: We computed the correlation between the convolved regressors, separately for each subject and
    experimental run (mean R = -.13
  expected:
    quantity: mean over subjects and runs of R between the convolved ratings regressors
    value: -0.13
    tolerance: 0.013
  criterion: Pearson R (corr in the code) between regressors 2 and 7 of M6 after convolution, per
    subject and run, then the mean over the 48 runs. Readings O10 a and c (scaling does not change
    R). The high-pass filter is (i) not applied, or (ii) applied to the regressors, as the paper does not
    say. Reproduced when within tolerance under one reading; partially reproduced when outside but with
    an absolute value below 0.3 (a limit of this file for "not highly correlated").
- id: regressor-vif
  statement: The regressors of the model are not highly collinear (mean variance inflation factor 3.57,
    spread 1.83).
  source: Methods, GLM analysis, paragraph 3
  quote: We found that mean VIF = 3.57 (±1.83), with multicollinearity typically being considered high
    if VIF > 5 – 10
  expected:
    quantity: mean variance inflation factor
    value: 3.57
    tolerance: 0.357
  criterion: VIF of each regressor given the others in the convolved design of M6, averaged. Readings
    are over (a) the ten regressors, with only these in the design, or (b) the ten, with the motion
    parameters also in the design; O10, O11 and O12 a. Reproduced when the mean over regressors,
    runs and subjects is within tolerance under one reading; partially reproduced when outside but
    below 5, the paper's lower limit for high collinearity.
  depends_on:
  - fig2a-peak-time
- id: fig5s4-separate-phase-glms
  statement: The confidence effects stay largely the same when the decision and rating phases are
    modelled in separate GLMs.
  source: Figure 5, figure supplement 4; Methods, GLM analysis, paragraph 3
  quote: correlations with EEG-derived measures of confidence ( A ) and behavioural confidence reports (
    B and C ) remained largely identical to those observed with our original GLM model which included
    predictors for both stages of the trial
  criterion: Two GLMs, one with the decision-phase regressors of M6 (1 to 6) and one with the
    rating-phase regressors (7 to 9), each with rest breaks and motion parameters; M7, readings O10 to
    O12. "Largely identical" has no measure in the paper. This file asks for three results. (A) The
    VMPFC peak of fig5-vmpfc is found for y_CONF. (B) At least 9 of the 12 peaks of
    fig4a-ratings-positive-decision are found for Ratings_DEC. (C) At least 19 of the 25 peaks of
    fig4b-ratings-negative-rating-phase are found for the ratings at the rating prompt.
    Reproduced when all three hold, partially reproduced when A and one other do.
  depends_on:
  - fig5-vmpfc
  - fig4a-ratings-positive-decision
  - fig4b-ratings-negative-rating-phase
- id: fig5s5-out-of-sample-regressor
  statement: The VMPFC result is the same when the EEG regressor is built from out-of-sample component
    amplitudes.
  source: Figure 5, figure supplement 5; Methods, Simultaneous EEG-fMRI analysis, paragraph 1
  quote: Positive parametric modulation of the BOLD signal by EEG-derived measures of confidence
    resulting from a leave-one-trial-out cross validation procedure (shown in pink). Our results remain
    unchanged relative to those observed with the original GLM analysis
  criterion: The GLM of fig5-vmpfc with y_CONF from the leave-one-trial-out procedure, Medium trials by
    O8. Reproduced when the regions with peaks [-8 40 -14] and [30 -20 64] are both found; partially
    reproduced when only the VMPFC is.
  depends_on:
  - fig5-vmpfc
  - fig2s2-medium-between-out-of-sample
- id: response-regressor-control
  statement: Adding an unmodulated regressor at the time of the response does not change the fMRI
    results.
  source: Methods, GLM analysis, paragraph 1
  quote: Note that including an additional unmodulated regressor locked to the time of the behavioural
    response did not alter our results
  criterion: The GLM of fig5-vmpfc with one more regressor, unmodulated and locked to the response. Its
    duration is not given; 0.1 s, as for the RT regressor. "Our results" is read as the main result, the
    y_CONF effect. Reproduced when the regions with peaks [-8 40 -14] and [30 -20 64] are both found;
    partially reproduced when only the VMPFC is.
  depends_on:
  - fig5-vmpfc
- id: fig6-ppi
  statement: During the decision, bilateral orbitofrontal cortex, left anterior prefrontal cortex and
    right dorsolateral prefrontal cortex show a stronger negative coupling with the VMPFC.
  source: Figure 6; Results, Psychophysiological interaction (PPI) analysis, paragraph 3
  quote: "We found that clusters in the bilateral orbitofrontal cortex (OFC; peak MNI: [16 18 -16] and
    [−28 28–20]), left anterior prefrontal cortex (aPFC; peak MNI: [−40 46 4]), and right dorsolateral
    prefrontal cortex (dlPFC; peak MNI: [48 22 30]) ( Figure 6 ) showed increased negative correlation
    with VMPFC activation during the perceptual decision"
  statistics:
  - about: interaction clusters with Z below -2.57 and at least 162 voxels
    test: cluster threshold from 200 permutations of the y_CONF regressor
    p: 0.05
    p_relation: "<"
    corrected: whole brain, cluster size
    n: 24 subjects
  criterion: GLM of the Methods (Psychophysiological interaction analysis) with an unmodulated regressor
    at stimulus onset, the mean time course of the VMPFC seed, a boxcar from stimulus onset to the
    response with height 1, their interaction, and motion parameters. Preprocessing and group levels as
    in M6, negative effect of the interaction, M7. Reproduced when all four regions, with peaks [16 18
    -16], [-28 28 -20], [-40 46 4] and [48 22 30], are found; partially reproduced for two or three.
    Open, with readings. The seed comes from the group VMPFC cluster of fig5-vmpfc, brought to each
    subject's functional space. The paper keeps the voxels with "the strongest correlation" and
    does not say how many or with what. The readings are (a) the whole cluster; (b) its
    voxels with the subject's own y_CONF Z above 2.57; (c) the 162 voxels of the cluster with the
    highest y_CONF Z in the subject. The interaction is the product of the demeaned seed time course
    with the convolved boxcar, which is (i) centred midway between its lowest and highest value, or (ii)
    demeaned. The unmodulated regressor lasts 0.1 s, as in the main GLM.
  depends_on:
  - fig5-vmpfc
EOF
sed -i 's/ycon-rating-correlation/yconf-rating-correlation/' claims/gherman-2018.yaml
python tools/claims_check.py claims/gherman-2018.yaml paper/10.7554-elife.38293.txt
grep -n -i "rather\|—\|–" claims/gherman-2018.yaml; awk 'length>110' claims/gherman-2018.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/gherman-2018.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],sum(x.get('kind')=='link' for x in c))
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/gherman-2018.yaml';s=open(p).read()
s=s.replace("""#    boundary-based registration to the T1, then nonlinear to MNI with 10 mm warp. Double-gamma HRF. Runs combined by fixed effects within subject, subjects by FLAME 1. Ten regressors:
#    locked""","""#    boundary-based registration to the T1, then nonlinear to MNI with 10 mm warp. Double-gamma HRF.
#    Runs combined by fixed effects within subject, subjects by FLAME 1. Ten regressors:
#    locked""")
s=s.replace("""    in the readings of O1. Reproduced when the mean R is within tolerance and the t-test gives R above 0 at p <
    0.05; partially""","""    in the readings of O1. Reproduced when the mean R is within tolerance and the t-test gives R above
    0 at p < 0.05; partially""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/gherman-2018.yaml paper/10.7554-elife.38293.txt; awk 'length>112' claims/gherman-2018.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gherman-2018.yaml`. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Paper:** the eLife full text as served by PubMed Central (PMC6199131), with Methods and all figure and supplement legends, plus Supplementary file 1 (the two activation tables). There was no PDF, so I saw no figures.
- **Code:** `plot_code_Sep2018.m` from the paper's Dryad deposit. Dryad refused the download, so I used Zenodo's open copy, which has the same DOI and md5. The script only plots stored values. The deposit has no preprocessing, decoder, race model fit, GLM or test code.
- **Not opened:** the derived data in that zip, and every file of ds002739. The paper cites ds001512, which the archive says was re-uploaded as ds002739.

**Counts**

| | Number |
|---|---|
| Claims | 46 (44 findings, 2 link checks) |
| With quotes | 45 (the other is a link check) |
| With statistics | 23 |
| With criteria | 46 |
| With expected values | 14 |

**Details the paper leaves open** (readings named in the file)
- **Behaviour:**
  - correlation type: Pearson or Spearman, raw or Fisher z
  - which trials count as the "preceding five"
  - which trial pairs and bins the choice-repetition test uses
- **EEG:**
  - "three highest/lowest ratings": of the scale, or of those the subject used
  - decoder penalty, and how a window becomes one value per trial
  - whether the window's end or its centre must fall 100 ms before the mean response time
  - number of heartbeat-artifact (BCG) components removed
  - out-of-sample values for Medium trials
  - topography normalisation, and the baseline for rating-locked data
  - scaling of the component before the accuracy regression
  - alpha sensors
- **Tests:** the test between confidence groups (paired t, with or without Bonferroni) and the type of mediation bootstrap.
- **fMRI:**
  - regressor demeaning and scaling
  - duration of the "active rating" boxcar
  - temporal derivatives
  - filtering of the regressors, and which ones count towards the variance inflation factor
  - PPI seed voxels and centring
- **Race model:** no response deadline or random seed is given. The fit is repeated over at least 10 seeds, and a 1.5 s deadline is shown as a variant.

**Missing from the paper**
- **No numerical rule:** the paper gives none for "tended to", "poor", "largely identical", the topography, or how close a peak must be. I set these limits, and the file says so. Examples are 8 mm for peaks and three quarters of a table's peaks.
- **No coordinates:** the posterior cingulate and rating-phase EEG clusters have none, so an atlas is used.
- **No statistics:** the two null results on choice repetition print none.
- **Inconsistencies, noted in the file:**
  - The EEG window is 271 ms before the mean response time in one place and 287 ms in another.
  - The text lists amygdala/hippocampus and anterior insula in the decision phase, but Supplementary Table 1 does not.

## End of run

21 turns, 5 minutes, $2.03 at API prices, result: success.
