# calderon-juarez-2023 · claims · run 52303016022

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
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; ls claims; wc paper/*.txt; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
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
 "file_path": "paper/10.1038-s41598-023-40385-1.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; python3 -I - paper/*.docx <<'E'
import sys,zipfile,re
z=zipfile.ZipFile(sys.argv[1]);print(z.namelist())
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:(p|tr)>','\n',x)
print(re.sub(r'<[^>]+>','',x))
E
grep -rl autonomic-aging . --include=*.yaml --include=*.json --include=*.md | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The text and supplement are complete, so I'll look at the registry's dataset record and the linked code next.

**Agent calls Bash**

```bash
cat papers/datasets/calderon-juarez-2023.yaml papers/match/physionet-autonomic-aging-cardiovascular.yaml; grep -n -A12 calderon papers/manifest.yaml; grep -n -B3 -A12 autonomic-aging targets/physionet.json | cut -c1-1500; python3 -c "
import zipfile,re,glob
x=zipfile.ZipFile(glob.glob('paper/*.docx')[0]).read('word/document.xml').decode()
i=x.find('determine the value');print(re.sub(r'<w:rPr>.*?</w:rPr>','',x[i-200:i+1500]))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dl; cd $TMPDIR/dl; curl -sSL -m 60 -o k.html -w '%{http_code} %{url_effective}\n' https://sites.google.com/site/chriskeylocknet/software/surrogate-generation-algorithms/pwiaaft; curl -sSL -m 60 -o c.html -w '%{http_code} %{url_effective}\n' https://tocsy.pik-potsdam.de/CRPtoolbox/; for f in k c; do echo == $f; python3 -I -c "
import re,sys,html
s=open(sys.argv[1],errors='replace').read()
print(set(re.findall(r'href=\"([^\"]+)\"',s)))
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S);print(re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))[:5000])" $f.html; done
```

Result: the fetched text is not kept.

**Agent**

The surrogate code page needs a Google sign-in, so that code is unavailable. The CRP toolbox manual is open, so I'll read the functions the paper relied on.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; B='https://tocsy.pik-potsdam.de/CRPtoolbox/'
for f in crqa mi fnn crp content_install; do curl -sSL -m 60 -o $f.html -w "%{http_code} $f\n" "$B?q=$f"; python3 -I -c "
import re,sys,html
s=open(sys.argv[1],errors='replace').read()
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S);s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
i=s.find('winplot');print(s[i:i+6500])" $f.html; done; cd - >/dev/null
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl; curl -sSL -m 60 -o p.html -w '%{http_code}\n' https://physionet.org/content/autonomic-aging-cardiovascular/1.0.0/; python3 -I -c "
import re,html
s=open('p.html',errors='replace').read()
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S);s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
i=s.find('Abstract');j=s.find('Files',i);print(s[i:i+1800])"; cd - >/dev/null
```

```
200 crqa
winplot General Information The toolbox contains MATLAB ® routines for computing recurrence plots and solving related problems (e.g., phasespace reconstruction). It includes extended recurrence quantification ( Marwan et al., Phys. Rev. E, 2002 ), recurrence network measures ( Marwan et al., Phys. Lett. A, 2009 ), cross recurrence plots ( Marwan & Kurths, Phys. Lett. A, 2002 ; Marwan et al., Nonlin. Proc. Geophys., 2002 ), and joint recurrence plots ( Romano et al., Phys. Lett. A, 2004 ). Most functions come with a user-friendly graphical user interface, however, a pure command-line application of the programmes is also possible. Parameters in [ ] are optional. Starting with Release R2014b, MATLAB contains significant changes in its graphical engine causing some problems for running the CRP Toolbox in the newer MATLAB versions. We have tried to fix several serious issues that might be mainly compatible to the MATLAB releases starting with R2014b. However, due to a new but less efficient handling of objects within MATLAB R2014b, the speed of some functions of the CRP Toolbox are lowered by a factor up to 10(!). We have not yet found a good solution to speed up the code (the problem is not the implementation of the CRP Toolbox but in some MATLAB internal functions related to the object handling). Requirements This toolbox requires MATLAB 7 (MATLAB 2007) or newer. Required MATLAB toolboxes: Statistics and Machine Learning Toolbox Signal Processing Toolbox How to get Look at the installation notes . How to cite Check the conditions for using the toolbox at installation page for required references. Moreover, add the specific following one for the software: N. Marwan: Cross Recurrence Plot Toolbox for MATLAB, Version 5.30R39, https://tocsy.pik-potsdam.de/CRPtoolbox/, accessed 2026-12-28. BibTeX: @software{crptoolbox, author = {N. Marwan}, title = {{CRP Toolbox}}, version = {5.30R39}, year = {2026}, url = {https://tocsy.pik-potsdam.de/CRPtoolbox}, date = {2026-12
[... 8 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; grep -oE '(href|value|action)="[^"]*(crqa|fnn|=mi|/mi)[^"]*"' c.html | head; grep -oE '.{150}>crqa<.{80}' c.html | head -3; grep -n 'crqa' c.html | head -5 | cut -c1-300
for f in man_crqa man_mi man_fnn man_crp; do curl -sSL -m 60 -o $f.html -w "%{http_code} $f\n" "https://tocsy.pik-potsdam.de/CRPtoolbox/?q=$f"; python3 -I -c "
import re,sys,html
s=open(sys.argv[1],errors='replace').read()
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S);s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
i=s.find('winplot');s=s[i:];print('GENERIC' if s[:30].find('General Info')>=0 else s[:5500])" $f.html; done; cd - >/dev/null
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl
for f in crqa mi fnn crp; do curl -sSL -m 60 -o fnc_$f.html -w "%{http_code} $f\n" "https://tocsy.pik-potsdam.de/CRPtoolbox/?q=fnc_$f"; python3 -I -c "
import re,sys,html
s=open(sys.argv[1],errors='replace').read()
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S);s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
i=s.find('winplot');print(s[i:i+6000])" fnc_$f.html; done; cd - >/dev/null
```

Result: the fetched text is not kept.

**Agent**

Everything the criteria need from the text, supplement and toolbox manual is in hand. Writing the claims file.

**Agent calls Bash**

```bash
cat > claims/calderon-juarez-2023.yaml <<'EOF'
# Claims for Calderon-Juarez, Gonzalez-Gomez, Echeverria & Lerma (2023), "Revisiting nonlinearity
# of heart rate variability in healthy aging", Scientific Reports, doi:10.1038/s41598-023-40385-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record's full text as served by PubMed Central (PMC10425345, open
# access JATS, flattened), with its Methods and tables, and the supplement (MOESM1, a Word file
# holding the steps of the IAAFT and GWR surrogate algorithms, no results). No PDF or figure image
# was supplied, so numbers and significance marks shown only in Figures 1 to 7 (group means of the
# indices, percentages of nonlinear series, odds ratios with their intervals) were not read. The
# claims on those figures rest on the text and legends, and have no expected values.
#
# Data the paper used: the PhysioNet database Autonomic Aging, version 1.0.0, 1121 healthy
# volunteers recorded at Jena University Hospital, 18 to 92 years old. For each participant one
# ECG channel (lead II, 1000 Hz, supine rest, 8 to 36 min), an age range, sex and body mass index
# (BMI). 71 recordings were left out (noise, ectopic beats, supraventricular arrhythmia, or no
# recording) and 24 subjects with unspecified age, leaving 1026 (632 female, 394 male). Women and
# men per age group: 18-29 years 454 and 217; 30-39 65 and 74; 40-49 44 and 49; 50-59 28 and 34;
# 60-69 24 and 15; 70+ 17 and 5. The paper does not list the excluded recordings.
#
# Code: the paper links no analysis code of its own, only two third-party MATLAB tools, and gives
# no version for either.
# - Surrogates, https://sites.google.com/site/chriskeylocknet/software/surrogate-generation-algorithms/pwiaaft
#   On 2026-12-28 the page asked for a Google sign-in, so this code was NOT read.
# - Recurrence plots, https://tocsy.pik-potsdam.de/CRPtoolbox/ (CRP Toolbox; the site showed version
#   5.30R39 on 2026-12-28). The code is given out on registration and was not read; the public
#   manual pages of crqa, crp, mi and fnn were. Where a criterion says "toolbox default" it is the
#   default on those pages. The paper does not say that it kept the defaults.
#
# Methods shared by several claims are written out once and referred to by claim id: the RR series
# and linear indices, and the ANOVA with its pairwise comparisons, in table2-age-main-effect; DET
# and LAM in fig4-lam-higher-older; the surrogate test in fig5-fewer-nonlinear-older; the logistic
# regression in fig7-det-age.
#
# "Partially reproduced" bounds, and the counts that stand for "few", are set here before any
# analysis; the paper gives no such numbers.
schema_version: 2
paper: doi:10.1038/s41598-023-40385-1
claims:
- id: table1-sex-by-age
  statement: The proportion of male and female participants differs across the six age groups, with
    women the majority at 18-29, 60-69 and 70+ years and men the slight majority between 30 and 59.
  source: Methods, Study design, paragraph 2; Table 1
  quote: The proportion of male and female participants was different across the age groups (p <
    0.001)
  statistics:
  - test: Pearson's chi-squared test
    p: 0.001
    p_relation: "<"
    n: 1026 subjects (632 female, 394 male) in six age groups
  expected:
  - quantity: female share, 18-29 years
    value: 67.7
    tolerance: 6.77
    unit: "%"
  - quantity: female share, 30-39 years
    value: 46.8
    tolerance: 4.68
    unit: "%"
  - quantity: female share, 40-49 years
    value: 47.3
    tolerance: 4.73
    unit: "%"
  - quantity: female share, 50-59 years
    value: 45.2
    tolerance: 4.52
    unit: "%"
  - quantity: female share, 60-69 years
    value: 61.5
    tolerance: 6.15
    unit: "%"
  - quantity: female share, 70+ years
    value: 77.3
    tolerance: 7.73
    unit: "%"
  criterion: Pearson's chi-squared test (Methods, Statistical analysis) on the table of sex by the
    six age groups of Methods, Study design, for the subjects kept for the HRV analysis.
    Reproduced when p < 0.001 and the six female shares are within tolerance; partially reproduced
    when p < 0.001 but a share is not. The paper does not list the recordings it excluded, so the
    subjects kept here are those that pass the selection in table2-age-main-effect. The same test
    on all subjects with a stated age and sex is shown as a variant.
- id: table1-bmi
  statement: Mean BMI per age group and sex lies between 22 and 29 kg/m2, lowest in the 18-29 years
    group for both sexes.
  source: Table 1
  inferred: Numbers from Table 1; no sentence states them.
  expected:
  - quantity: mean BMI, women 18-29 years
    value: 22
    tolerance: 2.2
    unit: kg/m2
  - quantity: mean BMI, men 18-29 years
    value: 23
    tolerance: 2.3
    unit: kg/m2
  - quantity: mean BMI, women 30-39 years
    value: 23
    tolerance: 2.3
    unit: kg/m2
  - quantity: mean BMI, men 30-39 years
    value: 25
    tolerance: 2.5
    unit: kg/m2
  - quantity: mean BMI, women 40-49 years
    value: 27
    tolerance: 2.7
    unit: kg/m2
  - quantity: mean BMI, men 40-49 years
    value: 26
    tolerance: 2.6
    unit: kg/m2
  - quantity: mean BMI, women 50-59 years
    value: 29
    tolerance: 2.9
    unit: kg/m2
  - quantity: mean BMI, men 50-59 years
    value: 27
    tolerance: 2.7
    unit: kg/m2
  - quantity: mean BMI, women 60-69 years
    value: 26
    tolerance: 2.6
    unit: kg/m2
  - quantity: mean BMI, men 60-69 years
    value: 27
    tolerance: 2.7
    unit: kg/m2
  - quantity: mean BMI, women 70+ years
    value: 26
    tolerance: 2.6
    unit: kg/m2
  - quantity: mean BMI, men 70+ years
    value: 26
    tolerance: 2.6
    unit: kg/m2
  criterion: Mean of the BMI values in each age and sex group (Methods, Statistical analysis,
    describes continuous variables as mean and standard deviation), over the subjects kept as in
    table2-age-main-effect. Reproduced when all twelve means are within tolerance; partially
    reproduced when seven to eleven are. The tolerance is 10% of the mean, because the standard
    deviations in the table (2 to 9 kg/m2) describe the spread of subjects and not the uncertainty
    of the mean.
- id: fig2-surrogate-similarity
  statement: A surrogate series made by the wavelet-based algorithm imitates the original HRV series,
    and their recurrence plots have a similar texture.
  source: Results, paragraph 1; Figure 2 and its legend
  quote: Illustrative HRV time series and a surrogate time series generated by the PWIAAFT algorithm
    (upper row). Also, their corresponding recurrence plots are shown (bottom row), where a similar
    texture is observed
  criterion: The paper shows one example by eye, does not name the subject, and gives no measure of
    similar texture. No quantitative test can be taken from it, so the claim cannot be scored and
    is to be recorded as methods_underspecified. An original series, one surrogate made as in
    fig5-fewer-nonlinear-older and their recurrence plots may be shown as an illustration.
- id: fig3-hr-no-age-difference
  statement: Mean heart rate in the groups older than 30 years does not differ significantly from
    that of the 18-29 years group.
  source: Results, paragraph 1; Figure 3
  quote: There are no significant differences in the mean HR of groups older than 30 years compared
    with the 18–29 years group
  statistics:
  - test: two-way ANOVA, pairwise comparisons against 18-29 years (same sex)
    p: 0.05
    p_relation: ">"
    corrected: Bonferroni
  criterion: A claim of absence, judged on the paper's test. Mean HR as in table2-age-main-effect,
    with the pairwise comparisons described there, each of the five older groups against 18-29
    years within the same sex (Figure 3 legend), ten comparisons. Reproduced when none has an
    adjusted p < 0.05, not reproduced when any does. The adjustment that decides is reading (a) of
    the Bonferroni family in table2-age-main-effect. The mean differences are reported either way.
    The age main effect on HR (Table 2, p = 0.021) belongs to table2-age-main-effect.
- id: fig3-sdnn-rmssd-lower
  statement: SDNN and RMSSD are smaller in the groups older than 30 years than in the 18-29 years
    group of the same sex.
  source: Results, paragraph 1; Figure 3
  quote: The groups older than 30 years of age show smaller values of SDNN and RMSSD compared with the
    18–29 years group (same sex)
  statistics:
  - test: two-way ANOVA, pairwise comparisons against 18-29 years (same sex)
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  criterion: SDNN and RMSSD, and the pairwise comparisons, as in table2-age-main-effect. Five older
    groups against 18-29 years, in each sex and for each index, twenty comparisons. Reproduced
    when the older group's mean is lower with adjusted p < 0.05 in all twenty; partially reproduced
    when that holds in at least eleven. The text states the finding for all groups. The marks in
    Figure 3 could not be read, so any comparison the figure leaves unmarked is not known here.
- id: fig3-few-sex-differences
  statement: Within an age group, males and females differ in few of the linear HRV indices.
  source: Results, paragraph 1; Figure 3
  quote: Few differences are observed between males and females in all linear HRV indices (same age
    group)
  criterion: HR, SDNN, RMSSD and LF/HF and the pairwise comparisons as in table2-age-main-effect, male
    against female within each of the six age groups, 24 comparisons at adjusted p < 0.05 (Figure 3
    legend). The paper does not say how many differences are few. Set here, reproduced when one to
    six of the 24 (up to a quarter) are significant; partially reproduced when none or seven to
    twelve are; not reproduced above twelve. The significant pairs are listed.
- id: table2-age-main-effect
  statement: Age group has a significant main effect on every HRV variable analysed (HR, SDNN, RMSSD,
    LF/HF, DET and LAM).
  source: Results, paragraph 3; Table 2
  quote: Age has a significant effect on all variables analyzed here
  statistics:
  - about: HR
    test: two-way ANOVA, main effect of age
    p: 0.021
  - about: SDNN
    test: two-way ANOVA, main effect of age
    p: 0.001
    p_relation: "<"
  - about: RMSSD
    test: two-way ANOVA, main effect of age
    p: 0.001
    p_relation: "<"
  - about: LF/HF
    test: two-way ANOVA, main effect of age
    p: 0.001
    p_relation: "<"
  - about: DET
    test: two-way ANOVA, main effect of age
    p: 0.001
    p_relation: "<"
  - about: LAM
    test: two-way ANOVA, main effect of age
    p: 0.001
    p_relation: "<"
  criterion: >-
    Reproduced when the age main effect has p < 0.05 for all six variables; partially reproduced
    when it does for four or five.
    SUBJECTS AND SEGMENT (Methods, Study design). One ECG channel (lead II) per participant; the
    last 5 min of the recording; when that segment is noisy or shows an arrhythmia, the clean 5-min
    segment nearest to the end; when there is none, the recording is left out, as are subjects of
    unspecified age. Age groups are 18-29, 30-39, 40-49, 50-59, 60-69 and 70+ years.
    RR SERIES (Methods, ECG processing). R waves are detected, checked by eye, and any remaining
    ectopic beats are replaced by interpolated RR values. The paper did this in Kubios HRV premium
    with two trained observers. The R-wave detector, the rule for calling a segment noisy, and the
    settings of the beat correction are open; the paper reports only that 15 recordings (1.5%)
    needed correction, of 0.55% to 1.24% of beats. Whatever detector and rule are used are an
    assumption, fixed before the claims are tested, and the numbers excluded and corrected are
    compared with the paper's (71 recordings excluded, 15 corrected). No detrending is mentioned
    and none is applied.
    LINEAR INDICES (Methods, HRV linear indices). Mean HR, SDNN and RMSSD over the 5-min segment.
    For LF/HF the RR series is resampled at 3 Hz, a Hamming window of 300 points is applied with
    50% overlap, and power from the discrete Fourier transform is taken in LF (0.04-0.15 Hz) and HF
    (0.15-0.4 Hz). The interpolation used to resample is not stated; cubic spline is used, with the
    mean removed per window, as standard choices. DET and LAM are as in fig4-lam-higher-older.
    TEST (Methods, Statistical analysis). Two-way ANOVA with age group, sex and their interaction,
    in SPSS 26, on untransformed values, significance at p < 0.05. The type of sums of squares is
    not stated and matters, as the groups are unequal; type III is used, the default of SPSS, and
    type II is shown as a variant.
    PAIRWISE COMPARISONS (same paragraph), used by the claims on Figures 3 and 4. Comparisons of
    group means within the ANOVA model, sexes within an age group and every age group against all
    others within a sex, adjusted by Bonferroni. The family over which the adjustment runs is open.
    Reading (a), the one SPSS applies to such comparisons, adjusts within each simple effect, by 15
    for the pairs of age groups within one sex and by 1 for the sexes within one age group. Reading
    (b) adjusts over all comparisons of a kind for a variable, by 30 for age and by 6 for sex.
- id: table2-sex-main-effect
  statement: Sex has a significant main effect on LF/HF, DET and LAM, and not on HR, SDNN or RMSSD.
  source: Results, paragraph 3; Table 2
  quote: And sex has only a significant effect on LF/HF, DET and LAM
  statistics:
  - about: HR
    test: two-way ANOVA, main effect of sex
    p: 0.419
  - about: SDNN
    test: two-way ANOVA, main effect of sex
    p: 0.75
  - about: RMSSD
    test: two-way ANOVA, main effect of sex
    p: 0.159
  - about: LF/HF
    test: two-way ANOVA, main effect of sex
    p: 0.001
    p_relation: "<"
  - about: DET
    test: two-way ANOVA, main effect of sex
    p: 0.014
  - about: LAM
    test: two-way ANOVA, main effect of sex
    p: 0.001
    p_relation: "<"
  criterion: The two-way ANOVA of table2-age-main-effect, threshold p < 0.05. Reproduced when the sex
    main effect is significant for LF/HF, DET and LAM and not for HR, SDNN and RMSSD; partially
    reproduced when four or five of the six variables fall on the side the paper reports. The
    size of each effect is reported.
- id: table2-no-interaction
  statement: The interaction between age group and sex is not significant for any HRV variable.
  source: Results, paragraph 3; Table 2
  quote: the interaction between age and sex is not significant for any HRV variable
  statistics:
  - about: HR
    test: two-way ANOVA, age by sex interaction
    p: 0.513
  - about: SDNN
    test: two-way ANOVA, age by sex interaction
    p: 0.172
  - about: RMSSD
    test: two-way ANOVA, age by sex interaction
    p: 0.387
  - about: LF/HF
    test: two-way ANOVA, age by sex interaction
    p: 0.387
  - about: DET
    test: two-way ANOVA, age by sex interaction
    p: 0.188
  - about: LAM
    test: two-way ANOVA, age by sex interaction
    p: 0.097
  criterion: A claim of absence, judged on the paper's test, the interaction term of the two-way ANOVA
    of table2-age-main-effect (type III) at p < 0.05. Reproduced when it is not significant for any
    of the six variables, not reproduced when it is for any. The size of each interaction effect is
    reported.
- id: fig4-det-few-differences
  statement: DET differs little along age groups and between males and females, with few significant
    pairwise differences.
  source: Results, paragraph 2; Figure 4
  quote: Regarding RQA indices, few DET value differences were found along age groups and between males
    and females
  criterion: DET as in fig4-lam-higher-older and the pairwise comparisons as in
    table2-age-main-effect. The comparisons the Figure 4 legend marks are counted, the five older
    groups against 18-29 years in each sex (ten) and male against female in each age group (six),
    at adjusted p < 0.05. The paper does not say how many are few. Set here, reproduced when one to
    four of the 16 (up to a quarter) are significant; partially reproduced when none or five to
    eight are; not reproduced above eight. The significant pairs are listed.
- id: fig4-lam-higher-older
  statement: LAM is larger in the 40-49, 50-59 and 60-69 years groups than in the 18-29 years group, in
    both females and males.
  source: Results, paragraph 2; Figure 4
  quote: Larger values of LAM (Fig. 4 ) are observed in the groups of 40- 49, 50–59, and 60–69 years of
    age compared with the 18–29 years of age group in females and males
  statistics:
  - test: two-way ANOVA, pairwise comparisons against 18-29 years (same sex)
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  criterion: >-
    LAM compared as in the pairwise comparisons of table2-age-main-effect. Reproduced when LAM is
    larger with adjusted p < 0.05 in all six comparisons (three age groups, two sexes); partially
    reproduced when it is in at least three. The 30-39 and 70+ groups are reported and not judged.
    The Discussion (paragraph 5) speaks of a progressive reduction of DET and LAM values, which
    disagrees with this sentence of the Results; the Results are followed.
    DET AND LAM (Methods, Recurrence plot quantification analysis). A recurrence plot of each 5-min
    HRV series, with a fixed amount of neighbours (FAN) and a recurrence density of 0.07; embedding
    delay at the first local minimum of the average mutual information; embedding dimension at the
    first value where false nearest neighbours reach 0. DET is the share of recurrence points that
    form diagonal lines, LAM the share that form vertical lines, a vertical line running along j at
    fixed i in the paper's equation 1.
    SETTINGS THE PAPER DOES NOT STATE, taken from the defaults in the manual of the toolbox it
    links. Minimal diagonal and vertical line length 2, Theiler window 1, data normalised, border
    lines all counted (crqa); 10 bins for the mutual information (mi); dimensions up to 10,
    neighbourhood criterion 15 and unlimited neighbourhood size (fnn). For a series whose false
    neighbours never reach 0, the paper has no rule; the dimension where they are fewest is used
    and the number of such series reported.
    OPEN, with the readings the paper allows. The input series is (a) the RR series beat by beat,
    which is best supported as the resampling at 3 Hz is described for the spectral indices only,
    or (b) the evenly spaced 3 Hz series. The norm that ranks the neighbours is (a) Euclidean or
    (b) maximum; the paper leaves the norm of equation 1 unnamed and the manual does not say which
    its FAN option uses. The readings are run by changing one at a time from (a), (a).
- id: fig4-lam-higher-males
  statement: LAM is larger in males than in females in the age groups from 18 to 69 years, except at
    50-59 years.
  source: Results, paragraph 2; Figure 4
  quote: larger values of LAM are observed in males compared with females from 18–69 years (except for
    the 50–59 years of age group)
  statistics:
  - test: two-way ANOVA, pairwise comparisons of male against female (same age group)
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  criterion: LAM as in fig4-lam-higher-older and the pairwise comparisons as in table2-age-main-effect.
    Reproduced when LAM is larger in males with adjusted p < 0.05 at 18-29, 30-39, 40-49 and 60-69
    years and does not differ significantly at 50-59 years; partially reproduced when it is larger
    and significant in at least two of those four groups. The 70+ group is reported and not judged.
- id: fig5-more-nonlinear-females
  statement: A larger proportion of HRV series is nonlinear in females than in males, with either DET
    or LAM as the discriminating statistic.
  source: Results, paragraph 4; Figure 5A and 5C
  quote: A larger proportion of nonlinear time series was observed in the female group compared to the
    male group after surrogate data testing with DET and LAM as discriminating statistics
  criterion: Each series is classified as nonlinear or linear as in fig5-fewer-nonlinear-older, once
    with DET and once with LAM. Proportions of nonlinear series in females and males, all ages
    together, are compared by Pearson's chi-squared test at p < 0.05 (Methods, Statistical
    analysis). Reproduced when the proportion is higher in females and the test is significant for
    both statistics; partially reproduced when that holds for one of them. The text gives no
    p-value for this comparison, and the only mark the legend explains is the one against 18-29
    years.
- id: fig5-fewer-nonlinear-older
  statement: A smaller proportion of HRV series is nonlinear in each age group from 30 years on than in
    the 18-29 years group, with either DET or LAM as the discriminating statistic.
  source: Results, paragraph 4; Figure 5B and 5D
  quote: a smaller proportion of nonlinear time series was found in groups 30–39, 40–49, 50–59, 60–69,
    and 70+ years of age compared with the 18–29 years of age group with both discriminating
    statistics
  statistics:
  - about: older age groups against 18-29 years (Figure 5 legend)
    test: Pearson's chi-squared test
    p: 0.001
    p_relation: "<"
  - about: series after 30 years of age (Abstract)
    p: 0.01
    p_relation: "<"
  criterion: >-
    Each older group against 18-29 years, sexes together, by Pearson's chi-squared test on the
    counts of nonlinear and linear series (Methods, Statistical analysis; no correction is stated
    for this test). Ten comparisons, five groups by two statistics. Reproduced when the proportion
    is lower with p < 0.001 (Figure 5 legend) in all ten; partially reproduced when it is lower in
    all ten and p < 0.05, the paper's general threshold, in at least six.
    SURROGATE TEST (Methods, Nonlinearity testing; Supplement). For each original series, 99
    surrogates by gradual wavelet reconstruction (GWR) with threshold 0.01. The series is
    decomposed by the maximal overlap discrete wavelet transform; the coefficients of greatest
    energy are pinned; a cubic Hermitian polynomial is fitted through the pinned coefficients and
    end values; the unpinned ones are shuffled, the polynomial is added and IAAFT is applied until
    convergence; the transform is inverted; and steps 2 and 3 of IAAFT are repeated to match the
    spectrum and the values. DET and LAM (as in fig4-lam-higher-older) of the original are placed
    in the distribution of those of its surrogates, the p-value comes from the percentile, and a
    series is nonlinear when p < 0.05.
    OPEN, with the readings the paper allows. (1) Direction of the test. The original's DET or LAM
    is (a) in either tail (two-sided), (b) above the surrogates, or (c) below them. No direction is
    stated; 99 surrogates for a level of 0.01, as the Methods put it, is the count for a one-sided
    test. With 99 surrogates p is the rank of the original among the 100 values divided by 100,
    doubled for (a). (2) Embedding of the surrogates. The delay and dimension are (a) those of the
    original series or (b) estimated anew for each surrogate. (3) The input series and the norm,
    as in fig4-lam-higher-older. The readings are run by changing one at a time from the first of
    each, and under all three directions.
    OPEN, with no reading in the paper. The wavelet filter, the number of decomposition levels and
    the convergence rule of IAAFT are in neither the Methods nor the Supplement, which refer to
    Keylock's papers (references 24 and 28), to the authors' earlier study of 5-min series
    (reference 14) and to Keylock's code, which could not be opened. The choice made is an
    assumption, to be taken from those sources if they can be read, and the outcome rests on it.
    VARIANTS, shown and not judged. The level 0.01, which the Methods also name, in place of 0.05;
    and the earlier PWIAAFT algorithm, which the Figure 2 legend names where the Methods say GWR.
- id: fig6-lower-bmi-nonlinear
  statement: Subjects whose HRV series is nonlinear, by DET or by LAM, have a smaller BMI than those
    whose series is linear.
  source: Results, paragraph 5; Figure 6
  quote: subjects that display a nonlinear behavior in accordance with the HRV nonlinear measures DET
    and LAM have both significantly smaller BMI and lower HR in comparison with those classified with
    linear HRV time series
  statistics:
  - test: Student's t-test
    p: 0.05
    p_relation: "<"
  criterion: Series classified as in fig5-fewer-nonlinear-older, under each reading named there.
    Student's t-test (Methods, Statistical analysis, for two groups) on BMI, nonlinear against
    linear, once by DET and once by LAM. Reproduced when mean BMI is lower in the nonlinear group
    with p < 0.05 for both; partially reproduced for one of the two. Subjects without a BMI are
    left out, as the paper does not mention any.
  depends_on:
  - fig5-fewer-nonlinear-older
- id: fig6-lower-hr-nonlinear
  statement: Subjects whose HRV series is nonlinear, by DET or by LAM, have a lower mean heart rate than
    those whose series is linear.
  source: Results, paragraph 5; Figure 6
  quote: subjects that display a nonlinear behavior in accordance with the HRV nonlinear measures DET
    and LAM have both significantly smaller BMI and lower HR in comparison with those classified with
    linear HRV time series
  statistics:
  - test: Student's t-test
    p: 0.05
    p_relation: "<"
  criterion: Series classified as in fig5-fewer-nonlinear-older, under each reading named there.
    Student's t-test (Methods, Statistical analysis, for two groups) on mean HR of the 5-min
    segment, nonlinear against linear, once by DET and once by LAM. Reproduced when mean HR is lower
    in the nonlinear group with p < 0.05 for both; partially reproduced for one of the two.
  depends_on:
  - fig5-fewer-nonlinear-older
- id: fig7-det-age
  statement: With DET as the discriminating statistic, the probability that an HRV series is nonlinear
    decreases with age.
  source: Results, paragraph 6; Figure 7
  quote: When DET is used as the discriminating statistic, the probability of finding nonlinearity in
    the HRV time series decreases with age, higher BMI, and HR
  statistics:
  - about: odds ratio of age group (Figure 7 legend)
    test: logistic regression
    p: 0.05
    p_relation: "<"
  criterion: >-
    Reproduced when, for DET, the odds ratio of every age group from 30-39 to 70+ against 18-29
    years is below 1 with p < 0.05; partially reproduced when at least one is and none is
    significantly above 1.
    MODEL (Methods, Statistical analysis). Logistic regression of the class of each series
    (nonlinear or linear, as in fig5-fewer-nonlinear-older, under each reading named there) on age
    group, sex, BMI and mean HR, giving odds ratios with 95% confidence intervals, significance at
    p < 0.05.
    OPEN. How the variables enter is not fully stated. (a) All four in one model, with age group as
    a categorical variable against 18-29 years, is best supported, as the Methods describe one
    regression, the Discussion calls the four independent factors, and the Results single out the
    40-49 years group. (b) A separate regression for each variable. Both are run. Age group as an
    ordered number is shown as a variant. BMI is per kg/m2 and HR per beat per minute ("OR per
    unit" in the Results). Subjects without a BMI are left out.
    The odds ratios are printed only in Figure 7 and were not read, so no value is expected here.
  depends_on:
  - fig5-fewer-nonlinear-older
- id: fig7-det-bmi-hr
  statement: With DET as the discriminating statistic, the probability that an HRV series is nonlinear
    decreases with higher BMI and with higher HR.
  source: Results, paragraph 6; Figure 7
  quote: When DET is used as the discriminating statistic, the probability of finding nonlinearity in
    the HRV time series decreases with age, higher BMI, and HR
  statistics:
  - about: odds ratios of BMI and of HR (Figure 7 legend)
    test: logistic regression
    p: 0.05
    p_relation: "<"
  criterion: The logistic regression of fig7-det-age, under the readings named there. Reproduced when
    the odds ratios of BMI and of HR for DET are both below 1 with p < 0.05; partially reproduced
    when one of them is.
  depends_on:
  - fig5-fewer-nonlinear-older
- id: fig7-female-sex
  statement: Female sex increases the probability that an HRV series is classified as nonlinear, with
    DET and similarly with LAM.
  source: Results, paragraph 6; Figure 7
  quote: Female sex increases the probability of classifying HRV time series as nonlinear. Similar
    results are found with LAM
  statistics:
  - about: odds ratio of female sex (Figure 7 legend)
    test: logistic regression
    p: 0.05
    p_relation: "<"
  criterion: The logistic regression of fig7-det-age, under the readings named there, once for DET and
    once for LAM. Reproduced when the odds ratio of female against male sex is above 1 with
    p < 0.05 for both; partially reproduced for one of the two.
  depends_on:
  - fig5-fewer-nonlinear-older
- id: fig7-lam-age
  statement: With LAM as the discriminating statistic, the probability that an HRV series is nonlinear
    also decreases with age, though the 40-49 years group shows no significant association.
  source: Results, paragraph 6; Figure 7
  quote: Similar results are found with LAM. However, for the 40–49 years of age group, BMI and HR do
    not show a statistically significant association to the presence of nonlinearity according to the
    OR
  statistics:
  - about: odds ratios of the age groups other than 40-49 years (Figure 7 legend)
    test: logistic regression
    p: 0.05
    p_relation: "<"
  criterion: The logistic regression of fig7-det-age, for LAM, under the readings named there.
    Reproduced when the odds ratios of the 30-39, 50-59, 60-69 and 70+ groups against 18-29 years
    are all below 1 with p < 0.05 and that of 40-49 years is not significant; partially reproduced
    when at least one of those four is significantly below 1 and none is significantly above 1. The
    sentence on the 40-49 group can be read in two ways, set out in fig7-lam-bmi-hr. Under its
    second reading the 40-49 odds ratio is not said to lack significance, and the claim is then
    reproduced on the other four groups alone.
  depends_on:
  - fig5-fewer-nonlinear-older
- id: fig7-lam-bmi-hr
  statement: With LAM as the discriminating statistic, BMI and HR show no statistically significant
    association with nonlinearity in the logistic regression.
  source: Results, paragraph 6; Figure 7
  quote: However, for the 40–49 years of age group, BMI and HR do not show a statistically significant
    association to the presence of nonlinearity according to the OR
  statistics:
  - about: odds ratios of BMI and of HR, LAM
    test: logistic regression
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test, the logistic regression of fig7-det-age in
    its reading (a), for LAM. Reproduced when neither the odds ratio of BMI nor that of HR has
    p < 0.05, not reproduced when either does; both are reported with their intervals. The sentence
    can be read as (1) the 40-49 years group, BMI and HR are three terms of the LAM model without a
    significant odds ratio, or (2) within the 40-49 years group, BMI and HR have none. Reading (1)
    is judged, as Figure 7 is described as one set of effects (age group, female sex, BMI and HR)
    and no regression within an age group is described. Reading (2), a regression on sex, BMI and
    HR in the 40-49 years group, is shown as a variant. The Abstract and Discussion state the
    association with BMI and HR without this exception.
  depends_on:
  - fig5-fewer-nonlinear-older
EOF
python tools/claims_check.py claims/calderon-juarez-2023.yaml paper/10.1038-s41598-023-40385-1.txt
grep -niE '—|\brather\b' claims/calderon-juarez-2023.yaml; git status --short | head
python3 -c "
import yaml;d=yaml.safe_load(open('claims/calderon-juarez-2023.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/calderon-juarez-2023.yaml`. The quote and schema checker reports 0 problems, and nothing is committed.

**Text read**
- I read the version of record as served by PubMed Central (PMC10425345), with its Methods and tables.
- I also read the supplement (MOESM1), which gives only the IAAFT and GWR surrogate algorithm steps.
- The paper links two third-party tools and no analysis code of its own:
  - **Keylock's surrogate code:** not read, because the page asked for a Google sign-in.
  - **CRP Toolbox:** the code needs registration, so I read only its public manual pages (`crqa`, `crp`, `mi`, `fnn`).
- I read the dataset's title and description only, not its data. The target listing I searched for the dataset's record also showed me the names, sizes and checksums of its first two files; I used nothing from them.

**Claims:** 21 in total.

| Field | Claims |
|---|---|
| Quote | 20 |
| Inferred (Table 1 BMI) | 1 |
| Statistics | 16 |
| Criterion | 21 |
| Expected values (Table 1) | 2 |

`fig2-surrogate-similarity` rests on one example judged by eye, so its criterion says to record it as `methods_underspecified`.

**Open details with readings named**
- **Surrogate test direction:** two-sided, above the surrogates, or below them. The paper's p < 0.05 is judged; the α of 0.01 it also names is a variant.
- **Surrogate embedding:** the original's delay and dimension, or re-estimated for each surrogate.
- **Recurrence input:** beat-by-beat RR series (best supported), or the 3 Hz resampled series.
- **Neighbour norm:** Euclidean or maximum.
- **Bonferroni family:** within each simple effect (15 for age, 1 for sex), or over all comparisons (30 and 6).
- **Logistic regression:** one joint model (best supported), or one per variable.
- **LAM sentence on "40–49 years, BMI and HR":** three non-significant terms (judged), or BMI and HR within that age group (variant).

**Open details with no reading in the paper**
- The wavelet filter, number of levels and IAAFT convergence rule are not given. All nine claims on Figures 5 to 7 rest on whatever is chosen.
- The R-wave detector, noise rule and beat-correction settings are not given.
- I filled these with named standard choices or defaults:
  - recurrence line lengths, Theiler window, mutual-information bins and false-neighbour settings
  - type of sums of squares and resampling interpolation
  - the rule when false neighbours never reach 0

The bounds for "few" and "partially reproduced" are mine, and the file says so.

**Missing from the paper as supplied**
- There is no PDF or figure image. The group means, significance marks, nonlinear percentages and odds ratios in Figures 3 to 7 could not be read, so those claims have no expected values. Supplying Figures 3 to 7 would fix this.
- The paper does not list the 71 excluded recordings.

**Inconsistencies in the paper**
- The Discussion says LAM values fall with age, while the Results say they rise. The file follows the Results.
- The Figure 2 legend names PWIAAFT where the Methods use GWR. The file follows the Methods and keeps PWIAAFT as a variant.

## End of run

16 turns, 3 minutes, $1.30 at API prices, result: success.
