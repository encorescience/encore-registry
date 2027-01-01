# hammer-2015 · recorder · run 53098426522

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py hammer-2015; ls -la transcripts/hammer-2015 summaries | head -60; wc attempts/hammer-2015-01.yaml claims/hammer-2015.yaml
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/182dfc22-2271-496d-a134-a6c5fe78785a/tool-results/b3h85nhdy.txt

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
cat claims/hammer-2015.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'ds002424' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1)[:5000])
        else:
            for k,v in o.items():
                if 'ds002424' in k: print(k,json.dumps(v,indent=1)[:5000])
                else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/182dfc22-2271-496d-a134-a6c5fe78785a/tool-results/b2s2hod2o.txt

Preview (first 2KB):
# Claims for Hammer, Tennekoon, Cooke, Gayda, Stein & Booth (2015), "Feedback associated with
# expectation for larger-reward improves visuospatial working memory performances in children with
# ADHD", Developmental Cognitive Neuroscience, doi:10.1016/j.dcn.2015.06.002, on OpenNeuro ds002424.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC4536089, JATS XML flattened to text), with
# the main text, Experimental procedures, figure legends and Tables 1 to 5. The text cites no
# supplement. Not supplied: the images of Figures 1 to 5 and the reference list. The post hoc
# p-values printed only inside Figures 2, 3C, 4A and 5 are therefore not recorded, and no value was
# read from a figure.
# Code: the paper links no analysis code. It names SPM8, ArtRepair, SPSS, Matlab and E-Prime, which
# are general tools, so no open detail is settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
# paper and dataset (papers/match/openneuro-ds002424.yaml) was read. It says that the dataset now has
# 79 subjects, against the paper's 34. The paper gives no participant identifiers (O1).
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/hammer-2015-01.yaml"
}
```

```
1	schema_version: 3
2	id: hammer-2015-01
3	datasets:
4	- archive: openneuro
5	  id: ds002424
6	  version: 1.2.0
7	  doi: 10.18112/openneuro.ds002424.v1.2.0
8	  relation: primary
9	paper: doi:10.1016/j.dcn.2015.06.002
10	date: 2026-12-31
11	entry: hammer-2015
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1469 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/hammer-2015-01.yaml'))
on=False
for o in d['outcomes']:
    if o['claim'].startswith('fig4a-adhd-highest'): on=True
    if on: print(o['claim'],o['outcome'],'|',o.get('notes'),'\n')
E
```

```
fig4a-adhd-highest-with-large-reward-feedback not_reproduced | Large reward with feedback does not have the highest mean in ADHD; it has 0.501 and SR-FB 0.504. It differs from LR-noFB by 0.086 with uncorrected p = 0.029, which is 0.118 after correction for four, and not from SR-noFB (p = 0.35) or SR-FB (p = 0.92). No variant gives all three. The outcome changes in 13 of 43 variants, which make the claim partially reproduced. Among them are 2 s events (O4b), 8 mm spheres, and uncorrected tests (O3b) with one image per boy and task (O8b) or with regions all grown. The outcome is seed sensitive. Under the seed plus 1000, 2000, 3000 and 4000 it is partially reproduced, not reproduced, not reproduced and not reproduced. The values are (+1000) highest LR-FB, p 0.047 0.785 1.000, (+2000) highest LR-FB, p 0.063 0.885 1.000, (+3000) highest SR-FB, p 0.044 1.000 1.000, (+4000) highest LR-FB, p 0.050 0.708 1.000. Which boys were in the paper's sample is asked of its authors (findings). The open settings are asked of the paper's authors (findings). 

fig4a-nc-no-condition-differences reproduced | No pair of conditions differs in NC, even before correction (smallest p = 0.152). No variant gives a difference after correction. The outcome changes in 8 of 43 variants, all with uncorrected tests (O3b), which make the claim not reproduced. Among them are movement regressors (O6b) and the boys closest to Table 1. The four other registration seeds give the same outcome. The values are (+1000) least p 0.542, (+2000) least p 0.626, (+3000) least p 0.488, (+4000) least p 0.586. Which boys were in the paper's sample is asked of its authors (findings). The open settings are asked of the paper's authors (findings). 

fig4a-group-differences-except-large-reward-feedback partially_reproduced | The groups differ in LR-noFB (corrected p = 0.002) with NC higher. SR-noFB (0.127) and SR-FB (0.155) do not pass, nor does LR-FB (0.362). The outcome changes in 4 of 21 variants. The claim is not reprodu
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/hammer-2015-01.yaml'))
for k,v in d.items():
    if k!='outcomes': print('##',k,'\n',yaml.safe_dump(v,width=200,allow_unicode=True,sort_keys=False))
