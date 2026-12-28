# fischer-2020 · claims · run 51860476917

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; cat docs/protocol.md; cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -c docs/protocol.md claims/fouke-2025.yaml; grep -n '^#' docs/protocol.md; head -c 29000 docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 29000 claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

```
50016 docs/protocol.md
17825 claims/fouke-2025.yaml
67841 total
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
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 paper/10.7554-elife.51458.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29501 paper/10.7554-elife.51458.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +59001 paper/10.7554-elife.51458.txt | head -c 29000
```

**Agent calls Bash**

```bash
ls paper; cat tools/claims_check.py | head -80; tail -c +88001 paper/10.7554-elife.51458.txt | head -c 8000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +96001 paper/10.7554-elife.51458.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 12000; cat papers/datasets/fischer-2020.yaml; sed -n 80,200p tools/claims_check.py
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

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; echo $TMPDIR
for u in https://cdn.elifesciences.org/articles/51458/elife-51458-code1-v2.zip https://cdn.elifesciences.org/articles/51458/elife-51458-code1-v1.zip https://cdn.elifesciences.org/articles/51458/elife-51458-supp1-v2.zip https://cdn.elifesciences.org/articles/51458/elife-51458-supp1-v1.zip https://elifesciences.org/articles/51458; do curl -sSL -m 120 -o "$(basename $u)" -w "%{http_code} %{size_download} $u\n" $u; done
curl -sSL -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8" | head -c 6000; echo; curl -sSL -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.6vd388v" | head -c 6000
```

**Agent calls Bash**

