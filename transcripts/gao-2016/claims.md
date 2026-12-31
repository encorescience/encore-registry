# gao-2016 · claims · run 52820227594

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Reader/{p=1} /^## Author/{p=0} p' docs/protocol.md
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls papers/datasets | grep -i gao; cat papers/datasets/gao-2016.yaml 2>/dev/null; head -c 22000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +22001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import zipfile,sys,re
import xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def t(e): return ''.join((x.text or '') if x.tag==W+'t' else ' ' if x.tag in(W+'tab',W+'br') else '' for x in e.iter())
for f in sys.argv[1:]:
    z=zipfile.ZipFile(f); print('=====',f,[n for n in z.namelist() if 'media' in n or 'embed' in n])
    b=E.fromstring(z.read('word/document.xml')).find(W+'body')
    for e in b:
        if e.tag==W+'p': print(t(e))
        elif e.tag==W+'tbl':
            for r in e.iter(W+'tr'): print(' | '.join(' '.join(t(p) for p in c.iter(W+'p')) for c in r.iter(W+'tc')))
E
python3 -I $TMPDIR/d.py paper/*.docx
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il 'openneuro\|fmri\|ROI' claims/*.yaml | head -40; grep -l "Talairach" claims/*.yaml; cat docs/archives.md | grep -n -i -A12 openneuro | head -80; grep -rl ds000213 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

```
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
claims/alatorre-cruz-2022.yaml
claims/allen-2026.yaml
claims/amjad-2025.yaml
claims/anderson-2025.yaml
claims/anjum-2024.yaml
claims/arsenault-2019.yaml
claims/atanas-2023.yaml
claims/azimi-2020.yaml
claims/bai-2025.yaml
claims/baier-2025.yaml
claims/bakker-2025.yaml
claims/bech-2026.yaml
claims/beest-2019.yaml
claims/beinlich-2024.yaml
claims/belal-2026.yaml
claims/berg-2020.yaml
claims/bierlich-2024.yaml
claims/boran-2019.yaml
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if any(v=='ds000213' for v in o.values() if isinstance(v,str)): print(json.dumps({k:v for k,v in o.items() if k in('id','title','name','description','doi','paper','papers','version')},indent=1)[:3000])
        else: [f(v) for v in o.values()]
    elif isinstance(o,list): [f(v) for v in o]
f(d)
E
grep -A25 'gao-2016\|pone.0164450' papers/manifest.yaml | head -30
grep -lE "voxel" claims/*.yaml | xargs grep -lE "BrainVoyager|whole-brain|cluster" | head -20
sed -n 1,140p claims/jacobsen-2022-mobile.yaml
```

```
{
 "id": "ds000213",
 "name": "Neural mechanism underlying appearance social comparison",
 "doi": "10.18112/openneuro.ds000213.v00002",
 "papers": [
  {
   "doi": "10.1371/journal.pone.0164450",
   "title": "My Body Looks Like That Girl\u2019s: Body Mass Index Modulates Brain Activity during Body Image Self-Reflection among Young Women",
   "relation": "metadata",
   "resource_type": "JournalArticle",
   "preprint": false,
   "pmid": "27764116",
   "pmcid": "PMC5072594"
  }
 ]
}
  - doi: 10.1371/journal.pone.0164450
    status: stored
    version: as served by PubMed Central
    source: PubMed Central (PMC5072594, JATS)
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt
def F(m1,s1,m2,s2,n=13): return (m1-m2)**2/((s1*s1+s2*s2)/n)
for k,v in dict(age=(20.31,1.70,20.15,1.62),bmi=(25.33,1.41,19.07,1.48),nps=(2.19,.40,1.43,.41),restr=(31.61,6.32,25.62,4.93),emo=(33.61,10.65,27.62,6.79),ext=(35.16,7.83,31.08,6.06),pacs=(2.17,1.0,1.54,.71),stai=(2.11,.41,2.26,.65)).items(): print(k,round(F(*v),2))
try:
  from scipy import stats as s
  for f in (11.11,11.72,11.46,12.87): print(f,s.f.sf(f,1,24))
  for r in (.52,.61,.63,.55): print(r,2*s.t.sf(r*sqrt(24/(1-r*r)),24))
except ImportError:
  print('no scipy'); print([ (r,r*sqrt(24/(1-r*r))) for r in(.52,.61,.63,.55)])
E
grep -n -i 'github\|code\|openfmri\|available\|osf' paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/gao-2016.yaml <<'E'
# Claims for Gao, et al. (2016), "My Body Looks Like That Girl's: Body Mass Index Modulates Brain
# Activity during Body Image Self-Reflection among Young Women", PLOS ONE, tested on
# OPENNEURO:ds000213.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5072594, open access JATS, flattened),
# main text with Methods, and its three supplements (S1 File, the path analysis; S1 Table and S2
# Table, the activated areas of each group). No PDF was at hand, so the figures were not seen, only
# their legends; no claim rests on a value that only a figure shows. The paper links no analysis
# code and has none in its supplement, so every method below is from the text. The dataset's data
# and files were not looked at, only its title.
#
# Data the paper used: 31 women students at Southwest University, China, 26 analysed after five
# were excluded for head movement over 1 mm; 13 overweight (O-W, BMI 22.00 to 27.99) and 13 average
# weight (A-W, BMI 18.00 to 21.99). Measures: age, height and weight (BMI), body dissatisfaction
# (NPS-F, 11 items, mean score 0 to 4), eating behaviour (DEBQ restrained, emotional and external),
# appearance comparison (PACS), trait anxiety (STAI-T), and ratings of the similarity of the
# participant's body to the pictured bodies (no result is reported for these). One fMRI run of 280
# volumes (3T Siemens TRIO, TR 2 s, TE 30 ms, 32 slices of 3 mm with a 0.99 mm gap, 3 x 3 mm in
# plane) and a T1 image. Blocks of 14 s (seven images, 2 s each) of fat bodies, thin bodies or
# scrambled control images, six blocks each, each followed by 16 s of fixation, after 20 s of rest
# at the start (560 s). Participants imagined someone comparing their body to the pictured body.
#
# Points where the paper disagrees with itself, found while reading:
# - Table 1 prints F = 35.84 for BMI and 771.10 for NPS-F. The means, standard deviations and n in
#   the same table give about 121.9 and 22.9. The other rows agree with their means and SDs.
# - Results, Group characteristics, says appearance comparison (PACS) is greater in the O-W group;
#   Table 1 gives p = 0.07.
# - Table 2 marks the BMI and amygdala coefficient .52 with *** (p < .001) in step 1; with 26
#   participants r = .52 has p of about 0.007. It marks .61 with ** in step 1 and *** in step 3.
# - In Table 2, step 3, R2 (.40 and .37) equals the square of the one coefficient printed (.63 and
#   .61), as when the non-significant predictor is dropped (stepwise) and not kept in the model.
# - Fig 5 sets the threshold for the correlations at 0.003; r = .55 with 26 participants has p of
#   about 0.0036.
# - The Results and Discussion name whole-brain regions that S1 and S2 Tables do not list for the
#   same contrast; each such case is named in the claim it bears on.
#
# Two pieces of method are used by many claims and are written out once: the image processing and
# whole-brain maps (WHOLE BRAIN) in the criterion of wholebrain-perceptive-both-groups, and the ROI
# analysis (ROI) in the criterion of roi-acc-group-effect. Other criteria name them by claim id.
# The rules for "partially reproduced" are the reader's grading, not a method of the paper.
schema_version: 2
paper: doi:10.1371/journal.pone.0164450
claims:
- id: table1-bmi
  statement: The overweight group has a higher BMI than the average weight group (means 25.33 and
    19.07 kg/m2).
  source: Table 1, row BMI
  inferred: Numbers from Table 1; no sentence of the Results states the BMI difference. The groups
    were formed on BMI (Methods, Procedure).
  statistics:
  - test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 35.84
    p: 0.001
    p_relation: "<"
    n: 13 overweight and 13 average weight women
  expected:
  - quantity: mean BMI, overweight group
    value: 25.33
    tolerance: 2.533
    unit: kg/m2
  - quantity: mean BMI, average weight group
    value: 19.07
    tolerance: 1.907
    unit: kg/m2
  criterion: BMI is weight in kg over squared height in m (Methods, Measures). The group means are
    taken over the 13 women of each group, and the groups compared with the F test of Table 1 (a
    one-way ANOVA of two groups, F with 1 and 24 degrees of freedom; the table names no test, and
    its other rows agree with this one). Reproduced when both means are within tolerance and the
    overweight mean is higher at p < 0.05. The printed F does not follow from the printed means and
    SDs, which give about 121.9, so it is reported beside the result and not judged.
- id: table1-npsf
  statement: Body dissatisfaction (NPS-F) is higher in the overweight than in the average weight
    group (means 2.19 and 1.43).
  source: Results, Group characteristics; Table 1, row NPS-F
  quote: Compared to the A-W group, the O-W group had a significantly higher score on NPS-F
  statistics:
  - test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 771.10
    p: 0.001
    p_relation: "<"
    n: 13 overweight and 13 average weight women
  expected:
  - quantity: mean NPS-F score, overweight group
    value: 2.19
    tolerance: 0.219
    unit: points on a 0 to 4 scale
  - quantity: mean NPS-F score, average weight group
    value: 1.43
    tolerance: 0.143
    unit: points on a 0 to 4 scale
  criterion: The score is the sum of the 11 items over 11 (Methods, Measures). Groups are compared as
    in table1-bmi. Reproduced when both means are within tolerance and the overweight mean is
    higher at p < 0.05; partially reproduced when the test holds and a mean does not match. The
    printed F does not follow from the printed means and SDs, which give about 22.9, so it is
    reported beside the result and not judged.
- id: table1-restrained-eating
  statement: Restrained eating (DEBQ) is higher in the overweight than in the average weight group
    (means 31.61 and 25.62).
  source: Results, Group characteristics; Table 1, row Restrained eating
  quote: the O-W group had a significantly higher score on NPS-F and DEBQ-Restrained eating
  statistics:
  - test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 7.29
    p: 0.01
    n: 13 overweight and 13 average weight women
  expected:
  - quantity: mean DEBQ restrained eating score, overweight group
    value: 31.61
    tolerance: 3.161
    unit: points
  - quantity: mean DEBQ restrained eating score, average weight group
    value: 25.62
    tolerance: 2.562
    unit: points
  criterion: Groups are compared as in table1-bmi. Reproduced when both means are within tolerance
    and the overweight mean is higher at p < 0.05; partially reproduced when the test holds and a
    mean does not match.
- id: table1-appearance-comparison
  statement: The overweight group is reported to have a greater tendency to compare its appearance
    with others (PACS means 2.17 and 1.54), although Table 1 gives p = 0.07.
  source: Results, Group characteristics; Table 1, row PACS
  quote: as well as a greater level of appearance-related social comparison tendency
  statistics:
  - test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 3.66
    p: 0.07
    n: 13 overweight and 13 average weight women
  expected:
  - quantity: mean PACS score, overweight group
    value: 2.17
    tolerance: 0.217
    unit: points on a 1 to 5 scale
  - quantity: mean PACS score, average weight group
    value: 1.54
    tolerance: 0.154
    unit: points on a 1 to 5 scale
  criterion: The Methods say PACS scores were summed, but the means of Table 1 lie within the range of
    one item (1 to 5), so the score is read as the mean of the four items; a summed score is
    divided by four. Groups are compared as in table1-bmi. The sentence and the table disagree, and
    the readings are (a) the table, a higher overweight mean with p of 0.05 or more; (b) the
    sentence, a higher overweight mean with p < 0.05. Reproduced when both means are within
    tolerance and either reading holds; partially reproduced when the overweight mean is higher and
    a mean does not match. Which reading holds is stated.
- id: table1-no-other-differences
  statement: The groups do not differ in age, emotional eating, external eating or trait anxiety.
  source: Results, Group characteristics; Table 1
  quote: Other variables did not differ between the groups
  statistics:
  - about: age
    test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 0.06
    p: 0.80
    n: 13 overweight and 13 average weight women
  - about: DEBQ emotional eating
    test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 2.93
    p: 0.10
    n: 13 overweight and 13 average weight women
  - about: DEBQ external eating
    test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 2.20
    p: 0.15
    n: 13 overweight and 13 average weight women
  - about: trait anxiety (STAI-T)
    test: one-way comparison of the groups (F as printed in Table 1)
    statistic: F = 0.45
    p: 0.51
    n: 13 overweight and 13 average weight women
  criterion: A claim of absence. Each of the four variables is compared between the groups as in
    table1-bmi. The paper states no threshold for Table 1; 0.05 is used, the standard level, as it
    is the level the paper names elsewhere. Reproduced when none of the four has p < 0.05, not
    reproduced when any has. The means are reported beside those of Table 1 (overweight and average
    weight; age 20.31 and 20.15, emotional 33.61 and 27.62, external 35.16 and 31.08, anxiety 2.11
    and 2.26).
- id: stimuli-ratings
  statement: Independent raters judged the fat body images as more obese, less attractive, less
    positive and less arousing than the thin body images.
  source: Materials and Methods, Stimuli
  quote: Fat body images were rated as more obese, less attractive, less valenced and less aroused
    than thin body images
  statistics:
  - about: perceived body weight, fat against thin images
    test: F test over raters
    statistic: F (1, 14) = 48.15
    p: 0.001
    p_relation: "<"
    n: 15 raters, 42 fat and 42 thin images
  - about: attractiveness, fat against thin images
    test: F test over raters
    statistic: F (1, 14) = 58.87
    p: 0.001
    p_relation: "<"
    n: 15 raters, 42 fat and 42 thin images
  - about: valence, fat against thin images
    test: F test over raters
    statistic: F (1, 14) = 35.70
    p: 0.001
    p_relation: "<"
    n: 15 raters, 42 fat and 42 thin images
  - about: arousal, fat against thin images
    test: F test over raters
    statistic: F (1, 14) = 56.33
    p: 0.001
    p_relation: "<"
    n: 15 raters, 42 fat and 42 thin images
  criterion: The ratings are those of 15 students who were not in the fMRI study, on 5-point scales
    (Methods, Stimuli). Each rater's mean rating of the fat images is compared with their mean
    rating of the thin images in a repeated measures ANOVA with one factor of two levels, which the
    printed degrees of freedom (1, 14) imply. Reproduced when all four differences have the stated
    direction at p < 0.05; partially reproduced for two or three. The similarity ratings of the
    fMRI participants are other data and cannot stand in for these.
- id: wholebrain-perceptive-both-groups
  statement: In both groups, viewing fat and viewing thin bodies, each against scrambled control
    images, activates a perceptive network of bilateral fusiform gyrus (FBA), superior and inferior
    parietal lobule, middle and inferior occipital gyrus (EBA) and precuneus.
  source: Results, Generic group activation maps; S1 and S2 Tables, Fat > control and Thin > control
  quote: For both groups, the Fat-Control and Thin-Control contrasts showed activation of both
    perceptive and affective brain networks. The perceptive network included bilateral fusiform gyrus
    (covering FBA), superior and inferior parietal lobule, middle and inferior occipital gyrus
    (covering EBA) and precuneus
  criterion: >-
    WHOLE BRAIN. Processing (Methods, Imaging data analysis): realignment for head motion,
    co-registration to the participant's anatomical image, normalisation to Talairach space at
    3 x 3 x 3 mm, smoothing with a 6 mm FWHM Gaussian kernel. First level: a general linear model
    with one predictor per condition (fat, thin, control), each the 14 s blocks convolved with a
    canonical haemodynamic response. Second level: random effects, within each group of 13, on the
    contrasts Fat-Control, Thin-Control and Fat-Thin, as a one-sample t map thresholded at a
    whole-brain false discovery rate of 0.05 with clusters of at least 10 voxels.
    OPEN DETAILS that the paper does not state: slice timing correction, temporal high-pass
    filtering, motion regressors, correction for serial correlation, the shape of the canonical
    response, and whether the t maps were tested on one or two sides. Two-sided maps are used,
    since the tables list both directions of Fat-Thin. For the others the readings are (a) only the
    steps the paper names, with no added step; (b) the same with high-pass filtering and the six
    motion parameters as regressors. If images are normalised to an MNI template, the coordinates
    below are converted from Talairach and the conversion named.
    MEASURE. The paper does not say how a cluster was given its label. The readings are (i) a region
    is active when a voxel of a surviving cluster lies in the 10 mm sphere the Methods give for it
    (FBA, EBA, IPL; coordinates in roi-acc-group-effect); (ii) it is active when such a voxel lies
    within 10 mm of the peak that S1 or S2 Table lists for the region, contrast and hemisphere, with
    only the listed peaks counted. The 10 mm of (ii) is taken from the ROI size. S2 Table lists no
    fusiform, inferior parietal or occipital gyrus peak for Thin > control, against the sentence,
    so under (ii) those cells are left out.
    OUTCOME. Reproduced when, under one reading, FBA is active in both hemispheres and EBA and IPL
    in at least one, in each of the four maps (two groups by two contrasts); for (ii), when every
    listed peak of the fusiform, middle and inferior occipital gyri and inferior parietal lobule is
    active. Partially reproduced when at least half of those cells are active under one reading.
    The superior parietal and precuneus peaks have no ROI and are reported from the tables.
- id: wholebrain-affective-both-groups
  statement: In both groups, viewing fat and viewing thin bodies, each against control images,
    activates an affective network of middle and inferior frontal gyrus, DLPFC, parahippocampal
    gyrus and amygdala.
  source: Results, Generic group activation maps; S1 and S2 Tables, Fat > control and Thin > control
  quote: The affective network involved bilateral middle and inferior frontal gyrus, DLPFC,
    parahippocampal gyrus and amygdala
  depends_on:
  - wholebrain-perceptive-both-groups
  criterion: The maps, open details and the two readings of an active region are those of
    wholebrain-perceptive-both-groups. Under (i) the regions are the DLPFC and amygdala spheres.
    Under (ii) they are the peaks S1 and S2 Tables list as DLPFC and Amygdala. The tables list both
    regions in both hemispheres in every map except A-W Fat > control, which lists only the right
    hemisphere of each. Reproduced when, under one reading, each of the two regions is active in at
    least one hemisphere in each of the four maps. Partially reproduced when that holds for at
    least half of the eight region and map pairs. The middle and inferior frontal and
    parahippocampal peaks have no ROI and are reported from the tables; S1 Table lists no
    parahippocampal peak for Thin > control and S2 Table lists one only for Fat > control.
- id: wholebrain-mpfc-by-group
  statement: The medial prefrontal cortex is active for both fat and thin bodies against control in
    the overweight group, but only for thin bodies against control in the average weight group.
  source: Results, Generic group activation maps; Discussion, paragraph 5; S1 and S2 Tables
  quote: The bilateral MPFC was also activated in Fat-Control and Thin-Control contrasts within the
    overweight group, whereas MPFC activation was only found in Thin-Control condition within the
    average weight group
  depends_on:
  - wholebrain-perceptive-both-groups
  criterion: The maps and open details are those of wholebrain-perceptive-both-groups. MPFC is the pair
    of 10 mm spheres at Talairach (-6, 48, 18) and (6, 48, 18) (Methods, Imaging data analysis),
    active when it holds a voxel of a surviving cluster. Reproduced when MPFC is active in both
    hemispheres in O-W Fat-Control, O-W Thin-Control and A-W Thin-Control, and in neither hemisphere
    in A-W Fat-Control. Partially reproduced when A-W Fat-Control shows none and at least one
    hemisphere is active in each of the other three. The absence in A-W Fat-Control is judged on the
    spheres alone. The tables fit the sentence only loosely, and their peaks are shown as a
    variant. For the O-W group they list Medial Frontal Cortex in BA 6 at (-5, 6, 50) and (6, -1, 59)
    for fat and (-6, 10, 55) and (4, -1, 57) for thin, which is far from the MPFC spheres; for the
    A-W group, Medial Frontal Gyrus at (0, 62, 4) and (4, 53, -5) for thin. A-W Fat > control has a
    peak at (-3, 5, 61), close to the O-W peaks, under the name Superior Frontal Gyrus.
- id: fig2-average-weight-thin-over-fat
  statement: In the average weight group, thin bodies activate perceptive, affective and medial
    prefrontal regions more than fat bodies, among them MPFC, FBA, IPL, EBA, left precuneus, right
    DLPFC, ACC and amygdala.
  source: Results, Generic group activation maps; Figure 2; S2 Table, Thin > Fat
  quote: Specifically, in this condition the A-W group showed stronger activation in bilateral MPFC,
    bilateral fusiform gyrus (covering FBA), superior and inferior parietal lobule, middle and
    inferior occipital gyrus (covering EBA), left precuneus, as well as right DLPFC, bilateral ACC
    and bilateral amygdala
  depends_on:
  - wholebrain-perceptive-both-groups
  criterion: The sentence does not name the direction; the next one calls the overweight pattern (Fat
    above Thin) the reverse, and the Discussion says thin images gave the stronger activation, so
    the direction is Thin above Fat. The A-W map of Fat-Thin, its open details and the two readings
    of an active region are those of wholebrain-perceptive-both-groups. Under (i) the regions are
    seven sphere sets, MPFC, FBA, IPL, EBA and ACC and amygdala in at least one hemisphere, and the
    right DLPFC. Under (ii) they are the S2 Table Thin > Fat peaks of the medial frontal cortex,
    fusiform gyrus, inferior parietal lobule, inferior occipital gyrus, precuneus, anterior
    cingulate cortex and amygdala (the table lists no DLPFC and no middle occipital peak), each in
    at least one of the hemispheres listed. Reproduced when, under one reading, at least six of the
    seven are active with Thin above Fat; partially reproduced for three to five. Any of them with
    Fat above Thin is reported. No test between the groups is made, as the paper reports none for
    the whole brain.
- id: fig2-overweight-fat-over-thin
  statement: In the overweight group the pattern is reversed, with fat bodies activating bilateral
    superior parietal lobule, bilateral precuneus and right DLPFC more than thin bodies.
  source: Results, Generic group activation maps; Figure 2; S1 Table, Fat > Thin
  quote: However, the overweight group showed the reversed pattern, meaning that compared to Thin-body
    self-reflection, Fat-body self-reflection resulted in stronger activation of bilateral superior
    parietal lobule, bilateral precuneus, as well as right DLPFC
  depends_on:
  - wholebrain-perceptive-both-groups
  criterion: The O-W map of Fat-Thin and its open details are those of
    wholebrain-perceptive-both-groups. Superior parietal lobule and precuneus have no ROI in the
    Methods, so all regions are judged at the peaks of S1 Table, Fat > Thin, a region being active
    when a voxel of a surviving cluster lies within 10 mm (the ROI size) of its peak. These are
    superior parietal (-26, -64, 48) and (30, -64, 48), precuneus (-22, -65, 37) and (25, -61, 32).
    S1 Table has no peak named DLPFC here; the readings for it are (a) the right DLPFC sphere at
    (48, 7, 36), and (b) the right Middle Frontal Cortex peak in BA 46 at (47, 34, 22). Reproduced
    when all five are active with Fat above Thin, under one reading; partially reproduced for two to
    four. The Discussion adds left FBA and left EBA; S1 Table lists a left middle occipital peak
    (-33, -79, 16) and no fusiform peak, and both are reported.
- id: roi-acc-group-effect
  statement: The average weight group activates left and right ACC more than the overweight group, for
    both fat and thin bodies against control (main effect of group).
  source: Results, ROI analysis, paragraph 1; Figure 3
  quote: ANOVA revealed a significant main effect of Group within bilateral ACC [left ACC, F (1, 24) =
    11.11, p < .05; right ACC, F (1, 24) = 11.72, p < .05, corrected]. A-W group showed a
    significantly stronger activation in bilateral ACC than the O-W group in both Fat-Control and
    Thin-Control conditions
  statistics:
  - about: main effect of group, left ACC
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 11.11
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  - about: main effect of group, right ACC
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 11.72
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - wholebrain-perceptive-both-groups
  criterion: >-
    ROI. Processing and first-level model are those of wholebrain-perceptive-both-groups, with its
    two readings of the open details. ROIs are 10 mm spheres in Talairach space (Methods, Imaging
    data analysis), each in both hemispheres (x negative on the left), at MPFC (6, 48, 18), IPL
    (51, -30, 40), EBA (45, -65, 2), FBA (40, -43, -17), DLPFC (48, 7, 36), ACC (11, 23, 23),
    amygdala (29, -7, -20) and insula (29, 19, 7), 16 in all. For each participant and ROI the beta
    values of fat, thin and control are averaged over the sphere, and Fat-Control and Thin-Control
    enter a 2 (group, between) x 2 (condition, within) ANOVA, all as in the Methods. The degrees of
    freedom (1, 24) confirm the mixed design. An effect is significant at p < 0.003 (0.05/16,
    Bonferroni, Methods), which is what the paper's "p < .05, corrected" stands for.
    OPEN DETAILS. Whether 10 mm is the radius or the diameter; the readings are (a) radius 10 mm and
    (b) diameter 10 mm. How the time courses were scaled before the model; the figures plot "signal
    change", so percent signal change is used, and z-scored time courses are shown as a variant.
    A result counts under any combination of the readings of radius and of processing, and
    every combination is shown.
    OUTCOME. Reproduced when, under one combination, the main effect of group has p < 0.003 in both
    left and right ACC, with the A-W mean above the O-W mean in both Fat-Control and Thin-Control.
    Partially reproduced when that holds on one side only, or when both sides have that direction
    with p < 0.05 uncorrected. The F values are reported beside the paper's.
- id: roi-eba-interaction
  statement: Group and condition interact in left and right EBA; the fat minus thin difference is
    larger in the overweight than in the average weight group.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: significant Group × Condition interactions were found within bilateral EBA [left EBA, F (1, 24)
    = 34.43, p < .05; right EBA, F (1, 24) = 19.75, p < .05, corrected]
  statistics:
  - about: group by condition interaction, left EBA
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 34.43
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  - about: group by condition interaction, right EBA
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 19.75
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: The ROI method, threshold and readings are those of roi-acc-group-effect. Reproduced when,
    under one combination of readings, the interaction has p < 0.003 in both left and right EBA and
    Fat minus Thin is larger in the O-W than in the A-W group. Partially reproduced when that holds
    on one side only, or on both sides with p < 0.05 uncorrected.
- id: roi-fba-interaction
  statement: Group and condition interact in left and right FBA; the fat minus thin difference is
    larger in the overweight than in the average weight group.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: bilateral FBA [left FBA, F (1, 24) = 128.47, p < .05; right FBA, F (1, 24) = 12.87, p < .05,
    corrected]
  statistics:
  - about: group by condition interaction, left FBA
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 128.47
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  - about: group by condition interaction, right FBA
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 12.87
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: As roi-eba-interaction, for left and right FBA.
- id: roi-right-ipl-interaction
  statement: Group and condition interact in right IPL; the fat minus thin difference is larger in the
    overweight than in the average weight group.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: right IPL [ F (1, 24) = 13.05, p < .05, corrected]
  statistics:
  - about: group by condition interaction, right IPL
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 13.05
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: The ROI method, threshold and readings are those of roi-acc-group-effect. Reproduced when,
    under one combination of readings, the interaction has p < 0.003 in right IPL and Fat minus Thin
    is larger in the O-W than in the A-W group. Partially reproduced when that direction has
    p < 0.05 uncorrected. The left IPL, for which the paper reports no interaction, is reported
    beside it.
- id: roi-dlpfc-interaction
  statement: Group and condition interact in left and right DLPFC; the fat minus thin difference is
    larger in the overweight than in the average weight group.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: bilateral DLPFC [left DLPFC, F (1, 24) = 14.81, p < .05; right DLPFC, F (1, 24) = 24.79, p <
    .05, corrected]
  statistics:
  - about: group by condition interaction, left DLPFC
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 14.81
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  - about: group by condition interaction, right DLPFC
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 24.79
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: As roi-eba-interaction, for left and right DLPFC.
- id: roi-left-amygdala-interaction
  statement: Group and condition interact in the left amygdala; the fat minus thin difference is larger
    in the overweight than in the average weight group.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: left amygdala [ F (1, 24) = 11.46, p < .05, corrected]
  statistics:
  - about: group by condition interaction, left amygdala
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 11.46
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: As roi-right-ipl-interaction, for the left amygdala, with the right amygdala reported
    beside it.
- id: roi-left-mpfc-interaction
  statement: Group and condition interact in left MPFC; the fat minus thin difference is larger in the
    overweight than in the average weight group.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: left MPFC [ F (1, 24) = 14.21, p < .05, corrected]
  statistics:
  - about: group by condition interaction, left MPFC
    test: 2 (group) x 2 (condition) ANOVA
    statistic: F (1, 24) = 14.21
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight and 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: As roi-right-ipl-interaction, for left MPFC, with right MPFC reported beside it. With a
    radius of 10 mm the left and right MPFC spheres overlap; they are used as the Methods give them.
- id: simple-average-weight-thin-over-fat
  statement: Within the average weight group, thin bodies activate bilateral EBA, bilateral FBA, right
    IPL, bilateral DLPFC, left amygdala and left MPFC more than fat bodies.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: within the A-W Group, activation in Thin-Control was stronger than in Fat-Control condition
    within bilateral EBA, bilateral FBA, right IPL, bilateral DLPFC, left amygdala and left MPFC (all
    p s < 0.05, corrected)
  statistics:
  - about: Thin-Control against Fat-Control in the average weight group, each of the nine ROIs
    test: simple effect analysis
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 average weight women
  depends_on:
  - roi-acc-group-effect
  criterion: The ROI method and readings are those of roi-acc-group-effect. In each of the nine ROIs
    Thin-Control is compared with Fat-Control within the A-W group. The paper does not say which
    error term was used; the readings are (i) a paired t-test within the group, 12 degrees of
    freedom, and (ii) the pooled error of the mixed ANOVA, 24 degrees of freedom. It does not say
    what "corrected" covers here; the readings are (a) p < 0.003, the Bonferroni level the Methods
    give for the ROI analysis, and (b) a Bonferroni correction over the two groups tested in each
    ROI, p < 0.025. Reproduced when, under one combination, all nine ROIs show Thin above Fat at
    the threshold; partially reproduced for five to eight.
- id: simple-overweight-fat-over-thin
  statement: Within the overweight group, fat bodies activate left EBA and left FBA more than thin
    bodies.
  source: Results, ROI analysis, paragraph 2; Figure 4
  quote: Within the O-W Group, Fat-Control resulted in stronger activation than Thin-Control within the
    left EBA and left FBA (all p s < 0.05, corrected
  statistics:
  - about: Fat-Control against Thin-Control in the overweight group, left EBA and left FBA
    test: simple effect analysis
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 13 overweight women
  depends_on:
  - roi-acc-group-effect
  criterion: The comparison, error terms and thresholds are those of
    simple-average-weight-thin-over-fat, within the O-W group. Reproduced when, under one
    combination of readings, both left EBA and left FBA show Fat above Thin at the threshold;
    partially reproduced when one does. The other seven ROIs, for which the paper reports no
    significant simple effect in this group, are reported beside them.
- id: overweight-amygdala-dlpfc-trend
  statement: In the overweight group the left amygdala and bilateral DLPFC show only a trend towards
    more activation for fat than for thin bodies, the reverse of the average weight group.
  source: Discussion, paragraph 4 (affective processing)
  quote: Thin vs. Fat contrast had stronger activation in the left amygdala and bilateral DLPFC in the
    A-W group, whereas the O-W group showed a trend of the reverse activation pattern in these two
    areas
  depends_on:
  - roi-acc-group-effect
  - simple-average-weight-thin-over-fat
  criterion: The paper gives no test for the trend, so it is judged on direction and on the absence of a
    significant simple effect, which the Results imply by naming only left EBA and left FBA for this
    group. In left amygdala, left DLPFC and right DLPFC the O-W group's mean Fat-Control is compared
    with its Thin-Control, with the ROI method of roi-acc-group-effect and the simple effect test of
    simple-average-weight-thin-over-fat. Reproduced when, under one combination of readings, Fat is
    above Thin in all three and none is significant at the threshold; partially reproduced when Fat
    is above Thin in two of them, or in all three with a significant effect in any.
- id: table2-amygdala-mediation
  statement: Body dissatisfaction (NPS-F) fully mediates the relation of BMI to the left amygdala's fat
    minus thin response, and adds 13% to the variance explained.
  source: Results, Mediational effect of body dissatisfaction, paragraph 3; Table 2, Left AMYG; S1 File
  quote: Path analysis showed that only within the left amygdala, NPS-F completely mediated the group
    difference in β values in the Fat-Thin contrast. Including NPS-F as a mediator made the model
    explain an additional 13% of variance in signal change
  statistics:
  - about: step 1, BMI predicting left amygdala Fat-Thin (beta .52)
    test: linear regression
    p: 0.001
    p_relation: "<"
    n: 26 women
  - about: step 2, NPS-F predicting left amygdala Fat-Thin (beta .63)
    test: linear regression
    p: 0.01
    p_relation: "<"
    n: 26 women
  - about: step 3, NPS-F with BMI in the model (beta .63; BMI not significant)
    test: linear regression
    p: 0.01
    p_relation: "<"
    n: 26 women
  expected:
  - quantity: standardised coefficient of BMI, step 1
    value: 0.52
    tolerance: 0.052
  - quantity: standardised coefficient of NPS-F, step 2
    value: 0.63
    tolerance: 0.063
  - quantity: standardised coefficient of NPS-F, step 3
    value: 0.63
    tolerance: 0.063
  - quantity: R2, step 1
    value: 0.27
    tolerance: 0.027
  - quantity: R2, step 3
    value: 0.40
    tolerance: 0.04
  - quantity: change in R2 from step 1 to step 3
    value: 0.13
    tolerance: 0.013
  depends_on:
  - roi-acc-group-effect
  criterion: >-
    The Baron and Kenny steps (Results, Mediational effect; S1 File) by linear regression over the 26
    women, on the left amygdala's Fat-Thin beta from the ROI method and readings of
    roi-acc-group-effect. Step 1, BMI predicts the beta; step 2, NPS-F predicts it; step 3, both
    predict it. S1 File also requires that BMI predict NPS-F, which the paper does not report; it is
    tested too. Coefficients are standardised, as the squares of the single ones equal the printed
    R2.
    OPEN DETAILS. The independent variable is called BMI in the Methods and Table 2 and a group
    difference in the Results; the readings are (a) BMI as a continuous variable and (b) group (O-W
    against A-W). How step 3 was fitted; the readings are (i) both predictors entered together, and
    (ii) stepwise, the non-significant predictor dropped, which fits the printed step 3 (R2 .40 is
    .63 squared). In (ii) the change in R2 is that between the NPS-F model and the BMI model. The
    level for the regressions is not stated; 0.05 is used, since the coefficient of .52 could not
    pass 0.003 with 26 women.
    OUTCOME. Mediation is complete when BMI predicts the beta, NPS-F predicts it, BMI predicts NPS-F,
    and in step 3 NPS-F is significant and BMI is not. Reproduced when, under one combination, that
    pattern holds with all coefficients positive and all expected values are within tolerance.
    Partially reproduced when the pattern holds and a value does not match. The effect of BMI in
    step 3 with both entered is reported either way.
- id: table2-dlpfc-no-mediation
  statement: In left DLPFC both BMI and NPS-F relate to the fat minus thin response, but NPS-F does not
    mediate the relation of BMI and adds nothing to the variance explained.
  source: Results, Mediational effect of body dissatisfaction, paragraph 3; Table 2, Left DLPFC
  quote: NPS-F also significantly correlated with left DLPFC β values in Fat-Thin contrast. However, no
    mediational effect of NPS-F was observed within this area
  statistics:
  - about: step 1, BMI predicting left DLPFC Fat-Thin (beta .61)
    test: linear regression
    p: 0.01
    p_relation: "<"
    n: 26 women
  - about: step 2, NPS-F predicting left DLPFC Fat-Thin (beta .55)
    test: linear regression
    p: 0.01
    p_relation: "<"
    n: 26 women
  - about: step 3, BMI with NPS-F in the model (beta .61; NPS-F not significant)
    test: linear regression
    p: 0.001
    p_relation: "<"
    n: 26 women
  expected:
  - quantity: standardised coefficient of BMI, step 1
    value: 0.61
    tolerance: 0.061
  - quantity: standardised coefficient of NPS-F, step 2
    value: 0.55
    tolerance: 0.055
  - quantity: standardised coefficient of BMI, step 3
    value: 0.61
    tolerance: 0.061
  - quantity: R2, step 1
    value: 0.37
    tolerance: 0.037
  - quantity: R2, step 3
    value: 0.37
    tolerance: 0.037
  depends_on:
  - roi-acc-group-effect
  - table2-amygdala-mediation
  criterion: The three steps, readings and level are those of table2-amygdala-mediation, on the left
    DLPFC. The pattern is that BMI and NPS-F each predict the beta alone, and in step 3 NPS-F is not
    significant. The absence of mediation is judged on the paper's test alone, step 3 with BMI as a
    continuous variable and both predictors entered, as Table 2 labels it (BMI+NPS-F); the other
    readings are shown. Not reproduced when NPS-F is significant there. Reproduced when the pattern
    holds and the expected values are within tolerance, a value of step 3 counting under either way
    of fitting it; partially reproduced when the pattern holds and a value does not match. The printed
    change in R2 is 0.
- id: fig5-npsf-correlations
  statement: Across all participants, body dissatisfaction correlates positively with the fat minus thin
    response of the left amygdala and of the left DLPFC.
  source: Figure 5 legend; Discussion, paragraph 4 (affective processing); Table 2, step 2
  quote: Positive correlations between NPS-F scores and neural activations during fat vs. thin body
    image self-reflection in left amygdala (x = -29, y = -7, z = -20) and left DLPFC (x = -48, y = 7, z
    = 36)
  statistics:
  - about: NPS-F and left amygdala Fat-Thin (.63 in Table 2, step 2)
    test: linear regression with one predictor
    p: 0.01
    p_relation: "<"
    n: 26 women
  - about: NPS-F and left DLPFC Fat-Thin (.55 in Table 2, step 2)
    test: linear regression with one predictor
    p: 0.01
    p_relation: "<"
    n: 26 women
  depends_on:
  - roi-acc-group-effect
  criterion: The Pearson correlation over the 26 women of NPS-F with the Fat-Thin beta of each ROI, from
    the ROI method and readings of roi-acc-group-effect. It equals the standardised coefficient of
    step 2 in Table 2 (.63 and .55), whose values are judged in the two Table 2 claims. The threshold
    is open, since Figure 5 gives 0.003 (0.05/16) while the printed .55 has p of about 0.0036 with 26
    women, and Table 2 marks it p < .01. The readings are (a) p < 0.003 and (b) p < 0.01. Reproduced
    when, under one combination of readings, both correlations are positive and significant;
    partially reproduced when one is.
- id: no-other-npsf-correlations
  statement: Body dissatisfaction does not correlate with the response of the other regions tested, so
    none of them shows mediation.
  source: Results, Mediational effect of body dissatisfaction, paragraphs 2 and 3
  quote: No other significant correlations were found
  depends_on:
  - roi-acc-group-effect
  - fig5-npsf-correlations
  criterion: A claim of absence. The regions are those the Results name for the path analysis, less left
    amygdala and left DLPFC. They are left and right ACC in Fat-Control and in Thin-Control, and
    bilateral EBA, bilateral FBA, right DLPFC, right IPL and left MPFC in Fat-Thin, 11 correlations
    of NPS-F with the ROI beta over the 26 women. The threshold is p < 0.003, the Bonferroni level
    Figure 5 states for these correlations. ROIs have a radius of 10 mm and the processing is only
    the steps the paper names (reading (a) of each in the claims this one depends on); the other
    readings, and the levels 0.01 and 0.05, are shown as variants. Reproduced when none of the 11 is
    significant, not reproduced when any is. All 11 coefficients are reported.
E
python tools/claims_check.py claims/gao-2016.yaml paper/10.1371-journal.pone.0164450.txt
grep -nE "—|–|\brather\b" claims/gao-2016.yaml; git status --short
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/gao-2016.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i '1s/Gao, et al\./Gao et al./' claims/gao-2016.yaml
python3 - <<'E'
p='claims/gao-2016.yaml'; s=open(p).read()
a="the steps the paper names (reading (a) of each in the claims this one depends on); the other\n    readings,"
assert a in s
s=s.replace(a,"the steps the paper names (reading (a) of each in the claims this one depends on), an assumption\n    where the paper is silent; the other readings,")
open(p,'w').write(s)
E
python tools/claims_check.py claims/gao-2016.yaml paper/10.1371-journal.pone.0164450.txt; head -3 claims/gao-2016.yaml; ls -la scripts
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/gao-2016.yaml` with 25 claims. The quote and schema checker reports 0 problems, and nothing is committed.

**Text read:** the PubMed Central version (PMC5072594, flattened JATS) with its Methods, S1 File (path analysis) and S1 and S2 Tables (activated areas). There was no PDF, so I read the figure legends but not the figures. The paper links no analysis code. I looked at the dataset's title only.

**Counts:** of the 25 claims:

| Field | Claims |
|---|---|
| Quote | 24 |
| `inferred` (the BMI row of Table 1) | 1 |
| Reported statistics | 18 |
| Expected values | 6 |
| Criterion | 25 |

**Details the paper leaves open, with the readings named:**
- **Preprocessing** (slice timing, high-pass filter, motion regressors, serial correlation, response shape): only the steps the paper names, or those plus high-pass filtering and motion regressors. Two-sided maps are used.
- **How clusters got region names:** a significant voxel inside the ROI sphere, or one within 10 mm of the peak listed in S1 or S2 Table.
- **ROI size:** 10 mm as radius or as diameter.
- **Beta scaling:** percent signal change, with z-scores as a variant.
- **Simple effects:** within-group or pooled error term, and p < 0.003 or p < 0.025 as "corrected".
- **Path analysis:** BMI as a continuous variable or as group, and step 3 with both predictors or stepwise. The level is unstated, so 0.05 is used.
- **NPS-F correlations:** p < 0.003 (Figure 5) or p < 0.01 (Table 2).
- **PACS:** Table 1 (p = 0.07) or the sentence calling the group difference real.
- **Right DLPFC in the overweight Fat > Thin map:** the ROI sphere or the BA 46 peak.

The "no other correlations" claim is judged on one fixed set of choices (10 mm radius, named steps only), marked as an assumption. The "partially reproduced" thresholds are my grading, and the file says so.

**Where the paper disagrees with itself** (recorded in the file):
- The F values printed for BMI (35.84) and NPS-F (771.10) do not follow from the table's own means and SDs, which give about 121.9 and 22.9. They are reported but not judged.
- In Table 2, some significance stars do not fit the coefficients, and the step 3 R² matches a model with one predictor.
- Several whole-brain regions named in the text are missing from S1 or S2 Table for that contrast.

**Missing from the paper that claims needed:**
- analysis code
- the regression of NPS-F on BMI, which the mediation method requires
- a test for the overweight group's "trend"
- the name of the test in Table 1

None of these stopped a claim from being written. The stimulus ratings came from 15 separate raters, and the paper does not say where those data are.

## End of run

13 turns, 4 minutes, $1.25 at API prices, result: success.
