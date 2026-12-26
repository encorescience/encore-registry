# openneuro-ds001784 · paper-match · run 51946678020

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds001784.yaml; ls -la paper; grep -n "step 1" -i docs/pipeline.md; python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds001784' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for k,v in o.items():
            if 'ds001784' in k: print(k,json.dumps(v)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
# Whether each paper OpenNeuro:ds001784 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds001784
date: '2026-12-26'
papers:
- doi: 10.1038/s41467-019-09557-4
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OpenNeuro:ds001784 and no other dataset.
- doi: 10.1016/j.biopsych.2015.10.029
  relation: metadata
  checks:
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ /{p=0} /^#+ .*1/{p=1} p' docs/pipeline.md | head -120
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
curl -sS https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ snapshot(datasetId:\"ds001784\", tag:\"1.1.2\"){ readme description{Name Authors ReferencesAndLinks DatasetDOI Funding Acknowledgements HowToAcknowledge} summary{subjects sessions tasks modalities totalFiles size} } }"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper 2>/dev/null && for f in *09557* *10.029*; do case $f in *.txt) echo "=== $f"; wc "$f"; head -c 5000 "$f"; grep -n -i -E "openneuro|data availab|ds00|transfer|accession|participants|subjects were|patients" "$f" | cut -c1-600 | head -60;; esac; done
```

```
=== 10.1038-s41467-019-09557-4.txt
  940 13668 89531 10.1038-s41467-019-09557-4.txt
DOI: 10.1038/s41467-019-09557-4
Version: as served by europe_pmc
Source: europe_pmc (PMC6449385, open access JATS)
Stored: 2026-12-08
Extracted: JATS XML flattened
------------------------------------------------------------------------
Deep brain stimulation of the internal capsule enhances human cognitive control and prefrontal cortex function

Deep brain stimulation (DBS) is a circuit-oriented treatment for mental disorders. Unfortunately, even well-conducted psychiatric DBS clinical trials have yielded inconsistent symptom relief, in part because DBS’ mechanism(s) of action are unclear. One clue to those mechanisms may lie in the efficacy of ventral internal capsule/ventral striatum (VCVS) DBS in both major depression (MDD) and obsessive-compulsive disorder (OCD). MDD and OCD both involve deficits in cognitive control. Cognitive control depends on prefrontal cortex (PFC) regions that project into the VCVS. Here, we show that VCVS DBS’ effect is explained in part by enhancement of PFC-driven cognitive control. DBS improves human subjects’ performance on a cognitive control task and increases theta (5–8Hz) oscillations in both medial and lateral PFC. The theta increase predicts subjects’ clinical outcomes. Our results suggest a possible mechanistic approach to DBS therapy, based on tuning stimulation to optimize these neurophysiologic phenomena.

## Introduction

Mental disorders, particularly mood and anxiety disorders, are a leading cause of disability and economic burden 1 . This is in part because many patients have no relief from gold standard clinical treatments. Focused electrical/magnetic brain stimulation has been proposed as a better approach to the mental health epidemic, because stimulation therapies may directly affect the circuit deficits believed to underlie mental illness 2 . Deep brain stimulation (DBS) is a particularly promising new therapy. Early DBS studies in 
[... 45 more lines not kept]
```

**Agent**

The resting-state paper depends on which rest recordings the dataset holds, so I'll check the file names only, along with the step 1 docs.

**Agent calls Bash**

```bash
cd  grep -n -i -E "^#|partial|paper_match" docs/pipeline.md | cut -c1-500 | head -60; ls papers/match | head -5; sed -n 447p paper/10.1038-s41467-019-09557-4.txt; sed -n 405p paper/10.1038-s41467-019-09557-4.txt; sed -n 479,490p paper/10.1038-s41467-019-09557-4.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/l.py <<'E'
import json,urllib.request
def q(tree):
    t=f', tree:"{tree}"' if tree else ''
    r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':'{snapshot(datasetId:"ds001784",tag:"1.1.2"){files%s{id filename directory size}}}'%(f'(tree:"{tree}")' if tree else '')}).encode(),{'content-type':'application/json','user-agent':'python-client'})
    return json.load(urllib.request.urlopen(r))['data']['snapshot']['files']
def walk(t,p):
    for f in q(t):
        n=p+f['filename']
        if f['directory']:
            if 'freesurfer' not in n: walk(f['id'],n+'/')
        elif 'eeg' in n: print(n,f['size'])
walk(None,'')
E
python -I $TMPDIR/l.py
```

```
task-afmsit_eeg.json 764
task-rest_eeg.json 524
derivatives/eeg_derivatives/README 1883
derivatives/eeg_derivatives/sub-01/eeg/sub-01_task-afmsit_acq-concat_channels.tsv 2578
derivatives/eeg_derivatives/sub-01/eeg/sub-01_task-afmsit_acq-concat_eeg.fif 616670385
derivatives/eeg_derivatives/sub-01/eeg/sub-01_task-afmsit_acq-concat_proj.fif 1451
derivatives/eeg_derivatives/sub-02/eeg/sub-02_task-afmsit_acq-concat_channels.tsv 2581
derivatives/eeg_derivatives/sub-02/eeg/sub-02_task-afmsit_acq-concat_eeg.fif 603307734
derivatives/eeg_derivatives/sub-02/eeg/sub-02_task-afmsit_acq-concat_proj.fif 2158
derivatives/eeg_derivatives/sub-03/eeg/sub-03_task-afmsit_acq-concat_channels.tsv 2581
derivatives/eeg_derivatives/sub-03/eeg/sub-03_task-afmsit_acq-concat_eeg.fif 605571720
derivatives/eeg_derivatives/sub-03/eeg/sub-03_task-afmsit_acq-concat_proj.fif 2841
derivatives/eeg_derivatives/sub-04/eeg/sub-04_task-afmsit_acq-concat_channels.tsv 2581
derivatives/eeg_derivatives/sub-04/eeg/sub-04_task-afmsit_acq-concat_eeg.fif 613272942
derivatives/eeg_derivatives/sub-04/eeg/sub-04_task-afmsit_acq-concat_proj.fif 1471
derivatives/eeg_derivatives/sub-05/eeg/sub-05_task-afmsit_acq-concat_channels.tsv 2583
derivatives/eeg_derivatives/sub-05/eeg/sub-05_task-afmsit_acq-concat_eeg.fif 603306947
derivatives/eeg_derivatives/sub-05/eeg/sub-05_task-afmsit_acq-concat_proj.fif 1486
derivatives/eeg_derivatives/sub-11/eeg/sub-11_task-afmsit_acq-concat_channels.tsv 2581
derivatives/eeg_derivatives/sub-11/eeg/sub-11_task-afmsit_acq-concat_eeg.fif 594701686
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 10,64p docs/pipeline.md; grep -l "by: agent" papers/match/openneuro* | head -1 | xargs cat
python - <<'E'
p='papers/match/openneuro-ds001784.yaml'
s=open(p).read().rstrip('\n')
assert s.endswith('names_others: []')
s+='''
  verdict: primary
  by: agent
  reason: The letter analyses eyes-open resting-state EEG recorded with DBS on and off in five patients, and the dataset holds rest recordings in both conditions for five subjects. The README asks users of the resting-state data to cite this paper; the paper itself names no dataset.
  evidence:
  - source: archive metadata
    quote: Please cite the following reference if you use the resting state data
  - source: archive metadata
    quote: we were able to collect several minutes of eyes-open resting state data with both DBS ON and OFF in several (but not all) patients
  - source: To the Editor
    quote: we recorded 60-channel, eyes-open, resting-state EEG from five patients who had previously received VC/VS DBS at our center
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds001784.yaml; git status --short
```

```
## Steps

| # | Step | Reads the paper | Runs as | Writes |
|---|---|---|---|---|
| 1 | Triage and paper match | yes | a person (triage); script, then an agent where the script cannot decide, in the `papers` environment (paper match) | `papers/triage.yaml`: a person's corrections to the papers a target names; `papers/match/<folder>.yaml`: whether each paper left is the paper behind the data |
| 2 | Paper text | yes | script, and a person for closed papers | the paper store (below); `papers/manifest.yaml` |
| 3 | Claims | yes | agent, `papers` environment | `claims/<folder>/<doi>.yaml` |
| 4 | Claims check | yes | a second agent, `papers` environment | `checks` at the end of the claims file |
| 5 | Attempt | yes | agent (author), `papers` environment | the entry, the attempt record |
| 6 | Verification | yes | agents (verifier rounds, revisions), `papers` environment | the record's verifications |
| 7 | Questions | yes | a reader, `papers` environment | answers in `questions/<folder>.yaml`, and amendments to the claims |
| 8 | Confirmation | no | CI | executed notebooks, passing checks |
| 9 | Record | no | agent (recorder) | pilot notes; merged |
| 10 | Report | no | script, sent by a person | issues to the dataset's owners |
| 11 | Upkeep | depends | runner | deprecation; repeat attempts, made blind and then reconciled with the attempt before (agent `reconcile`, after verification; [protocol](protocol.md), "Repeat attempts") |

New targets come from the [Track DANDI](https://github.com/encorescience/encore-registry/blob/main/.github/workflows/targets.yml)
workflow. Every day it rebuilds `targets/dandisets.json` from the archive. When
the list has changed, it opens or updates a pull request that says what
changed: new dandisets that name a paper, papers added to existing targets
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds001784.yaml; echo "exit $?"; tail -22 papers/match/openneuro-ds001784.yaml
```

```
exit 0
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OpenNeuro:ds001784 and no other dataset.
- doi: 10.1016/j.biopsych.2015.10.029
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The letter analyses eyes-open resting-state EEG recorded with DBS on and off in five patients, and the dataset holds rest recordings in both conditions for five subjects. The README asks users of the resting-state data to cite this paper; the paper itself names no dataset.
  evidence:
  - source: archive metadata
    quote: Please cite the following reference if you use the resting state data
  - source: archive metadata
[... 3 more lines not kept]
```

**Agent**

Both papers are `primary` for OPENNEURO:ds001784. The match file passes validation.

- **doi:10.1038/s41467-019-09557-4: `primary`** (checks verdict, left as it was). Its Data availability section names the dataset: "Pre-processed but not analyzed EEG data (source time courses and sensor-space data) and related MRI files is deposited at https://openneuro.org/datasets/ds001784". Two side analyses can't be tested here, because the archive lists only the `afmsit` and `rest` tasks:
  - the Effort Expenditure for Rewards Task (EEfRT)
  - the practice-effect control in eight epilepsy patients

- **doi:10.1016/j.biopsych.2015.10.029: `primary`** (my verdict). The dataset README says "Please cite the following reference if you use the resting state data" and gives this letter.
  - **Match:** the letter analyses eyes-open resting EEG from five patients with stimulation on and off. The file list has rest recordings in both conditions for exactly five subjects (01, 02, 04, 09 and 14).
  - **Uncertain:** the letter names no dataset, so the link rests on the README and this match. I did not check that these are the same five patients, because that would have meant opening the participants table.

I read only the archive metadata, file names and sizes, and opened no data files.

## End of run

9 turns, 1 minutes, $0.35 at API prices, result: success.