```bash
curl -sSL -m 60 "https://api.elifesciences.org/articles/51458" | python3 -I -c "
import sys,json
d=json.load(sys.stdin); print(d.get('version'),d.get('versionDate')); print(json.dumps(d.get('additionalFiles'),indent=1)); print(json.dumps(d.get('dataSets'),indent=1)[:2500])"; curl -sSL -m 60 "https://api.github.com/search/repositories?q=retrosplenial+landmark" | head -c 1500
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

Got the paper's Source code 1.

**Agent calls Bash**

```bash
cd $TMPDIR/code; mkdir -p x; sha256sum elife-51458-code1-v1.zip; unzip -o -q elife-51458-code1-v1.zip -d x; find x -type f -exec wc -lc {} +; curl -sSL -m 60 -o tr.docx https://cdn.elifesciences.org/articles/51458/elife-51458-transrepform-v1.docx; unzip -p tr.docx word/document.xml | sed 's/<\/w:p>/\n/g;s/<[^>]*>//g' | grep -v '^\s*$' | head -120
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat $TMPDIR/code/x/MTH3.m; grep -n -i "github" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E' $TMPDIR/code/x/MTH3.mat
import sys
b=open(sys.argv[1],'rb').read(); print(b[:120])
E
curl -sSL -m 60 "https://api.github.com/search/repositories?q=harnett+retrosplenial" | head -c 600; curl -sSL -m 60 "https://api.github.com/search/repositories?q=user:harnettlab" | grep full_name
ls docs; grep -l "data: elsewhere" claims/*.yaml | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -sSL -m 60 "https://api.elifesciences.org/articles/51458" > a.json; python3 -I - <<'E' a.json
import json,sys,re
s=open(sys.argv[1]).read()
u=sorted(set(re.findall(r'https:[^"]*?iiif[^"]*?fig[^"]*?\.tif',s.replace('\\/','/'))))
print("\n".join(u))
open('urls.txt','w').write("\n".join(u))
E
i=0; while read u || [ -n "$u" ]; do f=$(basename "$u" .tif); curl -sSL -m 90 -o "${f##*%2F}.jpg" "$u/full/1400,/0/default.jpg"; done < urls.txt; file *.jpg
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig2-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig3-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig3-figsupp1-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig4-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig5-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig7-v1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig4-figsupp1-v1.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig1-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig2-figsupp1-v1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig6-v1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig2-figsupp2-v1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig1-figsupp1-v1.jpg"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
python3 -I - <<'E' $TMPDIR/code/a.json
import sys,re
s=open(sys.argv[1]).read()
i=s.find('resulting in a similarity index'); print(s[i:i+2600])
E
ls claims | grep -c .; grep -n "datasets\|checks:" -A3 claims/bech-2026.yaml | head; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/elife-51458-fig4-figsupp2-v1.jpg"
}
```

```
resulting in a similarity index for each trial type:", "type": "paragraph"}, {"id": "equ1", "mathml": "<math><msub><mrow><mi mathvariant=\"normal\">\u0398</mi></mrow><mrow><mi>\u03b8</mi></mrow></msub><mo>=</mo> <mi/><mfrac><mrow><msubsup><mrow><mi mathvariant=\"normal\">\u03a3</mi></mrow><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow><mi>N</mi></mrow></msubsup> <mi/><msubsup><mrow><mi>R</mi></mrow><mrow><mi>i</mi></mrow><mrow><mi>t</mi></mrow></msubsup> <mi/><msubsup><mrow><mi>R</mi></mrow><mrow><mi>i</mi></mrow><mrow><mi>\u03b8</mi></mrow></msubsup></mrow><mrow><mfenced close=\"\u2016\" open=\"\u2016\" separators=\"|\"><mrow><msup><mrow><mi mathvariant=\"bold-italic\">R</mi></mrow><mrow><mi mathvariant=\"bold-italic\">t</mi></mrow></msup></mrow></mfenced><mo>\u22c5</mo><mfenced close=\"\u2016\" open=\"\u2016\" separators=\"|\"><mrow><msup><mrow><mi mathvariant=\"bold-italic\">R</mi></mrow><mrow><mi mathvariant=\"bold-italic\">\u03b8</mi></mrow></msup></mrow></mfenced></mrow></mfrac></math>", "type": "mathml"}, {"text": "Here, <math id=\"inf1\"><mi mathvariant=\"normal\">\u0398</mi></math> is the similarity index for trial type <math id=\"inf2\"><mi>\u03b8</mi></math> (short or long). <math id=\"inf3\"><msup><mrow><mi mathvariant=\"bold-italic\">R</mi></mrow><mrow><mi mathvariant=\"bold-italic\">\u03b8</mi></mrow></msup></math> is the template vector for trial type <math id=\"inf4\"><mi>\u03b8</mi></math>, <math id=\"inf5\"><msup><mrow><mi mathvariant=\"bold-italic\">R</mi></mrow><mrow><mi mathvariant=\"bold-italic\">t</mi></mrow></msup></math> is a vector of the responses of all neurons in a given trial, and i\u2026N are the indices of all neurons of a given category. Whichever similarity index was higher for a given trial was considered the decoded trial type and compared to the trial type the animal was actually on.", "type": "paragraph"}], "id": "s4-8", "title": "Template matching decoder", "type": "section"}, {"content": [{"text": "Population plots were crea
[... 6 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/build; cat > $TMPDIR/build/b.py <<'PY'
import yaml,sys
HEAD='''# Claims for Fischer, Mojica Soto-Albors, Buck & Harnett (2020), "Representation of visual
# landmarks in retrosplenial cortex", eLife 9:e51458, tested on DRYAD:8gtht76k8.
# Text read: the version of record (PubMed Central PMC7064342, JATS XML flattened, stored
# 2026-12-20), with Results, all figure legends, the figure supplements' legends, and Materials
# and methods. The figures were read at eLife (version 1, 2020-03-10) for axes, units and panel
# values the text does not give. The paper has no supplementary text or tables.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md. The dataset's files were not looked at, only
# its title and description on Dryad.
#
# Code read: the paper's only code is eLife "Source code 1. Analysis code."
# (elife-51458-code1-v1.zip, sha256 658a447e4b55f0a158d9e432907de8bb390c103dcde44b36675ea6431157139f).
# There is no repository or commit. Despite its title it holds no analysis: MTH3.m and MTH3.mat are
# the ViRMEn program that ran the task. It fixes the track's geometry and the behaviour columns,
# and nothing about neurons, transients, alignment or statistics. The program is called "MTH3.m"
# in the criteria.
#
# Data the paper used
# - RSC imaging: GCaMP6f neurons in dysgranular RSC (A30) of expert mice, n = 7 mice, 966 neurons
#   with more than 0.5 transients/min, 491 task engaged; 15.5 or 31 Hz (one session of six planes
#   at 5.1 Hz); layer 2/3 at 130.0 +- 4.0 um and layer 5 at 327.0 +- 15.2 um. dF/F was resampled to the
#   behaviour frames.
# - Each session has virtual navigation (VR) followed by decoupled stimulus presentation (DC, "open
#   loop"), in which the corridor moves at 10 or 30 cm/s and no reward is given.
# - Behaviour: 12 expert sessions from 11 mice; inactivation: 5 VGAT-Cre mice with ChR2; the same
#   neurons imaged naive and expert: 3 other mice; V1 axons in RSC: 4 other mice, 77 axons; pupil:
#   3 mice.
# - Two trial types, short and long, interleaved. Per MTH3.m, in cm: landmark 200 to 240, reward zone
#   320 to 340 (short) and 380 to 400 (long). World 5 is the black box. The columns of a behaviour
#   file are time, position, frame interval, velocity, world, valve state (1 reward triggered by a
#   lick, 2 default reward), trial counter, licks in the frame, and wheel velocity (-1 in closed
#   loop, the animal's own speed in open loop). The trial counter also counts black box periods.
# - The figures put 0 at the landmark's CENTRE (220 cm): the landmark spans -20 to 20 and the reward
#   zones start at 100 and 160 (Figure 1C; Figure 4, figure supplement 1A). Location in the
#   criteria is on this scale.
#
# The Data availability section lists a second Dryad deposit, doi:10.5061/dryad.6vd388v ("Data from:
# Representation of Visual Landmarks in Retrosplenial Cortex"). Dryad's API did not find it on
# 2026-12-25.
#
# How the criteria name readings: where a detail is open, the first reading named, (a), is the base.
# The other readings are run one at a time from the base, all other details held at (a).
# "Reproduced", "partially reproduced" and "not reproduced" are as each criterion says. Tolerances
# are the paper's SEM where it gives one, otherwise 10% of the value, unless a criterion says why not.
#
# Places where the paper disagrees with itself (each is noted at its claim): the test for
# reconstruction error (t-test or Mann-Whitney), the p-values for successful against unsuccessful
# trials, the number of neurons (491, 367 and 418, 736), the percentage of speed-modulated neurons
# on short trials, the bars of Figure 6F against its legend, and the significance of transient
# amplitude in Figure 4L.
'''
C=[]
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
def st(p,test=None,rel=None,about=None,n=None,corr=None):
    d={}
    if about: d['about']=about
    if test: d['test']=test
    d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if n: d['n']=n
    return d
def c(id,statement,source,quote,criterion,expected=None,stats=None,dep=None):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if stats: d['statistics']=stats
    if expected: d['expected']=expected
    d['criterion']=criterion
    if dep: d['depends_on']=dep
    d={k:(' '.join(v.split()) if isinstance(v,str) else v) for k,v in d.items()}
    C.append(d)

R1='Results, An RSC-dependent visual landmark navigation task, '
R2='Results, Trial onset, landmark, and reward encoding neurons in RSC, '
R3='Results, Landmarks anchor the representation of space in RSC, paragraph 1'
R4='Results, Active task execution sharpens spatial tuning, paragraph 1'
R5='Results, Nonlinear integration of visual and motor inputs in RSC, '
R6='Results, Changes in spatial encoding after task acquisition, paragraph 1'
R7='Results, V1 inputs to RSC represent task features, paragraph 1'

c('default-reward-fraction','In trained animals only a small fraction of trials, 14.24 ± 2.65% (mean ± SEM), ended in a default reward given for passing the reward zone without licking.',
R1+'paragraph 1','constituted only a small fraction of trials in trained animals (mean ± SEM: 14.24 ± 2.65% of trials, n = 12 sessions, 11 mice)',
'''Per expert session, the percentage of trials whose reward was a default reward (valve state 2 in MTH3.m) out of all trials that ended in a reward, short and long pooled; then the mean over sessions. Reproduced when the mean is within tolerance.''',
[e('mean percentage of default reward trials per session',14.24,2.65,'%')])

c('licking-spatially-modulated','The licking of expert animals is significantly modulated by space (spatial modulation z-score 13.48 ± 1.23, mean ± SEM).',
R1+'paragraph 1; Figure 1, figure supplement 1F','Licking behavior of expert animals was significantly spatially modulated (mean ± SEM: 13.48 ± 1.23, n = 12 session, 11 mice)',
'''Per expert session, as in the Methods (Behavioral task design and training): the locations of the licks in each trial are rotated by a random amount, the fraction of trials with at least one lick inside the reward zone is recomputed, and this is repeated 1000 times. The score is the actual fraction minus the shuffled mean, over the shuffled standard deviation. A session is modulated when its score exceeds 3 (the dashed line of Figure 1, figure supplement 1E and F). The span over which licks are rotated is open. Readings are (a) from the trial's start to the end of the reward zone of its trial type; (b) from the trial's start to the position where it ended. Reproduced when every session's score exceeds 3 and the mean is within tolerance; partially reproduced when the mean score exceeds 3 but is out of tolerance.''',
[e('mean spatial modulation z-score',13.48,1.23)])

c('task-score-expert','Expert mice lick first at different places on short and long trials; the difference, the task score, is 34.2 ± 5.47 cm (mean ± SEM).',
R1+'paragraph 2; Figure 1D','expressed as a ‘task score’ (mean ± SEM of n = 12 recording sessions: 34.2 ± 5.47 cm)',
'''Per session, the median location of the first lick on long trials minus that on short trials (Results; Figure 1D labels the points as medians, while its legend says averaged across trials, so the mean is shown as a variant). Which lick is the first is open. Readings are (a) the first lick of the trial wherever it falls, as in Figure 1, figure supplement 1L, where first licks before the landmark are plotted; (b) the first lick after the landmark, as the axis of its panels B and D, which starts at 20 cm, suggests. Trials without a lick have no first lick and are left out. Reproduced when the mean over sessions is within tolerance; partially reproduced when it is out of tolerance but above zero in every session.''',
[e('mean task score',34.2,5.47,'cm')])

c('training-sessions','Mice needed 32.3 ± 3.6 training sessions to learn to locate the reward zones from the visual cues.',
R1+'paragraph 1; Figure 1C','Mice learned to use the visual cues to locate the reward zones along the corridor ( Figure 1C , mean 32.3 ± 3.6 training sessions for n = 10 mice)',
'''The number of training sessions per mouse up to expert level, averaged over mice. The paper gives no numeric threshold for expert; the Methods say training went on until licking indicated that mice used the landmark. The count therefore needs the training record or a session number in the data. Reproduced when the mean is within tolerance.''',
[e('mean number of training sessions',32.3,3.6,'sessions')])

c('first-lick-independent-of-start','Where a trial starts does not determine where the animal first licks: the slope of first lick location on start location is near zero (0.13 ± 0.043, mean ± SEM).',
R1+'paragraph 2; Figure 1E','evaluated the linear regression coefficient showing no dependence of first lick on trial start location (mean ± SEM of slope: 0.13 ± 0.043W, n = 12 sessions)',
'''Per session, a linear regression of first lick location on trial start location over trials. Following Figure 1E, short and long trials are fitted together, with first lick locations centred on their mean; as both trial types scatter around zero there, the mean is taken per trial type. The first lick is read as in task-score-expert, (a) and (b). The paper names no test over sessions. Reproduced when the mean slope is within tolerance. The per-session regression p-values are reported (Figure 1E prints 0.7 for its example).''',
[e('mean regression slope over sessions',0.13,0.043)])

c('running-speed-short-long','Mean running speed does not differ between short and long trials.',
'Figure 1, figure supplement 1G','Mean running speed on short and long trials for all recording sessions (Wilcoxon signed-rank test: p>0.05)',
'''A claim of absence, judged on the paper's test. Per recording session, the mean running speed on the track (black box left out) on short and on long trials; a Wilcoxon signed-rank test across sessions (panel J gives n = 13). Reproduced when p > 0.05, not reproduced otherwise; the mean difference is reported either way.''',
stats=[st(0.05,'Wilcoxon signed-rank test','>',n='13 recording sessions (panel J)')])

O='expert VGAT-Cre mice expressing ChR2 in RSC'
c('fig1f-inactivation-task-score','Suppressing RSC with light in VGAT-Cre mice lowers the task score (43.7 ± 7.4 cm with the masking light only, 24.3 ± 6.2 cm with stimulation).',
R1+'paragraph 3; Figure 1F','Task scores on trials with stimulation was significantly lower compared to trials where only the masking light was shown within the same session (43.7 ± 7.4 cm vs. 24.3 ± 6.2 cm, n = 5 mice, paired t-test: p = 0.003',
'''In sessions of '''+O+''', the task score as in task-score-expert, computed apart for mask only and mask plus stimulation trials of the same session; a paired t-test over the 5 mice. Reproduced when the score is lower with stimulation at p < 0.05 and both means are within tolerance; partially reproduced when only the test holds.''',
[e('task score, mask only',43.7,7.4,'cm'),e('task score, mask and stimulation',24.3,6.2,'cm')],
[st(0.003,'paired t-test',n='5 mice')])

c('inactivation-success-unchanged','Suppressing RSC does not change the fraction of successful trials (7.5 ± 2.0% with the mask only, 6.7 ± 1.9% with stimulation).',
R1+'paragraph 3','The fraction of successful trials, in contrast, was not significantly different in the mask only and stim condition (mask: 7.5 ± 2.0%, stim: 6.7 ± 1.9%, paired t-test: p=0.61)',
'''A claim of absence, judged on the paper's paired t-test over the 5 inactivation mice, on the fraction of trials in which the animal triggered the reward by licking (valve state 1 in MTH3.m). Reproduced when p >= 0.05, not reproduced otherwise. The printed percentages are far below what successful trials would give in animals with about 14% default rewards, so they are compared under two readings, (a) lick-triggered trials and (b) trials ending in a default reward; the two fractions sum to one, so the test is the same. The match to the values is reported and does not decide the outcome.''',
[e('mean fraction, mask only',7.5,2.0,'%'),e('mean fraction, mask and stimulation',6.7,1.9,'%')],
[st(0.61,'paired t-test',n='5 mice')])

c('inactivation-speed-licks-unchanged','Suppressing RSC changes neither running speed nor the number of licks per trial.',
'Methods, Optogenetic inactivation experiment, paragraph 1; Figure 1, figure supplement 1H, I and P','No difference was found in mean running speed or licks per trial when the stimulation light on compared to when only the masking stimulus was shown',
'''A claim of absence. Per mouse, mean running speed and mean licks per trial on mask only and on mask plus stimulation trials (panels H and I), each with a Wilcoxon signed-rank test (panel G's test, which panel H's legend says it repeats; the legend names none for panel I, where the same test is used). Panel P's Kolmogorov-Smirnov test compares the normalised cumulative distributions of speed in the two conditions, for short and for long trials. Reproduced when none has p < 0.05, not reproduced when any does.''',
stats=[st(1.0,'K-S test',about='distribution of running speed, short trials'),st(1.0,'K-S test',about='distribution of running speed, long trials')])

c('inactivation-label-shuffle','During inactivation sessions the task scores, with and without stimulation, are still higher than expected if trial types were confused.',
'Figure 1, figure supplement 1Q','We found a significant difference between the shuffled and actual task scores (One-way ANOVA p<0.0001, tukey post-hoc test)',
'''Per mouse and condition (mask only, mask plus stimulation), the short and long labels are randomly reassigned over trials 1000 times and the task score recomputed; the mean of the 1000 is the shuffled score. A one-way ANOVA over the four groups of the panel (shuffled and actual, by condition), then Tukey's test. Reproduced when the ANOVA has p < 0.05 and the actual score exceeds the shuffled one in both conditions at Tukey p < 0.05; partially reproduced when that holds in one condition.''',
stats=[st(0.0001,'one-way ANOVA','<',n='5 mice')],dep=['fig1f-inactivation-task-score'])

c('task-engaged-neurons','Of 966 active RSC neurons recorded in 7 mice, 491 are task engaged; on average 120.0 ± 17.56 neurons were recorded per mouse.',
R2+'paragraph 1; Methods, Neuron and axonal bouton classification','GCaMP signals of all active neurons (>0.5 transients/min, n = 966) were tested for significant peaks of their mean response above a shuffled distribution ... and for transients on at least 25% of trials. The calcium traces of individual neurons that met these criteria (n = 491)',
'''This claim fixes the selection the others use. ACTIVE neurons have more than 0.5 transients/min, a transient being dF/F above six standard deviations for at least 500 ms (Methods, Image processing). What the standard deviation is taken over is open: (a) the neuron's baseline, the data points at or below the 70th percentile (Methods, Activity during decoupled stimulus presentation), above the baseline's mean; (b) its whole trace, above zero.
TASK ENGAGED neurons (Methods, Neuron and axonal bouton classification), tested apart for short and long trials, meet three conditions. (1) dF/F exceeds three standard deviations of the neuron's overall activity on at least 25% of trials. (2) The trial-averaged trace peaks at a z-score above 3 against 500 random rotations of dF/F relative to behaviour. (3) The averaged trace's maximum minus minimum exceeds 0.2 dF/F. Averages use only bins where at least 50% of trials are present.
Traces are aligned in time (Figure 2B's scale bars; the Methods single out Figure 4C and D as using space), a bin being one frame, to trial onset, to the landmark's centre (Figure 2A), and to reward.
Open details are the threshold in (1), (a) mean plus three standard deviations or (b) three standard deviations; the z-score in (2), (a) the peak against the peaks of the 500 rotated averages or (b) against all values of those averages; which alignment must pass, (a) any of the three or (b) the one with the largest peak; the reward point, (a) the time the reward was given or (b) entry into the reward zone; the end of a trial, (a) leaving the track or (b) the end of the black box that follows. The total counts neurons engaged on short or long trials.
Reproduced when the active and engaged counts are within tolerance under one combination; partially reproduced when the engaged share of active neurons is within 10% of 491/966 (50.8%) but the counts are not. The neurons per mouse are reported; 7 times 120.0 is 840, not 966, so sessions, planes or silent neurons are counted in a way the paper does not state.''',
[e('active neurons',966,96.6,'neurons'),e('task engaged neurons',491,49.1,'neurons'),e('mean neurons recorded per mouse',120.0,17.56,'neurons')])

c('fig2cd-landmark-aligned-majority','Most task engaged neurons respond best when aligned to the landmark (22.3% of active neurons), more than to the reward (11.6%) or trial onset (5.6%), on short and on long trials.',
R2+'paragraph 1; Figure 2C and 2D','The majority of RSC neurons found to be task engaged were aligned to the visual landmark ( Figure 2C , n = 55 short trial onset and 62 long trial onset, 206 and 235 landmark, 101 and 118 reward neurons, respectively; seven mice; mean ± SEM fractions of aligned neurons: trial onset: 5.6 ± 0.3%, landmark: 22.3 ± 1.6%, reward: 11.6 ± 0.7%',
'''Each engaged neuron of task-engaged-neurons is assigned, apart for short and long trials, to the alignment point with the largest peak of its trial-averaged trace (Methods). Fractions are of the active neurons (Methods), per mouse. The three printed fractions equal the average, over the two trial types, of the per-mouse means plotted in Figure 2C and 2D, and are computed so. Their printed SEMs then reflect two trial types and not mice, so the tolerance is 10% of each value. A one-way ANOVA over the three categories per trial type, on per-mouse fractions, then Tukey's HSD (the paper adds a Bonferroni correction). Reproduced when, for both trial types, the ANOVA has p < 0.05, landmark exceeds onset and reward at p < 0.05, and landmark neurons are more than half of the engaged ones, and the three fractions are within tolerance; partially reproduced when landmark is the largest category on both trial types but another part fails.''',
[e('trial onset neurons, percentage of active neurons',5.6,0.56,'%'),e('landmark neurons, percentage of active neurons',22.3,2.23,'%'),e('reward neurons, percentage of active neurons',11.6,1.16,'%')],
[st(0.0023,'one-way ANOVA',about='alignment categories, short trials',n='7 mice'),st(0.001,'one-way ANOVA','<',about='alignment categories, long trials',n='7 mice')],
['task-engaged-neurons'])

c('single-peak-neurons','The vast majority of neurons have a single peak of activity in the task.',
R2+'paragraph 1','The vast majority of neurons showed a single peak of activity in our task',
'''The paper gives no definition of a peak, no count and no proportion, and its code holds none. The only event threshold the paper defines on activity along the track is that of the transients (fig4j-jitter), and on an average trace the peak-to-trough height of 0.2 dF/F (task-engaged-neurons). Readings, on the trial-averaged activity of each engaged neuron in 5 cm bins, are (a) a peak is a local maximum rising at least 0.2 dF/F above the troughs on both sides; (b) a peak is a separate run of bins above half of the neuron's maximum. Neither is the paper's, and an outcome rests on an assumption. Reproduced when more than half of the engaged neurons have one peak under both, with the proportion reported.''',
dep=['task-engaged-neurons'])

c('fig2f-peaks-away-from-anchor','A neuron best aligned to the landmark need not peak at the landmark; the peaks of landmark neurons spread along the track, up to the reward zone.',
R2+'paragraph 1; Figure 2F','The peak response of a given neuron did not necessarily need to happen directly at a given alignment point, but could also occur at some distance from it',
'''For each landmark-aligned neuron, the distance in cm from the landmark's centre to its peak, with trials aligned in space (Figure 2F). What the peak is, is open between the legend and the text: (a) the mean distance of the neuron's transient peaks (Figure 2F legend), transients as in fig4j-jitter; (b) the peak of its mean trace. Reproduced when landmark neurons peak both before the landmark's near edge (below -20 cm) and after its far edge (above 20 cm), as the histogram shows. The distributions for onset and reward neurons are reported.''',
dep=['fig2cd-landmark-aligned-majority'])

S='trials whose reward the animal triggered by licking (successful) against trials that ended in the default reward (unsuccessful)'
c('trial-outcome-amplitude','Transient amplitude does not differ between successful trials (1.79 ± 0.09 ∆F/F) and unsuccessful ones (1.69 ± 0.09 ∆F/F).',
R2+'paragraph 2','mean amplitude on successful trials: 1.79 ± 0.09 ∆F/F, unsuccessful trials: 1.69 ± 0.09 ∆F/F, n = 241 neurons, paired t-test: p=0.9',
'''A claim of absence, judged on the paper's paired t-test over neurons. Engaged neurons, in sessions with both kinds of trial on the short or on the long track; '''+S+'''. Amplitude is the mean peak dF/F of the neuron's transients in each kind of trial, transients as in fig4j-jitter. Reproduced when p >= 0.05, not reproduced otherwise; the values are reported against the expected ones. The p-values printed for amplitude (0.9, for means that differ) and robustness (0.07, for equal means) may have been exchanged; this does not affect the criterion.''',
[e('mean amplitude, successful trials',1.79,0.09,'dF/F'),e('mean amplitude, unsuccessful trials',1.69,0.09,'dF/F')],
[st(0.9,'paired t-test',n='241 neurons')],['task-engaged-neurons'])

c('trial-outcome-robustness','The probability of a transient does not differ between successful and unsuccessful trials (0.61 for both).',
R2+'paragraph 2','Mean robustness on successful trials: 0.61 ± 0.02, unsuccessful trials: 0.61 ± 0.09, n = 210 neurons, paired t-test: p=0.07',
'''A claim of absence, judged on the paper's paired t-test over neurons. Neurons, sessions and trials as in trial-outcome-amplitude. Robustness is the fraction of trials with a transient. Reproduced when p >= 0.05, not reproduced otherwise; the values are reported against the expected ones.''',
[e('mean robustness, successful trials',0.61,0.02),e('mean robustness, unsuccessful trials',0.61,0.09)],
[st(0.07,'paired t-test',n='210 neurons')],['task-engaged-neurons'])

c('accuracy-modulated-subset','A subset of neurons (21.6%) changes its activity by more than 0.5 ∆F/F between the most and least accurate quarter of trials, some upwards and some downwards.',
R2+'paragraph 2; Figure 4, figure supplement 1C and 1D','A subset (21.6%) changed their activity by >0.5 ∆F/F. These changes were bidirectional: some neurons increased their activity while others decreased their activity based on how well an animal predicted the location of a reward',
'''Within a session and trial type, trials are ranked by the distance from the first lick to the start of the reward zone; the nearest 25% are the most accurate and the farthest 25% the least (Results). For each task active neuron and trial type (the legend's 736 exceeds the 491 engaged neurons, and the panel plots short and long apart), the change is the difference in amplitude between the two sets. Amplitude is open: (a) the peak of the mean trace, as the red lines of panel C mark; (b) the mean transient amplitude, which the legend's t-test uses. Reproduced when the percentage with a change above 0.5 dF/F in size is within tolerance and both signs occur; partially reproduced when both signs occur but the percentage is out of tolerance. The number significant by a two-tailed t-test on transient amplitudes (28 in the legend) is reported.''',
[e('percentage of neurons with a change above 0.5 dF/F',21.6,2.16,'%')],dep=['task-engaged-neurons'])

c('fig2e-landmark-decoding','Trial type is decoded better from landmark neurons (median 82.56% correct) than from trial onset neurons (53.44%) or reward neurons (62.1%).',
R2+'paragraph 2; Figure 2E','While trial onset or reward-aligned neurons provided only chance level decoding or slightly better (trial onset: median 53.44% correct; reward: 62.1%), trial type decoding by landmark neurons was significantly higher (82.56%, Kruskal-Wallis test p=0.015',
'''The template matching decoder of the Methods, per animal and neuron category. The template for a trial type is the vector of mean responses over all its trials in the session, the decoded trial included, as written. A trial is given the type whose template has the larger similarity, the dot product of trial and template vectors divided by the product of their norms. A neuron belongs to a category when so classified on at least one trial type, as the Methods state for landmark neurons in the selectivity index. A neuron's response in one trial is not defined: (a) its mean dF/F over the track; (b) its peak dF/F on the track. A Kruskal-Wallis test over the three categories on per-animal percentages, then Mann-Whitney U tests with Bonferroni correction. Figure 2E marks landmark against onset as significant (*) and landmark against reward as not (n.s.), while the text can be read as landmark above both. Reproduced when the Kruskal-Wallis test and landmark against onset have p < 0.05, landmark has the highest median, and the medians are within tolerance; partially reproduced when landmark has the highest median but a test or a value fails. A leave-one-out template is shown as a variant.''',
[e('median correct, trial onset neurons',53.44,5.344,'%'),e('median correct, landmark neurons',82.56,8.256,'%'),e('median correct, reward neurons',62.1,6.21,'%')],
[st(0.015,'Kruskal-Wallis test',n='7 mice')],['fig2cd-landmark-aligned-majority'])

c('layer5-fewer-landmark-neurons','Trial onset, landmark and reward neurons occur in layer 2/3 and layer 5, but layer 5 has significantly fewer landmark neurons.',
R2+'paragraph 3; Figure 2, figure supplement 1B and 1C','However, L5 contained substantially fewer landmark neurons',
'''Recordings are split into layer 2/3 (mean depth 130.0 um) and layer 5 (mean 327.0 um; layer 5 starts at 300 um) by recording depth (Methods, Laminar analysis). Categories as in fig2cd-landmark-aligned-majority, as fractions of active neurons. The expected fractions are computed from the counts printed in the figure supplement (layer 2/3, 115 of 386 and 123 of 386; layer 5, 91 of 623 and 113 of 621). The paper does not say what the one-way ANOVA's groups and units are. Readings are (a) per-recording fractions, grouped by layer and category, short and long trials together; (b) the same with trial types tested apart. Tukey's HSD follows. Reproduced when all three categories occur in both layers and the landmark fraction is lower in layer 5 at p < 0.05; partially reproduced when it is lower on both trial types without significance. The match to the expected fractions is reported.''',
[e('landmark neurons, layer 2/3, short trials',0.298,0.0298,'fraction'),e('landmark neurons, layer 2/3, long trials',0.319,0.0319,'fraction'),e('landmark neurons, layer 5, short trials',0.146,0.0146,'fraction'),e('landmark neurons, layer 5, long trials',0.182,0.0182,'fraction')],
[st(1e-8,'one-way ANOVA','<',corr='Tukey HSD post-hoc test with Bonferroni correction')],['fig2cd-landmark-aligned-majority'])

c('layers-similar-selectivity','Landmark selectivity is broadly similar in layer 2/3 and layer 5.',
'Figure 2, figure supplement 1D','Landmark selectivity is broadly similar between layers',
'''The landmark selectivity index of fig2h-landmark-selectivity, for the landmark neurons of each layer. The paper names no test or measure of similarity, only two histograms on -1 to 1. Similarity is judged as the panel shows it: both distributions have their highest bin next to zero, with the panel's bins (twelve of equal width from -1 to 1). Reproduced when that holds for both layers. The two medians and spreads are reported.''',
dep=['fig2h-landmark-selectivity','layer5-fewer-landmark-neurons'])

c('layers-synchronous-transients','In layer 2/3 and layer 5 neurons recorded simultaneously, transient width, amplitude spread and area are broadly similar and only peak ∆F/F differs.',
'Figure 2, figure supplement 2C','Full width at half maximum (FWHM), Q1-Q3 quartile coefficient of peak amplitudes, and area under the curve (AUC) were broadly similar. Only peak ∆F/F differed between layers',
'''Three sessions from three mice with both layers imaged at once. For each neuron, its transients' mean full width at half maximum, mean peak dF/F and mean area, and the quartile coefficient of its peak amplitudes, (Q3 - Q1)/(Q3 + Q1). The paper names no test. The claim says which measure differs most, so it is judged on the separation of the cumulative distributions in the panel's insets (their largest vertical distance). Reproduced when peak dF/F separates the layers more than each of the other three, with layer 2/3 higher; not reproduced otherwise.''',
dep=['task-engaged-neurons'])

c('layers-asynchronous-transients','Transient properties of neurons recorded in separate sessions are broadly similar to those of the simultaneously recorded ones; only the area under the curve differs.',
'Figure 2, figure supplement 2D','Properties for synchronously and asynchronously recorded neurons are broadly similar; only AUC differs',
'''The four measures of layers-synchronous-transients, for 7 sessions from five animals with one layer imaged at a time, against the simultaneously recorded neurons, within each layer. The paper names no test. Judged on the largest vertical distance between cumulative distributions, as there. Reproduced when the area separates the two sets of recordings more than each of the other three measures; whether this must hold in each layer is open, (a) both layers pooled or (b) each layer.''',
dep=['layers-synchronous-transients'])

c('fig2h-landmark-selectivity','Few landmark neurons are tuned to the identity of the landmark; the selectivity index has a single-peaked distribution around zero.',
R2+'paragraph 4; Figure 2H','Only a small number of neurons were found to be tuned to landmark identity ( Figure 2H ), with most neurons showing no specific preference',
'''For neurons classified as landmark aligned on at least one trial type (Methods), LMI = (short - long)/(short + long), from the peak of the landmark-aligned mean response on each trial type. The paper gives no cut-off for tuned. It is judged as Figure 2H shows it, in twelve equal bins from -1 to 1. Reproduced when the highest bin adjoins zero, there is no second peak as high as half of it, and more than half of the neurons lie within the four bins around zero (an absolute index up to 1/3); partially reproduced when only the first of these holds. The number of neurons beyond 0.5 is reported.''',
dep=['fig2cd-landmark-aligned-majority'])

c('onset-reward-no-trial-type-selectivity','Trial onset and reward neurons, like landmark neurons, show no selectivity for trial type.',
R2+'paragraph 4; Figure 3, figure supplement 1E','Similarly, trial onset neurons and reward neurons did not show trial type selectivity',
'''The index of fig2h-landmark-selectivity, (short - long)/(short + long), for neurons aligned to trial onset and to reward on at least one trial type, from peak responses at the neuron's own alignment point. The paper names no test or cut-off. Judged as in fig2h-landmark-selectivity, for each category apart, on the twelve bins of the panel. Reproduced when both categories have more than half of their neurons at an absolute index up to 1/3; partially reproduced when one has.''',
dep=['fig2cd-landmark-aligned-majority'])

PV='''fig3h-landmark-lower-error'''
c('fig3h-landmark-lower-error','The animal’s location is reconstructed from population activity with less error when activity is aligned to the landmark than to trial onset (3.7 against 5.27 cm on short trials, 3.23 against 5.26 cm on long trials).',
R3+'; Figure 3H; Methods, Population plot and population vector analysis','We observed a significantly lower location reconstruction error when neural activity was aligned to landmarks, rather than trial onset ( Figure 3H , mean ± SEM: 3.7 ± 0.61 vs. 5.27 ± 0.56 short trials; 3.23 ± 0.48 vs. 5.26 ± 0.42, unpaired, 2-tailed t-test: p<0.016 (short), p<0.001 (long))',
'''This claim fixes the population vector method. Neurons are those engaged on the trial type (367 short and 418 long in Figure 3A and 3D), pooled over mice. Activity is averaged in 5 cm bins. The first bin starts 100 cm before the landmark (Methods), which is -120 cm from its centre, the figure's left edge. For onset alignment, position is the distance from the trial's start. Half of the trials are drawn at random for one vector and the other half for the second. Each neuron's activity is scaled by its peak bin to range from 0 to 1. The Pearson correlation is taken across neurons between every bin of one vector and every bin of the other. The error of a row is the distance in cm (Figure 3H's axis) from its highest correlation to the true bin. All is repeated for 10 random splits and averaged per bin.
Open are the end of the maps, (a) the last bin present in at least 50% of trials, (b) 110 cm (short) and 170 cm (long), the approximate right edges in Figure 3A and 3D, with onset maps of the same length; and the scaling, (a) subtract the minimum and divide by the range, (b) divide by the peak only.
The test is over spatial bins, the unit for which the Methods give the averaged error. The Results name an unpaired two-tailed t-test, the legend a Mann-Whitney U test with p < 0.05 and p < 0.001; the t-test decides and the other is shown. Reproduced when landmark alignment has the lower error at p < 0.05 on both trial types and the four means are within tolerance; partially reproduced when it is lower on both trial types but another part fails.''',
[e('error, short trials, landmark aligned',3.7,0.61,'cm'),e('error, short trials, onset aligned',5.27,0.56,'cm'),e('error, long trials, landmark aligned',3.23,0.48,'cm'),e('error, long trials, onset aligned',5.26,0.42,'cm')],
[st(0.016,'unpaired two-tailed t-test','<',about='landmark against onset alignment, short trials'),st(0.001,'unpaired two-tailed t-test','<',about='landmark against onset alignment, long trials'),st(0.05,'Mann-Whitney U','<',about='short trials, as the Figure 3H legend gives it'),st(0.001,'Mann-Whitney U','<',about='long trials, as the Figure 3H legend gives it')],
['task-engaged-neurons'])

c('fig3g-code-sharpens-at-landmark','The spatial code is sharpest at the landmark: the population correlation at the animal’s true location rises as it nears the landmark and stays raised until the reward.',
R3+'; Figure 3C, 3F and 3G','The cross-correlation at the animal’s true location (i.e. along the diagonal from top left to bottom right) significantly increases as the animal approaches the landmark and remains elevated until it reaches the reward',
'''The diagonal of the landmark-aligned correlation matrix of '''+PV+''', short and long trials. The text says significantly but names no test. The three places compared are those of the slices in Figure 3C and 3F, early on the track (near -110 cm), at the landmark (0) and at the start of the reward zone (100 or 160 cm). Reproduced when, on both trial types, the diagonal is higher at the landmark than early, every bin from the landmark to the reward zone is above the early value, and the maximum lies within the landmark's extent (-20 to 20 cm); partially reproduced when the first two hold but the maximum is elsewhere.''',
dep=[PV])

c('fig3-tiling','Task engaged neurons tile the track largely evenly from trial onset to reward.',
R3+'; Figure 3A and 3D','We found largely even tiling of space from the trial onset until reward',
'''For each neuron of '''+PV+''', the location of its peak bin, landmark aligned, from half of the trials. The paper gives no measure of evenness. Judged as Figure 3A and 3D show it: reproduced when every stretch of 20 cm (the length of the reward zone, used here as a coarse grid because the paper gives none) between -120 cm and the reward zone holds peaks of some neurons on both trial types. The distribution of peaks is reported.''',
dep=[PV])

c('fig3s1c-most-neurons-both-tracks','Most neurons are active on both the short and the long track; few are active on only one.',
R3+'; Figure 3, figure supplement 1C','The majority of neurons is active on both tracks with only a small fraction being active on exclusively one or the other',
'''Neurons engaged on short trials, on long trials and on both, by task-engaged-neurons. The panel gives 309 on both, 84 on short only and 142 on long only, so 57.8% of 535; these do not sum to the 491 engaged neurons of the text, nor to the 367 and 418 of panels A and B. Reproduced when more than half of the engaged neurons are engaged on both and the share is within tolerance; partially reproduced when they are the largest of the three groups.''',
[e('share of engaged neurons engaged on both tracks',57.8,5.78,'%')],dep=['task-engaged-neurons'])

c('fig3s1d-error-same-opposite-track','Location is reconstructed about as well when short or long track neurons are used on the opposite track as on their own.',
R3+'; Figure 3, figure supplement 1D','slightly, but not significantly larger compared to the same track (mean reconstruction error short/short : 3.04 ± 0.55, error short/long : 3.75 ± 3.75; error long/long : 2.93 ± 0.44, error long/short : 4.22 ± 0.65; unpaired t-test short track active neurons: p=0.39, long track active neurons: p=0.1)',
'''A claim of absence, judged on the paper's unpaired t-tests over spatial bins. Reconstruction error as in '''+PV+''', landmark aligned, for short track neurons within short trials against short with long trials, and for long track neurons within long trials against long with short trials, over the bins the two tracks share (panels A and B, right). Reproduced when both p-values are at least 0.05; not reproduced when either is below. The means are reported against the expected ones. The SEM printed for short/long, 3.75, repeats the mean and looks like a misprint (the panel's bar is near 0.6), so 10% is used there.''',
[e('error, short neurons, short track',3.04,0.55,'cm'),e('error, short neurons, long track',3.75,0.375,'cm'),e('error, long neurons, long track',2.93,0.44,'cm'),e('error, long neurons, short track',4.22,0.65,'cm')],
[st(0.39,'unpaired t-test',about='short track active neurons'),st(0.1,'unpaired t-test',about='long track active neurons')],[PV])

c('fig4c-decoupled-lower-response','Responses of task engaged neurons are smaller during decoupled stimulus presentation than during virtual navigation (normalized means 0.059 and 0.17).',
R4+'; Figure 4C','We found a significant decrease in neuronal responses in this condition ( Figure 4B and C , mean ± SEM VR: 0.17 ± 0.005, mean decoupled: 0.059 ± 0.004, paired, two-tailed t-test: p<0.001)',
'''This claim fixes the decoupled response. Trials are aligned in space to the neuron's preferred alignment point in VR; the VR response is the peak of its mean trace, and the decoupled response the peak of the decoupled mean trace within 20 cm either side of that place (Methods, Activity during decoupled stimulus presentation). A neuron engaged on both trial types gives two points, as Figure 4C plots short and long apart. The axes are labelled normalized, and the paper does not say to what. The normalisation of the population plots cannot be meant, as it would set every VR value to 1. Raw dF/F is therefore used, the printed means are not expected values, and only their direction and test are judged. Reproduced when the decoupled response is lower at p < 0.05 by the paired two-tailed t-test. The ratio of the means (0.35 as printed) and the regression slope of decoupled on VR (0.16 in the panel) are reported.''',
stats=[st(0.001,'paired two-tailed t-test','<'),st(0.0001,'Kruskal-Wallis','<',about='responses by condition, as the Figure 4 legend gives it')],dep=['fig2cd-landmark-aligned-majority'])

c('fig4d-all-types-reduced','Trial onset, landmark and reward neurons all respond less during decoupled stimulus presentation.',
R4+'; Figure 4D','This was true for neurons of all three categories: trial onset, landmark, and reward ( Figure 4D , median values VR: trial onset = 0.1, landmark = 0.19, reward: 0.13; decoupled: trial onset = 0.03, landmark = 0.04, reward = 0.02)',
'''Responses as in fig4c-decoupled-lower-response, by category. A Kruskal-Wallis test over the groups, then for each category a Wilcoxon signed-rank test of VR against decoupled with Bonferroni correction for the three comparisons (Figure 4 legend). The printed medians carry an unstated normalisation and are not expected values. Reproduced when all three categories are lower in the decoupled condition at corrected p < 0.05; partially reproduced for one or two.''',
stats=[st(0.0001,'Kruskal-Wallis, Wilcoxon signed-rank pairwise comparison','<',corr='Bonferroni')],dep=['fig4c-decoupled-lower-response'])

c('fig4h-decoupled-higher-error','Population activity encodes location less precisely during decoupled stimulus presentation (error 7.88 against 3.7 cm on short trials, 11.16 against 3.23 cm on long trials).',
R4+'; Figure 4E to 4H','population activity showed significantly less spatial specificity during decoupled stimulus presentation ( Figure 4E-H , mean reconstruction error ± SEM: 3.7 ± 0.61 vs. 7.88 ± 0.78 short trials; 3.23 ± 0.48 vs. 11.16 ± 1.18, unpaired, Mann-Whitney U: p<0.001 (short), p<0.001 (long))',
'''The method of '''+PV+''', landmark aligned, applied to the decoupled trials of neurons engaged in VR (307 short and 347 long in Figure 4E), both random halves drawn from decoupled trials, against the VR error. The Results name an unpaired Mann-Whitney U test over spatial bins and the legend an unpaired t-test (p < 0.0001); the first decides and the other is shown. Reproduced when the decoupled error is higher at p < 0.05 on both trial types and both decoupled means are within tolerance; partially reproduced when it is higher on both but another part fails.''',
[e('error, decoupled, short trials',7.88,0.78,'cm'),e('error, decoupled, long trials',11.16,1.18,'cm')],
[st(0.001,'Mann-Whitney U','<',about='VR against decoupled, short trials'),st(0.001,'Mann-Whitney U','<',about='VR against decoupled, long trials')],[PV])

c('fig4g-decoupled-lower-correlation','The population correlation at the animal’s true location is lower during decoupled stimulus presentation.',
'Figure 4G','Local cross-correlation at animal’s location is smaller during decoupled stimulus presentation',
'''The diagonals of the matrices of fig4h-decoupled-higher-error for VR and decoupled trials. No test is named. Reproduced when the decoupled diagonal is below the VR one averaged over bins and in more than half of the bins, on both trial types; partially reproduced when that holds on one.''',
dep=['fig4h-decoupled-higher-error'])

c('fig4j-jitter','Transients cluster more tightly around a neuron’s peak during virtual navigation than during decoupled presentation (median jitter 4.67 against 8.66 cm on short trials, 5.75 against 9.85 cm on long trials).',
R4+'; Figure 4J','median jitter (cm): short VR = 4.67, short DC = 8.66; long VR = 5.75, long DC = 9.85) was lower during virtual navigation compared to decoupled stimulus presentation',
'''This claim fixes the spatial transients. In a trial's dF/F in 2 cm bins, a transient is a run of at least two consecutive bins above six standard deviations of the neuron's baseline activity, the 70th percentile of its data points (Methods, Activity during decoupled stimulus presentation). The wording leaves the baseline open: (a) mean plus six standard deviations of the points at or below the 70th percentile; (b) the 70th percentile value plus six standard deviations of the whole trace. Transients farther than 60 cm from the neuron's mean peak in VR are left out. Jitter is the standard error of the distances between transient peaks and that mean peak, which needs at least two transients. Engaged neurons, short and long apart. The tests are Kruskal-Wallis, then Mann-Whitney U with Bonferroni correction. Reproduced when jitter is lower in VR at corrected p < 0.05 on both trial types and the four medians are within tolerance; partially reproduced when only the tests hold.''',
[e('median jitter, short VR',4.67,0.467,'cm'),e('median jitter, short decoupled',8.66,0.866,'cm'),e('median jitter, long VR',5.75,0.575,'cm'),e('median jitter, long decoupled',9.85,0.985,'cm')],
[st(0.001,'Kruskal-Wallis, Mann-Whitney U pairwise comparisons','<',corr='Bonferroni')],['fig4c-decoupled-lower-response'])

c('fig4k-fewer-transients','Neurons have fewer transients per trial during decoupled presentation (median 0.14) than during virtual navigation (0.45).',
R4+'; Figure 4K','we saw a significant reduction in the number of transients per trial during decoupled stimulus presentation ( Figure 4K , median values (transients/trial): short VR = 0.45, short DC = 0.14; long VR = 0.45, long DC = 0.14)',
'''Transients as in fig4j-jitter, counted within 60 cm of the VR peak and divided by the number of trials of that type in the condition. Tests as there. Reproduced when the number is lower in the decoupled condition at corrected p < 0.05 on both trial types and the four medians are within tolerance; partially reproduced when only the tests hold.''',
[e('median transients per trial, short VR',0.45,0.045),e('median transients per trial, short decoupled',0.14,0.014),e('median transients per trial, long VR',0.45,0.045),e('median transients per trial, long decoupled',0.14,0.014)],
[st(0.001,'Kruskal-Wallis, Mann-Whitney U pairwise comparisons','<',corr='Bonferroni')],['fig4j-jitter'])

c('fig4l-amplitude-little-changed','The amplitude of individual transients changes very little during decoupled presentation (median 1.36 against 1.48 ∆F/F on short trials, 1.33 against 1.4 on long trials).',
R4+'; Figure 4L','but only very little change in the amplitude of individual transients ( Figure 4L , median values (∆F/F): short VR = 1.48, short DC = 1.36; long VR = 1.4, long DC = 1.33',
'''A claim of absence. Each neuron's mean transient amplitude (peak dF/F), transients as in fig4j-jitter. Figure 4L marks VR against decoupled as n.s., by the Mann-Whitney U tests with Bonferroni correction the text names. The Kruskal-Wallis p < 0.001 printed after the amplitudes closes the sentence on all three measures and is not taken as a result for amplitude. Reproduced when neither trial type has corrected p < 0.05; not reproduced when either does. The four medians are reported against the expected ones.''',
[e('median amplitude, short VR',1.48,0.148,'dF/F'),e('median amplitude, short decoupled',1.36,0.136,'dF/F'),e('median amplitude, long VR',1.4,0.14,'dF/F'),e('median amplitude, long decoupled',1.33,0.133,'dF/F')],dep=['fig4j-jitter'])

c('pupil-unchanged','Pupil size does not differ between active navigation and decoupled stimulus presentation.',
R4+'; Figure 4, figure supplement 1F to 1H','we found no significant difference in pupil dilation during active navigation and decoupled stimulus presentation',
'''A claim of absence. Mean pupil area per animal and condition in three stretches of track, before the landmark (0 to 100 cm before it), at it, and after it (its end to the start of the reward zone), n = 3 animals. The legend's test is a one-way ANOVA, without saying what its groups are; it is run over the six groups the panel plots (two conditions by three stretches). Reproduced when p >= 0.05, not reproduced otherwise. A paired comparison of the two conditions is shown as a variant.''',
stats=[st(0.66,'one-way ANOVA',n='3 animals')])

c('task-score-fractions-uncorrelated','The fraction of neurons aligned to trial onset, landmark or reward does not correlate with the session’s task score.',
'Figure 4, figure supplement 1E','Correlation between task score and fraction of neurons aligned to trial onset, landmark and reward (Pearson correlation, p = 0.836)',
'''A claim of absence, judged on the paper's Pearson correlation. The panel fits one line and prints one p-value over all points, so the correlation is taken over the fractions of all three categories and both trial types together (fig2cd-landmark-aligned-majority) against the task score of their recording (task-score-expert). Reproduced when p >= 0.05, not reproduced otherwise. The correlation within each category is shown as a variant.''',
stats=[st(0.836,'Pearson correlation')],dep=['fig2cd-landmark-aligned-majority','task-score-expert'])

c('running-speed-modulation-rare','Few neurons have transient amplitudes that vary with running speed (29 on short trials and 51 on long trials); of these, 22 correlate positively and 58 negatively.',
R5+'paragraph 3; Figure 4, figure supplement 1B','We found only a small number of neurons showing modulation of transient amplitude by running speed across the population of task-active neurons ( Figure 4—figure supplements 1B , 0.5% on short trials n = 29 neurons and 15.6% on long trials n = 51 neurons). Of these neurons, 22 were positively and 58 negatively correlated',
'''For each task active neuron and trial type with at least 10 transients, a linear regression of transient peak amplitude on the mean running speed during the transient (Methods, Motor vs. no motor analysis). The significance level is not given; 0.05 is used, the level of the paper's lowest star. Transients are open: (a) in time, above six standard deviations for at least 500 ms, as the Methods' example of a 500 ms transient suggests; (b) in 2 cm bins as in fig4j-jitter. The printed 0.5% on short trials does not fit 29 neurons and is not an expected value. Reproduced when the long trial percentage is within tolerance and more of the modulated neurons are negatively than positively correlated; partially reproduced when fewer than a quarter of tested neurons are modulated on each trial type but another part fails.''',
[e('percentage of neurons modulated, long trials',15.6,1.56,'%')],dep=['task-engaged-neurons'])

c('imaging-stable','Mean brightness of the field of view does not drift over the recording sessions.',
'Methods, Image processing, segmentation, and signal extraction, paragraph 1; Figure 4, figure supplement 2D','Regression line slopes of FOVs for all recording sessions of RSC neurons contained in this study',
'''Per session, the slope of a linear regression of the mean frame brightness on frame number. It needs the raw frame brightness, not dF/F. The paper names no test or limit; the panel shows every session's slope beside zero on an axis from -0.10 to 0.10. Reproduced when every slope is within 0.01 of zero, the closeness read from the panel.''')

c('fig5c-locomotion-raises-response','While the landmark is shown decoupled, landmark neurons respond more when the animal runs (0.57 ± 0.06 ∆F/F) than when it rests (0.22 ± 0.04).',
R5+'paragraph 2; Figure 5C','When landmark presentation occurred during locomotion, activity was significantly increased ( Figure 5C , n = 127 neurons, five mice, mean ± SEM number of trials/neuron: 13.0 ± 0.41 resting, 9.3 ± 0.3 running; peak mean ∆F/F ± SEM: VR: 0.93 ± 0.06, landmark + motor: 0.57 ± 0.06, landmark, no motor: 0.22 ± 0.04, Kruskal-Wallis test: p<0.001, Mann-Whitney U post-hoc comparison with Bonferroni correction: p<0.001',
'''This claim fixes the motor split. Landmark-aligned neurons; a decoupled trial is running when the animal's mean speed exceeds 3 cm/s within 50 cm either side of the neuron's VR peak, and resting otherwise. Neurons need at least three trials of each kind, and sessions must hold both (Methods, Motor vs. no motor analysis). The response is the peak of the mean trace within 20 cm of the VR peak. Whether a neuron that is landmark aligned on both trial types counts once is open: (a) one entry per neuron and trial type; (b) one per neuron, on the trial type with the larger VR response. A Kruskal-Wallis test over VR, landmark with motor and landmark without motor, then Mann-Whitney U tests with Bonferroni correction for three comparisons. Reproduced when the response is higher with running at corrected p < 0.05 and both means are within tolerance; partially reproduced when only the test holds.''',
[e('mean response, landmark and motor',0.57,0.06,'dF/F'),e('mean response, landmark without motor',0.22,0.04,'dF/F')],
[st(0.001,'Kruskal-Wallis test','<',n='127 neurons, five mice'),st(0.001,'Mann-Whitney U','<',corr='Bonferroni',n='127 neurons, five mice')],['fig4c-decoupled-lower-response'])

c('fig5c-vr-exceeds-landmark-motor','Neither the landmark alone nor the landmark with running evokes as large a response as virtual navigation (0.93 ± 0.06 ∆F/F).',
R5+'paragraph 2; Figure 5C and 5D','we found that visual inputs alone or visual inputs plus locomotion did not elicit the same response as virtual navigation ( Figure 5C,D , Kruskal-Wallis test: p<0.001; post-hoc Mann-Whitney-U and Bonferroni correction: p<0.001 for all shown comparisons)',
'''Neurons, responses and tests as in fig5c-locomotion-raises-response. Reproduced when VR exceeds both decoupled conditions at corrected p < 0.05 and its mean is within tolerance; partially reproduced when VR exceeds both without the value, or one of the two at corrected p < 0.05.''',
[e('mean response, VR',0.93,0.06,'dF/F')],
[st(0.001,'Kruskal-Wallis test','<'),st(0.001,'Mann-Whitney U','<',corr='Bonferroni')],['fig5c-locomotion-raises-response'])

c('fig5d-black-box-responses','In the black box between trials, landmark neurons are slightly active when the animal runs (0.16 ± 0.03 ∆F/F) and silent when it rests (−0.04 ± 0.03).',
R5+'paragraph 2; Figure 5D','‘motor only’ conditions ( Figure 5D , ∆F/F ± SEM: black box + motor = 0.16 ± 0.03, black box, no motor = −0.04 ± 0.03)',
'''Neurons of fig5c-locomotion-raises-response. The response is dF/F 1.5 s after the screens turn black, with a movement window of 1 s either side (Methods, Motor vs. no motor analysis); a black box period is motor when mean speed in that window exceeds 3 cm/s, no input otherwise. The Results instead speak of a 1.5 s time window. Readings are (a) dF/F at 1.5 s, averaged over periods; (b) the mean dF/F over the first 1.5 s. Which periods are used is open too: (a) those of the decoupled session, whose trials the comparison uses; (b) those of VR and decoupled together. Reproduced when both means are within tolerance; partially reproduced when the response is higher with running but a value is out of tolerance.''',
[e('mean response, black box and motor',0.16,0.03,'dF/F'),e('mean response, black box without motor',-0.04,0.03,'dF/F')],dep=['fig5c-locomotion-raises-response'])

c('fig5e-supralinear','The response to the landmark during running exceeds the sum of the response to the landmark at rest and the response to running alone, evidence of supralinear integration.',
R5+'paragraph 2; Figure 5E','The sum of ‘landmark, no motor’ + ‘motor’ is smaller than ‘landmark + motor’ responses suggesting nonlinear combination of visual and motor inputs. (Wilcoxon signed-rank test, p<0.01)',
'''Per neuron, the landmark response at rest (fig5c-locomotion-raises-response) plus the motor only response in the black box (fig5d-black-box-responses, with its readings), against the landmark response with running, each as a percentage of the neuron's VR response (Methods; Figure 5E's axis), by a Wilcoxon signed-rank test. Reproduced when the sum is smaller at p < 0.05; not reproduced otherwise. Figure 5E's medians, about 53% for landmark with motor and 38% for the sum as read from the plot, are given for comparison only.''',
stats=[st(0.01,'Wilcoxon signed-rank test','<')],dep=['fig5c-locomotion-raises-response','fig5d-black-box-responses'])

c('fig5h-locomotion-more-transients','During decoupled presentation neurons have more transients per trial when the animal runs (median 0.33) than when it rests (0.06); in virtual navigation the median is 0.42.',
R5+'paragraph 2; Figure 5H','neurons show significantly more transients while locomoting ( Figure 5H , median values (transients/trial): no motor = 0.06, + motor = 0.33; VR = 0.42)',
'''Transients as in fig4j-jitter, neurons and trials as in fig5c-locomotion-raises-response. A Kruskal-Wallis test over the three conditions, then Mann-Whitney U tests with Bonferroni correction (Figure 5 legend). Reproduced when there are more transients with running than at rest at corrected p < 0.05 and the three medians are within tolerance; partially reproduced when only the test holds.''',
[e('median transients per trial, no motor',0.06,0.006),e('median transients per trial, motor',0.33,0.033),e('median transients per trial, VR',0.42,0.042)],
[st(0.0001,'Kruskal-Wallis test','<'),st(0.001,'Mann-Whitney U','<',about='landmark without motor against landmark with motor, stars in Figure 5H',corr='Bonferroni')],['fig4j-jitter','fig5c-locomotion-raises-response'])

c('fig5gi-jitter-amplitude-similar','Whether the animal runs or rests, the jitter and amplitude of transients during decoupled presentation are broadly similar (jitter 10.7 and 13.82 cm, amplitude 1.89 and 1.59 ∆F/F).',
R5+'paragraph 2; Figure 5G and 5I','transient amplitude and jitter were broadly similar ( Figure 5G and I , median jitter (cm): no motor = 13.82, + motor = 10.7; VR = 5.69; median amplitude (∆F/F): no motor = 1.59, + motor = 1.89; VR = 2.28)',
'''Transients, neurons and tests as in fig5h-locomotion-more-transients. The figure marks jitter with and without motor as n.s. and amplitude as different (**, p < 0.01), so for amplitude the text's similar is not an absence by the paper's own test. Jitter is judged as an absence, by the Mann-Whitney U test with Bonferroni correction, and amplitude on its medians. Reproduced when jitter has corrected p >= 0.05 and the two decoupled amplitude medians are within tolerance; partially reproduced when jitter has corrected p >= 0.05 only; not reproduced when jitter differs. The other medians are reported.''',
[e('median jitter, no motor',13.82,1.382,'cm'),e('median jitter, motor',10.7,1.07,'cm'),e('median jitter, VR',5.69,0.569,'cm'),e('median amplitude, no motor',1.59,0.159,'dF/F'),e('median amplitude, motor',1.89,0.189,'dF/F'),e('median amplitude, VR',2.28,0.228,'dF/F')],
dep=['fig5h-locomotion-more-transients'])

c('fig6cd-naive-code-degraded','Neurons that are task active in expert mice encode space much less clearly in the same mice before training.',
R6+'; Figure 6C and 6D','When we identified task active neurons in expert animals and calculated the population vector cross correlation during naïve and expert sessions, we found that the encoding of space in the naïve animal was much degraded',
'''The same neurons imaged in the naive and the expert session of 3 mice, those engaged in the expert session (81 short, 80 long). Population vectors as in '''+PV+''', landmark aligned. Figure 6D is titled naive vs. expert, so readings are (a) the correlation of naive with expert vectors; (b) of the two halves of the naive session. No test is named. Reproduced when the mean of the diagonal is lower than that between the two halves of the expert session on both trial types; partially reproduced when on one. The reconstruction errors are reported.''',
dep=[PV])

c('fig6f-naive-higher-error','With task active neurons identified separately in each session, location is reconstructed with more error in naive than in expert mice (5.1 against 2.07 cm on short trials, 5.7 against 2.67 cm on long trials).',
R6+'; Figure 6E and 6F','mean ± SEM reconstruction error short/long: 2.07 ± 0.37/2.67 ± 0.46 (expert), 5.1 ± 0.63/5.7 ± 0.62 (naive); two tailed t-test, short and long: p<0.001',
'''Neurons engaged in the naive session and neurons engaged in the expert session are identified independently in the 3 mice (Results; Figure 6E legend). Each set's error is computed within its own session as in '''+PV+''', landmark aligned, and compared by a two-tailed t-test over spatial bins. Reproduced when the naive error is higher at p < 0.05 on both trial types and the four means are within tolerance; partially reproduced when only the tests hold. The bars of Figure 6F read about 1.9 and 4.9 cm (short) and 2.2 and 7.0 cm (long), which for long trials does not agree with the legend; the legend's values are the expected ones and the bars' are named when they are the ones that match.''',
[e('error, expert, short trials',2.07,0.37,'cm'),e('error, expert, long trials',2.67,0.46,'cm'),e('error, naive, short trials',5.1,0.63,'cm'),e('error, naive, long trials',5.7,0.62,'cm')],
[st(0.001,'two-tailed t-test','<',about='naive against expert, short trials'),st(0.001,'two-tailed t-test','<',about='naive against expert, long trials')],[PV])

c('learning-cohort-task-score','The three mice imaged before and after learning reach a task score of 47.21 ± 2.6 cm in the expert session.',
R6,'imaging the same neurons before and after learning in a separate group of 3 mice (mean ± SEM task score on expert session: 47.21 ± 2.6)',
'''Task score as in task-score-expert, with its readings, for the expert sessions of the 3 mice, averaged. Reproduced when the mean is within tolerance.''',
[e('mean task score, expert sessions',47.21,2.6,'cm')])

c('fig7-axon-count','In 4 mice, 77 unique V1 axons recorded in RSC are task active, and their receptive fields tile the track as those of RSC neurons do.',
R7+'; Figure 7E','In a separately injected and trained group of 4 animals we found a total of 77 unique, task-active axons',
'''Boutons are selected as neurons are in task-engaged-neurons, with a minimum mean trace amplitude of 0.1 dF/F (Methods). Boutons whose traces correlate above 0.5 are grouped as one axon (Figure 7, figure supplement 1C). How a group becomes one data point is open: (a) the mean of its traces; (b) the bouton with the largest response. The deposited boutons may already be collapsed; if so, no pair in a session correlates above 0.5 and they are used as they are. Reproduced when the number of axons engaged on short or long trials is within tolerance and their peaks fall in every 20 cm stretch between -120 cm and the reward zone, as judged in fig3-tiling; partially reproduced when one of the two holds. Figure 7E shows 61 axons on short and 63 on long trials.''',
[e('unique task active axons',77,7.7,'axons'),e('axons engaged on short trials',61,6.1,'axons'),e('axons engaged on long trials',63,6.3,'axons')])

c('fig7g-axons-landmark-preference','V1 axons in RSC, like RSC neurons, are most often anchored by the landmark.',
R7+'; Figure 7G','we found a similar preference of V1 boutons to be anchored by landmarks ( Figure 7G )',
'''The axons of fig7-axon-count, assigned to trial onset, landmark or reward as in fig2cd-landmark-aligned-majority, as fractions per mouse. The paper names no test. Reproduced when landmark has the largest mean fraction over mice on both trial types, as in Figure 7G (about 0.34 on short and 0.38 on long trials, others at most about 0.17, as read from the plot); partially reproduced when on one.''',
dep=['fig7-axon-count'])

c('fig7i-axons-less-modulated','Task engagement modulates V1 axons less than RSC neurons: they keep more of their response during decoupled presentation (mean 0.53 ± 0.04 of the response in virtual navigation, against 0.42 ± 0.03).',
R7+'; Figure 7I','Comparison of response amplitude differences between VR and decoupled stimulus presentation in RSC neurons and V1 boutons (mean RSC = 0.42 ± 0.03, mean V1 = 0.53 ± 0.04, Mann-Whitney U test: p<0.001)',
'''Responses in VR and in the decoupled condition as in fig4c-decoupled-lower-response, for the engaged neurons and the axons of fig7-axon-count. The legend speaks of differences, but the panel's axis is the decoupled amplitude as a percentage of the VR amplitude, so the measure is that ratio, which does not depend on the normalisation. The panel shows no values below zero; the treatment of negative decoupled responses is open, (a) kept, (b) set to zero, (c) left out. A Mann-Whitney U test. Reproduced when the ratio is higher for axons at p < 0.05 and both means are within tolerance; partially reproduced when only the test holds.''',
[e('mean ratio of decoupled to VR response, RSC neurons',0.42,0.03),e('mean ratio of decoupled to VR response, V1 axons',0.53,0.04)],
[st(0.001,'Mann-Whitney U','<')],['fig4c-decoupled-lower-response','fig7-axon-count'])

c('fig7h-axons-steeper-slope','Across V1 axons, decoupled responses rise more steeply with virtual navigation responses (slope 0.43) than across RSC neurons (slope 0.16).',
'Figure 7H; Figure 4C','Response amplitude during virtual navigation of decoupled stimulus presentation with fitted regression line. In gray: fitted regression line for RSC neurons',
'''A linear regression of the decoupled on the VR response over axons and over neurons, responses as in fig4c-decoupled-lower-response. The slopes are printed in the panels (V1 0.43, RSC 0.16). Both axes carry the unstated normalisation of fig4c-decoupled-lower-response, so raw dF/F is used and the values may not match for that reason. Reproduced when the slope is steeper for axons and both slopes are within tolerance; partially reproduced when it is only steeper.''',
[e('regression slope, V1 axons',0.43,0.043),e('regression slope, RSC neurons',0.16,0.016)],dep=['fig4c-decoupled-lower-response','fig7-axon-count'])

doc=dict(schema_version=2,paper='doi:10.7554/elife.51458',claims=C)
body=yaml.safe_dump(doc,sort_keys=False,allow_unicode=True,width=98)
open(sys.argv[1],'w').write(HEAD+body)
import re
own=HEAD+' '.join(str(x.get(k,'')) for x in C for k in('statement','source','criterion'))
print(re.findall(r'.{30}\brather\b.{10}',own,re.I),own.count('—'))
ids={x['id'] for x in C}
for x in C:
    for d in x.get('depends_on',[]): assert d in ids,(x['id'],d)
print(len(C),sum('statistics' in x for x in C),sum('expected' in x for x in C),sum('criterion' in x for x in C))
PY
python3 $TMPDIR/build/b.py claims/fischer-2020.yaml && python tools/claims_check.py claims/fischer-2020.yaml paper/10.7554-elife.51458.txt; git status --short; sed -n 60,110p claims/fischer-2020.yaml; grep -n "—" claims/fischer-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. I'm adding one finding I'd left out (Figure 6A/B, neurons gaining tuning with learning), stating where the Figure 2H limits come from, and re-running.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build/b.py'; s=open(p).read()
a="Reproduced when the highest bin adjoins zero, there is no second peak"
assert a in s
s=s.replace(a,"The limits that follow are read off that histogram, as the paper states none. "+a)
m="c('fig6f-naive-higher-error'"
new="""c('fig6b-neurons-gain-tuning','With training, some neurons without discernible spatial tuning gain a spatial receptive field, and others amplify the response they already had.',
R6+'; Figure 6A and 6B','We found some neurons that previously had not expressed discernible spatially tuned activity, establishing spatial receptive fields, while showed amplified responses ( Figure 6A and B )',
'''The paper shows two example neurons and gives no count or test. The same neurons in the naive and the expert session of 3 mice. A neuron gains tuning when it is not engaged in the naive session and engaged in the expert one, by task-engaged-neurons; it is amplified when engaged in both with a larger peak of its landmark-aligned mean trace in the expert session. Using engagement as the measure of a receptive field follows Figure 6C, which selects neurons so. Reproduced when both kinds occur; partially reproduced when one does. The numbers of neurons that lose tuning or weaken are reported beside them.''',
dep=['task-engaged-neurons'])

"""
assert s.count(m)==1
s=s.replace(m,new+m); open(p,'w').write(s)
E
python3 $TMPDIR/build/b.py claims/fischer-2020.yaml && python tools/claims_check.py claims/fischer-2020.yaml paper/10.7554-elife.51458.txt; head -c 300 claims/fischer-2020.yaml; ls -la scripts .idea; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/fischer-2020.yaml` with 54 claims. It passes `tools/claims_check.py` with 0 problems, and nothing is committed.

**Text read**
- I read the eLife version of record (PMC7064342) in full: Results, all legends including the figure supplements, and Methods. The paper has no separate supplementary text.
- There was no PDF under `paper/`, so I read the figures on eLife's site for axes, units and panel values.
- The paper's only code, "Source code 1. Analysis code", is not an analysis. It is the program that ran the task, and it fixes only the track geometry and the behaviour columns.

**Counts**

| Claims | Quotes | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 54 | 54 | 25 | 32 | 54 |

**Details left open, with the readings named**

Each criterion's first reading is the base, and the others are run one at a time from it.
- **Transients:** whether the "six standard deviations" are taken over the baseline or the whole trace.
- **Task-engaged neurons:**
  - the form of the 3 SD threshold and of the shuffle z-score
  - which alignment must pass
  - the reward point (delivery or zone entry)
  - where a trial ends
- **Behaviour:** which lick counts as the first (any, or first after the landmark), and the span over which licks are shuffled.
- **Decoder:** the response in a single trial (mean or peak).
- **Location reconstruction:** where the maps end and how activity is scaled.
- **Layers:** the groups and units of the ANOVA.
- **Landmark with running (Figure 5):** whether a neuron counts once or once per trial type, and the black box window and which periods are used.
- **Naive against expert (Figure 6D):** which correlation is meant.
- **V1 axons:** how boutons are merged into one axon, and how negative ratios are treated.

**Missing from the paper**
- **Normalisation in Figures 4C, 4D and 7H:** it is never stated. The means and medians of 4C and 4D are therefore not expected values. The 7H slopes are, with a caveat.
- **No measure or cut-off:** the paper gives none for "single peak", landmark tuning, even tiling, similarity between layers or imaging stability. Those criteria use limits read from the figures, or say that the choice is not the paper's. The single-peak claim rests on an assumption.
- **Second Dryad deposit:** the paper lists `10.5061/dryad.6vd388v`, but Dryad's API did not find it.

**Contradictions in the paper, noted at the claims**
- Figures 3H and 4H: the text and the legends name different tests.
- Engaged neurons are given as 491, 367 and 418, 535 (summed from a panel) and 736.
- Figure 6F: the long-trial bars do not match the legend.
- Figure 5I: amplitude is marked as different, but the text calls it similar.
- The figure of 0.5% speed-modulated neurons on short trials does not fit n = 29.
- The p-values for successful against unsuccessful trials may have been swapped.

## End of run

32 turns, 7 minutes, $2.43 at API prices, result: success.
