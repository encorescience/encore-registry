# stephan-otto-2017 · claims · run 52815243594

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

**Agent calls Bash**

```bash
head -c 28000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0169551.txt",
 "limit": 520
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers | head; ls papers/datasets | grep -i -E 'stephan|otto'; cat papers/datasets/stephan-otto-2017.yaml; grep -rl ds000203 --include=* . 2>/dev/null | head
```

```
total 56
drwxr-xr-x  2 runner runner  4096 Dec 30 18:48 .
drwxr-xr-x 20 runner runner  4096 Dec 30 18:48 ..
-rw-r--r--  1 runner runner 47699 Dec 30 18:48 10.1371-journal.pone.0169551.txt
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
celotto-2020.yaml
stephan-otto-2017.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0169551
title: 'Visual Imagery and False Memory for Pictures: A Functional Magnetic Resonance Imaging Study in
  Healthy Participants'
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E 'openfmri|openneuro|github|available|script|code\b' paper/*.txt; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if any(v=='ds000203' for v in x.values() if isinstance(v,str)): print(json.dumps(x,indent=1)[:5000]); return
        for k,v in x.items():
            if k=='ds000203': print(json.dumps(v,indent=1)[:5000])
            else: f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
grep -l 'SPM8\|SPM12' claims/*.yaml | head -20; grep -L '^dataset:' claims/*.yaml | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 14000 claims/huang-2017.yaml; echo; echo =======; grep -n -i -E ' mm\b|peak' claims/washington-2024.yaml claims/richardson-2018.yaml claims/peng-2018.yaml claims/schuck-2016.yaml claims/okuno-2025.yaml claims/decramer-2019.yaml| head -60
```

