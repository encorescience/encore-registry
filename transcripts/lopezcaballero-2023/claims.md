# lopezcaballero-2023 · claims · run 53181362257

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rIl -i "ds004837\|lopezcaballero" . --exclude-dir=.git --exclude-dir=paper | head
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n "^#" docs/protocol.md; wc docs/protocol.md; wc claims/fouke-2025.yaml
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

Result: not kept, because it reads the paper's text.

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
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1111-ejn.16107.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls registry papers 2>/dev/null | grep -i "4837\|lopez"; grep -n -A12 "ds004837" -r --include=*.yaml --include=*.json --include=*.md . | cut -c1-600 | head -40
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
[... 374 more lines not kept]
```

**Agent**

The text is complete except for the supplement files (Figure S1, Tables S1 to S4). I'll check how earlier files handle a missing supplement and the current header convention.

**Agent calls Bash**

```bash
cat papers/datasets/lopezcaballero-2023.yaml; sed -n 1,20p papers/match/openneuro-ds004837.yaml; for f in $(ls -t claims/*.yaml | head -400); do head -60 $f | grep -l -i "supplement.*\(not\|missing\|absent\)" - >/dev/null && echo $f; done | head -12; grep -c . /dev/null; grep -L "^dataset:" claims/*.yaml | wc -l; grep -l "MEG\|mismatch" claims/*.yaml | head -20; grep -h -i "^#.*supplement.*not " claims/*.yaml | head -30
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1111/ejn.16107
title: Is source‐resolved magnetoencephalographic mismatch negativity a viable biomarker for early psychosis?
datasets:
- archive: openneuro
  id: ds004837
  relation: primary
# Whether each paper OpenNeuro:ds004837 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004837
date: '2027-01-01'
papers:
- doi: 10.1111/ejn.16107
  relation: metadata
  checks:
    text: true
    title_in_text: true
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,190p claims/cavanagh-2019.yaml; grep -l "NOT READ: the supplement\|which is cited but not supplied" claims/*.yaml
```

```
# Claims for Cavanagh, Bismark, Frank & Allen (2019), Computational Psychiatry,
# doi:10.1162/cpsy_a_00024, "Multiple Dissociations Between Comorbid Depression and Anxiety on
# Reward and Punishment Processing: Evidence From Computationally Informed EEG".
# Data in OPENNEURO:ds003474.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md. The dataset's files were not opened; its
# title and README on the archive were read.
#
# Text read: the version of record as served by PubMed Central (PMC6515849, JATS flattened), with
# its Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was
# available, so values printed only inside the scatterplots (such as the rho of non-significant
# panels) are not given here.
#
# Code read: the scripts of PRED+CT accession d006, which the paper names (predictsite.com, link
# https://bit.ly/2F11Zwv to a shared folder, no version or commit; files dated 2018-03-20, and
# STEP3_FIGURES.m 2018-09-06). Read in "Scripts from Manuscript": STEP1_PREPROC.m (events, epochs),
# APPLE_Dep.m and min_z_JFC.m (artifacts), STEP2_PROCESS.m (time-frequency, ERP, PE coupling),
# STEP3_FIGURES.m (all tests), STEP3b_MEGA_PWR_CORR.m, Run_Thresh.m, mengz_JFC.m, the "RL Models"
# folder, and the task scripts with Triggers.docx (stimulus codes). Not opened: the Data folder and
# the spreadsheets Data_4_Import.xlsx and Bad_ICAs.xlsx and the sLORETA text files, which hold
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'EOF'
HEAD = '''# Claims for Lopez-Caballero et al. (2023), European Journal of Neuroscience,
# doi:10.1111/ejn.16107, "Is source-resolved magnetoencephalographic mismatch negativity a viable
# biomarker for early psychosis?". Data in OPENNEURO:ds004837.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md. The dataset's data and files were not
# opened.
#
# Text read: the full text as served by PubMed Central (PMC10837325, JATS flattened), with its
# Method, Tables 1 to 4 and figure legends. No PDF or figure image was supplied, so values shown
# only in the plots are not given here.
# NOT READ: the supplement (Figure S1 and Tables S1 to S4), which is cited but not supplied. Figure
# S1 shows the A1 values of Figure 4b before the log transform. Tables S1 to S4 hold the grey
# matter volumes and their tests. Only the two volume claims rest on it (volumes-no-difference-fesz
# and volumes-no-difference-fep). The main text states their result, test threshold and correction,
# but not the test's name or the means.
# Code: the paper links none, so none was read. The analyses used MaxFilter, EEGLAB, Brainstorm,
# DUNEuro, FreeSurfer, the HCP pipelines and SPSS 26. Of these only the versions of SPSS is given.
#
# Data the paper used: 32 healthy controls (C) and 35 first-episode psychosis patients (FEP), of
# whom 27 have a schizophrenia spectrum diagnosis (FEsz: schizophrenia 17, schizoaffective 1,
# schizophreniform 3, psychotic disorder NOS 6) and 8 an affective one (FEAff: bipolar 5, major
# depression 3). The main analyses use 26 FEsz and 26 C, after leaving out one FEsz and six C for
# matching. One passive oddball recording each, 1600 tones at 330 ms onset asynchrony: 1280
# standards (1 kHz, 50 ms), 160 pitch deviants (1.2 kHz, 50 ms) and 160 duration deviants (1 kHz,
# 100 ms). MEG with 306 channels (102 magnetometers, 204 planar gradiometers) at 1000 Hz. MRI: T1w,
# T2w and 10 min of resting BOLD. Clinical data: PANSS, WASI Vocabulary and Matrix Reasoning, MCCB,
# global functioning (role, social), SES, parental SES, chlorpromazine-equivalent dose, and days
# from psychosis onset and from medication to scan.
#
# SHARED METHODS, referred to by the criteria.
#
# [MMN source values] From Method, "MEG acquisition and processing" and "MEG source localization":
# temporal SSS and movement correction in MaxFilter; high-pass 0.5 Hz (12 dB/oct); bad sensors and
# segments removed by eye; one AMICA component removed for each of blinks, horizontal eye movements
# and ECG; low-pass 20 Hz (24 dB/oct); epochs of -50 to 300 ms, baseline corrected; epochs beyond
# +-2.5 pT dropped; averages for standard, pitch deviant and duration deviant; MMN is deviant
# average minus standard average. Sources on the individual cortex, 15,000 vertices per hemisphere;
# overlapping spheres; noise covariance from -50 to 0 ms of all trials; minimum norm with loose
# orientation 0.4 and depth weighting; dSPM normalisation. The dSPM values of the vertices of an
# HCP-MMP parcel (A1, MBelt, LBelt, PBelt) are averaged, then averaged over 70 to 170 ms for pitch
# MMN (pMMN) and 110 to 210 ms for duration MMN (dMMN). A log10 transform is applied to the source
# values before the group tests (Results, MEG sources data, paragraph 2; legends of Figures 4, 5).
#
# [Group tests] From Method, "Statistical analysis": for pMMN and dMMN separately, a repeated
# measures ANOVA with hemisphere within and group between subjects (the group effect has 1 and n - 2
# degrees of freedom), and independent-samples t tests per hemisphere. The t tests are taken as
# two-sided with pooled variance: the printed degrees of freedom are n - 2 and the printed p values
# are two-sided. Significance is p < 0.05. Cohen's d has no formula in the paper; the printed values
# equal t x sqrt(1/n1 + 1/n2), the mean difference over the pooled standard deviation.
#
# [Open details] Details that neither the paper nor any linked code fixes and that could change a
# result, with the readings its text allows. Each is run, and a choice among them is an assumption.
#   O1 Sensors entering the inverse. (a) all 306 channels, as acquired ("one per sensor"); (b) the
#      102 magnetometers, the sensors of Figure 2 and of the 2.5 pT limit, which is a magnetometer
#      unit.
#   O2 Where the subtraction is made. (a) at the sensors, then the inverse of the difference
#      ("pMMN and dMMN were obtained by subtracting the standard average from each of the deviant
#      averages", stated before the source step); (b) in source space, as the inverse was applied to
#      "the standard, pitch deviant and duration deviant averages". The two agree for signed
#      currents and differ when the orientations of a vertex are combined into a magnitude.
#   O3 Value of a vertex under the loose constraint. (a) the magnitude (norm) over the three
#      orientations; (b) the signed component normal to the cortex. The paper names neither. A log10
#      needs positive values, which favours (a) with O2 (a).
#   O4 Order of the log10. (a) on each participant's window mean (Figure 4b is called a
#      "transformation of original dSPM values" of mean amplitudes); (b) on the source values before
#      averaging over the window.
#   O5 Values at or below zero, which have no log10. The paper mentions none and no offset, and its
#      degrees of freedom show that no participant was dropped from the A1 tests. If a combination
#      of O1 to O4 gives such values, that combination cannot be the paper's as printed; show the
#      untransformed test in its place and say so.
#   O6 Members of the 26 and 26. The paper does not list who was left out. (a) the subsample as the
#      dataset's own documentation marks it; (b) if it is not marked, subsets of 26 and 26 whose age,
#      gender, parental SES, WASI and MCCB values give the means of Table 2 (below); (c) if neither
#      can be had, all FEsz and all C. Reading (c) is not the paper's sample.
#   Regularisation, depth-weighting parameters, dSPM scaling by the number of averages, and the
#   Brainstorm version are also not given. Use the software's defaults, say so, and name this as an
#   assumption. Scaling changes the sizes in Table 3 more than it changes a test on log10 values.
#   Bad segments, bad sensors and AMICA components were chosen by eye with no rule given.
#   The individual HCP-MMP parcels were made with T1w, T2w and resting BOLD images. For one patient
#   with only a T1w image the paper used the Brainstorm-DUNEuro MRI parcellation routine, so this is
#   the paper's own fallback where the other images are missing.
#
# Table 2, to identify the samples (mean and SD; FEP, C of the full sample; then FEsz, C of the
# matched one): age 22.7 (3.7), 24.4 (4.9); 22.7 (3.8), 24.7 (5.0). Men/women 26/9, 18/14; 20/6,
# 15/11. Parental SES 42.5 (14.4), 47.1 (9.7); 40.4 (13.2), 44.8 (8.7). WASI Vocabulary 49.6 (7.8),
# 51.8 (5.1); 49.0 (8.4), 51.1 (5.1). WASI Reasoning 51.7 (8.9), 59.0 (5.6); 51.6 (9.2), 58.8 (6.2).
# MCCB 33.2 (13.9), 51.9 (8.0); 32.1 (15.4), 51.1 (8.0).
#
# Inconsistencies inside the paper:
#   - The dMMN t tests per hemisphere for 26 and 26 are printed with 56 degrees of freedom, in the
#     abstract and the Results. That does not fit 52 participants. The printed d values (0.61, 0.28)
#     follow from t with 26 and 26, so 50 is taken and 56 is read as a misprint.
#   - The Discussion gives pMMN effect sizes of .03 and .04 where the Results give .33 and .43. The
#     Results are followed. The Discussion's estimate of about 200 individuals per group rests on
#     those effect sizes and is not made a claim.
#   - Table 3 prints the same right PBelt values for dMMN as for pMMN in both groups (0.28 +- 0.17
#     and 0.32 +- 0.17), which looks like a copying error.
#   - The text says duration of illness is the only clinical measure correlated with A1 dMMN. Table 4
#     also has PANSS total with right A1 in FEsz (rho = .419, p = .033).
#
# Tolerances are 10% of the reported value unless a criterion gives another reason.
'''
out=[HEAD.replace("only the versions of SPSS is given","only the version of SPSS is given")]
import textwrap
def wrap(key,val,ind):
    pad=' '*ind
    return f"{pad}{key}: >-\n"+textwrap.fill(' '.join(val.split()),98-ind,initial_indent=pad+'  ',subsequent_indent=pad+'  ',break_long_words=False,break_on_hyphens=False)+"\n"
def claim(id,statement,source,quote=None,inferred=None,stats=(),exp=(),crit=None,dep=()):
    s=f"- id: {id}\n"+wrap('statement',statement,2)+wrap('source',source,2)
    if quote: s+=wrap('quote',quote,2)
    if inferred: s+=wrap('inferred',inferred,2)
    if stats:
        s+="  statistics:\n"
        for d in stats:
            first=True
            for k,v in d.items():
                s+=("  - " if first else "    ")+f"{k}: "+(f'"{v}"' if k=='p_relation' else str(v))+"\n"; first=False
    if exp:
        s+="  expected:\n"
        for q,v,t,*u in exp:
            s+=f"  - quantity: {q}\n    value: {v}\n    tolerance: {t}\n"+(f"    unit: {u[0]}\n" if u else "")
    if crit: s+=wrap('criterion',crit,2)
    if dep: s+="  depends_on:\n"+''.join(f"  - {d}\n" for d in dep)
    out.append(s)
def st(about,test,stat,p,rel=None,corr=None,n=None):
    d={}
    if about: d['about']=about
    d['test']=test
    if stat: d['statistic']=stat
    d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if n: d['n']=n
    return d
M="26 FEsz and 26 C"; F="35 FEP and 32 C"
A="repeated measures ANOVA, group effect"; T="independent-samples t test"
OPEN="[MMN source values] and [Group tests] in the opening comment, with the readings O1 to O6."
OPENF="[MMN source values] and [Group tests] in the opening comment, with the readings O1 to O5."
src="Results, MEG sources data, paragraph "
out.append("schema_version: 2\npaper: doi:10.1111/ejn.16107\nclaims:\n")

claim("table2-groups-matched","Patients and controls do not differ in age, gender, parental socioeconomic status or premorbid IQ (WASI Vocabulary), in the full sample and in the matched subsample.",
"Method, Participants, paragraph 3; Table 2",
"Groups were matched for age, gender, parental socioeconomic status ... and premorbid IQ as measured with the vocabulary subtest of the Wechsler Abbreviated Scale of Intelligence (WASI)",
stats=[st("age, FEP against C",T,"t(65) = 1.57",.12,n=F),st("gender, FEP against C","Pearson chi-square","X2 = 2.41",.12,n=F),st("parental SES, FEP against C",T,"t(65) = 1.54",.12,n=F),st("WASI Vocabulary, FEP against C",T,"t(65) = 1.35",.18,n=F),
st("age, FEsz against C",T,"t(50) = 1.59",.11,n=M),st("gender, FEsz against C","Pearson chi-square","X2 = 2.18",.13,n=M),st("parental SES, FEsz against C",T,"t(50) = 1.39",.16,n=M),st("WASI Vocabulary, FEsz against C",T,"t(50) = 1.07",.29,n=M)],
crit="A claim of absence, judged on the tests of Table 2 (legend) at p < 0.05, the level the table highlights: independent-samples Student's t tests for age, parental SES and WASI Vocabulary, and a Pearson chi-square for gender, without continuity correction (the printed 2.18 follows from 20/6 and 15/11 only without it). Reproduced when none of the eight is significant, not reproduced when any is. Group means are shown beside those of Table 2. For the matched sample the members are open (O6); a subset chosen by reading (b) is matched by construction and cannot test this claim, so then only the full sample is judged.")
claim("table2-patients-lower-ses-cognition","Patients have lower socioeconomic status, WASI Matrix Reasoning scores and overall cognitive ability (MCCB) than controls.",
"Method, Participants, paragraph 4; Table 2",
"FEP individuals had significantly lower SES, WASI Matrix Reasoning subtest t-scores and current cognitive ability as assessed with the MATRICS Consensus Cognitive Battery",
stats=[st("SES, FEP against C",T,"t(65) = 5.54",.001,"<",n=F),st("WASI Reasoning, FEP against C",T,"t(65) = 4.00",.001,"<",n=F),st("MCCB, FEP against C",T,"t(65) = 6.78",.001,"<",n=F),st("SES, FEsz against C",T,"t(50) = 4.36",.001,"<",n=M),st("WASI Reasoning, FEsz against C",T,"t(50) = 3.29",.002,n=M),st("MCCB, FEsz against C",T,"t(50) = 5.60",.001,"<",n=M)],
crit="Independent-samples Student's t tests (Table 2, legend) on SES, WASI Reasoning t score and MCCB composite t score, FEP against C. Reproduced when all three are lower in FEP at p < 0.05, partially reproduced when one or two are. The quoted sentence is about FEP; the same tests on FEsz against C (members open, O6) are shown beside it.")
claim("cpz-no-correlation","The chlorpromazine-equivalent dose does not correlate with any neuroimaging measure in any condition.",
"Method, Participants, paragraph 4",
"chlorpromazine-equivalent dose (CPZmed) did not correlate with any neuroimaging measure in any condition (p values > .4)",
stats=[st(None,"Spearman correlation",None,.4,">",n="medicated patients (33 FEP or 24 FEsz in Table 4)")],
crit="A claim of absence. Spearman correlations (Method, Statistical analysis; Table 4) of the dose with A1 source values, in medicated patients (note a of Table 4). Reproduced when none has p < 0.05, not reproduced when any has; whether all exceed 0.4 is reported. "+OPEN+" The paper does not list the neuroimaging measures. At the least they are the log10 dMMN values of left and right A1 in FEP and FEsz, which Table 4 prints and on which the claim is judged. The wider reading (pMMN, the other three parcels and grey matter volumes) is shown as a variant.")
claim("fig2-mmn-in-both-groups","Both controls and FEsz patients show sizable MMN fields to pitch and to duration deviants, with low activity before the stimulus.",
"Results, MEG sensor data, paragraph 1; Figure 2",
"Sizable MMN to pitch and duration deviants were observed in both groups.",
crit="Sensor-level pMMN and dMMN ([MMN source values], up to the subtraction), averaged over the participants of each group for the 102 magnetometers (Figure 2, legend). The paper gives no measure or test of sizable. As a standard summary of a butterfly plot, take the root mean square over the 102 magnetometers of the group average. Reproduced when, in both groups and for both deviants, its mean over the MMN window of the Method (70 to 170 ms, 110 to 210 ms) exceeds its maximum in the baseline (-50 to 0 ms); partially reproduced when that holds for two or three of the four averages. This measure is an assumption. Members of the groups are open (O6).")
claim("fig2-mmn-peak-latencies","pMMN peaks at about 110 ms and dMMN at about 160 ms after sound onset, the 50 ms shift expected from the later onset of duration deviance.",
"Results, MEG sensor data, paragraph 1; Figure 2",
"pMMN and dMMN peaking at approximately 110 and 160 ms, respectively, as in previous reports using the same experimental paradigm",
exp=[("peak latency of pMMN, grand average",110,11,"ms"),("peak latency of dMMN, grand average",160,16,"ms")],
crit="From the grand-average butterfly plot over the 102 magnetometers (Method, Statistical analysis; Figure 2), 0 to 300 ms. The paper does not say how the peak is read. The readings are (a) the maximum of the root mean square over the magnetometers, and (b) the largest absolute value of any magnetometer. The average can be (i) over all participants of both groups or (ii) per group, as Figure 2 is drawn, where both groups must fit. Reproduced when both latencies are within tolerance under one reading. Partially reproduced when dMMN peaks later than pMMN but a latency is out of tolerance under every reading. Members are open (O6).")
claim("fig3-sources-in-auditory-cortex","pMMN and dMMN sources lie mainly in bilateral auditory cortex in both groups, strongest in its core, belt and parabelt areas (A1, MBelt, LBelt, PBelt).",
src+"1; Figure 3",
"MMN sources were primarily located in bilateral auditory cortex (Figure 3) in both groups, with the strongest source activity observed in its sensory subdivisions (core, belt and parabelt areas, delineated as A1, MBelt, LBelt and PBelt HCP-MMP parcels in Figure 3).",
crit="Group-averaged dSPM maps on the MNI-ICBM152 surface with 10 mm smoothing (Method, MEG source localization, paragraph 2), averaged over 70 to 170 ms for pMMN and 110 to 210 ms for dMMN (Figure 3, legend), for each group and hemisphere, eight maps in all. "+OPEN+" The paper names no test. The readings of strongest are (a) the vertex with the largest value lies in one of the four parcels; (b) the HCP-MMP parcel with the largest mean value is one of the four. Reproduced when this holds in all eight maps, partially reproduced when it holds in at least four, not reproduced below that.")
claim("sources-same-location","The location of the MMN sources does not differ between the groups or between pitch and duration deviants.",
"Discussion, paragraph 1; Figure 3",
"MEG sources of pMMN and dMMN were localized primarily in the auditory cortex core (A1), and in lateral belt and parabelt areas, with no differences in location between groups or conditions.",
crit="The paper reports no test of location, so this rests on the maps of fig3-sources-in-auditory-cortex. Using the same maps and the same two readings of strongest, reproduced when, within each hemisphere, the location found (vertex or parcel) lies within the four auditory parcels for both groups and both deviants; not reproduced when a group or deviant has it elsewhere. The distances between the peak vertices are reported. The measure is an assumption.",
dep=["fig3-sources-in-auditory-cortex"])
claim("no-frontal-sources","No MMN generator is seen in the inferior frontal gyri.",
"Discussion, paragraph 2; Figure 3",
"Some reports also indicate frontal generators ... specifically in the inferior frontal gyri (IFG) ... which we did not observe.",
crit="The paper states this from the maps of Figure 3 and gives no threshold, test or list of inferior frontal parcels. Using the maps of fig3-sources-in-auditory-cortex, reproduced when, in all eight maps, the mean dSPM value of the inferior frontal parcels is below that of each of the four auditory parcels; not reproduced when it is as high as one of them in any map. The readings of the gyrus are (a) HCP-MMP areas 44 and 45; (b) those with the neighbouring inferior frontal areas 47l, p47r, IFSa, IFSp, IFJa and IFJp. The comparison is an assumption.")
claim("a1-largest-source-activity","Among the four auditory parcels, A1 has the largest MMN source activity.",
src+"2; Table 3",
"we focused on A1 as the parcel with the largest source activity values in our solution",
crit="Mean dSPM per parcel in the matched sample (Table 3). "+OPEN+" The paper does not say over what the parcels are ranked. Table 3 itself has A1 first only on the average over both deviants, both hemispheres and both groups (0.37, against 0.35 for LBelt); in the right hemisphere LBelt equals or exceeds A1. So the claim is judged on that overall average. Reproduced when A1 has the largest of the four, not reproduced otherwise. The ranking per hemisphere, deviant and group is shown.")

tab={"A1":[".28 .20 .30 .15 .32 .16 .47 .32",".27 .15 .46 .33 .33 .19 .51 .32"],
"MBelt":[".20 .10 .22 .10 .26 .16 .29 .18",".28 .18 .38 .222 .32 .16 .44 .18"],
"LBelt":[".26 .16 .28 .13 .27 .12 .41 .26",".28 .18 .47 .34 .34 .20 .51 .31"],
"PBelt":[".28 .18 .30 .14 .28 .18 .43 .26",".28 .17 .28 .17 .32 .17 .32 .17"]}
def cells(p):
    r=[]
    for h,row in zip(("left","right"),tab[p]):
        v=row.split()
        for i,(g,c) in enumerate((("FEsz","pMMN"),("FEsz","dMMN"),("C","pMMN"),("C","dMMN"))):
            if p=="PBelt" and h=="right" and c=="dMMN": continue
            r.append((f"mean {c} in {h} {p}, {g}",float(v[2*i]),round(float(v[2*i+1])/26**.5,3),"dSPM"))
    return r
tcrit=" Means over the 26 participants of each group. "+OPEN+" The tolerance is the standard error of the mean from the table's own standard deviation (SD / sqrt(26)), as the SD describes the spread between participants and not the uncertainty of the mean. The readings of the values are (a) original dSPM, as the table's legend says (averaged dSPM source values); (b) log10 dSPM, the scale of the analyses. "
claim("table3-a1-means","Mean MMN source activity in A1 is 0.27 to 0.33 for pMMN in both groups; for dMMN it is 0.30 (left) and 0.46 (right) in FEsz against 0.47 and 0.51 in controls.",
"Table 3, rows Left A1 and Right A1","",inferred="Numbers from Table 3; no sentence states them.",exp=cells("A1"),
crit="Table 3, legend."+tcrit+"Reproduced when all eight means are within tolerance under one reading, partially reproduced when at least four are.")
claim("table3-belt-means","Mean MMN source activity in the belt and parabelt parcels ranges from 0.20 to 0.51, and is lower in FEsz than in controls or equal to it in each parcel, hemisphere and deviant.",
"Table 3, rows MBelt, LBelt and PBelt","",inferred="Numbers from Table 3, and their order read from it; no sentence states them.",exp=cells("MBelt")+cells("LBelt")+cells("PBelt"),
crit="Table 3, legend."+tcrit+"The right PBelt dMMN values (0.28 and 0.32) repeat the pMMN ones and look like a copying error, so they are left out of the expected values and only reported. Reproduced when all 22 means are within tolerance under one reading, partially reproduced when at least 11 are.")

claim("a1-pmmn-group-trend","pMMN source activity in A1 does not differ significantly between FEsz and controls over both hemispheres, though the reduction approaches significance.",
src+"3",
"In pMMN, groups did not differ in A1 source activity when including both hemispheres in the model, although differences approached statistical significance (F(1,50) = 3.31; p = .07; ηp2 = .06).",
stats=[st(None,A,"F(1,50) = 3.31",.07,n=M)],
crit="A claim of absence, judged on the group effect of the paper's ANOVA on log10 pMMN values of A1. "+OPEN+" Reproduced when p >= 0.05, not reproduced when p < 0.05. The direction, F, p and partial eta squared (paper 0.06) are reported, as is whether p is below 0.1, since the paper speaks of a trend without defining it.")
claim("fig4b-a1-pmmn-per-hemisphere","pMMN values in A1 do not differ between FEsz and controls in the left or the right hemisphere.",
src+"3; Figure 4b",
"Neither left (t(50) = 1.20; p = .23; d = .33), nor right (t(50) = 1.57; p = .12; d = .43) A1 pMMN values differed between groups.",
stats=[st("left A1",T,"t(50) = 1.20",.23,n=M),st("right A1",T,"t(50) = 1.57",.12,n=M)],
crit="A claim of absence, judged on the two t tests on log10 pMMN values. "+OPEN+" Reproduced when neither has p < 0.05, not reproduced when either has. Cohen's d is reported beside the paper's 0.33 (left) and 0.43 (right).")
claim("a1-dmmn-reduced","dMMN source activity in A1 is reduced in FEsz relative to controls over both hemispheres.",
src+"4",
"In dMMN, A1 activity was reduced in FEsz (F(1,50) = 4.11; p = .04; ηp2 = .07), independent of hemisphere",
stats=[st(None,A,"F(1,50) = 4.11",.04,n=M)],
crit="Group effect of the paper's ANOVA on log10 dMMN values of A1. "+OPEN+" Reproduced when p < 0.05 with the lower mean in FEsz; not reproduced otherwise. F and partial eta squared (paper 0.07) are reported.")
claim("a1-dmmn-no-interaction","The dMMN reduction in A1 does not depend on hemisphere (no hemisphere by group interaction).",
src+"4",
"independent of hemisphere (hemisphere by group interaction: F(1,50) = .82; p = .36; ηp2 = .01)",
stats=[st(None,"repeated measures ANOVA, hemisphere by group interaction","F(1,50) = .82",.36,n=M)],
crit="A claim of absence, judged on the interaction of the ANOVA of a1-dmmn-reduced. "+OPEN+" Reproduced when p >= 0.05, not reproduced when p < 0.05. F and partial eta squared (paper 0.01) are reported.")
claim("fig4b-a1-dmmn-left-reduced","dMMN in left A1 is reduced in FEsz relative to controls, with a moderate effect size (d = 0.61).",
src+"4; Figure 4b",
"left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1 activity was reduced in the FEsz group",
stats=[st(None,T,"t(56) = 2.23",.03,n=M)],exp=[("Cohen's d, left A1 dMMN, C minus FEsz",.61,.061)],
crit="t test on log10 dMMN values of left A1. "+OPEN+" The printed 56 degrees of freedom are read as 50 (opening comment). Reproduced when FEsz is lower at p < 0.05 and d is within tolerance; partially reproduced when FEsz is lower at p < 0.05 and d is not; not reproduced otherwise.")
claim("fig4b-a1-dmmn-right-not-reduced","dMMN in right A1 does not differ between FEsz and controls.",
src+"4; Figure 4b",
"left (t(56) = 2.23; p = .03; d = .61) but not right (t(56) = 1.02; p = .31; d = .28) A1 activity was reduced in the FEsz group",
stats=[st(None,T,"t(56) = 1.02",.31,n=M)],
crit="A claim of absence, judged on the t test on log10 dMMN values of right A1. "+OPEN+" The printed 56 degrees of freedom are read as 50 (opening comment). Reproduced when p >= 0.05, not reproduced when p < 0.05. Cohen's d is reported beside the paper's 0.28.")
bq="Significant MMN reductions in FEsz were not observed in any of the other auditory cortex parcels where source activity was identified"
bc=" The log10 transform is described for source data from all conditions and groups, in a passage about A1; it is taken to cover the other parcels, and the test on untransformed values is shown as a variant. Reproduced when none of the three has p < 0.05, not reproduced when any has. F and partial eta squared are reported."
claim("belt-pmmn-no-difference","pMMN source activity in MBelt, LBelt and PBelt does not differ between FEsz and controls.",src+"5",
bq+", neither for pMMN (MBelt: F(1,50) = 2.31; p = .13; ηp2 = .04; LBelt: F(1,50) = 2.44; p = .12; ηp2 = .04; PBelt: F(1,50) = 2.45; p = .12; ηp2 = .04)",
stats=[st("MBelt",A,"F(1,50) = 2.31",.13,n=M),st("LBelt",A,"F(1,50) = 2.44",.12,n=M),st("PBelt",A,"F(1,50) = 2.45",.12,n=M)],
crit="A claim of absence, judged on the group effect of the paper's ANOVA on pMMN values, one per parcel. "+OPEN+bc)
claim("belt-dmmn-no-difference","dMMN source activity in MBelt, LBelt and PBelt does not differ significantly between FEsz and controls, though the reductions approach significance.",src+"5",
bq+" ... nor for dMMN (MBelt: F(1,50) = 3.39; p = .07; ηp2 = .06; LBelt: F(1,50) = 3.43; p = .07; ηp2 = .06; PBelt: F(1,50) = 3.48; p = .06; ηp2 = .06), although with group differences approached statistical significance for the latter",
stats=[st("MBelt",A,"F(1,50) = 3.39",.07,n=M),st("LBelt",A,"F(1,50) = 3.43",.07,n=M),st("PBelt",A,"F(1,50) = 3.48",.06,n=M)],
crit="A claim of absence, judged on the group effect of the paper's ANOVA on dMMN values, one per parcel. "+OPEN+bc)

aff="Results, Differences between FEsz and FEAff, paragraph "
N3="Samples of Figure 5: 32 C, 27 FEsz and 8 FEAff. [MMN source values] in the opening comment, with the readings O1 to O5; log10 values (Figure 5, legend). Cohen's d as in [Group tests]; the paper computed no test here because the affective group is small."
claim("fig5-affective-like-controls","First-episode patients with affective psychosis have A1 MMN values close to those of controls, with small effect sizes for pMMN (left 0.13, right 0.29) and negligible ones for dMMN (left 0.01, right 0.11).",
aff+"1; Figure 5",
"Effect sizes when comparing C and FEAff group means were small for pMMN (left: d = .13; right: d = .29) and negligible for dMMN (left: d = .01; right: d = .11).",
exp=[("absolute Cohen's d, C against FEAff, left A1 pMMN",.13,.05),("absolute Cohen's d, C against FEAff, right A1 pMMN",.29,.05),("absolute Cohen's d, C against FEAff, left A1 dMMN",.01,.05),("absolute Cohen's d, C against FEAff, right A1 dMMN",.11,.05)],
crit=N3+" The paper does not give the direction of these differences, so absolute values are compared. The tolerance is 0.05 for each, as 10% of values this near zero is about the rounding of the printed numbers. Reproduced when all four are within tolerance. Partially reproduced when they are not, but in each hemisphere and deviant FEAff is closer to C than FEsz is to FEAff (the pattern of the printed effect sizes). Not reproduced otherwise.")
claim("fig5-fesz-below-affective","FEsz patients have smaller A1 MMN values than both affective psychosis patients and controls, in both hemispheres and for both deviants; the effect sizes against affective patients are 0.57 (left) and 0.84 (right) for pMMN, 0.76 (left) and 0.27 (right) for dMMN.",
aff+"1; Figure 5",
"we observed almost identical group means for affective psychosis individuals and controls, with only the FEsz group means being smaller ... The same comparison between FEAff and FEsz groups yielded overall much larger effect sizes for both pMMN (left: d = .57; right: d = .84) and dMMN (left: d = .76; right: d = .27).",
exp=[("Cohen's d, FEAff minus FEsz, left A1 pMMN",.57,.057),("Cohen's d, FEAff minus FEsz, right A1 pMMN",.84,.084),("Cohen's d, FEAff minus FEsz, left A1 dMMN",.76,.076),("Cohen's d, FEAff minus FEsz, right A1 dMMN",.27,.027)],
crit=N3+" Reproduced when the FEsz mean is the lowest of the three groups in all four comparisons and all four d are within tolerance. Partially reproduced when the FEsz mean is the lowest in all four and a d is out of tolerance. Not reproduced otherwise.")
claim("fep-a1-pmmn-trend","In the full sample, pMMN in A1 does not differ significantly between all first-episode patients and controls, overall or in either hemisphere.",
aff+"2",
"A1 pMMN reduction in FEP group only approached statistical significance (F(1,65) = 3.50; p = .06; ηp2 = .05), and comparisons at each hemisphere for this condition revealed no specific MMN reduction in either left-hemisphere (t(65) = 1.27; p = .20; d = .31) or right-hemisphere (t(65) = 1.66; p = .09; d = .40) A1.",
stats=[st("both hemispheres",A,"F(1,65) = 3.50",.06,n=F),st("left A1",T,"t(65) = 1.27",.20,n=F),st("right A1",T,"t(65) = 1.66",.09,n=F)],
crit="A claim of absence, judged on the group effect of the ANOVA and the two t tests on log10 pMMN values. "+OPENF+" Reproduced when none has p < 0.05, not reproduced when any has. Effect sizes are reported.")
claim("fep-a1-dmmn-reduced","In the full sample, dMMN in A1 is reduced in first-episode patients relative to controls.",
aff+"2","A1 dMMN was overall reduced in FEP (F(1,65) = 4.87; p = .03; ηp2 = .07).",
stats=[st(None,A,"F(1,65) = 4.87",.03,n=F)],
crit="Group effect of the ANOVA on log10 dMMN values. "+OPENF+" Reproduced when p < 0.05 with the lower mean in FEP; not reproduced otherwise. F and partial eta squared (paper 0.07) are reported.")
fq="When testing each hemisphere individually, only left A1 showed a diminished MMN signal in FEP (left: t(65) = 2.19; p = .03; d = .53. Right t(65) = 1.34; p = .18; d = .32)."
claim("fep-a1-dmmn-left-reduced","In the full sample, dMMN in left A1 is reduced in first-episode patients (d = 0.53).",aff+"2",fq,
stats=[st(None,T,"t(65) = 2.19",.03,n=F)],exp=[("Cohen's d, left A1 dMMN, C minus FEP",.53,.053)],
crit="t test on log10 dMMN values of left A1. "+OPENF+" Reproduced when FEP is lower at p < 0.05 and d is within tolerance; partially reproduced when FEP is lower at p < 0.05 and d is not; not reproduced otherwise.")
claim("fep-a1-dmmn-right-not-reduced","In the full sample, dMMN in right A1 does not differ between first-episode patients and controls.",aff+"2",fq,
stats=[st(None,T,"t(65) = 1.34",.18,n=F)],
crit="A claim of absence, judged on the t test on log10 dMMN values of right A1. "+OPENF+" Reproduced when p >= 0.05, not reproduced when p < 0.05. Cohen's d is reported beside the paper's 0.32.")
claim("dmmn-effect-above-scalp-meta-analysis","The effect size of the left A1 dMMN reduction in FEsz (d = 0.61) is larger than the one reported by a meta-analysis of scalp dMMN (d = 0.47).",
"Discussion, paragraphs 1 and 7",
"The effect size of left A1 dMMN reduction in FEsz found in our sample (d = .61) was larger than those reported in meta-analyses for its scalp-recorded counterpart (d = .47; Haigh et al., 2017)",
crit="The d of fig4b-a1-dmmn-left-reduced compared with 0.47, the value the paper quotes from Haigh et al. (2017). Reproduced when it is larger, with FEsz lower than C; not reproduced otherwise. The paper tests no difference between the two; the 95% confidence interval of d is reported.",dep=["fig4b-a1-dmmn-left-reduced"])
claim("dmmn-overlap-with-controls","For most FEsz patients the dMMN amplitude overlaps with that of controls, so that it does not serve as a diagnostic marker.",
"Discussion, paragraph 7; Figure 4b",
"such effect size may still be insufficient to consider source-solved dMMN of clinical utility as a diagnostic biomarker, as for most FEsz individuals MMN amplitude overlapped with that of controls",
crit="log10 dMMN values of left A1, the measure whose effect size the sentence discusses. "+OPEN+" The paper gives no measure of overlap. The readings are (a) the share of FEsz values inside the range of the control values; (b) the overlapping coefficient of two normal distributions separated by the observed d, 2 x Phi(-|d| / 2). Reproduced when the share is above one half under both, not reproduced when it is under neither; when they differ, the one the paper best supports is (a), as it counts individuals.",dep=["fig4b-a1-dmmn-left-reduced"])

vq="There were no auditory cortex parcels (A1, MBelt, LBelt and PBelt) where grey matter volumes significantly differed between groups (p's > .05) when correcting for multiple comparisons (Benjamini-Hochberg's FDR correction), either with FEsz or with FEP groups."
for g,nm,n in (("fesz","FEsz patients","FEsz and C; structural data were missing for two FEsz"),("fep","all first-episode patients","FEP and C; structural data were missing for three FEP")):
    claim("volumes-no-difference-"+g,f"Grey matter volumes of A1, MBelt, LBelt and PBelt do not differ between {nm} and controls after correction for multiple comparisons.",
    "Results, MRI volumetric data, paragraph 1; Tables S1 to S4 (not read)",vq,
    stats=[st(None,"group comparison, test not named in the main text",None,.05,">","Benjamini-Hochberg FDR",n)],
    crit="A claim of absence. Volumes per parcel and hemisphere from the HCP-MMP atlas and FreeSurfer (Method, MRI acquisition and processing, paragraph 2), without the patients whose structural data were missing or replaced (same section, paragraph 3; note b of Table 4). The main text does not name the test, and Tables S1 to S4, which may, were not supplied. The only tests of two groups in the Method are (a) independent-samples t tests per hemisphere and (b) the ANOVA with hemisphere and group. Take (a), one per parcel and hemisphere, as the main test, as an assumption, and show (b). The family of the correction is not stated; all eight tests of this comparison are corrected together, and the uncorrected p values are shown. Adjustment for intracranial volume is not mentioned, so none is made. Reproduced when no corrected p is below 0.05, not reproduced when any is."+(" Members are open (O6)." if g=="fesz" else ""))
cs="Results, Exploratory correlations with MRI volumes and clinical data, paragraph 1; Table 4"
rows={"PANSS total":"-.160 .360 .096 .582 .080 .699 .419 .033","PANSS positive":"-.166 .339 -.024 .890 .087 .673 .156 .447","PANSS negative":"-.178 .307 -.005 .977 -.045 .828 .209 .306",
"days from medication to scan":"-.117x .517 -.279 .116 -.065 .762 -.323 .124","chlorpromazine-equivalent dose":"-.051 .780 .068 .707 -.011 .958 .066 .761",
"left A1 volume":"-.084 .649 .099 .590 .018 .933 .033 .878","right A1 volume":"-.020 .914 .155 .396 .111 .604 .044 .838"}
rows["days from medication to scan"]=rows["days from medication to scan"].replace("-.117x",".117")
def corr(ks):
    r=[]
    for k in ks:
        v=rows[k].split()
        sub={"days from medication to scan":(33,24),"chlorpromazine-equivalent dose":(33,24),"left A1 volume":(32,24),"right A1 volume":(32,24)}.get(k,(35,26))
        for i,(g,h) in enumerate((("FEP","left"),("FEP","right"),("FEsz","left"),("FEsz","right"))):
            r.append(st(f"{h} A1 dMMN with {k}, {g}","Spearman correlation",f"rho = {v[2*i]}",float(v[2*i+1]),n=f"{sub[g=='FEsz']} {g}"))
    return r
SP="Spearman correlations (Method, Statistical analysis) with log10 dMMN values of A1 (Table 4, legend). "
claim("table4-dmmn-volume-no-correlation","dMMN source activity in A1 does not correlate with grey matter volume in A1.",cs,
"There were no significant correlations of MEG dMMN and grey matter volumes in A1 (p's > 0.05), as shown in Table 4.",
stats=corr(["left A1 volume","right A1 volume"]),
crit="A claim of absence, judged on the eight correlations of Table 4 (left and right dMMN with left and right A1 volume, in FEP and in FEsz), uncorrected. "+SP+OPEN+" Volumes as in volumes-no-difference-fesz. Reproduced when none has p < 0.05, not reproduced when any has.")
claim("table4-right-a1-duration-of-illness","dMMN in right A1 correlates negatively with the duration of illness in FEsz and in FEP patients, so that longer illness goes with smaller MMN (uncorrected).",cs,
"dMMN activity in right A1 was negatively correlated with duration of illness (number of days from the first psychosis-related hospitalization/ER visit/treatment to scan), both in FEsz and FEP groups (Table 4).",
stats=[st("FEP","Spearman correlation","rho = -.408",.015,n="35 FEP"),st("FEsz","Spearman correlation","rho = -.447",.022,n="26 FEsz")],
exp=[("Spearman rho, right A1 dMMN with days from psychosis onset to scan, FEP",-.408,.0408),("Spearman rho, right A1 dMMN with days from psychosis onset to scan, FEsz",-.447,.0447)],
crit=SP+OPEN+" Uncorrected p values, as in Table 4. Reproduced when both correlations are negative at p < 0.05 and within tolerance; partially reproduced when both are negative and at least one has p < 0.05; not reproduced otherwise. The left A1 values (-.110 and -.233, not significant in the paper) are shown.")
claim("table4-duration-correlation-not-fdr","The correlation of right A1 dMMN with duration of illness does not survive correction for multiple comparisons.",cs,
"However, such correlation did not survive Benjamini-Hochberg's FDR correction.",
crit="A claim of absence, judged on the paper's correction (Benjamini-Hochberg, at 0.05) of the correlations of table4-right-a1-duration-of-illness. The family is not stated. The readings are (a) the eight correlations of one column of Table 4 (one group and hemisphere); (b) the sixteen of one group; (c) all 32 of the table. With the printed p values the correlation fails under each. Judged on (c), as the table's note speaks of the whole table (no p value survived), with (a) and (b) shown. Reproduced when neither the FEP nor the FEsz correlation survives, not reproduced when one does.",dep=["table4-right-a1-duration-of-illness"])
claim("table4-other-clinical-no-correlation","Apart from duration of illness, dMMN in A1 does not correlate with most clinical measures.",cs,
"A1 dMMN source activity did not correlate with most clinical measures",
stats=corr(["PANSS total","PANSS positive","PANSS negative","days from medication to scan","chlorpromazine-equivalent dose"]),
crit=SP+OPEN+" The twenty correlations of Table 4 for PANSS total, positive and negative, days from medication to scan and dose, by hemisphere and group; the last two in medicated patients only (note a). Uncorrected p < 0.05. The paper says most, and its own table has one significant value among the twenty (PANSS total with right A1 in FEsz), so a single one does not refute the claim. Reproduced when more than half are not significant, not reproduced otherwise; every significant one is named. The Method also lists WASI, MCCB and global functioning among the correlations, but no result is printed for them; they are shown if the data allow and do not count.")
open("claims/lopezcaballero-2023.yaml","w").write(''.join(out))
EOF
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/lopezcaballero-2023.yaml paper/10.1111-ejn.16107.txt
grep -n -i "rather\|—" claims/lopezcaballero-2023.yaml; awk 'length>100' claims/lopezcaballero-2023.yaml | head
python3 - <<'E'
import yaml
c=yaml.safe_load(open("claims/lopezcaballero-2023.yaml"))["claims"]
print(len(c),[sum(k in x for x in c) for k in("quote","inferred","statistics","expected","criterion")], len({x['id'] for x in c}))
print(c[9]); print([x for x in c if x['id']=='table4-other-clinical-no-correlation'][0]['statistics'][:12])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p="claims/lopezcaballero-2023.yaml";s=open(p).read()
s=s.replace("""dataset's own documentation marks it; (b) if it is not marked, subsets of 26 and 26 whose age,
#      gender,""","""dataset's own documentation marks it; (b) if it is not marked, subsets of 26 and 26 whose
#      age, gender,""")
s=s.replace("""measure correlated with A1 dMMN. Table 4
#     also has""","""measure correlated with A1 dMMN.
#     Table 4 also has""")
open(p,"w").write(s)
E
python tools/claims_check.py claims/lopezcaballero-2023.yaml paper/10.1111-ejn.16107.txt; awk 'length>100' claims/lopezcaballero-2023.yaml; grep -c -i "\brather\b" claims/lopezcaballero-2023.yaml; sed -n 50,125p claims/lopezcaballero-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lopezcaballero-2023.yaml` with 33 claims. The checker reports 0 problems, nothing is committed, and the file still needs its second-reader check.

**Text read**
- I read the full text as served by PubMed Central (PMC10837325), including the Method, Tables 1 to 4 and the figure legends. There was no PDF, so I did not see the figures.
- The paper links no code.
- **The supplement was not supplied** (Figure S1, Tables S1 to S4). I went on because only the two grey matter volume claims rest on it. The main text states their result, threshold and FDR correction, but not the test's name or the means.

**Counts**

| Item | Claims |
|---|---|
| Total | 33 |
| With a quote | 31 |
| With an `inferred` note (Table 3 means) | 2 |
| With statistics | 20 |
| With expected values | 8 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
- **Sensors in the inverse:** all 306 channels, or the 102 magnetometers.
- **Where the standard is subtracted:** at the sensors, or in source space.
- **Value at each vertex:** magnitude over the three orientations, or the signed normal component.
- **Order of the log10 transform:** on each window mean, or before averaging over the window. The paper does not say how values at or below zero were handled.
- **Members of the matched 26 and 26:** as the dataset marks them, subsets that reproduce Table 2, or everyone. The last is not the paper's sample.
- **Peak latency:** root mean square across magnetometers or the largest single sensor, over all participants or per group.
- **"Strongest" source:** peak vertex, or highest parcel mean.
- **Inferior frontal gyrus:** areas 44 and 45, or a wider set.
- **Table 3 scale:** original dSPM, or log10.
- **Overlap with controls:** share of patients inside the control range, or an overlap coefficient.
- **FDR family for the correlations:** 8, 16 or 32 tests.
- **Volume test:** t tests, or ANOVA.
- **No readings possible:** source regularisation, depth weighting, dSPM scaling and the Brainstorm version are not given, so the file says to use software defaults as an assumption. Bad segments and artefact components were chosen by eye with no rule.

My own measures for "sizable" MMN, "same location" and "no frontal sources" are marked as assumptions, because the paper reports no test for them.

**Inconsistencies in the paper, noted in the file**
- The dMMN t tests per hemisphere print 56 degrees of freedom; 52 participants give 50, which I used.
- The Discussion gives pMMN effect sizes of .03 and .04, where the Results give .33 and .43. I followed the Results.
- Table 3 repeats the right PBelt pMMN values for dMMN, so I left those two out of the expected values.
- Table 4 has a second significant clinical correlation (PANSS total with right A1 in the schizophrenia group, p = .033) that the text does not mention.

**Missing for a claim**
- Tables S1 to S4, for the two volume claims.
- The list of who was left out for matching.
- Results for the WASI, MCCB and social functioning correlations, which the Method lists but the paper never prints.

## End of run

13 turns, 4 minutes, $1.35 at API prices, result: success.
