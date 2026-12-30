# robinson-2025 · author-revise-2 · run 52664610626

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/robinson-2025/verifier-2-report.md; ls -la entries/robinson-2025 entries/robinson-2025/* transcripts/robinson-2025 paper questions; git diff | head -50
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bdsoz2jt0.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (36.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bub6m05hw.txt

Preview (first 2KB):
Wed Dec 30 02:57:15 UTC 2026
# Verifier report, round 2: robinson-2025-01

Cell numbers are zero-based indices in the current notebook. The claims file and the record both hold 49 claims, in the same order. The record gives 45 reproduced, 2 partially reproduced, 2 not reproduced, 15 `assumed` and 16 `seed_sensitive`. The README and the Summary (cell 179) match those counts, and their tables are identical.

## 1. Outcomes and assumptions

**I agree with all 49 outcomes.** For the 41 I agreed with in round 1, the printed outcomes still support them. The 8 I disputed are acceptable now that the adopted reading is stated:

| Claim | Recorded | Agree | Assumption |
|---|---|---|---|
| `fig5b-highest-correlations-contra-earlier` | reproduced | yes | Top 1%. Stated and reasonable: it is the Figure S11 definition, and the legend uses the plural. |
| `fig5c-contra-times-earlier` | reproduced | yes | Odd/even halves. Both readings hold at draw 0 (cell 88). |
| `fig5d-single-delay-asymmetry` | not reproduced | yes, given the rule | Same halves. No delay has BF>10 in any draw (cell 92). |
| `figs10-objects-only-asymmetry` | not reproduced | yes, given the rule | Same halves (cell 98). |
| `fig8b-ipsi-concept-more-reliable` | reproduced | yes, very weak | Same halves. Holds in 3 of 5 draws at BF>3 and 4 of 5 at BF>10 (cell 143). |
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/robinson-2025/verifier-2-report.md"
}
```

```
1	# Verifier report, round 2: robinson-2025-01
2	
3	Cell numbers are zero-based indices in the current notebook. The claims file and the record both hold 49 claims, in the same order. The record gives 45 reproduced, 2 partially reproduced, 2 not reproduced, 15 `assumed` and 16 `seed_sensitive`. The README and the Summary (cell 179) match those counts, and their tables are identical.
4	
5	## 1. Outcomes and assumptions
6	
7	**I agree with all 49 outcomes.** For the 41 I agreed with in round 1, the printed outcomes still support them. The 8 I disputed are acceptable now that the adopted reading is stated:
8	
9	| Claim | Recorded | Agree | Assumption |
10	|---|---|---|---|
11	| `fig5b-highest-correlations-contra-earlier` | reproduced | yes | Top 1%. Stated and reasonable: it is the Figure S11 definition, and the legend uses the plural. |
12	| `fig5c-contra-times-earlier` | reproduced | yes | Odd/even halves. Both readings hold at draw 0 (cell 88). |
13	| `fig5d-single-delay-asymmetry` | not reproduced | yes, given the rule | Same halves. No delay has BF>10 in any draw (cell 92). |
14	| `figs10-objects-only-asymmetry` | not reproduced | yes, given the rule | Same halves (cell 98). |
15	| `fig8b-ipsi-concept-more-reliable` | reproduced | yes, very weak | Same halves. Holds in 3 of 5 draws at BF>3 and 4 of 5 at BF>10 (cell 143). |
16	| `figs13-image-task-right-advantage` | reproduced | yes | Contralateral stimuli. Reasonable, but its support is misdescribed (section 2, item 5). |
17	| `fig8c-concept-unique-contra-only` | reproduced | yes, weak | Group mean RDM. With labels permuted there are 6 points, the first at 42 ms, before the 78 ms contralateral onset. With cells permuted there are 63 (cell 157). |
18	| `fig8c-common-share-larger-ipsi` | reproduced | yes | Group mean RDM. 0.308 against 0.172, and the order holds in all draws (cell 163). |
19	
20	**The halves rule.** It is reasonable. The Methods say "odd or even sequences (i.e., using sixfold cross-validation...)", 
[... 86 more lines not kept]
```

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

**Agent calls Bash**

```bash
ls -la entries/robinson-2025 entries/robinson-2025/* transcripts/robinson-2025 paper questions; git diff | head -50; wc entries/robinson-2025/*
```

```
-rw-r--r-- 1 runner runner  12731 Dec 30 02:40 entries/robinson-2025/README.md
-rw-r--r-- 1 runner runner    853 Dec 30 02:40 entries/robinson-2025/entry.yaml
-rw-r--r-- 1 runner runner  38028 Dec 30 02:40 entries/robinson-2025/hemifield.py
-rw-r--r-- 1 runner runner 149845 Dec 30 02:40 entries/robinson-2025/reproduce_robinson_2025.ipynb
-rw-r--r-- 1 runner runner     41 Dec 30 02:40 entries/robinson-2025/requirements.in
-rw-r--r-- 1 runner runner  62385 Dec 30 02:40 entries/robinson-2025/requirements.lock.txt

entries/robinson-2025:
total 308
drwxr-xr-x   2 runner runner   4096 Dec 30 02:40 .
drwxr-xr-x 716 runner runner  24576 Dec 30 02:40 ..
-rw-r--r--   1 runner runner  12731 Dec 30 02:40 README.md
-rw-r--r--   1 runner runner    853 Dec 30 02:40 entry.yaml
-rw-r--r--   1 runner runner  38028 Dec 30 02:40 hemifield.py
-rw-r--r--   1 runner runner 149845 Dec 30 02:40 reproduce_robinson_2025.ipynb
-rw-r--r--   1 runner runner     41 Dec 30 02:40 requirements.in
-rw-r--r--   1 runner runner  62385 Dec 30 02:40 requirements.lock.txt

paper:
total 5556
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/robinson-2025/README.md entries/robinson-2025/entry.yaml; ls -la executed/robinson-2025 executed/robinson-2025/*; cat transcripts/robinson-2025/author-revise-1-report.md; cat attempts/robinson-2025-01.yaml | wc
```

```
# Robinson et al. (2025) from OpenNeuro ds005087

Tests the findings of [Robinson et al. (2025)](https://doi.org/10.1126/sciadv.adq0889) on [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, EEG of 20 adults who saw objects and words in the left and right visual fields.

45 of 49 claims are reproduced, 2 partially reproduced and 2 not reproduced.

| Claim | Outcome | |
|---|---|---|
| With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli. (`fig2a-single-left-hemisphere`) | Reproduced | Rests on an assumption |
| With single peripheral stimuli, decoding over the right hemisphere is higher and starts earlier for contralateral (LVF) than for ipsilateral (RVF) stimuli. (`fig2b-single-right-hemisphere`) | Reproduced | Changes with the random draw |
| With single peripheral stimuli, decoding of each hemifield's stimuli peaks earlier in the contralateral than in the ipsilateral hemisphere. (`table1-single-peak-times`) | Reproduced | Changes with the random draw |
| Each hemisphere also holds information about ipsilateral stimuli, decoded above chance both when a stimulus is shown alone and when two are shown at once. (`fig2-fig3-ipsilateral-above-chance`) | Reproduced |  |
| With single peripheral stimuli, contralateral stimuli are decoded better over the right hemisphere than over the left. (`fig2c-single-right-stronger-contra`) | Reproduced |  |
| With single peripheral stimuli, ipsilateral stimuli are decoded better over the right hemisphere than over the left. (`fig2c-single-right-stronger-ipsi`) | Reproduced | Rests on an assumption, changes with the random draw |
| The right hemisphere advantage is not driven by faces, as nonface objects analyzed alone are also decoded better over the right hemisphere. (`figs6-nonface-objects-right-stronger`) | Reproduced |  |
| For faces alone and for wo
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
f=glob.glob('executed/robinson-2025/*.ipynb'); print(f)
nb=json.load(open(f[0])); src=json.load(open('entries/robinson-2025/reproduce_robinson_2025.ipynb'))
print(len(nb['cells']),len(src['cells']), nb['metadata'])
import os
out=open(os.environ['TMPDIR']+'/dump.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n##### {i} {c['cell_type']} {c.get('metadata',{}).get('tags')} \n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        out.write('--- out\n'+t+'\n')
print([i for i in range(len(nb['cells'])) if i<len(src['cells']) and ''.join(nb['cells'][i]['source'])!=''.join(src['cells'][i]['source'])])
E
wc $TMPDIR/dump.txt; echo $TMPDIR
```

```
['executed/robinson-2025/reproduce_robinson_2025.ipynb']
180 180 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
[]
  3228  54350 334919 /tmp/claude-1001/dump.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/robinson-2025-01.yaml'))
print({k:(v if not isinstance(v,list) else len(v)) for k,v in r.items()})
for i,f in enumerate(r['findings'],1): print(i,f)
v=r['verifications'][-1]; print({k:v[k] for k in v if k!='claims'}); print(v.get('claims',[])[:4] )
E
head -60 attempts/robinson-2025-01.yaml; grep -n "^[a-z]" attempts/robinson-2025-01.yaml
```

```
{'schema_version': 3, 'id': 'robinson-2025-01', 'datasets': 1, 'paper': 'doi:10.1126/sciadv.adq0889', 'date': datetime.date(2026, 12, 29), 'entry': 'robinson-2025', 'provenance': {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-20'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/52547302260'}}, 'inputs': 1, 'outcomes': 49, 'findings': 11, 'verifications': 1}
1 {'kind': 'metadata_error', 'about': 'data', 'severity': 'minor', 'statement': "In the events.tsv files of all 20 participants istarget is blank on every trial with a target (203 to 224 trials each), where the sidecar says it holds C, L or R for the target's side. The events.csv files beside them, which .bidsignore hides from BIDS tools, have the values. A user of the TSV files can tell that a target was shown and not where.", 'notebook': 'reproduce_robinson_2025.ipynb', 'output': 'finding-istarget-lost'}
2 {'kind': 'metadata_error', 'about': 'data', 'severity': 'minor', 'statement': 'The duration column of all events.tsv files is 100, in milliseconds, where BIDS defines it in seconds. The stimuli lasted 0.1 s (stimdur) and followed each other every 0.2 s.', 'notebook': 'reproduce_robinson_2025.ipynb', 'output': 'finding-duration-unit'}
3 {'kind': 'metadata_insufficient', 'about': 'data', 'severity': 'minor', 'statement': 'The names of 12 of the 24 word codes end in _it, for italic, and the paper reports that the italics were not applied, so codes 24 and 25, 26 and 27 and so on are the same stimulus. Neither the README nor the events sidecar says so. The sidecar also describes condition only as "1, 2 or 3", which the conditionlabel values explain, and does not say that in the single peripheral condition each sequencenumber covers two sequences with the sides mirrored.', 'notebook': 'reproduce_robinson_2025.ipynb', 'output': 'finding-italic-codes'}
4 {'kin
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/robinson-2025/result.json executed/robinson-2025/.clean-run.json; nproc; D=$TMPDIR/dump.txt
show(){ python3 - "$@" <<'E'
import json,sys
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
for a in sys.argv[1:]:
    i=int(a);c=nb[i]
    print(f"##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])); print('--- out\n'+t)
E
}
show 0 1 2 3 4 10 11
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bo3bm5num.txt

Preview (first 2KB):
{
 "entry": "robinson-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_robinson_2025.ipynb",
   "ok": true,
   "seconds": 4164,
   "error": null
  }
 ]
}
{
 "entry": "robinson-2025",
 "hash": "72cf6c42a61aa27f14a4771beff8ded646bbac8487fd7f3d285f5f441b263093",
 "finished": 1798596778,
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
for i,c in enumerate(nb):
    if c['cell_type']=='markdown' and i>4: print(f"##### {i}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (58.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bp401j1ty.txt

Preview (first 2KB):
##### 6
## Findings about the files

Each cell shows one problem and can be run after the first two code cells.
##### 10
## Shared measures

Onsets, peaks and their jackknife intervals for the eight combinations of condition, hemifield and hemisphere, under the five draws of word trials and the variants.
##### 14
## Decoding, single peripheral condition (Figure 2, Table 1)
##### 15
### `fig2a-single-left-hemisphere`

Claim. With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli.

> In the left hemisphere, right visual field (RVF) stimuli showed higher decoding and earlier onset (peak = 53.39%, onset = 79 ms) than left visual field (LVF) stimuli (peak = 51.68%, onset = 96 ms)
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results; tail -n +20 $P/bo3bm5num.txt | cut -c1-900 | head -c 29000
```

```
"ok": true,
   "seconds": 4164,
   "sha256": "8361810d903d22cc6dc2abeebf489cc999eea3bb36ef2ee27de76d1a32a3d860"
  }
 ]
}
4
##### 0 markdown None
# Reproducing Robinson et al. (2025) from OpenNeuro ds005087

Paper. Robinson AK, Grootswagers T, Shatek SM, Behrmann M, Carlson TA (2025). Dynamics of visual object coding within and across the hemispheres: Objects in the periphery. Science Advances 11, eadq0889. [doi:10.1126/sciadv.adq0889](https://doi.org/10.1126/sciadv.adq0889). The claims were written from the version of record (PMC11691691) and its supplement.

Dataset. [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, [doi:10.18112/openneuro.ds005087.v1.0.1](https://doi.org/10.18112/openneuro.ds005087.v1.0.1). The paper cites the dataset without a version. Snapshot 1.0.1 (2025-01-23) is the most recent one, and its change log gives only updated publication details over 1.0.0. The next cell prints the checksum of each file read.

What is used. The raw recordings are 63 channels against Cz at 1000 Hz. The dataset also holds the authors' continuous data after interpolation, average reference and filtering (`derivatives/eeglab`), and the matrices of their current source density transform (`derivatives/CSD_montage.mat`). The authors' script starts from these files when they exist, and so does this notebook; it compares each with its raw recording, and the current source density epochs with the authors' own (`derivatives/cosmomvpa`). The triplet judgments of Figures 7 and 8 are not in the dataset and come from the paper's repository, [amandakrobinson/hemifield-eeg](https://github.com/amandakrobinson/hemifield-eeg) at commit `bf4b5d6`. Its derived EEG results were not opened.

Random draws. The decodings are costly and shared by many claims, so most claims do not have a draw of their own. Each family of draws takes the seed of one claim, and the data check prints the seeds.

| Draw | Seed of | Used by |
|---|---|---|
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results; head -c 29500 $P/bp401j1ty.txt
```

```
##### 6
## Findings about the files

Each cell shows one problem and can be run after the first two code cells.
##### 10
## Shared measures

Onsets, peaks and their jackknife intervals for the eight combinations of condition, hemifield and hemisphere, under the five draws of word trials and the variants.
##### 14
## Decoding, single peripheral condition (Figure 2, Table 1)
##### 15
### `fig2a-single-left-hemisphere`

Claim. With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli.

> In the left hemisphere, right visual field (RVF) stimuli showed higher decoding and earlier onset (peak = 53.39%, onset = 79 ms) than left visual field (LVF) stimuli (peak = 51.68%, onset = 96 ms)

Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2; Figure 2A; Table 1
##### 17
**Result: reproduced.** Contralateral (RVF) decoding peaks at 53.48% with onset 78 ms, ipsilateral (LVF) at 51.81% with onset 99 ms, all within the limits. Over the five draws the peaks are 53.48 to 53.72% and 51.67 to 51.81%, the onsets 74 to 81 and 90 to 103 ms, and the outcome is the same. The difference has BF > 10 in runs from 86, 123 and 257 ms; 17 of 20 participants have the higher contralateral peak. With the draw spread evenly over sequences the ipsilateral peak is 51.87%, 0.02 points above its limit; with all 96 repeats all four values are within limits.
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results; tail -c +29500 $P/bp401j1ty.txt
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bhp3cwrj3.txt

Preview (first 2KB):
 ms). The RVF part is weak.
##### 114
## Behavioral similarity (Figure 7, Table S1)

These claims use the triplet data in the paper's GitHub repository, not the dataset.
##### 116
### `fig7-image-model-correlations`

Claim. A model separating images from words correlates with dissimilarity judgments in the image task (0.81) and, less, in the concept task (0.28).

> The image model correlated with behavioral judgments in the image task ( r = 0.81, P < 0.001) and the concept task ( r = 0.28, P < 0.001)

Results, Behavioral relevance of neural representations, paragraph 2; Table S1
##### 118
**Result: reproduced.** Spearman correlations with the image model are 0.811 for the image task and 0.279 for the concept task, with p = 4.1e-148 and 1.1e-12.
##### 119
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results; tail -c +3000 $P/bhp3cwrj3.txt | head -c 28000
```

```
Results, Behavioral relevance of neural representations, paragraph 3; Figure 8B
##### 132
**Result: reproduced.** Contralateral correlations are positive and sustained for both tasks, with longest runs of BF > 10 of 331 ms (image) and 239 ms (concept) from 88 ms, and peaks of 0.112 at 131 ms and 0.057 at 136 ms. All 20 participants have positive mean correlations at 100 to 300 ms for both tasks. All draws, both readings of the halves and the RDMs of the 12-fold decoding agree.
##### 133
### `fig8b-ipsi-reflects-behavior`

Claim. Neural dissimilarities in the ipsilateral hemisphere also correlate reliably with behavior on both tasks, more weakly than in the contralateral hemisphere, above all for the image task.

> Behavior from the image and concept tasks was reliably reflected in the neural signal in both hemispheres, although with less fidelity in the ipsilateral hemisphere particularly for the image task

Figure 8 legend, B
##### 135
**Result: reproduced.** Ipsilateral correlations are sustained for the image task (36 ms from 256 ms) and the concept task (longest run 35 ms), with peaks of 0.044 and 0.029, below the contralateral 0.112 and 0.057; the fall is larger for the image task (0.068 against 0.028). All five draws agree. With the code's halves the concept task has no sustained run (longest 6 ms) and passes the pointwise rule only, a partial result by the sustained rule.
##### 136
### `fig8b-contra-image-above-concept`

Claim. In the contralateral hemisphere the neural-behavior correlation is higher for the image task than for the concept task.

> the neural-behavior correlation was higher for the image task than the concept task

[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/robinson-2025; grep -nE "12371|12374|39442|39441|\b7611\b|\b7612\b" author-revise-1.md author.md verifier-1.md verifier-2.md | cut -c1-260; grep -nE "^(.*)(2810|434\.|435\.)" author-revise-1.md | cut -c1-200 | head; lscpu | grep -E "Model name|Flags" | cut -c1-200; date -u
```

```
author.md:2596:a 0 single: 12371 reliable positive pairs, share in 100 to 300 ms 9.4%, elsewhere 1.11%; dual: 6076 reliable positive pairs, share in 100 to 300 ms 4.5%, elsewhere 0.55%
author.md:2618:a 0 reliable pairs in 0 to 500 ms: single 7611, dual 2267 of 251001; largest mean correlation 0.0447 and 0.0363
author.md:2620:a 2 reliable pairs in 0 to 500 ms: single 39442, dual 739 of 251001; largest mean correlation 0.0468 and 0.0321
author.md:2972:c("fig5b-shared-representations",R,"""For single stimuli 12371 pairs of times have a positive mean correlation with BF > 3. Their share is 9.4% where both times are in 100 to 300 ms and 1.11% elsewhere. With the code's halves it is 6.0 and 0.56%
author.md:2974:c("fig5b-single-more-reliable-than-dual",R,"""In 0 to 500 ms, 7611 pairs are reliable for single and 2267 for dual stimuli; with the code's halves 3681 and 3068. Over the five draws the counts are 7611 to 39442 against 86 to 2267, and with the c
verifier-1.md:398:| fig5b-single-more-reliable-than-dual | reproduced | Cell 61: 7611 against 2267 pairs. Nine of 10 half-by-draw combinations agree. |
verifier-2.md:726:| 80 | 12371 | 12374 (cell 79) |
verifier-2.md:727:| 83 | 7611, 3681, 39442, 7921 | 7612, 3679, 39441, 7922 (cell 82) |
329:    contralateral stimuli (2810 against 435).
Model name:                              AMD EPYC 9V45 96-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc 
Wed Dec 30 02:57:50 UTC 2026
```

**Agent calls Bash**

```bash
show(){ python3 - "$@" <<'E'
import json,sys
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
for a in sys.argv[1:]:
    i=int(a);c=nb[i]
    print(f"##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])); print('--- out\n'+t)
E
}
show 9 16 19 44 56 70 79 82 85 | cut -c1-600 | head -c 29000
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/robinson-2025/reproduce_robinson_2025.ipynb'
```

**Agent calls Bash**

```bash
show(){ python3 - "$@" <<'E'
import json,sys
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
for a in sys.argv[1:]:
    i=int(a);c=nb[i]
    print(f"##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])); print('--- out\n'+t)
E
}
show 88 92 95 98 101 134 140 143 | cut -c1-500 | head -c 29500
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/robinson-2025/reproduce_robinson_2025.ipynb'
```

**Agent calls Bash**

```bash
show(){ python3 - "$@" <<'E'
import json,sys
nb=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
for a in sys.argv[1:]:
    i=int(a);c=nb[i]
    print(f"##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])); print('--- out\n'+t)
E
}
show 149 151 154 157 160 163 176 | cut -c1-600 | head -c 29800
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/robinson-2025/reproduce_robinson_2025.ipynb'
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))['cells']
for a in sys.argv[2:]:
    i=int(a);c=nb[i]
    print(f"##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])); print('--- out\n'+t)
E
N=executed/robinson-2025/reproduce_robinson_2025.ipynb
python3 $TMPDIR/show.py $N 7 8 9 16 19 44 56 70 79 82 85 | cut -c1-500 | head -c 29500
```

```
##### 7 code ['finding-istarget-lost']
e, c = H.read_events(files, 1), H.read_events(files, 1, "csv")
print("tsv istarget:", e.istarget.value_counts(dropna=False).to_dict())
print("csv istarget:", c.istarget.value_counts(dropna=False).to_dict())
lost = [(s, int(EV[s].istarget.isna().sum()), int((H.read_events(files, s, "csv").istarget.astype(str) != "0").sum())) for s in H.SUBJECTS]
print("participant, blank in tsv, targets in csv:", lost)
--- out
tsv istarget: {0.0: 9009, nan: 207}
csv istarget: {'0': 9009, 'R': 81, 'C': 70, 'L': 56}

--- out
participant, blank in tsv, targets in csv: [(1, 207, 207), (2, 220, 220), (3, 221, 221), (4, 203, 203), (5, 211, 211), (6, 213, 213), (7, 224, 224), (8, 213, 213), (9, 223, 223), (10, 211, 211), (11, 221, 221), (12, 216, 216), (13, 218, 218), (14, 221, 221), (15, 211, 211), (16, 210, 210), (17, 214, 214), (18, 209, 209), (19, 219, 219), (20, 217, 217)]

##### 8 code ['finding-duration-unit']
e = H.read_events(files, 1)
print("duration column:", e.duration.unique(), " stimdur column (s): median", e.stimdur.median().round(4))
print("gap between onsets (s):", e.onset.diff().median().round(4))
print({s: EV[s].duration.unique().tolist() for s in H.SUBJECTS})
--- out
duration column: [100]  stimdur column (s): median 0.1
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/robinson-2025/reproduce_robinson_2025.ipynb
cd  python3 $TMPDIR/show.py $N 88 92 98 101 134 140 143 149 | cut -c1-500 | head -c 29500
```

```
##### 88 code ['claim:fig5c-contra-times-earlier']
def times(r, d):
    a, b = [], []
    for c in range(2):
        i, j = np.nonzero(RSA[r, d]["rel", c][np.ix_(I0, I0)])
        hist = [np.histogram(x, np.arange(0, 506, 5))[0] for x in (i, j)]; pk = [5 * int(x.argmax()) for x in hist]
        a.append(np.median(i) < np.median(j)); b.append(pk[0] < pk[1])
        print(r, d, ["single", "dual"][c], f"{len(i)} pairs; median contra {np.median(i):.0f}, ipsi {np.median(j):.0f} ms; histogram peak bin contra {pk[0]}, ipsi {pk[1]} ms")
    g = lambda x: "reproduced" if all(x) else "partial" if x[0] else "not"
    return g(a), g(b)
OUT["5c"] = both_readings(times)
print("variant, all 96 repeats of each word:"); _ = [times(r, "all 96") for r in H.READINGS]
--- out
a 0 single 7612 pairs; median contra 159, ipsi 224 ms; histogram peak bin contra 130, ipsi 225 ms
a 0 dual 2267 pairs; median contra 141, ipsi 243 ms; histogram peak bin contra 125, ipsi 245 ms
a 1 single 19475 pairs; median contra 197, ipsi 228 ms; histogram peak bin contra 125, ipsi 215 ms
a 1 dual 614 pairs; median contra 137, ipsi 167 ms; histogram peak bin contra 135, ipsi 245 ms
a 2 single 39441 pairs; median contra 197, ipsi 242 ms; histogram peak bin contra 175, ipsi 245 ms
a 2 dual 739 pairs; median contra 148, ipsi 259 ms; histogram peak bin contra 140, ipsi 280 ms
a 3 single 9578 pairs; median contra 180, ipsi 226 ms; histogram peak bin contra 305, ipsi 215 ms
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/robinson-2025/reproduce_robinson_2025.ipynb
cd  python3 $TMPDIR/show.py $N 152 157 160 163 176 178 | cut -c1-500 | head -c 29500; grep -n "20 distinct\|cpu_count\|n_jobs\|Pool\|float32\|def lda\|einsum" entries/robinson-2025/hemifield.py
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bnpy03p2o.txt

Preview (first 2KB):
##### 152 code None
def rdm(P, d=0, src="full"):
    """pairs x time x participants, mean over the two contralateral (or ipsilateral) combinations"""
    if src == "full":
        x = [D["full"][:, d, 0, v, h] / D["full_n"][:, d, 0, v, h][..., None] for v, h in P]
    else:
        x = [(D["half_a"][:, d, 0, v, h] / D["half_n_a"][:, d, 0, v, h][..., None]).mean(1) for v, h in P]
    return np.mean(x, 0).transpose(1, 2, 0)
COM = {}
for d in range(H.DRAWS):
    rng = np.random.default_rng(H.claim_seed("fig8c-image-unique-both", 1000 * d))
    for sd, P in (("contra", CON), ("ipsi", IPS)):
        Y = rdm(P, d)
        for unit in ("group", "participant"):
            for perm in ("labels", "cells"):
                COM[d, sd, unit, perm] = H.commonality(Y.mean(2) if unit == "group" else Y, BEH["image"], BEH["concept"], perm, 1000, rng)
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results; tail -c +2900 $P/bnpy03p2o.txt
```

```
labels: contra 188 significant points (longest run 78, first 90 ms, largest 0.0109); ipsi 62 (longest 15, first 143 ms, largest 0.0058)
draw 0 participant RDM, cells: contra 216 significant points (longest run 187, first 90 ms, largest 0.0109); ipsi 63 (longest 12, first 143 ms, largest 0.0058)
draw 1 group RDM, labels: contra 61 significant points (longest run 16, first 111 ms, largest 0.0413); ipsi 0 (longest 0, first None ms, largest 0.0133)
draw 1 group RDM, cells: contra 95 significant points (longest run 21, first 110 ms, largest 0.0413); ipsi 0 (longest 0, first None ms, largest 0.0133)
draw 1 participant RDM, labels: contra 159 significant points (longest run 51, first 113 ms, largest 0.0113); ipsi 23 (longest 5, first 118 ms, largest 0.0055)
draw 1 participant RDM, cells: contra 218 significant points (longest run 192, first 110 ms, largest 0.0113); ipsi 31 (longest 8, first 104 ms, largest 0.0055)
draw 2 group RDM, labels: contra 69 significant points (longest run 26, first 98 ms, largest 0.0400); ipsi 0 (longest 0, first None ms, largest 0.0124)
draw 2 group RDM, cells: contra 111 significant points (longest run 28, first 98 ms, largest 0.0400); ipsi 0 (longest 0, first None ms, largest 0.0124)
draw 2 participant RDM, labels: contra 208 significant points (longest run 88, first 119 ms, largest 0.0115); ipsi 39 (longest 9, first 108 ms, largest 0.0056)
draw 2 participant RDM, cells: contra 249 significant points (longest run 193, first 99 ms, largest 0.0115); ipsi 46 (longest 10, first 104 ms, largest 0.0056)
draw 3 group RDM, labels: contra 84 significant points (longest run 26, first 108 ms, largest 0.0506); ipsi 1 (longest 1, first 499 ms, largest 0.0220)
draw 3 group RDM, cells: contra 154 significant points (longest run 42, first 91 ms, largest 0.0506); ipsi 1 (longest 1, first 500 ms, largest 0.0220)
draw 3 participant RDM, labels: contra 255 significant points (longest run 89, first 111 ms, largest 0.0121); ipsi 58 (longest 12, first 121 ms, largest
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
N=executed/robinson-2025/reproduce_robinson_2025.ipynb
python3 $TMPDIR/show.py $N 140 143 149 178| cut -c1-420 | head -c 20000; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/robinson-2025.yaml'))
for x in c['claims']:
    if x['id'] in('fig5b-single-more-reliable-than-dual','fig5b-highest-correlations-contra-earlier','fig5c-contra-times-earlier','fig8c-common-variance-both','fig8c-concept-unique-contra-only','fig2c-single-right-stronger-ipsi','fig8b-ipsi-concept-more-reliable','fig8c-common-share-larger-ipsi'): print(x['id'],'\n',x.get('criterion'),'\n')
E
```

```
##### 140 code ['claim:fig8b-ipsi-tasks-similar']
def f8s(r, d):
    x = side(NB[r, d], IPS); y = x[:, 0] - x[:, 1]; e, f = H.effect(y), H.effect(y, sign=-1)
    show(e, f"halves {r} draw {d} ipsi image above concept"); show(f, "   concept above image")
    return "not" if any(n >= 10 for _, n in H.runs((e["bf"] > 10) & POST)) else "reproduced"
OUT["8bs"] = both_readings(f8s)
x = side(NBF, IPS); show(H.effect(x[:, 0] - x[:, 1]), "12-fold RDMs"); show(code_bf(IPS), "variant, the code's Bayes factor")
--- out
halves a draw 0 ipsi image above concept: BF>10 at 4 and BF>3 at 9 of 799 points in the stated direction, first BF>3 at 278 ms, runs of 10 or more with BF>10 [], longest 3; BF<1/3 at 703; largest mean difference 0.0206 at 283 ms, largest BF 29.1
   concept above image: BF>10 at 0 and BF>3 at 2 of 799 points in the stated direction, first BF>3 at 49 ms, runs of 10 or more with BF>10 [], longest 0; BF<1/3 at 703; largest mean difference -0.0106 at 57 ms, largest BF 7.95
halves a draw 1 ipsi image above concept: BF>10 at 19 and BF>3 at 48 of 799 points in the stated direction, first BF>3 at 199 ms, runs of 10 or more with BF>10 [], longest 7; BF<1/3 at 602; largest mean difference 0.0252 at 270 ms, largest BF 154
   concept above image: BF>10 at 0 and BF>3 at 0 of 799 points in the stated direction, first BF>3 at None ms, runs of 10 or more with BF>10 [], longest 0; BF<1/3 at 602; largest mean difference -0.0076 at 539 ms, largest BF 0.348
halves a draw 2 ipsi image above concept: BF>10 at 1 and BF>3 at 7 of 799 points in the stated direction, first BF>3 at 267 ms, runs of 10 or more with BF>10 [], longest 1; BF<1/3 at 664; largest mean difference 0.0175 at 201 ms, largest BF 15.4
   concept above image: BF>10 at 7 and BF>3 at 16 of 799 points in the stated direction, first BF>3 at 8 ms, runs of 10 or more with BF>10 [], longest 3; BF<1/3 at 664; largest mean difference -0.0150 at 739 ms, largest BF 121
halves a draw 3 ipsi image above concept: BF>10 at 0 and BF>3 a
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,json
r=yaml.safe_load(open('attempts/robinson-2025-01.yaml'))
nb=json.load(open('entries/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
md={}
for i,c in enumerate(nb):
    s=''.join(c['source'])
    if s.startswith('**Result:'): md[i]=s
used=set()
for o in r['outcomes']:
    m=[i for i,s in md.items() if ' '.join(o['notes'].split()) in ' '.join(s.split())]
    print(o['claim'],o['outcome'],'A' if o.get('assumed') else '','S' if o.get('seed_sensitive') else '',m)
o={x['claim']:x for x in r['outcomes']}
for k in ('figs13-image-task-right-advantage','fig5b-single-more-reliable-than-dual','fig8c-common-variance-both','fig5b-highest-correlations-contra-earlier','fig5c-contra-times-earlier'): print(k,o[k]['deviations'],'\n')
E
sed -n 1055,1100p attempts/robinson-2025-01.yaml; ls tools/ | head -50; grep -n "seed_sensitive" -r tools/*.py docs/*.md schema* | head -20
```

```
fig2a-single-left-hemisphere reproduced A  [17]
fig2b-single-right-hemisphere reproduced  S [20]
table1-single-peak-times reproduced  S [23]
fig2-fig3-ipsilateral-above-chance reproduced   [26]
fig2c-single-right-stronger-contra reproduced   [29]
fig2c-single-right-stronger-ipsi reproduced A S [32]
figs6-nonface-objects-right-stronger reproduced   [35]
figs7s8-faces-words-right-numerically-stronger partially_reproduced  S [38]
fig3a-dual-left-hemisphere partially_reproduced  S [42]
fig3b-dual-right-hemisphere reproduced  S [45]
table1-dual-peak-times reproduced A S [48]
fig3c-dual-right-stronger-contra reproduced   [51]
fig3c-dual-right-not-stronger-ipsi reproduced   [54]
table1-onsets-contra-before-ipsi reproduced A S [57]
fig4-dual-weaker-contra reproduced   [62]
fig4-dual-weaker-ipsi reproduced   [65]
fig4-interference-after-150ms reproduced  S [68]
fig4-interference-more-robust-ipsi reproduced   [71]
figs9-interference-each-hemisphere reproduced   [74]
fig5b-shared-representations reproduced   [80]
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1)[:5000])
E
git log -3 --format='%h %ad %s' ; N=executed/robinson-2025/reproduce_robinson_2025.ipynb
python3 $TMPDIR/show.py $N 76 137 | cut -c1-400 | head -60; grep -n "github\|bf4b5d6\|def read_file\|def triplet\|def _get\|def list_files\|urlopen\|requests" entries/robinson-2025/hemifield.py; grep -n "rng\|round 1\|noise" entries/robinson-2025/hemifield.py | head -20; grep -n '"reviewed\|kind: \|^  findings' attempts/robinson-2025-01.yaml | head
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,135p entries/robinson-2025/hemifield.py; grep -rn "sequencenumber" entries/robinson-2025/reproduce_robinson_2025.ipynb | head; python3 tools/entry.py --help | head -30; grep -c "odd or even sequences (i.e., using" attempts/robinson-2025-01.yaml; python3 -c "import yaml,ruamel.yaml" ; grep -n "yaml.dump\|safe_dump\|width" transcripts/robinson-2025/author-revise-1.md | head
```

```
DATASET, TAG = "ds005087", "1.0.1"
SUBJECTS = list(range(1, 21))
TIMES = np.arange(-100, 800)
CONDS = {2: "single", 3: "dual"}
VFS = ("LVF", "RVF")
HEMIS = ("LH", "RH")
CLUSTERS = {
    "main": (["O1", "PO3", "PO7", "P3", "P5", "P7"], ["O2", "PO4", "PO8", "P4", "P6", "P8"]),
    "large": (["O1", "PO3", "PO7", "P3", "P5", "P7", "CP3", "CP5", "TP7", "TP9", "C3", "C5", "T7"],
              ["O2", "PO4", "PO8", "P4", "P6", "P8", "CP4", "CP6", "TP8", "TP10", "C4", "C6", "T8"]),
    "frontal": (["AF7", "F5", "F7", "FC5", "FT7", "FT9"], ["AF8", "F6", "F8", "FC6", "FT8", "FT10"]),
}
PAIRS = np.array([(a, b) for a in range(36) for b in range(a + 1, 36)])
# class index 0-3 fish, 4-7 bird, 8-11 face, 12-15 boat, 16-19 tree, 20-23 tool, 24-35 words (lower, upper)
FACE = np.arange(8, 12)
NONFACE = np.r_[0:8, 12:24]
WORDS = np.arange(24, 36)
CATEGORY = np.r_[np.repeat(np.arange(6), 4), np.repeat(np.arange(6), 2)]


[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
t=open('attempts/robinson-2025-01.yaml').read()
d=yaml.safe_load(t)
for w in (90,100,110):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
import difflib
s=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('\n'.join(list(difflib.unified_diff(t.splitlines(),s.splitlines(),lineterm='',n=0))[:20]))
E
mkdir -p $TMPDIR/gh; python3 - <<'E'
import urllib.request,json,os
C="bf4b5d6c71af2fc26306ce53baacc595896ba971"
t=json.load(urllib.request.urlopen(f"https://api.github.com/repos/amandakrobinson/hemifield-eeg/git/trees/{C}?recursive=1"))
for x in t['tree']:
    if x['path'].endswith(('.m','.R')): 
        print(x['path'],x['size'])
        b=urllib.request.urlopen(f"https://raw.githubusercontent.com/amandakrobinson/hemifield-eeg/{C}/"+urllib.request.quote(x['path'])).read()
        open(os.environ['TMPDIR']+'/gh/'+x['path'].replace('/','__'),'wb').write(b)
E
cd $TMPDIR/gh; grep -n "streams\|chunks = " *run_half_decoding.m; sed -n 180,200p *stats_neuralbehaviouralcorr.m; grep -n "nrow\|writematrix" *bayesfactor_R_wrapper.m; grep -n "periph_contra\|periph_ipsi" *make_neural_rdms.m; cd - >/dev/null
sed -n 580,612p entries/robinson-2025/hemifield.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
import urllib.request,json,re,sys
sys.path.insert(0,'entries/robinson-2025')
try:
    q='{ snapshot(datasetId: "ds005087", tag: "1.0.1") { files(recursive: true) { filename size annexed id urls } } }'
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
    f={x["filename"]:x for x in json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]}
    s=json.load(urllib.request.urlopen(f["task-rsvp_events.json"]["urls"][0])); print(json.dumps(s,indent=1)[:3000])
except Exception as e: print(repr(e))
E
date -u
```

```
90 False
100 True
110 False

code/bayesfactor_R_wrapper.m 4607
code/brewermap.m 21361
code/make_neural_rdms.m 2730
code/plot_Fig2and3_decoding_peripheral.m 7245
code/plot_Fig4_interference.m 5173
code/plot_Fig5_hemirsa_peripheral.m 7316
code/plot_Fig7_behaviour_peripheral.m 6231
code/plot_Fig8_neuralbehaviouralcorr.m 7227
code/plot_FigS1_ch_searchlight_peripheral.m 3963
code/plot_FigS2_decoding_perobject_peripheral.m 6833
code/plot_FigS3_neuralbehaviouralcorr_perhemi.m 3945
code/plot_FigS4_decoding_right_handers.m 3967
code/plot_withinVacross.m 5500
code/run_behavioural_analysis.m 2933
code/run_ch_searchlight_multiclass.m 3157
code/run_decoding.m 4831
[... 72 more lines not kept]
```

```
{
 "eventnumber": {
  "description": "the presentation number"
 },
 "condition": {
  "description": "1, 2 or 3"
 },
 "conditionlabel": {
  "description": "labels for condition"
 },
 "istarget": {
  "description": "C,L,R represent central, left or right target, 0 means no target"
 },
 "presentationnumber": {
  "description": "presentation number within the stream"
 },
 "sequencenumber": {
  "description": "the sequence number (0-11)"
 },
 "stimC": {
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "identical\|same numbers\|diff\b\|unchanged\|differ" transcripts/robinson-2025/author-revise-1.md | cut -c1-300 | tail -40; tail -c 6000 transcripts/robinson-2025/author-revise-1.md | cut -c1-1500; grep -n "Model name\|EPYC\|Xeon" transcripts/robinson-2025/*.md | head
```

```
872:figs9-interference-each-hemisphere The single minus dual difference in accuracy for each cluster and hemifield (four differences), each tested for a nonzero value as in Figure 4 (M1 to M3, header). Reproduced when all four are positive and reliable under the rules of M5, both of which are run; p
876:fig8b-contra-image-above-concept Correlations as in fig8b-contra-reflects-behavior. The image minus concept difference per participant and time point is tested for a nonzero value (M3, header). The linked code computes this difference for the plot but hands the undifferenced correlations of both
1128:cd  sed -n 60,76p $TMPDIR/supp.txt; sed -n 138,150p $TMPDIR/supp.txt; sed -n 193p paper/*.txt; sed -n '/^def _local_data/,/^def python_of/p;/^def strip_conclusions/,/^def main/p' tools/entry.py; grep -n -i "kurt\|h5py\|segment" entries/robinson-2025/reproduce_robinson_2025.ipynb | cut -c1-200; 
1211:    CSD_CHECK. Returns the channel labels' agreement, the lowest correlation and the largest difference over the SD."""
1242:    differs = (rr < 0.999).any(0)
1244:    bad = [names[i] for i in np.flatnonzero(differs)]
1247:                        max_diff_uV=float(np.median(dd[:, ~differs])), min_r=float(rr[:, ~differs].min()),
1260:            assert loaded[1] == montage, "channel order differs from the CSD montage"
1329:      "largest difference", f"{CHECK.csd_max_diff_sd.max():.4f} SD, at", H.CSD_CHECK)
1333:print("\\nDifference from Table 1 over the eight combinations: largest and mean absolute difference")
1352:When the two readings give one outcome, that is the outcome. When they differ, reading (a) decides, for every claim on split halves alike, as an assumption. The Methods (Representational similarity analyses) say "based on odd or even sequences (i.e., using sixfold cross-validation to decode sti
1368:r('c076','def both_readings(f, adopt="a"):\n    """Outcomes under reading a and b of the split halves, for the five draws."""','def both_readings(f):\n    """Outcomes 
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,yaml,re
NB='entries/robinson-2025/reproduce_robinson_2025.ipynb'; REC='attempts/robinson-2025-01.yaml'; RD='entries/robinson-2025/README.md'
raw=open(NB).read(); nb=json.loads(raw)
assert json.dumps(nb,indent=1,ensure_ascii=False)+'\n'==raw, 'nb roundtrip'
rec=yaml.safe_load(open(REC)); O={o['claim']:o for o in rec['outcomes']}; readme=open(RD).read()
src=lambda i:''.join(nb['cells'][i]['source'])
def put(i,s): nb['cells'][i]['source']=s.splitlines(True)
def cell(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def both(i,cl,*prs):
    """conclusion cell and the record's note together"""
    for a,b in prs:
        cell(i,a,b); n=O[cl]['notes']; assert n.count(a)==1,(cl,a); O[cl]['notes']=n.replace(a,b)
def rd(a,b):
    global readme; assert readme.count(a)==1,a; readme=readme.replace(a,b)

# section 2, conclusions
both(150,'figs13-image-task-right-advantage',("and the concept task never has BF > 10 in favor of the left. All draws and both readings of the halves agree.",
 "and the concept task has no sustained run in favor of the left. All draws and both readings of the halves agree. With the adopted halves no point has BF > 10 in favor of the left for the concept task; with the code's halves 2 to 12 points do in the five draws, never more than 3 in a row."))
both(164,'fig8c-common-share-larger-ipsi',("the reverse order, and over significant points 16.7 and 10.7%. The reverse order comes from noise. R2 is about",
 "the reverse order, and over significant points 16.7 and 10.7%. Over all points the order per participant depends on the draw. It is reversed in draws 0 and 4 (4.9 against 6.2%) and as claimed in draws 1 to 3 (10.3 against 7.2, 8.1 against 5.8 and 5.6 against 4.7%). Noise explains part of the reversal. R2 is about"))
both(57,'table1-onsets-contra-before-ipsi',("or ipsilateral onsets of 86 to 90 ms)","or ipsilateral onsets of 84 to 90 ms)"),
 ("because 90 ms is not after 90 ms.","because 90 ms is not after 90 ms. With the symmetric null interval it is partial as well, because one contralateral onset is 84 ms."))
both(20,'fig2b-single-right-hemisphere',("which gives a partial result. The difference has","which gives a partial result. With the symmetric null interval the ipsilateral onset is 105 ms, just past its limit, also a partial result. The difference has"))
both(45,'fig3b-dual-right-hemisphere',("(limit 93.5), gives a partial result.","(limit 93.5), gives a partial result, and so does the symmetric null interval, with the same onset."))
both(177,'figs14-right-handers-same',("All five draws agree.","All five draws agree on the peaks, which the criterion uses. In draws 1 and 4 the right hemisphere's ipsilateral onset with dual stimuli comes before its contralateral one (77 against 80 and 71 against 80 ms)."))
# counts that move by a few between processors
both(71,'fig4-interference-more-robust-ipsi',("(2810 against 435)","(about 2810 against 435)"))
both(80,'fig5b-shared-representations',("For single stimuli 12371 pairs","For single stimuli about 12,370 pairs"))
both(83,'fig5b-single-more-reliable-than-dual',("7611 pairs are reliable for single and 2267 for dual stimuli; with the code's halves 3681 and 3068. Over the five draws the counts are 7611 to 39442 against 86 to 2267, and with the code's halves 238 to 7921 against",
 "about 7610 pairs are reliable for single and 2270 for dual stimuli; with the code's halves about 3680 and 3070. Over the five draws the counts are about 7610 to 39,440 against 86 to 2270, and with the code's halves 238 to 7920 against"))
both(86,'fig5b-highest-correlations-contra-earlier',("70.3% (single) and 66.7% (dual)","70.3% (single) and about 67% (dual)"))
both(102,'figs11-asymmetry-each-hemifield',("the shares are 64.0 and 67.2%","the shares are about 64 and 67%"))
both(158,'fig8c-concept-unique-contra-only',("188 contralateral and 61 ipsilateral points","about 190 contralateral and 60 ipsilateral points"))
both(161,'fig8c-common-variance-both',("at 352 contralateral","at about 350 contralateral"))

# checks and code
cell(9,'print(EV[1].groupby("condition")','print("sequencenumber:", side["sequencenumber"], "| streamnumber:", side["streamnumber"])\nprint(EV[1].groupby("condition")')
s=src(9)+'''
x = EV[1][EV[1].condition == 2]
for q, g in list(x.groupby("sequencenumber"))[:2]:
    a, b = [y for _, y in g.groupby("streamnumber")]
    print(f"single peripheral, sequencenumber {q}: streams {a.streamnumber.iloc[0]} and {b.streamnumber.iloc[0]}, first left codes {a.stimL.head(6).tolist()} and right codes {b.stimR.head(6).tolist()}")'''
put(9,s)
put(76,src(76)+'''
print("\\nlines of the linked code quoted in this notebook, read from", H.REPO, "at", H.COMMIT[:7])
for name, spans in {"run_half_decoding.m": [(115, 122)], "stats_neuralbehaviouralcorr.m": [(190, 194)],
                    "bayesfactor_R_wrapper.m": [(73, 73), (79, 80)], "make_neural_rdms.m": [(82, 83)]}.items():
    text = H.fetch(f"https://raw.githubusercontent.com/{H.REPO}/{H.COMMIT}/code/{name}").decode().splitlines()
    for first, last in spans:
        for k in range(first, last + 1): print(f"{name} {k}: {text[k - 1].strip()}")''')
cell(75,"The rule was set after both sets of results had been seen, and it goes against the paper in Figures 5D and S10.",
 "The rule was set after both sets of results had been seen, and it works in both directions. It turns two claims against the paper (`fig5d-single-delay-asymmetry`, `figs10-objects-only-asymmetry`) and four in its favor (`fig5c-contra-times-earlier`, `fig8b-ipsi-reflects-behavior`, `fig8b-ipsi-tasks-similar`, `fig8b-ipsi-concept-more-reliable`), judged at draw 0.")
cell(0,"The summary lists the outcomes that change with it.","The summary lists the outcomes that change with it.\n\nNumerical precision. Repeated runs of this notebook on different processors gave counts of time points or pairs that differ by 1 to 3 where a value lies at a threshold (runs not shown here). The conclusions round such counts.")

# shared text of deviations and seed flags
n=m=h=0
for o in rec['outcomes']:
    for i,d in enumerate(o.get('deviations',[])):
        a="and the CSD epochs with the authors' own file (derivatives/cosmomvpa)."
        if a in d: d=d.replace(a,"and the CSD epochs with the authors' own file (derivatives/cosmomvpa) at four channels and two times."); n+=1
        a="The rule was applied to all claims alike after both sets of results had been seen."
        if a in d: d=d.replace(a,a+" It turns two claims against the paper and four in its favor."); h+=1
        o['deviations'][i]=d
print('deviations changed',n,h)
o=O['figs13-image-task-right-advantage']; assert o['deviations'][0].startswith('Assumption. The sentence')
o['deviations'][0]=('Assumption. The sentence does not say which stimuli it means. Contralateral stimuli are adopted. The support is modest. The Supplementary Text on Figure S13 reports the image task\'s larger correlation "for contralateral stimuli", but that passage compares the two tasks and not the two hemispheres, so it shows only which stimuli the authors\' account of the figure centers on. The reading with ipsilateral stimuli is shown.')
DROP=['fig5b-single-more-reliable-than-dual','fig5b-highest-correlations-contra-earlier','fig8c-common-variance-both']
for c in DROP: del O[c]['seed_sensitive']
S=[o['claim'] for o in rec['outcomes'] if o.get('seed_sensitive')]; print(len(S))
f=rec['findings'][5]; a="and the common share over all time points is not larger there unless the R2 expected from noise is subtracted."
assert a in f['statement']; f['statement']=f['statement'].replace(a,"and the common share over all time points is larger there in three of five random draws and smaller in the other two, one of them the draw that decides. With the R2 expected from noise subtracted it is larger in all but one of the ten combinations of draw and permutation.")

# summary and README tables
def table(t):
    for c in DROP:
        k=[l for l in t.split('\n') if f'(`{c}`)' in l]; assert len(k)==1,(c,len(k))
        new=k[0].replace(' | Rests on an assumption, changes with the random draw |',' | Rests on an assumption |').replace(' | Changes with the random draw |',' |  |'); assert new!=k[0]
        t=t.replace(k[0],new)
    return t
put(179,table(src(179))); readme=table(readme)
cell(179,"and 16 change with the random draw","and 13 change with the random draw")
cell(179,"Draw 0 decides, whatever the other four give.","An outcome is on this list when the five draws do not all give it under the choices that decide it. Where the criterion names two readings and the paper favors neither, a draw in which one of them fails counts as a change. Draw 0 decides, whatever the other four give.")
cell(179,"- `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier`, `fig5c-contra-times-earlier` and `fig8c-common-variance-both` are reproduced in all five by the adopted or first reading, and change in some draws under another.",
"""- `fig5c-contra-times-earlier` is reproduced in all five by the medians and in 3 of 5 by the histogram peaks.

Eight more outcomes are the same in all five draws, but a reading that was run and not adopted changes with the draw.

- With the code's halves: `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier`, `fig5d-single-delay-asymmetry`, `figs10-objects-only-asymmetry`, `fig8b-ipsi-reflects-behavior` and `fig8b-ipsi-tasks-similar`. For `fig5b-highest-correlations-contra-earlier` the single highest correlation changes too, with either halves.
- With the regression per participant: `fig8c-common-variance-both` and `fig8c-common-share-larger-ipsi`.""")
cell(179,"and the CSD epochs match the authors' own file.","and the CSD epochs match the authors' own file at the four channels and two times compared.")
cell(179,"a rule set after both results had been seen;","a rule set after both results had been seen, which turns two claims against the paper and four in its favor;")
rd("the authors' preprocessed files match the raw recordings on every channel that was not interpolated;","in the three stretches of 40 s compared, the authors' preprocessed files match the raw recordings on every channel that was not interpolated;")
rd("the current source density epochs match the authors' own;","the current source density epochs match the authors' own at the four channels and two times compared;")
rd("and 16 outcomes change with the draw.","and 13 outcomes change with the draw.")
rd("The Methods' halves decide, and the two claims not reproduced depend on that.","The Methods' halves decide, and the two claims not reproduced depend on that, as do four of the reproduced ones.")
rd("It takes about 45 minutes, most of it decoding, and streams about 24 GB.","Depending on the machine it takes about 45 to 70 minutes, most of it reading and decoding, and streams about 24 GB.")
open(NB,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n'); open(REC,'w').write(yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100)); open(RD,'w').write(readme)
E
python3 $TMPDIR/edit.py && git diff --stat -- entries attempts && python tools/entry.py check entries/robinson-2025 | tail -5; date -u
```

```
deviations changed 45 6
13
 attempts/robinson-2025-01.yaml                     | 254 +++++++++++++--------
 entries/robinson-2025/README.md                    |  12 +-
 .../robinson-2025/reproduce_robinson_2025.ipynb    |  66 ++++--
 3 files changed, 205 insertions(+), 127 deletions(-)
0 error(s)
Wed Dec 30 02:59:56 UTC 2026
```

**Agent calls Bash**

```bash
grep -rn "runtime_minutes" tools/*.py schemas docs .github | head; git diff entries/robinson-2025/reproduce_robinson_2025.ipynb | grep '^[-+]' | cut -c1-260 | head -70; df -h . | tail -1; free -g | head -2
```

```
schemas/entry.schema.json:31:          "runtime_minutes": {"description": "Roughly how long it takes to run.", "type": "integer", "minimum": 1}
docs/pilot-notes/peyrache-2015-03.md:120:criterion was followed; correcting `runtime_minutes` after a run forces a full
docs/pilot-notes/nishimoto-2011-01.md:106:run, so `runtime_minutes` was left at 45 though the run took 53; it is
docs/pilot-notes/haley-2018-01.md:95:speed, so `runtime_minutes` was left at 13.
docs/pilot-notes/bellet-2021-01.md:96:the true `runtime_minutes` forces another run, and the entry was run twice; and
docs/pilot-notes/costabile-2023-01.md:113:cell carries two; `runtime_minutes` must be written before the run and editing
docs/pilot-notes/millman-2020-02.md:100:drawn again; editing a conclusion or `runtime_minutes` after the run forces
docs/pilot-notes/temmar-2025-01.md:90:changing `runtime_minutes` in `entry.yaml` after the run invalidates its reuse
docs/pilot-notes/vered-2026-01.md:105:criterion itself makes the assumption, and it was set; and `runtime_minutes`
docs/pilot-notes/dimitriadis-2018-01.md:101:correcting `runtime_minutes` after a run invalidates that run; and `lock` keeps
--- a/entries/robinson-2025/reproduce_robinson_2025.ipynb
+++ b/entries/robinson-2025/reproduce_robinson_2025.ipynb
+    "Numerical precision. Repeated runs of this notebook on different processors gave counts of time points or pairs that differ by 1 to 3 where a value lies at a threshold (runs not shown here). The conclusions round such counts.\n",
+    "\n",
+    "print(\"sequencenumber:\", side[\"sequencenumber\"], \"| streamnumber:\", side[\"streamnumber\"])\n",
-    "print(\"mention of the italics in README:\", \"ital\" in H.read_file(files, \"README\").decode().lower(), \" in the events sidecar:\", \"ital\" in json.dumps(side).lower())"
+    "print(\"mention of the italics in README:\", \"ital\" in H.read_file(files, \"README\").decode().lower(), \" in the events sidecar:\", \"ital\" in json.dumps(side).lower())\n
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/runs of this notebook on different processors gave/runs of this notebook on different machines gave/' entries/robinson-2025/reproduce_robinson_2025.ipynb
sed -i 's/runtime_minutes: 46/runtime_minutes: 55/' entries/robinson-2025/entry.yaml
cp executed/robinson-2025/reproduce_robinson_2025.ipynb $TMPDIR/prev.ipynb
date -u; python tools/entry.py all entries/robinson-2025 2>&1 | tail -25; date -u
```

```
Wed Dec 30 03:00:13 UTC 2026
Installed kernelspec registry-robinson-2025 in executed/robinson-2025/.venv/share/jupyter/kernels/registry-robinson-2025
0 error(s)
pass  reproduce_robinson_2025.ipynb  (2002 s)
Wed Dec 30 03:33:52 UTC 2026
```

**Agent**

The clean run passed in 33 minutes here, against 69 for the previous copy. Now comparing every output line with the previous copy, and checking the text's numbers.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
a=json.load(open(os.environ['TMPDIR']+'/prev.ipynb'))['cells'];b=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
L=lambda c:[l for o in c.get('outputs',[]) if 'text' in o for l in ''.join(o['text']).split('\n') if l.strip()]
n=0
for i,(x,y) in enumerate(zip(a,b)):
    assert not any(o['output_type']=='error' for o in y.get('outputs',[]))
    X,Y=L(x),L(y); n+=len(Y); X2=set(X); d=[l for l in Y if l not in X2 and 'done,' not in l]
    Y2=set(Y); g=[l for l in X if l not in Y2 and 'done,' not in l]
    if d or g:
        print('##',i,y['metadata'].get('tags'),len(d))
        for l in d[:40]: print('  new',l[:330])
        for l in g[:12]: print('  old',l[:330])
print(n,len(a),len(b))
E
python3 $TMPDIR/show.py executed/robinson-2025/reproduce_robinson_2025.ipynb 149 | grep -A1 "halves b.*contra" | cut -c1-230
grep -n "def .*hash\|README\|entry.yaml" tools/entry.py | head -20
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c1bd7b4-ee42-49e6-b71e-74a49e90abef/tool-results/bs50vcn47.txt

Preview (first 2KB):
## 9 ['finding-italic-codes'] 3
  new sequencenumber: {'description': 'the sequence number (0-11)'} | streamnumber: {'description': 'unique stream number (0-47)'}
  new single peripheral, sequencenumber 0: streams 31 and 35, first left codes [-1, 0, -1, 20, 13, -1] and right codes [-1, 0, -1, 20, 13, -1]
  new single peripheral, sequencenumber 1: streams 18 and 40, first left codes [-1, 28, -1, 47, 6, -1] and right codes [-1, 28, -1, 47, 6, -1]
## 31 ['claim:fig2c-single-right-stronger-ipsi'] 1
  new RH RVF minus LH LVF, draw 1: BF>10 at 37 and BF>3 at 65 of 799 points in the stated direction, first BF>3 at 117 ms, runs of 10 or more with BF>10 [(194, 14), (235, 10)], longest 14; BF<1/3 at 645; largest mean difference 0.0148 at 240 ms, largest BF 82.5
  old RH RVF minus LH LVF, draw 1: BF>10 at 37 and BF>3 at 65 of 799 points in the stated direction, first BF>3 at 117 ms, runs of 10 or more with BF>10 [(194, 14), (235, 10)], longest 14; BF<1/3 at 645; largest mean difference 0.0148 at 240 ms, largest BF 82.6
## 53 ['claim:fig3c-dual-right-not-stronger-ipsi'] 1
  new RH RVF minus LH LVF, all 96 word repeats: BF>10 at 2 and BF>3 at 7 of 799 points in the stated direction, first BF>3 at 116 ms, runs of 10 or more with BF>10 [], longest 2; BF<1/3 at 742; largest mean difference 0.0075 at 220 ms, largest BF 12.9
  old RH RVF minus LH LVF, all 96 word repeats: BF>10 at 2 and BF>3 at 7 of 799 points in the stated direction, first BF>3 at 116 ms, runs of 10 or more with BF>10 [], longest 2; BF<1/3 at 742; largest mean difference 0.0075 at 220 ms, largest BF 12.8
## 61 ['claim:fig4-dual-weaker-contra'] 1
  new single minus dual, contra, draw 2: BF>10 at 77 and BF>3 at 123 of 799 points in the stated direction, first BF>3 at 129 ms, runs of 10 or
[... 2 more lines not kept]
```

**Agent**

The same analysis code on a third machine again shifts last digits, so machine dependence is confirmed. Next I'll check mechanically whether any number that moved is quoted in a conclusion.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re
a=json.load(open(os.environ['TMPDIR']+'/prev.ipynb'))['cells'];b=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
L=lambda c:[l for o in c.get('outputs',[]) if 'text' in o for l in ''.join(o['text']).split('\n') if l.strip() and 'done,' not in l]
num=lambda s:re.findall(r'-?\d+\.?\d*(?:e[+-]?\d+)?',s)
for i,(x,y) in enumerate(zip(a,b)):
    if i in(9,76) or y['cell_type']=='markdown': continue
    X,Y=L(x),L(y)
    if len(X)!=len(Y): print('LEN',i,len(X),len(Y)); continue
    ch=[]
    for p,q in zip(X,Y):
        if p!=q:
            P,Q=num(p),num(q)
            if len(P)!=len(Q): print('STRUCT',i,'\n ',p[:400],'\n ',q[:400]); continue
            ch+=[(u,v,q[:60]) for u,v in zip(P,Q) if u!=v]
    if ch:
        txt=' '.join(''.join(c['source']) for c in b[i+1:i+2] if c['cell_type']=='markdown')
        big=[c for c in ch]
        print(i,y['metadata'].get('tags'),len(ch),[(c) for c in big][:14])
        T=set(num(txt))
        def forms(u):
            f=float(u); return {u,u.lstrip('-')}|{str(int(f)) if f==int(f) else u}|{f'{abs(f):.{k}f}' for k in range(4)}|{f'{abs(f)*100:.{k}f}' for k in (1,2)}
        hit=[(u,v) for u,v,_ in ch if (forms(u)-forms(v))&T]
        if hit: print('   *** in text old-only:',hit)
E
python3 $TMPDIR/show.py executed/robinson-2025/reproduce_robinson_2025.ipynb 149 | grep -A1 "halves b.*contra" | cut -c1-230
python3 $TMPDIR/show.py executed/robinson-2025/reproduce_robinson_2025.ipynb 76 | tail -20
grep -n "def .*hash\|README\|entry.yaml\|def _inputs\|def stamp" tools/entry.py | head -20
```

```
31 ['claim:fig2c-single-right-stronger-ipsi'] 1 [('82.6', '82.5', 'RH RVF minus LH LVF, draw 1: BF>10 at 37 and BF>3 at 65 of 7')]
53 ['claim:fig3c-dual-right-not-stronger-ipsi'] 1 [('12.8', '12.9', 'RH RVF minus LH LVF, all 96 word repeats: BF>10 at 2 and BF>')]
61 ['claim:fig4-dual-weaker-contra'] 1 [('7.67e+03', '7.68e+03', 'single minus dual, contra, draw 2: BF>10 at 77 and BF>3 at 1')]
64 ['claim:fig4-dual-weaker-ipsi'] 1 [('434', '435', 'single minus dual, ipsi, draw 0: BF>10 at 101 and BF>3 at 15')]
67 ['claim:fig4-interference-after-150ms'] 2 [('0.73', '0.72', 'draw 1 ipsi: onset 199 ms; points before 150 ms with BF>3: ['), ('0.68', '0.67', 'draw 3 ipsi: onset 192 ms; points before 150 ms with BF>3: [')]
70 ['claim:fig4-interference-more-robust-ipsi'] 2 [('434', '435', 'draw 0 (ipsi, contra): BF>10 points (101, 38), BF>3 points ('), ('7.67e+03', '7.68e+03', 'draw 2 (ipsi, contra): BF>10 points (189, 77), BF>3 points (')]
73 ['claim:figs9-interference-each-hemisphere'] 2 [('616', '617', 'draw 3 RVF LH single minus dual: BF>10 at 53 and BF>3 at 81 '), ('49', '50', 'draw 4 LVF RH single minus dual: BF>10 at 50 and BF>3 at 73 ')]
79 ['claim:fig5b-shared-representations'] 15 [('12374', '12371', 'a 0 single: 12371 reliable positive pairs, share in 100 to 3'), ('27271', '27275', 'a 1 single: 27275 reliable positive pairs, share in 100 to 3'), ('1345', '1344', 'a 1 single: 27275 reliable positive pairs, share in 100 to 3'), ('63472', '63467', 'a 2 single: 63467 reliable positive pairs, share in 100 to 3'), ('2553', '2552', 'a 2 single: 63467 reliable positive pairs, share in 100 to 3'), ('16086', '16083', 'a 3 single: 16083 reliable positive pairs, share in 100 to 3'), ('1682', '1683', 'a 3 single: 16083 reliable positive pairs, share in 100 to 3'), ('14214', '14221', 'a 4 single: 14221 reliable positive pairs, share in 100 to 3'), ('13.6', '13.7', 'a 4 single: 14221 reliable positive pairs, share in 100 to 3'), ('6740', '6742', 'b 0 single: 6742 reliable positive p
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,yaml
NB='entries/robinson-2025/reproduce_robinson_2025.ipynb'; REC='attempts/robinson-2025-01.yaml'; RD='entries/robinson-2025/README.md'
nb=json.load(open(NB)); rec=yaml.safe_load(open(REC)); O={o['claim']:o for o in rec['outcomes']}; readme=open(RD).read()
def cell(i,a,b):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(i,a); nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
a,b="never more than 3 in a row","never more than 4 in a row"
cell(150,a,b); o=O['figs13-image-task-right-advantage']; assert a in o['notes']; o['notes']=o['notes'].replace(a,b)
cell(0,"that differ by 1 to 3 where a value lies at a threshold (runs not shown here). The conclusions round such counts.","that differ by a few, at most 7, where values lie at a threshold (runs not compared here). No outcome changed. The conclusions round the counts that moved.")
a="Depending on the machine it takes about 45 to 70 minutes"; assert a in readme; readme=readme.replace(a,"Depending on the machine it takes about 35 to 70 minutes")
open(NB,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n'); open(RD,'w').write(readme)

base='The printed outcomes still support the outcome agreed with in round 1.'
NO='No change.'
R={}  # claim: (reason, response)
halves_ok='Same halves as fig5c-contra-times-earlier (odd/even). '
R['fig2a-single-left-hemisphere']=(base+' The assumption of a simple random word draw is stated and reasonable.',NO)
R['fig2b-single-right-hemisphere']=(base+' Partial with the symmetric interval (cell 19), an omission worth a clause.','No change of outcome. The conclusion now says so.')
R['fig3b-dual-right-hemisphere']=(base+' Partial with the symmetric interval (cell 44), an omission worth a clause.','No change of outcome. The conclusion now says so.')
R['fig2c-single-right-stronger-ipsi']=(base+' The pointwise rule is stated and reasonable, and the criterion prescribes it.',NO)
R['figs12-consistency-each-hemifield']=(base+' The pointwise rule is stated and reasonable, and the criterion prescribes it.',NO)
R['table1-dual-peak-times']=(base+' The assumption of a simple random word draw is stated and reasonable. It is "reproduced" at draw 0 against most other draws, which is disclosed.',NO)
R['table1-onsets-contra-before-ipsi']=(base+' The assumption of a simple random word draw is stated and reasonable. It is "reproduced" at draw 0 against most other draws, which is disclosed. Cell 57 gives ipsilateral onsets of 86 to 90 ms; draw 1 also has 84 ms, and it breaks both parts of the rule (cell 56). Partial with the symmetric interval.','No change of outcome. The range is corrected to 84 to 90 ms, and the partial result with the symmetric interval is stated.')
R['fig4-interference-after-150ms']=(base+' It is "reproduced" at draw 0 against most other draws, which is disclosed.',NO)
mach='The number was not from an earlier version of the code. The same code gives counts that differ by a few between machines, and this round\'s run gave the earlier number again. The conclusion now rounds it.'
def stale(cl,x): R[cl]=(base+' '+x,'No change of outcome. '+mach)
stale('fig4-interference-more-robust-ipsi','Stale number, apparently from an earlier run. Cell 71 says 435, cell 70 prints 434.')
stale('fig5b-shared-representations','Stale number, apparently from an earlier run. Cell 80 says 12371, cell 79 prints 12374.')
stale('figs11-asymmetry-each-hemifield','Stale number, apparently from an earlier run. Cell 102 says 64.0%, cell 101 prints 63.9%.')
drop=' It is no longer marked seed_sensitive, because all five draws give the outcome under the adopted choices; the summary lists it among the outcomes for which a reading not adopted changes with the draw.'
R['fig5b-single-more-reliable-than-dual']=(base+' Listed as changing with the draw only because it changes under a reading that was not adopted. Stale numbers, apparently from an earlier run. Cell 83 says 7611, 3681, 39442 and 7921, cell 82 prints 7612, 3679, 39441 and 7922.','No change of outcome.'+drop+' '+mach.replace('The number was','The numbers were').replace('number again','numbers again').replace('rounds it','rounds them'))
R['fig8c-common-variance-both']=(base+' Listed as changing with the draw only because it changes under a reading that was not adopted. Stale number, apparently from an earlier run. Cell 161 says 352, cell 160 prints 351.','No change of outcome.'+drop+' '+mach)
R['fig5b-highest-correlations-contra-earlier']=('Top 1%. Stated and reasonable: it is the Figure S11 definition, and the legend uses the plural. Listed as changing with the draw only because it changes under a reading that was not adopted. Stale number, apparently from an earlier run. Cell 86 says 66.7%, cell 85 prints 66.8%.','No change of outcome.'+drop+' '+mach)
R['fig5c-contra-times-earlier']=('Odd/even halves. Both readings hold at draw 0 (cell 88). The halves rule is reasonable; it turns this claim in favor of the paper, and the notebook mentions only its effect against the paper.','No change of outcome. The head of the section, the summary and the deviation now say that the rule turns two claims against the paper and four in its favor. It stays marked seed_sensitive, because one of the criterion\'s two readings, the histogram peaks, fails in two draws of the adopted halves.')
lst='By the standard that lists three claims for a reading that was not adopted, it belongs on the list of outcomes that change with the draw'
seed='The list now follows one rule, the outcome under the adopted choices, so the three claims were dropped and this one was not added. The summary names it among the eight outcomes for which a reading not adopted changes with the draw.'
R['fig5d-single-delay-asymmetry']=('Agreed given the rule. Same halves. No delay has BF>10 in any draw (cell 92). It rests entirely on the halves rule. The code\'s halves with all 96 repeats give 13 to 15 and 17 to 39 ms, close to the printed 14 to 38 ms. The record says so and asks the authors. '+lst+'.','No change of outcome. '+seed)
R['figs10-objects-only-asymmetry']=('Agreed given the rule. Same halves (cell 98). It rests entirely on the halves rule. '+lst+'.','No change of outcome. '+seed)
fav=' The halves rule is reasonable and turns this claim in favor of the paper, which the notebook does not mention. '
R['fig8b-ipsi-reflects-behavior']=(base+fav+lst+' (cell 134).','No change of outcome. The effect of the rule in both directions is now stated. '+seed)
R['fig8b-ipsi-tasks-similar']=(base+' '+lst+' (cell 140).'+fav.rstrip(),'No change of outcome. The effect of the rule in both directions is now stated. '+seed)
R['fig8b-ipsi-concept-more-reliable']=('Very weak. Same halves. Holds in 3 of 5 draws at BF>3 and 4 of 5 at BF>10 (cell 143). The halves rule turns this claim in favor of the paper, which the notebook does not mention.','No change of outcome. The effect of the rule in both directions is now stated.')
R['figs13-image-task-right-advantage']=('Contralateral stimuli. Reasonable, but its support is misdescribed: the passage on Figure S13 compares the two tasks, not the two hemispheres, and the deviation does not admit this. Cell 150 says "the concept task never has BF > 10 in favor of the left", but under the code\'s halves cell 149 prints 12, 11, 2, 3 and 5 contralateral points with BF>10 in favor of the left. None forms a run of 10, so the outcome stands. It should say "no sustained run".','No change of outcome. The deviation now says what the passage compares and that the support is modest, and the conclusion says "no sustained run" and gives the points under the code\'s halves.')
R['fig8c-concept-unique-contra-only']=('Weak. Group mean RDM. With labels permuted there are 6 points, the first at 42 ms, before the 78 ms contralateral onset. With cells permuted there are 63 (cell 157). Stale number, apparently from an earlier run. Cell 158 says 61 ipsilateral points, cell 157 prints 62.','No change of outcome. The conclusion now says that 42 ms is before the 78 ms onset of contralateral decoding. '+mach)
R['fig8c-common-share-larger-ipsi']=('Group mean RDM. 0.308 against 0.172, and the order holds in all draws (cell 163). "The reverse order comes from noise" is too strong. In draw 4, per participant with labels permuted, the order stays reversed after subtraction (0.054 against 0.065). '+lst+'.','No change of outcome. The conclusion now gives the order per participant in every draw and says that noise explains part of the reversal, and finding 6 is corrected. '+seed)
R['figs14-right-handers-same']=(base+' Draws 1 and 4 put the dual right-hemisphere ipsilateral onset before the contralateral one (77 against 80 ms, 71 against 80 ms; cell 176). The criterion does not use it. An omission worth a clause.','No change of outcome. The conclusion now says so.')
assert not set(R)-set(O)
# 42 ms clause
s8="6 contralateral points with permuted labels (from 42 ms, longest run 2)"; t8="6 contralateral points with permuted labels (from 42 ms, before contralateral decoding begins at 78 ms, longest run 2)"
nb=json.load(open(NB)); cell(158,s8,t8); o=O['fig8c-concept-unique-contra-only']; assert s8 in o['notes']; o['notes']=o['notes'].replace(s8,t8)
open(NB,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')

reviewed=("The full executed notebook with its conclusions and summary, the entry's README, the helper module, the claims file and the attempt record, with the paper's full text. Its report is transcripts/robinson-2025/verifier-2-report.md; the cell numbers in the reasons are those of that notebook. "
"It agreed with all 49 outcomes and found the assumptions stated and reasonable. It found no misreading in the claims file that changes a test, so no question was asked of a reader. No finding is rated critical, so there was none to review; it checked findings 1 to 3 and called minor right for each. "
"Points that belong to no single claim. The README's running time is corrected. The README and the summary now say that the raw recordings were compared in three stretches of 40 s, and the CSD epochs at four channels and two times. "
"The list of outcomes that change with the draw follows one rule and has 13 entries where it had 16. The report calls seven groups of numbers stale; they come from the same code on another machine, as the author's clean run and this round's run gave the numbers in the text and the run the verifier read gave others, and they are now rounded. "
"The sidecar's sequencenumber entry is printed with two mirrored pairs under finding 3. The lines of the linked code quoted in the notebook are now read from the repository at the pinned commit and printed. Figures 5D and 8C were not compared with their images.")
rec['verifications']=rec['verifications'][:1]+[dict(date='2026-12-30',kind='agent',by=rec['verifications'][0]['by'],reviewed=reviewed,
  results=[dict(claim=c['claim'],agrees=True,outcome=c['outcome'],reason=R.get(c['claim'],(base,NO))[0],response=R.get(c['claim'],(base,NO))[1]) for c in rec['outcomes']])]
open(REC,'w').write(yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100))
print(len(R),'specific reasons')
E
python3 $TMPDIR/edit2.py
cat > $TMPDIR/verify.py <<'E'
import json,yaml,sys,subprocess,re
nb=json.load(open('entries/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']; r=yaml.safe_load(open('attempts/robinson-2025-01.yaml')); rd=open('entries/robinson-2025/README.md').read()
O={o['claim']:o for o in r['outcomes']}; n=0
for i,c in enumerate(nb):
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'):
            x=''.join(nb[i+1]['source']); h=re.match(r'\*\*Result: (.*?)\.\*\*(.*)',x,re.S); o=O[t[6:]]
            assert h[1].replace(' ','_')==o['outcome'] and h[2].split()==o['notes'].split(),t; n+=1
S=''.join(nb[179]['source']); tab=lambda t:[l for l in t.split('\n') if l.startswith('| ') and '(`' in l]
assert tab(S)==tab(rd)
for l in tab(S):
    o=O[re.search(r'\(`(.*?)`\)',l)[1]]; assert ('random draw' in l.split('|')[-2])==bool(o.get('seed_sensitive')) and ('ssumption' in l.split('|')[-2])==bool(o.get('assumed')),l
import collections; print(n,'conclusions = notes; tables agree;',collections.Counter(o['outcome'] for o in O.values()),sum(bool(o.get('seed_sensitive')) for o in O.values()),'seed_sensitive',sum(bool(o.get('assumed')) for o in O.values()),'assumed')
old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/robinson-2025-01.yaml']))
print('outcomes unchanged',[o['outcome'] for o in old['outcomes']]==[o['outcome'] for o in r['outcomes']],'; round 1 unchanged',old['verifications'][0]==r['verifications'][0])
from importlib import util
if util.find_spec('jsonschema'):
    from jsonschema import Draft202012Validator as V
    print('schema errors',[e.message for e in V(json.load(open('schemas/attempt.schema.json'))).iter_errors(json.loads(json.dumps(r,default=str)))])
E
python $TMPDIR/verify.py; python tools/entry.py check entries/robinson-2025 | tail -5
git diff attempts entries | grep '^+' | grep -n -i -E "—|–|\brather\b" ; git diff attempts | grep -n "unquoted" ; sed -n '/^def entry_hash/,/^def /p;/^def .*hash/p' tools/entry.py | head -60; date -u
```

```
24 specific reasons
49 conclusions = notes; tables agree; Counter({'reproduced': 45, 'partially_reproduced': 2, 'not_reproduced': 2}) 13 seed_sensitive 15 assumed
outcomes unchanged True ; round 1 unchanged True
schema errors []
0 error(s)
def file_hash(path: Path) -> str:
def entry_hash(entry_dir: Path) -> str:
def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()

[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cp executed/robinson-2025/reproduce_robinson_2025.ipynb $TMPDIR/prev2.ipynb
cat > $TMPDIR/cmp.py <<'E'
import json,os
a=json.load(open(os.environ['TMPDIR']+'/prev2.ipynb'))['cells'];b=json.load(open('executed/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
s=json.load(open('entries/robinson-2025/reproduce_robinson_2025.ipynb'))['cells']
L=lambda c:[l for o in c.get('outputs',[]) if 'text' in o for l in ''.join(o['text']).split('\n') if l.strip() and 'done,' not in l]
d=[(i,p[:200],q[:200]) for i,(x,y) in enumerate(zip(a,b)) for p,q in zip(L(x),L(y)) if p!=q]
print(sum(len(L(y)) for y in b),'lines; differing',len(d),d[:10],'; errors',sum(o['output_type']=='error' for y in b for o in y.get('outputs',[])))
print('length mismatch',[i for i,(x,y) in enumerate(zip(a,b)) if len(L(x))!=len(L(y))],'; executed source equals entry',[c['source'] for c in b]==[c['source'] for c in s] or [i for i in range(len(s)) if ''.join(b[i]['source'])!=''.join(s[i]['source'])])
E
date -u; python tools/entry.py all entries/robinson-2025 2>&1 | tail -6; python3 $TMPDIR/cmp.py & 
wait; python $TMPDIR/verify.py; date -u; git status --short | grep -v '^??'
```

```
Wed Dec 30 03:35:13 UTC 2026
Installed kernelspec registry-robinson-2025 in executed/robinson-2025/.venv/share/jupyter/kernels/registry-robinson-2025
0 error(s)
pass  reproduce_robinson_2025.ipynb  (1982 s)
1368 lines; differing 0 [] ; errors 0
length mismatch [] ; executed source equals entry True
49 conclusions = notes; tables agree; Counter({'reproduced': 45, 'partially_reproduced': 2, 'not_reproduced': 2}) 13 seed_sensitive 15 assumed
outcomes unchanged True ; round 1 unchanged True
schema errors []
Wed Dec 30 04:08:30 UTC 2026
 M attempts/robinson-2025-01.yaml
 M entries/robinson-2025/README.md
 M entries/robinson-2025/entry.yaml
 M entries/robinson-2025/reproduce_robinson_2025.ipynb
 M tools/runner/chain.sh
```

**Agent**

Round 2 is answered and no outcome changed: 45 claims are reproduced, 2 partially reproduced, 2 not reproduced and none blocked. The verifier agreed with all 49, and I proposed no changes, so no third round is needed. The final clean run passed in 33 minutes with 0 check errors.

## Corrected
- **Outcomes that change with the draw:** the list now follows one rule, the recorded outcome under the adopted choices, and has 13 entries instead of 16.
  - I removed `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier` and `fig8c-common-variance-both`.
  - The summary now separately names eight claims, those three and the five the verifier listed, where only a reading I did not adopt changes with the draw.
- **Split-halves rule:** the notebook, README and record now say it affects claims both ways, two against the paper and four in its favor.
- **Overstated sentences:** I fixed all seven the verifier listed:
  - the conclusions of `figs13-image-task-right-advantage`, `fig8c-common-share-larger-ipsi` and `table1-onsets-contra-before-ipsi`
  - finding 6
  - the reason given for the `figs13-image-task-right-advantage` assumption
  - the README's data checks and its running time, now about 35 to 70 minutes depending on the machine
- **"Stale" numbers:** these were not left over from an earlier version. The same code gives counts that differ by a few (at most 7) between machines, and this run gave the earlier numbers again. The text now rounds them, and the notebook header explains why.

## Added
- **Partial results:** the conclusions now mention those with the symmetric interval, and the early ipsilateral onsets in two draws of `figs14-right-handers-same`.
- **Finding 3:** its cell now prints the `sequencenumber` description and two mirrored pairs.
- **Quoted code:** the lines from the paper's code are now read from its repository at the pinned commit and printed, so they can be checked.
- **Round 2 record:** all 49 claims are entered under `verifications`. No finding is rated critical, so there was none to review.

## Not done
- **Figures 5D and 8C:** I did not compare them with the paper's images.
- **Reader questions:** none, as the verifier found no misreading that changes a test.
- **Running time elsewhere:** the copy the verifier read took 69 minutes. That is over the 60-minute target, though under the 80 allowed for re-runs.

Nothing is committed or pushed. `tools/runner/chain.sh` was already modified before I started, and I left it alone.

## End of run

37 turns, 71 minutes, $2.93 at API prices, result: success.
