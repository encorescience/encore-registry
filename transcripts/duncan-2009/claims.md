# duncan-2009 · claims · run 52792915091

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims | grep -i duncan; cat tools/claims_check.py | head -80; cat papers/datasets/duncan-2009.yaml; ls schemas schema 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '10,150p' paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '10,150p' paper/*.txt | tail -c +28001 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '151,446p' paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "ds000107" --include=* . 2>/dev/null | grep -v '^./.git/' | head; grep -rh -A12 "ds000107" papers 2>/dev/null | cut -c1-1500 | head -60; ls docs/agents; git status --short; grep -L '^dataset:' claims/*.yaml | head -3; head -c 6000 claims/abadchi-2020.yaml; grep -niE "supplement|online version|github|appendix" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def f(o):
    if isinstance(o,dict):
        if any(v=="ds000107" for v in o.values() if isinstance(v,str)): print({k:(v if len(str(v))<600 else str(v)[:600]) for k,v in o.items() if k in("id","title","name","description")})
        for k,v in o.items():
            if k=="ds000107" and isinstance(v,dict): print({a:str(b)[:600] for a,b in v.items() if a in("title","name","description")})
            f(v)
    elif isinstance(o,list):
        for x in o:f(x)
f(json.load(open('targets/openneuro.json')))
E
curl -sSL -m 40 -A "Mozilla/5.0" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2686646/fullTextXML" -o $TMPDIR/p.xml; ls -la $TMPDIR/p.xml; grep -o '<graphic[^>]*>' $TMPDIR/p.xml; grep -c supplementary-material $TMPDIR/p.xml
mkdir -p $TMPDIR/fig; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2686646/supplementaryFiles?includeInlineImage=true" -o $TMPDIR/fig/f.zip; file $TMPDIR/fig/f.zip; unzip -l $TMPDIR/fig/f.zip
```

Result: the fetched text is not kept.

**Agent**

The full text and Methods are complete, with no supplement. The figure images aren't supplied, so I'm trying the publisher's open-access copy to read what only Figures 2D and 3 show.

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 300 p.xml; echo; for u in https://pmc.ncbi.nlm.nih.gov/articles/PMC2686646/ https://europepmc.org/article/PMC/PMC2686646 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC2686646"; do curl -sSL -m 40 -A "Mozilla/5.0" "$u" -o o.html -w "%{http_code} %{size_download}\n"; grep -oE '(https?:)?//[^" ]*(gr[0-9]|\.tar\.gz|\.jpg)[^" ]*' o.html | sort -u | head; done
```

```
<!doctype html>
<html lang="en" class="vf-no-js">
  <head>
    <script>
// Detect if JS is on and swap vf-no-js for vf-js on the html element
(function(H){H.className=H.className.replace(/\bvf-no-js\b/,'vf-js')})(document.documentElement);
</script>

    <meta charset="utf-8">
    <meta name="viewpo
200 21451
403 5034
404 1584
Shell cwd was reset to
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent**

The sites serve only a block page, so I'll go without the figure images and name what they alone show as open. Next I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/duncan-2009.yaml <<'EOF'
# Claims for Duncan, Pattamadilok, Knierim and Devlin (2009), "Consistency and variability in
# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
# supplied and the figure images could not be fetched, so what only the images show was not
# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
# and object processing".
#
# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
# None was read, so nothing below is settled by code.
#
# Data the paper used
# - 45 healthy, right-handed, monolingual English speakers (23 M, 22 F; 19 to 38 years, mean 25).
#   The paper reports no exclusions from the imaging analyses. If the dataset holds another
#   number of subjects, the paper does not say which 45 are meant.
# - Two localiser runs per subject in one session, 164 volumes each, 1.5 T Siemens, gradient-echo
#   EPI, TR 3000 ms, TE 50 ms, 64 x 64 matrix, 3 x 3 x 3 mm; a T1-weighted FLASH scan at 1 mm.
# - One-back task, block design, four categories: written words, pictures of objects, scrambled
#   pictures of the same objects, consonant letter strings. 16 trials per block, one per second
#   (650 ms fixation cross, 350 ms stimulus); 16 s fixation between blocks; 192 stimuli per
#   category over the two runs, targets (12.5%) included.
# - Button presses and reaction times, usable in 39 subjects (6 lost to a recording fault).
#
# Shared methods, cited by the criteria as M1 to M7
# M1 First level (Methods, Functional imaging, paragraph 2). FSL 4.0. First two images of each
#    run discarded; realigned; smoothed at 6 mm FWHM; pre-whitened; GLM per run with four block
#    regressors convolved with a double gamma response function, and the estimated motion
#    parameters as covariates of no interest. Contrasts are [words > fixation] and
#    [objects > scrambled objects]. The paper also writes the first as [words > rest].
#    Open: temporal high-pass filtering, which the paper does not mention. Readings: (a) none,
#    as nothing is stated; (b) the FSL default (100 s cut-off), as the analysis was run in FSL.
#    A later FSL version in place of 4.0 is a deviation.
# M2 Standard space (same paragraph). First level results registered to the MNI-152 template
#    with a 12-DOF affine transformation; all later analyses are in that space.
#    Open: the voxel size there. Readings: (a) 1 mm, as the paper reports odd peak coordinates
#    (-41, -37, -11, -9), which are not voxel centers of the 2 mm FSL template; (b) 2 mm, the
#    usual FSL template.
# M3 Higher levels (same paragraph). A fixed-effects model combines the two runs of a subject; its
#    output enters a mixed-effects group analysis (the paper cites Beckmann et al. 2003 and
#    Woolrich et al. 2004, the FLAME method of FSL). Open: the FLAME stage used (stage 1, or 1 and
#    2) and the threshold of the group maps, which the paper does not give. The only group
#    significance level it prints is p < 0.001, in the legend of Figure 2D.
# M4 Regions (Methods, Regions-of-interest). Two masks in the left hemisphere in standard space.
#    Ventral OTC: X -30 to -54, Y -45 to -70, Z -30 to -4 (posterior fusiform gyrus,
#    occipito-temporal sulcus, medial inferior temporal gyrus). Lateral OTC: X -33 to -56, Y -67 to
#    -89, Z -20 to +4 (lateral posterior fusiform gyrus, posterior occipito-temporal sulcus,
#    lateral posterior inferior temporal gyrus). Only voxels with at least a 20% chance of being
#    grey matter, from the segmentation of Zhang et al. (2001), FAST in FSL. Words are measured in
#    the ventral mask and objects in the lateral mask.
#    Open: the drawn outline, as only its limits are printed. Readings: (a) the whole box within the
#    limits; (b) the box restricted to the gyri and sulci named above, with a standard atlas
#    (this leaves out the cerebellum).
#    Open: the image segmented. Readings: (a) the standard template, or its tissue prior; (b) the
#    subjects' own T1 scans in standard space, averaged; (c) each subject's own T1 scan.
# M5 Peaks (Results, Inter-subject variability and Intra-subject variability). The peak is the
#    voxel with the highest Z in the mask of M4. Distances are Euclidean, in mm. Inter-subject
#    claims use one peak per subject. Open: from which analysis. The reading the text supports is
#    the fixed-effects analysis of both runs, which the Methods call the "single,
#    subject-specific analysis". Intra-subject claims use one peak per run (first level).
# M6 Consistency ratio (Results, Intra-subject variability, paragraph 2, equation 1).
#    R = 2 x Vij / (Vi + Vj), with Vi and Vj the active voxels of runs 1 and 2 in the mask and Vij
#    those active in both. Active means Z above a threshold, uncorrected. Thresholds are 1.64,
#    2.3, 3.09, 4.0 and 5.0 (the Discussion prints 2.33 for the second). Mean and SEM over
#    subjects. Subjects without active voxels at a threshold are excluded there (Figure 3 legend).
#    Open: when a subject counts as lacking activation. Readings: (a) no active voxel in either
#    run, where R is undefined; (b) no active voxel in at least one of the runs (under (a) such a
#    subject with one active run has R = 0).
# M7 Contiguous fROI (Results, Intra-subject variability, paragraph 3; Figure 3B). In each run, the
#    active voxels that are contiguous with that run's peak voxel and within 9 mm of it; R
#    then as in M6, with the same thresholds. Open: (i) the order. Readings: (a) the cluster is formed
#    first and then cut at 9 mm; (b) contiguity is judged inside the 9 mm sphere. (ii) whether voxels
#    outside the mask count. Readings: (a) no, as equation 1 counts voxels within the ROI; (b) yes.
#    (iii) voxel connectivity. Readings: 26 neighbours (the FSL cluster default) and 6 neighbours.
#
# Where a criterion rests on M1 to M7, the readings named there apply to it. The paper states no
# significance level for its ANOVAs; it calls p = 0.179 and above not significant and p = 0.002
# significant, and 0.05 is used as the standard level.
#
# Tolerances: for a mean printed with its SEM, 1.96 x SEM, the 95% confidence interval that SEM
# implies; for a mean printed with an SD over the 45 subjects, 1.96 x SD / sqrt(45); otherwise 10%.
# Group peak coordinates have 6 mm per axis, the smoothing kernel, since 10% of a coordinate
# measured from an arbitrary origin has no meaning.
#
# Places where the paper disagrees with itself: the Abstract gives "less than 25%" overlap for
# p < 10-4 to 10-6, the Results 0.30 at Z > 4.0; the Discussion rounds 28 of 90 peak pairs to
# "roughly 33%" (31%); the Threshold effect on active voxels has 179 error degrees of freedom and
# its interaction 176, where 45 subjects and 5 levels give 176 for both.
schema_version: 2
paper: doi:10.1016/j.neuroimage.2009.03.014
claims:
- id: behav-accuracy
  statement: Participants performed the one-back task adequately, with a mean hit rate of 0.791
    and a false alarm rate of 0.011.
  source: Results, Behaviour (1-back performance), paragraph 1; Table 1
  quote: The mean hit rate was 0.791 and the false alarm rate was 0.011, indicating that
    participants performed the task adequately
  expected:
  - quantity: mean hit rate over categories
    value: 0.791
    tolerance: 0.079
  - quantity: mean false alarm rate over categories
    value: 0.011
    tolerance: 0.0011
  criterion: A hit is a button press to a stimulus identical to the one before it, a false alarm a
    press to any other stimulus (Methods, Experimental paradigm). Rates per subject and category,
    over both runs, then averaged over the four categories (the means of the Table 1 rates are
    0.791 and 0.011) and the 39 subjects with recorded responses. Open is the time after a
    stimulus in which a press counts for it. Readings are (a) until the next stimulus, 1 s after
    onset; (b) the responses as assigned to trials in the recorded behavioural files. Reproduced when both
    rates are within tolerance, partially when one is.
- id: behav-dprime-category
  statement: Sensitivity (d') for repeated items depended on stimulus category, being lowest for
    scrambled objects, and did not differ between words and objects.
  source: Results, Behaviour (1-back performance), paragraph 1; Table 1
  quote: A main effect of Category ( F (3,114) = 77.9, p < 0.0001) indicated that detecting
    repetitions of scrambled objects was most difficult, but there was no difference between words
    or objects ( t (38) = 0.05, p = 0.961)
  statistics:
  - about: main effect of Category on d'
    test: 4 x 2 repeated measures ANOVA (Category, Run)
    statistic: F(3,114) = 77.9
    p: 0.0001
    p_relation: "<"
    n: 39 participants
  - about: words against objects
    statistic: t(38) = 0.05
    p: 0.961
    n: 39 participants
  criterion: d' per subject, category and run, from the hit and false alarm rates of
    behav-accuracy, in a 4 x 2 repeated measures ANOVA of Category and Run (Results, same
    paragraph), with uncorrected degrees of freedom as printed. Then a paired t-test of words against
    objects on d' averaged over runs (38 degrees of freedom). Reproduced when the Category effect has p < 0.05,
    scrambled objects have the lowest mean d', and words and objects do not differ at p < 0.05;
    partially when the first two hold and the third does not. Open is how rates of 0 and 1, for
    which d' is infinite, were treated. Readings are (a) replaced by 1/(2N) and 1 - 1/(2N), with N
    the number of trials; (b) the log-linear correction (0.5 added to counts, 1 to N). The part on
    words against objects is a claim of absence and is judged under (a), with (b) as a variant.
  depends_on:
  - behav-accuracy
- id: behav-dprime-no-run-effect
  statement: Sensitivity (d') did not change from the first to the second run, overall or by
    category.
  source: Results, Behaviour (1-back performance), paragraph 1; Table 1
  quote: neither the main effect of Run ( F (1,38) = 0.494, p = 0.486) nor the Category × Run
    interaction ( F (3,114) = 1.665, p = 0.179) was significant
  statistics:
  - about: main effect of Run on d'
    test: 4 x 2 repeated measures ANOVA (Category, Run)
    statistic: F(1,38) = 0.494
    p: 0.486
    n: 39 participants
  - about: Category x Run interaction on d'
    test: 4 x 2 repeated measures ANOVA (Category, Run)
    statistic: F(3,114) = 1.665
    p: 0.179
    n: 39 participants
  criterion: A claim of absence, judged on the ANOVA of behav-dprime-category, with rates of 0 and
    1 replaced by 1/(2N) and 1 - 1/(2N) (the paper does not give its treatment; the log-linear
    correction is a variant). Reproduced when neither the Run effect nor the interaction has
    p < 0.05; not reproduced when either does. The mean d' difference between runs is given either way.
  depends_on:
  - behav-accuracy
- id: behav-rt-category
  statement: Reaction times to correctly detected repetitions depended on stimulus category.
  source: Results, Behaviour (1-back performance), paragraph 1; Table 1
  quote: there was a main effect of Category ( F (3,114) = 5.4, p = 0.002)
  statistics:
  - about: main effect of Category on reaction time
    test: 4 x 2 repeated measures ANOVA (Category, Run)
    statistic: F(3,114) = 5.4
    p: 0.002
    n: 39 participants
  criterion: Median reaction time to hits (Table 1, "Median RTs") per subject, category and run, in the
    4 x 2 repeated measures ANOVA the paper used for d'. Reproduced when the Category effect has
    p < 0.05. The category means are compared with Table 1 in the notes, where scrambled objects
    are slowest in both runs (599 and 600 ms).
- id: behav-rt-no-run-effect
  statement: Reaction times to correctly detected repetitions did not change between runs, overall
    or by category.
  source: Results, Behaviour (1-back performance), paragraph 1; Table 1
  quote: but no main effect of Run ( F (1,38) = 0.09, p = 0.765) and no Category × Run interaction
    ( F (3,114) = 1.169, p = 0.325)
  statistics:
  - about: main effect of Run on reaction time
    test: 4 x 2 repeated measures ANOVA (Category, Run)
    statistic: F(1,38) = 0.09
    p: 0.765
    n: 39 participants
  - about: Category x Run interaction on reaction time
    test: 4 x 2 repeated measures ANOVA (Category, Run)
    statistic: F(3,114) = 1.169
    p: 0.325
    n: 39 participants
  criterion: A claim of absence, judged on the ANOVA of behav-rt-category. Reproduced when neither
    the Run effect nor the interaction has p < 0.05; not reproduced when either does. The mean
    difference between runs is given either way.
- id: group-words-ventral-peak
  statement: At the group level, words relative to fixation activate left ventral
    occipito-temporal cortex, with the peak in the occipito-temporal sulcus at MNI (-42, -50, -20),
    Z = 7.7.
  source: Results, Group effects, paragraph 1; Figure 2B
  quote: the peak activation in ventral OTC for words relative to fixation was located in the
    occipito-temporal sulcus (− 42, − 50, − 20; Z = 7.7)
  expected:
  - quantity: peak X
    value: -42
    tolerance: 6
    unit: mm
  - quantity: peak Y
    value: -50
    tolerance: 6
    unit: mm
  - quantity: peak Z coordinate
    value: -20
    tolerance: 6
    unit: mm
  - quantity: peak Z-score
    value: 7.7
    tolerance: 0.77
  criterion: Group mixed-effects map of [words > fixation] (M1 to M3), its highest voxel in the
    ventral mask (M4). Reproduced when the three coordinates and the Z-score are within tolerance.
    Partially reproduced when the peak in the mask is significant at p < 0.001 (M3) but its
    place or height is outside tolerance.
- id: group-objects-ventral-peak
  statement: At the group level, objects relative to scrambled objects also activate the ventral
    occipito-temporal region, with a peak at MNI (-40, -58, -20), Z = 7.9.
  source: Results, Group effects, paragraph 1; Figure 2B and 2D
  quote: objects relative to scrambled objects also activated this same region (− 40, − 58, − 20; Z
    = 7.9; Fig. 2 D)
  expected:
  - quantity: peak X
    value: -40
    tolerance: 6
    unit: mm
  - quantity: peak Y
    value: -58
    tolerance: 6
    unit: mm
  - quantity: peak Z coordinate
    value: -20
    tolerance: 6
    unit: mm
  - quantity: peak Z-score
    value: 7.9
    tolerance: 0.79
  criterion: As group-words-ventral-peak, for [objects > scrambled objects] in the ventral mask.
- id: group-ventral-objects-words-equal
  statement: In the ventral region, activation for objects is numerically larger than for words, but
    the two do not differ significantly.
  source: Results, Group effects, paragraph 1; Figure 2D
  quote: although activation for objects was numerically larger than for words, there was no
    significant difference between them
  criterion: A claim of absence. The paper names no test in the text. Its lateral counterpart is
    a group Z-score for objects against words, and the legend of Figure 2D marks differences at
    p < 0.001, so the test is the group mixed-effects contrast [objects > words] (M1 to M3) at
    p < 0.001. The paper does not say where in the region it was taken; it is judged at the
    group peak of [objects > scrambled objects] in the ventral mask, the peak the
    sentence reports, and the peak of [words > fixation] and the mean over the mask are shown as
    variants. Reproduced when the contrast is not significant there and the mean effect of
    objects relative to fixation is at least that of words; partially when it is not
    significant but words are larger; not reproduced when it is significant.
  depends_on:
  - group-objects-ventral-peak
- id: group-objects-lateral-peak
  statement: At the group level, objects relative to scrambled objects strongly activate the lateral
    occipital complex, with a peak at MNI (-41, -78, -9), Z = 7.5.
  source: Results, Group effects, paragraph 1; Figure 2B
  quote: Within the lateral OTC, objects produced strong activation in LOC (− 41, − 78, − 9; Z = 7.5)
  expected:
  - quantity: peak X
    value: -41
    tolerance: 6
    unit: mm
  - quantity: peak Y
    value: -78
    tolerance: 6
    unit: mm
  - quantity: peak Z coordinate
    value: -9
    tolerance: 6
    unit: mm
  - quantity: peak Z-score
    value: 7.5
    tolerance: 0.75
  criterion: As group-words-ventral-peak, for [objects > scrambled objects] in the lateral mask.
- id: group-words-lateral-peak
  statement: At the group level, words also activate the lateral occipito-temporal region, with a
    peak at MNI (-37, -84, -11), Z = 6.9.
  source: Results, Group effects, paragraph 1; Figure 2B
  quote: there was a comparable activation for words (− 37, − 84, − 11; Z = 6.9; Fig. 2 B)
  expected:
  - quantity: peak X
    value: -37
    tolerance: 6
    unit: mm
  - quantity: peak Y
    value: -84
    tolerance: 6
    unit: mm
  - quantity: peak Z coordinate
    value: -11
    tolerance: 6
    unit: mm
  - quantity: peak Z-score
    value: 6.9
    tolerance: 0.69
  criterion: As group-words-ventral-peak, for [words > fixation] in the lateral mask.
- id: group-lateral-objects-over-words
  statement: In the lateral region objects activate significantly more than words (Z = 5.9), as part
    of a much larger cluster over most of the occipital lobe and the inferior temporal lobe
    on both sides.
  source: Results, Group effects, paragraph 1; Figure 2D
  quote: Here, objects did lead to significantly greater activation than words ( Z = 5.9; Fig. 2 D),
    but this was part of a much larger cluster encompassing almost the entire occipital lobe and
    extending ventrally through large parts of the inferior temporal lobe bilaterally
  expected:
    quantity: Z-score of objects against words in lateral OTC
    value: 5.9
    tolerance: 0.59
  criterion: Group mixed-effects contrast [objects > words] (M1 to M3) in the lateral mask (M4). Open
    is where the Z-score was read. Readings are (a) the highest voxel of the contrast in the mask;
    (b) the group peak of [objects > scrambled objects] in the mask. Reproduced when the
    Z-score is within tolerance under one reading and the cluster that holds it, at p < 0.001 (M3),
    reaches the occipital and inferior temporal lobes of both hemispheres. Partially reproduced when the contrast is
    significant at p < 0.001 but the Z-score or the extent does not match.
  depends_on:
  - group-objects-lateral-peak
- id: words-over-consonants-group-only
  statement: Words relative to consonant strings activate ventral occipito-temporal cortex at the
    group level, but not reliably in individuals.
  source: Methods, Functional imaging, paragraph 3
  quote: Although the contrast [words > consonants] produced activation in vOTC at the random effects
    level similar to previous studies ... the activation was not reliable for individuals
  criterion: Contrast [words > consonant strings] (M1 to M3) in the ventral mask (M4), for the group and for each
    subject's two-run fixed-effects map. The paper gives no threshold and no measure of
    "reliable". Readings of the threshold are p < 0.001 (Figure 2D, Z > 3.09) and
    each other threshold of M6. Readings of "not reliable" are (a) some subjects have no active voxel
    in the mask while all have one for [words > fixation]; (b) the mean consistency ratio
    between runs (M6) is lower than for [words > fixation]. Reproduced when the group map is active
    in the mask and individuals are not reliable; partially when the group map is
    active and individuals are as reliable as for [words > fixation].
- id: inter-words-all-have-peak
  statement: Every one of the 45 participants has a peak for words in ventral occipito-temporal
    cortex with a Z-score of at least 3.5, at a location that varies considerably.
  source: Results, Inter-subject variability, paragraph 1; Table 2
  quote: For words, all 45 participants showed a peak response within ventral OTC with a Z -score of
    at least 3.5, although the specific location varied considerably
  expected:
    quantity: lowest individual peak Z-score, words in ventral OTC
    value: 3.5
    tolerance: 0.35
  criterion: Peak Z-score per subject (M5) for [words > fixation] in the ventral mask. "At least" is a
    bound, so the claim is reproduced when the lowest peak over subjects is 3.15 or higher, and
    partially reproduced when at least 90% of subjects (10% tolerance on 45) reach 3.15. The
    mean and SD (8.8 and 2.5 in Table 2) are reported with it.
- id: inter-words-rostrocaudal-spread
  statement: Individual peaks for words vary most in the rostro-caudal direction (SD 7 mm in Y,
    against 5 mm in X and in Z).
  source: Results, Inter-subject variability, paragraph 1; Table 2
  quote: In contrast, the largest variation was in the rostro-caudal direction
  expected:
  - quantity: SD of peak X
    value: 5
    tolerance: 0.5
    unit: mm
  - quantity: SD of peak Y
    value: 7
    tolerance: 0.7
    unit: mm
  - quantity: SD of peak Z coordinate
    value: 5
    tolerance: 0.5
    unit: mm
  criterion: SD over subjects of the coordinates of the peaks of inter-words-all-have-peak.
    Reproduced when the three are within tolerance and Y is the largest; partially when Y is
    the largest but a value is outside tolerance.
  depends_on:
  - inter-words-all-have-peak
- id: inter-words-peak-anatomy
  statement: Of the 45 individual peaks for words, 20 lie in the occipito-temporal sulcus, 18 on the
    crest of the posterior fusiform gyrus and 7 on the crest of the inferior temporal gyrus.
  source: Results, Inter-subject variability, paragraph 1; Figure 2C, left
  quote: the majority of peaks ( n = 20) falling within the occipito-temporal sulcus. Another 18 were
    located on the crest of the posterior fusiform gyrus and 7 were in on the crest of the inferior
    temporal gyrus
  expected:
  - quantity: peaks in the occipito-temporal sulcus
    value: 20
    tolerance: 2
    unit: subjects
  - quantity: peaks on the posterior fusiform gyrus
    value: 18
    tolerance: 1.8
    unit: subjects
  - quantity: peaks on the inferior temporal gyrus
    value: 7
    tolerance: 0.7
    unit: subjects
  criterion: Each peak of inter-words-all-have-peak is placed relative to that subject's own
    structural scan in standard space (Results, same paragraph). Open is how it was labelled.
    Readings are (a) by eye on the structural scan; (b) by an automatic sulcal and gyral
    labelling of that scan, as Freesurfer (used by the paper for display) gives. Reproduced when the
    three counts are within tolerance; partially when the sulcus holds the most peaks and
    the inferior temporal gyrus the fewest.
  depends_on:
  - inter-words-all-have-peak
- id: inter-words-distance-to-group
  statement: An individual's peak for words lies on average 15 mm (SD 5 mm) from the group peak.
  source: Results, Inter-subject variability, paragraph 1; Table 2
  quote: On average, the Euclidean distance from an individual subject's peak to the group peak was 15
    mm (± 5 mm)
  expected:
    quantity: mean distance from individual to group peak, words in ventral OTC
    value: 15.2
    tolerance: 1.5
    unit: mm
  criterion: Mean over subjects of the Euclidean distance between the peaks of
    inter-words-all-have-peak and the group peak. The value is that of Table 2. Readings of the
    group peak are (a) that of group-words-ventral-peak as computed; (b) the printed
    coordinates (-42, -50, -20). Reproduced when the mean is within tolerance under one of them.
  depends_on:
  - inter-words-all-have-peak
  - group-words-ventral-peak
- id: inter-objects-all-have-peak
  statement: Every one of the 45 participants has a peak for objects in lateral occipito-temporal
    cortex with a Z-score of 2.7 or higher.
  source: Results, Inter-subject variability, paragraph 2; Table 2
  quote: all 45 participants showed a clear peak in the ROI with Z -scores of 2.7 or higher
  expected:
    quantity: lowest individual peak Z-score, objects in lateral OTC
    value: 2.7
    tolerance: 0.27
  criterion: As inter-words-all-have-peak, for [objects > scrambled objects] in the lateral mask, with
    2.43 as the lowest value allowed. Table 2 gives a mean of 7.1 and an SD of 2.4.
- id: inter-objects-peak-anatomy
  statement: Of the 45 individual peaks for objects, 26 lie in lateral occipital cortex and 19 in
    posterior fusiform cortex.
  source: Results, Inter-subject variability, paragraph 2; Figure 2C, right
  quote: The majority of peaks for objects lay in lateral occipital cortex ( n = 26) and the remaining
    ones were located in posterior fusiform cortex ( n = 19)
  expected:
  - quantity: peaks in lateral occipital cortex
    value: 26
    tolerance: 2.6
    unit: subjects
  - quantity: peaks in posterior fusiform cortex
    value: 19
    tolerance: 1.9
    unit: subjects
  criterion: Peaks of inter-objects-all-have-peak, labelled as in inter-words-peak-anatomy, with the
    same two readings. Reproduced when both counts are within tolerance; partially when more
    peaks lie in lateral occipital than in posterior fusiform cortex.
  depends_on:
  - inter-objects-all-have-peak
- id: inter-objects-distance-to-group
  statement: An individual's peak for objects lies on average 9 mm (SD 3 mm) from the group peak,
    less than for words.
  source: Results, Inter-subject variability, paragraph 2; Table 2
  quote: on average, the Euclidean distance from an individual subject's peak to the group peak was 9
    mm (± 3 mm)
  expected:
    quantity: mean distance from individual to group peak, objects in lateral OTC
    value: 9.2
    tolerance: 1.0
    unit: mm
  criterion: As inter-words-distance-to-group, for the peaks of inter-objects-all-have-peak, with
    readings of the group peak (a) as computed in group-objects-lateral-peak; (b) the printed (-41,
    -78, -9). "Slightly less variability" than for words (same paragraph) is judged on the two
    means. Reproduced when the mean is within tolerance and below that for words under the same
    reading; partially when only one of these holds.
  depends_on:
  - inter-objects-all-have-peak
  - group-objects-lateral-peak
  - inter-words-distance-to-group
- id: intra-peak-distance
  statement: Within a subject, the peaks of the two runs are on average 7.4 mm apart for words and 8.3
    mm apart for objects.
  source: Results, Intra-subject variability, paragraph 1
  quote: On average, peaks for words were separated by 7.4 mm while peaks for objects were 8.3 mm
    apart
  expected:
  - quantity: mean distance between run peaks, words in ventral OTC
    value: 7.4
    tolerance: 0.74
    unit: mm
  - quantity: mean distance between run peaks, objects in lateral OTC
    value: 8.3
    tolerance: 0.83
    unit: mm
  criterion: Peak of each run in the mask (M5) and the Euclidean distance between the two, averaged over
    all subjects. Reproduced when both means are within tolerance, partially when one is.
- id: intra-peaks-same-place
  statement: Only about a third of subjects have peaks of the two runs within one voxel of each other
    (17 of 45 for words, 11 of 45 for objects).
  source: Results, Intra-subject variability, paragraph 1; Discussion, paragraph 1
  quote: "A number of subjects showed peaks within 1 voxel of each other (words: n = 17; objects: n =
    11)"
  expected:
  - quantity: subjects with run peaks within 1 voxel, words
    value: 17
    tolerance: 1.7
    unit: subjects
  - quantity: subjects with run peaks within 1 voxel, objects
    value: 11
    tolerance: 1.1
    unit: subjects
  criterion: From the distances of intra-peak-distance. A voxel is 3 mm, the acquired resolution, as the
    same paragraph uses it. Readings of "within 1 voxel" are (a) a distance of 3 mm or less; (b) an
    offset of 3 mm or less along each axis. If the dataset holds another number of subjects,
    counts are scaled to 45. Reproduced when both counts are within tolerance under one
    reading, partially when one is.
  depends_on:
  - intra-peak-distance
- id: intra-peaks-far-apart
  statement: About a quarter of subjects have peaks of the two runs more than 12 mm apart (12 of 45
    for words and 12 of 45 for objects).
  source: Results, Intra-subject variability, paragraph 1; Discussion, paragraph 1
  quote: "many subjects had peaks more than 4 voxels (> 12 mm) apart (words: n = 12; objects: n = 12)"
  expected:
  - quantity: subjects with run peaks more than 12 mm apart, words
    value: 12
    tolerance: 1.2
    unit: subjects
  - quantity: subjects with run peaks more than 12 mm apart, objects
    value: 12
    tolerance: 1.2
    unit: subjects
  criterion: From the distances of intra-peak-distance, counted above 12 mm. If the dataset holds
    another number of subjects, counts are scaled to 45. Reproduced when both counts are within
    tolerance, partially when one is.
  depends_on:
  - intra-peak-distance
- id: fig3a-overlap-lowest-threshold
  statement: Spatial overlap between runs is similar in the two regions and highest at the lowest
    threshold (Z > 1.64), where the mean consistency ratio is 0.64 in ventral and 0.60 in lateral
    occipito-temporal cortex, so that about a third of the voxels are not common to both runs.
  source: Results, Intra-subject variability, paragraph 2; Figure 3A
  quote: Mean (± SEM) consistency ratios were similar in both ventral and lateral OTC regions with the
    highest values (0.64 ± 0.03 and 0.60 ± 0.04) for the lowest statistical threshold
  expected:
  - quantity: mean consistency ratio at Z > 1.64, words in ventral OTC
    value: 0.64
    tolerance: 0.059
  - quantity: mean consistency ratio at Z > 1.64, objects in lateral OTC
    value: 0.60
    tolerance: 0.078
  criterion: Consistency ratio (M6) at the five thresholds. Reproduced when both means at Z > 1.64 are
    within tolerance and each is the highest of its region's five; partially when one mean is
    within tolerance, or both are outside it but are the highest. The paper
    gives no test for "similar"; the difference between regions is reported at each threshold.
- id: fig3a-overlap-falls-with-threshold
  statement: Raising the statistical threshold lowers the overlap between runs, in both regions.
  source: Results, Intra-subject variability, paragraph 2; Figure 3A
  quote: Raising the statistical threshold decreased the amount of overlap between runs
  criterion: Mean consistency ratio (M6) at Z > 1.64, 2.3, 3.09, 4.0 and 5.0. The paper gives no test
    of the trend, so the direction of the means is judged. Reproduced when the mean falls at every step in both
    regions; partially when it is lower at Z > 5.0 than at Z > 1.64 in both but not at every
    step, or falls at every step in one region only.
- id: fig3a-overlap-highest-thresholds
  statement: At the two most conservative thresholds overlap is low, with mean consistency ratios of
    0.30 at Z > 4.0 and 0.21 at Z > 5.0.
  source: Results, Intra-subject variability, paragraph 2; Figure 3A
  quote: At the two most conservative statistical thresholds ( Z > 4.0 and Z > 5.0) the mean
    consistency scores were 0.30 ± 0.05 and 0.21 ± 0.05, respectively
  expected:
  - quantity: mean consistency ratio at Z > 4.0
    value: 0.30
    tolerance: 0.098
  - quantity: mean consistency ratio at Z > 5.0
    value: 0.21
    tolerance: 0.098
  criterion: Consistency ratio (M6). The sentence does not say which region the values are for. Readings
    are (a) the mean over the two regions; (b) words in the ventral mask; (c) objects in the lateral mask.
    Reproduced when both values are within tolerance under one reading, partially when only one is
    under every reading that matches at all.
- id: froi-missing-at-highest-threshold
  statement: At Z > 5.0 no functional region can be identified in 8 of 45 participants for words and
    18 of 45 for objects.
  source: Results, Intra-subject variability, paragraph 2; Figure 3A
  quote: at the most conservative threshold it was impossible to identify an fROI for words or objects
    in 8 and 18 (out of 45) participants, respectively
  expected:
  - quantity: subjects without an fROI at Z > 5.0, words
    value: 8
    tolerance: 0.8
    unit: subjects
  - quantity: subjects without an fROI at Z > 5.0, objects
    value: 18
    tolerance: 1.8
    unit: subjects
  criterion: Subjects with no voxel above Z 5.0 in the mask (M4), for words in the ventral and objects
    in the lateral mask. Readings are those of M6, (a) none in either run; (b) none in at least one
    run. If the dataset holds another number of subjects, counts are scaled to 45. Reproduced when
    both counts are within tolerance under one reading; partially when one is, or when more
    subjects lack an fROI for objects than for words at Z > 5.0 and none do at Z > 1.64
    (Figure 3 legend).
- id: fig4-fewer-and-separate-voxels
  statement: Overlap falls at higher thresholds for two reasons. The number of active voxels in one or
    both runs drops sharply, and the active clusters of the two runs separate in space.
  source: Results, Intra-subject variability, paragraph 2; Figure 4
  quote: First, the number of active voxels in one or both runs decreased dramatically, reducing the
    overlap between runs. Second, the active clusters from the two runs tended to separate spatially,
    leaving only a small region of common activation
  criterion: The paper shows this in two representative subjects it does not identify, so it is judged
    over all subjects, on Vi, Vj and Vij of M6. First part, the mean number of active voxels per run falls
    from each threshold to the next in both regions. Second part, the paper gives no measure of
    separation. Readings are (a) the share of the smaller run's active voxels that are common to
    both, Vij / min(Vi, Vj), is lower at Z > 5.0 than at Z > 1.64, in subjects with active voxels
    in both runs; (b) the distance between the centers of the two runs' active voxels is larger at Z > 5.0
    than at Z > 1.64 in the same subjects. Reproduced when both parts hold in both regions, partially
    when only the first does.
- id: fig3b-contiguous-lowest-threshold
  statement: With regions defined as the active voxels contiguous with the peak and within 9 mm of it,
    overlap is again highest at the lowest threshold, with mean consistency ratios of 0.50 for
    words and 0.45 for objects.
  source: Results, Intra-subject variability, paragraph 3; Figure 3B
  quote: the highest consistency values were for the lowest statistical threshold. For the contrast
    [words > fixation] in ventral OTC, the mean consistency ratio ( R ij ) was 0.50 (SEM = 0.05) and
    for the contrast [objects > scrambled], the mean R ij was 0.45 (SEM = 0.05)
  expected:
  - quantity: mean consistency ratio at Z > 1.64, 9 mm contiguous fROI, words
    value: 0.50
    tolerance: 0.098
  - quantity: mean consistency ratio at Z > 1.64, 9 mm contiguous fROI, objects
    value: 0.45
    tolerance: 0.098
  criterion: Contiguous fROI and its consistency ratio (M7) at the five thresholds. Reproduced when both means
    at Z > 1.64 are within tolerance and each is the highest of its region's five; partially
    when one mean is within tolerance, or both are outside it but are the highest.
- id: fig3b-contiguous-highest-threshold
  statement: With the same peak-centred regions, raising the threshold to Z > 5 lowers the overlap to
    0.27 for words and 0.21 for objects, and leaves 8 and 18 participants without a region.
  source: Results, Intra-subject variability, paragraph 3; Figure 3B
  quote: Increasing the threshold to Z > 5 reduced the overlap to 0.27 ± 0.05 for words and 0.21 ±
    0.06 for objects and precluded identifying an fROI in 8 and 18 of the participants
  expected:
  - quantity: mean consistency ratio at Z > 5.0, 9 mm contiguous fROI, words
    value: 0.27
    tolerance: 0.098
  - quantity: mean consistency ratio at Z > 5.0, 9 mm contiguous fROI, objects
    value: 0.21
    tolerance: 0.118
  criterion: As fig3b-contiguous-lowest-threshold, at Z > 5.0. The counts of excluded subjects are those
    of froi-missing-at-highest-threshold and are judged there. Reproduced when both means are within
    tolerance and below those at Z > 1.64; partially when one is within tolerance, or both are only
    lower than at Z > 1.64.
- id: active-voxels-threshold-effect
  statement: The number of active voxels depends strongly on the threshold, for words and for objects.
  source: Discussion, paragraph on task learning ("One potential explanation for the low levels of
    overlap")
  quote: "Predictably there was a main effect of Threshold on the number of active voxels for both
    contrasts (words: F (4, 179) = 229.3, p < 0.001; objects: F (4, 179) = 192.9, p < 0.001)"
  statistics:
  - about: main effect of Threshold, words
    test: ANOVA (Run, Threshold)
    statistic: F(4,179) = 229.3
    p: 0.001
    p_relation: "<"
    n: 45 participants
  - about: main effect of Threshold, objects
    test: ANOVA (Run, Threshold)
    statistic: F(4,179) = 192.9
    p: 0.001
    p_relation: "<"
    n: 45 participants
  criterion: Number of active voxels per subject, run and threshold (1.64, 2.33, 3.09, 4.0, 5.0, as
    the Discussion lists them), in an ANOVA with Run and Threshold as factors, one per contrast.
    The error degrees of freedom of the Run and interaction terms (44 and 176) are those of a
    repeated measures design over 45 subjects, which is used. Open is where voxels were counted. The reading
    the text supports is the mask of M4 (ventral for words, lateral for objects), where every
    other count is made. Reproduced when the Threshold effect has p < 0.001 for both contrasts,
    partially for one.
- id: active-voxels-no-run-effect
  statement: The number of active voxels does not differ between the first and second run, at any
    threshold, so task learning does not explain the low overlap.
  source: Discussion, paragraph on task learning ("One potential explanation for the low levels of
    overlap")
  quote: "there was no main effect of Run (words: F (1,44) < 0.1, p = 0.936; objects F (1,44) = 1.2, p
    = 0.287) and no Run × Threshold interaction (words: F (4,176) = 0.3, p = 0.896; objects: F (4,176)
    = 0.8, p = 0.520)"
  statistics:
  - about: main effect of Run, words
    test: ANOVA (Run, Threshold)
    statistic: F(1,44) < 0.1
    p: 0.936
    n: 45 participants
  - about: main effect of Run, objects
    test: ANOVA (Run, Threshold)
    statistic: F(1,44) = 1.2
    p: 0.287
    n: 45 participants
  - about: Run x Threshold interaction, words
    test: ANOVA (Run, Threshold)
    statistic: F(4,176) = 0.3
    p: 0.896
    n: 45 participants
  - about: Run x Threshold interaction, objects
    test: ANOVA (Run, Threshold)
    statistic: F(4,176) = 0.8
    p: 0.520
    n: 45 participants
  criterion: A claim of absence, judged on the ANOVA of active-voxels-threshold-effect, with
    uncorrected degrees of freedom as printed. Reproduced when none of the four tests has p < 0.05; not
    reproduced when any does. The mean difference in active voxels between runs is given either way.
EOF
python tools/claims_check.py claims/duncan-2009.yaml paper/*.txt
grep -nE "—|–|rather" claims/duncan-2009.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/duncan-2009.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])
E
sed -n 1,9p paper/*.txt | head -3; grep -niE "Pattamadilok|Knierim|Devlin J" paper/*.txt papers/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/duncan-2009.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''# Claims for Duncan, Pattamadilok, Knierim and Devlin (2009), "Consistency''','''# Claims for Duncan et al. (2009), "Consistency''')
r('''under one reading, partially when only one is
    under every reading that matches at all.''','''under one reading, partially when no
    reading puts both within tolerance but at least one puts one of them there.''')
r('''statement: Only about a third of subjects have peaks of the two runs within one voxel of each other
    (17 of 45 for words, 11 of 45 for objects).''','''statement: A minority of subjects, roughly a third over the two contrasts, have peaks of the two
    runs within one voxel of each other (17 of 45 for words, 11 of 45 for objects).''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/duncan-2009.yaml paper/*.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/duncan-2009.yaml` with 31 claims. The quote checker reports 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC2686646): Methods, Tables 1 to 3 and all figure legends.
- The text cites no supplement and links no analysis code, so no method detail is settled by code.
- I did not look at the dataset beyond its title.

**Counts**

| | Claims |
|---|---|
| Total | 31 |
| With a quote | 31 |
| With statistics | 6 (13 p-values) |
| With expected values | 21 |
| With a criterion | 31 |

**Details the paper leaves open, with the readings named**
- **High-pass filter:** none, or the FSL default of 100 s.
- **Standard-space voxel size:** 1 mm (the paper prints odd peak coordinates), or 2 mm.
- **Region masks:** the whole printed box, or the box limited to the named gyri and sulci.
- **Grey-matter source:** the template, the averaged subject scans, or each subject's own scan.
- **Group maps:** no threshold is given. I use p < 0.001, from the Figure 2D legend. The FLAME stage is named as open without separate readings.
- **Subject lacking activation at a threshold:** no active voxel in either run, or none in at least one run.
- **Overlap of 0.30 and 0.21 at the top thresholds:** both regions averaged, words only, or objects only.
- **9 mm regions:** cluster formed before or inside the sphere, voxels outside the mask counted or not, and 26 or 6 neighbours.
- **"Within 1 voxel":** 3 mm in distance, or 3 mm along each axis.
- **Group peak used for distances:** computed, or as printed.
- **Peak anatomy:** labelled by eye or automatically.
- **d' at rates of 0 and 1:** 1/(2N) replacement, or log-linear.
- **Smaller points:** the button-press window, where the objects against words Z-score was read, what "reliable" means for words against consonants, and how separation of clusters is measured each have readings in their claims.
- **ANOVA significance level:** not stated, so 0.05 is used as the standard level.

**Missing from the paper as supplied**
- **Figure images:** there was no PDF, and my attempts to fetch the figures failed. I could not read the Figure 2D bars and asterisks, the mean overlaps at Z > 2.3 and Z > 3.09, or the numbers of included subjects in Figure 3. No claim gives a value for these.
- **Objects against words in the ventral region:** the paper names neither the test nor the place for this "no difference" finding. The criterion fixes both and says so.
- **Which 45 subjects:** the paper reports no exclusions, so it does not say which 45 are meant if the dataset holds another number.

**Inconsistencies in the paper, noted in the file**
- The Abstract says "less than 25%" overlap for p < 10⁻⁴ to 10⁻⁶, but the Results give 0.30 at Z > 4.0.
- "Roughly 33%" of peaks at the same place is 31% by the paper's own counts.
- The Threshold effect has 179 error degrees of freedom where the design gives 176.

## End of run

16 turns, 4 minutes, $1.39 at API prices, result: success.
