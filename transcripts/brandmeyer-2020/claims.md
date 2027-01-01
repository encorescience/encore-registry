# brandmeyer-2020 · claims · run 53138836074

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -n -i -B2 -A25 'openneuro' docs/archives.md | head -120; ls claims | head -80; grep -rl ds004350 --include=* . 2>/dev/null | head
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
[... 420 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2020.00246.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/brandmeyer-2020.yaml papers/match/openneuro-ds004350.yaml; cat transcripts/match/openneuro-ds004350/paper-match-report.md; head -60 claims/braboszcz-2017.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnhum.2020.00246
title: 'Closed-Loop Frontal Midlineθ Neurofeedback: A Novel Approach for Training Focused-Attention Meditation'
datasets:
- archive: openneuro
  id: ds004350
  relation: primary
# Whether each paper OpenNeuro:ds004350 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004350
date: '2027-01-01'
papers:
- doi: 10.3389/fnhum.2020.00246
  relation: metadata
  checks:
    text: true
    title_in_text: true
[... 92 more lines not kept]
```

**Agent**

Two things still to read: the linked code, and the figures and supplement list (no PDF was supplied).

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/arnodelorme/neurofeedbacklab nfb 2>&1 | tail -3; cd nfb && git log -5 --format='%H %ad %s' && git ls-files | head -150 && wc -l $(git ls-files | grep '\.m$') | tail -40; cat README*
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sSL -m 60 -o s.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7344173/fullTextXML"; ls -la s.xml; grep -o '<supplementary-material.\{0,500\}' s.xml; grep -o '<graphic[^>]*>' s.xml; grep -o '<inline-formula.\{0,300\}' s.xml | head; curl -sSL -m 60 -o fr.html -w '%{http_code}\n' "https://www.frontiersin.org/articles/10.3389/fnhum.2020.00246/full"; grep -o 'https[^" ]*\(fnhum-14-00246\|00246\)[^" ]*' fr.html | sort -u | head -30
```

**Agent calls Bash**

```bash
cat claims/blasing-2022.yaml | head -150; grep -L '^dataset:' claims/*.yaml | wc -l; grep -n -i 'glm\|nested' claims/*.yaml | head -10
```

```
d15ae199688dd88863437da67ec55930dca77ef9 Thu Apr 23 12:28:27 2026 -0700 adidng hte spectrumout option
2e57f3cadba005a69fda29c178b4f4978f7d908b Fri Jun 20 16:02:50 2025 -0700 Update INSTALL.md
0fc50c9aa6d1e7c8129dfd72c075e622c6739484 Thu May 29 06:01:17 2025 +0200 better handling of number of channels, chanlocs, and custom formula
72f40be5345d96c2ed56be9f5b2af51a1832a8cf Thu May 15 09:32:05 2025 -0700 fix struct vs array for freqprocess, now allow for both
986fbd69c2b0d6cb77efd2f56a4dd7d1b6616603 Thu Mar 27 13:44:22 2025 -0700 adding options for z-scores and various other small improvements
.gitignore
COMPILE.md
FAQ.md
INSTALL.md
LICENSE
README.md
data/NGNetworkROIsArno
data/NGNetworkROIsArno.txt
data/NGNetworkROIsArno_area_definition.txt
data/NGNetworkROIsArno_area_definition_v2.txt
data/NGNetworkROIsArno_v3.txt
data/NGNetworkROIsArno_v4.txt
data/NGNetworkROIsFULL.txt
data/asr_filter_choose_for_offile_streaming.mat
data/asr_filter_choose_for_offile_streaming2.mat
[... 157 more lines not kept]
```

Result: the fetched text is not kept.

```
# Claims for Blasing, Buder, Reiser, Nisser, Derlien & Vollmer (2022), PLoS ONE,
# doi:10.1371/journal.pone.0274994, on PhysioNet simultaneous-measurements.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9534432, JATS
# flattened to paper/10.1371-journal.pone.0274994.txt). Main text, Materials and methods,
# Results, Discussion, Tables 1 to 5 and the figure legends. No PDF was supplied. Not seen:
# Figures 1 to 5 (only their legends and the sentences that cite them), Eqs 2 to 4 (the
# Smith-Waterman scoring matrix and gap penalties, lost in the flattening), and the reference
# list (empty in the text, so references [34] for preprocessing, [43] for arrhythmia screening
# and [44] for eplimited cannot be identified). The supplement (S1 to S5 Figs) was not
# supplied. The tested numbers are all in Tables 3 to 5 and the Results text, so claims were
# written; the claims on Figure 5 and on S3 and S4 Figs note what was not seen.
#
# Code read: the paper links one repository, https://github.com/hiraethus/Needleman-Wunsch
# (commit 6688535, 2015-07-22), an R package for global Needleman-Wunsch alignment of
# character strings that the authors modified for RR intervals. It holds the unmodified base
# only: a value matrix with first row and column filled with multiples of a single gap score
# (default 0), each cell the maximum of up (gap), left (gap) and diagonal (match 1 or
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 3 5 6 7 8; do curl -sSL -m 50 -o g$i.jpg -w "$i %{http_code} %{size_download}\n" "https://www.frontiersin.org/files/Articles/520499/fnhum-14-00246-HTML/image_m/fnhum-14-00246-g00$i.jpg" & done; wait; file g*.jpg; echo $TMPDIR; cd nfb; git log --before=2020-12-31 --format='%H %ad %s' --date=short | head -40; git log --all --format= --name-only | sort -u | grep '\.\(m\|r\|R\|txt\)$' | head -120
```

**Agent calls Bash**

```bash
cd $TMPDIR/nfb; cat src/nfblab_setfields.m | head -230; cat protocols/multi_sessions/nfblab_multisession.m; grep -rniE 'nback|n-back|sart|gamma' --include=*.m --include=*.md . | head -20
```

Result: the fetched text is not kept.

```
% This function contains all the default parameters
% Use
% nfblab_process('help', true)

function g = nfblab_setfields(g, varargin)

% measure parameters
% -------------------
% allow field set to empty if they do not exist
allowedFields = { 
    'session'   'runmode'        ''     '"baseline" to record a baseline "trial" for normal feedback, "slave" when controled through TCPIP or empty to query user.';
    'session'   'warnsrate'      false  'Issue warning when actual sampling rate differs from the stream (0 or 1).';
    'session'   'fileNameAsr'    ''     'ASR file name.';
    'session'   'fileNameOut'    ''     'Name of the output Matlab file.';
    'session'   'fileNameRaw'    ''     'Name of the raw data file.';
    'session'   'fileNameAsrDefault' '' '';
    'session'   'TCPIP'          false  'Send feedback to client through TCP/IP socket (0 for false, 1 for true).';
    'session'   'TCPport'        9789   'Port to use to connect through TCP/IP.';
    'session'   'pauseSecond'    []     'Pause between each loop (to give the time for LSL to acquire data). If 0 (no pause) very small data chucks are processed, slowing down computation. Default is to calculated from sampling rate.';
    'session'   'baselineSessionDuration' 60 'Duration of baseline in second (the baseline is used to train the artifact removal ASR function).';
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re
s=open('s.xml').read()
i=s.find('Statistical results of the GLM'); t=s[i:i+12000]
print(re.sub(r'<[^>]+>',' ',t)[:3000])
for k in ['table-wrap-foot','44.62','mV']:
  for m in re.finditer(k,s): print(k, s[max(0,m.start()-200):m.start()+300]); 
E
```

```
Statistical results of the GLM analysis for the number of correct responses.      Nback-correct response   F    p   DF      Intercept  9411.69  0.0000  1    Group  0.36  0.5516  1    Condition  127.36  0.0000  2    Session  8.60  0.0037  1    Response  900.74  0.0000  2    Group∗Condition  0.84  0.4319  2    Group∗Session  0.14  0.7136  1    Condition∗Session  1.68  0.1891  2    Group∗Response  2.00  0.1582  1    Condition∗Response  17.82  0.0000  2    Session∗ Response  3.74  0.0544  1    Group∗Condition∗Session  0.05  0.9542  2    Group∗Condition∗Response  2.43  0.0904  2    Group∗Section∗Response  0.39  0.5356  1    Condition∗Section∗Response  0.19  0.8286  2    2∗ 3 ∗ 4 ∗5  1.34  0.2638  2    Subject (Group)  2.78  0.0001  22    Error    242        Significant effects were observed for the condition (1, 2, 3 back), session, and response (type of response), as expected given that there are more correct responses for 1-back than for 2-back and more correct responses for 2 back than for 3 back.        EEG Activity for the Executive Functioning Tasks  A significant increase in gamma power in the frontal midline as well as areas spanning the left temporal parietal areas were observed during the N-2 back task for the participants who received NFB ( p  &lt; 0.01;  Figure 8 ). No significant differences were observed in the sham group, and no significant interaction effects were observed between neurofeedback and sham participants. Differences in EEG activity and behavioral measures for the SART and local-global tasks were absent.    FIGURE 8   Results for Adaptive Neurofeedback (top) and sham (bottom) groups for gamma-power during the 2-back task, before (left) and after (middle) the adaptive neurofeedback sessions. The color bar on the right represents the statistical significance of the difference pre and post neurofeedback.                      Discussion  The findings from this study suggest that it is possible to train and reinforce the networks generating FMθ act
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
from PIL import Image
for i in (3,5,6,7,8):
    im=Image.open(f'g{i}.jpg').convert('RGB'); im.thumbnail((1900,1500)); im.save(f's{i}.png')" || which convert
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
cd $TMPDIR/nfb; git log --diff-filter=A --format='%h %ad' --date=short -- neurofeedback_process.m src/neurofeedback_process.m src/neurofeedback_setup.m; c=$(git log --reverse --format=%H | head -1); git ls-tree -r --name-only $c; for f in neurofeedback_setup.m; do git show $(git log --format=%h -1 --diff-filter=AM -- $f):$f | head -120; done; git show 5157f5a:nfblab_process.m 2>/dev/null | grep -n -i 'freqrange\|hamming\|log10\|theta' ; git show 5157f5a --stat | head -3; git ls-tree -r --name-only 5157f5a | grep -v liblsl | head -60
```

```
92e9f35 2017-03-25
e0337e7 2017-03-09
LICENSE
README.md
currentp = which('neurofeedback_setup');
cd(fileparts(currentp));

% start BCILAB
% ------------
if ~exist('asr_process') || ~exist('eeg_emptyset')
    if ~exist('bcilab')
        error('Cannot find BCILAB. Make sure BCILAB is in your path');
    else
        bcilab;
        close;
        cd(fileparts(currentp));
    end;
end;

% check psychopyshics toolbox
[... 109 more lines not kept]
```

**Agent**

Good: the original experiment script (March 2017) is there. I'll read its spectral section and view the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/nfb; echo "== 92e9f35 root?"; git ls-tree -r --name-only 92e9f35 | grep -v liblsl; f=$(git ls-tree -r --name-only 92e9f35 | grep 'neurofeedback_process.m'); git show 92e9f35:$f | cut -c1-220 | head -330; git log -1 --format=%H 92e9f35
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g5.jpg"
}
```

```
== 92e9f35 root?
FAQ.md
INSTALL.md
LICENSE
README.md
src/ReceiveDataInChunks.m
src/neurofeedback_baseline.m
src/neurofeedback_cleanup.m
src/neurofeedback_preprocess.m
src/neurofeedback_process.m
src/neurofeedback_setup.m
function neurofeedback_process(runtype, fileNameAsr, fileNameOut, nchans)

