# bravo-2024 · claims · run 53320907673

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; git log --oneline | head -3
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims tools schemas; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
ls -la paper; wc paper/*.txt; grep -n '^##* ' docs/protocol.md; ls claims/bravo*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^##* .*Reader/{f=1} f' docs/protocol.md | head -c 29000
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 442 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2320378121.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2320378121.supp-pnas.2320378121.sapp.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/ papers/datasets 2>/dev/null | grep -n bravo; cat papers/datasets/bravo-2024.yaml; which pdftotext; head -c 6000 claims/aminoff-2015.yaml
```

```
88:bravo-2024.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1073/pnas.2320378121
title: Dissonant music engages early visual processing
datasets:
- archive: openneuro
  id: ds006564
  relation: primary
# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
# reference list. The findings they show are stated in the Results, from which the claims are
# written; no value was read from those figures.
[... 63 more lines not kept]
```

**Agent**

The supplement is only a PDF and poppler isn't installed, so I'll look for a Python PDF reader.

**Agent calls Bash**

```bash
python -I -c "
import importlib.util as u
for m in ['pypdf','PyPDF2','fitz','pdfminer','pdfplumber','pypdfium2']: print(m, bool(u.find_spec(m)))"; which mutool qpdf gs pdftotext uv pip; echo $TMPDIR
```

```
pypdf False
PyPDF2 False
fitz False
pdfminer False
pdfplumber False
pypdfium2 False
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cat papers/match/*ds006564*; grep -rn "pdftotext\|pymupdf\|pypdf" .github tools docs --include=* -l | head; for u in "https://api.figshare.com/v2/articles/21345240" "https://api.figshare.com/v2/articles/24710442"; do curl -sS -m 60 $u | head -c 5000; echo; done
```

```
# Whether each paper OpenNeuro:ds006564 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds006564
date: '2027-01-02'
papers:
- doi: 10.1073/pnas.2320378121
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: >-
    The dataset is the first author's deposit of fMRI during short films with controlled music,
    and its README points to this paper; the natrestpendulous task matches the paper's only film,
    and the TR, slices, preprocessing and data collectors agree. The paper itself names a Figshare
[... 18 more lines not kept]
```

**Agent**

Next I'll install a PDF reader in the temp directory, outside the repo, and extract the supplement with it.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/venv_t $TMPDIR/si && uv venv -q $TMPDIR/venv_t/v && UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python $TMPDIR/venv_t/v/bin/python pymupdf && cat > $TMPDIR/venv_t/x.py <<'E'
import sys,fitz
d=fitz.open(sys.argv[1]); print(len(d))
open(sys.argv[2]+'/si.txt','w').write('\n'.join(f'=== PAGE {i+1}\n'+p.get_text() for i,p in enumerate(d)))
for i,p in enumerate(d): p.get_pixmap(dpi=110).save(f'{sys.argv[2]}/p{i+1:02d}.png')
E
$TMPDIR/venv_t/v/bin/python -I $TMPDIR/venv_t/x.py paper/*.pdf $TMPDIR/si; wc $TMPDIR/si/si.txt; head -c 28000 $TMPDIR/si/si.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/si; awk '/=== PAGE 9/{f=1} f' si.txt | head -60; grep -n "^3[0-9]\.\|^136\|PickAtlas\|=== PAGE" si.txt; grep -n -A4 "^\(36\|37\|38\|39\|33\|34\|32\)\. " si.txt; ls
```

```
=== PAGE 9
 
 
9 
 
Supplementary Figures 
 
 
Fig. S1. Screenshot from the short film “Man with pendulous arms” (1997, Laurent Gorgiard) employed in the fMRI 
experiment. Participants were instructed to “think about the intentions of the main character”. 
 
 

=== PAGE 10
Consonant condition
Dissonant condition
Fig. S2. First measure of the consonant (left) and dissonant (right) music conditions. The dissonant condition was obtained by lowering, by a semitone, the 
second violin, viola and violoncello lines, while keeping the other instruments (first violin and double bass) at their original pitch.

=== PAGE 11
[... 105 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p08.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p07.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -il "spm" claims/*.yaml | head -40 | xargs grep -il "ppi\|dcm" | head; wc -c claims/hakonen-2022.yaml 2>/dev/null; grep -ln "supp.*pdf\|supplement" claims/*.yaml | wc -l; sed -n 95,260p claims/aminoff-2015.yaml
```

```
claims/aminoff-2015.yaml
claims/arsenault-2019.yaml
claims/bennett-2024.yaml
claims/bjerke-2021.yaml
claims/bursley-2016.yaml
claims/callaghan-2014.yaml
claims/cross-2024.yaml
claims/dabbagh-2024.yaml
claims/decramer-2019.yaml
claims/grandjean-2019.yaml
658
# conditions equally (three scene categories against objects and scrambled; SPID, SP and ID against
# NA); baseline is the unmodelled fixation; "r" is Pearson's correlation; "Fisher corrected" is the
# r-to-z transform.
#
# Printed p-values. Recomputed from the printed F and t, many of the paper's "p <" bounds are the exact
# p-value rounded, and some lie just below it (F(1,14) = 4.38 gives .0551, printed as p < .055; F(1,13)
# = 5.01 gives .043, printed as p < .04). They are recorded as printed, and the criteria use .05, except
# for the left PPA in pattern-scenes-over-objects, as explained there.
#
[... 157 more lines not kept]
```

**Agent**

The supplement extracted cleanly. Before writing criteria, I'll check some of the printed numbers against each other: the "d" values, the trend df and the t/z pairs.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; python -c "import scipy" 2>/dev/null || UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python $TMPDIR/venv_t/v/bin/python scipy; cat > $TMPDIR/w/c.py <<'E'
from scipy.stats import t,norm,f
print('diffs',3.052-2.157,3.052-2.684,2.684-2.157,'SS lin',38*(.895**2)/2)
print('F wilks',(1-.509)/.509*18,'p',f.sf(17.348,2,36),'lin p',f.sf(15.289,1,37))
z=lambda T,d:norm.isf(t.sf(T,d))
for T,Z in [(5.70,4.80),(5.51,4.80),(8.31,6.21),(7.05,5.58),(8.54,6.31),(8.14,6.12),(6.76,5.42),(6.63,5.35),(5.47,4.65),(5.32,4.56),(5.01,4.38),(4.82,4.22),(4.79,4.20),(6.36,5.20),(5.44,4.63),(7.86,5.99),(5.40,4.61),(6.33,5.18),(5.77,4.84)]: print(T,Z,'df37 ->',round(z(T,37),2))
for T,Z in [(7.17,5.04),(6.04,4.55),(8.33,5.02),(7.72,4.03)]: print('S6',T,Z,[(d,round(z(T,d),2)) for d in range(8,26)])
E
($TMPDIR/venv_t/v/bin/python $TMPDIR/w/c.py 2>/dev/null || python $TMPDIR/w/c.py)
```

```
diffs 0.895 0.3679999999999999 0.5270000000000001 SS lin 15.219475
F wilks 17.36345776031434 p 5.300756542778462e-06 lin p 0.0003795351089604488
5.7 4.8 df37 -> 4.8
5.51 4.8 df37 -> 4.68
8.31 6.21 df37 -> 6.2
7.05 5.58 df37 -> 5.58
8.54 6.31 df37 -> 6.31
8.14 6.12 df37 -> 6.12
6.76 5.42 df37 -> 5.42
6.63 5.35 df37 -> 5.35
5.47 4.65 df37 -> 4.65
5.32 4.56 df37 -> 4.56
5.01 4.38 df37 -> 4.35
4.82 4.22 df37 -> 4.22
4.79 4.2 df37 -> 4.2
6.36 5.2 df37 -> 5.2
5.44 4.63 df37 -> 4.63
7.86 5.99 df37 -> 5.99
5.4 4.61 df37 -> 4.61
6.33 5.18 df37 -> 5.18
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/bravo-2024.yaml <<'E'
# Claims for Bravo, Glogowski, Stamatakis & Herfert (2024), "Dissonant music engages early visual
# processing", PNAS, doi:10.1073/pnas.2320378121, on OpenNeuro dataset ds006564.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC11287129, JATS XML flattened to text), with main
# text, Tables 1 and 2, figure legends and Materials and Methods, and the SI Appendix (PDF, 15 pages:
# Supplementary Methods, Figures S1 to S3, Tables S1 to S6). Not supplied: the images of Figures 1 to 4.
# Their findings are stated in the Results and Table 2, and no value was read from those figures.
# Code: the paper links no analysis code. It names SPM12, the WFU PickAtlas toolbox and, for the
# stimuli, the MIDI Toolbox, which are general tools. So no open detail is settled by code. The paper
# says that "model specification timings are available together with the fMRI data in the figshare
# repository" (10.6084/m9.figshare.21345240.v1, one 13 GB archive). That archive was not opened.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
# paper and dataset (papers/match/openneuro-ds006564.yaml) was read. It says that the dataset is the
# first author's deposit and lists 43 subjects against the paper's 38. Only O6 below mentions this.
#
# Data the paper used (Materials and Methods; Fig. 4 legend; SI Appendix).
# - 38 healthy right-handed native German speakers (18 female, 20 male, mean age 27 +/- 4), none a
#   professional musician. A separate prestudy (n = 8) is not part of the results.
# - Film clip "Man with pendulous arms" (125 s), shown four times to each subject in four conditions:
#   consonance (ToM instruction, consonant music), dissonance (ToM instruction, dissonant music),
#   visual alone (ToM instruction, no sound), control (instruction to attend to the physical
#   appearance, with music). ToM is theory of mind.
# - Order: consonance and dissonance first, counterbalanced; visual alone always third; control always
#   last. The control clip has the music of the subject's first clip, so each subject has a consonant or
#   a dissonant control, never both.
# - Timing per condition (Fig. 4 legend): 180 s fixation, 10 s instruction, 125 s film, 10 s rating.
# - Rating: valence of the character's intentions, four-point scale, 1 (good) to 4 (bad). The ends of the
#   scale were counterbalanced (Procedure), so ratings must be on the 1 good to 4 bad scale before use.
# - Music: four variations of 30 s, with 9, 9, 9 and 10 chords, 37 chord presentations per condition.
#   The dissonant version has the second violin, viola and violoncello lowered by a semitone.
# - MRI: 3 T General Electric Signa; T1-weighted 3D-FSPGR, 1 mm; EPI with TR 2 s, TE 25 ms, 3 x 3 mm in
#   plane, 34 slices of 3.2 mm with 0.8 mm gap. The number of runs and volumes is not stated.
#
# Shared methods, cited in the criteria by letter. All are from Materials and Methods, fMRI data analysis,
# and SI Appendix, fMRI Data analysis, unless noted.
# M1 Preprocessing in SPM12: slice timing correction; realignment and reslicing; T1 image coregistered to
#    the mean EPI; T1 normalized to the MNI T1 template and the same parameters applied to the EPI;
#    3 mm isotropic voxels; 6 mm FWHM Gaussian smoothing. High-pass filter with a cutoff printed as
#    "256 Hz", which can only be a period of 256 s (SPM gives the cutoff in seconds).
# M2 First level: event-related design, each of the 37 chord presentations per music category modelled
#    with the canonical haemodynamic response; four regressors, consonance, dissonance, visual
#    alone and control; contrast images per subject.
# M3 Second level: one-sample t-test on the contrast images, a one-sided SPM t contrast, as each
#    direction is a contrast of its own. Voxel threshold p < 0.001 uncorrected, cluster threshold p < 0.05
#    FWE corrected for the whole brain. The asterisks of Table 2 mark regions that also have voxels at
#    voxel-level FWE p < 0.05. These are reported and are not decisive.
# M4 PPI, after Friston et al. (1997): per subject, a seed at the activation peak that lies within 24 mm of
#    the group peak (-15 -94 8 for the left middle occipital gyrus, 12 -94 8 for the right calcarine
#    cortex) and inside that anatomical area (WFU PickAtlas); a sphere of 6 mm radius around it; the
#    interaction of dissonance > consonance with the seed's time course; contrast images tested as in M3.
#    The fixed coordinates are the paper's, so the PPI claims do not depend on the activation claims.
# M5 DCM in SPM12: two regions, left middle occipital gyrus (lMOG, peak -15 -94 8) and right middle temporal
#    gyrus (rMTG, peak 51 -70 -1), masks and contrasts as in Table S5; dissonance as modulatory effect;
#    model 1 rMTG to lMOG, model 2 lMOG to rMTG, model 3 both; random effects Bayesian model selection,
#    then Bayesian model averaging.
# M6 Region labels: Table 2 and Table S6 use the names of the AAL atlas (Occipital Mid, Frontal Inf Tri and so
#    on), which WFU PickAtlas offers, and list a region with as few as one voxel (Insula R). So a region
#    "responds" when at least one voxel of a cluster that passes M3 carries its AAL label.
#
# Details the paper leaves open, with the readings its text allows. The notebook runs each reading that can
# change an outcome.
# O1 Event timing. Onsets and durations are not printed. The paper's own timing (released with the data) is
#    used where the dataset holds it. Otherwise onsets follow the chords of the music (37 in four 30 s
#    variations, Figure S3). The duration of an event is (a) zero, the usual event-related model, or (b)
#    until the next chord. Visual alone has no chords, and the text speaks of chords "per music category".
#    Its readings are (a) events at the same 37 times in the film or (b) one 125 s block. The control
#    film has music, so its chords are modelled.
# O2 Nuisance regressors. None is mentioned, and the design matrix is said to include "the following four
#    regressors". Readings: (a) no others (beyond the constant); (b) the six realignment parameters
#    added, a common SPM practice. The text supports (a). Instruction and rating periods are not
#    modelled under either.
# O3 Preprocessing options: slice order and reference slice, SPM12's normalization routine (the paper cites
#    Friston et al. 1995 and a T1 template, which suggests "Old Normalise"; the unified segmentation is
#    the other), interpolation. Slice order comes from the dataset; the rest take SPM12 defaults.
# O4 Cluster FWE method. Not named. SPM12's standard is random field theory on cluster extent over the
#    analysis mask, and it is the reading taken, as all of the analysis is in SPM12.
# O5 Region naming for "medial prefrontal" (Table 2 prints "Mid Prefrontal R", peak 27 41 20, no AAL name).
#    Readings: (a) AAL Frontal_Sup_Medial_R or Frontal_Med_Orb_R, after the Results' "medial prefrontal";
#    (b) AAL Frontal_Mid_R, the middle frontal gyrus, which the lateral peak suggests.
# O6 Subjects. The paper reports 38 and no exclusions. If the dataset holds more, the paper gives no rule for
#    choosing. Readings: (a) the 38, where the dataset or its description identifies them; (b) every
#    subject with all conditions a claim needs. The printed t and z pairs of Table 2 fit 37
#    degrees of freedom (8.54 gives z 6.31), so all 38 entered the main contrasts.
# O7 ROI mask for ToM > control (Table S4: ACC and medial prefrontal cortex; angular, supramarginal and
#    superior temporal gyrus). Table 2 reports inferior parietal and postcentral voxels, which lie outside
#    those AAL regions, so the mask used was wider than named. Readings: (a) small volume correction in
#    the AAL regions named; (b) the same with the inferior parietal gyrus added, as the result needs; (c) no
#    mask, whole brain correction as in M3.
# O8 ToM > control contrast. Readings: (a) the mean of consonance and dissonance minus control, for everyone,
#    as the contrast's name has it; (b) per subject, the ToM condition with the same music as that
#    subject's control, minus control.
# O9 PPI details. Not stated: the contrast giving each subject's peak (dissonance > consonance is taken, as it
#    defines the seeds), any threshold for it (none is taken), and what happens to a subject without a
#    positive peak in reach (left out of that seed's test, and counted). The interaction term is (a) SPM12's,
#    with deconvolution of the seed's first eigenvariate, or (b) the plain product of the cited 1997
#    method. The first level holds the interaction, the seed and the psychological variable.
# O10 DCM details. Not stated: the driving input, whether the three models differ in the intrinsic connections
#    or only in those dissonance modulates, the VOI radius and threshold, and the model options. The SI
#    says "Extrinsic parameters were not estimated". Readings of the input: (a) none, which in a
#    deterministic DCM leaves the states at zero, so it needs a stochastic DCM; (b) all film conditions
#    driving lMOG, (c) driving rMTG, or (d) driving both. Readings of the models: (a) each model has only
#    the intrinsic connections its name gives, with dissonance modulating them; (b) both intrinsic
#    connections in every model, with only the modulation differing. VOIs take the 6 mm spheres of
#    M4, the only radius the paper gives, centred on (a) each subject's own peak near the coordinates of
#    Table S5 or (b) those coordinates. Other options take SPM12 defaults (bilinear, one state).
# O11 Behavioural test options. The linear trend is over the order dissonance, visual alone, consonance, as the
#    Results give it. Bonferroni is over the three pairs. Subjects with a missing rating are left out
#    of the repeated measures tests.
#
# Inconsistencies in the paper, none decisive.
# - The "d" of the three post hoc tests (0.895, 0.368, 0.526) equals the difference of the printed means
#   (0.895, 0.368, 0.527). With SDs of 0.6 to 1.0 these are not standardized effects.
# - The linear trend is printed as F(1, 5.263). Thirty-eight subjects give 37 error degrees of freedom.
# - The Results cite Fig. 1A for dissonance > consonance and Fig. 1 B and C for music > visual alone. The legend
#   has A consonance > visual alone, B dissonance > visual alone, C dissonance > consonance. The legend is
#   followed here.
# - Supramarginal gyrus is called bilateral for ToM > control, but Table 2 lists it on the left only.
# - Calcarine R has t 5.51 with z 4.80. With 37 degrees of freedom z would be 4.68.
# - Table S6 gives the right temporal cluster of the consonant control the left cluster's peak (-48 -19 2).
#
# Not made claims: the earlier auditory-only study (Bravo et al. 2019) and its Table S3, the pretest of variations
# C1 and D1, and the prestudy, which are other experiments; and the stimulus measures of Tables S1 and S2, which
# describe the music and are no finding on subjects.
#
# All quotes are from the main text. Where a criterion grades "partially reproduced", the count is this file's
# rule for grading and not a method of the paper. Peak t, peak coordinates and voxel counts are
# recorded under `statistics` and reported beside the result. They are not targets, as the paper's findings
# are which regions respond. The p of each cluster is the cluster-level FWE p of Table 2.
schema_version: 2
paper: doi:10.1073/pnas.2320378121
claims:
- id: table1-valence-condition-effect
  statement: Ratings of the character's intentions differ between the consonant, dissonant and
    visual alone conditions.
  source: Results, Impact of tonal consonance/dissonance on valence judgments, paragraph 2; Table 1
  quote: A repeated measures MANOVA showed a significant effect of condition on the judgments of valence
    regarding the character’s intentions
  statistics:
  - test: repeated measures MANOVA, effect of condition
    statistic: Wilks' Lambda = 0.509, F(2, 36) = 17.348
    p: 0.001
    p_relation: "<"
    n: 38 subjects
  criterion: One valence rating per subject and condition, on the scale 1 (good) to 4 (bad), for
    consonance, dissonance and visual alone, in a one-way repeated measures MANOVA (the multivariate
    test of the condition effect, Wilks' Lambda, as the Results name it). Reproduced when the
    effect has p < 0.05. Lambda and F are reported beside the paper's. Open are O6 and O11.
- id: table1-mean-ratings
  statement: The mean valence rating is 3.05 with dissonant music, 2.68 without music and 2.16 with
    consonant music, on a scale from 1 (good intentions) to 4 (bad intentions).
  source: Table 1
  inferred: Numbers from Table 1. The Results state the order of the conditions and not the means.
  statistics:
  - about: mean rating, dissonance
    ci:
      level: 0.95
      low: 2.892
      high: 3.213
    n: 38 subjects
  - about: mean rating, visual alone
    ci:
      level: 0.95
      low: 2.543
      high: 2.825
    n: 38 subjects
  - about: mean rating, consonance
    ci:
      level: 0.95
      low: 1.984
      high: 2.332
    n: 38 subjects
  expected:
  - quantity: mean valence rating, dissonance
    value: 3.052
    tolerance: 0.16
    unit: rating (1 to 4)
  - quantity: mean valence rating, visual alone
    value: 2.684
    tolerance: 0.141
    unit: rating (1 to 4)
  - quantity: mean valence rating, consonance
    value: 2.157
    tolerance: 0.174
    unit: rating (1 to 4)
  criterion: The mean over subjects of the rating in each condition. The tolerance is half the width of
    the 95% interval Table 1 prints, which the table calls adjusted (for repeated measures, as the
    heading of Table S3 explains the word). Reproduced when all three means are within tolerance;
    partially reproduced when two are. The SDs (0.804, 0.620 and 0.973 in Table 1) are reported beside
    them. Open is O6.
- id: valence-dissonant-vs-consonant
  statement: The character's intentions are rated as more negative with dissonant than with consonant
    music.
  source: Results, Impact of tonal consonance/dissonance on valence judgments, paragraph 2
  quote: the average valence rating for the dissonant condition was significantly more negative than the
    valence rating for the consonant condition
  statistics:
  - test: post hoc test after repeated measures MANOVA
    statistic: d = 0.895
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 38 subjects
  expected:
    quantity: effect printed as d, dissonance minus consonance
    value: 0.895
    tolerance: 0.0895
  criterion: Paired comparison of the two conditions within subjects, two-sided, p multiplied by three
    (Bonferroni over the three pairs, O11). The printed d can be read as (a) the difference of the mean
    ratings, which Table 1 gives as 0.895, or (b) a standardized effect (Cohen's d). Reproduced
    when the dissonant rating is higher with corrected p < 0.05 and the effect is within tolerance
    under either reading; partially reproduced when only the test holds. Open is O6.
- id: valence-dissonant-vs-visual-alone
  statement: The character's intentions are rated as more negative with dissonant music than without
    music.
  source: Results, Impact of tonal consonance/dissonance on valence judgments, paragraph 2
  quote: the average valence rating for the dissonant condition was significantly more negative than the
    valence rating for the consonant condition ... and the visual alone condition
  statistics:
  - test: post hoc test after repeated measures MANOVA
    statistic: d = 0.368
    p: 0.013
    corrected: Bonferroni
    n: 38 subjects
  expected:
    quantity: effect printed as d, dissonance minus visual alone
    value: 0.368
    tolerance: 0.0368
  criterion: As valence-dissonant-vs-consonant, with the same two readings of d, for dissonance against
    visual alone. Reproduced when the dissonant rating is higher with corrected p < 0.05 and the effect
    is within tolerance under either reading; partially reproduced when only the test holds.
- id: valence-consonant-vs-visual-alone
  statement: The character's intentions are rated as more positive with consonant music than without
    music.
  source: Results, Impact of tonal consonance/dissonance on valence judgments, paragraph 2
  quote: There was also a significant difference in valence ratings between the consonant and the visual
    alone conditions
  statistics:
  - test: post hoc test after repeated measures MANOVA
    statistic: d = 0.526
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 38 subjects
  expected:
    quantity: effect printed as d, visual alone minus consonance
    value: 0.526
    tolerance: 0.0526
  criterion: As valence-dissonant-vs-consonant, with the same two readings of d, for visual alone against
    consonance. Reproduced when the consonant rating is lower with corrected p < 0.05 and the effect is
    within tolerance under either reading; partially reproduced when only the test holds.
- id: valence-linear-trend
  statement: Ratings follow a linear trend over the conditions, most negative with dissonant music,
    intermediate without music and most positive with consonant music.
  source: Results, Impact of tonal consonance/dissonance on valence judgments, paragraph 2
  quote: Polynomial contrasts on the mean ratings for the three categories indicated a significant linear
    trend
  statistics:
  - test: polynomial contrast, linear trend
    statistic: F(1, 5.263) = 15.289 (degrees of freedom as printed)
    p: 0.001
    p_relation: "<"
    n: 38 subjects
  criterion: The linear polynomial contrast of the within-subject condition factor, in the order
    dissonance, visual alone, consonance (O11). Reproduced when it has p < 0.05 and the three means
    fall in that order. F is reported and not judged, as the printed error degrees of freedom (5.263)
    are not those of 38 subjects (37). Open is O6.
- id: fig1c-dissonance-visual-cortex
  statement: With the same film, dissonant music gives a larger response than consonant music in the
    middle and superior occipital gyrus of both hemispheres and the left inferior occipital gyrus.
  source: Results, Effects of musical dissonance compared to musical consonance within an audio-visual
    context, paragraph 1; Table 2A; Figure 1C
  quote: The contrast of interest, dissonance > consonance, revealed significant signal changes in the
    visual cortex (bilateral middle and superior occipital gyrus, left inferior occipital gyrus)
  statistics:
  - about: left cluster, peak in the middle occipital gyrus at MNI -15 -94 8
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.70 (z = 4.80); 78 voxels in the middle occipital gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: right cluster, peak in the calcarine cortex at MNI 12 -94 8
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.51 (z = 4.80); 37 voxels in the calcarine cortex
    p: 0.037
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: Group map of dissonance > consonance by M1, M2 and M3, regions by M6. Reproduced when all
    five regions named respond (Occipital_Mid and Occipital_Sup on both sides, Occipital_Inf_L);
    partially reproduced when a significant cluster includes at least one of them. Peak t,
    coordinates and voxel counts are reported beside Table 2. Open are O1, O2, O3, O4 and O6.
- id: fig1c-dissonance-primary-visual-cortex
  statement: The larger response to dissonant than to consonant music includes the primary visual
    cortex (calcarine cortex) of both hemispheres.
  source: Results, Effects of musical dissonance compared to musical consonance within an audio-visual
    context, paragraph 1; Table 2A; Figure 1C
  quote: The contrast of interest, dissonance > consonance, revealed significant signal changes in the
    visual cortex ... including the primary visual cortex (bilateral calcarine cortex)
  statistics:
  - about: right cluster, peak in the calcarine cortex at MNI 12 -94 8
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.51 (z = 4.80); 37 voxels in the calcarine cortex
    p: 0.037
    corrected: FWE, cluster level
    n: 38 subjects
  - about: left cluster, which includes 5 voxels of the left calcarine cortex
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.70 (z = 4.80), in the middle occipital gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: The map of fig1c-dissonance-visual-cortex (M1, M2, M3, M6). Reproduced when Calcarine_L and
    Calcarine_R both respond; partially reproduced when one does. The paper equates primary visual
    cortex with the calcarine cortex, so no other definition of V1 decides. Open are O1, O2, O3, O4
    and O6.
- id: consonance-over-dissonance-none
  statement: No region responds more to consonant than to dissonant music during the film.
  source: Results, Effects of musical dissonance compared to musical consonance within an audio-visual
    context, paragraph 1; Table 2A
  quote: The opposite contrast (consonance > dissonance) did not show any suprathreshold signal changes
  criterion: A claim of absence, judged on the paper's test (M3) of consonance > dissonance, with M1 and
    M2. Reproduced when no cluster passes p < 0.001 at voxel level with cluster-level FWE p < 0.05 over
    the whole brain; not reproduced when any does. The largest cluster, its corrected p and the
    highest t are given either way. Judged on the model as written, with no nuisance regressors
    (O2 reading a) and zero-duration events (O1 reading a) unless the released timing says otherwise;
    the other readings are shown as variants.
- id: fig1a-consonance-auditory-cortex
  statement: The film with consonant music gives a larger response than the silent film in primary and
    secondary auditory cortex (Heschl's and superior temporal gyrus) of both hemispheres.
  source: Results, Effects of music in a ToM audio-visual context, compared to visual alone, paragraph 1;
    Table 2A; Figure 1A
  quote: we contrasted consonance > visual alone and dissonance > visual alone. These comparisons showed
    similar patterns of brain response in primary and secondary auditory cortices (AC) (superior temporal
    gyrus, Heschl’s gyrus) bilaterally
  statistics:
  - about: right cluster, peak at MNI 54 -16 5
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 8.31 (z = 6.21); 237 voxels in the superior temporal gyrus, 44 in Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: left cluster, peak at MNI -48 -25 8
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 7.05 (z = 5.58); 177 voxels in the superior temporal gyrus, 25 in Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: Group map of consonance > visual alone by M1, M2 and M3, regions by M6. Reproduced when
    Temporal_Sup and Heschl respond on both sides; partially reproduced when at least one of the four
    does. Open are O1, O2, O3, O4 and O6.
- id: fig1b-dissonance-auditory-cortex
  statement: The film with dissonant music gives a larger response than the silent film in primary and
    secondary auditory cortex (Heschl's and superior temporal gyrus) of both hemispheres.
  source: Results, Effects of music in a ToM audio-visual context, compared to visual alone, paragraph 1;
    Table 2A; Figure 1B
  quote: we contrasted consonance > visual alone and dissonance > visual alone. These comparisons showed
    similar patterns of brain response in primary and secondary auditory cortices (AC) (superior temporal
    gyrus, Heschl’s gyrus) bilaterally
  statistics:
  - about: left cluster, peak at MNI -48 -16 5
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 8.54 (z = 6.31); 296 voxels in the superior temporal gyrus, 42 in Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: right cluster, peak at MNI 60 -13 5
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 8.14 (z = 6.12); 399 voxels in the superior temporal gyrus, 56 in Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: Group map of dissonance > visual alone by M1, M2 and M3, regions by M6. Reproduced when
    Temporal_Sup and Heschl respond on both sides; partially reproduced when at least one of the four
    does. Open are O1, O2, O3, O4 and O6.
- id: fig1b-dissonance-over-visual-occipital
  statement: The film with dissonant music also gives a larger response than the silent film in visual
    cortex, in the inferior, middle and superior occipital gyrus and the calcarine cortex of both
    hemispheres.
  source: Results, Effects of music in a ToM audio-visual context, compared to visual alone, paragraph 1;
    Table 2A; Figure 1B
  quote: The contrast between dissonance > visual alone revealed additional activations in the visual
    cortex (inferior, middle, superior occipital gyrus, and bilateral calcarine cortices)
  statistics:
  - about: left cluster, peak in the inferior occipital gyrus at MNI -33 -88 -10
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 6.76 (z = 5.42); 96 voxels in the inferior occipital gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: right cluster, peak in the inferior occipital gyrus at MNI 45 -73 -7
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.47 (z = 4.65); 38 voxels in the inferior occipital gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: The map of fig1b-dissonance-auditory-cortex (M1, M2, M3, M6). The sentence calls only the
    calcarine cortices bilateral, while Table 2A lists the three occipital gyri on both sides. Readings are
    (a) Calcarine on both sides and each of Occipital_Inf, Occipital_Mid and Occipital_Sup on at least
    one side, or (b) all eight regions. Reproduced when either reading is met; partially reproduced
    when at least one of the eight regions responds. Open are O1, O2, O3, O4 and O6.
- id: table2a-dissonance-attention-salience
  statement: The film with dissonant music gives a larger response than the silent film in left superior
    and inferior parietal cortex, inferior frontal cortex and insula of both hemispheres, and right
    medial prefrontal and anterior cingulate cortex.
  source: Results, Effects of music in a ToM audio-visual context, compared to visual alone, paragraph 2;
    Table 2A
  quote: The analysis of the contrast dissonance > visual alone further evidenced signal differences in the
    left superior/inferior parietal, bilateral frontal inferior, bilateral insula, and right medial
    prefrontal and anterior cingulate cortex (ACC)
  statistics:
  - about: left superior parietal cluster, peak at MNI -30 -52 53
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.32 (z = 4.56); 69 voxels superior and 30 inferior parietal
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: left inferior frontal cluster with insula, peak at MNI -42 17 26
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.01 (z = 4.38); 34 voxels triangular, 10 opercular, 5 insula
    p: 0.006
    corrected: FWE, cluster level
    n: 38 subjects
  - about: right inferior frontal cluster with insula, peak at MNI 54 32 11
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 4.82 (z = 4.22); 52 voxels triangular, 6 opercular, 1 insula
    p: 0.008
    corrected: FWE, cluster level
    n: 38 subjects
  - about: right prefrontal cluster with anterior cingulate, peak at MNI 27 41 20
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 4.79 (z = 4.20); 17 voxels prefrontal, 13 anterior cingulate
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: The map of fig1b-dissonance-auditory-cortex (M1, M2, M3, M6). The regions are
    Parietal_Sup_L, Parietal_Inf_L, inferior frontal (Frontal_Inf_Tri or Frontal_Inf_Oper, as in
    Table 2A) left and right, Insula_L, Insula_R, right medial prefrontal (O5) and Cingulum_Ant_R, eight in
    all. Reproduced when all eight respond under either reading of O5; partially reproduced for
    four to seven. Open are O1, O2, O3, O4, O5 and O6.
- id: table2a-dissonance-precentral
  statement: The film with dissonant music gives a larger response than the silent film in a left
    precentral cluster that extends into the supplementary motor area.
  source: Table 2A, Dissonance > Visual Alone
  inferred: Rows of Table 2A (Precentral L, Supp Motor Area L). The Results do not mention this cluster.
  statistics:
  - about: left precentral cluster, peak at MNI -39 -7 62
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 6.63 (z = 5.35); 144 voxels precentral, 84 supplementary motor area
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: The map of fig1b-dissonance-auditory-cortex (M1, M2, M3, M6). Reproduced when
    Precentral_L and Supp_Motor_Area_L both respond; partially reproduced when one does. Open are O1,
    O2, O3, O4 and O6.
- id: attention-salience-absent-for-consonance
  statement: The attentional, salience and emotional evaluation regions that respond to the film with
    dissonant music do not respond to the film with consonant music, each compared with the silent film.
  source: Results, Effects of music in a ToM audio-visual context, compared to visual alone, paragraph 2;
    Table 2A
  quote: signal changes within these attentional (superior/inferior parietal), salience, and emotional
    evaluation regions (insula and medial prefrontal cortices) were only observed while participants watched
    the dissonant and not the consonant condition (compared to visual alone)
  criterion: A claim of absence, judged on the paper's test (M3) of consonance > visual alone, with M1, M2
    and M6. Reproduced when no voxel of a significant cluster lies in Parietal_Sup_L,
    Parietal_Inf_L, Insula_L, Insula_R or right medial prefrontal cortex (O5); not
    reproduced when any does. The ACC and the inferior frontal gyrus are not in the sentence's list and are
    reported apart. Voxel counts and the highest t in each region are given either way. Judged on O2
    reading (a) and O1 reading (a) unless the released timing says otherwise; the other
    readings are shown as variants. The presence for dissonance is
    table2a-dissonance-attention-salience. The paper compares two thresholded maps and tests no
    difference between them in these regions.
- id: fig1d-tom-over-control
  statement: Attending to the character's intentions gives a larger response than attending to the
    character's physical appearance in supramarginal and inferior parietal cortex of both
    hemispheres.
  source: Results, Effects of the theory-of-mind task compared with the control condition (physical
    appearance), paragraph 1; Table 2A; Figure 1D
  quote: The comparison between the audio-visual theory-of-mind (ToM) task ... against the audio-visual
    control condition ... evidenced signal changes in bilateral supramarginal and inferior parietal gyrus
  statistics:
  - about: left cluster, peak in the inferior parietal gyrus at MNI -57 -28 29
    test: one-sample t-test on contrast images, cluster inference in regions of interest
    statistic: peak t = 6.36 (z = 5.20); 100 voxels inferior parietal, 43 supramarginal, 19 postcentral
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: right cluster, peak in the inferior parietal gyrus at MNI 33 -37 41
    test: one-sample t-test on contrast images, cluster inference in regions of interest
    statistic: peak t = 5.44 (z = 4.63); 25 voxels inferior parietal
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: Group map of ToM > control by M1, M2 and M3, restricted to regions of interest (SI Appendix,
    fMRI Data analysis, and Table S4), regions by M6. "Bilateral supramarginal and inferior parietal" can be
    read as (a) SupraMarginal and Parietal_Inf on both sides or (b) what Table 2A lists,
    Parietal_Inf on both sides and SupraMarginal_L. Reproduced when either is met; partially
    reproduced when at least one of the four regions responds. Open are O1, O2, O3, O4, O6, O7 (the mask) and O8
    (the contrast). Under O7 reading (a) the inferior parietal gyrus is outside the mask, so that
    reading can show the supramarginal part only.
- id: tables6-control-dissonance-auditory-only
  statement: With attention on physical appearance, the film with dissonant music gives a larger
    response than the silent film in auditory cortex of both hemispheres and none in the visual
    pathway.
  source: Results, Effects of music in a control (physical appearance) audio-visual context, paragraph 1;
    SI Appendix, Table S6
  quote: we contrasted control dissonance (physical appearance) > visual alone, which yielded no response
    in the visual pathway, but only within primary and secondary AC bilaterally
  statistics:
  - about: left cluster, peak at MNI -45 -22 8
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 8.33 (z = 5.02); 134 voxels in the superior temporal gyrus, 47 in Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
  - about: right cluster, peak at MNI 57 -19 5
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 7.72 (z = 4.03, as printed); 203 voxels in the superior temporal gyrus, 42 in
      Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
  criterion: Group map of control > visual alone by M1, M2 and M3, regions by M6, over the subjects whose
    control film had dissonant music (Order of presentation). Their number is not stated; t = 8.33
    with z = 5.02 implies 15 degrees of freedom, so 16 subjects. Reproduced when Temporal_Sup and Heschl
    respond on both sides and no voxel of a significant cluster lies in the occipital gyri
    (Occipital_Inf, Occipital_Mid, Occipital_Sup) or the calcarine cortex; partially
    reproduced when the auditory part holds and the visual part does not; not reproduced when the
    auditory part fails. The absence is judged on the paper's test, with O2 reading (a) and O1
    reading (a) unless the released timing says otherwise. The highest t in the visual regions and
    any cluster elsewhere are reported. Open are O1, O2, O3, O4 and O6.
- id: tables6-control-consonance-auditory
  statement: With attention on physical appearance, the film with consonant music gives a larger
    response than the silent film in primary and secondary auditory cortex of both hemispheres.
  source: Results, Effects of music in a control (physical appearance) audio-visual context, paragraph 1;
    SI Appendix, Table S6
  quote: The contrast of control consonance (physical appearance) > visual alone yielded a similar
    response on primary and secondary AC bilaterally
  statistics:
  - about: left cluster, peak at MNI -48 -19 2
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 7.17 (z = 5.04); 141 voxels in the superior temporal gyrus, 26 in Heschl's gyrus
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
  - about: right cluster (peak printed as -48 -19 2, the left cluster's)
    test: one-sample t-test on contrast images, cluster inference
    statistic: peak t = 6.04 (z = 4.55); 59 voxels in the superior temporal gyrus, 19 in Heschl's gyrus
    p: 0.001
    corrected: FWE, cluster level
  criterion: As tables6-control-dissonance-auditory-only, over the subjects whose control film had consonant
    music. Their number is not stated; both t and z pairs imply 21 degrees of freedom, so 22
    subjects. Reproduced when Temporal_Sup and Heschl respond on both sides; partially
    reproduced when at least one of the four does. Open are O1, O2, O3, O4 and O6.
- id: control-dissonance-vs-consonance-none
  statement: With attention on physical appearance, no region responds more to the film with dissonant
    than with consonant music.
  source: Results, Effects of music in a control (physical appearance) audio-visual context, paragraph 1
  quote: The comparison of control dissonance (physical appearance) > control consonance (physical
    appearance) did not show any suprathreshold signal changes
  criterion: A claim of absence, judged at the paper's threshold (M3) after M1 and M2. The test is not
    described. This contrast is not among the seven the Methods list, and the Methods name only one-sample
    tests, but each subject has one kind of control film (Order of presentation), so the comparison
    can only be between two groups of subjects. It is taken as a two-sample t-test between the
    groups on (a) the control parameter images or (b) the control > visual alone contrast images, the
    image the paper makes for both groups. Reproduced when no cluster passes in either reading; not
    reproduced when one passes in both. When they differ, reading (a) decides, as it is the comparison the
    sentence names, and the outcome rests on that assumption. The largest cluster and its corrected p
    are given either way. Equal or unequal variance is not stated; SPM12's default (unequal) is
    used. O2 reading (a) and O1 reading (a) hold unless the released timing says otherwise.
- id: fig2-ppi-calcarine-right-temporal
  statement: With dissonant compared with consonant music, the right calcarine cortex is more strongly
    coupled with a cluster in the right posterior middle temporal gyrus that extends into the
    inferior temporal gyrus.
  source: Results, Psychophysiological interaction analysis, paragraph 1; Table 2B; Figure 2
  quote: a cluster with peak in the right middle (extending to the right inferior) posterior temporal gyrus
    exhibited stronger functional connectivity with the right calcarine cortex and with the left middle
    occipital gyrus
  statistics:
  - about: right middle temporal cluster, peak at MNI 51 -70 -4, seed in right calcarine cortex
    test: PPI, one-sample t-test on contrast images, cluster inference
    statistic: peak t = 7.86 (z = 5.99); 182 voxels middle and 81 inferior temporal
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: PPI with the right calcarine seed by M4, after M1 and M2, contrast dissonance > consonance,
    regions by M6. Reproduced when one significant cluster includes voxels of both Temporal_Mid_R
    and Temporal_Inf_R; partially reproduced when a significant cluster includes only one of them. Peak t
    and coordinates are reported beside Table 2B. Open are O1, O2, O3, O4, O6 and O9.
- id: fig2-ppi-occipital-right-temporal
  statement: With dissonant compared with consonant music, the left middle occipital gyrus is more
    strongly coupled with a cluster in the right posterior middle temporal gyrus that extends into
    the inferior temporal gyrus.
  source: Results, Psychophysiological interaction analysis, paragraph 1; Table 2B; Figure 2
  quote: a cluster with peak in the right middle (extending to the right inferior) posterior temporal gyrus
    exhibited stronger functional connectivity with the right calcarine cortex and with the left middle
    occipital gyrus
  statistics:
  - about: right middle temporal cluster, peak at MNI 51 -70 -1, seed in left middle occipital gyrus
    test: PPI, one-sample t-test on contrast images, cluster inference
    statistic: peak t = 6.33 (z = 5.18); 88 voxels middle and 27 inferior temporal
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: As fig2-ppi-calcarine-right-temporal, with the seed in the left middle occipital gyrus (M4).
    Reproduced when one significant cluster includes voxels of both Temporal_Mid_R and Temporal_Inf_R;
    partially reproduced when a significant cluster includes only one of them. Open are O1, O2, O3, O4,
    O6 and O9.
- id: table2b-ppi-middle-occipital
  statement: With dissonant compared with consonant music, both seeds (right calcarine cortex and left
    middle occipital gyrus) are also more strongly coupled with voxels in the middle occipital gyrus.
  source: Results, Psychophysiological interaction analysis, paragraph 2; Table 2B
  quote: The PPI analysis (contrast dissonance > consonance) also revealed a significant coupling between
    the above-described ROIs and voxels in the middle occipital gyrus
  statistics:
  - about: left middle occipital cluster, peak at MNI -42 -76 -1, seed in right calcarine cortex
    test: PPI, one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.40 (z = 4.61); 94 voxels middle occipital
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: left middle occipital cluster, peak at MNI -48 -76 5, seed in left middle occipital gyrus
    test: PPI, one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.77 (z = 4.84); 62 voxels middle occipital
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: The two PPI maps of fig2-ppi-calcarine-right-temporal and
    fig2-ppi-occipital-right-temporal (M4, M6). The sentence gives no side, and Table 2B lists the left and the
    right gyrus for both seeds. Readings are (a) either side or (b) both sides. Reproduced when
    Occipital_Mid responds for both seeds under either reading; partially reproduced when it does
    for one seed. Open are O1, O2, O3, O4, O6 and O9.
- id: table2b-ppi-left-temporal
  statement: For both seeds the coupling that increases with dissonant music also includes the left
    middle temporal gyrus, in the cluster whose peak is in the left middle occipital gyrus.
  source: Table 2B
  inferred: Rows of Table 2B (Temporal Mid L, 60 voxels for each seed). The Results name only the right
    temporal cluster.
  statistics:
  - about: cluster with peak at MNI -42 -76 -1, seed in right calcarine cortex
    test: PPI, one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.40 (z = 4.61); 60 voxels middle and 3 inferior temporal
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  - about: cluster with peak at MNI -48 -76 5, seed in left middle occipital gyrus
    test: PPI, one-sample t-test on contrast images, cluster inference
    statistic: peak t = 5.77 (z = 4.84); 60 voxels middle and 3 inferior temporal
    p: 0.0001
    p_relation: "<"
    corrected: FWE, cluster level
    n: 38 subjects
  criterion: The two PPI maps of the claims above (M4, M6). Reproduced when Temporal_Mid_L responds for
    both seeds; partially reproduced when it does for one. Open are O1, O2, O3, O4, O6 and O9.
- id: table2c-dcm-feedback-model-wins
  statement: Of three models of how dissonance changes the coupling of right middle temporal gyrus and
    left middle occipital gyrus, the one with a connection from temporal to occipital cortex
    (feedback) has the most evidence.
  source: Results, Dynamic Causal Modeling, paragraph 1; Table 2C
  quote: Model 1, in which the left middle occipital gyrus received information from the right middle
    temporal gyrus obtained the most evidence
  expected:
  - quantity: expected posterior probability, model 1 (temporal to occipital)
    value: 0.6874
    tolerance: 0.0687
  - quantity: exceedance probability, model 1 (temporal to occipital)
    value: 0.9104
    tolerance: 0.091
  criterion: DCM by M5, after M1 and M2, with random effects Bayesian model selection over the three
    models. Reproduced when model 1 has the highest exceedance probability and both values are within
    tolerance; partially reproduced when model 1 has the highest exceedance probability only. The values of
    model 2 (0.1499 and 0.0350) and model 3 (0.1627 and 0.0546) are reported beside Table 2C. Open are
    O1, O2, O3, O6 and O10. The input and the structure of the models (O10) can each change which
    model wins, and the paper settles neither.
- id: dcm-modulation-negative
  statement: Averaged over models, dissonance has a small negative modulatory effect (-0.0002) on the
    connection from right middle temporal to left middle occipital gyrus, whose intrinsic
    strength is positive (0.0189).
  source: Results, Dynamic Causal Modeling, paragraph 1
  quote: Bayesian model averaging further indicated a negative modulation effect of dissonance (−0.0002)
    on the connection from the rMTG to the lMOG that changed the strength of the intrinsic connection
    (0.0189)
  expected:
  - quantity: modulation by dissonance of the connection from rMTG to lMOG
    value: -0.0002
    tolerance: 0.00005
    unit: Hz
  - quantity: intrinsic connection from rMTG to lMOG
    value: 0.0189
    tolerance: 0.00189
    unit: Hz
  criterion: Bayesian model averaging of the models of table2c-dcm-feedback-model-wins (M5), mean over
    subjects. Whether the average is over (a) all three models, SPM12's usual family of all models, or
    (b) the winning model only is not stated. Units are from the SI Appendix (rate of change,
    Hz). The tolerance of the modulation is half of its last printed digit, as 10% would be finer than
    the paper prints. Reproduced when, under one reading, both values are within tolerance;
    partially reproduced when the modulation is negative and the intrinsic connection positive. The
    paper gives no test or interval for either. Open are O1, O2, O3, O6 and O10.
  depends_on:
  - table2c-dcm-feedback-model-wins
E
python tools/claims_check.py claims/bravo-2024.yaml paper/10.1073-pnas.2320378121.txt
grep -niE "—|rather" claims/bravo-2024.yaml; git status --short; awk 'length>115' claims/bravo-2024.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bravo-2024.yaml`. The quote and schema check passes with 0 problems, and nothing is committed.

**Text read**
- **Main text:** the PubMed Central full text (PMC11287129), including Methods, Tables 1 and 2 and the legends.
- **Supplement:** the 15-page SI Appendix PDF. Poppler was missing, so I extracted its text with a PDF library installed in the temp directory.
- **Code:** the paper links no analysis code. I read only the titles and descriptions of its two Figshare deposits and opened no data.

**Claims:** 25 in total.

| Field | Claims |
|---|---|
| Quote | 22 (all from the main text) |
| `inferred` note (table-only results) | 3 |
| Statistics | 20 |
| Expected values | 6 |
| Criterion | 25 |

They cover the valence ratings, the activation contrasts (three of them claims of absence), the connectivity analysis (PPI) and the causal modelling (DCM).

**Details the paper leaves open, with the readings named in the file**
- **Event timing:** zero duration or until the next chord. The silent film is either 37 events or one block.
- **Nuisance regressors:** none or six motion parameters.
- **Preprocessing and cluster correction:** SPM12 defaults, with the normalization routine noted as uncertain.
- **"Medial prefrontal" label:** medial or middle frontal region.
- **Subjects:** the paper has 38, while the registry's match record says the dataset lists 43. Use the identified 38 or everyone with complete data.
- **Theory-of-mind > control contrast:** three readings of the mask and two of the contrast.
- **Control dissonance vs control consonance:** the test is not described; taken as a two-sample t-test, with two readings of the input images.
- **PPI:** interaction term with or without deconvolution.
- **DCM:** driving input, model structure, region centre and averaging set. These can change which model wins, so these two claims are the most exposed.

**Missing from the paper**
- Event onsets and durations are not printed; the paper says they are in its Figshare archive.
- The number of runs and volumes, the control subgroup sizes and the DCM specification are not given. The printed t and z values imply subgroups of 22 (consonant) and 16 (dissonant).
- The images of Figures 1 to 4 were not supplied, and no claim needed them.

**Inconsistencies recorded in the file**
- The printed "d" values are differences of mean ratings, not standardized effects.
- The linear trend has impossible error degrees of freedom (5.263; 38 subjects give 37).
- Figure 1 panel letters differ between the Results and the legend.
- The supramarginal response is called bilateral, but Table 2 lists it only on the left.
- Table S6 repeats a left-hemisphere peak for a right-hemisphere cluster.

## End of run

19 turns, 4 minutes, $1.60 at API prices, result: success.
