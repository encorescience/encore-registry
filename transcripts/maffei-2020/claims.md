# maffei-2020 · claims · run 52102354513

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
ls -la paper claims tools; wc paper/*.txt; git show --stat HEAD | head -30; grep -rl -i "maffei\|4575702" --exclude-dir=.git . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools; git show --stat HEAD | head -20; grep -rl -i "maffei-2020\|4575702" papers datasets docs questions 2>/dev/null | head; ls papers/datasets/maffei-2020.yaml claims/maffei-2020.yaml; cat papers/datasets/maffei-2020.yaml; fold -s -w 400 paper/*.txt | head -c 48000
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0234695.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/maffei-2020.yaml; cat schemas/claims.schema.json; grep -rn -A12 "maffei-2020" papers/*.yaml | head -60; ls datasets 2>/dev/null | head -3; grep -rl 4575702 --include=*.yaml --include=*.json --include=*.md . | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0234695
title: Sensitivity of occipito-temporal cortex, premotor and Broca’s areas to visible speech gestures
  in a familiar language
datasets:
- archive: zenodo
  id: '4575702'
  relation: primary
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
[... 362 more lines not kept]
```

**Agent**

The text is complete (Methods present; the supplement is four example videos). Next, the archive's title and description only.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def walk(o):
    if isinstance(o,dict):
        if str(o.get('id',o.get('identifier','')))=='4575702':
            print({k:v for k,v in o.items() if k in('title','description','version','doi','name','id','published','concept','license')}); return
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
E
for i in 4575702 3881470; do curl -sSL -m 60 https://zenodo.org/api/records/$i | python3 -c "
import json,sys
r=json.load(sys.stdin);m=r['metadata']
print(r['id'],r.get('conceptrecid'),m['title'],m.get('version'),m['publication_date'],m.get('related_identifiers'));print(m.get('description'))"; done
```

**Agent calls Bash**

```bash
ls claims | wc -l; grep -lE "fMRI|SPM12" claims/*.yaml | head -20; grep -n "^# " claims/arsenault-2019.yaml | head -60
```

Result: the fetched text is not kept.

```
649
claims/arsenault-2019.yaml
claims/bierlich-2024.yaml
claims/cross-2024.yaml
claims/domhof-2021.yaml
claims/erb-2018.yaml
claims/fedele-2020.yaml
claims/guan-2022.yaml
claims/kay-2008.yaml
claims/keles-2024.yaml
claims/murris-2021.yaml
claims/okuno-2025.yaml
claims/richardson-2018.yaml
claims/schneider-2019.yaml
claims/schuck-2016.yaml
claims/sicardi-2026.yaml
claims/tuna-2025.yaml
claims/uhlmann-2020.yaml
claims/washington-2024.yaml
claims/zhang-2021.yaml
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/g && cat > $TMPDIR/g/gen.py <<'E'
import yaml, sys
HEAD = '''# Claims for Maffei et al. (2020), PLoS ONE, "Sensitivity of occipito-temporal cortex, premotor
# and Broca's areas to visible speech gestures in a familiar language",
# doi:10.1371/journal.pone.0234695, on Zenodo record 4575702.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC7304574, open access JATS XML
# flattened to text), in paper/10.1371-journal.pone.0234695.txt, with its Methods, Results, figure
# legends and Table 1. The supporting information is four example video clips (AVI), one per
# condition; no result rests on them. No PDF was supplied, so no figure image was read; what the
# figures show is taken from the legends and the Results. The paper links no code. Software named:
# SPM12 in MATLAB R2013 (fMRI), Caret5 (display), Presentation (stimuli).
#
# Dataset: the Data Availability statement cites doi:10.5281/zenodo.3881470 ("fMRI dataset related to
# the study ...", published 2020-06-06). Record 4575702 is a separate Zenodo record (its own concept
# record, 4575701) with the same title, listed as a supplement to this paper. Both descriptions say
# the dataset "includes SPM analyses for the contrasts of interest described in the paper". Only the
# titles and descriptions were read. Whether behaviour, stimuli or first-level data are there is the
# author's to find; those claims are included as findings of the paper.
#
# Data the paper used, as it reports them.
# - Participants: 40 right-handed Italian volunteers with no familiarity with Arabic. Preliminary
#   behavioural experiment, 20 (14 F, 6 M; mean 25 years, 20 to 42). fMRI experiment, 20 others (13 F,
#   7 M; mean 23 years, 20 to 35), who were retested 10 (+/- 2) days later in the follow-up.
# - Stimuli: silent 14 s clips (25 frames/s, 350 frames) of the lower face of 10 Italian and 10 Arabic
#   speakers reading 4 texts each, played Forward or Backward: 2 x 2 x 10 x 4 = 160 clips. Conditions
#   IF, IB, AF, AB (Italian or Arabic, Forward or Backward), 40 clips each.
# - Tasks (2-AFC, answer after the clip): Forward or Backward (preliminary and fMRI); Italian or not
#   Italian (follow-up). 160 trials per participant and experiment, in 5 runs of 32.
# - fMRI: Siemens Allegra 3T, TR 2.47 s, TE 30 ms, 38 slices, 3 x 3 x 2.5 mm; 1315 volumes in 5 runs,
#   the first 4 of each run discarded; realigned, coregistered, normalized to MNI, 2 mm voxels,
#   smoothed 8 mm FWHM; AR(1), 128 s high-pass.
# - First level: FIR model, 12 bins of 1 TR from stimulus onset, for correct trials of IF, IB, AF and
#   AB, plus one event type for error trials and the motion parameters. Four contrasts per bin and
#   participant: mean of all conditions; language [IF+IB] vs [AF+AB]; rendering mode [IF+AF] vs
#   [IB+AB]; interaction [IF-IB] vs [AF-AB]. This gives 12 images per contrast and participant.
# - Group level: for each contrast a one-way ANOVA with 12 levels (time bins), and an F-contrast that
#   subtracts the first bin from each other bin.
# - ROIs: 12 spheres of 8 mm radius, MNI centres. PMvi/Broca (-48 12 9), (-51 9 9); PMvs/PMd
#   (-39 3 54), (-48 3 42); BA6 and BA44 (48 18 18); MT+/V5 (-42 -66 2), (42 -62 6); pITS (-50 -82 0),
#   (48 -78 -4); FFA (-34 -62 -15), (34 -62 -15); TVSA (-57 -34 14).
#
# Details settled from the text.
# - The group ANOVA removes a participant effect: the paper reports F(11,209), and 209 = 11 x 19.
# - Hit and false alarm rates. The Methods divide by NT = 80 per language, but each language has only
#   40 Forward and 40 Backward clips. Dividing by 80 would keep both rates at or below 0.5 and so make
#   c zero or positive for everyone, against the reported c of -0.25 and -0.36. The rates are therefore
#   taken over the 40 clips of the stimulus class. P{C} is over 80, as written.
#
# Details the paper leaves open, with the readings used in the criteria.
# - Non-sphericity correction of the group ANOVA ("appropriate corrections"): the settings of the
#   deposited SPM analysis if it holds them; otherwise SPM12's options for repeated measures
#   (dependent levels), with equal and with unequal variance.
# - Post-hoc t-test per bin: (a) across the 20 participants, t(19); (b) a t-contrast for the bin in
#   the group ANOVA, with its pooled error. FDR is taken as Benjamini-Hochberg over 12 bins.
# - Bin numbers: (a) bin 1 is the first FIR bin, as the Methods count; (b) bin 1 is the point at T = 1
#   on the figures' axis, whose T = 0 is trial onset, and so the second FIR bin.
# - ROI test: FWE small-volume correction at (a) the peak or (b) the cluster level.
# - Extent k of the ROI clusters in Table 1: (a) voxels inside the sphere; (b) the whole cluster.
# - Rates of 0 or 1 in d' and c: not mentioned. (a) replaced by 1/(2N) and 1-1/(2N); (b) the log-linear
#   correction; (c) the participant left out.
# - One d' per participant for the comparison of tasks: (a) from all 160 trials; (b) the mean of the
#   two condition values the paper reports.
#
# Inconsistencies in the text, left as found.
# - The legends of Figs 4 and 5 give black lines to Arabic and grey to Italian. The Results on the
#   precuneus call the black lines Italian. Directions here follow the words of the Results.
# - PMvi has a significant interaction in the text, citing Table 1, but Table 1 lists PMvi only under
#   rendering mode.
# - fMRI experiment, Italian clips: c = -0.36 +/- 0.05 (s.e.m.) does not give the printed t(19) = 4.05.
# - The preliminary and fMRI groups are different people, but their comparison is printed with t(19).
# - The results for the right BA6/BA44 sphere are not reported.
'''
C=[]
def add(id,statement,source,quote=None,inferred=None,statistics=None,expected=None,criterion=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if statistics:d['statistics']=statistics
    if expected:d['expected']=expected
    if criterion:d['criterion']=' '.join(criterion.split())
    d.update(k); C.append(d)
def st(p,rel=None,about=None,test=None,stat=None,corr=None,n=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def ex(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
P20='20 participants'
MT='Results, Main task (Identification of the rendering mode), paragraph 2'
FU='Results, Follow-up experiment (Language identification), paragraph 1'
CT='Results, Comparison between tasks, paragraph 1'
DP='''d' and c per participant as in Methods, Behavioural data analysis (d' = Z(hit) - Z(false alarm), c = -0.5 (Z(hit) + Z(false alarm))), with rates over the 40 clips of each stimulus class (see the opening comment).'''
HR='''Here a hit is "Forward" to a Forward clip and a false alarm "Forward" to a Backward clip, per language.'''
HL='''Here a hit is "Italian" to an Italian clip and a false alarm "Italian" to an Arabic clip, per rendering mode.'''
EXT='''How rates of 0 or 1 are treated is open; if any occur, the readings are (a) replacement by 1/(2N) and 1-1/(2N), (b) the log-linear correction, (c) leaving the participant out.'''
SEM='Tolerances are the reported s.e.m.'

add('motion-energy-similar','The motion energy of the Italian and Arabic video-clips does not differ (34.0 +/- 11.8 against 34.9 +/- 7.8, mean +/- SD).',
 'Methods, Stimuli, paragraph 3',
 'We found that the motion energy was not significantly different (unpaired t-test; p = 0.7; t-value (78) = 0.38) between Italian',
 statistics=[st(.7,test='unpaired t-test',stat='t(78) = 0.38',n='40 Italian and 40 Arabic video-clips (from the degrees of freedom)')],
 criterion='''A claim of absence, judged on the paper's test. Per clip, the squared difference between consecutive frames in the red, green and blue channels, averaged over channels, pixels and frames (Methods, Stimuli, paragraph 3); an unpaired two-sided t-test of Italian against Arabic clips, 40 each (t(78)). Reproduced when p >= 0.05, not reproduced when p < 0.05. The two means and SDs are reported.''')
add('fig1a-rendering-above-chance','Observers identify the rendering mode (Forward or Backward) of silent speech clips above chance, with 0.590 correct in the preliminary and 0.556 in the fMRI experiment.',
 MT+'; Figure 1a',
 'Observers detected the rendering mode (Forward or Backward) of video-clips with an overall probability of correct responses P{C} = 0.590 and P{C} = 0.556 for the preliminary and fMRI experiments respectively (pooled across participants and stimuli), significantly higher than chance level',
 statistics=[st(.001,'<',test='two-tailed binomial test against chance, each experiment',n='20 participants per experiment, trials pooled')],
 expected=[ex('proportion correct, preliminary experiment',.590,.059),ex('proportion correct, fMRI experiment',.556,.0556)],
 criterion='''Per experiment, the proportion of correct responses pooled over participants and stimuli (up to 3200 trials) and a two-tailed binomial test against 0.5, the chance level of a 2-AFC task (Methods, Main task; Results). Reproduced when both proportions are within tolerance (10%), above 0.5 and p < 0.001; partially reproduced when this holds in one experiment only. The treatment of missed trials is not stated; they are left out, and counting them as errors is shown.''')
add('fig1b-dprime-languages-similar',"Sensitivity (d') to rendering mode does not differ between Italian and Arabic clips, in the preliminary or in the fMRI experiment.",
 MT+'; Figure 1b',
 'Sensitivity (d’) for Italian ... and Arabic ... was not significantly different (paired t-test; p = 0.52; t(19) = 0.66 and p = 0.16; t(19) = 1.44 for preliminary and fMRI experiments respectively',
 statistics=[st(.52,about='preliminary experiment',test='paired t-test',stat='t(19) = 0.66',n=P20),st(.16,about='fMRI experiment',test='paired t-test',stat='t(19) = 1.44',n=P20)],
 criterion=f'''A claim of absence, judged on the paper's test. {DP} {HR} {EXT} A two-sided paired t-test of Italian against Arabic d' across the 20 participants of each experiment. Reproduced when p >= 0.05 in both experiments; partially reproduced when in one only; not reproduced otherwise. The mean differences are reported.''')
add('fig1b-dprime-above-zero',"Sensitivity (d') to rendering mode is above zero for both languages in both experiments (Italian 0.56 and 0.37, Arabic 0.47 and 0.26, preliminary and fMRI).",
 MT+'; Figure 1b',
 'Sensitivity (d’) for Italian (d’: 0.56 ± 0.14 and d’: 0.37 ± 0.09, mean ± s.e.m., for preliminary and fMRI experiments respectively) and Arabic (d’: 0.47 ± 0.15 and d’: 0.26 ± 0.08, respectively) ... For both languages, d’ was significantly greater than 0',
 statistics=[st(.002,'<',about='preliminary experiment, each language',test='one-sample t-test',stat='all t(19) > 3.25',n=P20),st(.004,'<',about='fMRI experiment, each language',test='one-sample t-test',stat='all t(19) > 3.32',n=P20)],
 expected=[ex("mean d', Italian, preliminary",.56,.14),ex("mean d', Italian, fMRI",.37,.09),ex("mean d', Arabic, preliminary",.47,.15),ex("mean d', Arabic, fMRI",.26,.08)],
 criterion=f'''{DP} {HR} {EXT} {SEM} A one-sample t-test of d' against 0 across participants, per language and experiment. Reproduced when all four means are within tolerance and above 0 with p < 0.05; partially reproduced when all four are significantly above 0 but a mean is out of tolerance, or when only some are significant.''')
add('fig1c-bias-forward-italian','When judging rendering mode, observers are biased towards answering "Forward" for Italian clips (c = -0.25 in the preliminary and -0.36 in the fMRI experiment).',
 MT+'; Figure 1c',
 'there was a significant response bias ( c = -0.25 ± 0.07, p = 0.003, t(19) = 3.34 and c = -0.36 ± 0.05, p = 0.001, t(19) = 4.05 one-sample t-test, for preliminary and fMRI experiments respectively) in favour of the response “Forward” for the Italian video-clips',
 statistics=[st(.003,about='preliminary experiment',test='one-sample t-test',stat='t(19) = 3.34',n=P20),st(.001,about='fMRI experiment',test='one-sample t-test',stat='t(19) = 4.05',n=P20)],
 expected=[ex('mean c, Italian, preliminary',-.25,.07),ex('mean c, Italian, fMRI',-.36,.05)],
 criterion=f'''{DP} {HR} {EXT} {SEM} A one-sample t-test of c against 0 across participants. Reproduced when both means are within tolerance and negative with p < 0.05; partially reproduced when both are significantly negative but a mean is out of tolerance, or when one experiment only is significant. The printed s.e.m. and t of the fMRI experiment do not agree with each other; both are reported beside the values found.''')
add('fig1c-no-bias-arabic','When judging rendering mode, observers show no response bias for Arabic clips (c = 0.024 in the preliminary and -0.01 in the fMRI experiment).',
 MT+'; Figure 1c','By contrast, there was no response bias for the Arabic video-clips',
 statistics=[st(.66,about='preliminary experiment',test='one-sample t-test',stat='t(19) = 0.43',n=P20),st(.9,about='fMRI experiment',test='one-sample t-test',stat='t(19) = 0.12',n=P20)],
 criterion=f'''A claim of absence, judged on the paper's test. {DP} {HR} {EXT} A two-sided one-sample t-test of c against 0 across participants. Reproduced when p >= 0.05 in both experiments; partially reproduced when in one only; not reproduced otherwise. The means (reported as 0.024 +/- 0.06 and -0.01 +/- 0.08) are given.''')
add('fig1bc-experiments-similar',"Sensitivity (d') and response bias (c) do not differ between the preliminary and the fMRI experiment, for Italian or Arabic clips.",
 'Results, Main task (Identification of the rendering mode), last paragraph; Figure 1b and 1c',
 'The comparison of sensitivity (d’) and response bias (c) indexes between the fMRI and the preliminary experiments, computed for both Italian and Arabic video clips, did not show significant differences (t-test, all t(19) < 1.28, p>0.21)',
 statistics=[st(.21,'>',about="d' and c, each language, fMRI against preliminary",test='t-test',stat='all t(19) < 1.28',n='20 participants per experiment')],
 criterion=f'''A claim of absence, judged on the paper's test. {DP} {HR} {EXT} Four two-sided t-tests (d' and c, Italian and Arabic) between experiments. The kind of t-test is open. The readings are (a) two-sample, as the participants differ (Methods, Participants), and (b) paired by participant order, as the printed t(19) implies; (b) needs the order of participants. Reproduced when all four have p >= 0.05, not reproduced when any has p < 0.05.''')
add('fig1a-language-above-chance','From silent clips observers identify whether the language is Italian above chance (0.679 correct), in every condition.',
 FU+'; Figure 1a',
 'reports for each condition the probability of correct responses (P{C} = 0.679) pooled across stimuli and participants. In all conditions, P{C} was significantly higher than chance level (two-tailed binomial test, p < 0.001)',
 statistics=[st(.001,'<',about='each condition against chance',test='two-tailed binomial test',n='20 participants, trials pooled')],
 expected=[ex('proportion correct, follow-up, all conditions pooled',.679,.0679)],
 criterion='''The proportion of correct responses pooled over participants and stimuli, and for each of the four conditions (IF, IB, AF, AB; up to 800 trials each) a two-tailed binomial test against 0.5, the chance level of the 2-AFC task (Methods, Follow-up task; Results). Reproduced when the pooled proportion is within 10% and all four conditions are above 0.5 with p < 0.001; partially reproduced when the pooled proportion is within tolerance but not all conditions pass. Missed trials are left out, as their treatment is not stated, and counting them as errors is shown.''')
add('fig1d-dprime-rendering-similar',"Sensitivity (d') to language does not differ between clips played Forward and Backward.",
 FU+'; Figure 1d','The average d’ was not significantly different between video-clips played in forward (d’: 1.05 ± 0.12) and backward mode (d’: 0.96 ± 0.15) (paired t-test; p = 0.5; t(19) = 0.65)',
 statistics=[st(.5,test='paired t-test',stat='t(19) = 0.65',n=P20)],
 criterion=f'''A claim of absence, judged on the paper's test. {DP} {HL} {EXT} A two-sided paired t-test of Forward against Backward d' across the 20 participants. Reproduced when p >= 0.05, not reproduced when p < 0.05. The mean difference is reported.''')
add('fig1d-dprime-above-zero',"Sensitivity (d') to language is above zero for clips played Forward (1.05) and Backward (0.96).",
 FU+'; Figure 1d','The average d’ was not significantly different between video-clips played in forward (d’: 1.05 ± 0.12) and backward mode (d’: 0.96 ± 0.15) ... and in both cases d’ > 0 (one sample t-test; all p <0.001; t(19) >7.02)',
 statistics=[st(.001,'<',about='each rendering mode against 0',test='one-sample t-test',stat='all t(19) > 7.02',n=P20)],
 expected=[ex("mean d', Forward",1.05,.12),ex("mean d', Backward",.96,.15)],
 criterion=f'''{DP} {HL} {EXT} {SEM} A one-sample t-test of d' against 0 across participants. Reproduced when both means are within tolerance and above 0 with p < 0.05; partially reproduced when both are significantly above 0 but a mean is out of tolerance, or when one only is significant.''')
add('fig1d-bias-follows-rendering','When judging language, observers are biased towards "Italian" for Forward clips (c = -0.21) and towards "not Italian" for Backward clips (c = 0.12).',
 FU+'; Figure 1d','There was a significant response bias in favour of the response “Italian” in the case of Forward video-clip (c: -0.21 ± 0.05, p < 0.001, t(19) = 4.43, one-sample t-test). Conversely, in the case of Backward video-clips, the response bias was in favour of the response “not Italian” (c: 0.12 ± 0.034, p < 0.01, t(19) = 2.95, one-sample t-test)',
 statistics=[st(.001,'<',about='Forward clips',test='one-sample t-test',stat='t(19) = 4.43',n=P20),st(.01,'<',about='Backward clips',test='one-sample t-test',stat='t(19) = 2.95',n=P20)],
 expected=[ex('mean c, Forward',-.21,.05),ex('mean c, Backward',.12,.034)],
 criterion=f'''{DP} {HL} {EXT} {SEM} A one-sample t-test of c against 0 across participants. Reproduced when both means are within tolerance, with c < 0 for Forward and c > 0 for Backward, each p < 0.05; partially reproduced when both signs are significant but a mean is out of tolerance, or when one only is significant.''')
ONE="""One d' per participant and task is needed, and how it is formed is open. The readings are (a) d' from all 160 trials of the task, and (b) the mean of the two d' values the paper reports for the task (Italian and Arabic for the main task, Forward and Backward for the follow-up)."""
add('language-task-more-sensitive',"The same participants are more sensitive (d') to the language of the clips in the follow-up than to their rendering mode in the fMRI experiment.",
 CT,'The analysis of d’ showed a greater sensitivity to stimuli in the follow-up experiment task compared to stimuli sensitivity in the main task (paired t-test, t(19) = 6.15, p<0.001)',
 statistics=[st(.001,'<',test='paired t-test',stat='t(19) = 6.15',n=P20)],
 criterion=f'''{DP} {EXT} {ONE} A two-sided paired t-test across the 20 participants of the fMRI experiment. Reproduced when follow-up d' is higher with p < 0.05.''')
add('task-sensitivities-uncorrelated',"Across participants, sensitivity (d') to rendering mode and sensitivity to language are not correlated (r = 0.27).",
 CT,'the sensitivity indexes of the two tasks were not correlated (Pearson’s r = 0.27, p = 0.23)',
 statistics=[st(.23,test='Pearson correlation',stat='r = 0.27',n=P20)],
 criterion=f'''A claim of absence, judged on the paper's test. {DP} {EXT} {ONE} Pearson's correlation of the two d' values across the 20 participants of the fMRI experiment. Reproduced when p >= 0.05, not reproduced when p < 0.05. The value of r is reported.''')

# ---- fMRI
CON={'language':'the language contrast [IF+IB] vs [AF+AB]','rendering':'the rendering-mode contrast [IF+AF] vs [IB+AB]','interaction':'the interaction contrast [IF-IB] vs [AF-AB]'}
def G(c): return f'''Group one-way ANOVA over the 12 FIR bins of {CON[c]}, participant effect removed (F(11,209)), with the F-contrast of bins 2 to 12 minus bin 1 (Methods, fMRI analysis). Settings of the non-sphericity correction are open; those of the deposited SPM analysis are used if it holds them, otherwise both readings in the opening comment.'''
WB='''Clusters are formed at voxel-wise p < 0.001 and kept at cluster-level FWE p < 0.05 over the whole brain (Methods, fMRI analysis, last paragraph).'''
def fstat(F,k): return st(.05,'<',test='F-contrast over 12 time bins, one-way ANOVA',stat=f'F = {F} at the peak, k = {k} voxels',corr='FWE at cluster level, whole brain',n=P20)
def table(id,statement,source,quote,c,area,peak,F,k,subs=()):
    e=[ex(f'F at the {area} peak',F,round(F*.1,3)),ex('cluster size',k,round(k*.1,1),'voxels')]
    e+= [ex(f'F at the {a} peak ({p})',f,round(f*.1,3)) for a,p,f in subs]
    sub=' The further peaks of the cluster are looked up as local maxima in the same way; how the paper picked them is not stated, so SPM\'s standard listing is used.' if subs else ''
    add(id,statement,source,quote,statistics=[fstat(F,k)],expected=e,
     criterion=f'''{G(c)} {WB} The cluster is the one with a peak within 8 mm (the smoothing kernel's FWHM and the paper's ROI radius) of MNI ({peak}), Table 1.{sub} Tolerances are 10%. Reproduced when the cluster is significant and all listed values are within tolerance; partially reproduced when it is significant but a value or a further peak does not match; not reproduced when there is no significant cluster there.''')
L='Results, Main effect of actor’s language, paragraph 1 (Whole brain analysis); Table 1; Figure 3'
QL='revealed significant activations (p-corr < 0.05, whole brain) bilaterally in the posterior fusiform gyrus (FG a , at coordinates almost coinciding with those of FFA), extending to the inferior occipital gyrus (IOG) and right occipito-temporal sulcus (OTS, at coordinates near to those of pITS, a biological motion sensitive area), and in the precuneus'
R='Results, Main effect of rendering mode, paragraph 1 (Whole brain analysis); Table 1; Figure 3'
QR='The regions significantly sensitive to this contrast (orange regions in Fig 3 ) were found in the intraparietal sulcus (IPS) bilaterally, and in the left posterior-middle fusiform gyrus (FG b ) (p-corr < 0.05, whole brain)'
I='Results, Influence of actor’s language on the rendering mode discrimination process, paragraph 1 (Whole brain analysis); Table 1; Figure 3'
QI='This analysis revealed significant activations (p-corr < 0.05) in pars triangularis (BA 45) of the left inferior frontal gyrus (IFG-triang) and in lingual gyrus (LG, see blue regions in Fig 3 )'

add('fig2-visual-speech-network','Visual speech, all clips against rest, engages occipital and temporal cortex, parieto-frontal cortex, the insula, the cingulate cortex and motor and premotor areas.',
 'Results, Brain areas engaged by visual speech, paragraph 1; Figure 2',
 'significant effects were observed in occipital and temporal cortices ... as well as in parieto-frontal cortices ... in the insula, cingulate cortex, motor and premotor areas',
 statistics=[st(.05,'<',test='F-contrast over 12 time bins, one-way ANOVA',corr='FWE at cluster level, whole brain',n=P20)],
 criterion=f'''{G('language').replace(CON['language'],'the mean of all conditions [IF+IB+AF+AB]/4')} {WB} The paper gives no coordinates and names no atlas for this map, so how a cluster is assigned to a region is open. The readings are labels from (a) the AAL atlas and (b) the Harvard-Oxford cortical atlas, two common MNI atlases. Reproduced when significant voxels fall in each of occipital, temporal, parietal, frontal, insular, cingulate, and precentral or premotor cortex; partially reproduced when in occipital cortex and at least three of the others.''')
table('table1-language-left-fga','Italian and Arabic clips evoke different time courses in the left posterior fusiform gyrus (FGa), in a cluster that extends to the inferior occipital gyrus.',L,QL,'language','left FGa','-34 -66 -14',6.44,265,[('left IOG','-34 -80 -14',3.50)])
table('table1-language-right-ots','Italian and Arabic clips evoke different time courses in a right cluster that covers the occipito-temporal sulcus (OTS), the posterior fusiform gyrus (FGa) and the inferior occipital gyrus.',L,QL,'language','right OTS','38 -72 -4',5.33,353,[('right FGa','38 -74 -12',4.95),('right IOG','40 -80 10',3.70)])
table('table1-language-precuneus','Italian and Arabic clips evoke different time courses in the precuneus.',L,QL,'language','precuneus','0 -64 44',4.06,169,[('second precuneus','-8 -60 44',3.67),('third precuneus','-4 -52 42',3.44)])

BIN='''The bin numbering is open; the readings are (a) bin 1 is the first FIR bin and (b) bin 1 is the point at T = 1 on the figures' axis, the second FIR bin.'''
def TB(what,vox): return f'''FIR estimates at the peak voxel of Table 1, {vox} (Figs 4 and 5 legends). Per bin, a two-sided post-hoc t-test of {what}, FDR corrected over the 12 bins at p < 0.05 (Methods, fMRI analysis, last paragraph; Benjamini-Hochberg, as the procedure is not named). The form of the t-test is open; the readings are (a) across the 20 participants, t(19), and (b) a t-contrast in the group ANOVA. {BIN}'''
def ph(about=None): return st(.05,'<',about=about,test='post-hoc t-test per time bin',corr='FDR across 12 bins',n=P20)
L1='Results, Main effect of actor’s language, paragraph 1 (Whole brain analysis)'
IA='Italian against Arabic (over rendering modes)'
add('fig4-fga-early-italian-late-arabic','The posterior fusiform gyrus (FGa) is more active for Italian clips in early bins (1 to 3) and more active for Arabic clips in later bins (6 to 8), independently of rendering mode.',
 L1+'; Figure 4a',
 'FG a showed enhanced earlier activity (see bins 1 th –3 th ) for Italian stimuli independently of rendering mode, and later activity for Arabic stimuli (6 th –8 th bins, compare grey and black lines in Fig 4 )',
 statistics=[ph('Italian against Arabic, marked bins')],
 criterion=TB(IA,'left FGa (-34 -66 -14)')+''' The panel letter is inferred from the order of the regions, and the text does not say whether the left or the right FGa is plotted; the left, the cluster's main peak, is the main test and the right FGa peak (38 -74 -12) is shown. Reproduced when Italian exceeds Arabic in bins 1 to 3 and Arabic exceeds Italian in bins 6 to 8, each bin significant; partially reproduced when both phases have the stated direction and at least one significant bin each; not reproduced otherwise.''')
add('fig4-iog-ots-like-fga','The inferior occipital gyrus and the occipito-temporal sulcus follow a time course similar to that of FGa, with more activity for Italian clips early and for Arabic clips late.',
 L1+'; Figure 4 (OTS panel)','IOG and OTS, belonging to the same cluster of FG a , had a similar temporal profile (e.g., OTS in Fig 4 )',
 criterion=TB(IA,'right OTS (38 -72 -4), left IOG (-34 -80 -14) and right IOG (40 -80 10)')+''' The paper names no measure of similarity, so the FGa pattern is tested. Reproduced when at all three peaks the mean Italian minus Arabic difference is positive over bins 1 to 3 and negative over bins 6 to 8, and at the OTS, the site plotted, at least one bin of each phase is significant; partially reproduced when this holds at the OTS only.''')
add('fig4c-precuneus-opposite','The precuneus shows the opposite trend to FGa, with lower activity for Italian clips in bins 3 and 4 and lower activity for Arabic clips in bins 7 and 8.',
 L1+'; Figure 4c','The precuneus showed the opposite trend, with a decreased activity in the earlier bins for Italian stimuli (see black lines in Fig 4c , 3 th –4 th bins) and in the later bins for Arabic stimuli (7 th –8 th bins)',
 statistics=[ph('Italian against Arabic, marked bins')],
 criterion=TB(IA,'precuneus (0 -64 44)')+''' The direction follows the words of the Results; the legend gives the black lines to Arabic, which is recorded as an inconsistency and does not change the test. Reproduced when Italian is below Arabic in bins 3 and 4 and above it in bins 7 and 8, each bin significant; partially reproduced when both phases have the stated direction and at least one significant bin each; not reproduced otherwise.''')

SVC='''Small-volume FWE correction in each 8 mm sphere (centres in Methods, Regions of interest, and the opening comment), at p < 0.05 further Bonferroni-corrected for the 12 regions, so p-FWE < 0.05/12. The level of the correction is open; the readings are (a) peak and (b) cluster level.'''
SV='FWE small-volume, Bonferroni for 12 regions'
def roi(id,statement,source,quote,c,area,peak,F,k,sph):
    add(id,statement,source,quote,statistics=[st(.05,'<',test='F-contrast over 12 time bins, one-way ANOVA',stat=f'F = {F} at the peak, k = {k} voxels',corr=SV,n=P20)],
     expected=[ex(f'F at the {area} peak',F,round(F*.1,3)),ex('cluster size',k,round(k*.1,1),'voxels')],
     criterion=f'''{G(c)} {SVC} Voxel-wise threshold p < 0.001. The spheres are those at {sph}, each its own region (the count of 12 needs this). The extent k can be read as (a) the voxels inside the sphere or (b) the whole cluster. Tolerances are 10%. Reproduced when the effect is significant in at least one of the two spheres, its peak is within 8 mm of MNI ({peak}), Table 1, and F and k are within tolerance under one reading; partially reproduced when it is significant but a value does not match; not reproduced when neither sphere is significant.''')
LR='Results, Main effect of actor’s language, ROI analysis'
roi('table1-language-pmvs-pmd','The left superior ventral and dorsal premotor cortex (PMvs/PMd) responds differently to Italian and Arabic clips, independently of rendering mode.',
 LR+'; Table 1; Figure 3','A significant effect of the familiar language independently of rendering mode (p-corr < 0.05, FWE-SVC Bonferroni) was also found in the left PMvs/PMd','language','left PMvs/PMd','-44 6 50',4.54,84,'(-39 3 54) and (-48 3 42)')
add('fig5a-pmvs-pmd-late-italian','Left PMvs/PMd is more active for Italian than for Arabic clips, independently of rendering mode, only in late bins (6 to 9).',
 LR+'; Figure 5a','These regions showed increased activity for the Italian stimuli independently of rendering mode only in late bins (6 th –9 th bins) ( Fig 5a )',
 statistics=[ph('Italian against Arabic, marked bins')],
 criterion=TB(IA,'left PMvs/PMd (-44 6 50)')+''' Reproduced when Italian exceeds Arabic significantly in each of bins 6 to 9 and in none of bins 1 to 5; partially reproduced when it does in at least one of bins 6 to 9; not reproduced otherwise.''')
add('roi-language-ffa-pits','The left fusiform face area (FFA) and the right posterior inferior temporal sulcus (pITS) show a main effect of language.',
 LR+', last paragraph','Also left FFA and right pITS showed a main effect of language, already reported in the whole brain analysis',
 statistics=[st(.05,'<',test='F-contrast over 12 time bins, one-way ANOVA',corr=SV,n=P20)],
 criterion=f'''{G('language')} {SVC} The sentence gives no p-value of its own; the threshold is the one the Methods set for ROIs. The spheres are left FFA (-34 -62 -15) and right pITS (48 -78 -4). Reproduced when both are significant; partially reproduced when one is.''')
def absent(id,statement,source,quote,c,sph):
    add(id,statement,source,quote,criterion=f'''A claim of absence, judged on the paper's test. {G(c)} {SVC} The spheres are {sph}. Reproduced when none is significant; not reproduced when any is. The largest F and its corrected p in each sphere are reported.''')
absent('roi-language-absent','The inferior ventral premotor cortex (PMvi), the motion area MT+/V5 and the temporal visual speech area (TVSA) show no main effect of language.',
 LR+', last paragraph','By contrast PMvi, MT+/V5 and TVSA did not show a significant main effect of language','language','PMvi (-48 12 9) and (-51 9 9), MT+/V5 (-42 -66 2) and (42 -62 6), and TVSA (-57 -34 14)')

table('table1-rendering-left-ips','Forward and Backward clips evoke different time courses in the left intraparietal sulcus (IPS).',R,QR,'rendering','left IPS','-24 -66 60',6.16,376,[('second left IPS','-28 -64 38',3.99),('third left IPS','-18 -60 46',3.42)])
table('table1-rendering-left-fgb','Forward and Backward clips evoke different time courses in the left posterior-middle fusiform gyrus (FGb).',R,QR,'rendering','left FGb','-30 -60 -4',4.98,137)
table('table1-rendering-right-ips','Forward and Backward clips evoke different time courses in the right intraparietal sulcus (IPS).',R,QR,'rendering','right IPS','30 -68 42',4.35,224,[('second right IPS','32 -70 34',4.08),('third right IPS','30 -58 44',3.26)])
R1='Results, Main effect of rendering mode, paragraph 1 (Whole brain analysis)'
FB='Forward against Backward (over languages)'
add('fig4ef-early-forward','The right IPS and the left FGb respond more to Forward than to Backward clips in the first two bins.',
 R1+'; Figure 4e and 4f','the right IPS (1 th –2 th bins) and FG b (1 th –2 th bins) responded more to Forward than Backward rendering mode',
 statistics=[ph('Forward against Backward, marked bins')],
 criterion=TB(FB,'right IPS (30 -68 42) and left FGb (-30 -60 -4)')+''' Reproduced when Forward exceeds Backward significantly in bins 1 and 2 at both sites; partially reproduced when in at least one of these bins at one site; not reproduced otherwise.''')
add('fig4d-left-ips-trend','The left IPS shows a similar trend, with more activity for Forward than Backward clips in bins 2 and 3, at an uncorrected threshold only.',
 R1+'; Figure 4d','Left IPS showed a similar trend in the early bins (2 th –3 th bins) at a lower statistical threshold (p-uncorr < 0.05)',
 statistics=[st(.05,'<',about='Forward against Backward, bins 2 and 3',test='post-hoc t-test per time bin',corr='none (uncorrected)',n=P20)],
 criterion=TB(FB,'left IPS (-24 -66 60)')+''' For this claim the threshold is p < 0.05 without correction, as the sentence says; the FDR result is reported. Reproduced when Forward exceeds Backward with uncorrected p < 0.05 in bins 2 and 3; partially reproduced when in one of them.''')
add('fig3-fga-fgb-separate','Language and rendering mode modulate distinct parts of the left ventral occipito-temporal cortex; the clusters FGa and FGb share no voxel.',
 'Results, Main effect of rendering mode, paragraph 2; Figure 3','the image resulting from the intersections (logical AND) between the cluster image of the left FG a (reported above) and the cluster image of left FG b showed that these two clusters were sharply separated (no voxel in common)',
 expected=[ex('voxels common to the left FGa and left FGb clusters',0,0,'voxels')],
 criterion=f'''The left FGa cluster of the language F-map (table1-language-left-fga) and the left FGb cluster of the rendering-mode F-map (table1-rendering-left-fgb), each thresholded as there, are intersected voxel by voxel (Results, same paragraph). Reproduced when both clusters exist and no voxel is common. The tolerance is 0 because the claim is that there is none.''',
 depends_on=['table1-language-left-fga','table1-rendering-left-fgb'])
RR='Results, Main effect of rendering mode, ROI analysis'
roi('table1-rendering-pmvi','The left inferior ventral premotor cortex (PMvi, pars opercularis of the inferior frontal gyrus) shows a main effect of rendering mode.',
 RR+'; Table 1; Figure 3','A significant effect of the rendering mode independently of language (p-corr < 0.05, FWE-SVC Bonferroni) was also found in the PMvi, in the pars opercularis of IFG','rendering','left PMvi','-56 10 6',4.09,111,'(-48 12 9) and (-51 9 9)')
absent('roi-rendering-absent','None of the posterior regions (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd shows a main effect of rendering mode.',
 RR+', last paragraph','By contrast none of the posterior ROIs (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd showed a main effect of rendering','rendering',
 'MT+/V5 (-42 -66 2) and (42 -62 6), FFA (-34 -62 -15) and (34 -62 -15), pITS (-50 -82 0) and (48 -78 -4), TVSA (-57 -34 14), and PMvs/PMd (-39 3 54) and (-48 3 42)')

table('table1-interaction-ifg-triang','Language and rendering mode interact in the pars triangularis of the left inferior frontal gyrus (IFG-triang).',I,QI,'interaction','left IFG-triang','-40 38 10',6.12,193,[('second left IFG','-48 34 4',3.73)])
table('table1-interaction-lingual','Language and rendering mode interact in the left lingual gyrus (LG).',I,QI,'interaction','left LG','-18 -62 0',5.46,464,[('second left LG','-26 -66 8',3.91),('third left LG','-22 -52 -6',3.29)])
I1='Results, Influence of actor’s language on the rendering mode discrimination process, paragraph 1 (Whole brain analysis)'
add('fig4g-ifg-triang-shifted','IFG-triang separates Forward from Backward clips early for Arabic (bins 3 and 4, with strong de-activation by Arabic Backward clips) and late for Italian (bins 8 to 10, with negative responses to Italian Backward clips).',
 I1+'; Figure 4g','IFG-triang differentiated the Arabic video-clips played in Backward and Forward mode in the earlier bins, in particular Arabic backward stimuli strongly de-activated IFG-triang (3 th –4 th bins) ... IFG-triang differentiated Forward from Backward Italian video-clips, but at later times compared to Arabic stimuli discrimination, namely between the 8 th and 10 th bins',
 statistics=[ph('marked bins')],
 criterion=TB('Forward against Backward within each language','left IFG-triang (-40 38 10)')+''' What the marked bins test is also open; the legend of Fig 4 ties blue bins to the interaction, so the readings are (i) Forward against Backward within the language and (ii) the interaction contrast in that bin, with the within-language difference in the stated direction. Reproduced when Arabic Forward exceeds Arabic Backward significantly in bins 3 and 4, Italian Forward exceeds Italian Backward significantly in bins 8 to 10, and the mean estimates of Arabic Backward in bins 3 and 4 and of Italian Backward in bins 8 to 10 are negative; partially reproduced when each language has at least one significant bin of its set in the stated direction; not reproduced otherwise.''')
add('fig4g-ifg-triang-no-preference','IFG-triang has no clear preference for Italian Forward clips; its peak responses to Italian Forward (bin 8) and Arabic Forward (bin 3) clips, and the Forward minus Backward differences in those bins, do not differ.',
 I1+'; Figure 4g','neither the difference between the maximum peaks for Italian Forward stimuli (bin 8) and Arabic Forward stimuli (bin 3) (t(19) = 0.93; p = 0.36), nor the difference between Forward and Backward condition of Italian stimuli at bin 8 and that of Arabic stimuli at bin 3 (t(19) 0.12; p > 0.9) were significantly different',
 statistics=[st(.36,about='Italian Forward at bin 8 against Arabic Forward at bin 3',test='t-test',stat='t(19) = 0.93',n=P20),st(.9,'>',about='Forward minus Backward, Italian at bin 8 against Arabic at bin 3',test='t-test',stat='t(19) = 0.12',n=P20)],
 criterion=f'''A claim of absence, judged on the paper's tests. FIR estimates per participant at the IFG-triang peak voxel (-40 38 10), Table 1 and Fig 4 legend. Two two-sided t-tests across the 20 participants, taken as paired because of t(19): IF at bin 8 against AF at bin 3, and IF-IB at bin 8 against AF-AB at bin 3. {BIN} Reproduced when both have p >= 0.05; not reproduced when either has p < 0.05.'''.replace('t(19): IF','t(19), of IF'))
add('fig4h-lingual-deactivation','The lingual gyrus is de-activated in all four conditions, most by Arabic Backward and Italian Forward clips (bins 3 and 4), while Italian Backward and Arabic Forward clips evoke similar time courses.',
 'Results, Influence of actor’s language on the rendering mode discrimination process, paragraph 2; Figure 4h',
 'LG showed a general de-activation in all four conditions versus rest. In particular, Italian Backward and Arabic Forward stimuli involved a very similar time-course, as did Arabic video-clips played backwards and Italian video-clips played forwards. These two latter conditions were also the two most deactivating',
 statistics=[ph('interaction, bins 3 and 4')],
 criterion=TB('the interaction [IF-IB] vs [AF-AB]','left LG (-18 -62 0)')+''' "General de-activation" has no test in the paper; it is read as a negative mean estimate in bins 3 and 4 for all four conditions. Reproduced when that holds, the AB and IF means are both below the IB and AF means in bins 3 and 4, and the interaction is significant (negative) in both bins; partially reproduced when AB and IF are the two lowest conditions in bins 3 and 4 and one bin is significant; not reproduced otherwise. The correlations of the mean time courses IB with AF and AB with IF are reported.''')
IR='Results, Influence of actor’s language on the rendering mode discrimination process, ROI analysis'
add('roi-interaction-pmvi','Language and rendering mode interact in the left PMvi (IFG pars opercularis).',
 IR+'; Figure 3 and 5b; also Results, Main effect of rendering mode, ROI analysis','This analysis revealed a significant interaction between language and rendering mode in PMvi (IFG pars opercularis), a region that was selective for the Italian language in late bins (8 th –9 th bins)',
 statistics=[st(.05,'<',test='F-contrast over 12 time bins, one-way ANOVA',corr=SV,n=P20)],
 criterion=f'''{G('interaction')} The text cites Table 1, which has no interaction row for PMvi, so where and how it was tested is open. The readings are (a) the small-volume test in the PMvi spheres (-48 12 9) and (-51 9 9), as for the other ROI results, and (b) the interaction F at the rendering-mode peak (-56 10 6), as "the interaction calculated on the peak was significant" suggests, at p < 0.05. {SVC} The sentence gives no p-value of its own; the threshold in (a) is the one the Methods set for ROIs. Reproduced when significant under (a) in at least one sphere or under (b), with both shown.''')
add('fig5b-pmvi-italian-forward','The left PMvi has a single peak of higher response to Italian Forward clips than to the other three conditions, in late bins (8 and 9).',
 IR+'; Figure 5b','there was a single peak of higher response to the familiar language with respect to the other three conditions, indicating a clear preferential response to the speech gestures most frequently performed by participants',
 statistics=[ph('interaction, marked bins')],
 criterion=TB('the interaction [IF-IB] vs [AF-AB]','left PMvi (-56 10 6)')+''' Reproduced when in bins 8 and 9 the mean estimate for Italian Forward is above those of the other three conditions and the interaction is significant (positive) in both; partially reproduced when Italian Forward is highest in both bins and one is significant; not reproduced otherwise. Paired t-tests of Italian Forward against each other condition in these bins are reported.''')
absent('roi-interaction-absent','None of the posterior regions (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd shows an interaction between language and rendering mode.',
 IR+', paragraph 2','none of the posterior ROIs (MT+/V5, FFA, pITS, TVSA) nor PMvs/PMd showed an interaction between language and rendering mode','interaction',
 'MT+/V5 (-42 -66 2) and (42 -62 6), FFA (-34 -62 -15) and (34 -62 -15), pITS (-50 -82 0) and (48 -78 -4), TVSA (-57 -34 14), and PMvs/PMd (-39 3 54) and (-48 3 42)')
add('minimum-effect-size','The smallest effect in Table 1 (F(11,209) = 3.26) has a partial eta-squared of 0.15, a large effect.',
 'Results, Influence of actor’s language on the rendering mode discrimination process, last paragraph; Table 1 (right IPS, 30 -58 44)',
 'we calculated a minimum effect size of 0.15 corresponding to the lowest significant F value reported in Table 1 (F(11,209) = 3.26)',
 expected=[ex('partial eta-squared at the lowest F of Table 1',.15,.015)],
 criterion='''The F at each peak of Table 1 is read from the group F-maps (local maximum within 8 mm of the listed coordinates), and the lowest is converted to partial eta-squared as F x 11 / (F x 11 + 209), the standard formula for these degrees of freedom; the paper cites its method without printing it. Reproduced when the value is within 10%. It must come from the F found in the data, not from the printed F.''')
add('error-trials-weaken-effects','When error trials are analysed together with correct trials, the sites of the main analysis are still activated, but only at an uncorrected level.',
 'Methods, fMRI analysis, paragraph 1','the brain sites activated in the main fMRI analysis (see Results and Table 1 ) were also activated in the supplementary fMRI analysis, although at an uncorrected level (p-uncorr < 0.05)',
 statistics=[st(.05,'<',test='F-contrast over 12 time bins, all trials',corr='none (uncorrected)',n=P20)],
 criterion='''The paper describes this analysis in one sentence and does not show it. The FIR model and group ANOVAs of the main analysis (Methods, fMRI analysis) are repeated with all trials, correct and error, in the four conditions. At the first-listed peak of each cluster in Table 1, the F of its own contrast is tested at uncorrected p < 0.05. Where the test is made is open; the readings are (a) the exact voxel and (b) the highest F within 8 mm. Reproduced when all ten sites pass; partially reproduced when at least five do. Whether each site also survives the corrected threshold is reported, as the sentence implies that it does not.''')

class D(yaml.SafeDumper):
    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)
    def ignore_aliases(s,d): return True
open('claims/maffei-2020.yaml','w').write(HEAD+yaml.dump({'schema_version':2,'paper':'doi:10.1371/journal.pone.0234695','claims':C},Dumper=D,sort_keys=False,allow_unicode=True,width=98))
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('expected' in c for c in C),sum('criterion' in c for c in C))
E
python3 $TMPDIR/g/gen.py && python tools/claims_check.py claims/maffei-2020.yaml paper/10.1371-journal.pone.0234695.txt
grep -niE "rather|—" claims/maffei-2020.yaml; python3 - <<'E'
import yaml
for c in yaml.safe_load(open('claims/maffei-2020.yaml'))['claims']:
    for k in('statement','source','criterion'):
        if ': ' in c.get(k,''): print(c['id'],k)
E
git status --short; awk 'NR>95&&NR<330' claims/maffei-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The custom indentation in my dumper broke the YAML nesting. I'm switching to the default dumper.

**Agent calls Bash**

```bash
cd $TMPDIR/g && python3 - <<'E'
s=open('gen.py').read()
s=s.replace("    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)\n","")
open('gen.py','w').write(s)
E
cd  && python3 $TMPDIR/g/gen.py && python tools/claims_check.py claims/maffei-2020.yaml paper/10.1371-journal.pone.0234695.txt
grep -niE "\brather\b|—" claims/maffei-2020.yaml; python3 - <<'E'
import yaml
for c in yaml.safe_load(open('claims/maffei-2020.yaml'))['claims']:
    for k in('statement','source','criterion'):
        if ': ' in c.get(k,''): print(c['id'],k)
E
git status --short claims; grep -n "^- id" claims/maffei-2020.yaml | sed -n '15,20p'; awk '/id: table1-language-left-fga/,/id: table1-language-right/' claims/maffei-2020.yaml; awk '/id: fig2-visual/,/id: table1/' claims/maffei-2020.yaml; awk '/id: fig4-fga/,/id: fig4c/' claims/maffei-2020.yaml;  awk '/id: table1-language-pmvs/,/id: fig5a/' claims/maffei-2020.yaml; awk '/id: fig4g-ifg-triang-shifted/,/id: fig5b/' claims/maffei-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/maffei-2020.yaml` with 42 claims. The quote checker reports 0 problems.

**Text read:** the version of record from Europe PMC (PMC7304574, flattened JATS), with its Methods, Results, legends and Table 1. The supplement is only four example video clips, and no result rests on them. No PDF was supplied, so I read no figure image and took Figures 1 to 5 from their legends and the Results. The paper links no code.

**Counts:** 42 claims, all with quotes and criteria. 36 have statistics and 18 have expected values. They split into 1 stimulus, 12 behavioural and 29 fMRI claims.

**Settled from the text:**
- **Group ANOVA:** it removes a participant effect, because the paper reports F(11,209) and 209 = 11 x 19.
- **Hit and false-alarm rates:** these are taken over 40 clips. The printed denominator of 80 could not give the negative biases the paper reports.

**Left open, with the readings named:**

| Detail | Readings |
|---|---|
| Non-sphericity correction | the deposited SPM settings; otherwise repeated measures with equal or unequal variance |
| Post-hoc t-test per bin | across participants, t(19); or a contrast in the group model |
| Bin numbering | bin 1 is the first FIR bin; or the second (T = 1 on the axis) |
| ROI correction level | peak; or cluster |
| ROI cluster size | voxels inside the sphere; or the whole cluster |
| PMvi interaction test | small-volume test in the spheres; or F at the rendering-mode peak |
| What the marked IFG-triang bins test | Forward against Backward within a language; or the interaction |
| Hit or false-alarm rates of 0 or 1 | 1/(2N); log-linear; participant left out |
| d' per participant when comparing tasks | all 160 trials; or the mean of the two conditions |
| Preliminary against fMRI t-test | two-sample; or paired, as the printed t(19) implies |
| Region labels in Figure 2 | AAL; or Harvard-Oxford |
| All-trials analysis | the exact voxel; or the highest F within 8 mm |

Three standard choices are also stated: Benjamini-Hochberg FDR, SPM's peak listing, and leaving out missed trials (counting them as errors is also shown). Where the paper gives no measure, the criterion says how I read it, for example a similar time course or "general de-activation". Matching peaks within 8 mm is my tolerance, with the reason given.

**Missing or inconsistent in the paper:**
- Table 1 has no interaction row for PMvi, although the text cites it for that result.
- The line colours in the text on the precuneus contradict the Figure 4 legend.
- The fMRI bias for Italian clips (-0.36 ± 0.05) does not match its printed t of 4.05.
- No result is given for the right BA6/BA44 region.

**Dataset link:** the paper cites Zenodo 3881470, not 4575702. The two are separate Zenodo records with the same title and nearly the same description. The registry lists only 4575702 for this paper, so 3881470 may need adding. I read only their titles and descriptions. These mention only SPM analyses, so the behavioural claims may not be testable from this dataset.

## End of run

12 turns, 5 minutes, $1.62 at API prices, result: success.