global serialPort;

% make sure the function can be run again
onCleanup(@() neurofeedback_cleanup);

if ~strcmpi(runtype, 'trial') && ~strcmpi(runtype, 'baseline') 
    error('Wrong run type')
[... 272 more lines not kept]
```

Result: no output.

## Prompt

[Image: original 3910x1484, displayed at 2000x759. Multiply coordinates by 1.96 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g6.jpg"
}
```

Result: no output.

**Message**

[Image: original 3643x1101, displayed at 2000x604. Multiply coordinates by 1.82 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g7.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/g8.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def betai(a,b,x,n=20000):
    # regularized via numeric integration with substitution t=x*u^2
    B=math.exp(math.lgamma(a)+math.lgamma(b)-math.lgamma(a+b)); s=0
    for i in range(n):
        u=(i+.5)/n; t=x*u**4
        s+=t**(a-1)*(1-t)**(b-1)*4*x*u**3
    return s/n/B
pF=lambda F,a,b: betai(b/2,a/2,b/(b+a*F)) if b/(b+a*F)<.9 else 1-betai(a/2,b/2,a*F/(b+a*F))
for F,a,b,p in [(.36,1,242,.5516),(.36,1,22,.5516),(8.6,1,242,.0037),(.84,2,242,.4319),(.14,1,242,.7136),(1.68,2,242,.1891),(2,1,242,.1582),(3.74,1,242,.0544),(2.43,2,242,.0904),(2.78,22,242,.0001)]: print(F,a,b,p,round(pF(F,a,b),4))
for F in (.355,.365):print(F,pF(F,1,242),pF(F,1,22))
for r2 in (.49,.14,.85):
    t=math.sqrt(r2*6/(1-r2)); print(r2,t,pF(t*t,1,6))
print('df',24*3*2*2-1-(1+2+1+1+2+1+2+1+2+1+2+2+1+2+2)-22)
E
grep -n "elsewhere\|not in the dataset" claims/braboszcz-2017.yaml | head -5; cat .github/workflows/papers.yml | grep -n claims_check | head
```

```
0.36 1 242 0.5516 0.5491
0.36 1 22 0.5516 0.5546
8.6 1 242 0.0037 0.0037
0.84 2 242 0.4319 0.433
0.14 1 242 0.7136 0.7086
1.68 2 242 0.1891 0.1885
2 1 242 0.1582 0.1586
3.74 1 242 0.0544 0.0543
2.43 2 242 0.0904 0.0902
2.78 22 242 0.0001 0.0001
0.355 0.5518531400347104 0.5573770485804427
0.365 0.5463083397406621 0.5519223084749243
0.49 2.400980191995124 0.05322374903164523
0.14 0.9883036912035246 0.3611681106066096
0.85 5.8309518948453 0.0011199801889394726
df 242
1013:    which is what "state-related" means elsewhere in the paper; (b) MED against breath focus within HYT; (c)
```

**Agent calls Bash**

```bash
cat > claims/brandmeyer-2020.yaml <<'E'
# Claims for Brandmeyer & Delorme (2020), Frontiers in Human Neuroscience 14:246, "Closed-Loop
# Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation",
# doi:10.3389/fnhum.2020.00246. Dataset OPENNEURO:ds004350.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC7344173, JATS flattened), in
# paper/10.3389-fnhum.2020.00246.txt: main text, Materials and Methods, Table 1 and the figure
# legends. The footnote of Table 1, lost in the flattening, was read in the JATS at Europe PMC. No PDF
# was supplied; Figures 5 to 8 were read as images at the publisher's site, because they print numbers
# and labels found nowhere in the text (p-values in Figure 7, the 30-45 Hz band in Figure 8). Values
# read off an image are marked so. The supplement is one video of a feedback block (Video_1.mov);
# no result rests on it and it was not viewed.
#
# Code read. https://github.com/arnodelorme/neurofeedbacklab, HEAD d15ae199 (2026-04-23), and the
# original experiment scripts at commit 92e9f350 (2017-03-25, src/neurofeedback_process.m and
# neurofeedback_setup.m). It holds the real-time acquisition and feedback program only. There is no
# code for the n-back, SART or local-global tasks, for the offline EEG processing or for any
# statistical test (the paper used Statistica, R and EEGLAB).
#
# Data the paper used. 24 right-handed healthy adults without meditation practice (12 women, mean age
# 25, SD 3), 12 in the neurofeedback group (NF) and 12 in the sham group, matched in pairs on age and
# gender; each sham participant saw the replayed feedback of the matched NF participant. Eight training
# days in two weeks, each with a 1 min start baseline, six 5 min blocks and an end baseline. EEG Biosemi,
# 2048 Hz, 64 channels on days 1 and 8 and 8 channels (Fpz, Fz, F7, F8, Cz, P7, P8, Oz) on days 2 to 7.
# On day 1 (pre, before training) and day 8 (post, after training), an executive functioning battery
# with 64-channel EEG.
#   n-back: letters A to D, 1, 2 and 3-back, 280 stimuli per condition, 1 s on and 500 ms fixation,
#     space bar on targets within 1500 ms, reaction times recorded.
#   SART: digits 0 to 9 for 400 ms, 2 s inter-stimulus interval, 250 digits, press for all but 3.
#   Local-global: H or T made of small Hs or Ts, congruent or incongruent, shown until the response,
#     4 runs of 50 trials; runs 1 and 3 attend to the large letter, runs 2 and 4 to the small letters.
#
# Where the data are. The title and description of ds004350 on the archive name the three battery
# tasks, two sessions, 24 participants. They do not name the eight days of training recordings. The
# paper's Data Availability Statement points to OpenNeuro ds001787, which the archive describes as
# another study (meditation with interruptions about every 2 minutes). So no public source is known
# here for the training recordings. Claims on training carry the default `data`, as the paper
# describes recording them. All comparisons of groups need to know who was in which group.
#
# Methods fixed by the paper, cited in the criteria.
# M1 Behaviour GLM (Results, Behavioral Results on Executive Functioning Tasks; Table 1). A general
#    linear model with group, condition (1, 2, 3-back), session (pre, post), response type (hit, true
#    negative) and all their interactions, and subject as a factor nested in group. Table 1 fixes the
#    unit: 242 error degrees of freedom are those of 24 subjects x 3 conditions x 2 sessions x 2
#    response types (288 values), one number of correct responses per cell. Response then has 1 degree
#    of freedom; Table 1 prints 2, which does not fit its own error term. Statistica was used with
#    default settings (stated for the training GLM). With complete cells all types of sums of squares
#    agree; if cells are missing, use effect-coded factors and type III sums. Threshold 0.05, the level
#    the paper uses throughout.
# M2 Battery EEG (Executive Functioning Data Processing). Average reference; 2048 to 256 Hz; 1 Hz
#    high-pass elliptic IIR filter, order 6, transition bandwidth 0.7 Hz; average reference again;
#    extended Infomax ICA with 1 to 5 eye blink, lateral eye movement and temporal muscle components
#    removed by eye per subject; 0 to 15 bad electrodes (mean 6) and bad epochs removed by hand.
# M3 Gamma test (Figure 8, image). Power in 30-45 Hz at each electrode, in dB by the scale of the
#    colour bar (33.9 to 50), pre against post within each group, by permutation with FDR correction
#    ("FDR Permutation p-value").
# M4 Training theta (Real-Time Data Processing; Statistical Analyses; Results, paragraph 1). Channel Fz,
#    1 s windows with 75% overlap, 256 Hz, 0.5 Hz high-pass, average reference of the 8 channels, ASR
#    calibrated on the day's start baseline, Hamming taper, FFT, squared amplitude at 4, 5 and 6 Hz, log,
#    then mean over the three. Averaged over each block. The 2017 script sets the band as 3.5-6.5 Hz,
#    applies no taper, and indexes the FFT without dropping DC, so that it takes the 3, 4 and 5 Hz bins.
#    The Methods are followed for the main result; the script's measure is a variant.
#
# Open details, with the readings named.
# O1 Values entering the reaction time GLM. (a) The mean log reaction time per subject, condition and
#    session, the unit Table 1 shows for correct responses; (b) single trials. The paper supports (a)
#    best. Under (a), the log may be taken (i) per trial before the mean or (ii) of the mean. The log is
#    base 10 of milliseconds, as the axis of Figure 7 (2.74 to 2.84, or 550 to 692 ms) implies. Only hits
#    have a reaction time among correct trials, so response type is not a factor.
# O2 Cleaning of reaction times. The paper states none beyond the 1500 ms limit; none is applied.
# O3 Contrasts of Figure 7. The test behind the printed p-values is not named. (a) Contrasts of the
#    GLM's cell means, with its error term; (b) t-tests, paired between sessions and independent between
#    groups, on subject means. What the error bars show (SE or confidence interval) is not stated.
# O4 SART and local-global GLMs. The factors are not listed. They are taken to be those of M1 with the
#    task's own conditions in place of n-back level. For SART correct responses, response type (press to
#    other digits, no press to 3). For local-global, (a) attended level and congruency, the two
#    conditions the Methods define; (b) attended level only.
# O5 Time range of the battery EEG. Epochs are mentioned but their limits are not given. (a) The
#    continuous recording of the 2-back blocks; (b) epochs from stimulus onset to the next stimulus
#    (0 to 1.5 s), all trials; (c) the same, correct trials only.
# O6 Spectral estimate for gamma. Not stated. Welch spectra with 1 s windows, in 10*log10, averaged over
#    30-45 Hz, is a standard choice, as is interpolating removed electrodes.
# O7 Permutation statistic and count. Not stated. A paired t statistic within group, with at least
#    2000 permutations, is a standard choice. The between-group interaction is tested on post minus pre,
#    unpaired.
# O8 Electrode and component removal were done by eye and are not listed. An automatic stand-in is an
#    assumption.
# O9 Which values the fitted line of Figure 5 uses. (a) Percent change from day 1 (legend); (b) absolute
#    change from day 1 (axis, "in mV2"; Methods, "microvolts and percent"); each on (i) log power or
#    (ii) linear power.
#
# Planned but not reported. The Methods describe repeated-measures ANOVAs of training amplitude and
# resting EEG, per-subject slopes compared by a one-tailed t-test, and a within-session block ANOVA.
# The Results give none of them, so they have no claim. The legend of Figure 5A mentions dotted
# baseline curves; the image shows only dotted regression lines.
schema_version: 2
paper: doi:10.3389/fnhum.2020.00246
claims:
- id: training-theta-group-difference
  statement: Over all training days and blocks, frontal midline theta power was significantly larger in
    the neurofeedback group (44.62 dB) than in the sham group (44.35 dB).
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1
  quote: We observed significant difference in theta between groups ... FMθ power was larger for the
    neurofeedback group [44.62 equivalent dB ... compared to the sham group [44.35 equivalent dB
  expected:
  - quantity: neurofeedback minus sham theta power (44.62 minus 44.35)
    value: 0.27
    tolerance: 0.027
    unit: dB
  criterion: Theta power at Fz as in M4, one value per subject, day (1 to 8) and block (1 to 6), in a GLM
    with group as categorical factor, day and block as continuous variables, and subject nested in group
    (Results, paragraph 1). Reproduced when the group effect has p < 0.05 with the neurofeedback group
    higher and the difference is within tolerance; partially reproduced when only the effect holds. The
    tolerance is on the difference, because 10% of a level in dB is far larger than the effect; both
    levels are reported. The paper prints no F or p. Which interactions the model holds is not stated.
    Readings are (a) main effects only; (b) all interactions of group, day and block. With subject nested
    in group, the error term for group is also open, (a) the residual or (b) subjects.
- id: training-theta-session-difference
  statement: Frontal midline theta power differed significantly between sessions, which in this
    paragraph are the six training blocks of a day.
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1
  quote: We observed significant difference in theta between groups, and significant differences in theta
    between sessions.
  criterion: The GLM of training-theta-group-difference. "Sessions" reads as (a) the six blocks of a day,
    as the same paragraph defines them ("sessions (1-6) for each day (days 1-8)"); (b) the eight training
    days, the meaning of "session (1-8)" in the Methods. Reproduced when the continuous effect has p <
    0.05 under either reading. The paper gives neither direction, F nor p; the direction is reported.
- id: fig5a-nf-theta-rises-over-days
  statement: In the neurofeedback group, the change in frontal midline theta from the first day correlates
    with training day over the eight days (r2 = 0.49, p = 0.05).
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1; Figure 5A
  quote: "Our results show a significant correlation for the neurofeedback group, while no significant
    relationship between the evolutions of FMθ for the sham group was observed (neurofeedback group: r 2 =
    0.49, t = 2.42, df = 6, p = 0.05"
  statistics:
  - test: Pearson correlation
    statistic: r2 = 0.49, t = 2.42, df = 6
    p: 0.05
    n: 8 daily group means (12 participants)
  expected:
  - quantity: r2, neurofeedback group mean against day
    value: 0.49
    tolerance: 0.049
  criterion: Theta at Fz (M4) averaged over blocks 1 to 6 of each day, as change from day 1 per
    participant, then the mean over the 12 participants (Figure 5A legend). Pearson correlation of the
    eight group means with day number, which df = 6 and the fitted line of Figure 5A fix, though the text
    calls it a correlation between the two groups. Readings of the change as in O9. The printed r2 gives p
    = 0.053, rounded to 0.05 and called significant, so p is compared at two decimals. Reproduced when,
    under one reading, r is positive, p rounds to 0.05 or less and r2 is within tolerance; partially
    reproduced when r is positive and p rounds to 0.05 or less but r2 is outside tolerance.
- id: fig5a-sham-no-theta-trend
  statement: In the sham group the change in frontal midline theta shows no significant correlation with
    training day (r2 = 0.14, t = -0.99, p = 0.36).
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1; Figure 5A
  quote: "no significant relationship between the evolutions of FMθ for the sham group was observed ...
    sham group: r 2 = 0.14, t = -0.99, df = 6, p = 0.36"
  statistics:
  - test: Pearson correlation
    statistic: r2 = 0.14, t = -0.99, df = 6
    p: 0.36
    n: 8 daily group means (12 participants)
  criterion: A claim of absence, judged on the paper's test, the Pearson correlation of
    fig5a-nf-theta-rises-over-days in the sham group, on percent change from day 1 (the legend's measure).
    Reproduced when p > 0.05 and not reproduced otherwise. The r2 and the other measures of O9 are
    reported.
- id: nonresponders-quarter
  statement: Three of the 12 neurofeedback participants (25%) were identified as non-responders, with
    theta power more than 3 standard deviations from the mean.
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1; Figure 5B
    legend
  quote: we identified 25% of real-NFB participants ( n = 3) whose total power values were greater than 3
    standard deviations from the mean
  expected:
  - quantity: non-responders in the neurofeedback group
    value: 3
    tolerance: 0
    unit: participants
  criterion: The tolerance is zero because this is a count of participants. Which values are compared
    with which mean is open. Readings are (a) each participant's total theta power against the mean and
    SD over participants (Results); (b) each participant's daily scores against the mean and SD of the
    daily scores of the group (Figure 5B legend). Under (a) within the group of 12 the count cannot be 3,
    as at most one of 12 values can lie 3 SD from their own mean. Reproduced when one reading gives
    exactly 3.
- id: fig5b-responders-theta-rises
  statement: Without the three non-responders, the correlation of theta change with training day in the
    neurofeedback group is stronger (r2 = 0.85, p = 0.001).
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1; Figure 5B
  quote: "After excluding non-responders from the NFB group, a more robust trend was observed at the group
    level (sham group: r 2 = 0.14, df = 6, p = 0.36, neurofeedback group: r 2 = 0.85, df = 6, p = 0.001"
  statistics:
  - test: Pearson correlation
    statistic: r2 = 0.85, df = 6
    p: 0.001
    n: 8 daily group means (9 participants)
  depends_on:
  - nonresponders-quarter
  expected:
  - quantity: r2, neurofeedback responders' mean against day
    value: 0.85
    tolerance: 0.085
  criterion: As fig5a-nf-theta-rises-over-days, on the participants left after nonresponders-quarter, with
    the readings of O9. Reproduced when, under one reading, r is positive, p < 0.05 and r2 is within
    tolerance and above that of all 12 participants; partially reproduced when only r2 is outside
    tolerance.
- id: fig6-nf-spectra-pre-post
  statement: In the neurofeedback group, spectral power at Fz during training differs between the first
    and the last day in theta (3.5-6.5 Hz), low alpha (9-10 Hz) and beta (12-18 Hz), and is higher on the
    last day (direction from Figure 6).
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1; Figure 6
  quote: Permutation statistics conducted on the EEG spectral power at Fz revealed significant differences
    for FMθ (3.5–6.5 Hz, p < 0.05), low alpha (9–10 Hz, p < 0.05) and beta frequencies (12–18 Hz, p < 0.05
  statistics:
  - about: theta, 3.5-6.5 Hz, day 8 against day 1
    test: permutation test
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 12 neurofeedback participants
  - about: low alpha, 9-10 Hz, day 8 against day 1
    test: permutation test
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 12 neurofeedback participants
  - about: beta, 12-18 Hz, day 8 against day 1
    test: permutation test
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 12 neurofeedback participants
  criterion: The 64-channel training recordings of days 1 and 8, blocks concatenated, 256 Hz, electrodes
    with kurtosis beyond 5 SD rejected (pop_rejchan), portions with 20-40 Hz power more than 10 dB above
    the recording's mean over 4 contiguous 0.5 s windows removed (pop_rejcont), all from Neurofeedback
    Offline Data Processing. Log power spectrum at Fz per participant, day 8 against day 1 by permutation
    with FDR correction at 0.05 (Figure 6, image). The spectral estimate and the permutation statistic
    are open (O6, O7). The FDR family is open too, with readings (a) the frequency bins drawn in Figure 6
    at Fz; (b) the three bands. Reproduced when, under one reading, all three bands hold significant
    frequencies with day 8 higher; partially reproduced when theta and one other band do, or theta alone.
- id: fig6-sham-spectra-no-change
  statement: In the sham group, spectral power at Fz does not differ significantly between the first and
    the last training day.
  source: Results, Statistical Results on Neurofeedback Effects on Amplitudes, paragraph 1; Figure 6
  quote: No significant differences were observed in the sham group.
  criterion: A claim of absence, judged on the test of fig6-nf-spectra-pre-post in the sham group, with FDR
    correction over the frequency bins of the spectrum at Fz. Reproduced when no bin has corrected p <
    0.05 and not reproduced when any does. The differences in dB in the three bands are reported.
- id: strategy-self-report
  statement: All 12 neurofeedback participants reported implementing one or more of the breath-focus
    strategies successfully, while 8 of the 12 sham participants reported that the visual feedback did not
    cohere with their perceived success.
  source: Materials and Methods, Neurofeedback Training and Its Implementation, paragraph 1
  quote: All 12 NFB participants reported successfully implementing one or more of these strategies within
    and across each session ... 8 of the 12 NFB-Sham participants reported a lack of coherence with their
    perceived successful implementation of the strategies and the feedback of the visual stimulus
  expected:
  - quantity: neurofeedback participants reporting successful implementation
    value: 12
    tolerance: 0
    unit: participants
  - quantity: sham participants reporting a lack of coherence
    value: 8
    tolerance: 0
    unit: participants
  criterion: Counts of participants from the daily question asked after training (Methods, same
    paragraph), so the tolerance is zero. Reproduced when both counts match. The wording of the question
    and how eight daily answers become one per participant are not given.
- id: fig7-nback-rt-group-session-interaction
  statement: On correct n-back trials, the change in reaction time from before to after training differs
    between the groups (a significant group by session interaction), with reaction times becoming faster in
    the neurofeedback group relative to the sham group.
  source: Results, Behavioral Results on Executive Functioning Tasks, paragraph 1; Figure 7
  quote: GLM analyses on the n-back task reaction times revealed a significant interaction effect for the
    session (pre vs. post), showing faster reaction times for correct n-back trials in the neurofeedback
    group as compared to the sham feedback group after neurofeedback training
  criterion: Log reaction times of correct responses (hits) over the 1, 2 and 3-back conditions, in the GLM
    of M1 without response type, that is group, condition, session, their interactions and subject nested
    in group. The paper prints no F or p for the interaction. Reproduced when the group by session
    interaction has p < 0.05 and the post minus pre change is lower (faster) in the neurofeedback group
    than in the sham group. Readings as in O1, no cleaning (O2); when they disagree, O1 (a) is the one the
    paper supports best.
- id: fig7-nback-rt-means
  statement: Mean log reaction times on correct n-back trials go from about 2.820 to 2.799 in the
    neurofeedback group and from about 2.786 to 2.811 in the sham group. The sham group slows
    significantly (p = .03), the speeding of the neurofeedback group is not significant (p = .07), and the
    groups differ both before (p = .004, neurofeedback slower) and after training (p = .04, neurofeedback
    faster).
  source: Figure 7
  inferred: Bar heights and p-values read from the image of Figure 7. The text and the legend state only
    the interaction, and do not say that the groups differed before training or that the sham group
    slowed.
  statistics:
  - about: neurofeedback against sham, before training
    test: not named
    p: 0.004
  - about: neurofeedback against sham, after training
    test: not named
    p: 0.04
  - about: neurofeedback group, before against after training
    test: not named
    p: 0.07
  - about: sham group, before against after training
    test: not named
    p: 0.03
  expected:
  - {quantity: neurofeedback group before training, value: 2.820, tolerance: 0.0075, unit: log10 ms}
  - {quantity: neurofeedback group after training, value: 2.799, tolerance: 0.0075, unit: log10 ms}
  - {quantity: sham group before training, value: 2.786, tolerance: 0.0075, unit: log10 ms}
  - {quantity: sham group after training, value: 2.811, tolerance: 0.0075, unit: log10 ms}
  criterion: The same reaction times as fig7-nback-rt-group-session-interaction, averaged per group and
    session. The tolerance is the error bar drawn in Figure 7, about 0.0075 in all four bars. The log base
    and unit follow from the axis (O1). Contrasts as in O3. Reproduced when, under one combination of the
    readings of O1 and O3, all four means are within tolerance and the four contrasts fall on the same
    side of p = 0.05 with the same signs. Partially reproduced when the signs of all four differences
    agree but a mean or a contrast does not.
- id: nback-2back-rt-group-difference
  statement: Reaction times on correct 2-back trials were significantly faster in the neurofeedback group
    compared with the sham group after training.
  source: Discussion, paragraph 1, and Optimizing Neurofeedback Protocols and Identifying Non-responders,
    paragraph 4
  quote: Differences in behavioral outcomes as observed by significantly faster reaction times on correct
    2-back trials in the NFB training group compared to the active controls after only eight 30-min
    sessions
  criterion: The Results report the effect over all n-back conditions and give no test for 2-back alone.
    Log reaction times of hits in the 2-back condition, per subject and session (O1, O2). Readings are (a)
    the group by session interaction of the GLM restricted to 2-back (group, session, subject nested in
    group); (b) neurofeedback against sham after training, in 2-back, as the contrasts of O3. Reproduced
    when one reading has p < 0.05 with the neurofeedback group faster, or speeding more, than the sham
    group.
- id: table1-nback-correct-condition
  statement: The number of correct n-back responses depends on memory load, with more correct responses for
    1-back than 2-back and for 2-back than 3-back.
  source: Results, Behavioral Results on Executive Functioning Tasks, paragraph 1; Table 1
  quote: For correct responses, significant effects were observed for the condition (1, 2, 3 back),
    session, and response (type of response), as expected given that there are more correct responses for
    1-back than for 2-back and more correct responses for 2 back than for 3 back
  statistics:
  - about: main effect of condition
    test: GLM
    statistic: F(2, 242) = 127.36
    p: 0
    n: 24 participants
  criterion: GLM of M1 on the number of correct responses per subject, condition, session and response type.
    Reproduced when the condition effect has p < 0.05 and the mean number of correct responses falls from
    1-back to 2-back to 3-back. The F value is reported beside the paper's.
- id: table1-nback-correct-session
  statement: The number of correct n-back responses differs between the sessions before and after training,
    over both groups.
  source: Table 1; Results, Behavioral Results on Executive Functioning Tasks, paragraph 1
  quote: For correct responses, significant effects were observed for the condition (1, 2, 3 back),
    session, and response (type of response)
  statistics:
  - about: main effect of session
    test: GLM
    statistic: F(1, 242) = 8.60
    p: 0.0037
    n: 24 participants
  criterion: Same GLM as table1-nback-correct-condition. Reproduced when the session main effect has p <
    0.05. The paper does not state the direction, which is reported.
- id: table1-nback-correct-response-type
  statement: The number of correct n-back responses depends on response type (hit or true negative), and
    the effect of memory load differs between the two types.
  source: Results, Behavioral Results on Executive Functioning Tasks, paragraph 1; Table 1
  quote: Condition by response is significant indicating an effect of the condition (1, 2, or 3 back) on
    the number of hit and true negative
  statistics:
  - about: main effect of response type
    test: GLM
    statistic: F = 900.74, printed with 2 and 242 degrees of freedom
    p: 0
    n: 24 participants
  - about: condition by response type
    test: GLM
    statistic: F(2, 242) = 17.82
    p: 0
    n: 24 participants
  criterion: Same GLM as table1-nback-correct-condition. Reproduced when the response effect and the
    condition by response interaction both have p < 0.05; partially reproduced when one does. Response has
    two levels, so 1 degree of freedom (M1).
- id: table1-nback-correct-no-group-effect
  statement: The number of correct n-back responses shows no significant effect of group and no significant
    interaction of group with session, condition or response type, so accuracy did not change differently
    in the two groups.
  source: Table 1
  inferred: Read from the rows of Table 1. No sentence states it; the Results list only the effects that
    were significant.
  statistics:
  - {about: group, test: GLM, statistic: "F(1, 242) = 0.36", p: 0.5516, n: 24 participants}
  - {about: group by condition, test: GLM, statistic: "F(2, 242) = 0.84", p: 0.4319, n: 24 participants}
  - {about: group by session, test: GLM, statistic: "F(1, 242) = 0.14", p: 0.7136, n: 24 participants}
  - {about: group by response, test: GLM, statistic: "F(1, 242) = 2.00", p: 0.1582, n: 24 participants}
  - {about: group by condition by session, test: GLM, statistic: "F(2, 242) = 0.05", p: 0.9542, n: 24 participants}
  - {about: group by condition by response, test: GLM, statistic: "F(2, 242) = 2.43", p: 0.0904, n: 24 participants}
  - {about: group by session by response, test: GLM, statistic: "F(1, 242) = 0.39", p: 0.5356, n: 24 participants}
  - {about: group by condition by session by response, test: GLM, statistic: "F(2, 242) = 1.34", p: 0.2638, n: 24 participants}
  criterion: A claim of absence, judged on the GLM of table1-nback-correct-condition at 0.05. Reproduced
    when none of the eight group terms has p < 0.05; partially reproduced when group by session, the term
    that would show a training effect, is not significant but another group term is; not reproduced when
    group by session is significant. Table 1 gives one error term, used for every effect; group tested
    against subjects nested in group is shown as a variant. Cell means by group and session are reported.
- id: sart-no-behavioural-change
  statement: Performance on the SART before and after training showed no statistically significant results.
  source: Results, Behavioral Results on Executive Functioning Tasks, paragraph 1
  quote: Analysis of the SART and the local-global tasks pre and post neurofeedback yielded no
    statistically significant results.
  criterion: A claim of absence, judged on GLMs like that of M1, as the paper says GLMs were performed on the
    number of correct responses and reaction times. Factors are group, session, their interaction and
    subject nested in group, with response type for correct responses (O4). Reaction times are log10 ms of
    correct presses to digits other than 3. "Pre and post" is taken to mean the effects of session and of
    group by session. Reproduced when none of these, for either measure, has p < 0.05; partially
    reproduced when group by session is not significant for either measure but session is for at least
    one; not reproduced when group by session is significant for either. Effect sizes are reported.
- id: localglobal-no-behavioural-change
  statement: Performance on the local-global task before and after training showed no statistically
    significant results.
  source: Results, Behavioral Results on Executive Functioning Tasks, paragraph 1
  quote: Analysis of the SART and the local-global tasks pre and post neurofeedback yielded no
    statistically significant results.
  criterion: As sart-no-behavioural-change, on the number of correct responses and on log10 reaction times
    of correct trials, with the task conditions as factors. The paper does not list them; attended level
    and congruency (O4 a) decide, as the two conditions the Methods define, and attended level alone (O4 b)
    is shown as a variant. The same rule applies to the session and group by session effects.
- id: fig8-nf-gamma-increase-2back
  statement: In the neurofeedback group, gamma power (30-45 Hz) during the 2-back task increased
    significantly from before to after training over the frontal midline and over left temporal-parietal
    areas.
  source: Results, EEG Activity for the Executive Functioning Tasks, paragraph 1; Figure 8
  quote: A significant increase in gamma power in the frontal midline as well as areas spanning the left
    temporal parietal areas were observed during the N-2 back task for the participants who received NFB (
    p < 0.01
  statistics:
  - test: permutation test
    p: 0.01
    p_relation: "<"
    corrected: FDR
    n: 12 neurofeedback participants
  criterion: EEG processed as in M2, gamma power and test as in M3, over the 64 electrodes, in the 2-back
    condition. The electrodes are not listed. Read off Figure 8, the low p-values lie at AFz and Fz on the
    midline, and at C5, C3, CP5, CP3 and TP7 on the left, with smaller spots near F5 and over the right
    parietal area. Reproduced when at least one of AFz and Fz and at least one of the five left electrodes
    show higher power after training at the threshold; partially reproduced when one region does. Readings
    for the threshold are (a) FDR-corrected p < 0.01, as text and figure together say; (b) FDR-corrected p
    < 0.05, the paper's general level, as the midline colours in Figure 8 look closer to 0.1 than to 0.01.
    Time range as in O5; O6, O7 and O8 are standard choices or assumptions. The direction is the text's;
    the maps of Figure 8 do not show it plainly, so the sign at each significant electrode is reported,
    and significant decreases do not count.
- id: fig8-sham-gamma-no-change-2back
  statement: In the sham group, gamma power during the 2-back task did not change significantly from before
    to after training.
  source: Results, EEG Activity for the Executive Functioning Tasks, paragraph 1; Figure 8
  quote: No significant differences were observed in the sham group
  criterion: A claim of absence, judged on the test of fig8-nf-gamma-increase-2back in the sham group,
    FDR-corrected over electrodes at 0.05. Reproduced when no electrode is significant and not reproduced
    when any is. Time range as in O5; if the ranges disagree, all are shown and the outcome rests on an
    assumption. The mean change at the electrodes named in that claim is reported.
- id: gamma-no-group-interaction-2back
  statement: The change in gamma power during the 2-back task did not differ significantly between the
    neurofeedback and sham groups (no significant interaction).
  source: Results, EEG Activity for the Executive Functioning Tasks, paragraph 1
  quote: no significant interaction effects were observed between neurofeedback and sham participants
  criterion: A claim of absence. Group by session interaction of 30-45 Hz power at each electrode, by the
    permutation test with FDR correction that Figure 8 names, at 0.05 (M2, M3, O5 to O8). Reproduced when
    no electrode is significant and not reproduced when any is. The difference between the groups' changes
    at the electrodes named in fig8-nf-gamma-increase-2back is reported.
- id: sart-localglobal-eeg-no-change
  statement: EEG activity during the SART and the local-global task showed no differences.
  source: Results, EEG Activity for the Executive Functioning Tasks, paragraph 1
  quote: Differences in EEG activity and behavioral measures for the SART and local-global tasks were
    absent.
  criterion: A claim of absence. The paper names neither the measure nor the contrast for these tasks. The
    only EEG test it describes for the battery is that of Figure 8, so that test decides, as an
    assumption. For each task, 30-45 Hz power at each electrode before against after training within each
    group, and the group by session interaction, by permutation with FDR correction at 0.05 (M2, M3, O6 to
    O8), over (a) the continuous task recording or (b) stimulus-locked epochs, whose limits the paper does
    not give. Reproduced when no electrode is significant in either task, and not reproduced when any is.
    The same test in theta (3.5-6.5 Hz), low alpha (9-10 Hz) and beta (12-18 Hz), the bands of the training
    analysis, is shown as a variant. The behavioural part of the sentence is covered by
    sart-no-behavioural-change and localglobal-no-behavioural-change.
E
python tools/claims_check.py claims/brandmeyer-2020.yaml paper/10.3389-fnhum.2020.00246.txt; grep -n -i 'rather\|—' claims/brandmeyer-2020.yaml
python - <<'E'
import yaml;c=yaml.safe_load(open('claims/brandmeyer-2020.yaml'))['claims']
for k in('quote','inferred','statistics','expected','criterion'):print(k,sum(k in x for x in c))
print(len(c),sum(len(x.get('statistics',[])) for x in c))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/brandmeyer-2020.yaml` with 22 claims. All 20 quotes pass the checker and the schema is valid, but the checker still exits non-zero on four values. These are the Figure 7 p-values (.004, .04, .07, .03), which are printed only in the image; I confirmed them by eye.

**Text read**
- **Paper:** the PubMed Central version of record (PMC7344173), including the Methods, Table 1 and the figure legends. I read the Table 1 footnote at Europe PMC and Figures 5 to 8 as images at the publisher's site, because no PDF was supplied.
- **Supplement:** a single video of a feedback block. No result rests on it, and I did not view it.
- **Code:** `neurofeedbacklab` at commits d15ae199 and 92e9f350. It covers real-time feedback only, with nothing for the tasks, offline EEG or statistics.

**Counts**

| Item | Claims |
|---|---|
| Total | 22 |
| With a quote | 20 |
| Marked inferred (Figure 7 values; Table 1 group terms) | 2 |
| With statistics (23 entries) | 10 |
| With expected values | 6 |
| With a criterion | 22 |

**Details left open, with the readings named**
- **Reaction time model:** subject means or single trials, and whether the log is taken before or after averaging.
- **Figure 7 contrasts:** model contrasts or t-tests. The test and the error bars are not identified.
- **SART and local-global models:** the factors are not listed. For local-global, either attended level with congruency or attended level alone.
- **2-back reaction time (Discussion only):** the group by session interaction, or the groups compared after training.
- **Gamma analysis:** continuous data or epochs, and a threshold of 0.01 or 0.05. The spectral method and permutation statistic use standard choices. Electrodes and components were removed by eye and are not listed.
- **SART and local-global EEG:** neither the measure nor the contrast is named, so the Figure 8 test is assumed.
- **Training theta:**
  - The change is in percent or absolute units, on log or linear power.
  - "Session" means block or day.
  - The model terms are not stated.
  - Non-responders are defined by total or daily scores. Three cannot arise from totals within a group of 12.
  - The set of tests for the Figure 6 FDR correction is not stated.

**Missing or inconsistent in the paper**
- **Training recordings:** the archive description of ds004350 names only the three tasks. The paper's data link, ds001787, is described there as a different study. The eight theta and spectra claims may therefore be untestable, and so may the self-report claim.
- **Missing statistics:** no F or p is given for the reaction time interaction or for the theta group and session effects.
- **Unreported analyses:** the planned repeated-measures ANOVAs and slope tests do not appear in the Results.
- **Table 1:** it prints 2 degrees of freedom for response type, but its own error term implies 1.
- **Figure 7:** the groups already differed before training (p = .004), and the neurofeedback group's own speeding was not significant (p = .07). The text mentions neither.
- **Feedback script:** it reads the 3, 4 and 5 Hz bins, not the 4, 5 and 6 Hz stated in the Methods. The criteria follow the Methods, with the script's version as a variant.

## End of run

24 turns, 4 minutes, $1.56 at API prices, result: success.
