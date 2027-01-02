# fajardo-valdez-2024 · recorder · run 53286010150

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat "$f"; done; echo; head -3 docs/pilot-notes/knierim-2000-02.md; ls summaries | tail -n 5; ls -la transcripts/fajardo-valdez-2024; python tools/readme_row.py fajardo-valdez-2024; grep -n -B5 -A25 'ds004469' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/fajardo-valdez-2024-01.yaml
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c402afe8-81a9-484d-acc6-1ab91f9f55d4/tool-results/b4xv0otct.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fajardo-valdez-2024.yaml
```

```
<persisted-output>
Output too large (64.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c402afe8-81a9-484d-acc6-1ab91f9f55d4/tool-results/b0he3idmx.txt

Preview (first 2KB):
schema_version: 3
id: fajardo-valdez-2024-01
datasets:
- archive: openneuro
  id: ds004469
  version: 1.2.0
  doi: 10.18112/openneuro.ds004469.v1.2.0
  relation: primary
paper: doi:10.1371/journal.pone.0295142
date: 2027-01-01
entry: fajardo-valdez-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
for f in transcripts/fajardo-valdez-2024/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c402afe8-81a9-484d-acc6-1ab91f9f55d4/tool-results/bs1m3t68k.txt

Preview (first 2KB):
=== transcripts/fajardo-valdez-2024/author-report.md
The attempt is incomplete: the task notebook has no executed copy, and the handover (step 6) failed because of that. The clean run hit my 100-minute limit at 21:45 UTC. The first notebook finished in 75 minutes and the second was cut off partway. I also missed your 21:00 cut-off: the run was still going, and I wrote the record at 21:46 from the finished notebook.

The record covers all 37 claims: 4 reproduced, 6 partially reproduced, 12 not reproduced and 15 blocked. It passes the attempt schema, and the entry passes `entry.py check`.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open.

| Claim | Outcome |
|---|---|
| fig2-scores-lower-in-tle | partially reproduced |
| fig2-controls-at-norm | reproduced |
| fig2-memory-indexes-lowest | reproduced |
| s2-subsamples-same-differences | partially reproduced |
| fig3-nbs-dmn-decrease | partially reproduced, assumed |
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c402afe8-81a9-484d-acc6-1ab91f9f55d4/tool-results/b4xv0otct.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 515 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fajardo-valdez-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: fajardo-valdez-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds004469
6	  version: 1.2.0
7	  doi: 10.18112/openneuro.ds004469.v1.2.0
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0295142
10	date: 2027-01-01
11	entry: fajardo-valdez-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1073 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fajardo-valdez-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Fajardo-Valdez, Camacho-Tellez et al. (2024), "Functional correlates of cognitive
2	# performance and working memory in temporal lobe epilepsy: Insights from task-based and
3	# resting-state fMRI", PLOS ONE, doi:10.1371/journal.pone.0295142, on OPENNEURO:ds004469.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (version pilot-21).
6	#
7	# TEXT READ. The version of record as served by PubMed Central (PMC10936866, JATS), in
8	# paper/10.1371-journal.pone.0295142.txt: main text, Methods, Results, legends, Table 1. The two
9	# supplementary files supplied under paper/ (s006, s007) are the responses to reviewers. Figures 1 to 6 and
10	# the supporting figures S1 to S5 were not supplied; they were read from the journal's public
11	# site (figures g001 to g006, files s001 to s005). Numbers that are only in a figure are marked so.
12	#
13	# CODE READ. https://github.com/alffajardo/TLE2023_fMRI at commit
14	# d853302c3b186bf72331034d0c998080f443840f. Its README says it is under construction. It holds
15	# result maps in MNI space (zstat_maps/), the ROI template and two plotting scripts. It holds NO
16	# preprocessing, first-level, NBS, GLM, ANCOVA or behavioural code, although the paper says code
17	# for the statistical models is there. So the code settles only what its maps show, cited below.
18	# zstat_maps/rs-analysis_templates/all_array.nii.gz is a 21 x 21 x 46 array, by its size the
19	# connectivity matrices of the 46 resting-state subjects. Only its shape and range were seen here. A
20	# test that uses it uses data from outside the dataset, and its subject order is not given.
[... 1031 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c402afe8-81a9-484d-acc6-1ab91f9f55d4/tool-results/bs1m3t68k.txt",
 "allow_large": true
}
```

```
1	=== transcripts/fajardo-valdez-2024/author-report.md
2	The attempt is incomplete: the task notebook has no executed copy, and the handover (step 6) failed because of that. The clean run hit my 100-minute limit at 21:45 UTC. The first notebook finished in 75 minutes and the second was cut off partway. I also missed your 21:00 cut-off: the run was still going, and I wrote the record at 21:46 from the finished notebook.
3	
4	The record covers all 37 claims: 4 reproduced, 6 partially reproduced, 12 not reproduced and 15 blocked. It passes the attempt schema, and the entry passes `entry.py check`.
5	
6	## 1. Outcomes
7	
8	"Assumed" means the outcome rests on a method choice the paper leaves open.
9	
10	| Claim | Outcome |
11	|---|---|
12	| fig2-scores-lower-in-tle | partially reproduced |
13	| fig2-controls-at-norm | reproduced |
14	| fig2-memory-indexes-lowest | reproduced |
15	| s2-subsamples-same-differences | partially reproduced |
16	| fig3-nbs-dmn-decrease | partially reproduced, assumed |
17	| fig3-nbs-tpn-decrease | not reproduced |
18	| fig3-nbs-dmn-tpn-anticorrelation-lost | not reproduced |
19	| fig3-edges-fdr | not reproduced |
20	| s3-covariates | not reproduced |
[... 470 more lines not kept]
```

**Agent**

The grep for this dataset in `targets/dandisets.json` returned nothing, so I'm checking how that file identifies datasets.

**Agent calls Bash**

```bash
grep -n -i '004469' -r targets | cut -c1-600 | head; python3 - <<'E'
import json,yaml
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:8] if isinstance(d,dict) else d[0])
def walk(o,p=''):
    if isinstance(o,dict):
        if any('4469' in str(v) for v in o.values() if isinstance(v,(str,int))): print(p,json.dumps(o)[:2500])
        for k,v in o.items(): walk(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'/'+str(i))