print({o.get('verification') is not None for o in d['outcomes']}, set(k for o in d['outcomes'] for k in o))
E
```

```
<persisted-output>
Output too large (54.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/182dfc22-2271-496d-a134-a6c5fe78785a/tool-results/bbxq2pncz.txt

Preview (first 2KB):
## schema_version 
 3
...

## id 
 hammer-2015-01
...

## datasets 
 - archive: openneuro
  id: ds002424
  version: 1.2.0
  doi: 10.18112/openneuro.ds002424.v1.2.0
  relation: primary

## paper 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py hammer-2015; ls -la transcripts/hammer-2015; ls summaries | tail -8; f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); wc -w $f; cat $(echo $f | cut -d' ' -f1,2)
```

```
| [OPENNEURO:ds002424](https://openneuro.org/datasets/ds002424/versions/1.2.0) | [Hammer et al. 2015](https://doi.org/10.1016/j.dcn.2015.06.002) | 19 | 10 | 26 | 0 | [`hammer-2015`](entries/hammer-2015) |
total 904
drwxr-xr-x   2 runner runner   4096 Jan  1 06:07 .
drwxr-xr-x 745 runner runner  24576 Jan  1 06:07 ..
-rw-r--r--   1 runner runner   6925 Jan  1 06:07 author-report.md
-rw-r--r--   1 runner runner   2687 Jan  1 06:07 author-revise-1-report.md
-rw-r--r--   1 runner runner 215649 Jan  1 06:07 author-revise-1.md
-rw-r--r--   1 runner runner   2645 Jan  1 06:07 author-revise-2-report.md
-rw-r--r--   1 runner runner  77602 Jan  1 06:07 author-revise-2.md
-rw-r--r--   1 runner runner 351901 Jan  1 06:07 author.md
-rw-r--r--   1 runner runner   2416 Jan  1 06:07 claims-check-report.md
-rw-r--r--   1 runner runner  22935 Jan  1 06:07 claims-check.md
-rw-r--r--   1 runner runner   2485 Jan  1 06:07 claims-report.md
-rw-r--r--   1 runner runner  70890 Jan  1 06:07 claims.md
-rw-r--r--   1 runner runner  13691 Jan  1 06:07 verifier-1-report.md
-rw-r--r--   1 runner runner  42949 Jan  1 06:07 verifier-1.md
-rw-r--r--   1 runner runner   7164 Jan  1 06:07 verifier-2-report.md
-rw-r--r--   1 runner runner  52252 Jan  1 06:07 verifier-2.md
zheng-2024-01.md
zheng-2026-01.md
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); cat $(echo $f | cut -d' ' -f3-5); cat $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3)
```

```
# aerts-2018, Aerts et al. 2018