```
# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
# (doi:10.6080/K0XW4GQ1).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
# P014 montages), so the positions of the P014 montages B to D are not given in words.
# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
# read. The data set's descriptor says its voltages were updated to follow that correction, so
# numbers recorded here are those of the original version of record and may differ from the
# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
# the data set holds; no claim comes from it.
#
# Code: the paper links no analysis code. Models were built with SPM8, ScanIP v4.2 and Abaqus
# v6.11 and fitted with Matlab's Pattern Search (Methods, Computational current-flow models).
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '215,400p' docs/protocol.md; sed -n 520,700p paper/*.txt | grep -v '^$' | head -20; tail -c 300 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,math
try:
    from scipy.stats import t,f
    for T,df in [(4.43,25),(9.62,14),(3,22),(3,21),(4,22),(4,21),(3.8,21),(3,9),(4,9),(4,10),(3.8,10)]: print(T,df,'one',t.sf(T,df),'two',2*t.sf(T,df))
    r=.45;print('r',2*t.sf(r*math.sqrt(24/(1-r*r)),24))
    for R in(.52,.82,.64,.74): F=(R/5)/((1-R)/10);print(R,F,f.sf(F,5,10))
except ImportError as e: print(e)
L=open('paper/10.1371-journal.pone.0169551.txt').read().split('\n')
c=[tuple(map(int,l.split(','))) for l in L if re.fullmatch(r'-?\d+, -?\d+, -?\d+',l.strip())]
s=c[0::2]; print(len(c)); print({tuple(v%3 for v in x) for x in s}); print({tuple(v%3 for v in x) for x in c[1::2]})
E
grep -n -i -E 'atlas' claims/schuck-2016.yaml claims/decramer-2019.yaml claims/huang-2017.yaml claims/peng-2018.yaml claims/okuno-2025.yaml | head -20
grep -h -o 'Acentuaci.n\|reality-monitoring network' paper/*.txt | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A12 'Fig 1' paper/*.txt | cut -c1-400 | head -40; grep -l 'cluster-level' claims/*.yaml | head; grep -h -B2 -A14 -i 'cluster-level' $(grep -l 'cluster-level' claims/*.yaml | head -3) | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import math
def sf(T,n,N=200000):
    c=math.gamma((n+1)/2)/math.sqrt(n*math.pi)/math.gamma(n/2)
    h=T/N; g=lambda x:c*(1+x*x/n)**(-(n+1)/2)
    return .5-h/3*(g(0)+g(T)+sum((4 if i%2 else 2)*g(i*h) for i in range(1,N)))
for T,n in [(4.43,25),(3,22),(4,22),(3.8,22),(3,21),(4,21),(3,9),(4,9),(4,10),(3.8,10),(.45*math.sqrt(24/(1-.45**2)),24)]: print(T,n,'one %.6f two %.6f'%(sf(T,n),2*sf(T,n)))
E
python3 $TMPDIR/t.py
cat > claims/stephan-otto-2017.yaml <<'E'
# Claims for Stephan-Otto et al. (2017), PLoS ONE, "Visual Imagery and False Memory for Pictures:
# A Functional Magnetic Resonance Imaging Study in Healthy Participants",
# doi:10.1371/journal.pone.0169551. Its data are in OpenNeuro ds000203.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5207728, JATS XML flattened to text under
# paper/), main text, Methods, Tables 1 to 5 and the legends. No PDF was supplied. The supplement is
# two figures (S1 Fig and S2 Fig, activity for each trial type at encoding and at recall). Their
# images were not supplied, only their legends, which state no finding, so no claim is made from
# them. The text gives only the title of the Figure 1 legend; the numbers of Figure 1 are in Table 2.
# The bold type the tables use for peak-level significance is lost in the text and is not used.
#
# Code: the paper links none. It names SPM8 under MATLAB 2009a, and Presentation for the stimuli.
# The text supplied has no data availability statement and names no dataset version.
# Of the dataset, only its record in targets/openneuro.json was read (title, and the counts and
# names of files: 26 subjects, two functional runs each). No data file was opened.
#
# DATA THE PAPER USED (Methods)
# - 26 healthy participants (10 female, age mean 37.3, sd 9.1), with education level and verbal IQ
#   (Acentuacion de Palabras test, mean 24.2, sd 5.0).
# - Questionnaires: Launay-Slade Hallucination Scale (LSHS; global score mean 4.5, sd 3.2, range 0 to
#   11; auditory non-verbal and verbal sub-scores), two added items whose sum is the visual imagery
#   score (mean 1.77, sd .95, range 0 to 3), and the Peters Delusion Inventory (mean 4.7, sd 4.5,
#   range 0 to 21).
# - Encoding run: 90 items, 45 as words and 45 as word/picture pairs, 3.5 s each, onset asynchrony
#   5.5 to 9 s (exponential, mean 6.68 s), judged as vegetable or other. Two stimulus versions,
#   counterbalanced. A 6-minute delay with a structural scan followed.
# - Recall run: the 90 labels, 3.5 s each, similar timing, judged as seen with or without picture.
#   Responses and response times recorded, also at encoding.
# - Trial types, set by the response at recall for both runs: PP (picture remembered as picture), PW
#   (picture remembered as word), WW (word remembered as word), WP (word remembered as picture, the
#   false memories). P is all presented pictures, W all presented words.
# - fMRI at 1.5 T, 270 volumes, TR 2 s, TE 40 ms, 26 interleaved slices of 4 mm with 1 mm gap, 64 x 64
#   matrix, 24 cm field of view. The first seven volumes of each run were discarded.
# - Excluded for machine errors: one participant of the low imagery subgroup from encoding (25 left)
#   and two participants outside both imagery subgroups from recall (24 left).
#
# METHODS SHARED BY THE CRITERIA
# M1 Preprocessing (Methods, fMRI data preprocessing). SPM8; realignment to the first image;
#    transformation to SRI24 space with a standard EPI template as target; smoothing with an 8 mm
#    FWHM Gaussian kernel. No slice-timing correction.
# M2 First level (Methods, fMRI data analysis; Results, paragraph 2). Event-related model per run with
#    four event types (PP, PW, WW, WP), canonical HRF plus its time derivative as a nuisance
#    regressor, six motion parameters, 200 s high-pass filter, AR(1). Missed responses are not
#    modeled. Contrasts between event types are linear contrasts on the canonical HRF regressors.
# M3 Whole-sample group test. One-sample t-test over participants with sex and verbal IQ as
#    covariates (Results, paragraph 2; titles of Tables 1 and 3), 25 at encoding and 24 at recall.
# M4 Imagery subgroup test. Two-sample t-test of high against low imagery participants, with sex,
#    verbal IQ, auditory hallucination proneness and delusion proneness as covariates (titles of
#    Tables 2 and 4); 7 against 8 at encoding, 7 against 9 at recall. Direction high > low (the
#    Results say "high vs. low"; the Discussion that high imagers activated the areas more).
# M5 Threshold (Methods, fMRI data analysis, paragraph 3). Voxel T = 3.0 uncorrected, then clusters
#    with FWE-corrected p < 0.05. Where clusters spanned several structures the voxel threshold was
#    raised to T = 3.8 to 4.0, with the same cluster rule. The tables print the raised value beside
#    the contrast, and that value is used for it; contrasts with none printed, and those with
#    no significant result, use T = 3.0. P > W is the exception, with voxel FWE p < 0.05 (Table 1).
#    The T value governs, not the p printed beside it, since a T of 4.0 has a larger p in the
#    subgroup tests, which have about 9 or 10 degrees of freedom.
# M6 Labels (Methods, fMRI data analysis, paragraph 3). Peaks are labeled with the SRI24/TZO
#    parcellation, based on Tzourio-Mazoyer et al. The atlas is public software, not data.
# All printed SRI24 coordinates fall on one 3 mm grid, so the tables' cluster sizes are read as
# counts of 3 mm isotropic voxels. This is inferred; the paper does not state the voxel size.
#
# DETAILS THE PAPER LEAVES OPEN, NAMED IN THE CRITERIA
# O1 Event duration in the first-level model. Readings (a) zero, events as impulses, SPM's usual form of
#    an event-related model; (b) 3.5 s, the time each item was shown.
# O2 Normalization target. "SRI24 space" and "a standard EPI template" are both named, and tables give
#    SRI24 and MNI coordinates. Readings (a) an EPI template in SRI24 space, with SRI24 coordinates
#    and SRI24/TZO labels; (b) SPM's EPI template in MNI space, with the MNI coordinates and the
#    Tzourio-Mazoyer (AAL) labels.
# O3 Variances in the two-sample t-test of M4. Readings (a) unequal, SPM8's default; (b) equal.
# O4 When a named region counts as found. The paper gives labels and peaks, and no rule for matching
#    a new map to them. Readings (a) a significant cluster has a listed local maximum (SPM's
#    default table, three maxima at least 8 mm apart) with that region's label; (b) a significant
#    cluster has a voxel within 8 mm of a peak the paper prints for that region. The 8 mm is this
#    file's choice, equal to the paper's smoothing kernel. Lateral occipital complex is
#    not a label of that parcellation, so it is judged under (b) alone.
# O5 Which sub-score is "auditory hallucination proneness". Methods name auditory non-verbal and verbal
#    scores and not which LSHS items form them. Readings (a) the sum of both; (b) verbal alone;
#    (c) non-verbal alone.
# O6 Whether the 270 volumes include the seven discarded ones, and whether event times count from the
#    first volume collected or the first kept. This is a fact about the files, to be settled from
#    their volume counts and event times. 90 trials at a mean 6.68 s take about 600 s and 270 volumes
#    take 540 s, so the paper's numbers for the run do not agree with each other.
# O7 How a participant's response times of one type are summarized. Readings (a) mean, (b) median.
# For findings of presence, a claim holds if it holds under one combination of the readings, and every
# combination is shown. Absence is judged once, on the paper's test with the (a) reading of
# O1, O2, O3 and O5, and the others are shown as variants. Centering of covariates is standard
# (grand mean) and does not change the group effects tested here with an equivalent contrast.
# A participant with no trial of a type a contrast needs cannot enter it; the paper mentions none, so
# any such case is reported.
# Cluster sizes and p-values are recorded from the paper and shown beside the new ones. They do not
# decide, since they shift with software and template.
schema_version: 2
paper: doi:10.1371/journal.pone.0169551
claims:
- id: recall-scores
  statement: Of 45 presented pictures, participants correctly remembered 25.4 as pictures on average
    (sd 7.4), and of 45 presented words they falsely remembered 9.5 as pictures (sd 6.7).
  source: Results, paragraph 1
  quote: The number of presented pictures correctly remembered as pictures out of 45 presented
    pictures was m = 25.4 (sd = 7.4). The number of presented words erroneously remembered as
    pictures (false memories) out of 45 presented words was m = 9.5 (sd = 6.7)
  expected:
  - quantity: mean number of PP trials per participant
    value: 25.4
    tolerance: 2.54
    unit: trials of 45
  - quantity: mean number of WP trials per participant
    value: 9.5
    tolerance: 0.95
    unit: trials of 45
  criterion: Per participant, counts of PP and WP trials from the recall responses, averaged over
    participants. The tolerance is 10% and not the sd, because the sd describes how participants
    differ and not the uncertainty of the mean in the same participants. The sample is taken as all
    26, as the t(25) of the next sentence implies; the means over the 24 participants with usable
    recall fMRI are shown as a variant. The sds are shown beside the paper's.
- id: rt-false-memories-longer
  statement: Response times at recall were longer for false memories of pictures (1860 ms) than for
    correct memories of presented pictures (1576 ms).
  source: Results, paragraph 1
  quote: Longer response times were observed for the false remembering of non-presented pictures than
    for the correct remembering of presented pictures (m = 1860 ms, sd = 478 ms vs. m = 1576 ms, sd
    = 377 ms; t(25) = 4.43, p <.0001)
  statistics:
  - test: t-test (25 degrees of freedom)
    statistic: t(25) = 4.43
    p: 0.0001
    p_relation: "<"
    n: 26 participants
  expected:
  - quantity: mean response time, WP
    value: 1860
    tolerance: 186
    unit: ms
  - quantity: mean response time, PP
    value: 1576
    tolerance: 157.6
    unit: ms
  criterion: Per participant, the response time of WP and of PP trials in the recall run, summarized as
    in O7 (mean or median, both run), then a paired t-test of WP against PP over the 26
    participants. The paper does not call the test paired; 25 degrees of freedom with 26 participants
    imply it. Sidedness is open and does not decide, as t(25) = 4.43 has p below 0.001 either way (the
    printed p < .0001 fits a one-sided test). Tolerances are 10%, for the reason given in
    recall-scores. Reproduced when, under one reading, both means are within tolerance and WP is
    slower with two-sided p < 0.05; partially reproduced when the test holds and a mean is outside
    tolerance.
- id: imagery-subgroups
  statement: The visual imagery score separates a high imagery subgroup (7 participants, mean 2.86)
    from a low imagery subgroup (9 participants, mean .67), a highly significant difference.
  source: Methods, Scales for visual imagery, hallucinations and delusion proneness, paragraph 1
  quote: The two subgroups were highly significantly different with regard to the visual imagery score
    (t(14) = 9.62, p <.0001)
  statistics:
  - test: t-test (14 degrees of freedom)
    statistic: t(14) = 9.62
    p: 0.0001
    p_relation: "<"
    n: 7 high and 9 low imagery participants
  expected:
  - quantity: participants in the high imagery subgroup
    value: 7
    tolerance: 0
    unit: participants
  - quantity: participants in the low imagery subgroup
    value: 9
    tolerance: 0
    unit: participants
  - quantity: mean visual imagery score, high subgroup
    value: 2.86
    tolerance: 0.286
  - quantity: mean visual imagery score, low subgroup
    value: 0.67
    tolerance: 0.067
  - quantity: t, high against low
    value: 9.62
    tolerance: 0.962
  criterion: The imagery score is the sum of the two added items, each rated 0 to 3. Low is a score of 0
    or 1. High is a rating of at least 2 on either item. The ten participants who scored 2 as 1 on
    each item are in neither (Methods). If only the sum is available, a score of 3 or more is
    high, as it needs one rating of 2 or more, and a score of 2 cannot be assigned without the
    items. Two-sample t-test with pooled variance, as 14 degrees of freedom imply. Counts are
    exact, so their tolerance is zero. Reproduced when all values are within tolerance.
- id: imagery-correlates-with-proneness
  statement: The visual imagery score correlates with the auditory hallucination proneness score (r =
    .45) and with the delusion proneness score (rho = .45).
  source: Results, Role of visual imagery in encoding-related brain activation, paragraph 1
  quote: It correlated significantly with the auditory hallucination proneness score (r = .45, p
    <.025) and with the delusion proneness score (ρ = .45, p <.025)
  statistics:
  - about: visual imagery score and auditory hallucination proneness score
    test: correlation, r
    statistic: r = .45
    p: 0.025
    p_relation: "<"
  - about: visual imagery score and delusion proneness score
    test: correlation, rho
    statistic: ρ = .45
    p: 0.025
    p_relation: "<"
  expected:
  - quantity: r, imagery and auditory hallucination proneness
    value: 0.45
    tolerance: 0.045
  - quantity: rho, imagery and delusion proneness
    value: 0.45
    tolerance: 0.045
  criterion: Over participants, the Pearson correlation (read from the symbol r) with auditory
    hallucination proneness and the Spearman correlation (read from ρ) with the Peters Delusion
    Inventory score. The sample is not stated; readings are all 26 participants, and the 25 with
    usable encoding fMRI, as the sentence stands in the encoding section. The auditory score has the
    readings of O5. Reproduced when, under one combination, both coefficients are within tolerance
    with two-sided p < 0.05; partially reproduced when one is, or when both are significant and
    positive but outside tolerance.
- id: imagery-lower-than-norm
  statement: The sample as a whole had a lower visual imagery score (mean 1.77) than 210 participants
    from the general population (mean 2.33).
  source: Discussion, paragraph 6
  quote: our sample as a whole presented lower than average propensity to visual imagery, as
    demonstrated retrospectively by a validation study of the two items designed to investigate this
    dimension (visual score ... m = 1.77, range ... 0–3 in our whole sample vs. m = 2.33, range ...
    0–6 in 210 participants from the general population
  expected:
  - quantity: mean visual imagery score, whole sample
    value: 1.77
    tolerance: 0.177
  - quantity: mean visual imagery score, 210 participants of the validation study
    value: 2.33
    tolerance: 0.233
  criterion: The comparison needs the scores of the 210 participants, which the paper gives as a personal
    communication (Sara Siddi) with no deposit named, and reports no test for. The mean of the
    study's own 26 participants can be checked alone, and does not settle the claim by itself.
- id: table1-pictures-over-words
  statement: At encoding, word/picture pairs activated the bilateral fusiform and lingual gyri and the
    left middle occipital gyrus more than words alone (P > W).
  source: Results, Perception, paragraph 1; Table 1, upper section
  quote: The presentation of word/picture pairs activated bilateral fusiform and lingual gyri, as well
    as the left middle occipital gyrus
  statistics:
  - about: left fusiform cluster, 338 voxels, SRI24 peak -27, -70, -16
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: right fusiform cluster, 639 voxels, SRI24 peak 24, -64, -13
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: right and left lingual cluster, 111 voxels, SRI24 peak -3, -85, -19
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: left middle occipital cluster, 73 voxels, SRI24 peak -33, -82, -4
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  criterion: M1 to M3, encoding run, with P > W as the PP and PW events against the WW and WP events,
    equal weights within each side (the paper gives no weights; weighting by trial number is shown
    as a variant). Threshold is voxel-level FWE p < 0.05 (Table 1), the four clusters being
    significant at cluster level as well. Regions are judged by O4, under O1 and O2. They are left
    fusiform, right fusiform, lingual (one cluster labeled right and left) and left middle
    occipital. Reproduced when all four are found; partially reproduced when one to three are.
- id: table1-words-over-pictures
  statement: At encoding, words alone activated the right supramarginal gyrus and right inferior parietal
    lobe more than word/picture pairs (W > P).
  source: Results, Perception, paragraph 1; Table 1, upper section
  quote: The presentation of words without pictures activated the right supramarginal gyrus and the right
    inferior parietal lobe
  statistics:
  - about: right supramarginal and inferior parietal cluster, 265 voxels, SRI24 peaks 57, -49, 32 and
      45, -52, 44
    test: one-sample t-test, cluster level
    p: 0.002
    corrected: FWE
    n: 25 participants
  criterion: The reverse of the contrast of table1-pictures-over-words, at voxel T = 3.0 and cluster FWE
    p < 0.05 (M5; Table 1 prints the voxel FWE threshold beside P > W only). Regions by O4,
    under O1 and O2. Reproduced when right supramarginal gyrus and right inferior parietal lobe are both
    found; partially reproduced when one is.
- id: table1-encoding-pictures-loc
  statement: Successful encoding of pictures (PP > PW) activated the lateral occipital complex, which the
    paper calls bilateral. In Table 1 the left cluster passes the cluster threshold and the right does
    not (FWE p = 0.107, FDR p = 0.055).
  source: Results, Encoding, Correct subsequent memories, paragraph 1; Table 1, middle section
  quote: The contrast presented pictures remembered as pictures (PP) > presented pictures remembered as
    words (PW) , used to study the successful encoding of pictures, resulted in a bilateral
    activation of the lateral occipital complex
  statistics:
  - about: left lateral occipital complex, 203 voxels, SRI24 peak -39, -64, -13
    test: one-sample t-test, cluster level
    p: 0.006
    corrected: FWE
    n: 25 participants
  - about: right lateral occipital complex, 101 voxels, SRI24 peak 36, -64, -13
    test: one-sample t-test, cluster level
    p: 0.107
    corrected: FWE
    n: 25 participants
  - about: right lateral occipital complex, the same cluster
    test: one-sample t-test, cluster level
    p: 0.055
    corrected: FDR
    n: 25 participants
  criterion: M1 to M3, encoding run, PP > PW, voxel T = 3.0. Location by O4 (b) alone, under O1 and O2. The
    left cluster must have FWE p < 0.05. The right cluster failed that threshold in the paper, so
    two readings of "bilateral" are named, (a) as in Table 1, a right cluster at voxel T = 3.0 with
    any cluster p, and (b) as the Methods' threshold has it, a right cluster with FWE p < 0.05.
    Reproduced when the left cluster is found and the right is found under (a) or (b); partially
    reproduced when only one side is found. Which of (a) and (b) holds is stated.
- id: table1-encoding-words-none
  statement: Successful encoding of words (WW > WP) gave no significant activation at encoding.
  source: Results, Encoding, Correct subsequent memories, paragraph 1; Table 1, middle section
  quote: To study the successful encoding of word-only trials we used the contrast presented words
    remembered as words (WW) > presented words remembered as pictures (WP) , for which no significant
    activation was observed
  criterion: A claim of absence, on the paper's test, M1 to M3 on the encoding run, WW > WP, voxel T = 3.0
    and cluster FWE p < 0.05 (M5). Reproduced when no cluster passes; not reproduced when one
    does. The largest cluster, its peak T and its p are given either way.
- id: table1-encoding-words-over-pictures
  statement: At encoding, words remembered as words activated more than pictures remembered as pictures
    (WW > PP) the anterior cingulate and medial superior frontal gyri, precuneus, right middle
    temporal, angular and inferior parietal areas, left middle temporal gyrus and left angular gyrus.
    The left angular cluster does not pass the FWE threshold in Table 1 (FWE p = 0.099, FDR p = 0.050).
  source: Results, Encoding, Correct subsequent memories, paragraph 1; Table 1, middle section
  quote: when the contrast presented words remembered as words (WW) > presented pictures remembered as
    pictures (PP) was considered, numerous activations were observed (see Table 1 , middle section)
  statistics:
  - about: right anterior cingulate and left medial superior frontal cluster, 261 voxels, SRI24 peaks 12,
      23, 26 and -6, 23, 32
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: right and left precuneus cluster, 264 voxels, SRI24 peak 3, -73, 26
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: right middle temporal, angular and inferior parietal cluster, 437 voxels, SRI24 peaks 48, -61,
      2, 48, -70, 20 and 39, -52, 35
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 25 participants
  - about: left middle temporal cluster, 180 voxels, SRI24 peak -63, -34, -7
    test: one-sample t-test, cluster level
    p: 0.005
    corrected: FWE
    n: 25 participants
  - about: left angular cluster, 91 voxels, SRI24 peak -45, -67, 20
    test: one-sample t-test, cluster level
    p: 0.099
    corrected: FWE
    n: 25 participants
  - about: left angular cluster, the same
    test: one-sample t-test, cluster level
    p: 0.05
    corrected: FDR
    n: 25 participants
  criterion: M1 to M3, encoding run, WW > PP, voxel T = 3.0 and cluster FWE p < 0.05. Judged on the four
    clusters that pass FWE in Table 1, a cluster counting as found when at least one of its named
    regions is found by O4, under O1 and O2. Reproduced when all four are found; partially
    reproduced when one to three are. The left angular cluster is reported with its p and does not
    decide, as it fails the paper's own threshold.
- id: table1-false-memory-none-over-ww
  statement: At encoding, words later falsely remembered as pictures gave no more activation than words
    correctly remembered as words (WP > WW) in the whole sample.
  source: Table 1, lower section; Results, False subsequent memories of pictures, paragraph 1
  inferred: Table 1 lists WP > WW as N. S.; the Results introduce the contrast and state only the
    result of WP > PP.
  criterion: A claim of absence, on the paper's test, M1 to M3 on the encoding run, WP > WW, voxel T = 3.0
    and cluster FWE p < 0.05 (M5). Reproduced when no cluster passes; not reproduced when one
    does. The largest cluster, its peak T and its p are given either way.
- id: table1-false-memory-over-pp
  statement: At encoding, words later falsely remembered as pictures activated the right supramarginal
    gyrus and right superior parietal lobe more than pictures correctly remembered (WP > PP).
  source: Results, False subsequent memories of pictures, paragraph 1; Table 1, lower section
  quote: The contrast WP > PP , used to evaluate whether false subsequent memories of non-presented
    pictures differed from correct subsequent memories of presented pictures, showed significant
    activation of the right supramarginal gyrus and right superior parietal lobe
  statistics:
  - about: right supramarginal and superior parietal cluster, 184 voxels, SRI24 peaks 57, -49, 29 and 36,
      -67, 41
    test: one-sample t-test, cluster level
    p: 0.01
    corrected: FWE
    n: 25 participants
  criterion: M1 to M3, encoding run, WP > PP, voxel T = 3.0 and cluster FWE p < 0.05. Regions by O4,
    under O1 and O2. Reproduced when right supramarginal gyrus and right superior parietal lobe
    are both found; partially reproduced when one is.
- id: table2-imagery-correct-none
  statement: At encoding, high and low imagery participants did not differ in the contrasts for correct
    subsequent memories (PP > PW, WW > WP and WW > PP).
  source: Results, Role of visual imagery in encoding-related brain activation, paragraph 2; Table 2
  quote: The contrasts for correct subsequent memories (PP > PW, WW > WP and WW > PP) did not yield any
    significant activation
  depends_on:
  - imagery-subgroups
  criterion: A claim of absence, on the paper's test, M1, M2 and M4 on the encoding run, each of the three
    contrasts, high > low, voxel T = 3.0 and cluster FWE p < 0.05 (M5). Reproduced when no cluster
    passes in any of the three; not reproduced when one does. Low > high is shown as a variant, as
    the paper does not say it was tested. The largest cluster of each contrast is given either way.
- id: table2-imagery-wp-ww
  statement: When encoding words later falsely remembered as pictures, against words correctly remembered
    (WP > WW), high imagery participants activated the right and left amygdala and the left inferior
    occipital gyrus more than low imagery participants.
  source: Results, Role of visual imagery in encoding-related brain activation, paragraph 2; Table 2;
    Figure 1
  quote: the contrasts for false subsequent memories of pictures (WP > WW and WP > PP) yielded significant
    activation in various brain regions, notably the amygdala and the left inferior occipital gyrus
  statistics:
  - about: right amygdala cluster, 114 voxels, SRI24 peak 30, -1, -13
    test: two-sample t-test, cluster level
    p: 0.002
    corrected: FWE
    n: 7 high and 8 low imagery participants
  - about: left amygdala cluster, 94 voxels, SRI24 peak -27, -4, -13
    test: two-sample t-test, cluster level
    p: 0.006
    corrected: FWE
    n: 7 high and 8 low imagery participants
  - about: left inferior occipital cluster, 60 voxels, SRI24 peak -39, -67, -22
    test: two-sample t-test, cluster level
    p: 0.046
    corrected: FWE
    n: 7 high and 8 low imagery participants
  depends_on:
  - imagery-subgroups
  criterion: M1, M2 and M4, encoding run, WP > WW, high > low, voxel T = 4.0 (Table 2) and cluster FWE p <
    0.05. Regions by O4, under O1, O2, O3 and O5. Reproduced when right amygdala, left amygdala and
    left inferior occipital gyrus are all found; partially reproduced when one or two are. The map
    at T = 3.0 is shown as a variant.
- id: table2-imagery-wp-pp
  statement: When encoding words later falsely remembered as pictures, against pictures correctly
    remembered (WP > PP), high imagery participants activated the left amygdala, right insula, left
    inferior occipital gyrus and precuneus more than low imagery participants.
  source: Table 2; Results, Role of visual imagery in encoding-related brain activation, paragraph 2;
    Discussion, paragraph 3
  quote: When processing words later erroneously remembered as pictures, people with high visual imagery
    abilities also activated the amygdala, the insula and the precuneus significantly more than did
    their counterparts with lower imaging abilities
  statistics:
  - about: left amygdala cluster, 61 voxels, SRI24 peak -30, -7, -16
    test: two-sample t-test, cluster level
    p: 0.025
    corrected: FWE
    n: 7 high and 8 low imagery participants
  - about: right insula cluster, 76 voxels, SRI24 peak 39, -10, 11
    test: two-sample t-test, cluster level
    p: 0.009
    corrected: FWE
    n: 7 high and 8 low imagery participants
  - about: left inferior occipital cluster, 94 voxels, SRI24 peak -39, -70, -25
    test: two-sample t-test, cluster level
    p: 0.003
    corrected: FWE
    n: 7 high and 8 low imagery participants
  - about: right and left precuneus cluster, 53 voxels, SRI24 peak 3, -67, 5
    test: two-sample t-test, cluster level
    p: 0.043
    corrected: FWE
    n: 7 high and 8 low imagery participants
  depends_on:
  - imagery-subgroups
  criterion: As table2-imagery-wp-ww, for WP > PP, voxel T = 4.0 (Table 2) and cluster FWE p < 0.05.
    Reproduced when left amygdala, right insula, left inferior occipital gyrus and precuneus (either
    side, one cluster labeled right and left) are all found; partially reproduced when one to three
    are.
- id: encoding-hallucination-none
  statement: At encoding, participants with high and low global hallucination proneness did not differ in
    the false memory contrasts (WP > WW and WP > PP), which the paper takes as specificity of the
    imagery effect.
  source: Results, Role of visual imagery in encoding-related brain activation, last paragraph
  quote: we contrasted the subjects with high (n = 8) vs. low (n = 8) global hallucination proneness score
    after controlling for sex, verbal IQ, visual imagery score, and delusion proneness. The contrasts
    WP > WW and WP > PP did not yield any significant activation
  criterion: A claim of absence, on the paper's test. Subgroups are global LSHS score (without the two added
    items) of 6 or more against 2 or less (Methods, Scales, paragraph 2), 8 and 8 at encoding. M1
    and M2, then a two-sample t-test with sex, verbal IQ, visual imagery score and delusion
    proneness as covariates, high > low, voxel T = 3.0 and cluster FWE p < 0.05 (M5). Reproduced
    when no cluster passes in either contrast; not reproduced when one does. Subgroup sizes that
    differ from the paper's are reported. The largest cluster of each contrast is given either way.
- id: encoding-delusion-none
  statement: At encoding, participants with high and low delusion proneness did not differ in the false
    memory contrasts (WP > WW and WP > PP).
  source: Results, Role of visual imagery in encoding-related brain activation, last paragraph
  quote: contrasting the high (n = 11) vs. low (n = 9) delusion proneness scorers after controlling for sex,
    verbal IQ, visual imagery score, and auditory hallucination proneness score, did not yield any
    significant activation either
  criterion: A claim of absence, as encoding-hallucination-none, with subgroups by Peters Delusion Inventory
    score of 6 or more against 2 or less (Methods, Scales, paragraph 2), 11 and 9 at encoding, and
    sex, verbal IQ, visual imagery score and auditory hallucination proneness as covariates. The
    contrasts are read as WP > WW and WP > PP, those of the sentence before. Reproduced when no
    cluster passes in either; not reproduced when one does.
- id: table3-recall-pp-pw
  statement: At recall, pictures correctly remembered activated more than pictures remembered as words (PP >
    PW) the left calcarine and lingual gyri, the right and left caudate, the left precuneus, and the
    left inferior parietal lobe and angular gyrus.
  source: Results, Recall, Correct memories, paragraph 1; Table 3
  quote: The same analyses as those conducted in the encoding data showed activation only in the contrast
    presented pictures remembered as pictures > presented pictures remembered as words (PP > PW)
  statistics:
  - about: left calcarine and lingual cluster, 91 voxels, SRI24 peak -6, -88, -16
    test: one-sample t-test, cluster level
    p: 0.008
    corrected: FWE
    n: 24 participants
  - about: right caudate cluster, 94 voxels, SRI24 peak 6, 11, 2
    test: one-sample t-test, cluster level
    p: 0.007
    corrected: FWE
    n: 24 participants
  - about: left caudate cluster, 89 voxels, SRI24 peak -9, 2, 8
    test: one-sample t-test, cluster level
    p: 0.009
    corrected: FWE
    n: 24 participants
  - about: left precuneus cluster, 57 voxels, SRI24 peak -6, -79, 23
    test: one-sample t-test, cluster level
    p: 0.038
    corrected: FWE
    n: 24 participants
  - about: left inferior parietal and angular cluster, 69 voxels, SRI24 peaks -42, -67, 35 and -39, -67, 23
    test: one-sample t-test, cluster level
    p: 0.022
    corrected: FWE
    n: 24 participants
  criterion: M1 to M3, recall run, PP > PW, voxel T = 3.90 (Table 3) and cluster FWE p < 0.05. A cluster of
    Table 3 counts as found when at least one of its named regions is found by O4, under O1 and O2.
    Reproduced when all five are found; partially reproduced when one to four are. That the other
    contrasts give nothing is judged in table3-recall-ww-none and table3-recall-false-none.
- id: table3-recall-pp-ww
  statement: At recall, pictures correctly remembered activated the left and right caudate and the left
    calcarine and lingual gyri more than words correctly remembered (PP > WW).
  source: Results, Recall, Correct memories, paragraph 1; Table 3
  quote: we included the contrast presented pictures remembered as pictures > presented words remembered as
    words (PP > WW) ... This latter contrast also yielded significant activations
  statistics:
  - about: left and right caudate cluster, 369 voxels, SRI24 peaks -15, -4, 23 and 9, -4, 14
    test: one-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 24 participants
  - about: left calcarine and lingual cluster, 49 voxels, SRI24 peak -6, -88, -16
    test: one-sample t-test, cluster level
    p: 0.021
    corrected: FWE
    n: 24 participants
  criterion: M1 to M3, recall run, PP > WW, voxel T = 4.00 (Table 3) and cluster FWE p < 0.05. Regions by
    O4, under O1 and O2. Reproduced when left caudate, right caudate, and left calcarine or lingual
    gyrus are all found; partially reproduced when one or two are.
- id: table3-recall-ww-none
  statement: At recall, words correctly remembered as words gave no more activation than words falsely
    remembered as pictures (WW > WP) or pictures correctly remembered (WW > PP).
  source: Table 3; Results, Recall, Correct memories, paragraph 1
  inferred: Table 3 lists WW > WP and WW > PP as N. S.; the Results say only that activation was seen in
    PP > PW alone among the contrasts also run at encoding.
  criterion: A claim of absence, on the paper's test, M1 to M3 on the recall run, WW > WP and WW > PP, voxel
    T = 3.0 and cluster FWE p < 0.05 (M5). Reproduced when no cluster passes in either; not
    reproduced when one does. The largest cluster of each is given either way.
- id: table3-recall-false-none
  statement: At recall, false memories of pictures gave no significant activation in the whole sample (WP >
    WW and WP > PP).
  source: Results, Recall, False memories of pictures, paragraph 1; Table 3
  quote: No significant activation was observed for the contrasts reflecting the false memories of
    non-presented pictures
  criterion: A claim of absence, on the paper's test, M1 to M3 on the recall run, WP > WW and WP > PP, voxel
    T = 3.0 and cluster FWE p < 0.05 (M5). Reproduced when no cluster passes in either; not
    reproduced when one does. The largest cluster of each is given either way.
- id: table4-imagery-pp-ww
  statement: At recall, high imagery participants activated the left precentral and postcentral gyri more
    than low imagery participants when correctly remembering pictures, against words (PP > WW).
  source: Results, Role of visual imagery in recall-related brain activation, paragraph 1; Table 4
  quote: A significant activation of the left precentral and postcentral gyri was observed for the correct
    remembering of presented pictures (PP > WW)
  statistics:
  - about: left precentral and postcentral cluster, 104 voxels, SRI24 peak -30, -43, 50
    test: two-sample t-test, cluster level
    p: 0.007
    corrected: FWE
    n: 7 high and 9 low imagery participants
  depends_on:
  - imagery-subgroups
  criterion: M1, M2 and M4, recall run, PP > WW, high > low, voxel T = 3.8 (Table 4) and cluster FWE p < 0.05.
    Regions by O4, under O1, O2, O3 and O5. Table 4 gives one peak for both gyri, so under O4 (b)
    they are found together. Reproduced when both gyri are found; partially reproduced when one is.
- id: table4-imagery-correct-none
  statement: At recall, high and low imagery participants did not differ in the other correct memory
    contrasts (PP > PW, WW > WP and WW > PP).
  source: Table 4
  inferred: Table 4 lists the three contrasts as N. S.; no sentence of the Results states it.
  depends_on:
  - imagery-subgroups
  criterion: A claim of absence, on the paper's test, M1, M2 and M4 on the recall run, each of the three
    contrasts, high > low, voxel T = 3.0 and cluster FWE p < 0.05 (M5). Reproduced when no cluster
    passes in any of the three; not reproduced when one does. WW > PP is the reverse of the
    contrast of table4-imagery-pp-ww, so high > low in it is low > high in that one. The largest
    cluster of each is given either way.
- id: table4-imagery-wp-ww
  statement: When falsely remembering pictures at recall, against words correctly remembered (WP > WW), high
    imagery participants activated the left middle frontal gyrus and the inferior and superior parietal
    lobes of both sides more than low imagery participants.
  source: Results, Role of visual imagery in recall-related brain activation, paragraph 1; Table 4;
    Figure 2A
  quote: Activation of the left middle frontal gyrus and bilateral activation of the inferior and superior
    parietal lobes during the false remembering of non-presented pictures when compared to correct
    remembering of words presented as words (contrast WP > WW)
  statistics:
  - about: left middle frontal cluster, 199 voxels, SRI24 peak -36, 17, 38
    test: two-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 7 high and 9 low imagery participants
  - about: left inferior and superior parietal cluster, 197 voxels, SRI24 peaks -36, -64, 38 and -21, -70, 38
    test: two-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 7 high and 9 low imagery participants
  - about: right inferior and superior parietal cluster, 141 voxels, SRI24 peaks 30, -61, 29 and 27, -64, 41
    test: two-sample t-test, cluster level
    p: 0.001
    corrected: FWE
    n: 7 high and 9 low imagery participants
  depends_on:
  - imagery-subgroups
  criterion: M1, M2 and M4, recall run, WP > WW, high > low, voxel T = 4.0 (Table 4) and cluster FWE p <
    0.05. Regions by O4, under O1, O2, O3 and O5. The five regions are left middle frontal gyrus,
    and inferior and superior parietal lobe on each side. Reproduced when all five are found;
    partially reproduced when one to four are. The map at T = 3.0 is shown as a variant.
- id: table4-imagery-wp-pp
  statement: When falsely remembering pictures at recall, against pictures correctly remembered (WP > PP),
    high imagery participants activated the left inferior and superior parietal lobe more than low
    imagery participants.
  source: Table 4; Figure 2B; Results, Role of visual imagery in recall-related brain activation,
    paragraph 1
  quote: Activation of the left inferior and superior parietal lobe during the false remembering of
    non-presented pictures when compared to correct remembering of presented pictures (contrast WP >
    PP)
  statistics:
  - about: left inferior and superior parietal cluster, 55 voxels, SRI24 peaks -36, -61, 38 and -24, -67, 38
    test: two-sample t-test, cluster level
    p: 0.036
    corrected: FWE
    n: 7 high and 9 low imagery participants
  depends_on:
  - imagery-subgroups
  criterion: As table4-imagery-wp-ww, for WP > PP, voxel T = 4.0 (Table 4) and cluster FWE p < 0.05.
    Reproduced when left inferior and left superior parietal lobe are both found; partially
    reproduced when one is.
- id: recall-hallucination-none
  statement: At recall, participants with high and low global hallucination proneness did not differ in the
    false memory contrasts (WP > WW and WP > PP).
  source: Results, Role of visual imagery in recall-related brain activation, last paragraph
  quote: we contrasted the subjects with high (n = 7) vs. low (n = 7) global hallucination proneness score
    after controlling for sex, verbal IQ, visual imagery score, and delusion proneness score. No
    significant activations were observed for the false memories related contrasts WP > WW and WP > PP
  criterion: A claim of absence, as encoding-hallucination-none, on the recall run, with 7 and 7
    participants (Methods, Scales, paragraph 2). Reproduced when no cluster passes in either
    contrast; not reproduced when one does.
- id: recall-delusion-none
  statement: At recall, participants with high and low delusion proneness did not differ in the false memory
    contrasts (WP > WW and WP > PP).
  source: Results, Role of visual imagery in recall-related brain activation, last paragraph
  quote: Contrasting the high (n = 10) vs. low (n = 9) delusion proneness scorers after controlling for sex,
    verbal IQ, visual imagery score, and auditory hallucination proneness score did not yield any
    significant activation in those contrasts either
  criterion: A claim of absence, as encoding-delusion-none, on the recall run, with 10 and 9 participants
    (Methods, Scales, paragraph 2). Reproduced when no cluster passes in either contrast; not
    reproduced when one does.
- id: scores-not-associated-with-imagery
  statement: Visual imagery subgroup was not associated, even as a trend, with any of the four recall scores
    (numbers of PP, PW, WP and WW responses).
  source: Results, Associations of visual imagery with scores and response times in the recall task,
    paragraph 1
  quote: No significant or trend level association with visual imagery was observed for any of the four scores
    (number of pictures correctly remembered as pictures, number of pictures remembered as words,
    number of words remembered as pictures, and number of words correctly remembered as words)
  depends_on:
  - imagery-subgroups
  criterion: A claim of absence, on the paper's test, for each score a linear regression over the 16 high and
    low imagery participants with subgroup, auditory hallucination proneness, delusion proneness, sex
    and verbal IQ as predictors (same paragraph), and the p of the subgroup coefficient, two-sided.
    The paper gives no bound for a trend; p < 0.10 is used as the usual one (Table 5 marks p = .051
    as a trend). Reproduced when all four p are 0.10 or more; partially reproduced when the lowest
    lies between 0.05 and 0.10; not reproduced when one is below 0.05. Coefficients are given either
    way.
- id: table5-imagery-slower-false-memories
  statement: High imagery participants took longer than low imagery participants to respond when falsely
    remembering pictures (estimated marginal means 2224 against 1596 ms; β = .83).
  source: Results, Associations of visual imagery with scores and response times in the recall task,
    paragraph 1; Table 5
  quote: Data showed that the 7 participants with high visual imagery score presented longer response times for
    these false memories than did the 9 participants with low visual imagery score (estimated marginal
    means ... 2224 ms vs. 1596 ms)
  statistics:
  - about: visual imagery subgroup coefficient
    test: linear regression
    statistic: β = .83
    p: 0.01
    p_relation: "<"
    n: 16 participants (7 high, 9 low)
  - about: whole model
    test: F test
    statistic: F = 3.5, R2 = .64
    p: 0.05
    n: 16 participants (7 high, 9 low)
  depends_on:
  - imagery-subgroups
  expected:
  - quantity: estimated marginal mean response time, WP, high imagery
    value: 2224
    tolerance: 222.4
    unit: ms
  - quantity: estimated marginal mean response time, WP, low imagery
    value: 1596
    tolerance: 159.6
    unit: ms
  - quantity: standardized coefficient of imagery subgroup
    value: 0.83
    tolerance: 0.083
  - quantity: R squared of the model
    value: 0.64
    tolerance: 0.064
  criterion: Linear regression over the 16 participants of each one's WP response time at recall (O7) on
    subgroup, auditory hallucination proneness (O5), delusion proneness, age and verbal IQ (same
    paragraph; age replaces sex). β is read as the standardized coefficient, and marginal means are
    taken at the mean of the covariates, the usual definition. Reproduced when, under one combination
    of O5 and O7, the subgroup coefficient is positive with two-sided p < 0.05 and all four expected
    values are within tolerance; partially reproduced when the coefficient is positive and
    significant but a value is outside tolerance.
- id: table5-other-response-times
  statement: Imagery subgroup was not significantly associated with response times for the other three
    response types (β = .52 for PP, .09 for PW and .07 for WW).
  source: Table 5
  inferred: Read from Table 5, where these coefficients carry no significance mark; the Results name the
    association for false memories only.
  statistics:
  - about: whole model, PW response times
    test: F test
    statistic: F = 9.0, R2 = .82
    p: 0.002
    n: 16 participants (7 high, 9 low)
  - about: whole model, WW response times
    test: F test
    statistic: F = 5.8, R2 = .74
    p: 0.009
    n: 16 participants (7 high, 9 low)
  depends_on:
  - imagery-subgroups
  criterion: A claim of absence, on the paper's test, the regression of table5-imagery-slower-false-memories
    for PP, PW and WW response times, with O5 (a) and O7 (a) and the other readings as variants.
    Reproduced when the subgroup coefficient has two-sided p of 0.05 or more for all three; not
    reproduced when one is below. The coefficients, R squared (.52, .82 and .74) and the marked
    coefficients of other predictors (for PW, auditory hallucination proneness -.48 and age .53, both p
    < .05) are shown beside the paper's and do not decide.
E
python tools/claims_check.py claims/stephan-otto-2017.yaml paper/10.1371-journal.pone.0169551.txt
python3 - <<'E'
import yaml,re
s=open('claims/stephan-otto-2017.yaml').read()
c=yaml.safe_load(s)['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')])
print(re.findall('—|–|[Rr]ather',s), max(map(len,s.split('\n'))))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/stephan-otto-2017.yaml'
s=open(p).read()
i=s.index("# O1, O2, O3 and O5, and the others are shown as variants. Centering")
j=s.index("# A participant with no trial")
s=s[:i]+"""# O1, O2, O3 and O5, and the others are shown as variants.
# Covariates are centered at the mean of the participants in the test. The paper does not say so; it is
# the standard choice, SPM's default, and makes the one-sample test one of the mean effect.
"""+s[j:]
open(p,'w').write(s)
E
python tools/claims_check.py claims/stephan-otto-2017.yaml paper/10.1371-journal.pone.0169551.txt; sed -n 78,128p claims/stephan-otto-2017.yaml; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/stephan-otto-2017.yaml` with 30 claims. The checker reports 0 problems against both the schema and the quotes. Nothing is committed.