walk(d)
a=yaml.safe_load(open('attempts/fajardo-valdez-2024-01.yaml'))
s=[o['claim'] for o in a['outcomes'] if o.get('assumed')]
print(len(s),s)
E
ls questions | grep fajardo; ls targets; ls docs/pilot-notes | grep fajardo; git status --short | head
```

```
targets/openneuro.json:50321:   "id": "ds004469",
targets/openneuro.json:50323:   "url": "https://openneuro.org/datasets/ds004469/versions/1.2.0",
targets/openneuro.json:50324:   "doi": "10.18112/openneuro.ds004469.v1.2.0",
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
13 ['fig3-nbs-dmn-decrease', 's3-covariates', 'fig4a-sign-within-between', 'fig4a-example-correlations', 'inter-hippocampal-fc-delayed-memory', 'ihipp-iprg-fc-negative', 'pcc-cpos-fc-negative-in-tle', 'fig6c-hippocampal-seeds', 'fig5b-retention-activation', 'fig5c-iprg-iins-lower-in-tle', 'fig5c-controls-greater-everywhere', 'fig6a-bold-score-correlation', 'fig6b-bold-score-group-interaction']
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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 4); do echo "== $f"; cat $f; done; grep -rhoE "^The dataset (was|is) (not )?converted.{0,80}" docs/pilot-notes | head -5; grep -lE "ds00[0-9]{4}|OpenNeuro" docs/pilot-notes/* | head -5
```

```
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/abramson-2023-01.md
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/aerts-2018-01.md
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for re
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50315,50375p targets/openneuro.json | cut -c1-400
cat > docs/pilot-notes/fajardo-valdez-2024-01.md <<'E'
# fajardo-valdez-2024, Fajardo-Valdez et al. 2024

Four claims reproduced on the dataset, ten partially and 15 not reproduced, and
eight blocked for missing data. Thirteen outcomes rest on an assumption, mostly
the choice of resting-state pipeline, the order of terms in the score models or
the period covered by the task's load regressors, which the paper leaves open.
The first verification round saw an entry whose task notebook had no executed
copy, and after the revision that followed six of the 37 outcomes still
differed from the verifier's, four of them because the images or code had been
corrected in between. The second round agreed with all 37 and nothing was
proposed after it, so there was no third round. It pins version 1.2.0. The
paper, "Functional correlates of cognitive performance and working memory in
temporal lobe epilepsy: Insights from task-based and resting-state fMRI" (PLOS
ONE, doi:10.1371/journal.pone.0295142), compares 31 patients with temporal lobe
epilepsy (TLE) and 35 controls on nine cognitive indexes, resting-state
connectivity between 21 regions of the default mode (DMN) and task-positive
(TPN) networks, and activity in the retention phase of a Sternberg task. The
claims were written from the full text, the figures on the journal's site and
the authors' repository, which holds maps and matrices but no analysis code.
The eight claims on accuracy and reaction time could not be tested; the others
were, with ANTs and code written for the attempt in place of C-PAC, FSL and
fMRIPrep, and with a three-stage approximation of the task model. All nine
scores are lower in TLE at uncorrected p < 0.05, and the 18 group means are
within 1.08 points of those read from Figure 2, but of the eight indexes that
should survive Bonferroni correction six do by t-test and seven by
Mann-Whitney U. No network component is significant over the whole matrix: the
DMN one has p = 0.068, and passes only within the DMN block (p = 0.0034 by
intensity), which would count as reproduced. Of the paper's 53 pairs of an edge
and a score 14 are among the 64 found, and of its eight group interactions none
is among the 14 found, where about 10 are expected by chance in each case. The
authors' own matrices, joined to the dataset's scores, return all 53 and all
eight, which the author takes as pointing to preprocessing as the source of the
differences. `ihipp-iprg-fc-negative` is partial on a p-value at the threshold
(0.00549 against 0.0055). The retention map reproduces in all ten regions. The
ipsilateral insula is less active in TLE (FDR p = 0.004) and the precentral
gyrus misses (0.063) at the Table 1 coordinates, while both pass at the maxima
of the authors' map; TLE patients moved more, and with motion as a covariate
the insula has FDR p = 0.066. That controls are higher in all nine task regions
is fragile, as the other ten readings give seven or eight. Round 1 found a
wrongly weighted task contrast, pipelines computed but not carried to the
claims, and readings that had not been run, and asked for a check of alignment
per subject; that check showed the functional images too low against the T1 in
most runs, which a second alignment pass fixed, and the author also found a
sorting error in the cluster-enhancement code that had produced the single
voxel behind the first insula seed outcome. Round 2 found numbers in the record
that came from another run, traced to OpenBLAS using other kernels on another
processor, and the entry now fixes the kernels; in reply the author found that
11 of the 46 resting runs have no degrees of freedom left in the side pipeline
`joint`, on which no outcome rests. The author asked a reader no questions. The
author's clean run hit its 100-minute limit, with the first notebook finished
in 75 minutes and the task notebook cut off, so the handover failed and seven
task claims were first recorded as blocked; at the end the two notebooks ran in
38 and 20 minutes.

The Sternberg events files hold only onset, duration and trial type, so the
number of digits, the responses, their correctness and the reaction times are
nowhere in the dataset; this blocks the behavioural claims, and the paper's
load and error regressors cannot be built (major). `participants.json`
describes `hasMTS` as 0 = yes and 1 = no, and the values say the reverse
(major): all 35 controls have 0, and 10 of 16 patients with code 1 and
hippocampal volumes have a hippocampus more than 10% smaller on the side of the
focus, against none of 12 with code 0. The finding was first rated critical and
lowered in round 2, as the files themselves show the error. The other findings
on the data are minor. The resting runs of sub-27872, sub-27934, sub-27960 and
sub-27974 have 130 volumes where the paper states 200, and sub-27960 is in the
paper's resting-state sample; runs also have 32 to 34 slices, 1.87 mm in-plane
voxels and slices of 3.0 to 3.6 mm, where the paper states 34 slices of 2 x 2 x
3 mm. `participants.tsv` has 74 rows while 66 participants have images, with
the other eight not marked, its column Treatements has no description because
the sidecar spells it Treatments, sub-32907 has no resting run, and sub-04166,
sub-04202 and sub-36387 have no task run. In the paper's repository, the
connectivity array has no description of its order, which was recovered by
matching with the dataset. In the paper, the p-values of Figure 2 are called
Bonferroni-corrected but come back to the printed digits with the step-wise
Holm correction; the corrected p below 5e-6 for the two edges of Figure 3 is
0.0032 from the authors' matrices; and the statement that no edge passes FDR
with covariates does not hold with those matrices, where two edges pass in
three of the models. The C-PAC version it names, 1.1.8, has no release tag.
The questions put to the paper's authors are which framewise displacement was
used and whether filtering came before the regression; whether connectivity and
BOLD were entered before group; whether NBS size was intensity or extent and
over which edges; which onset value controls got; what period the load
regressors covered, with which smoothing and high-pass cut-off; how missed
trials were scored; where the spheres of Figure 5C lay; and whether the
interaction of Figure 6B was tested on voxels or region means.

The author's points on the protocol: it has no outcome category for an analysis
that is written but has no executed copy, and `blocked` with `other` was used;
the handover needs every notebook executed and allows no partial one, so it was
left undone; any edit of the text invalidates the executed copies, so
correcting a conclusion after a long run means running it again; some criteria
name readings without ranking them, and the plainest or the one the paper best
supports was taken with the others shown; it sets no number of permutations for
five seeds of a costly test, and 5000 were used for the claim's seed and 200
for each of the other four; and a single voxel meets the seed-map criterion,
which was applied as written with the evidence called weak.
E
cat > summaries/fajardo-valdez-2024-01.md <<'E'
The paper's main findings held up only in part in this data. Patients with temporal lobe epilepsy scored lower than controls on all nine cognitive indexes, and both groups activated the reported regions while holding digits in memory, with weaker activity in patients confirmed for the insula but not the precentral gyrus. The reduced connectivity within the default mode and task-positive networks and the loss of their anticorrelation were not significant, and only 14 of the 53 reported links between connectivity and cognition were found. The likely reason is preprocessing, done here with other software, since the authors' own connectivity matrices return all 53. Accuracy and reaction times could not be tested, as the dataset holds no responses.
E
wc -w summaries/fajardo-valdez-2024-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/fajardo-valdez-2024-01.md summaries/fajardo-valdez-2024-01.md; git status --short docs summaries attempts claims entries
grep -n "two edges pass\|finding-mts\|executed" attempts/fajardo-valdez-2024-01.yaml | head -4
```

```
"pmcid": "PMC8440696"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds004469",
   "name": "Temporal Lobe Epilepsy - UNAM",
   "url": "https://openneuro.org/datasets/ds004469/versions/1.2.0",
   "doi": "10.18112/openneuro.ds004469.v1.2.0",
   "published_version": "1.2.0",
   "git_commit": "58655be4ea8cb187b34a185802bb72794298b48e",
   "versions": 7,
   "latest": true,
   "published": "2026-10-01",
   "license": "CC0",
   "bids_version": "1.0.0",
   "modalities": [
    "mri"
   ],
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for t in json.load(open('targets/openneuro.json'))['targets']:
    if t['id']=='ds004469': print('catalystneuro:', t.get('catalystneuro'))
p='docs/pilot-notes/fajardo-valdez-2024-01.md'; s=open(p).read()
def r(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
s=r(s,"gyrus misses (0.063) at the Table 1","gyrus misses (0.063 by t-test) at the Table 1")
s=r(s,"(0.00549 against 0.0055). The retention","(0.00549 against 0.0055). Of the\nseed maps only the ipsilateral hippocampus gives lower connectivity in TLE, in\n46 voxels, 27 of them in the contralateral hippocampus. The retention")
# rewrap paragraphs
import textwrap
ps=s.strip().split('\n\n')
s='\n\n'.join([ps[0]]+[textwrap.fill(' '.join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in ps[1:]])+'\n'
open(p,'w').write(s)
p='summaries/fajardo-valdez-2024-01.md'; s=open(p).read()
s=r(s,"were not significant, and only","were not significant in the full network test, and only")
s=r(s,"The paper's main findings held up only in part in this data.","The paper's main findings held up only partly in this data.")
s=r(s,"and both groups activated the reported regions while holding digits in memory","and both groups activated the reported regions during memory retention")
s=r(s,"Accuracy and reaction times could not be tested, as the dataset holds no responses.","Accuracy and reaction times could not be tested, as responses are missing.")
open(p,'w').write(s)
print(len(s.split()))
E
cat docs/pilot-notes/fajardo-valdez-2024-01.md summaries/fajardo-valdez-2024-01.md; git status --short docs summaries attempts claims entries; git diff --stat
```

```
catalystneuro: []
118
# fajardo-valdez-2024, Fajardo-Valdez et al. 2024

Four claims reproduced on the dataset, ten partially and 15 not reproduced, and
eight blocked for missing data. Thirteen outcomes rest on an assumption, mostly
the choice of resting-state pipeline, the order of terms in the score models or
the period covered by the task's load regressors, which the paper leaves open.
The first verification round saw an entry whose task notebook had no executed
copy, and after the revision that followed six of the 37 outcomes still
differed from the verifier's, four of them because the images or code had been
corrected in between. The second round agreed with all 37 and nothing was
proposed after it, so there was no third round. It pins version 1.2.0. The
paper, "Functional correlates of cognitive performance and working memory in
temporal lobe epilepsy: Insights from task-based and resting-state fMRI" (PLOS
ONE, doi:10.1371/journal.pone.0295142), compares 31 patients with temporal lobe
epilepsy (TLE) and 35 controls on nine cognitive indexes, resting-state
connectivity between 21 regions of the default mode (DMN) and task-positive
(TPN) networks, and activity in the retention phase of a Sternberg task. The
claims were written from the full text, the figures on the journal's site and
[... 83 more lines not kept]
```

**Agent**

# fajardo-valdez-2024, Fajardo-Valdez et al. 2024

Four claims reproduced on the dataset, ten partially and 15 not reproduced, and eight blocked for missing data. Thirteen outcomes rest on an assumption, mostly the choice of resting-state pipeline, the order of terms in the score models or the period covered by the task's load regressors, which the paper leaves open. The first verification round saw an entry whose task notebook had no executed copy, and after the revision that followed six of the 37 outcomes still differed from the verifier's, four of them because the images or code had been corrected in between. The second round agreed with all 37 and nothing was proposed after it, so there was no third round. It pins version 1.2.0. The paper, "Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from task-based and resting-state fMRI" (PLOS ONE, doi:10.1371/journal.pone.0295142), compares 31 patients with temporal lobe epilepsy (TLE) and 35 controls on nine cognitive indexes, resting-state connectivity between 21 regions of the default mode (DMN) and task-positive (TPN) networks, and activity in the retention phase of a Sternberg task. The claims were written from the full text, the figures on the journal's site and the authors' repository, which holds maps and matrices but no analysis code. The eight claims on accuracy and reaction time could not be tested; the others were, with ANTs and code written for the attempt in place of C-PAC, FSL and fMRIPrep, and with a three-stage approximation of the task model. All nine scores are lower in TLE at uncorrected p < 0.05, and the 18 group means are within 1.08 points of those read from Figure 2, but of the eight indexes that should survive Bonferroni correction six do by t-test and seven by Mann-Whitney U. No network component is significant over the whole matrix: the DMN one has p = 0.068, and passes only within the DMN block (p = 0.0034 by intensity), which would count as reproduced. Of the paper's 53 pairs of an edge and a score 14 are among the 64 found, and of its eight group interactions none is among the 14 found, where about 10 are expected by chance in each case. The authors' own matrices, joined to the dataset's scores, return all 53 and all eight, which the author takes as pointing to preprocessing as the source of the differences. `ihipp-iprg-fc-negative` is partial on a p-value at the threshold (0.00549 against 0.0055). Of the seed maps only the ipsilateral hippocampus gives lower connectivity in TLE, in 46 voxels, 27 of them in the contralateral hippocampus. The retention map reproduces in all ten regions. The ipsilateral insula is less active in TLE (FDR p = 0.004) and the precentral gyrus misses (0.063 by t-test) at the Table 1 coordinates, while both pass at the maxima of the authors' map; TLE patients moved more, and with motion as a covariate the insula has FDR p = 0.066. That controls are higher in all nine task regions is fragile, as the other ten readings give seven or eight. Round 1 found a wrongly weighted task contrast, pipelines computed but not carried to the claims, and readings that had not been run, and asked for a check of alignment per subject; that check showed the functional images too low against the T1 in most runs, which a second alignment pass fixed, and the author also found a sorting error in the cluster-enhancement code that had produced the single voxel behind the first insula seed outcome. Round 2 found numbers in the record that came from another run, traced to OpenBLAS using other kernels on another processor, and the entry now fixes the kernels; in reply the author found that 11 of the 46 resting runs have no degrees of freedom left in the side pipeline `joint`, on which no outcome rests. The author asked a reader no questions. The author's clean run hit its 100-minute limit, with the first notebook finished in 75 minutes and the task notebook cut off, so the handover failed and seven task claims were first recorded as blocked; at the end the two notebooks ran in 38 and 20 minutes.

The Sternberg events files hold only onset, duration and trial type, so the number of digits, the responses, their correctness and the reaction times are nowhere in the dataset; this blocks the behavioural claims, and the paper's load and error regressors cannot be built (major). `participants.json` describes `hasMTS` as 0 = yes and 1 = no, and the values say the reverse (major): all 35 controls have 0, and 10 of 16 patients with code 1 and hippocampal volumes have a hippocampus more than 10% smaller on the side of the focus, against none of 12 with code 0. The finding was first rated critical and lowered in round 2, as the files themselves show the error. The other findings on the data are minor. The resting runs of sub-27872, sub-27934, sub-27960 and sub-27974 have 130 volumes where the paper states 200, and sub-27960 is in the paper's resting-state sample; runs also have 32 to 34 slices, 1.87 mm in-plane voxels and slices of 3.0 to 3.6 mm, where the paper states 34 slices of 2 x 2 x 3 mm. `participants.tsv` has 74 rows while 66 participants have images, with the other eight not marked, its column Treatements has no description because the sidecar spells it Treatments, sub-32907 has no resting run, and sub-04166, sub-04202 and sub-36387 have no task run. In the paper's repository, the connectivity array has no description of its order, which was recovered by matching with the dataset. In the paper, the p-values of Figure 2 are called Bonferroni-corrected but come back to the printed digits with the step-wise Holm correction; the corrected p below 5e-6 for the two edges of Figure 3 is 0.0032 from the authors' matrices; and the statement that no edge passes FDR with covariates does not hold with those matrices, where two edges pass in three of the models. The C-PAC version it names, 1.1.8, has no release tag. The questions put to the paper's authors are which framewise displacement was used and whether filtering came before the regression; whether connectivity and BOLD were entered before group; whether NBS size was intensity or extent and over which edges; which onset value controls got; what period the load regressors covered, with which smoothing and high-pass cut-off; how missed trials were scored; where the spheres of Figure 5C lay; and whether the interaction of Figure 6B was tested on voxels or region means.

The author's points on the protocol: it has no outcome category for an analysis that is written but has no executed copy, and `blocked` with `other` was used; the handover needs every notebook executed and allows no partial one, so it was left undone; any edit of the text invalidates the executed copies, so correcting a conclusion after a long run means running it again; some criteria name readings without ranking them, and the plainest or the one the paper best supports was taken with the others shown; it sets no number of permutations for five seeds of a costly test, and 5000 were used for the claim's seed and 200 for each of the other four; and a single voxel meets the seed-map criterion, which was applied as written with the evidence called weak.

---

Summary:

The paper's main findings held up only partly in this data. Patients with temporal lobe epilepsy scored lower than controls on all nine cognitive indexes, and both groups activated the reported regions during memory retention, with weaker activity in patients confirmed for the insula but not the precentral gyrus. The reduced connectivity within the default mode and task-positive networks and the loss of their anticorrelation were not significant in the full network test, and only 14 of the 53 reported links between connectivity and cognition were found. The likely reason is preprocessing, done here with other software, since the authors' own connectivity matrices return all 53. Accuracy and reaction times could not be tested, as responses are missing.

---

`targets/dandisets.json` has no entry for ds004469. I read its `catalystneuro` field in `targets/openneuro.json` instead; it is empty, so the notes have no conversion sentence.

## End of run

13 turns, 1 minutes, $1.20 at API prices, result: success.