Twenty-six claims reproduced on the dataset, none partially and four not
reproduced, and none blocked; the link claim `link-participants`, which matches
the 25 patients and 11 controls to Table 1, is counted apart and reproduced.
Eleven outcomes rest on an assumption, eight of them on tumor regions rebuilt
here because the authors' are not deposited, and four are marked seed
sensitive. The first verification round agreed with 30 of the 31 outcomes and
gave `fig5-g-global-efficiency` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 31; after it
the author proposed three changes, and a third round reviewed those claims and
agreed with all three. It pins version 5.0.1. The paper, "Modeling Brain
Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro, 2018,
doi:10.1523/eneuro.0083-18.2018), fits a reduced Wong-Wang model to the
structural and functional connectivity of 11 glioma patients, 14 meningioma
patients and 11 controls the day before the patients' surgery, and reports that
individual tuning improves the fit, that local inhibition (J) corrected for
region size is lower in tumor regions and higher outside them than in controls,
and that the model parameters go with global efficiency and, in tumor regions,
with reaction time and sustained attention. The claims were written from the
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if 'ds002424' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1)[:4000]);return
        for k,v in o.items():
            if 'ds002424' in k: print(k,json.dumps(v,indent=1)[:4000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
head -c 22000 claims/hammer-2015.yaml | tail -c 20000
```

```
Each scan: a 48-trial spatial 2-back (VSWM) task with a fixation task before and after it, in
#   which a key is pressed when the cross changes colour (4/12 of the trials). A trial is 2 s (letter
#   1200 ms, then 800 ms). 145 images, TR 2 s, 32 interleaved slices, 2 x 2 x 4 mm effective voxels, 3 T.
#   48 trials of 2 s fill 96 s of the 290 s scan. The paper does not say how long each fixation task
#   lasts or how the rest is filled, so onsets are to be taken from the dataset's event records.
# - One T1-weighted image (1 mm).
# - Measured: responses and reaction times, A-prime, hit-rate, false-alarm rate, BOLD, head movement.
#
# Shared methods, cited in the criteria by letter.
# M1 Behaviour (Behavioral measures). H = hits / (hits + misses); F = false alarms / (false alarms +
#    correct rejections); A' = 0.5 + sign(H-F) x ((H-F)^2 + |H-F|) / (4 max(H,F) - 4 H F). One value
#    per boy and condition. A' is taken as 0.5 when H = F, the paper's chance value; the
#    formula itself is 0/0 when H and F are both 0 or both 1.
# M2 Three-way ANOVA (Results, Behavioral results). Group (ADHD, NC) between subjects; Reward and
#    Feedback within subjects; F(1, 32). Threshold p < 0.05.
# M3 Post hoc t-tests (Results, Behavioral results; Figure 2 legend). Between groups, independent
#    samples t-tests, one per condition, Bonferroni corrected for four comparisons. Two-sided: the
#    paper does not say so, but the printed p = 0.056 for r = -0.42 (n = 34, Table 3) is the two-sided p
#    times 4 (0.054; one-sided 0.027). The bound printed for t(16) = 2.91 fits either.
#    Between conditions within a group, t-tests; paired, since the same boys did all conditions (the
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/hammer-2015; cat author-report.md claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md verifier-2-report.md
```

```
# Hammer et al. (2015) on OpenNeuro ds002424: author run

Steps 1 to 6 are done. All 55 claims were tested and none is blocked: **19 reproduced, 9 partially reproduced, 27 not reproduced**. The final clean run passed, `check` gives 0 errors, and the handover is in `executed/hammer-2015/handover/`. Nothing was committed or pushed.

ADHD and control (NC) boys do differ in symptoms, accuracy, hit-rate, rescaled frontal activity and breadth of the task network. The paper's central Group by Feedback interactions are not significant here, in behaviour or in brain activity.

## 1. Outcomes

`*` rests on an assumption (28 claims). `+` is seed sensitive (4 claims).

| Claims | Reproduced | Partial | Not reproduced |
|---|---|---|---|
| Participants (Table 1) | table1-no-head-movement-difference\*, head-displacement-below-voxel | table1-adhd-symptoms, table1-iq-lower-in-adhd\*, table1-age-matched | |
| Fixation, A-prime | fixation-near-ceiling, aprime-reward-main-effect\*, aprime-group-main-effect, fig2a-adhd-single-factor-no-gain, fig2a-large-reward-feedback-near-significant\* | fig2a-nc-above-adhd-three-conditions\* | table2-aprime-means\*, aprime-three-way-interaction, aprime-group-by-feedback, fig2a-adhd-best-with-large-reward-feedback, fig2a-nc-best-with-large-reward-no-feedback\* |
| Hit-rate | hit-rate-group-main-effect, fig2b-nc-no-condition-differences, hit-rate-nc-above-chance\* | fig2b-group-differences-except-large-reward-feedback\*, fig2b-adhd-highest-with-large-reward-feedback | table2-hit-rate-means\*, hit-rate-three-way-interaction\*, hit-rate-group-by-feedback, hit-rate-adhd-above-chance-only-large-reward-feedback |
| Correlations, reaction time | table3-iq-does-not-predict-accuracy\*, reaction-time-no-differences\* | | table3-symptoms-predict-accuracy\* |
| Task network | fig3ab-nc-broader-task-response | table4-activated-network-nc\* (5 of 9), table4-deactivated-network-nc\* (5 of 9) | fig3b-adhd-greater-posterior-deactivation |
| Frontal regions | fig3c-mf
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/hammer-2015/verifier-1-report.md
```

```
Exit code 1
cat: transcripts/hammer-2015/verifier-1-report.md: No such file or directory
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/hammer-2015-01.yaml'))
for f in d['findings']: print('-',f['kind'],f['about'],f['severity'],'|',f['statement'],'\n')
print([k for k in d])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/hammer-2015-01.yaml'
```

**Agent calls Bash**

```bash
python - <<'E' | cut -c1-2500 | head -c 28000
import yaml
d=yaml.safe_load(open('attempts/hammer-2015-01.yaml'))
for k,v in d.items():
    if k not in('outcomes','findings','inputs','provenance','datasets'): print('##',k,yaml.safe_dump(v,width=2000,allow_unicode=True,sort_keys=False))
import collections
c=collections.Counter()
for o in d['outcomes']:
    c[o['outcome']]+=1; c['assumed']+=bool(o.get('assumed')); c['seed']+=bool(o.get('seed_sensitive'))
print(c,len(d['outcomes']))
E
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attempts/hammer-2015-01.yaml'
```

**Agent calls Bash**

```bash
grep -n 'ds002424' -B3 -A30 targets/dandisets.json | cut -c1-1500 | head -80; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/hammer-2015.yaml'))
for c in d['claims'][14:]: print(c['id'],'|',c['statement'],'|',c['source'],'|',c.get('statistics','') and [s.get('p') for s in c['statistics']])
E
```

```
Exit code 1
grep: targets/dandisets.json: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'claims/hammer-2015.yaml'
```

**Agent**

The directory change carried over, so I'm going back to the repository root and rerunning those reads.

**Agent calls Bash**

```bash
cd  && cat transcripts/hammer-2015/verifier-1-report.md
```

```
# Verification report, round 1: Hammer et al. (2015) on ds002424 v1.2.0

I judged on the notebook's main analysis: the strict sample (19 ADHD, 20 NC), reading (a) of each open detail, and corrected p-values. Where another reading changes the outcome, I say so. The claims file has 55 claims. My outcomes are 19 reproduced, 9 partially reproduced, 27 not reproduced and 0 blocked.

## A. Outcomes

Cell numbers are 0-based indices. "px4" is the Bonferroni-corrected p.

| Claim | Outcome | Reason |
|---|---|---|
| table1-adhd-symptoms | partially_reproduced | Both tests hold (p ≤ 1e-13). The ADHD K-SADS mean is 15.42, outside 14.4 ± 0.49 (cell 21). |
| table1-iq-lower-in-adhd | partially_reproduced | p = 0.032 with ADHD lower. The ADHD mean is 108.4, outside 103.0 ± 3.7 (cell 23). |
| table1-age-matched | partially_reproduced | p = 0.37. The NC mean is 10.63, outside 10.9 ± 0.22 (cell 25). |
| table1-no-head-movement-difference | reproduced | 0 of 12 tests are significant under (a) and (b) (cell 27). In the wide sample, reading (b) gives one. |
| head-displacement-below-voxel | reproduced | Group means are at most 0.43, 0.52 and 1.58 mm (cell 29). Reading (b) fails: 12 of 156 scans reach a voxel's size. |
| fixation-near-ceiling | reproduced | 0.959 and 0.990 over all trials; 0.903 and 0.981 on colour changes (cell 32). |
| table2-aprime-means | not_reproduced | 2 of 8 means are within tolerance (cell 34). The matched `table1` set reaches 4 of 8, but it is not an O1 reading. |
| aprime-three-way-interaction | not_reproduced | p = 0.36; no sample or O2 reading falls below 0.10 (cell 37). |
| aprime-group-by-feedback | not_reproduced | F = 0.00, p = 0.999; the lowest p in any variant is 0.43 (cell 39). |
| aprime-reward-main-effect | reproduced | p = 0.023, large reward higher (cell 41). It depends on the sample: wide gives 0.073, `table1` 0.076. |
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/hammer-2015-01.yaml'))
print(list(d))
c=collections.Counter()
for o in d['outcomes']:
    c[o['outcome']]+=1; c['assumed']+=bool(o.get('assumed')); c['seed']+=bool(o.get('seed_sensitive'))
print(c,len(d['outcomes']))
for f in d['findings']: print('-',f['kind'],f['about'],f.get('severity'),'|',f['statement'],'\n')
for k,v in d.items():
    if k not in('outcomes','findings','inputs','provenance','datasets'): print('##',k,yaml.safe_dump(v,width=2000,allow_unicode=True,sort_keys=False)[:5000])
E
```

```
Exit code 1
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
Counter({'assumed': 33, 'not_reproduced': 26, 'reproduced': 19, 'seed': 11, 'partially_reproduced': 10}) 55
- selection_undocumented data major | Nothing in the dataset marks which subjects are the 34 boys (17 ADHD, 17 NC) of this paper, one of the two papers dataset_description.json lists. 23 ADHD and 22 NC boys meet its basic criteria. No set of 17 from them equals Table 1 in age, K-SADS-PL score, parent report and performance-IQ, and thousands lie within one standard error of its means. The K-SADS-PL score alone prevents a match in ADHD, as even the 17 lowest scores average 14.5 and the paper prints 14.4. Several results depend on which boys are taken. 

- other data major | phenotype/ses-T1/ksads-pl.tsv, the table of K-SADS-PL symptoms and clinician summaries that decides the groups, cannot be fetched from the address the archive lists for snapshot 1.2.0, which answers HTTP 500. The same git object is in the dataset's GitHub mirror, with a matching hash. 

Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
KeyError: 'about'
```

**Agent calls Bash**

```bash
grep -n -i 'ds002424' -B3 -A30 targets/dandisets.json | cut -c1-1500 | head -80; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/hammer-2015.yaml'))
for c in d['claims'][14:]: print(c['id'],'|',c['statement'],'|',c['source'],'|',[s.get('p') for s in c.get('statistics',[])][:4])
E
git status --short
```

```
fig2a-nc-above-adhd-three-conditions | Mean A-prime is significantly higher in NC than in ADHD in both small-reward conditions and in the large-reward no-feedback condition. | Results, Behavioral results, paragraph 1; Figure 2A | []
fig2a-large-reward-feedback-near-significant | In the large-reward with feedback condition the group difference in A-prime is only close to significant. | Results, Behavioral results, paragraph 1; Figure 2A | [0.087]
table2-hit-rate-means | Mean hit-rate in the conditions LR-noFB, LR-FB, SR-noFB and SR-FB is .47, .63, .50 and .52 in ADHD and .81, .73, .74 and .74 in NC. | Table 2; Figure 2B | []
hit-rate-three-way-interaction | Hit-rate shows a Group by Reward by Feedback interaction. | Results, Behavioral results, paragraph 2 | [0.05]
hit-rate-group-by-feedback | Hit-rate shows a Group by Feedback interaction. | Results, Behavioral results, paragraph 2 | [0.01]
hit-rate-group-main-effect | Hit-rate is higher in the NC group than in the ADHD group. | Results, Behavioral results, paragraph 2 | [0.0001]
fig2b-group-differences-except-large-reward-feedback | Hit-rate differs significantly between the groups in every condition except large-reward with feedback. | Results, Behavioral results, paragraph 2; Figure 2B | []
fig2b-adhd-highest-with-large-reward-feedback | In ADHD, mean hit-rate is higher in the large-reward with feedback condition than in the three other conditions. | Results, Behavioral results, paragraph 2; Figure 2B | []
fig2b-nc-no-condition-differences | In NC, hit-rate does not differ significantly between conditions. | Results, Behavioral results, paragraph 2; Figure 2B | []
hit-rate-nc-above-chance | In NC, hit-rate is above the chance level of 0.5 in all four conditions. | Results, Behavioral results, paragraph 2 | [0.001]
hit-rate-adhd-above-chance-only-large-reward-feedback | In ADHD, hit-rate is above the chance level of 0.5 only in the large-reward with feedback condition. | Results, Behavioral results, paragraph 2 | 
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,json
d=yaml.safe_load(open('attempts/hammer-2015-01.yaml'))
for f in d['findings'][2:]: print('-',{k:v for k,v in f.items() if k not in('notebook','output')},'\n')
import collections
for v in d['verifications']:
    print({k:(x if not isinstance(x,(list,dict)) else type(x).__name__+str(len(x))) for k,x in v.items()})
    print(str(v)[:600])
E
ls targets; grep -rli 'ds002424' targets papers/match questions 2>/dev/null; grep -c catalystneuro targets/dandisets.json; grep -il openneuro targets/*
```

```
- {'kind': 'format_error', 'severity': 'minor', 'statement': 'phenotype/ses-T1/ksads-pl.tsv is not valid UTF-8. One byte (0xa0, position 6034) is a Latin-1 non-breaking space, so a strict UTF-8 reader fails on the file.'} 

- {'kind': 'other', 'about': 'data', 'severity': 'minor', 'statement': 'Every scan analysed holds 139 volumes, where the paper reports 145 images per scan. The bold sidecar says that six volumes were discarded, which accounts for the difference. Event onsets fit the images best when counted from the first volume kept, not from the first one discarded.'} 

- {'kind': 'other', 'about': 'data', 'severity': 'minor', 'statement': 'Each scan holds a 1-back block of 47 scored trials beside the 2-back block of 46 and two fixation blocks, and the order of the task blocks varies between scans. The sidecar describes it. The paper describes only the 2-back task between two fixation tasks, so anyone who models the scan from the paper alone leaves a third of it unexplained.'} 

- {'kind': 'metadata_error', 'severity': 'minor', 'statement': 'The events sidecar describes position BL as the bottom right corner and BR as the bottom left corner, the reverse of what the codes abbreviate.'} 

- {'kind': 'methods_unavailable', 'statement': 'Question for the authors. Which subjects of ds002424 are the 17 boys with ADHD and 17 controls of this paper? A list of participant identifiers would settle it. This attempt took every boy who meets the stated criteria.'} 

- {'kind': 'methods_unavailable', 'statement': 'Question for the authors. The scans hold a 1-back block that the paper does not mention. Was it modelled in the first-level analysis, and how? This attempt gave its correct trials a condition of their own.'} 

- {'kind': 'methods_unavailable', 'statement': 'Question for the authors. How were the group contrasts of Figure 5 computed, as a two-sample t-test per condition or as contrasts in one Group by Reward by Feedback model? With two-sample tests this attempt find
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat $(git log --diff-filter=A --name-only --format= -- summaries | grep -v README | sed -n 3,6p); grep -l 'openneuro\|OpenNeuro' docs/pilot-notes/*.md | head -5; grep -l 'converted by CatalystNeuro' docs/pilot-notes/*.md | wc -l; sed -n 1,400p docs/agents/recorder.md | head -120
```

```
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program and its tuning are not available. Individual tuning gained more over average parameters than reported, and the paper leaves those averages undefined. Tumor regions were rebuilt, as the authors' lists are not deposited.
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than in the cytosol. Of the paper's experiments the dataset holds only one supplementary set, 45 recordings with a low dose of isoproterenol. Its findings, including the smaller lipid raft responses after cholesterol depletion, could not be tested either, because the treated cells are not labelled. Two of the paper's example traces do match recordings in the dataset, so these are the authors' own data.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignm
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Nineteen claims reproduced on the dataset, ten partially and 26 not reproduced; none is blocked. Thirty-three outcomes rest on an assumption, on which boys to take, on settings the paper leaves open or on both, and 11 are marked seed sensitive, as the image registration samples at random. Both verification rounds agreed with all 55 outcomes. After the first, one outcome changed, `fig5-group-differences-other-conditions` from not to partially reproduced, when a boy left out for movement was put back; the second round agreed with it and nothing was proposed after it, so there was no third round. It pins version 1.2.0. The paper, Hammer, Tennekoon, Cooke, Gayda, Stein and Booth, "Feedback associated with expectation for larger-reward improves visuospatial working memory performances in children with ADHD" (Developmental Cognitive Neuroscience, 2015, doi:10.1016/j.dcn.2015.06.002), scans 17 boys with ADHD and 17 controls during a spatial 2-back task with large or small reward, with or without feedback, and reports that boys with ADHD do best, and have the highest activity in a frontal executive network, when large reward comes with feedback. The claims were written from the full text without the figure images, so p-values printed only in figures are not recorded, and the paper links no code. Every claim could be tested, but not on the paper's own 34 boys, which the dataset does not mark, and with Python code after SPM8's algorithms and ANTs for registration, as SPM8 was not run. The main sample is every boy who meets the criteria the paper states (20 ADHD and 20 controls), with a wider sample (23 and 22) and the boys closest to Table 1 as variants. The group differences hold: controls are more accurate (A-prime higher by 0.143, p = 0.0039), have a higher hit-rate (p = 0.0028) and higher rescaled network activity (p = 0.0009), and activate and deactivate more regions (15 clusters against 4), in every variant. The Group by Feedback interactions behind the paper's conclusion do not: p = 0.860 for A-prime, 0.371 for hit-rate, 0.222 and 0.211 in the left and right middle frontal gyrus and 0.394 for the rescaled activity, which passes in one of 21 variants. In ADHD, large reward with feedback gives the highest mean A-prime (0.748, against 0.82 in the paper) and hit-rate (0.537), but neither differs significantly from any other condition. The three-way interaction in hit-rate depends on the sample: p = 0.133 in the main one, 0.020 in the wide one and 0.023 in the boys closest to Table 1, and 68 to 69% of sets of 17 that fit Table 1 show it. Two reproduced outcomes are weaker than the label suggests: the Reward effect on A-prime (p = 0.047) appears in only 3.5 to 4.0% of such sets, and `fig3c-mfg-group-difference-without-feedback` holds under two of five registration seeds. Five of the nine activated and five of the nine deactivated clusters of Table 4 are found. Of the whole-brain group differences only one appears, with small reward and no feedback (p[FWE] = 0.023), and it is lost without the boy put back and under two of the four extra seeds; the left temporal cluster passes only in some variants, among them one factorial model for all conditions (p[FWE] = 0.0002). Round 1 found that the main sample is narrower than the claims file's reading, that two boys had been dropped for movement without support in the paper, that the modelling of a 1-back block was not stated as an assumption and that imaging outcomes had to be shown with their variants; in reply the movement exclusion was dropped, every claim was judged under every variant, and all 40 boys were run under four more registration seeds. Round 2 found that no 17 of the main sample's 20 boys with ADHD fit Table 1, which the README and the record did not say, that the share of fitting sets was quoted only where it favoured the paper, and that a few sentences had no output behind them; these were corrected and no outcome changed. The author asked a reader no questions. The first full run failed at the 60-minute limit, because the workers competed for the CPUs, and `antspyx` ignored the seed passed to it, so all earlier runs were repeated once this was fixed. Under two of the extra seeds two boys' brains each were misplaced, and none under the main seed. The author's final run took 26 minutes; in the last revision the seeds notebook took 58 minutes, close to the limit.""",
"""Nothing in the dataset marks which subjects are the 34 boys of this paper, one of the two papers its description file lists (major). 23 ADHD and 22 control boys meet its basic criteria, no set of 17 from them equals Table 1 in age, K-SADS-PL score, parent report and performance-IQ, and thousands lie within one standard error of its means; the K-SADS-PL score alone prevents a match in ADHD, as even the 17 lowest scores average 14.5 and the paper prints 14.4. Several results depend on which boys are taken. The table of K-SADS-PL symptoms and clinician summaries that decides the groups, `phenotype/ses-T1/ksads-pl.tsv`, cannot be fetched from the address the archive lists for version 1.2.0, which answers HTTP 500 (major); it was read from the dataset's GitHub mirror, where the git hash matches, and the verifier held that minor was also defensible. The other findings on the data are minor. The same table is not valid UTF-8, as one byte (0xa0, position 6034) is a Latin-1 non-breaking space. Every scan analysed holds 139 volumes where the paper reports 145; the sidecar says that six were discarded, and event onsets fit the images best when counted from the first volume kept. Each scan holds a 1-back block of 47 scored trials beside the 2-back block of 46 and two fixation blocks, which the sidecar describes and the paper does not mention. The events sidecar describes position BL as the bottom right corner and BR as the bottom left. In the paper, three group effects are printed with p < 0.0001 where their F values give about 0.0002, and the passage on outliers names the medial frontal gyrus, which is not one of the four regions of the network score; the outlier rule as written replaces values in 13 boys here, where the paper reports one. Four questions are put to the paper's authors: which subjects are the 34 boys; whether and how the 1-back block was modelled; whether the contrasts of Figure 5 were a two-sample t-test per condition or one factorial model; and which settings were used for missing responses, correction of tests between conditions, event duration, fixation trials, movement regressors, the group map of Table 4, the grey matter mask and outliers.""",
"""The author's points on the protocol: "reproduced if any reading matches" conflicts with the rule that readings which disagree make the outcome an assumption, and the second was used for method choices and the first only where a criterion says so; it does not say whether a variant sample counts as a reading, and `assumed` was set when any sample or reading changes the outcome; five seeds of the full pipeline, at over 20 minutes each, do not fit the time limit; it does not cover setting `seed_sensitive` without five full runs, which was first done from an earlier run with an uncontrolled seed; seeds are set per claim, but one preprocessing run serves every imaging claim, and the seed of the first was used; the claims file names no main reading for the correction of tests in `fig4a-adhd-highest-with-large-reward-feedback`, and the corrected test was settled on after the numbers had been seen, where the uncorrected one would have made the claim partial; nothing covers a listed file that the archive fails to serve, and the mirror's copy was accepted only because its hash matches; it is unclear whether something a sidecar explains counts as a finding, and two such were recorded as minor; and it covers a claim that depends on a blocked one but not one whose region was not found, where a region grown around the printed peak or a cluster below threshold was used and stated."""]
w=lambda t:textwrap.fill(t,79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/hammer-2015-01.md','w').write("# hammer-2015, Hammer et al. 2015\n\n"+"\n\n".join(map(w,P))+"\n")
s="""The paper's central finding, that feedback combined with a large expected reward improves working memory and frontal network activity in boys with ADHD, did not reproduce in this data. Accuracy and hit-rate in ADHD were highest in that condition, but not significantly, and feedback did not affect the two groups differently. The most likely reason is that the dataset does not mark which 34 boys the paper studied; the three-way interaction in hit-rate does appear with other choices of boys. The broader group differences held up: boys with ADHD were less accurate, had lower frontal network activity and engaged fewer brain regions than controls. Most whole-brain differences in single conditions did not reproduce, and some depend on analysis settings the paper leaves open."""
open('summaries/hammer-2015-01.md','w').write(s+"\n")
a=open('docs/pilot-notes/hammer-2015-01.md').read()
print(len(a.split()),len(s.split()),[x for x in('—','–','rather','**') if x in a+s])
E
python $TMPDIR/n.py; tail -c 50 summaries/abramson-2023-01.md | od -c | tail -2; python - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if 'ds002424' in [v for v in o.values() if isinstance(v,str)]: print({k:str(v)[:150] for k,v in o.items()})
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/openneuro.json')))
E
git status --short docs summaries; cat docs/pilot-notes/hammer-2015-01.md
```

```
1367 123 []
0000060   .  \n
0000062
{'id': 'ds002424', 'name': 'Working Memory and Reward in Children with and without Attention Deficit Hyperactivity Disorder (ADHD)', 'url': 'https://openneuro.org/datasets/ds002424/versions/1.2.0', 'doi': '10.18112/openneuro.ds002424.v1.2.0', 'published_version': '1.2.0', 'git_commit': '712a3616436ada1bf23ac47affe05e666fdf8961', 'versions': '5', 'latest': 'True', 'published': '2021-08-09', 'license': 'CC0', 'bids_version': '1.2.0', 'modalities': "['mri']", 'subjects': '79', 'sessions': "['T1']", 'tasks': "['VisuoSpatial Working Memory, Large Reward, Delayed Feedback', 'VisuoSpatial Working Memory, Large Reward, Immediate Feedback', 'VisuoSpatial Working", 'asset_count': '1239', 'size_gb': '43.4363', 'snapshot_size_gb': '43.4363', 'data_standards': "['BIDS', 'NIfTI']", 'validation': "{'errors': 42, 'warnings': 22274, 'codes': ['GZIP_HEADER_FILENAME', 'GZIP_HEADER_MTIME', 'JSON_KEY_RECOMMENDED', 'JSON_SCHEMA_VALIDATION_ERROR', 'NOT_", 'events': '546', 'derivatives': '[]', 'layout': "{'CHANGES': {'files': 1, 'size': 291}, 'README': {'files': 1, 'size': 506}, 'T1w.nii.gz': {'files': 79, 'size': 626213035}, 'adhd-events-to-tsv.py': {", 'files': "[{'path': 'CHANGES', 'size': 291, 'id': 'f4c5837f44ba0c6de21ade8914b1f5ea6530aab3', 'git_sha1': 'f4c5837f44ba0c6de21ade8914b1f5ea6530aab3'}, {'path': ", 'readme': 'True', 'species': "['Human']", 'approaches': '[]', 'keywords': '[]', 'papers': "[{'doi': '10.1016/j.dcn.2015.06.002', 'title': 'Feedback associated with expectation for larger-reward improves visuospatial working memory performanc", 'catalystneuro': '[]'}
?? docs/pilot-notes/hammer-2015-01.md
?? summaries/hammer-2015-01.md
# hammer-2015, Hammer et al. 2015

Nineteen claims reproduced on the dataset, ten partially and 26 not reproduced;
none is blocked. Thirty-three outcomes rest on an assumption, on which boys to
take, on settings the paper leaves open or on both, and 11 are marked seed
sensitive, as the image registration samples at
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os,re
p=os.environ['TMPDIR']+'/n.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("but neither differs significantly from any other condition.","but neither differs significantly from any other condition, and the rescaled activity is no higher there than with small reward and feedback (0.501 against 0.504).")
i=t.index('s="""'); j=t.index('"""',i+5)
t=t[:i]+'''s="""The paper's central finding, that feedback combined with a large expected reward improves working memory and raises frontal network activity in boys with ADHD, did not reproduce in this data. Their accuracy and hit-rate were highest in that condition, but not significantly. The most likely reason is that the dataset does not mark which 34 boys the paper studied: the interaction of group, reward and feedback in hit-rate appears with other choices of boys, though the group by feedback interactions do not. The broader group differences held up: boys with ADHD were less accurate, had lower frontal network activity and engaged fewer brain regions than controls. Most whole-brain differences in single conditions did not reproduce.'''+t[j:]
open(p,'w').write(t)
E
python $TMPDIR/n.py; cat summaries/hammer-2015-01.md; sed -n 34,46p docs/pilot-notes/hammer-2015-01.md; git status --short docs summaries; git diff --stat
```

```
1384 115 []
The paper's central finding, that feedback combined with a large expected reward improves working memory and raises frontal network activity in boys with ADHD, did not reproduce in this data. Their accuracy and hit-rate were highest in that condition, but not significantly. The most likely reason is that the dataset does not mark which 34 boys the paper studied: the interaction of group, reward and feedback in hit-rate appears with other choices of boys, though the group by feedback interactions do not. The broader group differences held up: boys with ADHD were less accurate, had lower frontal network activity and engaged fewer brain regions than controls. Most whole-brain differences in single conditions did not reproduce.
higher there than with small reward and feedback (0.501 against 0.504). The
three-way interaction in hit-rate depends on the sample: p = 0.133 in the main
one, 0.020 in the wide one and 0.023 in the boys closest to Table 1, and 68 to
69% of sets of 17 that fit Table 1 show it. Two reproduced outcomes are weaker
than the label suggests: the Reward effect on A-prime (p = 0.047) appears in
only 3.5 to 4.0% of such sets, and
`fig3c-mfg-group-difference-without-feedback` holds under two of five
registration seeds. Five of the nine activated and five of the nine deactivated
clusters of Table 4 are found. Of the whole-brain group differences only one
appears, with small reward and no feedback (p[FWE] = 0.023), and it is lost
without the boy put back and under two of the four extra seeds; the left
temporal cluster passes only in some variants, among them one factorial model
for all conditions (p[FWE] = 0.0002). Round 1 found that the main sample is
?? docs/pilot-notes/hammer-2015-01.md
?? summaries/hammer-2015-01.md
```

**Agent**

# hammer-2015, Hammer et al. 2015

Nineteen claims reproduced on the dataset, ten partially and 26 not reproduced; none is blocked. Thirty-three outcomes rest on an assumption, on which boys to take, on settings the paper leaves open or on both, and 11 are marked seed sensitive, as the image registration samples at random. Both verification rounds agreed with all 55 outcomes. After the first, one outcome changed, `fig5-group-differences-other-conditions` from not to partially reproduced, when a boy left out for movement was put back; the second round agreed with it and nothing was proposed after it, so there was no third round. It pins version 1.2.0. The paper, Hammer, Tennekoon, Cooke, Gayda, Stein and Booth, "Feedback associated with expectation for larger-reward improves visuospatial working memory performances in children with ADHD" (Developmental Cognitive Neuroscience, 2015, doi:10.1016/j.dcn.2015.06.002), scans 17 boys with ADHD and 17 controls during a spatial 2-back task with large or small reward, with or without feedback, and reports that boys with ADHD do best, and have the highest activity in a frontal executive network, when large reward comes with feedback. The claims were written from the full text without the figure images, so p-values printed only in figures are not recorded, and the paper links no code. Every claim could be tested, but not on the paper's own 34 boys, which the dataset does not mark, and with Python code after SPM8's algorithms and ANTs for registration, as SPM8 was not run. The main sample is every boy who meets the criteria the paper states (20 ADHD and 20 controls), with a wider sample (23 and 22) and the boys closest to Table 1 as variants. The group differences hold: controls are more accurate (A-prime higher by 0.143, p = 0.0039), have a higher hit-rate (p = 0.0028) and higher rescaled network activity (p = 0.0009), and activate and deactivate more regions (15 clusters against 4), in every variant. The Group by Feedback interactions behind the paper's conclusion do not: p = 0.860 for A-prime, 0.371 for hit-rate, 0.222 and 0.211 in the left and right middle frontal gyrus and 0.394 for the rescaled activity, which passes in one of 21 variants. In ADHD, large reward with feedback gives the highest mean A-prime (0.748, against 0.82 in the paper) and hit-rate (0.537), but neither differs significantly from any other condition, and the rescaled activity is no higher there than with small reward and feedback (0.501 against 0.504). The three-way interaction in hit-rate depends on the sample: p = 0.133 in the main one, 0.020 in the wide one and 0.023 in the boys closest to Table 1, and 68 to 69% of sets of 17 that fit Table 1 show it. Two reproduced outcomes are weaker than the label suggests: the Reward effect on A-prime (p = 0.047) appears in only 3.5 to 4.0% of such sets, and `fig3c-mfg-group-difference-without-feedback` holds under two of five registration seeds. Five of the nine activated and five of the nine deactivated clusters of Table 4 are found. Of the whole-brain group differences only one appears, with small reward and no feedback (p[FWE] = 0.023), and it is lost without the boy put back and under two of the four extra seeds; the left temporal cluster passes only in some variants, among them one factorial model for all conditions (p[FWE] = 0.0002). Round 1 found that the main sample is narrower than the claims file's reading, that two boys had been dropped for movement without support in the paper, that the modelling of a 1-back block was not stated as an assumption and that imaging outcomes had to be shown with their variants; in reply the movement exclusion was dropped, every claim was judged under every variant, and all 40 boys were run under four more registration seeds. Round 2 found that no 17 of the main sample's 20 boys with ADHD fit Table 1, which the README and the record did not say, that the share of fitting sets was quoted only where it favoured the paper, and that a few sentences had no output behind them; these were corrected and no outcome changed. The author asked a reader no questions. The first full run failed at the 60-minute limit, because the workers competed for the CPUs, and `antspyx` ignored the seed passed to it, so all earlier runs were repeated once this was fixed. Under two of the extra seeds two boys' brains each were misplaced, and none under the main seed. The author's final run took 26 minutes; in the last revision the seeds notebook took 58 minutes, close to the limit.

Nothing in the dataset marks which subjects are the 34 boys of this paper, one of the two papers its description file lists (major). 23 ADHD and 22 control boys meet its basic criteria, no set of 17 from them equals Table 1 in age, K-SADS-PL score, parent report and performance-IQ, and thousands lie within one standard error of its means; the K-SADS-PL score alone prevents a match in ADHD, as even the 17 lowest scores average 14.5 and the paper prints 14.4. Several results depend on which boys are taken. The table of K-SADS-PL symptoms and clinician summaries that decides the groups, `phenotype/ses-T1/ksads-pl.tsv`, cannot be fetched from the address the archive lists for version 1.2.0, which answers HTTP 500 (major); it was read from the dataset's GitHub mirror, where the git hash matches, and the verifier held that minor was also defensible. The other findings on the data are minor. The same table is not valid UTF-8, as one byte (0xa0, position 6034) is a Latin-1 non-breaking space. Every scan analysed holds 139 volumes where the paper reports 145; the sidecar says that six were discarded, and event onsets fit the images best when counted from the first volume kept. Each scan holds a 1-back block of 47 scored trials beside the 2-back block of 46 and two fixation blocks, which the sidecar describes and the paper does not mention. The events sidecar describes position BL as the bottom right corner and BR as the bottom left. In the paper, three group effects are printed with p < 0.0001 where their F values give about 0.0002, and the passage on outliers names the medial frontal gyrus, which is not one of the four regions of the network score; the outlier rule as written replaces values in 13 boys here, where the paper reports one. Four questions are put to the paper's authors: which subjects are the 34 boys; whether and how the 1-back block was modelled; whether the contrasts of Figure 5 were a two-sample t-test per condition or one factorial model; and which settings were used for missing responses, correction of tests between conditions, event duration, fixation trials, movement regressors, the group map of Table 4, the grey matter mask and outliers.

The author's points on the protocol: "reproduced if any reading matches" conflicts with the rule that readings which disagree make the outcome an assumption, and the second was used for method choices and the first only where a criterion says so; it does not say whether a variant sample counts as a reading, and `assumed` was set when any sample or reading changes the outcome; five seeds of the full pipeline, at over 20 minutes each, do not fit the time limit; it does not cover setting `seed_sensitive` without five full runs, which was first done from an earlier run with an uncontrolled seed; seeds are set per claim, but one preprocessing run serves every imaging claim, and the seed of the first was used; the claims file names no main reading for the correction of tests in `fig4a-adhd-highest-with-large-reward-feedback`, and the corrected test was settled on after the numbers had been seen, where the uncorrected one would have made the claim partial; nothing covers a listed file that the archive fails to serve, and the mirror's copy was accepted only because its hash matches; it is unclear whether something a sidecar explains counts as a finding, and two such were recorded as minor; and it covers a claim that depends on a blocked one but not one whose region was not found, where a region grown around the printed peak or a cluster below threshold was used and stated.

---

The paper's central finding, that feedback combined with a large expected reward improves working memory and raises frontal network activity in boys with ADHD, did not reproduce in this data. Their accuracy and hit-rate were highest in that condition, but not significantly. The most likely reason is that the dataset does not mark which 34 boys the paper studied: the interaction of group, reward and feedback in hit-rate appears with other choices of boys, though the group by feedback interactions do not. The broader group differences held up: boys with ADHD were less accurate, had lower frontal network activity and engaged fewer brain regions than controls. Most whole-brain differences in single conditions did not reproduce.

## End of run

21 turns, 2 minutes, $1.40 at API prices, result: success.
