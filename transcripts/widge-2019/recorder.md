# widge-2019 · recorder · run 52011690186

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | head -5; ls -la transcripts/widge-2019; python tools/readme_row.py widge-2019; wc attempts/widge-2019-01.yaml claims/widge-2019.yaml
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c8c3d8f-2a6e-4dbb-b3cd-fbff42023d8a/tool-results/bheq4vyer.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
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

**Agent calls Bash**

```bash
cat claims/widge-2019.yaml; grep -n -B3 -A40 'ds001784' targets/dandisets.json | head -90
```

**Agent calls Bash**

```bash
cat attempts/widge-2019-01.yaml
```

```
<persisted-output>
Output too large (123.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c8c3d8f-2a6e-4dbb-b3cd-fbff42023d8a/tool-results/b83rdzllx.txt

Preview (first 2KB):
schema_version: 3
id: widge-2019-01
datasets:
- archive: openneuro
  id: ds001784
  version: 1.1.2
  doi: 10.18112/openneuro.ds001784.v1.1.2
  relation: primary
paper: doi:10.1038/s41467-019-09557-4
date: '2026-12-26'
entry: widge-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

```
<persisted-output>
Output too large (61KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c8c3d8f-2a6e-4dbb-b3cd-fbff42023d8a/tool-results/bmxg2qswt.txt

Preview (first 2KB):
# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
# dataset ds001784.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
# The peer review file was not read. The dataset was not looked at.
#
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c8c3d8f-2a6e-4dbb-b3cd-fbff42023d8a/tool-results/bheq4vyer.txt",
 "allow_large": true
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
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
[... 516 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/widge-2019-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: widge-2019-01
3	datasets:
4	- archive: openneuro
5	  id: ds001784
6	  version: 1.1.2
7	  doi: 10.18112/openneuro.ds001784.v1.1.2
8	  relation: primary
9	paper: doi:10.1038/s41467-019-09557-4
10	date: '2026-12-26'
11	entry: widge-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1648 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c8c3d8f-2a6e-4dbb-b3cd-fbff42023d8a/tool-results/bmxg2qswt.txt",
 "allow_large": true
}
```

```
1	# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
2	# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
3	# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
4	# dataset ds001784.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
9	# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
10	# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
11	# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
12	# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
13	# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
14	# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
15	# The peer review file was not read. The dataset was not looked at.
16	#
17	# Code read: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit
18	# 16347125634f584175dcb16427db6a99740319fd. It holds notebooks for preprocessing
19	# (afMSIT_Preprocessing.ipynb), the EEG analyses (afMSIT_Primary.ipynb) and the figures
20	# (figures_01 original submission, figures_02 revision, figures_03 accepted version), and command
[... 939 more lines not kept]
```

**Agent calls Bash**

```bash
wc transcripts/widge-2019/*; cat transcripts/widge-2019/author-report.md | head -c 28000
```

```
96   1268   7544 transcripts/widge-2019/author-report.md
    34    492   3144 transcripts/widge-2019/author-revise-1-report.md
  2706  26496 209056 transcripts/widge-2019/author-revise-1.md
    25    427   2512 transcripts/widge-2019/author-revise-2-report.md
  1298  11461  93298 transcripts/widge-2019/author-revise-2.md
  3880  34394 296487 transcripts/widge-2019/author.md
    25    382   2384 transcripts/widge-2019/claims-check-report.md
   727   4030  29567 transcripts/widge-2019/claims-check.md
    42    535   3070 transcripts/widge-2019/claims-report.md
  1841  12577  86081 transcripts/widge-2019/claims.md
   115   2055  12371 transcripts/widge-2019/verifier-1-report.md
   645   5317  39783 transcripts/widge-2019/verifier-1.md
    84   1460   8776 transcripts/widge-2019/verifier-2-report.md
   456   3750  26263 transcripts/widge-2019/verifier-2.md
 11974 104644 820336 total
The Widge 2019 attempt is written, run from a clean environment and handed over for verification. Of 39 claims, 16 are reproduced, 6 partially reproduced, 10 not reproduced and 7 blocked for missing data. `entry.py check` gives 0 errors, and nothing was committed. I have not verified my own work.

The record is `attempts/widge-2019-01.yaml` and the entry is `entries/widge-2019/`.

## 1. Outcomes
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/widge-2019; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md verifier-1-report.md
```

```
I wrote `claims/widge-2019.yaml` with 37 claims, and nothing is committed. All 37 quotes pass the checker, and the file fits the schema. The checker still exits non-zero because 0.86, 0.51 and 0.88 are printed only inside Figure 5a and 5b. I confirmed them there, and the file's opening comment says so.

## Text read
- **Paper:** the version of record from Europe PMC (PMC6449385), with main text, Methods, legends and Table 1.
- **Supplement:** the one Supplementary Information PDF (Figures 1 to 7, Table 1).
- **Main figures:** `paper/` has no main-text PDF, so I downloaded the figure files from the same Europe PMC record.
- **Code:** the authors' GitHub repository `EMOTE-afMSIT` at commit `16347125`.
- **Not opened:** the dataset and the peer review file.

## Counts
| Claims | Quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 37 | 37 | 20 | 37 | 15 |

## Details the paper leaves open, with the readings named
- **224 ms and 34 ms response time effects:** the model coefficient, or the difference in raw means.
- **72 ms valence effect:** the coefficient over four rating steps, or the observed means.
- **Error rate:** wrong answers only, or wrong plus missed.
- **EEfRT (second task):**
  - The 66.1 ms median difference is either pooled or per subject.
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/widge-2019/verifier-2-report.md; grep -n 'ds001784' -B12 -A25 targets/dandisets.json | cut -c1-600; cat summaries/README.md docs/pilot-notes/README.md 2>/dev/null | head -60; cat summaries/adams-2017-01.md summaries/allen-2026-01.md; ls questions | grep widge; git status --short
```

```
cat: transcripts/widge-2019/verifier-2-report.md: No such file or directory
grep: targets/dandisets.json: No such file or directory
cat: summaries/adams-2017-01.md: No such file or directory
cat: summaries/allen-2026-01.md: No such file or directory
ls: cannot access 'questions': No such file or directory
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
?? ../../.vscode
?? ../../.zprofile
?? ../../.zshrc
?? ../../scripts
```

**Agent calls Bash**

```bash
cd  cat transcripts/widge-2019/verifier-2-report.md; grep -n 'ds001784' -B12 -A25 targets/dandisets.json | cut -c1-600; cat summaries/adams-2017-01.md summaries/allen-2026-01.md summaries/README.md; ls questions | grep widge; wc -w docs/pilot-notes/{adams,aimon,alasfour,allen,alonso}-20*-01.md
```

```
**Verifier report, round 2: Widge et al. 2019, ds001784 v1.1.2**

Cell numbers count all cells from 0. The claims file has 39 claims and the attempt record covers the same 39: 17 reproduced, 7 partially reproduced, 8 not reproduced, 7 blocked. The Summary (cell 134) and README agree with these counts. I did not re-run the notebook.

## 1. Outcomes

**I agree with all 39 stated outcomes.** Each follows from its criterion and the printed output. These need a comment:

| Claim | Comment |
|---|---|
| `fig3d-dbs-theta-aifg-resp` (reproduced) | It passes in 3 of 5 seeds, and corrected p is 0.039 with 10,000 permutations (cell 51). It is correctly marked seed sensitive. |
| `figs1-no-eeg-dbs-interference-interaction` (reproduced) | It fails in 3 of 5 seeds. The claim's first seed (0.060) and 10,000 permutations (0.068) support the outcome (cell 109). |
| `fig4g-interference-arousal-only` (partial) | This is right under the protocol's seed rule, but it is the weakest outcome. The 10,000-permutation run gives not reproduced (cell 97), and the notes say so. |
| `figs3-dbs-theta-left-favored` (reproduced; round 1: not reproduced) | It holds under all five seeds, with a lowest left share of 50.1% (cell 57). See 2b for the stated reason for the change. |
| `figs7-interference-alpha-beta-timing` (partial) | The outcome rests on a rule this attempt added. The rule is now stated, and so is the strict reading (not reproduced). |

**Assumptions (`assumed: true`).** All three are stated and reasonable.
- **`fig3cd-task-theta-aifg`:** the sentence is taken to mean all trials together. The paper's own OFF curve dips below zero, which supports this.
- **`results-aifg-largest-theta-effects`:** the task effect is measured from 0 to 400 ms. The outcome is the same in every variant.
- **`figs4c-resting-theta-per-subject`:** a change means p < 0.05 over a subject's epochs. This decides the outcome, because the 1 dB reading gives the paper's counts. The notes say so.
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rlI 'ds001784' --include=*.json --include=*.yaml --include=*.md . | grep -v '^./entries/widge\|transcripts' | head -20; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:8] if isinstance(d,dict) else d[0])
def walk(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('widge' in v.lower() or '001784' in v) for v in o.values()): print(p,o)
        for k,v in o.items(): walk(v,p+'/'+str(k)); 
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'/'+str(i))
walk(d)
E
grep -rhoiE 'openneuro[^.]{0,200}(dandisets.json|catalystneuro)[^.]*' docs/agents/recorder.md docs/*.md | head
ls targets; ls -t docs/pilot-notes | head -3; grep -liE 'openneuro' docs/pilot-notes/*.md | head -4
```

```
grep: ./.mcp.json: Permission denied
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds001784.yaml
./papers/datasets/widge-2019.yaml
./attempts/widge-2019-01.yaml
./claims/widge-2019.yaml
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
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
[... 11 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this dataset, which is listed in `targets/openneuro.json`. I'm checking that entry for a `catalystneuro` value.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if '001784' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
print(d['source'])
E
cat papers/match/openneuro-ds001784.yaml | head -40; head -c 1500 docs/pilot-notes/holtze-2021-01.md; grep -n "catalystneuro" -i docs/agents/recorder.md
```

```
{
 "id": "ds001784",
 "name": "Effects of ON/OFF deep brain stimulation on cognitive control in treatment-resistant depression (EEG)",
 "url": "https://openneuro.org/datasets/ds001784/versions/1.1.2",
 "doi": "10.18112/openneuro.ds001784.v1.1.2",
 "published_version": "1.1.2",
 "git_commit": "33d23e7c46a5d8e6a2a46b76d0427d654a15e3b6",
 "versions": 8,
 "latest": true,
 "published": "2019-09-12",
 "license": "CC0",
 "bids_version": "1.2.0",
 "modalities": [
  "t1w",
  "beh",
  "channels"
 ],
 "subjects": 14,
 "sessions": [],
 "tasks": [
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
paras=["""Seventeen claims reproduced on the dataset, seven partially, eight not reproduced and seven blocked, all seven for missing data. Three outcomes rest on an assumption: `fig3cd-task-theta-aifg`, that theta above baseline for the entire period is about all trials together, `results-aifg-largest-theta-effects`, that the task effect is measured from 0 to 400 ms after the task stimulus, and `figs4c-resting-theta-per-subject`, that a change is one with p < 0.05 over a subject's epochs. Three are marked sensitive to the seed: `fig3d-dbs-theta-aifg-resp`, `figs1-no-eeg-dbs-interference-interaction` and `fig4g-interference-arousal-only`. The first verification round agreed with all 39 outcomes, then 16, 6, 10 and 7, but raised problems that bore on them; in reply `figs3-dbs-theta-left-favored` moved from not reproduced to reproduced and `fig4g-interference-arousal-only` from not reproduced to partially reproduced. The second round agreed with all 39, and nothing was proposed after it, so there was no third round. It pins version 1.1.2. The paper, Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty, "Deep brain stimulation of the internal capsule enhances human cognitive control and prefrontal cortex function" (Nature Communications, doi:10.1038/s41467-019-09557-4), tests 14 patients with DBS of the ventral capsule/ventral striatum (VCVS), ON and OFF, on the Multi-Source Interference Task (MSIT) with emotional pictures, with EEG analysed in 8, and reports faster responses with DBS, more theta power in medial and lateral PFC, and a theta change that tracks the clinical response. The claims were written from the version of record and its supplement, and the authors' code (EMOTE-afMSIT) was read for parameters the Methods leave open. The behavioral claims that need no picture ratings, the sensor and source EEG claims, the resting EEG and the clinical correlations could be tested; the three claims on the subjects' own ratings, the three on the EEfRT effort task and the one on epilepsy patients could not. The behavior reproduces: interference slows responses by 223.9 ms (224 in the paper), DBS speeds them by 36.9 ms (34), a match in size that depends on the outlier rule, and the error rates are 1.74% and 1.69% exactly. At FCz, which needs no head model, both evoked potential claims reproduce. In left aIFG the DBS theta cluster around the response runs from -179 to 91 ms (-199 to 120 in the paper; corrected p = 0.042, significant under three of five seeds), but the one after the stimulus covers 50.5% of the decision period against the 90% asked for, and neither is significant without sub-01. DBS clusters are found in 8 labels in theta and 4 in alpha and beta together, where the paper has 3 in those two bands, and Fz ranks third of 46 channels for task theta, behind its neighbours AF1 and AFz. Theta in left aIFG does not correlate with the depression score change (r = -0.21 against 0.76), and it separates responders with an area of 0.60 against 0.87. With the normalization of the authors' code the area is 0.867 and `fig3ef-dbs-specific-to-theta`, `figs4a-no-interference-theta-fz` and `figs6-theta-rt-correlation` would reproduce as well, while the depression correlation (r = 0.60, p = 0.12) would still not be significant. On source evoked potentials, left dACC has no significant interference cluster and DBS has 18 clusters in nine labels where the paper has none; these claims rest on head models built from the deposited MRI in place of the paper's, so the record says the failures cannot be assigned to the paper. Round 1 found that the head models were only weakly tested, that the registration of sub-01 was unverified, that the normalization decides several outcomes and that the partial rule for `figs7-interference-alpha-beta-timing` was the author's own. In reply the cap of sub-01, which a fit to the scalp alone turns back by 20 degrees, was registered with the help of the other seven caps, the noise covariance was computed as in MNE-Python 0.12, as version 1.13 gave results that differed between processors, and variants of the head model, runs without sub-01 and tests with 10,000 permutations were added; `fig4g-interference-arousal-only` does not survive the last. Round 2 found that effects of the seed were reported as effects of a variant and that the two changed outcomes were credited to the registration without support; in reply every variant was run under its own claim's seed, and a run that changes the registration alone showed that both outcomes do rest on it. The author's work ran from 13:27 to about 15:40 UTC, and the notebook took 21 minutes at first and 27 at the end. Nothing failed in the final run.""",
"""The subjects' own valence and arousal ratings, which the paper uses in its behavioral model and as covariates of every EEG regression, are not in the dataset; the valence and arousal columns hold the published norms, the same for all 14 subjects (major). The source time courses that the Data availability statement says are deposited are missing, as are the head models and electrode coregistration needed to compute them, which the README offers on request in the case of the head models, and the EEfRT data (major). The digitized fiducials of sub-01 are wrong: the nasion is 25 mm in front of the line between the ears, against 95 to 117 mm in the other seven recordings (major). In sub-06, sub-07, sub-08 and sub-10 the MSIT stimulus follows the picture by 0.716 s, against 0.416 s in the other ten and the 0.4 s stated, and three of the four have response times above the 1.5 s a trial is said to allow (53 trials, up to 2.7 s), with the two task versions not described (major). Four findings are minor: seven of the eight concatenated task recordings mark the extra head points as EEG electrodes (168 to 229 points for 60 electrodes); missed trials are coded -1, x or -3 where the sidecar says NaN, so a mean response time taken from the column as it is comes out too low; the recording of sub-13 has 16 s set to exactly zero, which the README of the derivatives does not mention; and 142 of the 160 FreeSurfer label files have zero in place of all vertex coordinates. The published code divides each trial's power by its own median over time and takes the baseline as a median, which the Methods do not describe and which changes outcomes here. The outlier rule for response times keeps 3821 trials as the code reads it and 3857 as a density, where the paper keeps 3785. In the paper, the resting recordings are given as at least 2 min and as 1 min each with eyes open and closed, where the deposited ones last 61 to 106 s; resting data are said to be collected in four subjects and analysed in five; and the 72 ms and 59 ms printed in Supplementary Figure 1 do not fit the lines drawn there. Six questions are put to the paper's authors: whether that version of the code made the published figures, which outlier rule and order of exclusions give 3785 trials, on what scale the 72 ms and 59 ms are, whether theta above baseline refers to all trials or to each DBS state, how the labels were ranked to call anterior IFG the largest, and what counted as a change in resting theta in one subject.""",
"""The author's points on the protocol: it does not say which seed applies when several claims use one test, and giving each claim its own in place of one per test family moved `fig3d-dbs-theta-aifg-resp` from not reproduced to reproduced, a change made before the new result was seen; some readers need a file path where no files may be on disk, and temporary files in memory were used; it does not say when a substitute for missing head models is acceptable and when to block; it does not cover a missing input that is only a covariate, and the claims about ratings were blocked and the norms used elsewhere; it is unclear whether `assumed` applies when the criterion itself makes the choice; `handover` removes conclusions but not outcomes printed by code, so the verifier can see them; and it gives no place for corrections made after early results were seen, of which three source steps were listed as deviations."""]
open('docs/pilot-notes/widge-2019-01.md','w').write('# widge-2019, Widge et al. 2019\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in paras)+'\n')
s="""The paper's main behavioral finding holds up in this data: deep brain stimulation of the internal capsule speeds responses in a conflict task without changing the error rate. Its main EEG finding holds in part: stimulation raises theta power in medial and lateral prefrontal cortex, but in left inferior frontal cortex the increase covers only half of the decision period and depends on one subject. The reported link between theta change and clinical response did not reproduce, most likely because the published code normalizes power in a way the Methods do not describe. Stimulation also altered source evoked potentials, unlike in the paper, but the original head models are not deposited. The effort task could not be tested, as its data are missing."""
open('summaries/widge-2019-01.md','w').write(s+'\n')
print(len(s.split()))
E
python3 $TMPDIR/n.py; wc -w docs/pilot-notes/widge-2019-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/widge-2019-01.md summaries/widge-2019-01.md; tail -c 200 summaries/adams-2017-01.md | od -c | tail -2; git status --short docs summaries; cat docs/pilot-notes/widge-2019-01.md
```

```
123
1372 docs/pilot-notes/widge-2019-01.md
0000300   r   o   d   u   c   e   .  \n
0000310
?? docs/pilot-notes/widge-2019-01.md
?? summaries/widge-2019-01.md
# widge-2019, Widge et al. 2019

Seventeen claims reproduced on the dataset, seven partially, eight not
reproduced and seven blocked, all seven for missing data. Three outcomes rest
on an assumption: `fig3cd-task-theta-aifg`, that theta above baseline for the
entire period is about all trials together,
`results-aifg-largest-theta-effects`, that the task effect is measured from 0
to 400 ms after the task stimulus, and `figs4c-resting-theta-per-subject`, that
a change is one with p < 0.05 over a subject's epochs. Three are marked
sensitive to the seed: `fig3d-dbs-theta-aifg-resp`,
`figs1-no-eeg-dbs-interference-interaction` and
`fig4g-interference-arousal-only`. The first verification round agreed with all
39 outcomes, then 16, 6, 10 and 7, but raised problems that bore on them; in
reply `figs3-dbs-theta-left-favored` moved from not reproduced to reproduced
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("are missing, as are the head models and electrode coregistration needed to compute them, which the README offers on request in the case of the head models, and the EEfRT data (major)","are missing, as are the head models, which the README says can be shared on request, the electrode coregistration and the EEfRT data (major)")
r("as version 1.13 gave results that differed between processors,","as by the author's account version 1.13 gave results that differed between processors,")
r("DBS clusters are found in 8 labels in theta and 4 in alpha and beta together,","Summed over the two time-locks, DBS clusters are found in 8 labels in theta and 4 in alpha and beta,")
i=t.index('s="""'); j=t.index('"""',i+5)
t=t[:i]+'''s="""The paper's main behavioral finding holds up in this data: deep brain stimulation of the internal capsule speeds responses in a conflict task without changing the error rate. Its main EEG finding holds in part: stimulation raises prefrontal theta power, but in left inferior frontal cortex the increase covers about half of the decision period and depends on one subject. The link between theta change and clinical response did not reproduce, most likely because the published code normalizes power in a way the Methods do not describe; with that code the match is closer. Stimulation also altered source evoked potentials, unlike in the paper, but the original head models are not deposited. The effort task could not be tested, as its data are missing.'''+t[j:]
open(p,'w').write(t)
E
python3 $TMPDIR/n.py; grep -niE '—|–|\brather\b|\*\*' docs/pilot-notes/widge-2019-01.md summaries/widge-2019-01.md; git status --short docs summaries attempts claims entries; cat summaries/widge-2019-01.md
```

```
124
?? docs/pilot-notes/widge-2019-01.md
?? summaries/widge-2019-01.md
The paper's main behavioral finding holds up in this data: deep brain stimulation of the internal capsule speeds responses in a conflict task without changing the error rate. Its main EEG finding holds in part: stimulation raises prefrontal theta power, but in left inferior frontal cortex the increase covers about half of the decision period and depends on one subject. The link between theta change and clinical response did not reproduce, most likely because the published code normalizes power in a way the Methods do not describe; with that code the match is closer. Stimulation also altered source evoked potentials, unlike in the paper, but the original head models are not deposited. The effort task could not be tested, as its data are missing.
```

**Agent**

Still over 120 words, so I'm trimming the summary.

**Agent calls Bash**

```bash
cat > summaries/widge-2019-01.md <<'E'
The paper's main behavioral finding holds up in this data: deep brain stimulation of the internal capsule speeds responses in a conflict task without changing the error rate. Its main EEG finding holds in part: stimulation raises prefrontal theta power, but in left inferior frontal cortex the increase covers about half of the decision period and depends on one subject. The link between theta change and clinical response did not reproduce, most likely because the published code normalizes power in a way the Methods do not describe. Stimulation also altered source evoked potentials, unlike in the paper, but the original head models are not deposited. The effort task could not be tested, as its data are missing.
E
wc -w summaries/widge-2019-01.md; cat docs/pilot-notes/widge-2019-01.md
```

```
117 summaries/widge-2019-01.md
# widge-2019, Widge et al. 2019

Seventeen claims reproduced on the dataset, seven partially, eight not
reproduced and seven blocked, all seven for missing data. Three outcomes rest
on an assumption: `fig3cd-task-theta-aifg`, that theta above baseline for the
entire period is about all trials together,
`results-aifg-largest-theta-effects`, that the task effect is measured from 0
to 400 ms after the task stimulus, and `figs4c-resting-theta-per-subject`, that
a change is one with p < 0.05 over a subject's epochs. Three are marked
sensitive to the seed: `fig3d-dbs-theta-aifg-resp`,
`figs1-no-eeg-dbs-interference-interaction` and
`fig4g-interference-arousal-only`. The first verification round agreed with all
39 outcomes, then 16, 6, 10 and 7, but raised problems that bore on them; in
reply `figs3-dbs-theta-left-favored` moved from not reproduced to reproduced
and `fig4g-interference-arousal-only` from not reproduced to partially
reproduced. The second round agreed with all 39, and nothing was proposed after
it, so there was no third round. It pins version 1.1.2. The paper, Widge,
Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty, "Deep
brain stimulation of the internal capsule enhances human cognitive control and
[... 93 more lines not kept]
```

**Agent**

# widge-2019, Widge et al. 2019

Seventeen claims reproduced on the dataset, seven partially, eight not
reproduced and seven blocked, all seven for missing data. Three outcomes rest
on an assumption: `fig3cd-task-theta-aifg`, that theta above baseline for the
entire period is about all trials together,
`results-aifg-largest-theta-effects`, that the task effect is measured from 0
to 400 ms after the task stimulus, and `figs4c-resting-theta-per-subject`, that
a change is one with p < 0.05 over a subject's epochs. Three are marked
sensitive to the seed: `fig3d-dbs-theta-aifg-resp`,
`figs1-no-eeg-dbs-interference-interaction` and
`fig4g-interference-arousal-only`. The first verification round agreed with all
39 outcomes, then 16, 6, 10 and 7, but raised problems that bore on them; in
reply `figs3-dbs-theta-left-favored` moved from not reproduced to reproduced
and `fig4g-interference-arousal-only` from not reproduced to partially
reproduced. The second round agreed with all 39, and nothing was proposed after
it, so there was no third round. It pins version 1.1.2. The paper, Widge,
Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty, "Deep
brain stimulation of the internal capsule enhances human cognitive control and
prefrontal cortex function" (Nature Communications,
doi:10.1038/s41467-019-09557-4), tests 14 patients with DBS of the ventral
capsule/ventral striatum (VCVS), ON and OFF, on the Multi-Source Interference
Task (MSIT) with emotional pictures, with EEG analysed in 8, and reports faster
responses with DBS, more theta power in medial and lateral PFC, and a theta
change that tracks the clinical response. The claims were written from the
version of record and its supplement, and the authors' code (EMOTE-afMSIT) was
read for parameters the Methods leave open. The behavioral claims that need no
picture ratings, the sensor and source EEG claims, the resting EEG and the
clinical correlations could be tested; the three claims on the subjects' own
ratings, the three on the EEfRT effort task and the one on epilepsy patients
could not. The behavior reproduces: interference slows responses by 223.9 ms
(224 in the paper), DBS speeds them by 36.9 ms (34), a match in size that
depends on the outlier rule, and the error rates are 1.74% and 1.69% exactly.
At FCz, which needs no head model, both evoked potential claims reproduce. In
left aIFG the DBS theta cluster around the response runs from -179 to 91 ms
(-199 to 120 in the paper; corrected p = 0.042, significant under three of five
seeds), but the one after the stimulus covers 50.5% of the decision period
against the 90% asked for, and neither is significant without sub-01. Summed
over the two time-locks, DBS clusters are found in 8 labels in theta and 4 in
alpha and beta, where the paper has 3 in those two bands, and Fz ranks third of
46 channels for task theta, behind its neighbours AF1 and AFz. Theta in left
aIFG does not correlate with the depression score change (r = -0.21 against
0.76), and it separates responders with an area of 0.60 against 0.87. With the
normalization of the authors' code the area is 0.867 and
`fig3ef-dbs-specific-to-theta`, `figs4a-no-interference-theta-fz` and
`figs6-theta-rt-correlation` would reproduce as well, while the depression
correlation (r = 0.60, p = 0.12) would still not be significant. On source
evoked potentials, left dACC has no significant interference cluster and DBS
has 18 clusters in nine labels where the paper has none; these claims rest on
head models built from the deposited MRI in place of the paper's, so the record
says the failures cannot be assigned to the paper. Round 1 found that the head
models were only weakly tested, that the registration of sub-01 was unverified,
that the normalization decides several outcomes and that the partial rule for
`figs7-interference-alpha-beta-timing` was the author's own. In reply the cap
of sub-01, which a fit to the scalp alone turns back by 20 degrees, was
registered with the help of the other seven caps, the noise covariance was
computed as in MNE-Python 0.12, as by the author's account version 1.13 gave
results that differed between processors, and variants of the head model, runs
without sub-01 and tests with 10,000 permutations were added;
`fig4g-interference-arousal-only` does not survive the last. Round 2 found that
effects of the seed were reported as effects of a variant and that the two
changed outcomes were credited to the registration without support; in reply
every variant was run under its own claim's seed, and a run that changes the
registration alone showed that both outcomes do rest on it. The author's work
ran from 13:27 to about 15:40 UTC, and the notebook took 21 minutes at first
and 27 at the end. Nothing failed in the final run.

The subjects' own valence and arousal ratings, which the paper uses in its
behavioral model and as covariates of every EEG regression, are not in the
dataset; the valence and arousal columns hold the published norms, the same for
all 14 subjects (major). The source time courses that the Data availability
statement says are deposited are missing, as are the head models, which the
README says can be shared on request, the electrode coregistration and the
EEfRT data (major). The digitized fiducials of sub-01 are wrong: the nasion is
25 mm in front of the line between the ears, against 95 to 117 mm in the other
seven recordings (major). In sub-06, sub-07, sub-08 and sub-10 the MSIT
stimulus follows the picture by 0.716 s, against 0.416 s in the other ten and
the 0.4 s stated, and three of the four have response times above the 1.5 s a
trial is said to allow (53 trials, up to 2.7 s), with the two task versions not
described (major). Four findings are minor: seven of the eight concatenated
task recordings mark the extra head points as EEG electrodes (168 to 229 points
for 60 electrodes); missed trials are coded -1, x or -3 where the sidecar says
NaN, so a mean response time taken from the column as it is comes out too low;
the recording of sub-13 has 16 s set to exactly zero, which the README of the
derivatives does not mention; and 142 of the 160 FreeSurfer label files have
zero in place of all vertex coordinates. The published code divides each
trial's power by its own median over time and takes the baseline as a median,
which the Methods do not describe and which changes outcomes here. The outlier
rule for response times keeps 3821 trials as the code reads it and 3857 as a
density, where the paper keeps 3785. In the paper, the resting recordings are
given as at least 2 min and as 1 min each with eyes open and closed, where the
deposited ones last 61 to 106 s; resting data are said to be collected in four
subjects and analysed in five; and the 72 ms and 59 ms printed in Supplementary
Figure 1 do not fit the lines drawn there. Six questions are put to the paper's
authors: whether that version of the code made the published figures, which
outlier rule and order of exclusions give 3785 trials, on what scale the 72 ms
and 59 ms are, whether theta above baseline refers to all trials or to each DBS
state, how the labels were ranked to call anterior IFG the largest, and what
counted as a change in resting theta in one subject.

The author's points on the protocol: it does not say which seed applies when
several claims use one test, and giving each claim its own in place of one per
test family moved `fig3d-dbs-theta-aifg-resp` from not reproduced to
reproduced, a change made before the new result was seen; some readers need a
file path where no files may be on disk, and temporary files in memory were
used; it does not say when a substitute for missing head models is acceptable
and when to block; it does not cover a missing input that is only a covariate,
and the claims about ratings were blocked and the norms used elsewhere; it is
unclear whether `assumed` applies when the criterion itself makes the choice;
`handover` removes conclusions but not outcomes printed by code, so the
verifier can see them; and it gives no place for corrections made after early
results were seen, of which three source steps were listed as deviations.

The paper's main behavioral finding holds up in this data: deep brain stimulation of the internal capsule speeds responses in a conflict task without changing the error rate. Its main EEG finding holds in part: stimulation raises prefrontal theta power, but in left inferior frontal cortex the increase covers about half of the decision period and depends on one subject. The link between theta change and clinical response did not reproduce, most likely because the published code normalizes power in a way the Methods do not describe. Stimulation also altered source evoked potentials, unlike in the paper, but the original head models are not deposited. The effort task could not be tested, as its data are missing.

## End of run

16 turns, 2 minutes, $1.52 at API prices, result: success.