## Text read
- **Main text:** the PubMed Central full text (PMC5207728), with Methods, Tables 1 to 5 and the legends.
- **Not supplied:** there was no PDF. The supplement is two figures of activity by trial type (S1 and S2). I had only their legends, which state no finding, so no claim rests on them.
- **Code:** the paper links none.
- **Dataset:** I opened no data files. I did read the registry's own record of ds000203, which gives its title plus file names, sizes and counts.

## Claims

| | Count |
|---|---|
| Claims | 30 |
| With a quote | 26 |
| Marked `inferred` (results shown only in a table) | 4 |
| With statistics | 17 (42 p-values) |
| With expected values | 6 |
| With a criterion | 30 |

They cover recall scores and response times, the imagery subgroups and correlations, the whole-sample and subgroup brain maps for both runs, the hallucination and delusion null results, and the regressions.

## Details the paper leaves open
Claims of presence run every reading. Claims of absence are judged on the first reading of the model, normalization, variance and sub-score details, with the others shown as variants.
- **Event duration in the model:** zero, or 3.5 s.
- **Normalization target:** an EPI template in SRI24 space, or SPM's MNI template.
- **Variances in the subgroup t-test:** unequal, or equal.
- **When a region counts as found:** a cluster maximum carries the region's label, or a cluster lies within 8 mm of the printed peak. The 8 mm limit is my choice, equal to the smoothing kernel.
- **Auditory hallucination proneness score:** both sub-scores summed, verbal alone, or non-verbal alone.
- **Response time per participant:** mean, or median.
- **Sample for the imagery correlations:** all 26 participants, or the 25 with usable encoding scans.
- **Run timing:** whether the 270 volumes include the seven discarded ones is left to be settled from the files. The paper's numbers also disagree: 90 trials take about 600 s, but 270 volumes take 540 s.
- **"Trend level":** no bound is given, so I used p < 0.10.

## Problems in the paper
- **"Bilateral" lateral occipital activation:** the right cluster fails the paper's own threshold (FWE p = 0.107). The claim says so and names two readings of "bilateral".
- **Left angular cluster (WW > PP, encoding):** it also fails (FWE p = 0.099), so it is reported but does not decide the claim.

## Missing for a claim
- **Comparison with the general population:** `imagery-lower-than-norm` needs scores from 210 other people. The paper cites these only as a personal communication and names no deposit.
- **Excluded participants:** the paper does not identify the three left out of the fMRI analyses (one from encoding, two from recall). The author will have to find them in the dataset.

## End of run

16 turns, 4 minutes, $1.43 at API prices, result: success.
