# goard-2016 · recorder · run 52037500054

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py goard-2016; ls transcripts/goard-2016 summaries | head -60; wc -c attempts/goard-2016-01.yaml claims/goard-2016.yaml transcripts/goard-2016/*
```

**Agent calls Bash**

```bash
cat attempts/goard-2016-01.yaml
```

**Agent calls Bash**

```bash
cat claims/goard-2016.yaml; grep -n -B12 -A25 'km140' targets/dandisets.json
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/b8ozc6nii.txt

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

```
<persisted-output>
Output too large (71.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/bsmmwxu60.txt

Preview (first 2KB):
# Claims for Goard, Pho, Woodson & Sur (2016), eLife 5:e13764, doi:10.7554/eLife.13764.
#
# Text read: the version of record, full text from PubMed Central (PMC4974053, JATS XML flattened,
# stored 2026-12-20), with its Results, all figure legends, Methods, and the figure supplements,
# whose legends are in the same text. The paper has no other supplement. No PDF was supplied, so
# no figure image was seen: a value shown only in a plot (the class shares of Figure 3C beyond
# those the text gives, the bars of Figure 4D and 4E, the d-prime by delay of Figure 1C) is not
# recorded here.
#
# Code: the paper names no code repository. All analysis was in MATLAB (Methods, Image analysis).
# The Methods and legends are therefore the only source of method, and no code variant is named.
#
# Dataset: DRYAD:km140 (doi:10.5061/dryad.km140). Its archive title and abstract repeat the
# paper's; its usage note describes calcium imaging data from V1, PPC and fMC during the visual
# delayed response task. That note, returned with the description, also gave the name of the one
# deposited file (Goard_DFF_data.zip). No file list was opened and no data were seen. The
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (115.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/b3cgpi0gg.txt

Preview (first 2KB):
schema_version: 3
id: goard-2016-01
datasets:
- archive: dryad
  id: km140
  version: '464'
  doi: 10.5061/dryad.km140
  relation: primary
paper: doi:10.7554/elife.13764
date: 2026-12-26
entry: goard-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/goard-2016/*report.md
```

```
<persisted-output>
Output too large (48.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/bvuosndm2.txt

Preview (first 2KB):
The goard-2016 attempt is written and handed over, but **the plain `python tools/entry.py check` still fails with 1 error, and `check.yml` runs that same check**. The error is `goard.py: names a local path`, meaning the staged Dryad file. With `ENCORE_LOCAL_DATA=/tmp/dryad/km140/464` set, the check gives 0 errors and the clean run passes. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

Of 46 claims, 12 are reproduced, 13 partially reproduced, 6 not reproduced and 15 blocked. An asterisk marks the 20 outcomes that rest on an assumption about method.

| Claim | Outcome |
|---|---|
| fig1c-performance-above-chance | reproduced* |
| fig3a-six-response-types | reproduced* |
| fig3c-v1-stim-only | reproduced |
| fig3c-regional-differences | reproduced* |
| fig2-sustained-delay-activity | reproduced |
| disc-steady-state-delay-activity | reproduced* |
| fig4d-latency-differs-v1-ppc | reproduced* |
| fig4d-latency-same-fmc | reproduced* |
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/b8ozc6nii.txt",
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
[... 572 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/bvuosndm2.txt",
 "allow_large": true
}
```

```
1	The goard-2016 attempt is written and handed over, but **the plain `python tools/entry.py check` still fails with 1 error, and `check.yml` runs that same check**. The error is `goard.py: names a local path`, meaning the staged Dryad file. With `ENCORE_LOCAL_DATA=/tmp/dryad/km140/464` set, the check gives 0 errors and the clean run passes. Nothing is committed, and I did not verify my own work.
2	
3	## 1. Outcomes
4	
5	Of 46 claims, 12 are reproduced, 13 partially reproduced, 6 not reproduced and 15 blocked. An asterisk marks the 20 outcomes that rest on an assumption about method.
6	
7	| Claim | Outcome |
8	|---|---|
9	| fig1c-performance-above-chance | reproduced* |
10	| fig3a-six-response-types | reproduced* |
11	| fig3c-v1-stim-only | reproduced |
12	| fig3c-regional-differences | reproduced* |
13	| fig2-sustained-delay-activity | reproduced |
14	| disc-steady-state-delay-activity | reproduced* |
15	| fig4d-latency-differs-v1-ppc | reproduced* |
16	| fig4d-latency-same-fmc | reproduced* |
17	| fig5b-go-preference | reproduced |
18	| fig5c-regional-dynamics | reproduced* |
19	| fig6a-miss-hit-correlation | reproduced* |
20	| fig7ad-v1-stimulus-axis | reproduced |
[... 503 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/goard-2016-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: goard-2016-01
3	datasets:
4	- archive: dryad
5	  id: km140
6	  version: '464'
7	  doi: 10.5061/dryad.km140
8	  relation: primary
9	paper: doi:10.7554/elife.13764
10	date: 2026-12-26
11	entry: goard-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1718 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec6e2ea3-b21c-4584-85b7-985b3b6b3b4a/tool-results/bsmmwxu60.txt",
 "allow_large": true
}
```

```
1	# Claims for Goard, Pho, Woodson & Sur (2016), eLife 5:e13764, doi:10.7554/eLife.13764.
2	#
3	# Text read: the version of record, full text from PubMed Central (PMC4974053, JATS XML flattened,
4	# stored 2026-12-20), with its Results, all figure legends, Methods, and the figure supplements,
5	# whose legends are in the same text. The paper has no other supplement. No PDF was supplied, so
6	# no figure image was seen: a value shown only in a plot (the class shares of Figure 3C beyond
7	# those the text gives, the bars of Figure 4D and 4E, the d-prime by delay of Figure 1C) is not
8	# recorded here.
9	#
10	# Code: the paper names no code repository. All analysis was in MATLAB (Methods, Image analysis).
11	# The Methods and legends are therefore the only source of method, and no code variant is named.
12	#
13	# Dataset: DRYAD:km140 (doi:10.5061/dryad.km140). Its archive title and abstract repeat the
14	# paper's; its usage note describes calcium imaging data from V1, PPC and fMC during the visual
15	# delayed response task. That note, returned with the description, also gave the name of the one
16	# deposited file (Goard_DFF_data.zip). No file list was opened and no data were seen. The
17	# description names no photoinhibition, video, electrophysiology or histology data.
18	#
19	# The data the paper used, as the paper reports them:
20	# - Imaging. Head-fixed wild-type male mice (8 mice pooled in Figure 5A), GCaMP6s in layer 2/3 of
[... 1303 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if any('km140' in str(v) for v in o.values() if not isinstance(v,(dict,list))) : print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'km140' in str(k): print('KEY',p,k,json.dumps(v)[:3000])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
grep -rl km140 targets; cat summaries/README.md; for f in adams-2017 aimon-2019 alonso-2020 allen-2026; do cat summaries/$f-01.md; echo; done; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source']
targets/dryad.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.

In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximatel
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(ls -t docs/pilot-notes | head -400); do grep -l "DRYAD\|Dryad" docs/pilot-notes/$f; done | head -5; grep -h -i "converted by CatalystNeuro\|not converted" docs/pilot-notes/*.md | sort | uniq -c | sort -rn | head -5; awk 'length>79' docs/pilot-notes/a*.md | wc -l
```

```
docs/pilot-notes/zhao-2024-01.md
docs/pilot-notes/willett-2016-01.md
docs/pilot-notes/wang-2024-01.md
docs/pilot-notes/volfart-2020-01.md
docs/pilot-notes/valerio-2024-01.md
      8 The dandiset was converted by CatalystNeuro (Cody Baker of CatalystNeuro is
      6 The dataset was converted by CatalystNeuro (catalystneuro/buzsaki-lab-to-nwb).
      5 The dandiset was converted by CatalystNeuro
      4 The dataset was converted by CatalystNeuro (Cody Baker of CatalystNeuro is a
      3 The dataset was converted by CatalystNeuro (catalystneuro/shenoy-lab-to-nwb).
90
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('km140' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o,indent=1)[:3500])
        for k,v in o.items():
            if 'km140' in str(k): print('KEY',k,json.dumps(v,indent=1)[:3500])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
ls -la scripts; git log --oneline -3 -- scripts
```

```
/targets/50 {
 "id": "km140",
 "name": "Distinct roles of visual, parietal, and frontal motor cortices in memory-guided sensorimotor decisions",
 "url": "https://datadryad.org/dataset/doi:10.5061/dryad.km140",
 "doi": "10.5061/dryad.km140",
 "published_version": "464",
 "version_number": 1,
 "published": "2017-07-27",
 "license": "https://spdx.org/licenses/CC0-1.0.html",
 "asset_count": 2,
 "size_gb": 0.5429,
 "data_standards": [
  "text",
  "zip"
 ],
 "files": [
  {
   "path": "Goard_DFF_data.zip",
   "size": 542945419,
   "file_id": 2581,
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Twelve claims reproduced on the dataset, 15 partially, four not reproduced and 15 blocked, all 15 for missing data. NASSUMED outcomes rest on an assumption, most on the reading of the latency threshold, on how the rule of three error trials per type counts trials, or on the clustering input. The first verification round agreed with 42 of the 46 outcomes and gave four as partially reproduced where the record had not reproduced (`fig4d-suppressed-latency-slow`, `fig6-v1-choice-weak`, `fig6-ppc-stimulus` and `fig6-fmc-choice`); in reply the author moved the stimulus onset one sample earlier and dropped a rule that let the first readings decide, which changed six outcomes, and kept `fig6-ppc-stimulus`. The second round agreed with 45 and held that `fig6-v1-stimulus`, then reproduced, was partially reproduced, as its one matching combination used 41 to 64 neurons per session where the criterion sets 100; the author proposed that change and, by the same rule, `fig6-v1-choice-weak` as not reproduced, and a third round reviewed those two claims and agreed with both. It pins version 464, the only version. The paper, Goard, Pho, Woodson and Sur, "Distinct roles of visual, parietal, and frontal motor cortices in memory-guided sensorimotor decisions" (eLife 5:e13764), images layer 2/3 neurons with GCaMP6s in V1, posterior parietal cortex (PPC) and frontal motor cortex (fMC) of mice doing a go/no-go task with a delay of 0, 3 or 6 s, and reports six response types that differ between regions, latencies that rise from V1 to PPC to fMC, stimulus coding in V1, mixed coding in PPC and choice coding in fMC, and, from photoinhibition, that V1 and PPC are needed only during the stimulus and fMC in all epochs. The claims were written from the version of record without its figures; the paper links no code. The imaging claims could be tested, on the authors' deposited lists of responsive neurons; the photoinhibition, video, electrophysiology, histology, orientation tuning and interneuron claims could not. Performance above chance, the six types (92.5% of variance in 20 components against 98%), the V1 Stim only share (61.0% against 63%), the regional differences, sustained delay activity, the go preference (64.7, 94.3 and 95.9%), the latency differences between enhanced and suppressed neurons in V1 and PPC and their absence in fMC, and the V1 stimulus axis of Figure 7 reproduce. Some of these are fragile: `fig3c-fmc-response-and-delay` needs the clustering, the onset and two low-performance sessions together, `fig4d-latency-same-fmc` finds a difference in 12 of 24 variants, and `disc-steady-state-delay-activity` fails with the SD taken over single trials. The modal latencies keep the paper's order at 51, 237 and 481 ms against 89, 244 and 827 ms, and enhanced neurons are more selective than suppressed ones in every region, but at most two of six medians are within tolerance. In V1 stimulus decoding from 100 pooled neurons peaks at 0.95 to 1.00 but ends by 6.0 s against 9.2 s, and choice is weakly encoded as the paper says but never peaks after 8 s. In PPC the stimulus is not above chance within the stimulus epoch, so the lag of choice behind it cannot be shown, though choice decoding reaches 0.99; a draw there holds one miss trial, so the test is weak. `fig6-fmc-choice` is partial on combinations that use fewer than 100 neurons in most sessions, and the record says it would be not reproduced under the requirement applied to the two V1 claims and leaves it to a new attempt. Suppressed neurons exceed chance along both axes in V1 and PPC and along the stimulus axis in fMC, where the paper reports little coding. The selection of responsive neurons is not recovered: the test on the deposited dF/F finds 42 to 89% of the listed neurons. The notebook ran in 346 s at first and 405 s at the end. The entry check passed only with `ENCORE_LOCAL_DATA` set to the staged Dryad files; without it, it gives one error, "names a local path", for `goard.py`.""",
"""The dataset holds only the imaging sessions of the task: the photoinhibition behavior of Figures 8 and 9, the video, the electrophysiology, the histology, the orientation tuning and the interneuron imaging are not in it, and the paper names no other deposit, which blocks 15 of 46 claims (major). fMC holds 2,362 neurons in 7 sessions where the paper has 2,903, and its suppressed lists hold 140 neurons where the paper has 231, while the enhanced fMC list (363, paper 362), the V1 and PPC counts and the 26 sessions match; the files do not say what was left out (major). Each file holds one dF/F without saying whether it is the uncorrected or the neuropil corrected one, though values below -100% in fMC-1 fit the corrected one, and the paper's selection of responsive neurons needs both, so it cannot be re-run (major). The sampling rate, the times of the stimulus and the response epoch and the unit of dF/F are not given; the traces leave the onset open between samples 4 and 5 (counting from 0), and as the V1 response extrapolates to sample 4.36, sample 4 was used. The choice moves latencies by up to 0.24 s, more than the paper's V1 latency of 89 ms, and changes four outcomes (major). Nothing identifies the mouse, the date, the imaging window or the order of trials, so results cannot be given by mouse (major). 62 neurons in 17 sessions are on both the enhanced and the suppressed list, which the README does not mention, and sessions fMC-5 (d-prime 0.90) and fMC-6 (0.82) are below the criterion by which the Methods say sessions were discarded, though the paper's counts include them (both minor). In the paper, the Figure 4 legend names a signed-rank test for all its tests, which cannot compare the separate groups of enhanced and suppressed neurons; a rank-sum test was used. Six questions are put to the paper's authors: how responsive neurons were selected, how the response of the selectivity index and the preferred trial type were computed, the onset sample and the latency rules, how the error-trial rule counts and how many trials entered each decoding iteration, the regression, components and axis kept in Figure 7, and three smaller points on d-prime, clustering and the part of the delay compared.""",
"""The author's points on the protocol: the protocol and the checker forbid local paths while the Dryad archive page tells notebooks to read `/tmp/dryad`; `ENCORE_LOCAL_DATA` is documented only in the code, and there only for `encore check`; the Dryad guide asks for SHA-256 where Dryad lists only MD5 for these files, and the MD5s were given; there is no rule for choosing among many readings, and a claim was called reproduced if one combination of the criterion's readings met it, with the first or best supported reading deciding otherwise; the criteria do not say how the error-trial rule counts trials, though it changes several outcomes, and both ways were run; `fig1-active-neurons` has no rule for a partial outcome, and it was rated partial with one of six numbers out of tolerance; and `measured` has no way to say that no interval was found, so it was left out for three decoding claims."""]
import yaml
o=yaml.safe_load(open('attempts/goard-2016-01.yaml'))['outcomes']
from collections import Counter
print(Counter(x['outcome'] for x in o)); n=sum(bool(x.get('assumed')) for x in o); print(n)
words={17:'Seventeen',18:'Eighteen',19:'Nineteen',20:'Twenty'}
P[0]=P[0].replace('NASSUMED',words[n])
t='# goard-2016, Goard et al. 2016\n\n'+'\n\n'.join(textwrap.fill(p,79,break_on_hyphens=False,break_long_words=False) for p in P)+'\n'
open('docs/pilot-notes/goard-2016-01.md','w').write(t)
s="""The paper's account of how visual (V1), parietal (PPC) and frontal motor (fMC) cortex respond during a delayed go/no-go task held up in part, but its photoinhibition evidence that fMC is needed throughout a trial, and V1 and PPC only during the stimulus, could not be tested because those data are not deposited. The six response types, sustained delay activity mostly in PPC and fMC, and mainly stimulus coding in V1 held up. Response latencies rose from V1 to PPC to fMC as reported, though the V1 and fMC values were shorter. Early stimulus decoding in PPC did not reproduce, and better choice decoding in fMC appeared only in some analyses, most likely because the paper leaves its error-trial selection unclear and few miss trials were available."""
print(len(s.split()), any(w in t+s for w in ['rather','\u2014']))
open('summaries/goard-2016-01.md','w').write(s+'\n')
r=[(x['claim'],) for v in [yaml.safe_load(open('attempts/goard-2016-01.yaml'))['verifications'][i] for i in (0,1,2)] for x in v['results'] if not x['agrees']]; print(r)
E
python $TMPDIR/n.py; cat docs/pilot-notes/goard-2016-01.md; git status --short docs summaries attempts claims entries
```

```
Counter({'blocked': 15, 'partially_reproduced': 15, 'reproduced': 12, 'not_reproduced': 4})
19
127 False
[('fig4d-suppressed-latency-slow',), ('fig6-v1-choice-weak',), ('fig6-ppc-stimulus',), ('fig6-fmc-choice',), ('fig6-v1-stimulus',)]
# goard-2016, Goard et al. 2016

Twelve claims reproduced on the dataset, 15 partially, four not reproduced and
15 blocked, all 15 for missing data. Nineteen outcomes rest on an assumption,
most on the reading of the latency threshold, on how the rule of three error
trials per type counts trials, or on the clustering input. The first
verification round agreed with 42 of the 46 outcomes and gave four as partially
reproduced where the record had not reproduced
(`fig4d-suppressed-latency-slow`, `fig6-v1-choice-weak`, `fig6-ppc-stimulus`
and `fig6-fmc-choice`); in reply the author moved the stimulus onset one sample
earlier and dropped a rule that let the first readings decide, which changed
six outcomes, and kept `fig6-ppc-stimulus`. The second round agreed with 45 and
held that `fig6-v1-stimulus`, then reproduced, was partially reproduced, as its
one matching combination used 41 to 64 neurons per session where the criterion
sets 100; the author proposed that change and, by the same rule,
`fig6-v1-choice-weak` as not reproduced, and a third round reviewed those two
[... 84 more lines not kept]
```

**Agent**

The outcome counts match the record. The summary is 127 words, over the 120 limit, so I'm shortening it and making two small precision fixes in the notes.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
r("The notebook ran in 346 s at first and 405 s at the end.","The notebook took 346 s at first, and the last full entry run 405 s.")
r("the V1 Stim only share (61.0% against 63%), the","the V1 Stim only share (61.0% against 63%), the fMC Resp only and Delay shares (44.41 and 30.05% against 47 and 33%), the")
i=t.index('s="""'); j=t.index('"""',i+5)
t=t[:i]+'''s="""The paper's account of how visual (V1), parietal (PPC) and frontal motor (fMC) cortex respond during a delayed go/no-go task held up in part. Its photoinhibition evidence that fMC is needed throughout a trial, and V1 and PPC only during the stimulus, could not be tested because those data are not deposited. The six response types, sustained delay activity mostly in PPC and fMC, and mainly stimulus coding in V1 held up. Latencies rose from V1 to PPC to fMC as reported, but were shorter than the paper's in V1 and fMC. Early stimulus decoding in PPC did not reproduce, most likely for want of miss trials, and better choice decoding in fMC appeared only in analyses of small neuron samples.'''+t[j:]
open(p,'w').write(t)
E
python $TMPDIR/n.py; cat summaries/goard-2016-01.md; sed -n 30,48p docs/pilot-notes/goard-2016-01.md; tail -c 900 docs/pilot-notes/goard-2016-01.md; git status --short docs summaries attempts claims entries
```

```
Counter({'blocked': 15, 'partially_reproduced': 15, 'reproduced': 12, 'not_reproduced': 4})
19
121 False
[('fig4d-suppressed-latency-slow',), ('fig6-v1-choice-weak',), ('fig6-ppc-stimulus',), ('fig6-fmc-choice',), ('fig6-v1-stimulus',)]
The paper's account of how visual (V1), parietal (PPC) and frontal motor (fMC) cortex respond during a delayed go/no-go task held up in part. Its photoinhibition evidence that fMC is needed throughout a trial, and V1 and PPC only during the stimulus, could not be tested because those data are not deposited. The six response types, sustained delay activity mostly in PPC and fMC, and mainly stimulus coding in V1 held up. Latencies rose from V1 to PPC to fMC as reported, but were shorter than the paper's in V1 and fMC. Early stimulus decoding in PPC did not reproduce, most likely for want of miss trials, and better choice decoding in fMC appeared only in analyses of small neuron samples.
(92.5% of variance in 20 components against 98%), the V1 Stim only share (61.0%
against 63%), the fMC Resp only and Delay shares (44.41 and 30.05% against 47
and 33%), the regional differences, sustained delay activity, the go preference
(64.7, 94.3 and 95.9%), the latency differences between enhanced and suppressed
neurons in V1 and PPC and their absence in fMC, and the V1 stimulus axis of
Figure 7 reproduce. Some of these are fragile: `fig3c-fmc-response-and-delay`
needs the clustering, the onset and two low-performance sessions together,
`fig4d-latency-same-fmc` finds a difference in 12 of 24 variants, and
`disc-steady-state-delay-activity` fails with the SD taken over single trials.
The modal latencies keep the paper's order at 51, 237 and 481 ms against 89,
244 and 827 ms, and enhanced neurons are more selective than suppressed ones in
every region, but at most two of six medians are within tolerance. In V1
stimulus decoding from 100 pooled neurons peaks at 0.95 to 1.00 but ends by 6.0
s against 9.2 s, and choice is weakly encoded as the paper says
[... 21 more lines not kept]
```

**Agent**

Two more words need to go.

**Agent calls Bash**

```bash
sed -i 's/could not be tested because those data are not deposited/could not be tested, as those data are not deposited/; s/ as reported, but were shorter than the paper.s in V1 and fMC/, but were shorter than reported in V1 and fMC/' summaries/goard-2016-01.md; wc -w summaries/goard-2016-01.md; cat summaries/goard-2016-01.md; cat docs/pilot-notes/goard-2016-01.md | head -62 | tail -16
```

```
118 summaries/goard-2016-01.md
The paper's account of how visual (V1), parietal (PPC) and frontal motor (fMC) cortex respond during a delayed go/no-go task held up in part. Its photoinhibition evidence that fMC is needed throughout a trial, and V1 and PPC only during the stimulus, could not be tested, as those data are not deposited. The six response types, sustained delay activity mostly in PPC and fMC, and mainly stimulus coding in V1 held up. Latencies rose from V1 to PPC to fMC, but were shorter than reported in V1 and fMC. Early stimulus decoding in PPC did not reproduce, most likely for want of miss trials, and better choice decoding in fMC appeared only in analyses of small neuron samples.
is partial on combinations that use fewer than 100 neurons in most sessions,
and the record says it would be not reproduced under the requirement applied to
the two V1 claims and leaves it to a new attempt. Suppressed neurons exceed
chance along both axes in V1 and PPC and along the stimulus axis in fMC, where
the paper reports little coding. The selection of responsive neurons is not
recovered: the test on the deposited dF/F finds 42 to 89% of the listed
neurons. The notebook took 346 s at first, and the last full entry run 405 s.
The entry check passed only with `ENCORE_LOCAL_DATA` set to the staged Dryad
files; without it, it gives one error, "names a local path", for `goard.py`.

The dataset holds only the imaging sessions of the task: the photoinhibition
behavior of Figures 8 and 9, the video, the electrophysiology, the histology,
the orientation tuning and the interneuron imaging are not in it, and the paper
names no other deposit, which blocks 15 of 46 claims (major). fMC holds 2,362
neurons in 7 sessions where the paper has 2,903, and its suppressed lists hold
140 neurons where the paper has 231, while the enhanced fMC list (363, paper
```

**Agent**

# goard-2016, Goard et al. 2016

Twelve claims reproduced on the dataset, 15 partially, four not reproduced and 15 blocked, all 15 for missing data. Nineteen outcomes rest on an assumption, most on the reading of the latency threshold, on how the rule of three error trials per type counts trials, or on the clustering input. The first verification round agreed with 42 of the 46 outcomes and gave four as partially reproduced where the record had not reproduced (`fig4d-suppressed-latency-slow`, `fig6-v1-choice-weak`, `fig6-ppc-stimulus` and `fig6-fmc-choice`); in reply the author moved the stimulus onset one sample earlier and dropped a rule that let the first readings decide, which changed six outcomes, and kept `fig6-ppc-stimulus`. The second round agreed with 45 and held that `fig6-v1-stimulus`, then reproduced, was partially reproduced, as its one matching combination used 41 to 64 neurons per session where the criterion sets 100; the author proposed that change and, by the same rule, `fig6-v1-choice-weak` as not reproduced, and a third round reviewed those two claims and agreed with both. It pins version 464, the only version. The paper, Goard, Pho, Woodson and Sur, "Distinct roles of visual, parietal, and frontal motor cortices in memory-guided sensorimotor decisions" (eLife 5:e13764), images layer 2/3 neurons with GCaMP6s in V1, posterior parietal cortex (PPC) and frontal motor cortex (fMC) of mice doing a go/no-go task with a delay of 0, 3 or 6 s, and reports six response types that differ between regions, latencies that rise from V1 to PPC to fMC, stimulus coding in V1, mixed coding in PPC and choice coding in fMC, and, from photoinhibition, that V1 and PPC are needed only during the stimulus and fMC in all epochs. The claims were written from the version of record without its figures; the paper links no code. The imaging claims could be tested, on the authors' deposited lists of responsive neurons; the photoinhibition, video, electrophysiology, histology, orientation tuning and interneuron claims could not. Performance above chance, the six types (92.5% of variance in 20 components against 98%), the V1 Stim only share (61.0% against 63%), the fMC Resp only and Delay shares (44.41 and 30.05% against 47 and 33%), the regional differences, sustained delay activity, the go preference (64.7, 94.3 and 95.9%), the latency differences between enhanced and suppressed neurons in V1 and PPC and their absence in fMC, and the V1 stimulus axis of Figure 7 reproduce. Some of these are fragile: `fig3c-fmc-response-and-delay` needs the clustering, the onset and two low-performance sessions together, `fig4d-latency-same-fmc` finds a difference in 12 of 24 variants, and `disc-steady-state-delay-activity` fails with the SD taken over single trials. The modal latencies keep the paper's order at 51, 237 and 481 ms against 89, 244 and 827 ms, and enhanced neurons are more selective than suppressed ones in every region, but at most two of six medians are within tolerance. In V1 stimulus decoding from 100 pooled neurons peaks at 0.95 to 1.00 but ends by 6.0 s against 9.2 s, and choice is weakly encoded as the paper says but never peaks after 8 s. In PPC the stimulus is not above chance within the stimulus epoch, so the lag of choice behind it cannot be shown, though choice decoding reaches 0.99; a draw there holds one miss trial, so the test is weak. `fig6-fmc-choice` is partial on combinations that use fewer than 100 neurons in most sessions, and the record says it would be not reproduced under the requirement applied to the two V1 claims and leaves it to a new attempt. Suppressed neurons exceed chance along both axes in V1 and PPC and along the stimulus axis in fMC, where the paper reports little coding. The selection of responsive neurons is not recovered: the test on the deposited dF/F finds 42 to 89% of the listed neurons. The notebook took 346 s at first, and the last full entry run 405 s. The entry check passed only with `ENCORE_LOCAL_DATA` set to the staged Dryad files; without it, it gives one error, "names a local path", for `goard.py`.

The dataset holds only the imaging sessions of the task: the photoinhibition behavior of Figures 8 and 9, the video, the electrophysiology, the histology, the orientation tuning and the interneuron imaging are not in it, and the paper names no other deposit, which blocks 15 of 46 claims (major). fMC holds 2,362 neurons in 7 sessions where the paper has 2,903, and its suppressed lists hold 140 neurons where the paper has 231, while the enhanced fMC list (363, paper 362), the V1 and PPC counts and the 26 sessions match; the files do not say what was left out (major). Each file holds one dF/F without saying whether it is the uncorrected or the neuropil corrected one, though values below -100% in fMC-1 fit the corrected one, and the paper's selection of responsive neurons needs both, so it cannot be re-run (major). The sampling rate, the times of the stimulus and the response epoch and the unit of dF/F are not given; the traces leave the onset open between samples 4 and 5 (counting from 0), and as the V1 response extrapolates to sample 4.36, sample 4 was used. The choice moves latencies by up to 0.24 s, more than the paper's V1 latency of 89 ms, and changes four outcomes (major). Nothing identifies the mouse, the date, the imaging window or the order of trials, so results cannot be given by mouse (major). 62 neurons in 17 sessions are on both the enhanced and the suppressed list, which the README does not mention, and sessions fMC-5 (d-prime 0.90) and fMC-6 (0.82) are below the criterion by which the Methods say sessions were discarded, though the paper's counts include them (both minor). In the paper, the Figure 4 legend names a signed-rank test for all its tests, which cannot compare the separate groups of enhanced and suppressed neurons; a rank-sum test was used. Six questions are put to the paper's authors: how responsive neurons were selected, how the response of the selectivity index and the preferred trial type were computed, the onset sample and the latency rules, how the error-trial rule counts and how many trials entered each decoding iteration, the regression, components and axis kept in Figure 7, and three smaller points on d-prime, clustering and the part of the delay compared.

The author's points on the protocol: the protocol and the checker forbid local paths while the Dryad archive page tells notebooks to read `/tmp/dryad`; `ENCORE_LOCAL_DATA` is documented only in the code, and there only for `encore check`; the Dryad guide asks for SHA-256 where Dryad lists only MD5 for these files, and the MD5s were given; there is no rule for choosing among many readings, and a claim was called reproduced if one combination of the criterion's readings met it, with the first or best supported reading deciding otherwise; the criteria do not say how the error-trial rule counts trials, though it changes several outcomes, and both ways were run; `fig1-active-neurons` has no rule for a partial outcome, and it was rated partial with one of six numbers out of tolerance; and `measured` has no way to say that no interval was found, so it was left out for three decoding claims.

---

The paper's account of how visual (V1), parietal (PPC) and frontal motor (fMC) cortex respond during a delayed go/no-go task held up in part. Its photoinhibition evidence that fMC is needed throughout a trial, and V1 and PPC only during the stimulus, could not be tested, as those data are not deposited. The six response types, sustained delay activity mostly in PPC and fMC, and mainly stimulus coding in V1 held up. Latencies rose from V1 to PPC to fMC, but were shorter than reported in V1 and fMC. Early stimulus decoding in PPC did not reproduce, most likely for want of miss trials, and better choice decoding in fMC appeared only in analyses of small neuron samples.

---

`targets/dandisets.json` has no entry for this dataset. I used the one in `targets/dryad.json`, whose `catalystneuro` field is empty, so the notes do not mention a conversion.

## End of run

15 turns, 1 minutes, $1.53 at API prices, result: success.
