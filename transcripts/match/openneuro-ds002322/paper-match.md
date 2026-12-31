# openneuro-ds002322 · paper-match · run 52882067087

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds002322.yaml; ls -la paper/ ; grep -n -i -A60 "step 1\|^## 1" docs/pipeline.md | head -120; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds002322' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' --data '{"query":"{snapshot(datasetId:\"ds002322\",tag:\"1.0.4\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements HowToAcknowledge Funding} summary{subjects sessions tasks modalities size totalFiles} files{filename directory size}}}"}' | head -c 12000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; f=10.1016-j.bandl.2016.04.008.txt; head -c 5000 $f; echo; echo =====; grep -n -i "participants\b\|Alice\|librivox\|Discovery\|excluded\|echo\|discarded\|openneuro\|available" $f | cut -c1-1200
```

```
DOI: 10.1016/j.bandl.2016.04.008
Version: as served by PubMed Central
Source: PubMed Central (PMC4893969, JATS)
Stored: 2026-12-28
Extracted: JATS XML flattened
------------------------------------------------------------------------
Abstract Linguistic Structure Correlates with Temporal Activity during Naturalistic Comprehension

Neurolinguistic accounts of sentence comprehension identify a network of relevant brain regions, but do not detail the information flowing through them. We investigate syntactic information. Does brain activity implicate a computation over hierarchical grammars or does it simply reflect linear order, as in a Markov chain? To address this question, we quantify the cognitive states implied by alternative parsing models. We compare processing-complexity predictions from these states against fMRI timecourses from regions that have been implicated in sentence comprehension. We find that hierarchical grammars independently predict timecourses from left anterior and posterior temporal lobe. Markov models are predictive in these regions and across a broader network that includes the inferior frontal gyrus. These results suggest that while linear effects are wide-spread across the language network, certain areas in the left temporal lobe deal with abstract, hierarchical syntactic representations.

## 1. Introduction

