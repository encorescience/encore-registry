# su-2026 · recorder · run 52454026628

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; cat docs/pilot-notes/knierim-2000-02.md; ls docs/pilot-notes | grep su-; ls -la transcripts/su-2026 summaries attempts | grep -v '^d' | tail -60; python tools/readme_row.py su-2026; ls summaries | tail -3 | sed 's/^/summaries\//' | xargs cat; git status --short
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/54bec752-18ea-466b-b6f5-ce253e0f3f80/tool-results/boygkuuyw.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
cd  cat attempts/su-2026-03.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(k in str(v) for k in('001893','001950') for v in x.values() if isinstance(v,(str,int))): print(json.dumps(x,indent=1))
        else:
            for k,v in x.items():
                if k in('001893','001950'): print(k,json.dumps(v,indent=1))
                else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (126.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/54bec752-18ea-466b-b6f5-ce253e0f3f80/tool-results/bj418w7fr.txt

Preview (first 2KB):
schema_version: 3
id: su-2026-03
datasets:
- archive: dandi
  id: 001893
  version: 0.260817.1647
  doi: 10.48324/dandi.001893/0.260817.1647
  relation: primary
- archive: dandi
  id: 001950
  version: 0.260928.2230
  doi: 10.48324/dandi.001950/0.260928.2230
  relation: primary
paper: doi:10.1038/s41586-026-11026-0
date: 2026-12-28
entry: su-2026
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims/su-2026.yaml; wc transcripts/su-2026/*report.md
```

```
<persisted-output>
Output too large (88.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/54bec752-18ea-466b-b6f5-ce253e0f3f80/tool-results/blyypob2y.txt

Preview (first 2KB):
# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, across its two
# datasets, dandisets 001893 (Patch-seq) and 001950 (in vivo physiology and behaviour).
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-28, protocol as stated in docs/protocol.md (version pilot-14, Reader). The
# reader did not look at the datasets' data or files, only at their titles and descriptions.
#
# Text read. The version of record, from the publisher's HTML (paper/10.1038-s41586-026-11026-0.txt,
# stored 2026-10-21): main text, Methods, figure legends and the legends of Extended Data (ED)
# Fig. 1 to 15. Supplementary Tables 1 to 3 (a PDF) are not in the text. The paper cites them
# for injection coordinates and volumes (1 and 2) and model priors (3), and no result rests on
# them. The Source Data files are listed there and were not read. Paragraph numbers follow the
# publisher's HTML, as the earlier check recorded them, since the stored text has no paragraph
# breaks.
#
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/54bec752-18ea-466b-b6f5-ce253e0f3f80/tool-results/boygkuuyw.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 612 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 attempts/su-2026-03.yaml
```

```
schema_version: 3
id: su-2026-03
datasets:
- archive: dandi
  id: 001893
  version: 0.260817.1647
  doi: 10.48324/dandi.001893/0.260817.1647
  relation: primary
- archive: dandi
  id: 001950
  version: 0.260928.2230
  doi: 10.48324/dandi.001950/0.260928.2230
  relation: primary
paper: doi:10.1038/s41586-026-11026-0
date: 2026-12-28
entry: su-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29001 attempts/su-2026-03.yaml | head -c 29000
```

```
as the paper does not state which.
- claim: fig6c-choice-change-rpe
  outcome: partially_reproduced
  notebook: su_2026_task_physiology.ipynb
  output: claim:fig6c-choice-change-rpe
  measured: 0.675
  notes: Changes of choice rise with RPE in every session (Spearman 0.39 to 0.91). With the Methods' definition
    the correlation is 0.675 over trials, 0.935 over the bins of each session and 0.983 over nine averaged
    bins; none of the three is within 0.756 to 0.924. When the logit of the regression itself is subtracted,
    as in the code, the correlation over trials is 0.813, which is within tolerance.
  deviations:
  - The files hold no fitted values of the Q-learning model, so it is refitted here with a sampler written
    for this entry, on the priors and structure of aind_stan_fit_sim at 89371ee.
  - The paper does not say on what the correlation is computed; the three readings of the claims file
    are shown.
- claim: fig4g-go-cue-excitation
  outcome: reproduced
  notebook: su_2026_task_physiology.ipynb
  output: claim:fig4g-go-cue-excitation
  measured: 211
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +58001 attempts/su-2026-03.yaml | head -c 29000
```

```
thods
    remove, are not marked in the files and are not removed.
  - The files hold no fitted values of the Q-learning model, so it is refitted here with a sampler written
    for this entry, on the priors and structure of aind_stan_fit_sim at 89371ee.
  - The outcome windows are those of the Methods, placed by the modes of the auROC peak times. The Methods
    give no width, so 1 s (main) and 1.5 s are both run. The code's windows (1.5 s wide, centred at the
    lags of auc_windows.json) are the variant.
- claim: fig6i-axons-rpe
  outcome: reproduced
  notebook: su_2026_task_physiology.ipynb
  output: claim:fig6i-axons-rpe
  notes: Over 64 sessions of 7 mice the mean outcome coefficient is +0.186 (p = 7e-13) and the mean chosen-value
    coefficient -0.275 (p = 8e-14), and the angles differ from those of the neurons (p = 0.0002, with
    W = 0.148 and 0.111 in the Methods' windows and 0.117 in the code's, against 0.1). All three positions
    of the window and all windows of the neurons agree. The outcome coefficient is positive in 6 of 7
    mice and the value coefficient negative in all 7.
  deviations:
  - 64 photometry sessions pass the threshold, against 67.
  - The files hold no fitted values of the Q-learning model, so it is refitted here with a sampler written
    for this entry, on the priors and structure of aind_stan_fit_sim at 89371ee.
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +87001 attempts/su-2026-03.yaml | head -c 29500; wc -c attempts/su-2026-03.yaml
```

**Agent calls Bash**

```bash
cd  ls -la transcripts/su-2026; wc -c transcripts/su-2026/*report.md; cat transcripts/su-2026/author-report.md | head -c 29000
```

```
P (+0.183).
    response: No change.
  - claim: retroseq-projection-gene-space
    agrees: true
    outcome: reproduced
    reason: Medians are ordered cortex, cerebellum, spinal cord; p=3e-31. The Methods' rule leaves only
      2 cortex cells, but the code's rule (n=410) agrees.
    response: No change.
  - claim: projection-and-expression-axes
    agrees: true
    outcome: reproduced
    reason: Angle 19.5°, both axes DV-dominant, bootstrap p=1e-4. Resampling animals gives p=0.038.
    response: No change.
  - claim: figs12-trials-per-session
    agrees: true
    outcome: reproduced
    reason: 'Reading (c): mean 338.3, range 94 to 558. [B8] [does not affect a conclusion] Cell 9 misstates
      convergence. It says R-hat is at most 1.10 for 99% of session parameters. Cell 8 prints a 99th percentile
      of 1.123.'
    response: The Q-learning model is now sampled for 10,000 iterations in place of 3,000 and has converged
[... 525 more lines not kept]
```

```
total 2032
drwxr-xr-x   4 runner runner   4096 Dec 29 05:19 .
drwxr-xr-x 677 runner runner  20480 Dec 29 05:19 ..
drwxr-xr-x   2 runner runner   4096 Dec 29 05:19 001893
drwxr-xr-x   2 runner runner   4096 Dec 29 05:19 001950
-rw-r--r--   1 runner runner   1577 Dec 29 05:19 answer-report.md
-rw-r--r--   1 runner runner  16593 Dec 29 05:19 answer.md
-rw-r--r--   1 runner runner   3010 Dec 29 05:19 author-answers-report.md
-rw-r--r--   1 runner runner  99040 Dec 29 05:19 author-answers.md
-rw-r--r--   1 runner runner   8484 Dec 29 05:19 author-report.md
-rw-r--r--   1 runner runner   2918 Dec 29 05:19 author-revise-1-report.md
-rw-r--r--   1 runner runner 310516 Dec 29 05:19 author-revise-1.md
-rw-r--r--   1 runner runner   2549 Dec 29 05:19 author-revise-2-report.md
-rw-r--r--   1 runner runner 102618 Dec 29 05:19 author-revise-2.md
-rw-r--r--   1 runner runner 901235 Dec 29 05:19 author.md
-rw-r--r--   1 runner runner   3076 Dec 29 05:19 claims-check-report.md
-rw-r--r--   1 runner runner  73829 Dec 29 05:19 claims-check.md
-rw-r--r--   1 runner runner   3403 Dec 29 05:19 claims-report.md
-rw-r--r--   1 runner runner 235199 Dec 29 05:19 claims.md
-rw-r--r--   1 runner runner   4297 Dec 29 05:19 reconcile-report.md
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +116400 attempts/su-2026-03.yaml
```

```
h all.
    response: No change.
  - claim: fig6i-axons-rpe
    agrees: true
    outcome: reproduced
    reason: I agree with all.
    response: No change.
  - claim: fig6j-cortical-input-more-positive
    agrees: true
    outcome: reproduced
    reason: 'I agree with all. Item 4: "11 are in the files and 8 pass the criteria." Task cell 10 shows
      all 13 are in the files. Eleven pass the optotagging columns (cell 5).'
    response: Corrected. All 13 units are in the files, 11 pass the optotagging columns and 8 pass all
      the criteria.
  - claim: figs14-waveform-space
    agrees: true
    outcome: partially_reproduced
    reason: I agree. The criterion defines no partial outcome. I accept partial there because one part
      or the direction holds.
    response: No change.
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cd transcripts/su-2026; for f in claims-report claims-check-report author-revise-1-report verifier-2-report author-revise-2-report ; do echo "=== $f"; cat $f.md; done
```

```
=== claims-report
I've written `claims/su-2026.yaml`: 51 claims across both datasets, and every quote matches the paper. `claims_check.py` still exits non-zero. It flags six p-values in ED (Extended Data) Fig. 9h, 14i and 15c because they are printed in LaTeX form, such as `4.2\times {10}^{-4}`. I confirmed all six by reading the text.

## Text and code read
- **Paper:** the version of record, with main text, Methods and all figure and ED legends.
- **Supplement:** Supplementary Tables 1–3 (injection details, model priors) are not in the stored text. No result rests on them.
- **Code:** the paper's linked repositories. The commits are in the file's opening comment.

## Claims

| | Count |
|---|---|
| Total | 51 |
| With a quote / `inferred` | 50 / 1 (ED Fig. 15d) |
| With statistics | 27 |
| With expected values | 24 |
| With a criterion | 51 |
| Resting on `001893` | 6 (one uses transcriptomes held at NeMO) |
| Resting on `001950` | 31 (four need anatomy or gene expression axes from outside) |
| In neither dataset (`elsewhere`) | 14 |
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cd transcripts/su-2026; for f in reconcile-report answer-report author-answers-report verifier-1-report; do echo "=== $f"; cat $f.md; done; ls 001893 001950
```

```
=== reconcile-report
> **Names changed after this report was written.** The attempt this report calls `su-2026-02` is now `su-2026-03`, and the one it calls `su-2026-01` (dandiset 001893) is now `su-2026-02`. The name `su-2026-01` belongs to the published attempt on dandiset 001950, which was not compared here.

# Reconciliation of `su-2026-02` with `su-2026-01`

The `reconciliation` block is written in `attempts/su-2026-02.yaml`, along with six findings marked `found: on_prompt`. The entry has a new notebook, `earlier_findings.ipynb`. The entry's checks give 0 errors, and all four notebooks pass in a clean environment. Nothing was committed, and no blind outcome, statement, note or notebook was changed.

## 1. Was the author blind?
Yes. The audit's lines are the task prompt's own warning, `git log` on the paper's code repositories, the record's own runner URL, a `git show` that printed nothing, and one directory listing. That listing showed the file name `summaries/su-2026-01.md`, and I found no sign that the file was opened.

## 2. Earlier findings
All ten are still present, and dandiset 001893 is at the same version in both attempts.

| Earlier | Subject | Now | Found by |
|---|---|---|---|
| 1 | 8 spinal cord cells with genotype wt/wt | 27 | this check |
| 2 | Methods' sweep rule not applied in the code | 16 | blind attempt |
| 3 | 32 of 96 cells without a transcriptome | 14 | blind attempt |
| 4 | NeMO collection holds no files itself | 28 | this check |
| 5 | Time constant table lacks 14 cells | 29 | this check |
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/su-2026-01.md; ls attempts | grep su-2026; ls summaries | grep su-; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if k in('001893','001950'): print(p,k,json.dumps(v,indent=1))
            elif isinstance(v,str) and v in('001893','001950','DANDI:001893','DANDI:001950'): print(p,json.dumps(x,indent=1)); break
            else: w(v,p+'/'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+'/%d'%i)
w(d)
E
grep -n "su-2026" -r docs README.md | cut -c1-400 | head -20
```

```
# 001950, Su et al. 2026

Twelve claims reproduced (six on an assumption), nine partially (five on an
assumption), four not reproduced (one on an assumption) and one blocked, for
missing data; the three claims that also need the anatomical axes printed by
the paper's code (`with_inputs`) are counted apart, with
`figs18d-outcome-not-on-anatomy-axes` reproduced and
`fig5h-switch-on-anatomy-axes` partially and `fig5d-ignore-on-anatomy-axes` not
reproduced, two of them on an assumption, and the ten anatomy, transcriptomics
and slice claims on data held elsewhere are left out, blocked as `other`
because the Code Ocean collection they rest on has no DOI or commit to pin. The
first verification round agreed with 37 of the 39 outcomes as they stood and
the second with all 39; nothing was proposed after the second, so there was no
third round. The version is 0.260928.2230, the only published one, which the
paper does not cite. The paper, Su et al. (doi:10.1038/s41586-026-11026-0),
maps the axonal projections, gene expression and slice physiology of locus
coeruleus norepinephrine (LC-NE) neurons in mice, and relates the spiking of
LC-NE neurons and the fluorescence of their axons in prelimbic cortex (PL) to
engagement, switching, outcome and reward prediction error (RPE) in a dynamic
foraging task; the dandiset holds 385 NWB files (84 behavior, 163 behavior with
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 28000 claims/su-2026.yaml
```

```
# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, across its two
# datasets, dandisets 001893 (Patch-seq) and 001950 (in vivo physiology and behaviour).
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-28, protocol as stated in docs/protocol.md (version pilot-14, Reader). The
# reader did not look at the datasets' data or files, only at their titles and descriptions.
#
# Text read. The version of record, from the publisher's HTML (paper/10.1038-s41586-026-11026-0.txt,
# stored 2026-10-21): main text, Methods, figure legends and the legends of Extended Data (ED)
# Fig. 1 to 15. Supplementary Tables 1 to 3 (a PDF) are not in the text. The paper cites them
# for injection coordinates and volumes (1 and 2) and model priors (3), and no result rests on
# them. The Source Data files are listed there and were not read. Paragraph numbers follow the
# publisher's HTML, as the earlier check recorded them, since the stored text has no paragraph
# breaks.
#
# Code read, from the index the paper's Code availability links,
# github.com/AllenNeuralDynamics/locus_coeruleus_norepinephrine_neurons at 43f7083, which lists
# 16 Code Ocean capsules in collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec. All repositories are
# under github.com/AllenNeuralDynamics.
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28001 claims/su-2026.yaml | head -c 29000
```

```
model's does not (standard choice).
- id: cortical-innervation-by-distance
  statement: Within isocortex, single LC-NE neurons tend to innervate nearby areas, the
    correlation of axon length between two areas falling with the distance between them.
  source: Results, LC-NE projections are spatially organized, paragraph 4; ED Fig. 2e-h
  quote: Individual cells tended to project to nearby regions, without evidence of individual
    cells consistently targeting spatially separated, but functionally related regions (Extended
    Data Fig. 2e–h ).
  data: elsewhere
  where: Code Ocean capsule aind-LC-morphologies (5888750; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec); not pinned by a DOI
  criterion: Spearman correlation across neurons of axon length between pairs of cortical areas,
    against the distance between the areas' centroids (ED Fig. 2f,g; aind-LC-morphologies at
    e3105c1). The paper gives no test of the decrease. Reproduced when the pairwise correlation
    falls with centroid distance (Spearman rho below zero, permutation of area labels p < 0.05;
    standard choice). The paper gives no test for functionally related areas, so that half of the
    sentence is reported and not judged.
- id: mapseq-consistent
  statement: MAPseq/BARseq barcoding finds LC-NE neurons projecting across the CNS, with soma and
    axon distributions consistent with the single-neuron reconstructions.
[... 474 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +57001 claims/su-2026.yaml
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/54bec752-18ea-466b-b6f5-ce253e0f3f80/tool-results/blc3hgr8t.txt

Preview (first 2KB):
g behavioural features to spatial axes). The
    axes come from outside the dataset, by LDA on retrograde labels and CCA on MERFISH genes. The
    code prints them (F_spatial-axis-comparison.ipynb, order ML, AP, DV) as [0.024, 0.332, 0.943]
    for the projection axis and [-0.248, 0.499, 0.830] for the expression axis, and subtracts a
    constant from the coordinates, which does not change r. The two r are given to the axes in the
    order the legend names them; the code draws the expression panel first. As both are 0.36, this
    does not affect the outcome. Reproduced when both r are positive with p < 0.05 and within
    tolerance.
  depends_on:
  - fig5b-baseline-predicts-ignore
  - projection-and-expression-axes
- id: fig5g-switch-dorsal
  datasets:
  - "001950"
  statement: Neurons with higher activity in the 500 ms after the go cue on switch than on stay
    choices lie more dorsal in LC (114 cells, 15 mice; linear model R2 = 0.168).
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml,collections
c={x['id']:x for x in yaml.safe_load(open('claims/su-2026.yaml'))['claims']}
a=yaml.safe_load(open('attempts/su-2026-03.yaml'))
k=collections.Counter();s=collections.Counter()
for o in a['outcomes']:
    d=c[o['claim']].get('data','dataset'); k[(d,o['outcome'])]+=1
    if o.get('assumed'): s[(d,o['outcome'])]+=1
print(k);print('assumed',s,sum(s.values()))
for v in a['verifications']:
    print(v['date'],sum(r['agrees'] for r in v['results']),[r['claim'] for r in v['results'] if not r['agrees']])
print(a.keys())
for i,f in enumerate(a['findings'],1): print(i,f.get('severity'),f.get('found'),f.get('datasets'))
E
for f in $(ls docs/pilot-notes/*-0[23].md | head -40); do head -1 $f; done
ls docs/pilot-notes/*-0[23].md | wc -l
git log --oneline -5; sed -n '/^- id: fig5g/,$p' claims/su-2026.yaml | grep -A5 -E "^- id|statement:" | head -230
```

```
Counter({('dataset', 'reproduced'): 19, ('elsewhere', 'reproduced'): 11, ('dataset', 'partially_reproduced'): 10, ('dataset', 'not_reproduced'): 3, ('elsewhere', 'partially_reproduced'): 2, ('elsewhere', 'blocked'): 2, ('with_inputs', 'partially_reproduced'): 2, ('with_inputs', 'not_reproduced'): 1, ('with_inputs', 'reproduced'): 1})
assumed Counter({('dataset', 'reproduced'): 7, ('dataset', 'partially_reproduced'): 3, ('dataset', 'not_reproduced'): 3, ('elsewhere', 'partially_reproduced'): 2, ('elsewhere', 'reproduced'): 1, ('with_inputs', 'not_reproduced'): 1}) 17
2026-12-28 46 ['snrnaseq-single-cluster', 'fig5g-switch-dorsal', 'fig6f-outcome-angles-nonuniform', 'fig6f-cortex-projecting-rpe-biased', 'figs15t-crosscorrelogram-outcome-axis']
2026-12-29 50 ['patchseq-ne-identity']
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications', 'reconciliation'])
1 None None None
2 None None None
3 None None None
4 None None None
5 None None None
6 None None None
7 None None None
8 None None None
9 None None None
10 None None None
11 None None None
12 None None None
13 None None None
14 None None None
15 None None None
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Nineteen claims reproduced on the two datasets, ten partially and three not reproduced, and none blocked; the four claims that also need anatomical or gene expression axes from outside (`with_inputs`) are counted apart, with one reproduced, two partially and one not reproduced. The 15 claims on data elsewhere are left out of these counts: 11 reproduced, two partially and two blocked as `methods_underspecified`. Seventeen of the 51 outcomes rest on an assumption. The first verification round agreed with 46 outcomes; the author took the verifier's outcome for `fig6f-outcome-angles-nonuniform` (partially reproduced), `fig6f-cortex-projecting-rpe-biased` (not reproduced) and `snrnaseq-single-cluster` (blocked), and kept `fig5g-switch-dorsal` as not reproduced and `figs15t-crosscorrelogram-outcome-axis` as reproduced where the verifier had partially reproduced. The second round agreed with 50, these two included, and disputed only how `patchseq-ne-identity` was argued; no change of outcome was proposed after it, so there was no third round. It pins versions 0.260817.1647 of 001893 and 0.260928.2230 of 001950. The paper, Su, Kosillo, Jung et al., "Topographic structure and function of locus coeruleus noradrenaline neurons" (Nature, doi:10.1038/s41586-026-11026-0), reports that the projections, gene expression and electrical properties of LC-NE neurons in mice are organized mainly from dorsal to ventral, and that their activity in a dynamic foraging task relates to engagement, switching and reward prediction error (RPE) by position and projection target. This is the first attempt on the whole paper: `su-2026-02` took 001893 alone and `su-2026-01` took 001950 alone, and the attempt was made blind and then compared with the former only. No claim that both tested changed outcome, and eleven that the earlier one had blocked now have a result, ten reproduced and `lc-definition` partially, because this attempt read the paper's files in a public bucket that has no DOI or version. The anatomy and gene expression claims hold on those files, among them primary targets (forebrain from dorsal LC, hindbrain from ventral, median depths 4356 and 4731 um) and two mainly dorsal-ventral axes 19.5 degrees apart. Axon density could not be tested, as the paper names no volume, measure or threshold, nor could the single gene expression cluster, as a silhouette score has no value for one cluster. In the slices the sample counts match exactly and the spike waveform differences reproduce, while the longer time constants of cortex-projecting cells reach p = 0.0034 and 0.014 under the Methods' sweep rule where the paper has p < 0.001. In the task 211 of 212 neurons respond to the go cue, 47.2% distinguish ignored from responded cues before it, and the axons in prelimbic cortex follow RPE. The spatial claims are weaker: the ventral gradient for ignored cues is partial (R2 = 0.103 against 0.152), the dorsal gradient for switches misses significance (R2 = 0.084, p = 0.056, against 0.168), and neurons excited by reward do not lie more dorsally. `fig5g-switch-dorsal` turns on one session at the cut on side bias (p = 0.047 without it), and on the authors' own 241 units p is 0.003. The RPE bias of the cortex-projecting neurons, 8 here, appears only with the code's outcome windows (p = 0.014, against 0.20 and 0.26 with the Methods'). `figs16-pupil-spiking` is partial, with the time constant matching but 31 neurons negative and 7 positive before the go cue. The author asked a reader whether the neuron counts of `lc-definition` are per mouse or per hemisphere; the answer, per hemisphere, brought the core count inside tolerance and left the outcome partial, and the re-run after it moved `fig5g-switch-dorsal` from partially to not reproduced, as the refitted Q-learning model decided differently on that session. Round 1 found that the missing drift regressor and the spatial tests on fewer than 100 neurons were not stated, that video licks were loaded but not used, and that one text came from another run; in reply these were stated or fixed, the sampler was run until it converged, the authors' units were added as a variant, and with the video licks `figs15q-spontaneous-vs-task-licks` went from reproduced to partially reproduced. Round 2 found that the text gave Dbh in 60 of 64 libraries where the output printed 64; the gene sequence had been read unpinned from Ensembl, and with a fixed assembly checked by hash the count is 60 again, the cause of the difference not being established. The author's final run took about 14 minutes, and the task notebook about 9 minutes after round 1. EBI refused parallel connections and later a download, which failed one full run, MouseLight returned a 502 and NeMO limited request rates; retries and fewer connections fixed these.""",
"""Eight of the 54 spinal cord cells of 001893, all those of donors sub-1435396971 and sub-1435397039, have the genotype wt/wt in their files and C57BL6J in their sample names, where the Methods describe only Dbh-Cre;Ai65 mice (major); without them the waveform difference from cortex goes from p = 0.00018 to 0.0079 with the Methods' sweep rule and from 0.0099 to 0.14 without it, and that from cerebellum is no longer significant (0.17 and 0.19). This finding and five others were confirmed when the attempt was compared with `su-2026-02`, all ten of whose findings are still present; the findings made blind carry no severity. In 001950 nothing marks which units the paper used or which project to cortex, so the claims on the latter need the list of 13 printed in the paper's code, and the optotagging columns hold one laser setting per unit where the code accepts any, so 36 of the paper's 241 units fail by them. The unit tables hold no spike amplitudes per spike or trial and do not mark periods of abrupt drift, so the drift regressor of every spiking regression is left out. The ISI violation ratio and the L-ratio are empty for all 132 tetrode units read, four optotagged Neuropixels units have no CCF position, two sessions the code uses are missing and two it marks as passing QC are deposited as behaviour only, and two files of mouse 763360 have no trial table. The times of `tongue_movements` in 43 files start at the first go cue and not on the clock of the other tables, which no description says; `reward_outcome_time` holds the time of the choice; 80 of 383 files describe right licks as left licks; `reward_delay` is negative on 5 of 395 trials of one session; and 8 of 42 mice are marked female where the paper has 6. In 001893 only 64 of 96 cells have a sequencing library, though the paper says the identity of each cell was confirmed, seal and access resistance are only in the acquisition software's notebook inside each file, and by them 78 of 96 cells pass the Methods' rule. The minor findings there are a filtering field that reads PLACEHOLDER in all 96 files, 17 long-square sweeps without a bias current, a wrong URL in `datasets.tsv` and a NeMO collection that holds its files only in five child collections; one donor also lacks sex, age or donor id. The deposited MMIDAS runs hold 4,845 cells, not 4,743. The code departs from the Methods in four places: it does not apply the Patch-seq sweep rule, which leaves 26 of 96 cells without a time constant; it sets the silhouette score to 1 for a single cluster, which then scores highest by construction; it moves the Markov model of axons by 1 um per step, not 10; and it uses fixed outcome windows of 1.5 s, from which the printed Rayleigh z of 19.53 comes, where windows placed as in the Methods give more than 25. In the paper, dorsal spikes are called more symmetric while the feature mapped moves away from symmetry dorsally, ED Fig. 15 prints p = 2.91e-2 for a chi-squared of 2.46 whose p is 0.29, and the mean axon length of 34.20 cm is that of the 80 neurons traced in full, against 28.50 cm for all 132. The questions put to the paper's authors include how the identity of each Patch-seq cell was confirmed, how sub-coeruleus is outlined, how a single cluster was scored, which sessions the behavioural averages cover, whether a switch is defined against the last trial or the last response, which groups the Fisher tests of Fig. 5k and 6j compare, and which outcome windows and test stand behind Fig. 6a and 6f.""",
"""The author's points on the protocol: `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects, so it was removed; blinding was incomplete, as a listing showed `entries/su-2026-001950` and `claims/su-2026/`, which were not opened, and the claims file's header mentions an earlier check; it does not say what to do when only the code's variant matches a printed value, and the variant was used only where the printed value comes from that code, marked as assumed; some criteria define only reproduced, so the general definitions were used for the other outcomes; the criterion of `fig6a-outcome-space` allows a partial result only if the dorsal component agrees, and as only the anterior one does it was recorded as not reproduced; no blocking reason fits public data that the paper does not identify, and `methods_underspecified` was used for `axon-density`; and public sources without a version cannot be pinned, so folder names or the access date were recorded, MouseLight now serving 1,651 neurons against the paper's 1,549."""]
w=lambda p:textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/su-2026-03.md','w').write("# su-2026, Su et al. 2026, third attempt\n\n"+"\n\n".join(map(w,P))+"\n")
S="""Most of the paper's main findings held up in this data, but the position of some task signals within locus coeruleus did not. Dorsal neurons project mainly to the forebrain and ventral ones to the hindbrain, gene expression follows the same axis, and noradrenaline axons in prelimbic cortex track reward prediction error. Neurons more active before ignored cues lie ventrally, though more weakly than reported. The dorsal position of switch-preferring and reward-excited neurons and the prediction-error bias of cortex-projecting neurons did not reproduce, most likely because fewer neurons could be identified (212 against 241) and the paper's code and Methods use different outcome windows. A single gene expression cluster and dense axons outside the striatum could not be tested, as the methods are underspecified."""
open('summaries/su-2026-03.md','w').write(S+"\n")
print(len(S.split()),[len(p.split()) for p in P])
E
python $TMPDIR/n.py; tail -c 50 summaries/yemini-2021-01.md | od -c | tail -3; grep -nE "—|–|rather|\*\*" docs/pilot-notes/su-2026-03.md summaries/su-2026-03.md; git status --short | grep -E "docs|summ|claims|attempts"
```

```
124 [753, 625, 166]
0000040   a   n   d       t   h   a   t       i   m   a   g   i   n   g
0000060   .  \n
0000062
?? docs/pilot-notes/su-2026-03.md
?? summaries/su-2026-03.md
```

**Agent**

The notes are written and pass the style check. The summary is 124 words, so I'm trimming it to get under the 120-word limit.

**Agent calls Bash**

```bash
cd  cat > summaries/su-2026-03.md <<'E'
Most of the paper's main findings held up in this data, but the position of some task signals within locus coeruleus did not. Dorsal neurons project mainly to the forebrain and ventral ones to the hindbrain, gene expression follows the same axis, and noradrenaline axons in prelimbic cortex track reward prediction error. Neurons more active before ignored cues lie ventrally, though more weakly than reported. The dorsal position of switch-preferring and reward-excited neurons and the prediction-error bias of cortex-projecting neurons did not reproduce, most likely because fewer neurons could be identified (212 against 241) and the paper's code and Methods use different outcome windows. A single gene expression cluster and dense axons outside the striatum could not be tested, as the methods are underspecified.
E
sed -i "s/ in this data, but the position/, but the position/; s/project mainly to/project to/; s/, as the methods are underspecified/ for lack of method details/" summaries/su-2026-03.md
wc -w summaries/su-2026-03.md; cat docs/pilot-notes/su-2026-03.md summaries/su-2026-03.md; git status --short | grep -E "docs|summ|claims|attempts|entries"
```

```
120 summaries/su-2026-03.md
# su-2026, Su et al. 2026, third attempt

Nineteen claims reproduced on the two datasets, ten partially and three not
reproduced, and none blocked; the four claims that also need anatomical or gene
expression axes from outside (`with_inputs`) are counted apart, with one
reproduced, two partially and one not reproduced. The 15 claims on data
elsewhere are left out of these counts: 11 reproduced, two partially and two
blocked as `methods_underspecified`. Seventeen of the 51 outcomes rest on an
assumption. The first verification round agreed with 46 outcomes; the author
took the verifier's outcome for `fig6f-outcome-angles-nonuniform` (partially
reproduced), `fig6f-cortex-projecting-rpe-biased` (not reproduced) and
`snrnaseq-single-cluster` (blocked), and kept `fig5g-switch-dorsal` as not
reproduced and `figs15t-crosscorrelogram-outcome-axis` as reproduced where the
verifier had partially reproduced. The second round agreed with 50, these two
included, and disputed only how `patchseq-ne-identity` was argued; no change of
outcome was proposed after it, so there was no third round. It pins versions
0.260817.1647 of 001893 and 0.260928.2230 of 001950. The paper, Su, Kosillo,
Jung et al., "Topographic structure and function of locus coeruleus
noradrenaline neurons" (Nature, doi:10.1038/s41586-026-11026-0), reports that
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i "s/most likely because fewer neurons could be identified/most likely because fewer neurons were identifiable/; s/, though more weakly than reported/, but more weakly than reported/" summaries/su-2026-03.md
sed -i "s/sweep rule, which leaves 26 of 96 cells$/sweep rule, which leaves 26 of 96 cells/" docs/pilot-notes/su-2026-03.md
wc -w summaries/su-2026-03.md; cat summaries/su-2026-03.md
```

```
119 summaries/su-2026-03.md
Most of the paper's main findings held up, but the position of some task signals within locus coeruleus did not. Dorsal neurons project to the forebrain and ventral ones to the hindbrain, gene expression follows the same axis, and noradrenaline axons in prelimbic cortex track reward prediction error. Neurons more active before ignored cues lie ventrally, but more weakly than reported. The dorsal position of switch-preferring and reward-excited neurons and the prediction-error bias of cortex-projecting neurons did not reproduce, most likely because fewer neurons were identifiable (212 against 241) and the paper's code and Methods use different outcome windows. A single gene expression cluster and dense axons outside the striatum could not be tested for lack of method details.
```

**Agent**

I wrote both files, `docs/pilot-notes/su-2026-03.md` and `summaries/su-2026-03.md`, and changed nothing else. The summary is 119 words in five sentences. The `catalystneuro` field is empty for both dandisets, so the notes leave out the conversion sentence.

`readme_row.py` counts only the 36 claims that rest on the two dandisets. The notes therefore give the 15 claims on data elsewhere separately, counted from the attempt record and the claims file.

## Notes: `docs/pilot-notes/su-2026-03.md`

# su-2026, Su et al. 2026, third attempt

Nineteen claims reproduced on the two datasets, ten partially and three not reproduced, and none blocked; the four claims that also need anatomical or gene expression axes from outside (`with_inputs`) are counted apart, with one reproduced, two partially and one not reproduced. The 15 claims on data elsewhere are left out of these counts: 11 reproduced, two partially and two blocked as `methods_underspecified`. Seventeen of the 51 outcomes rest on an assumption. The first verification round agreed with 46 outcomes; the author took the verifier's outcome for `fig6f-outcome-angles-nonuniform` (partially reproduced), `fig6f-cortex-projecting-rpe-biased` (not reproduced) and `snrnaseq-single-cluster` (blocked), and kept `fig5g-switch-dorsal` as not reproduced and `figs15t-crosscorrelogram-outcome-axis` as reproduced where the verifier had partially reproduced. The second round agreed with 50, these two included, and disputed only how `patchseq-ne-identity` was argued; no change of outcome was proposed after it, so there was no third round. It pins versions 0.260817.1647 of 001893 and 0.260928.2230 of 001950. The paper, Su, Kosillo, Jung et al., "Topographic structure and function of locus coeruleus noradrenaline neurons" (Nature, doi:10.1038/s41586-026-11026-0), reports that the projections, gene expression and electrical properties of LC-NE neurons in mice are organized mainly from dorsal to ventral, and that their activity in a dynamic foraging task relates to engagement, switching and reward prediction error (RPE) by position and projection target. This is the first attempt on the whole paper: `su-2026-02` took 001893 alone and `su-2026-01` took 001950 alone, and the attempt was made blind and then compared with the former only. No claim that both tested changed outcome, and eleven that the earlier one had blocked now have a result, ten reproduced and `lc-definition` partially, because this attempt read the paper's files in a public bucket that has no DOI or version. The anatomy and gene expression claims hold on those files, among them primary targets (forebrain from dorsal LC, hindbrain from ventral, median depths 4356 and 4731 um) and two mainly dorsal-ventral axes 19.5 degrees apart. Axon density could not be tested, as the paper names no volume, measure or threshold, nor could the single gene expression cluster, as a silhouette score has no value for one cluster. In the slices the sample counts match exactly and the spike waveform differences reproduce, while the longer time constants of cortex-projecting cells reach p = 0.0034 and 0.014 under the Methods' sweep rule where the paper has p < 0.001. In the task 211 of 212 neurons respond to the go cue, 47.2% distinguish ignored from responded cues before it, and the axons in prelimbic cortex follow RPE. The spatial claims are weaker: the ventral gradient for ignored cues is partial (R2 = 0.103 against 0.152), the dorsal gradient for switches misses significance (R2 = 0.084, p = 0.056, against 0.168), and neurons excited by reward do not lie more dorsally. `fig5g-switch-dorsal` turns on one session at the cut on side bias (p = 0.047 without it), and on the authors' own 241 units p is 0.003. The RPE bias of the cortex-projecting neurons, 8 here, appears only with the code's outcome windows (p = 0.014, against 0.20 and 0.26 with the Methods'). `figs16-pupil-spiking` is partial, with the time constant matching but 31 neurons negative and 7 positive before the go cue. The author asked a reader whether the neuron counts of `lc-definition` are per mouse or per hemisphere; the answer, per hemisphere, brought the core count inside tolerance and left the outcome partial, and the re-run after it moved `fig5g-switch-dorsal` from partially to not reproduced, as the refitted Q-learning model decided differently on that session. Round 1 found that the missing drift regressor and the spatial tests on fewer than 100 neurons were not stated, that video licks were loaded but not used, and that one text came from another run; in reply these were stated or fixed, the sampler was run until it converged, the authors' units were added as a variant, and with the video licks `figs15q-spontaneous-vs-task-licks` went from reproduced to partially reproduced. Round 2 found that the text gave Dbh in 60 of 64 libraries where the output printed 64; the gene sequence had been read unpinned from Ensembl, and with a fixed assembly checked by hash the count is 60 again, the cause of the difference not being established. The author's final run took about 14 minutes, and the task notebook about 9 minutes after round 1. EBI refused parallel connections and later a download, which failed one full run, MouseLight returned a 502 and NeMO limited request rates; retries and fewer connections fixed these.

Eight of the 54 spinal cord cells of 001893, all those of donors sub-1435396971 and sub-1435397039, have the genotype wt/wt in their files and C57BL6J in their sample names, where the Methods describe only Dbh-Cre;Ai65 mice (major); without them the waveform difference from cortex goes from p = 0.00018 to 0.0079 with the Methods' sweep rule and from 0.0099 to 0.14 without it, and that from cerebellum is no longer significant (0.17 and 0.19). This finding and five others were confirmed when the attempt was compared with `su-2026-02`, all ten of whose findings are still present; the findings made blind carry no severity. In 001950 nothing marks which units the paper used or which project to cortex, so the claims on the latter need the list of 13 printed in the paper's code, and the optotagging columns hold one laser setting per unit where the code accepts any, so 36 of the paper's 241 units fail by them. The unit tables hold no spike amplitudes per spike or trial and do not mark periods of abrupt drift, so the drift regressor of every spiking regression is left out. The ISI violation ratio and the L-ratio are empty for all 132 tetrode units read, four optotagged Neuropixels units have no CCF position, two sessions the code uses are missing and two it marks as passing QC are deposited as behaviour only, and two files of mouse 763360 have no trial table. The times of `tongue_movements` in 43 files start at the first go cue and not on the clock of the other tables, which no description says; `reward_outcome_time` holds the time of the choice; 80 of 383 files describe right licks as left licks; `reward_delay` is negative on 5 of 395 trials of one session; and 8 of 42 mice are marked female where the paper has 6. In 001893 only 64 of 96 cells have a sequencing library, though the paper says the identity of each cell was confirmed, seal and access resistance are only in the acquisition software's notebook inside each file, and by them 78 of 96 cells pass the Methods' rule. The minor findings there are a filtering field that reads PLACEHOLDER in all 96 files, 17 long-square sweeps without a bias current, a wrong URL in `datasets.tsv` and a NeMO collection that holds its files only in five child collections; one donor also lacks sex, age or donor id. The deposited MMIDAS runs hold 4,845 cells, not 4,743. The code departs from the Methods in four places: it does not apply the Patch-seq sweep rule, which leaves 26 of 96 cells without a time constant; it sets the silhouette score to 1 for a single cluster, which then scores highest by construction; it moves the Markov model of axons by 1 um per step, not 10; and it uses fixed outcome windows of 1.5 s, from which the printed Rayleigh z of 19.53 comes, where windows placed as in the Methods give more than 25. In the paper, dorsal spikes are called more symmetric while the feature mapped moves away from symmetry dorsally, ED Fig. 15 prints p = 2.91e-2 for a chi-squared of 2.46 whose p is 0.29, and the mean axon length of 34.20 cm is that of the 80 neurons traced in full, against 28.50 cm for all 132. The questions put to the paper's authors include how the identity of each Patch-seq cell was confirmed, how sub-coeruleus is outlined, how a single cluster was scored, which sessions the behavioural averages cover, whether a switch is defined against the last trial or the last response, which groups the Fisher tests of Fig. 5k and 6j compare, and which outcome windows and test stand behind Fig. 6a and 6f.

The author's points on the protocol: `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects, so it was removed; blinding was incomplete, as a listing showed `entries/su-2026-001950` and `claims/su-2026/`, which were not opened, and the claims file's header mentions an earlier check; it does not say what to do when only the code's variant matches a printed value, and the variant was used only where the printed value comes from that code, marked as assumed; some criteria define only reproduced, so the general definitions were used for the other outcomes; the criterion of `fig6a-outcome-space` allows a partial result only if the dorsal component agrees, and as only the anterior one does it was recorded as not reproduced; no blocking reason fits public data that the paper does not identify, and `methods_underspecified` was used for `axon-density`; and public sources without a version cannot be pinned, so folder names or the access date were recorded, MouseLight now serving 1,651 neurons against the paper's 1,549.

## Summary: `summaries/su-2026-03.md`

Most of the paper's main findings held up, but the position of some task signals within locus coeruleus did not. Dorsal neurons project to the forebrain and ventral ones to the hindbrain, gene expression follows the same axis, and noradrenaline axons in prelimbic cortex track reward prediction error. Neurons more active before ignored cues lie ventrally, but more weakly than reported. The dorsal position of switch-preferring and reward-excited neurons and the prediction-error bias of cortex-projecting neurons did not reproduce, most likely because fewer neurons were identifiable (212 against 241) and the paper's code and Methods use different outcome windows. A single gene expression cluster and dense axons outside the striatum could not be tested for lack of method details.

## End of run

21 turns, 2 minutes, $1.64 at API prices, result: success.
