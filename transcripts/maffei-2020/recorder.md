# maffei-2020 · recorder · run 52125245319

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo ==== ; python tools/readme_row.py maffei-2020; ls -la transcripts/maffei-2020 summaries | head -60; wc attempts/maffei-2020-01.yaml claims/maffei-2020.yaml transcripts/maffei-2020/*report.md
```

**Agent calls Bash**

```bash
cat claims/maffei-2020.yaml; grep -n -B12 -A40 '4575702' targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8e6977b-f519-4991-94a5-3f606c715c17/tool-results/bfbgl0ikr.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (80.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8e6977b-f519-4991-94a5-3f606c715c17/tool-results/bvvsv74hr.txt

Preview (first 2KB):
# Claims for Maffei et al. (2020), PLoS ONE, "Sensitivity of occipito-temporal cortex, premotor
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
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/maffei-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: maffei-2020-01
3	datasets:
4	- archive: zenodo
5	  id: '4575702'
6	  version: '4575702'
7	  doi: 10.5281/zenodo.4575702
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0234695
10	date: 2026-12-27
11	entry: maffei-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1306 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/maffei-2020/*report.md; do echo "=== $f"; cat "$f"; done; ls -t summaries | head -3 | while read f; do echo "== $f"; cat summaries/$f; done
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8e6977b-f519-4991-94a5-3f606c715c17/tool-results/bl8ov008g.txt

Preview (first 2KB):
=== transcripts/maffei-2020/author-report.md
The attempt on maffei-2020 is finished: of 42 claims, 18 are reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked for missing data. The checks report 0 errors, the notebook runs from a clean environment, and the handover package is built. I have not verified my own work or committed anything.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-language-left-fga`, `-right-ots`, `-precuneus`, `-pmvs-pmd` | reproduced |
| `table1-rendering-left-ips`, `-left-fgb`, `-right-ips`, `-pmvi` | reproduced |
| `table1-interaction-ifg-triang`, `-lingual` | reproduced |
| `fig3-fga-fgb-separate`, `minimum-effect-size`, `roi-language-absent`, `roi-interaction-absent` | reproduced |
| `roi-language-ffa-pits`, `fig4-iog-ots-like-fga`, `fig5a-pmvs-pmd-late-italian`, `fig4d-left-ips-trend` | reproduced, on an assumption |
| `fig4-fga-early-italian-late-arabic`, `fig4ef-early-forward`, `fig4g-ifg-triang-shifted`, `fig4h-lingual-deactivation` | partially reproduced, on an assumption |
| `roi-rendering-absent`, `roi-interaction-pmvi` | not reproduced |
| `fig4c-precuneus-opposite`, `fig5b-pmvi-italian-forward` | not reproduced, on an assumption |
| `fig2-visual-speech-network`, `fig4g-ifg-triang-no-preference`, `error-trials-weaken-effects`, `motion-energy-similar` | blocked, data missing |
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8e6977b-f519-4991-94a5-3f606c715c17/tool-results/bfbgl0ikr.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 549 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8e6977b-f519-4991-94a5-3f606c715c17/tool-results/bl8ov008g.txt"
}
```

```
1	=== transcripts/maffei-2020/author-report.md
2	The attempt on maffei-2020 is finished: of 42 claims, 18 are reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked for missing data. The checks report 0 errors, the notebook runs from a clean environment, and the handover package is built. I have not verified my own work or committed anything.
3	
4	## 1. Outcomes
5	
6	| Claims | Outcome |
7	|---|---|
8	| `table1-language-left-fga`, `-right-ots`, `-precuneus`, `-pmvs-pmd` | reproduced |
9	| `table1-rendering-left-ips`, `-left-fgb`, `-right-ips`, `-pmvi` | reproduced |
10	| `table1-interaction-ifg-triang`, `-lingual` | reproduced |
11	| `fig3-fga-fgb-separate`, `minimum-effect-size`, `roi-language-absent`, `roi-interaction-absent` | reproduced |
12	| `roi-language-ffa-pits`, `fig4-iog-ots-like-fga`, `fig5a-pmvs-pmd-late-italian`, `fig4d-left-ips-trend` | reproduced, on an assumption |
13	| `fig4-fga-early-italian-late-arabic`, `fig4ef-early-forward`, `fig4g-ifg-triang-shifted`, `fig4h-lingual-deactivation` | partially reproduced, on an assumption |
14	| `roi-rendering-absent`, `roi-interaction-pmvi` | not reproduced |
15	| `fig4c-precuneus-opposite`, `fig5b-pmvi-italian-forward` | not reproduced, on an assumption |
16	| `fig2-visual-speech-network`, `fig4g-ifg-triang-no-preference`, `error-trials-weaken-effects`, `motion-energy-similar` | blocked, data missing |
17	| All 12 behavioural claims (`fig1a-*` to `fig1d-*`, `language-task-more-sensitive`, `task-sensitivities-uncorrelated`) | blocked, data missing |
18	
19	## 2. The dataset, assumptions and questions
20	
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,110p claims/maffei-2020.yaml; python3 - <<'E'
import json,yaml
def w(o):
    if isinstance(o,dict):
        if any(str(v)=='4575702' or 'ZENODO:4575702'==str(v) for v in o.values()): print(json.dumps(o)[:3000])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
d=json.load(open('targets/dandisets.json')); w(d)
if isinstance(d,dict): print([ (k,v) for k,v in d.items() if '4575702' in k])
E
```

```
# - Stimuli: silent 14 s clips (25 frames/s, 350 frames) of the lower face of 10 Italian and 10 Arabic
#   speakers reading 4 texts each, played Forward or Backward: 2 x 2 x 10 x 4 = 160 clips. Conditions
#   IF, IB, AF, AB (Italian or Arabic, Forward or Backward), 40 clips each.
# - Tasks (2-AFC, answer after the clip): Forward or Backward (preliminary and fMRI); Italian or not
#   Italian (follow-up). 160 trials per participant and experiment, in 5 runs of 32.
#   Clips are 2 to 4 s apart. The fMRI runs also hold null events (N = 35, 8 s each).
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
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
for c in yaml.safe_load(open('claims/maffei-2020.yaml'))['claims']: print(c['id'],'|',c.get('source') or c.get('location'),'|',c.get('statement'))
E
```

```
motion-energy-similar | Methods, Stimuli, paragraph 3 | The motion energy of the Italian and Arabic video-clips does not differ (34.0 +/- 11.8 against 34.9 +/- 7.8, mean +/- SD).
fig1a-rendering-above-chance | Results, Main task (Identification of the rendering mode), paragraph 2; Figure 1a | Observers identify the rendering mode (Forward or Backward) of silent speech clips above chance, with 0.590 correct in the preliminary and 0.556 in the fMRI experiment.
fig1b-dprime-languages-similar | Results, Main task (Identification of the rendering mode), paragraph 2; Figure 1b | Sensitivity (d') to rendering mode does not differ between Italian and Arabic clips, in the preliminary or in the fMRI experiment.
fig1b-dprime-above-zero | Results, Main task (Identification of the rendering mode), paragraph 2; Figure 1b | Sensitivity (d') to rendering mode is above zero for both languages in both experiments (Italian 0.56 and 0.37, Arabic 0.47 and 0.26, preliminary and fMRI).
fig1c-bias-forward-italian | Results, Main task (Identification of the rendering mode), paragraph 2; Figure 1c | When judging rendering mode, observers are biased towards answering "Forward" for Italian clips (c = -0.25 in the preliminary and -0.36 in the fMRI experiment).
fig1c-no-bias-arabic | Results, Main task (Identification of the rendering mode), paragraph 2; Figure 1c | When judging rendering mode, observers show no response bias for Arabic clips (c = 0.024 in the preliminary and -0.01 in the fMRI experiment).
fig1bc-experiments-similar | Results, Main task (Identification of the rendering mode), last paragraph; Figure 1b and 1c | Sensitivity (d') and response bias (c) do not differ between the preliminary and the fMRI experiment, for Italian or Arabic clips.
fig1a-language-above-chance | Results, Follow-up experiment (Language identification), paragraph 1; Figure 1a | From silent clips observers identify whether the language is Italian above chance (0.679 correct), in every condition.
fig1d-dprime-
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:8] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if '4575702' in str(k): print(p,k,v)
            w(v,p+'/'+str(k)[:30])
            if isinstance(v,(str,int)) and '4575702' in str(v): print(p,json.dumps(o)[:2500])
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,(str,int)) and '4575702' in str(v): print(p,v)
            w(v,p+'/%d'%i)
w(d)
E
ls targets; grep -rl 4575702 targets; git status --short; head -3 docs/pilot-notes/knierim-2000-02.md; cat summaries/README.md
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/zenodo.json
?? .bash_profile
?? .bashrc
[... 15 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this Zenodo record (it is only in `targets/zenodo.json`), so there is no CatalystNeuro conversion to state and I leave that sentence out.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,(str,int)) and str(v)=='4575702' for v in o.values()): print({k:v for k,v in o.items() if k in('id','catalystneuro','title')}, 'catalystneuro' in o)
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/zenodo.json')))
E
cat > docs/pilot-notes/maffei-2020-01.md <<'E'
# maffei-2020, Maffei et al. 2020

Eighteen claims reproduced on the dataset, four partially, four not reproduced
and 16 blocked for missing data. Ten outcomes rest on an assumption: nine
time-course claims on t-contrasts in the group ANOVA with its pooled error, on
bin 1 being the first FIR bin and on the sign of each contrast, and
`roi-language-ffa-pits` on small-volume correction at the peak level. Both
verification rounds agreed with all 42 outcomes and nothing was proposed after
the second, so there was no third round. It pins Zenodo record 4575702. The
paper, Maffei et al., "Sensitivity of occipito-temporal cortex, premotor and
Broca's areas to visible speech gestures in a familiar language" (PLoS ONE,
doi:10.1371/journal.pone.0234695), shows silent clips of Italian and Arabic
speakers, played forward or backward, to Italian volunteers with no familiarity
with Arabic, and reports from fMRI in 20 of them where the time course of the
response depends on the language, on the rendering mode (forward or backward)
and on their interaction. The claims were written from the version of record
without its figure images; the supplement is four example clips, and the paper
links no code. The record holds three group-level SPM12 analyses, so the
regional effects and the differences between conditions over time could be
tested, while the 12 behavioural claims, the motion energy of the clips, the
network engaged by all clips against rest (Figure 2), the lack of a preference
for Italian Forward clips in the pars triangularis and the analysis with error
trials could not. All 22 peaks of Table 1 come out at their printed coordinates
and F values and all ten cluster sizes match to the voxel, but the table is
compared with the authors' own group maps, not with an analysis from
participants' data. The left posterior fusiform gyrus is more active for Italian
in bins 1 to 3 and for Arabic in bins 6 to 8, but bin 7 narrowly fails (q =
0.0515), so that claim is partial, as is the early Forward preference of the
right intraparietal sulcus and left FGb, where FGb fails in bin 2 (q = 0.063).
The claims on the pars triangularis and the lingual gyrus are partial because
the responses against rest cannot be read. The precuneus reversal is not
reproduced, as Italian is above Arabic in bins 7 and 8 but not significantly
after FDR (q = 0.071 and 0.152). The interaction in the left PMvi is not
reproduced either (F = 0.87, p = 0.57 at the PMvi peak of Table 1), nor is its
late peak for Italian Forward clips, and `roi-rendering-absent` fails because
the left FFA passes the threshold of 0.0042 at the peak level (p-FWE = 0.0028)
and the TVSA at the cluster level (0.0037). With an approximate t(19) across
participants `fig4-iog-ots-like-fga` and `fig4d-left-ips-trend` would not be
reproduced and `fig5a-pmvs-pmd-late-italian` would be partial. Round 1 found
that these conclusions did not state their dependence on the pooled t, that the
time bins are not independent as the deposited model assumes, and that the
correlations of the lingual gyrus time courses had been set against a statement
of the paper they do not test; in reply the text was corrected and a variant
with dependent bins, not the paper's method, was added, in which the precuneus,
left FGb and right intraparietal clusters lose whole-brain significance and
`roi-rendering-absent` would be reproduced. Round 2 found sentences the outputs
did not support, among them a run time of five minutes in the README and
round 1 responses that described changes the conclusion cells did not have,
which were corrected. The author asked a reader no questions. The author's
session ran from about 12:18 to 12:46 UTC, and the notebook ran in 228 s at
first, nearly all of it reading from Zenodo, and 92 s at the end. Zenodo
returned one 504 error during development, so the loader now retries.

The group analysis of all stimuli against rest, one of the four ANOVAs of the
paper and the source of Figure 2, is not in the record, so no response level
against rest can be read and the time courses of Figures 4 and 5 can be rebuilt
only as differences between conditions (major). The participants' contrast
images (240 per analysis) are missing, and SPM.mat lists them only by their old
paths on the authors' disk, so the group models cannot be fitted again and
tests across participants cannot be repeated (major). The behavioural responses
of the three experiments and the 160 clips are missing too, so Figure 1 and the
motion energy check cannot be tested (major). No file says which condition is
positive in each contrast or gives the first-level weights, and there is no
README; the paper's order of conditions gives all 19 phases it describes their
stated direction (minor). The record holds the same three files (same MD5) as
record 3881470, the one the paper cites, under a separate concept DOI, and
neither record names the other (minor). In the paper, the text cites Table 1
for the PMvi interaction, but the table has no such row, and the statement that
no posterior region shows a main effect of rendering mode does not hold in the
deposited map unless the degrees of freedom are reduced for dependent bins. The
deposited SPM.mat files model unequal variances but no covariance between bins,
while neighbouring bins correlate at 0.19 to 0.25 in the residuals (-0.09
expected if independent). Four questions are put to the paper's authors: whether
the post-hoc t-tests were made across participants or in the group ANOVA, and
whether bin 1 is the first FIR bin; whether the small-volume correction was at
the peak or the cluster level; where and how the PMvi interaction was tested;
and whether the group analyses modelled the correlation between time bins.

The author's points on the protocol: it does not say what to do when one of two
allowed readings cannot be run because data are missing, and the other was run,
marked as assumed and shown with an approximation of the missing one; it does
not say how to judge a claim when part of its criterion cannot be tested, and
the partial outcome was used for `fig4g-ifg-triang-shifted` and
`fig4h-lingual-deactivation`, with the untested part noted; it says the rule for
several readings does not apply to a claim of absence, but these criteria list
two correction levels, which for `roi-rendering-absent` give the same outcome;
it asks each finding cell to load only what it needs, and two reuse data already
in memory to avoid another slow download; and it does not say whether reduced
arrays may be kept on disk during development, and a temporary file was kept
outside the repository.
E
cat > summaries/maffei-2020-01.md <<'E'
Most of the paper's regional brain findings held up in this data, but only against the authors' own group maps, and the behavioural findings could not be tested. Language affected the left fusiform gyrus, right occipito-temporal sulcus, precuneus and left dorsal premotor cortex, forward or backward playback affected the intraparietal sulci and Broca's area (PMvi), and the two interacted in the pars triangularis. The interaction in PMvi did not reproduce, and the paper does not make clear how it was tested. The fusiform shift from an early Italian to a late Arabic preference held only in part, with one late time bin narrowly missing significance. Behavioural responses, participants' images and the comparison of all clips with rest are not deposited.
E
wc -w summaries/maffei-2020-01.md docs/pilot-notes/maffei-2020-01.md
grep -nE '—|–|\brather\b|\*\*' summaries/maffei-2020-01.md docs/pilot-notes/maffei-2020-01.md
awk 'length>80' docs/pilot-notes/maffei-2020-01.md; git status --short docs summaries; cat docs/pilot-notes/maffei-2020-01.md
```

```
{'id': '4575702', 'catalystneuro': []} True
 120 summaries/maffei-2020-01.md
1122 docs/pilot-notes/maffei-2020-01.md
1242 total
?? docs/pilot-notes/maffei-2020-01.md
?? summaries/maffei-2020-01.md
# maffei-2020, Maffei et al. 2020

Eighteen claims reproduced on the dataset, four partially, four not reproduced
and 16 blocked for missing data. Ten outcomes rest on an assumption: nine
time-course claims on t-contrasts in the group ANOVA with its pooled error, on
bin 1 being the first FIR bin and on the sign of each contrast, and
`roi-language-ffa-pits` on small-volume correction at the peak level. Both
verification rounds agreed with all 42 outcomes and nothing was proposed after
the second, so there was no third round. It pins Zenodo record 4575702. The
paper, Maffei et al., "Sensitivity of occipito-temporal cortex, premotor and
Broca's areas to visible speech gestures in a familiar language" (PLoS ONE,
doi:10.1371/journal.pone.0234695), shows silent clips of Italian and Arabic
speakers, played forward or backward, to Italian volunteers with no familiarity
with Arabic, and reports from fMRI in 20 of them where the time course of the
[... 76 more lines not kept]
```

**Agent**

Two corrections: the final author run took 228 s after an earlier 318 s, and the summary must be under 120 words and should mention the precuneus reversal.

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/maffei-2020-01.md'
s=open(p).read()
a="""session ran from about 12:18 to 12:46 UTC, and the notebook ran in 228 s at
first, nearly all of it reading from Zenodo, and 92 s at the end. Zenodo
returned one 504 error during development, so the loader now retries.
"""
b="""session ran from about 12:18 to 12:46 UTC, and the notebook ran in 318 s and
then 228 s, nearly all of it reading from Zenodo, and in 92 s after round 2.
Zenodo returned one 504 error during development, so the loader now retries.
"""
assert a in s
open(p,'w').write(s.replace(a,b))
E
cat > summaries/maffei-2020-01.md <<'E'
Most of the paper's regional brain effects held up, though only as checked in the authors' own group maps, and its behavioural findings could not be tested because no responses are deposited. Language affected the left fusiform gyrus, right occipito-temporal sulcus, precuneus and left premotor cortex, forward or backward playback affected the intraparietal sulci and PMvi in Broca's area, and the two interacted in the pars triangularis. Their interaction in PMvi did not reproduce, and the table the paper cites for it has no such entry. The fusiform shift from an early Italian to a late Arabic preference held only in part, and the opposite pattern in the precuneus did not reproduce, because late differences missed significance.
E
wc -w summaries/maffei-2020-01.md; git status --short docs summaries
```

```
117 summaries/maffei-2020-01.md
?? docs/pilot-notes/maffei-2020-01.md
?? summaries/maffei-2020-01.md
```

**Agent**

# maffei-2020, Maffei et al. 2020

Eighteen claims reproduced on the dataset, four partially, four not reproduced
and 16 blocked for missing data. Ten outcomes rest on an assumption: nine
time-course claims on t-contrasts in the group ANOVA with its pooled error, on
bin 1 being the first FIR bin and on the sign of each contrast, and
`roi-language-ffa-pits` on small-volume correction at the peak level. Both
verification rounds agreed with all 42 outcomes and nothing was proposed after
the second, so there was no third round. It pins Zenodo record 4575702. The
paper, Maffei et al., "Sensitivity of occipito-temporal cortex, premotor and
Broca's areas to visible speech gestures in a familiar language" (PLoS ONE,
doi:10.1371/journal.pone.0234695), shows silent clips of Italian and Arabic
speakers, played forward or backward, to Italian volunteers with no familiarity
with Arabic, and reports from fMRI in 20 of them where the time course of the
response depends on the language, on the rendering mode (forward or backward)
and on their interaction. The claims were written from the version of record
without its figure images; the supplement is four example clips, and the paper
links no code. The record holds three group-level SPM12 analyses, so the
regional effects and the differences between conditions over time could be
tested, while the 12 behavioural claims, the motion energy of the clips, the
network engaged by all clips against rest (Figure 2), the lack of a preference
for Italian Forward clips in the pars triangularis and the analysis with error
trials could not. All 22 peaks of Table 1 come out at their printed coordinates
and F values and all ten cluster sizes match to the voxel, but the table is
compared with the authors' own group maps, not with an analysis from
participants' data. The left posterior fusiform gyrus is more active for Italian
in bins 1 to 3 and for Arabic in bins 6 to 8, but bin 7 narrowly fails (q =
0.0515), so that claim is partial, as is the early Forward preference of the
right intraparietal sulcus and left FGb, where FGb fails in bin 2 (q = 0.063).
The claims on the pars triangularis and the lingual gyrus are partial because
the responses against rest cannot be read. The precuneus reversal is not
reproduced, as Italian is above Arabic in bins 7 and 8 but not significantly
after FDR (q = 0.071 and 0.152). The interaction in the left PMvi is not
reproduced either (F = 0.87, p = 0.57 at the PMvi peak of Table 1), nor is its
late peak for Italian Forward clips, and `roi-rendering-absent` fails because
the left FFA passes the threshold of 0.0042 at the peak level (p-FWE = 0.0028)
and the TVSA at the cluster level (0.0037). With an approximate t(19) across
participants `fig4-iog-ots-like-fga` and `fig4d-left-ips-trend` would not be
reproduced and `fig5a-pmvs-pmd-late-italian` would be partial. Round 1 found
that these conclusions did not state their dependence on the pooled t, that the
time bins are not independent as the deposited model assumes, and that the
correlations of the lingual gyrus time courses had been set against a statement
of the paper they do not test; in reply the text was corrected and a variant
with dependent bins, not the paper's method, was added, in which the precuneus,
left FGb and right intraparietal clusters lose whole-brain significance and
`roi-rendering-absent` would be reproduced. Round 2 found sentences the outputs
did not support, among them a run time of five minutes in the README and
round 1 responses that described changes the conclusion cells did not have,
which were corrected. The author asked a reader no questions. The author's
session ran from about 12:18 to 12:46 UTC, and the notebook ran in 318 s and
then 228 s, nearly all of it reading from Zenodo, and in 92 s after round 2.
Zenodo returned one 504 error during development, so the loader now retries.

The group analysis of all stimuli against rest, one of the four ANOVAs of the
paper and the source of Figure 2, is not in the record, so no response level
against rest can be read and the time courses of Figures 4 and 5 can be rebuilt
only as differences between conditions (major). The participants' contrast
images (240 per analysis) are missing, and SPM.mat lists them only by their old
paths on the authors' disk, so the group models cannot be fitted again and
tests across participants cannot be repeated (major). The behavioural responses
of the three experiments and the 160 clips are missing too, so Figure 1 and the
motion energy check cannot be tested (major). No file says which condition is
positive in each contrast or gives the first-level weights, and there is no
README; the paper's order of conditions gives all 19 phases it describes their
stated direction (minor). The record holds the same three files (same MD5) as
record 3881470, the one the paper cites, under a separate concept DOI, and
neither record names the other (minor). In the paper, the text cites Table 1
for the PMvi interaction, but the table has no such row, and the statement that
no posterior region shows a main effect of rendering mode does not hold in the
deposited map unless the degrees of freedom are reduced for dependent bins. The
deposited SPM.mat files model unequal variances but no covariance between bins,
while neighbouring bins correlate at 0.19 to 0.25 in the residuals (-0.09
expected if independent). Four questions are put to the paper's authors: whether
the post-hoc t-tests were made across participants or in the group ANOVA, and
whether bin 1 is the first FIR bin; whether the small-volume correction was at
the peak or the cluster level; where and how the PMvi interaction was tested;
and whether the group analyses modelled the correlation between time bins.

The author's points on the protocol: it does not say what to do when one of two
allowed readings cannot be run because data are missing, and the other was run,
marked as assumed and shown with an approximation of the missing one; it does
not say how to judge a claim when part of its criterion cannot be tested, and
the partial outcome was used for `fig4g-ifg-triang-shifted` and
`fig4h-lingual-deactivation`, with the untested part noted; it says the rule for
several readings does not apply to a claim of absence, but these criteria list
two correction levels, which for `roi-rendering-absent` give the same outcome;
it asks each finding cell to load only what it needs, and two reuse data already
in memory to avoid another slow download; and it does not say whether reduced
arrays may be kept on disk during development, and a temporary file was kept
outside the repository.

---

Most of the paper's regional brain effects held up, though only as checked in the authors' own group maps, and its behavioural findings could not be tested because no responses are deposited. Language affected the left fusiform gyrus, right occipito-temporal sulcus, precuneus and left premotor cortex, forward or backward playback affected the intraparietal sulci and PMvi in Broca's area, and the two interacted in the pars triangularis. Their interaction in PMvi did not reproduce, and the table the paper cites for it has no such entry. The fusiform shift from an early Italian to a late Arabic preference held only in part, and the opposite pattern in the precuneus did not reproduce, because late differences missed significance.

## End of run

12 turns, 1 minutes, $0.99 at API prices, result: success.