The neural bases of syntactic processing remain elusive, despite intensive study. Current models catalog the network of regions and connections involved in various sentence-related computations, including syntax, but do not specify the kind of information that flows through this network (see e.g. Turken & Dronkers, 2011 ; Friederici & Gierhan, 2013 ; Hickok & Poeppel, 2007 ; Hagoort & Indefrey, 2014 ). As Poeppel (2012) notes, it is the information encoded during incremental stages of language comprehension that is critical for mapping between the vocabulary of neurobiology and the vocabulary of linguistics. This study examines what ki
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "match" docs/pipeline.md | cut -c1-600 | head -40; ls papers/match | head -5; grep -l "by: agent" papers/match/*.yaml | head -2 | xargs cat
```

```
grep: docs/pipeline.md: No such file or directory
ls: cannot access 'papers/match': No such file or directory
grep: papers/match/*.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  ls docs/pipeline.md; grep -n "^#" docs/pipeline.md; grep -n -i "paper_match\|papers/match\|primary" docs/pipeline.md | cut -c1-1500; ls papers/match | wc -l; grep -l "by: agent" papers/match/*.yaml | head -1 | xargs -r cat
```

```
docs/pipeline.md
1:# The pipeline
10:## Steps
37:## Paper match
105:## Access
115:## Accounts
131:## A paper with several datasets
149:## The paper store
174:## State
14:| 1 | Triage and paper match | yes | a person (triage); script, then an agent where the script cannot decide, in the `papers` environment (paper match) | `papers/triage.yaml`: a person's corrections to the papers a target names; `papers/match/<folder>.yaml`: whether each paper left is the paper behind the data |
47:in `papers/triage.yaml`) gets a verdict in `papers/match/<folder>.yaml`:
48:`primary` (the dataset is the paper's data), `partial` (it holds part of it),
50:`background`, `not_a_paper` or `wrong_doi`. `tools/paper_match.py` settles a
51:paper as `primary` from its text alone when the text carries its title and
61:An attempt uses the paper triage names, else the first `primary` paper, else
654
# Whether each paper DANDI:000008 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,104p docs/pipeline.md
cat >> papers/match/openneuro-ds002322.yaml <<'E'
  verdict: primary
  by: agent
  reason: The dataset is the fMRI data the paper analyses. Its README describes the same 26 retained participants out of 29, the same 12.4 minute Alice in Wonderland audiobook and the same two EPI sequences at Cornell, and three of the paper's authors (Brennan, Luh, Hale) are dataset authors. The paper predates the deposit and does not name it.
  evidence:
  - source: Methods, 2.1 Participants
    quote: leaving twenty-six datasets for our analyses (15 women, 11 men)
  - source: Methods, stimulus
    quote: The audio stimulus was Kristen McQuillan’s reading of the first chapter of Lewis Carroll’s Alice in Wonderland from librivox.org.
  - source: Methods, data collection
    quote: Sixteen participants were scanned with a three-echo EPI sequence
  - source: archive metadata
    quote: Data from one participant were excluded due to excessive head movement and data from two participants were excluded due to poor behavioral performance, leaving data from twenty-six particpants in the dataset (15 women, 11 men).
  - source: archive metadata
    quote: Sixteen participants were scanned with a three-echo EPI sequence
E
python tools/paper_match.py validate papers/match/openneuro-ds002322.yaml; git status --short
```

```
# The pipeline

Each dataset goes through a fixed series of steps. Each step reads files that
earlier steps wrote and writes its own, so a step can run on its own, with its
own model, and with only the access it needs. A dataset can be in any archive
([archives.md](archives.md)); its files are under its folder name, the
identifier on DANDI and `<archive>-<id>` otherwise. The runner keeps one state per
dataset per step, and the dashboard's Pipeline page shows them.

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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds002322.yaml; echo "exit $?"; sed -n '67,121p' paper/10.1016-j.bandl.2016.04.008.txt | grep '^## '
```

Result: not kept, because it reads the paper's text.

**Agent**

The verdict is `primary` and the file validates. I'm making one last fix so the evidence sources use the paper's exact section names.

**Agent calls Bash**

```bash
f=papers/match/openneuro-ds002322.yaml
sed -i 's/source: Methods, stimulus/source: Methods, 2.2 Stimuli \& Procedure/; s/source: Methods, data collection/source: Methods, 2.4 Data collection \& analysis/' $f
python tools/paper_match.py validate $f; echo "exit $?"; cat $f
```

```
exit 0
# Whether each paper OpenNeuro:ds002322 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds002322
date: '2026-12-31'
papers:
- doi: 10.1016/j.bandl.2016.04.008
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The dataset is the fMRI data the paper analyses. Its README describes the same 26 retained participants out of 29, the same 12.4 minute Alice in Wonderland audiobook and the same two EPI sequences at Cornell, and three of the paper's authors (Brennan, Luh, Hale) are dataset authors. The paper predates the deposit and does not name it.
  evidence:
  - source: Methods, 2.1 Participants
[... 9 more lines not kept]
```

**Agent**

**doi:10.1016/j.bandl.2016.04.008** (Brennan et al. 2016, "Abstract linguistic structure correlates with temporal activity during naturalistic comprehension"): `primary`

- **Deciding evidence:** the paper's Methods and the dataset's README describe the same study, often word for word. Both scanned 29 volunteers and kept 26 (15 women, 11 men), after excluding one for head movement and two for poor behavioural performance.
- **Also matching:** the 12.4 minute *Alice in Wonderland* audiobook, and the scanning at Cornell with 13 participants on one EPI sequence and 16 on a three-echo sequence. Brennan, Luh and Hale are authors of both.
- **Caveat:** the paper does not name this dataset, or any other. It came out in 2016 and the dataset was published in 2020, so the match rests on the study description and on the archive citing the paper.

I wrote the verdict to `papers/match/openneuro-ds002322.yaml`, and the file passes validation. I did not open or download any data files, and I did not commit anything.

## End of run

9 turns, 1 minutes, $0.30 at API prices, result: success.
