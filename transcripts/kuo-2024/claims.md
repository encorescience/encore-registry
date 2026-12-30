# kuo-2024 · claims · run 52510908303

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
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} /^#+ .*[Aa]uthor/{p=0} p' docs/protocol.md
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
ls -la paper; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/kuo-2024.yaml; ls papers | head; git log --oneline | head -3; ls -t claims | head -4
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-024-56090-6
title: Computer programmers show distinct, expertise-dependent brain responses to violations in form and
  meaning when reading code
datasets:
- archive: openneuro
  id: ds004771
  relation: primary
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
1dc9f815 Paper match for OPENNEURO:ds004771: matched
zynudheen-2026.yaml
[... 3 more lines not kept]
```

**Agent**

The text has the full Methods. The supplement exists only as a PDF, so I'll read that next.

**Agent calls Bash**

```bash
which pdftotext; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && cat $TMPDIR/supp.txt; python -c "import pypdf" ; ls docs | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "openneuro" claims/*.yaml | head; grep -lE "GAMLj|jamovi" claims/*.yaml | head
```

```
claims/capurro-2026.yaml
claims/dimakopoulos-2022.yaml
claims/hassall-2022.yaml
claims/holtze-2022.yaml
claims/jackson-2019.yaml
claims/richardson-2018.yaml
claims/vered-2026.yaml
claims/washington-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-024-56090-6.supp-41598_2024_56090_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import importlib.util as u
for m in ("fitz","pdfplumber","PyPDF2","pdfminer","yaml","jsonschema"): print(m, bool(u.find_spec(m)))
E
sed -n 1,60p claims/hassall-2022.yaml
```

```
fitz False
pdfplumber False
PyPDF2 False
pdfminer False
yaml True
jsonschema True
# Claims for Hassall et al. (2022), PNAS, "Temporal scaling of human scalp-recorded
# potentials", doi:10.1073/pnas.2214638119, on OpenNeuro ds004200.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC9618087, open access JATS):
# main text, figure legends and Methods; and the SI Appendix (PDF, 11 pages: Supplementary Tables
# 1 to 8 and Supplementary Figures 1 to 9). The main figures themselves were not supplied, only
# their legends. The SI is in the PDF only, so claims_check.py, run on the main text alone, lists
# the confidence intervals of the SI tables as "confirm by reading"; they were checked against text
# extracted from the PDF. "SI Table" and "SI Fig." below mean the SI Appendix.
#
# Code read: https://github.com/chassall/temporalscaling (the paper's link), commit
# 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a. MATLAB: simulations/, statsandfigures/,
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from math import log, pi, sqrt
def go(name,s2,t2,nper,bic,eng,elec,vif=1.0):
    J=45;N=J*nper;m=s2+nper*t2
    # information per fixed effect, +-0.5 coding, z-scored covariates
    zz=44
    L=[log(N/m)]                      # intercept
    L+= [log(N/4/s2)]*2+[log(N/16/s2)] # sem, syn, sem:syn (+-.25)
    k=nper*zz
    ncov=1
    L+=[log(k/m)]+[log(k/4/s2)]*2
    if eng: L+=[log(k/m/vif)]+[log(k/4/s2/vif)]*2
    if elec:
        # simple contrasts, 3 levels: det of centred coding = N/3*N/3*(1/3)
        L+=[log((N/3)**2/3/s2**2)]
    p=7+(3 if eng else 0)+(2 if elec else 0)
    logV=J*((nper-1)*log(s2)+log(m))
    reml=(N-p)*(log(2*pi)+1)+logV+sum(L)
    ml=N*log(2*pi)+logV+(N-p)
    q=p+2
    print(name,"N",N,"p",p,"df",N-J-(p-2-(1 if eng else 0)),"BIC REML %.1f  ML-type %.1f printed %.2f"%(reml+q*log(N),ml+q*log(N),bic),
      "SE sem %.3f semsyn %.3f sem:exp %.3f exp %.3f"%(2*sqrt(s2/N),4*sqrt(s2/N),2*sqrt(s2/k),sqrt(m/k)))
vif=(3.05/2.70)**2
go("acc",324.47,91.33,4,1598.46,0,0); go("acc+E",329.23,91.73,4,1601.75,1,0,vif)
go("n4",5.39,6.29,12,2631.83,0,1); go("n4+E",5.33,6.45,12,2659.64,1,1,vif)
go("p6",5.41,3.11,12,2606.35,0,1); go("p6+E",5.41,3.09,12,2638.63,1,1,vif)
print("raw-percent expertise adds", 3*2*log(13.91))
for n,s,t,m in(("acc",324.47,91.33,.6630),("n4",5.39,6.29,.1314),("p6",5.41,3.11,.3187)):
    f=m*(s+t)/(1-m); print(n,"cond R2 from marg+var comps",(f+t)/(f+t+s))
E
python $TMPDIR/c.py
```

```
acc N 180 p 7 df 130 BIC REML 1598.4  ML-type 1625.3 printed 1598.46 SE sem 2.685 semsyn 5.370 sem:exp 2.716 exp 1.980
acc+E N 180 p 10 df 128 BIC REML 1601.6  ML-type 1640.2 printed 1601.75 SE sem 2.705 semsyn 5.410 sem:exp 2.735 exp 1.989
n4 N 540 p 9 df 488 BIC REML 2632.0  ML-type 2624.2 printed 2631.83 SE sem 0.200 semsyn 0.400 sem:exp 0.202 exp 0.391
n4+E N 540 p 12 df 486 BIC REML 2645.4  ML-type 2635.5 printed 2659.64 SE sem 0.199 semsyn 0.397 sem:exp 0.201 exp 0.396
p6 N 540 p 9 df 488 BIC REML 2606.4  ML-type 2597.3 printed 2606.35 SE sem 0.200 semsyn 0.400 sem:exp 0.202 exp 0.284
p6+E N 540 p 12 df 486 BIC REML 2624.7  ML-type 2612.9 printed 2638.63 SE sem 0.200 semsyn 0.400 sem:exp 0.202 exp 0.284
raw-percent expertise adds 15.79564803561211
acc cond R2 from marg+var comps 0.7370216690716691
n4 cond R2 from marg+var comps 0.599164897260274
p6 cond R2 from marg+var comps 0.5673904929577465
```

**Agent calls Bash**

```bash
cat > claims/kuo-2024.yaml <<'E'
# Claims for Kuo & Prat (2024), Scientific Reports, "Computer programmers show distinct,
# expertise-dependent brain responses to violations in form and meaning when reading code",
# doi:10.1038/s41598-024-56090-6, on OpenNeuro ds004771.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC10914777, open access JATS):
# main text, figure legends and Methods; and the Supplementary Information (PDF, 23 pages:
# Supplementary Methods on the pilot studies, Supplementary Tables S1 to S20). The main figures
# were not supplied, only their legends. The supplement is a PDF only, so claims_check.py, run on
# the main text, lists values printed only in its tables as "confirm by reading"; they were read
# from the PDF pages.
#
# Code: the paper links no analysis code. It names the software only (GAMLj module in Jamovi). The
# Data availability statement places the data and the stimulus lists on OpenNeuro. The dataset's
# files were not looked at.
#
# Data the paper used, as it reports them.
# - 62 right-handed people aged 18 to 33 recruited; one did not return for the EEG session; 16 of
#   the other 61 exceeded a 25% epoch rejection rate; 45 analysed (23 female, 21 male, 1 other).
#   The abstract's 62 is the number recruited. Every result is on the 45.
# - Session 1 (video call): questionnaires, a 72-question Python knowledge test (percent correct;
#   mean 73.09, SD 13.91, range 30.56 to 94.44, Table S10). The Nelson-Denny Reading Comprehension
#   test gives English proficiency (percent; mean 81.81, SD 17.15, Table S10).
# - Session 2 (EEG): 160 lines of Python, 40 in each of four conditions, in 4 blocks of 40: (1)
#   well-formed, (2) semantically implausible, (3) syntactically invalid, (4) doubly anomalous.
#   Two code structures (for loops, list comprehensions); the critical item is a variable or a
#   keyword, at item position 2, 3 or 4. Four stimulus lists. Each trial: global variable (up to
#   15 s), 1000 ms fixation, 200 ms blank, then the line item by item (700 ms on, 200 ms off), then
#   a Yes/No acceptability judgment (up to 30 s). Two participants have 159 and 158 trials.
# - EEG: 32 scalp electrodes (10-20, Biosemi), two eye electrodes (below the left eye, right of the
#   right eye), left and right mastoids; 200 Hz; band-pass 0.01 to 30 Hz.
#
# METHODS SHARED BY THE CRITERIA
#
# "The final sample" (Methods, Participants; EEG cleaning): the 45 participants with an epoch
# rejection rate of 25% or less. If the dataset marks the 45, use its marking. Otherwise apply the
# rejection rule below, and report who is kept.
#
# "The ERP amplitudes" (Methods, EEG acquisition, EEG cleaning, EEG analysis):
# - Re-reference to the average of the left and right mastoid electrodes.
# - Epochs from -100 to 1205 ms around the onset of the critical item. Baseline -100 to 0 ms.
# - Reject an epoch when the midline central electrode (Cz) changes by more than 100 uV within a
#   sliding 200 ms window, or when there are "voltage steps more extreme than" -65 or 65 uV "within
#   any electrode".
# - Average the kept epochs per participant, condition and electrode. All trials are used, whatever
#   the judgment.
# - Windows 300 to 500 ms (N400) and 500 to 800 ms (P600), analysed separately. Electrodes: midline
#   frontal, central and parietal (Fz, Cz, Pz; names from the notes to Tables S5 and S8).
#
# "The ERP model" (Methods, EEG analysis), one per window, fitted by REML, Satterthwaite degrees of
# freedom: Amplitude ~ 1 + Semantics + Syntax + Expertise + Electrode + Semantics:Syntax +
# Semantics:Expertise + Syntax:Expertise + (1 | Subject). Expertise is the z-transformed Python
# knowledge test score.
#
# "The acceptability model" (Methods, Behavioral code acceptability judgment task), fitted the same
# way: Acceptability ~ 1 + Semantics + Syntax + Expertise + Semantics:Syntax + Semantics:Expertise +
# Syntax:Expertise + (1 | Subject). Acceptability is the percentage of trials answered "Yes", per
# participant and condition.
#
# Details the Methods do not state but the paper's printed numbers settle:
# - One observation per participant, condition and electrode: the residual degrees of freedom are
#   130 for 45 x 4 = 180 values and 488 for 45 x 4 x 3 = 540 values.
# - Two-level factors are coded -0.5 and +0.5 with their product as the interaction. With the
#   residual SDs of Tables S3, S6 and S9 this gives the printed standard errors (2.69 and 5.37;
#   0.20 and 0.40). A main effect is thus the difference between the two levels, averaged over
#   the other factor, and the intercept is the grand mean.
# - Signs. ERP models: anomalous minus not anomalous (the text reads b = -1.71 as a larger negativity
#   to implausible code). Acceptability model: not anomalous minus anomalous (the text reads b =
#   50.67 as higher acceptance of valid code).
#
# Details left OPEN, with the readings the paper allows. The author runs each reading; the outcome is
# the one they all give (docs/protocol.md, Reader, step 3).
# - O1, the 65 uV rule. (a) any sample of the baseline-corrected epoch beyond -65 or +65 uV; (b) a
#   step function, the difference between the means of the two halves of a sliding 200 ms window
#   (the window the same paragraph gives for the first rule), beyond 65 uV in size.
# - O2, "any electrode" in that rule. (a) the scalp and the two eye electrodes, as the rule is
#   said to catch "excessive eye movement"; (b) the 32 scalp electrodes only.
#   For O1 and O2 the paper's printed rejection rates (claim artifact-rejection-rates) are the
#   evidence for which reading it used; the reading that comes closest to the mean of 6.8% is the one
#   the paper best supports if the outcomes differ.
# - O3, the amplitude measure. The Methods say only "ERP responses (Amplitude)" in a time window.
#   (a) the mean voltage over the window; (b) the peak in the window, most negative for N400 and
#   most positive for P600. (a) is best supported: the N400 intercept is -0.02 uV, which a negative
#   peak would not give, and the N400 window is said to pick up the start of the P600 effect.
# - O4, the denominator of the acceptability percentage. (a) all trials presented in the condition;
#   (b) trials with a response. The text says "percentage of trials that participants considered to
#   be acceptable".
# - O5, whether trials rejected for EEG artifacts count in the acceptability percentage. (a) all
#   trials, as the text names no exclusion for behaviour; (b) kept epochs only. (a) is best supported.
# Open, but unable to change an outcome, so a standard choice is made and named: the step of the
# sliding window (one sample), the inclusion of window end points, the SD of the z-transform (n - 1),
# and the mixed-model software. The filter is the recording's 0.01 to 30 Hz; the paper names no
# offline filter. If the deposited data are not already band-limited so, the author applies that band
# and records it.
#
# HOW AN EFFECT IS JUDGED ("the effect rule"), used where a criterion names it. Reproduced when the
# estimate has the reported sign, its p-value is below 0.05 (the paper's alpha, notes to Tables S1
# to S8), and the estimate lies within the tolerance, which is the half-width of the paper's 95%
# confidence interval. Partially reproduced when sign and significance hold but the estimate is
# outside the tolerance. Not reproduced otherwise.
#
# SLIPS IN THE PAPER, found by comparing text and tables:
# - Acceptability, syntax: the text prints the CI as [45.51, 55.94], Table S2 as [45.41, 55.94]. The
#   table fits the estimate and SE and is recorded here. The intercept's upper bound (49.25 in the
#   text, 49.43 in Table S2) is not used.
# - N400, syntax: the text prints [1.01, 1.70], Table S5 [1.01, 1.79]. The table fits and is recorded.
# - P600, electrodes: see claim p600-electrode-differences.
# - Tables S15 and S18 say Expertise was z-transformed, but its estimates (0.04 and 0.07, against
#   0.46 and 0.83 in the main models) are on another scale. Significance does not depend on it.
# - Table S12 prints the upper bound for Semantics:Expertise as -.45; the estimate and SE give +0.45.
#
# Not made a claim: the doubly anomalous waveform (Figure 3C) and the expert and novice waveforms
# (Figure 5) are shown "for visualization", with no sentence or test stating a result for them.
schema_version: 2
paper: doi:10.1038/s41598-024-56090-6
claims:
- id: python-test-scores
  statement: The 45 analysed participants span a wide range of Python skill (mean 73.09%, SD 13.91 on
    the Python knowledge test); 27 scored 75% or higher (experts) and 18 scored below 75% (novices).
  source: Results, Effects of expertise on ERP responses, paragraph 2; Figure 5; Supplementary Table S10
  quote: >-
    we also plotted the mean ERP responses of Python experts ( N = 27) and Python novices ( N = 18) ...
    Participants who scored 75% or higher on the Python knowledge test were considered experts,
    whereas participants who scored less than 75% were considered novices.
  expected:
  - quantity: participants scoring 75% or higher
    value: 27
    tolerance: 0
    unit: participants
  - quantity: participants scoring below 75%
    value: 18
    tolerance: 0
    unit: participants
  - quantity: mean Python knowledge test score
    value: 73.09
    tolerance: 7.31
    unit: '%'
  - quantity: SD of the Python knowledge test score
    value: 13.91
    tolerance: 1.39
    unit: '%'
  criterion: >-
    Over the final sample (header), the score is the number of correct answers divided by 72, in percent
    (Methods, Python knowledge test). Reproduced when all four values are within tolerance. The two
    counts have no tolerance, because the same scores and the same cut-off must give the same counts.
    Partially reproduced when the mean and SD are within tolerance and the counts are not.
- id: artifact-rejection-rates
  statement: With the paper's artifact rules 16 of the 61 recorded participants exceed the 25% rejection
    limit; the 45 kept lose 6.8% of epochs on average, with similar rates in the four conditions.
  source: Methods, EEG cleaning; Methods, Participants
  quote: >-
    Of the remaining 61 individuals, 16 exceeded the maximum 25% rejection rate threshold for their
    averaged ERPs and were removed from all analyses ... The average rejection rate for participants
    who were included in the final analyses was 6.8% (by condition: well-formed: 7.5%, semantically
    implausible: 6.4%, syntactically invalid: 6.9%, doubly anomalous: 6.4%).
  expected:
  - quantity: participants excluded for a rejection rate above 25%
    value: 16
    tolerance: 1.6
    unit: participants
  - quantity: mean rejection rate, final sample
    value: 6.8
    tolerance: 0.68
    unit: '%'
  - quantity: mean rejection rate, well-formed
    value: 7.5
    tolerance: 0.75
    unit: '%'
  - quantity: mean rejection rate, semantically implausible
    value: 6.4
    tolerance: 0.64
    unit: '%'
  - quantity: mean rejection rate, syntactically invalid
    value: 6.9
    tolerance: 0.69
    unit: '%'
  - quantity: mean rejection rate, doubly anomalous
    value: 6.4
    tolerance: 0.64
    unit: '%'
  criterion: >-
    The rejection rules are those of the header (Methods, EEG cleaning), under each combination of the
    open readings O1 (what a voltage step is) and O2 (which electrodes). These decide this number, so
    the rule for a reported number with several readings applies. Reproduced when, under one
    combination, the mean rate and the four condition rates are within tolerance and, if the dataset
    holds the excluded participants, the number excluded is too. Partially reproduced when only the
    overall mean rate is within tolerance. If the excluded participants are not in the dataset, their
    number is reported as not testable and the claim is judged on the rates.
- id: fig2-acceptability-semantics
  statement: Participants judged semantically plausible code acceptable more often than semantically
    implausible code, by 11.66 percentage points.
  source: Results, Behavioral code acceptability judgments; Figure 2; Supplementary Tables S1 and S2
  quote: >-
    participants judged well-formed code with higher acceptability rates than conditions where semantic
    implausibility ... or syntactic violations ... occurred
  statistics:
  - test: linear mixed model, fixed effect of semantic plausibility
    statistic: b = 11.66, SE = 2.69, t(130) = 4.34
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 6.39
      high: 16.92
      unit: percentage points
    n: 45 participants
  expected:
    quantity: acceptability, plausible minus implausible code (model estimate)
    value: 11.66
    tolerance: 5.27
    unit: percentage points
  criterion: >-
    The acceptability model (header; Methods, Behavioral code acceptability judgment task) on the final
    sample. Judged by the effect rule (header) on the Semantics term. Open readings O4 and O5.
- id: fig2-acceptability-syntax
  statement: Participants judged syntactically valid code acceptable far more often than syntactically
    invalid code, by 50.67 percentage points.
  source: Results, Behavioral code acceptability judgments; Figure 2; Supplementary Tables S1 and S2
  quote: >-
    the effects of semantic plausibility and syntactic validity were both significant in predicting
    acceptability judgments. Specifically, participants judged well-formed code with higher
    acceptability rates than conditions where semantic implausibility ... or syntactic violations
  statistics:
  - test: linear mixed model, fixed effect of syntactic validity
    statistic: b = 50.67, SE = 2.69, t(130) = 18.87
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 45.41
      high: 55.94
      unit: percentage points
    n: 45 participants
  expected:
    quantity: acceptability, valid minus invalid code (model estimate)
    value: 50.67
    tolerance: 5.27
    unit: percentage points
  criterion: >-
    The acceptability model (header; Methods, Behavioral code acceptability judgment task) on the final
    sample. Judged by the effect rule (header) on the Syntax term. Open readings O4 and O5.
- id: fig2-acceptability-syntax-by-expertise
  statement: The higher a participant's Python expertise, the less often they accept code with syntactic
    violations; the effect of syntactic validity grows by 22.81 percentage points per SD of expertise.
  source: Results, Behavioral code acceptability judgments; Figure 2; Supplementary Tables S1 and S2
  quote: >-
    The effect of syntactic validity was modified by an interaction with Python expertise, with higher
    Python expertise being associated with lower acceptability judgments to code containing syntactic
    violations
  statistics:
  - test: linear mixed model, syntactic validity by Python expertise interaction
    statistic: b = 22.81, SE = 2.69, t(130) = 8.47
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 17.53
      high: 28.09
      unit: percentage points per SD of expertise
    n: 45 participants
  expected:
    quantity: Syntax by Expertise estimate (valid minus invalid, per SD of expertise)
    value: 22.81
    tolerance: 5.28
    unit: percentage points per SD
  criterion: >-
    The acceptability model (header; Methods, Behavioral code acceptability judgment task) on the final
    sample. Judged by the effect rule (header) on the Syntax by Expertise term, and in addition the
    model's slope of acceptability on expertise for syntactically invalid code must be negative, as the
    quote states. Open readings O4 and O5.
- id: fig2-acceptability-semantics-by-expertise
  statement: Higher Python expertise tends to go with higher acceptance of semantically implausible code;
    the interaction of semantic plausibility and expertise only approaches significance (p = 0.051).
  source: Results, Behavioral code acceptability judgments; Figure 2; Supplementary Tables S1 and S2
  quote: >-
    the interaction between semantic plausibility and Python expertise approached significance in the
    opposite direction, with higher Python expertise being associated with higher acceptability
    judgments to code containing semantic implausibility
  statistics:
  - test: linear mixed model, semantic plausibility by Python expertise interaction
    statistic: b = -5.30, SE = 2.70, t(130) = -1.97
    p: 0.051
    ci:
      level: 0.95
      low: -10.58
      high: -0.03
      unit: percentage points per SD of expertise
    n: 45 participants
  expected:
    quantity: Semantics by Expertise estimate (plausible minus implausible, per SD of expertise)
    value: -5.3
    tolerance: 5.27
    unit: percentage points per SD
  criterion: >-
    The acceptability model (header; Methods, Behavioral code acceptability judgment task) on the final
    sample. The paper reports a trend and does not define one, so the bounds are fixed here from its
    alpha of 0.05 and the usual limit of 0.10 (a standard choice, not the paper's). Reproduced when the
    estimate is negative, within tolerance, and 0.05 <= p < 0.10. Partially reproduced when it is
    negative and within tolerance with p outside that range (say on which side). Not reproduced
    otherwise. Open readings O4 and O5.
- id: acceptability-other-effects-absent
  statement: Neither Python expertise by itself nor the interaction of semantic plausibility and
    syntactic validity affects acceptability judgments.
  source: Results, Behavioral code acceptability judgments; Supplementary Tables S1 and S2
  quote: The other fixed effects included in the model did not reach significance.
  statistics:
  - about: main effect of Python expertise
    test: linear mixed model
    statistic: b = -0.96, SE = 1.96, t(43) = -0.49
    p: 0.628
    n: 45 participants
  - about: semantic plausibility by syntactic validity interaction
    test: linear mixed model
    statistic: b = 1.87, SE = 5.37, t(130) = 0.35
    p: 0.728
    n: 45 participants
  criterion: >-
    A claim of absence, judged on the paper's test, the acceptability model (header; Methods, Behavioral
    code acceptability judgment task) at alpha 0.05 (note to Table S1). Reproduced when neither the
    Expertise term nor the Semantics by Syntax term is significant; not reproduced when either is. Both
    estimates are reported either way. The Semantics by Expertise term, also above 0.05, has its own
    claim. Open readings O4 and O5.
- id: fig3a-n400-semantics
  statement: Semantically implausible code evokes a more negative response than plausible code in the N400
    window (300 to 500 ms), by 1.71 uV.
  source: Results, N400 (300-500 ms) time window; Figure 3A; Supplementary Tables S4 and S5
  quote: >-
    the effect of semantic plausibility was significant in predicting the N400 response ... Code
    containing semantic implausibility resulted in larger negative deflections than did code without
    semantic implausibility.
  statistics:
  - test: linear mixed model, fixed effect of semantic plausibility
    statistic: b = -1.71, SE = 0.20, t(488) = -8.58
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -2.11
      high: -1.32
      unit: uV
    n: 45 participants
  expected:
    quantity: N400 window amplitude, implausible minus plausible code (model estimate)
    value: -1.71
    tolerance: 0.4
    unit: uV
  criterion: >-
    The ERP amplitudes in the 300 to 500 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. Judged by the effect rule (header) on the Semantics term. Open
    readings O1, O2 and O3.
- id: fig3b-n400-syntax
  statement: In the N400 window syntactically invalid code evokes a more positive response than valid
    code, by 1.40 uV, which the paper attributes to the start of the later P600 effect.
  source: Results, N400 (300-500 ms) time window; Figure 3B; Supplementary Tables S4 and S5
  quote: >-
    There was also a significant effect of syntactic validity, with syntactic anomalies resulting in
    larger positive deflections than well-formed code
  statistics:
  - test: linear mixed model, fixed effect of syntactic validity
    statistic: b = 1.40, SE = 0.20, t(488) = 7.01
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 1.01
      high: 1.79
      unit: uV
    n: 45 participants
  expected:
    quantity: N400 window amplitude, invalid minus valid code (model estimate)
    value: 1.4
    tolerance: 0.39
    unit: uV
  criterion: >-
    The ERP amplitudes in the 300 to 500 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. Judged by the effect rule (header) on the Syntax term. The
    attribution to the P600 is the paper's interpretation and is not tested. Open readings O1, O2 and
    O3.
- id: n400-no-semantics-by-syntax
  statement: In the N400 window semantic plausibility and syntactic validity do not interact.
  source: Results, N400 (300-500 ms) time window; Supplementary Tables S4 and S5
  quote: There was no significant interaction between semantic plausibility and syntactic validity.
  statistics:
  - test: linear mixed model, semantic plausibility by syntactic validity interaction
    statistic: b = 0.64, SE = 0.40, t(488) = 1.59
    p: 0.112
    n: 45 participants
  criterion: >-
    A claim of absence, judged on the paper's test, the Semantics by Syntax term of the ERP model for the
    300 to 500 ms window (header; Methods, EEG analysis) at alpha 0.05 (note to Table S4). Reproduced
    when it is not significant, not reproduced when it is. The estimate is reported either way. Open
    readings O1, O2 and O3 apply to the amplitudes.
- id: n400-electrode
  statement: In the N400 window responses differ between electrodes, being more negative at the midline
    central than at the midline parietal electrode, by 1.18 uV.
  source: Results, N400 (300-500 ms) time window; Supplementary Tables S4 and S5
  quote: >-
    there was a significant effect of electrode, with the effect being driven by more negative
    deflections at the midline central electrode than at the midline parietal electrode
  statistics:
  - about: central minus parietal electrode
    test: linear mixed model, electrode contrast
    statistic: b = -1.18, SE = 0.24, t(488) = -4.81
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -1.66
      high: -0.7
      unit: uV
    n: 45 participants
  - about: overall effect of electrode
    test: linear mixed model, F test
    statistic: F(2, 488) = 12.46
    p: 0.001
    p_relation: "<"
    n: 45 participants
  - about: frontal minus central electrode
    test: linear mixed model, electrode contrast
    statistic: b = 0.31, SE = 0.24, t(488) = 1.26
    p: 0.208
    n: 45 participants
  expected:
    quantity: N400 window amplitude, Cz minus Pz (model estimate)
    value: -1.18
    tolerance: 0.48
    unit: uV
  criterion: >-
    The ERP amplitudes in the 300 to 500 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample, with the electrode contrasts of Table S5 (Fz - Cz and Cz - Pz).
    Reproduced when the F test of Electrode has p < 0.05 and the Cz - Pz contrast meets the effect rule
    (header). Partially reproduced when both are significant with the reported sign but the contrast is
    outside tolerance. The Fz - Cz contrast, not significant in the paper, is reported. Open readings
    O1, O2 and O3.
- id: fig3b-p600-syntax
  statement: Syntactically invalid code evokes a more positive response than valid code in the P600 window
    (500 to 800 ms), by 2.97 uV.
  source: Results, P600 (500-800 ms) time window; Figure 3B; Supplementary Tables S7 and S8
  quote: >-
    the effect of syntactic validity was significant in predicting the P600 response ... Code containing
    syntactic anomalies resulted in larger positive deflections than code without syntactic anomalies.
  statistics:
  - test: linear mixed model, fixed effect of syntactic validity
    statistic: b = 2.97, SE = 0.20, t(488) = 14.84
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 2.58
      high: 3.36
      unit: uV
    n: 45 participants
  expected:
    quantity: P600 window amplitude, invalid minus valid code (model estimate)
    value: 2.97
    tolerance: 0.39
    unit: uV
  criterion: >-
    The ERP amplitudes in the 500 to 800 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. Judged by the effect rule (header) on the Syntax term. Open
    readings O1, O2 and O3.
- id: p600-no-semantics
  statement: In the P600 window semantic plausibility has no effect and does not interact with syntactic
    validity.
  source: Results, P600 (500-800 ms) time window; Supplementary Tables S7 and S8
  quote: >-
    There was no significant effect of semantic plausibility or significant interaction between semantic
    plausibility and syntactic validity in the P600 window.
  statistics:
  - about: main effect of semantic plausibility
    test: linear mixed model
    statistic: b = -0.06, SE = 0.20, t(488) = -0.30
    p: 0.761
    n: 45 participants
  - about: semantic plausibility by syntactic validity interaction
    test: linear mixed model
    statistic: b = -0.69, SE = 0.40, t(488) = -1.71
    p: 0.088
    n: 45 participants
  criterion: >-
    A claim of absence, judged on the paper's test, the Semantics and Semantics by Syntax terms of the ERP
    model for the 500 to 800 ms window (header; Methods, EEG analysis) at alpha 0.05 (note to Table
    S7). Reproduced when neither is significant, not reproduced when either is. Both estimates are
    reported either way. Open readings O1, O2 and O3 apply to the amplitudes.
- id: p600-electrode-differences
  statement: In the P600 window the three midline electrodes all differ in amplitude, by 0.62 uV between
    frontal and central and 1.50 uV between central and parietal; the text orders them frontal, central,
    parietal from most to least positive.
  source: Results, P600 (500-800 ms) time window; Supplementary Tables S7 and S8
  quote: >-
    there was a significant effect of electrode, with all three electrode sites differing in amplitudes
    from each other. There were more positive deflections recorded at the midline frontal electrode than
    at the midline central electrode ... which in turn recorded more positive deflections than the
    midline parietal electrode
  statistics:
  - about: overall effect of electrode
    test: linear mixed model, F test
    statistic: F(2, 488) = 39.45
    p: 0.001
    p_relation: "<"
    n: 45 participants
  - about: frontal against central electrode
    test: linear mixed model, electrode contrast
    statistic: b = 0.62, SE = 0.25, t(488) = 2.54
    p: 0.011
    ci:
      level: 0.95
      low: 0.14
      high: 1.1
      unit: uV
    n: 45 participants
  - about: central against parietal electrode (t as in Table S8; the text prints t(488) = 1.71)
    test: linear mixed model, electrode contrast
    statistic: b = 1.50, SE = 0.25, t(488) = 6.10
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 1.01
      high: 1.98
      unit: uV
    n: 45 participants
  expected:
  - quantity: size of the P600 window difference between Fz and Cz (model estimate)
    value: 0.62
    tolerance: 0.48
    unit: uV
  - quantity: size of the P600 window difference between Cz and Pz (model estimate)
    value: 1.5
    tolerance: 0.49
    unit: uV
  criterion: >-
    The ERP amplitudes in the 500 to 800 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. The paper contradicts itself on the direction. Reading (a), the
    text, has Fz > Cz > Pz. Reading (b), Table S8, labels the same positive estimates "Cz - Fz" and "Pz
    - Cz", so Pz > Cz > Fz. Reproduced when the F test of Electrode and both adjacent contrasts have p <
    0.05, both sizes are within tolerance, and the order is that of (a) or of (b); the report must say
    which, and if it is (b), that the sentence in the text has the order reversed. Partially reproduced
    when the F test is significant and the order is that of (a) or (b), but a contrast is not significant
    or is outside tolerance. Open readings O1, O2 and O3 also apply.
- id: p600-expertise
  statement: Participants with higher Python expertise have more positive responses in the P600 window
    overall, by 0.83 uV per SD of expertise.
  source: Results, Effects of expertise on ERP responses, paragraph 1; Supplementary Tables S7 and S8
  quote: Within the P600 window, Python expertise significantly predicted ERP responses
  statistics:
  - test: linear mixed model, main effect of Python expertise
    statistic: b = 0.83, SE = 0.28, t(43) = 2.94
    p: 0.005
    ci:
      level: 0.95
      low: 0.28
      high: 1.38
      unit: uV per SD of expertise
    n: 45 participants
  expected:
    quantity: Expertise estimate, P600 window
    value: 0.83
    tolerance: 0.55
    unit: uV per SD
  criterion: >-
    The ERP amplitudes in the 500 to 800 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. Judged by the effect rule (header) on the Expertise term. Open
    readings O1, O2 and O3.
- id: fig4-p600-syntax-by-expertise
  statement: The P600 effect of syntactic violations grows with Python expertise, by 1.04 uV per SD of
    expertise.
  source: Results, Effects of expertise on ERP responses, paragraph 1; Figure 4; Supplementary Tables S7
    and S8
  quote: >-
    There was also a significant interaction between Python expertise and syntactic validity ... With
    increasing expertise, programmers exhibited a stronger P600 effect to code containing syntactic
    anomalies than to code without syntactic anomalies
  statistics:
  - test: linear mixed model, syntactic validity by Python expertise interaction
    statistic: b = 1.04, SE = 0.20, t(488) = 5.18
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.64
      high: 1.43
      unit: uV per SD of expertise
    n: 45 participants
  expected:
    quantity: Syntax by Expertise estimate, P600 window (invalid minus valid, per SD of expertise)
    value: 1.04
    tolerance: 0.4
    unit: uV per SD
  criterion: >-
    The ERP amplitudes in the 500 to 800 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. Judged by the effect rule (header) on the Syntax by Expertise
    term. Open readings O1, O2 and O3.
- id: n400-syntax-by-expertise
  statement: The positive effect of syntactic violations also grows with Python expertise within the N400
    window, by 0.45 uV per SD of expertise.
  source: Results, Effects of expertise on ERP responses, paragraph 1; Supplementary Tables S4 and S5
  quote: >-
    There was also a significant interaction between Python expertise and syntactic validity within the
    N400 window
  statistics:
  - test: linear mixed model, syntactic validity by Python expertise interaction
    statistic: b = 0.45, SE = 0.20, t(488) = 2.24
    p: 0.025
    ci:
      level: 0.95
      low: 0.06
      high: 0.84
      unit: uV per SD of expertise
    n: 45 participants
  expected:
    quantity: Syntax by Expertise estimate, N400 window (invalid minus valid, per SD of expertise)
    value: 0.45
    tolerance: 0.39
    unit: uV per SD
  criterion: >-
    The ERP amplitudes in the 300 to 500 ms window and the ERP model (header; Methods, EEG cleaning and
    EEG analysis) on the final sample. Judged by the effect rule (header) on the Syntax by Expertise
    term. That the P600 drives it is the paper's interpretation and is not tested. Open readings O1, O2
    and O3.
- id: n400-semantics-independent-of-expertise
  statement: Sensitivity to semantic implausibility does not depend on Python expertise; the N400 effect of
    meaning is similar in programmers of all skill levels.
  source: Discussion, paragraph 5; Supplementary Tables S4 and S5
  quote: >-
    programmers of varying skill levels exhibit similar neural sensitivity to the pre-existing semantic
    relations among items in the code
  statistics:
  - test: linear mixed model, semantic plausibility by Python expertise interaction, N400 window
    statistic: b = 0.03, SE = 0.20, t(488) = 0.14
    p: 0.887
    n: 45 participants
  criterion: >-
    A claim of absence, judged on the paper's test, the Semantics by Expertise term of the ERP model for
    the 300 to 500 ms window (header; Methods, EEG analysis) at alpha 0.05 (note to Table S4).
    Reproduced when it is not significant, not reproduced when it is. The estimate is reported either
    way. It has meaning only beside an N400 effect of semantics, so the result of fig3a-n400-semantics is
    stated with it. Open readings O1, O2 and O3 apply to the amplitudes.
  depends_on:
  - fig3a-n400-semantics
- id: p600-no-semantics-by-expertise
  statement: In the P600 window Python expertise does not interact with semantic plausibility.
  source: Results, Effects of expertise on ERP responses, paragraph 1; Supplementary Tables S7 and S8
  quote: >-
    There was also a significant interaction between Python expertise and syntactic validity ... but not
    semantic plausibility.
  statistics:
  - test: linear mixed model, semantic plausibility by Python expertise interaction, P600 window
    statistic: b = -0.02, SE = 0.20, t(488) = -0.12
    p: 0.907
    n: 45 participants
  criterion: >-
    A claim of absence, judged on the paper's test, the Semantics by Expertise term of the ERP model for
    the 500 to 800 ms window (header; Methods, EEG analysis) at alpha 0.05 (note to Table S7).
    Reproduced when it is not significant, not reproduced when it is. The estimate is reported either
    way. Open readings O1, O2 and O3 apply to the amplitudes.
- id: model-explained-variance
  statement: The models explain 73.70% of the variance of acceptability (66.30% by the fixed effects),
    59.93% of the N400 window amplitudes (13.14%) and 56.76% of the P600 window amplitudes (31.87%).
  source: Results, first sentence of Behavioral code acceptability judgments, of N400 (300-500 ms) time
    window and of P600 (500-800 ms) time window; Supplementary Table S20
  quote: >-
    The overall model predicting acceptability judgments has a total explanatory power of 73.70%, in
    which the fixed effects explain 66.30% of the variance. ... The overall model predicting ERP
    responses within the N400 time window has a total explanatory power of 59.93%, in which the fixed
    effects explain 13.14% of the variance. ... The overall model predicting ERP responses within the
    P600 time window has a total explanatory power of 56.76%, in which the fixed effects explain 31.87%
    of the variance.
  expected:
  - quantity: conditional R2, acceptability model
    value: 73.7
    tolerance: 7.37
    unit: '%'
  - quantity: marginal R2, acceptability model
    value: 66.3
    tolerance: 6.63
    unit: '%'
  - quantity: conditional R2, N400 model
    value: 59.93
    tolerance: 5.99
    unit: '%'
  - quantity: marginal R2, N400 model
    value: 13.14
    tolerance: 1.31
    unit: '%'
  - quantity: conditional R2, P600 model
    value: 56.76
    tolerance: 5.68
    unit: '%'
  - quantity: marginal R2, P600 model
    value: 31.87
    tolerance: 3.19
    unit: '%'
  criterion: >-
    The acceptability model and the two ERP models (header; Methods, Data analysis) on the final sample.
    Table S20 names the two numbers conditional and marginal R2. The formula is not stated, but the
    printed variance components fit the usual one. With f the variance of the fixed-effect predictions, s
    the subject variance and e the residual variance, marginal is f / (f + s + e) and conditional is (f +
    s) / (f + s + e); the marginal values with the components of Tables S3, S6 and S9 return the
    printed conditional values. Reproduced when all six are within tolerance; partially reproduced when
    at least one model has both values within tolerance. Open readings O1 to O5.
- id: english-proficiency-no-better-fit
  statement: Adding English proficiency and its interactions with semantic plausibility and syntactic
    validity does not improve any of the three models, judged by BIC.
  source: Methods, EEG analysis, last paragraph; Supplementary Table S20
  quote: >-
    Comparison of BIC values showed that these models did not improve upon the models that did not
    include English proficiency
  criterion: >-
    The acceptability model and the two ERP models (header) are each refitted with English, Semantics by
    English and Syntax by English added (Methods, EEG analysis, last paragraph), English being the
    z-transformed Nelson-Denny Reading Comprehension score, on the final sample. Reproduced when BIC is
    higher with English than without in all three (Table S20 has 1601.75 against 1598.46 for
    acceptability, 2659.64 against 2631.83 for N400, 2638.63 against 2606.35 for P600); partially
    reproduced when in two; not reproduced otherwise. The paper does not say how BIC is computed. The
    printed variance components give the three BIC values without English to within 0.2 when BIC is
    taken from the REML criterion, with all fixed and variance parameters counted and n the number of
    observations, so that is the main result. BIC from maximum likelihood fits, the usual choice when
    fixed effects differ, is shown as a variant. A REML BIC depends on the scale of the predictors, and
    Tables S15 and S18 suggest that Expertise was not z-transformed in the two ERP models with English;
    the main result follows the Methods and z-transforms it, with the raw score as a variant. Open
    readings O1 to O5.
- id: english-models-expertise-effects
  statement: With English proficiency in the model, the P600 window keeps its effects of Python expertise
    and of expertise by syntactic validity, while in the N400 window the interaction of expertise and
    syntactic validity is no longer significant and that of English proficiency and syntactic validity
    is.
  source: Supplementary Tables S14, S15, S17 and S18
  inferred: Read from the p-values of Supplementary Tables S14 and S17. The text refers to these tables
    but no sentence of the paper states these results.
  statistics:
  - about: P600 window, main effect of Python expertise
    test: linear mixed model with English proficiency, F test
    statistic: F(1, 42) = 4.46
    p: 0.041
    n: 45 participants
  - about: P600 window, syntactic validity by Python expertise
    test: linear mixed model with English proficiency, F test
    statistic: F(1, 486) = 15.77
    p: 0.001
    p_relation: "<"
    n: 45 participants
  - about: N400 window, syntactic validity by Python expertise
    test: linear mixed model with English proficiency, F test
    statistic: F(1, 486) = 1.15
    p: 0.284
    n: 45 participants
  - about: N400 window, syntactic validity by English proficiency
    test: linear mixed model with English proficiency, F test
    statistic: F(1, 486) = 4.11
    p: 0.043
    n: 45 participants
  criterion: >-
    The two ERP models with English, Semantics by English and Syntax by English added (Methods, EEG
    analysis, last paragraph), on the final sample, at alpha 0.05 (notes to Tables S14 and S17).
    Reproduced when all four hold. In the P600 window, Expertise and Syntax by Expertise are significant
    with positive estimates; in the N400 window, Syntax by Expertise is not significant and Syntax by
    English is significant with a positive estimate (0.45 in Table S15). Partially reproduced when both
    P600 results hold and either N400 result does not. Not reproduced otherwise. Estimates of the
    Expertise terms are not compared, because their scale in Tables S15 and S18 does not match the
    z-transform the notes describe; the tests do not depend on that scale. Open readings O1, O2 and O3.
E
python tools/claims_check.py claims/kuo-2024.yaml paper/10.1038-s41598-024-56090-6.txt
grep -nE "—|–|[Rr]ather" claims/kuo-2024.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/kuo-2024.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/kuo-2024.yaml';s=open(p).read()
a='''# Not made a claim: the doubly anomalous waveform (Figure 3C) and the expert and novice waveforms
# (Figure 5) are shown "for visualization", with no sentence or test stating a result for them.
'''
b='''# Not made a claim: the doubly anomalous waveform (Figure 3C) and the expert and novice waveforms
# (Figure 5, plotted "for visualization purposes"). No sentence or test states a result for them.
'''
assert a in s
open(p,'w').write(s.replace(a,b))
E
python tools/claims_check.py claims/kuo-2024.yaml paper/10.1038-s41598-024-56090-6.txt | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kuo-2024.yaml` with 22 claims. All 21 quotes are found word for word and the file passes the schema.

The checker still exits non-zero with 13 "VALUE NOT FOUND (confirm by reading)" lines. All 13 are values printed only in the supplementary tables, which exist only as a PDF. I confirmed each one by reading those pages.

**Text read**
- I read the published article from PubMed Central (PMC10914777), with full Methods and figure legends.
- I also read the Supplementary Information PDF (23 pages, Tables S1 to S20).
- The paper links no analysis code; it only names GAMLj/Jamovi. I did not look at the dataset's files.

**Counts**

| Item | Claims |
|---|---|
| Quotes | 21 (the other has an `inferred` note, as its result is only in tables) |
| Statistics | 18 |
| Expected values | 15 |
| Criteria | 22 |

**Settled from the paper's printed numbers**
- **Observations:** there is one amplitude per participant, condition and electrode.
- **Coding:** the two-level factors are coded ±0.5.
- **Signs:** the ERP models use anomalous minus not anomalous; the acceptability model uses the reverse.
- **BIC:** the values for the main models match the REML form.

**Left open, with the readings named**
- **O1, the 65 µV "voltage step":** absolute threshold, or a step function in a 200 ms window.
- **O2, "any electrode":** with or without the eye electrodes. The printed rejection rates are the evidence for O1 and O2.
- **O3, the amplitude measure:** window mean (best supported) or peak.
- **O4, the acceptability denominator:** all trials, or only answered trials.
- **O5, artifact-rejected trials in the behavioural data:** included (best supported) or excluded.
- **BIC claim:** REML is the main result, with maximum likelihood as a variant. The scale of Expertise in the models with English is also a variant.
- **"Approached significance":** the paper gives no definition. I set 0.05 ≤ p < 0.10, and the file marks this as my standard choice.

**Inconsistencies in the paper, recorded in the file**
- **P600 electrode order:** the text says frontal > central > parietal, but Table S8 gives the reverse. The claim accepts either order, and the report must say which one holds.
- **Central against parietal contrast (P600):** the text prints t = 1.71, while Table S8 has 6.10. The file records the table value.
- **Confidence intervals:** two printed in the text do not match the tables. The file uses the table values.
- **Expertise in the ERP models with English:** its estimates do not look z-transformed, although the table notes say they are.

**Missing from the paper**
- Nothing that stopped a claim.
- The main figures were not supplied, only their legends. The doubly anomalous waveform (Figure 3C) and the expert and novice waveforms (Figure 5) have no stated result, so they are not claims.

## End of run

15 turns, 3 minutes, $1.52 at API prices, result: success.
