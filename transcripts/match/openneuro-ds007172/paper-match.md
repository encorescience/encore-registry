# openneuro-ds007172 · paper-match · run 52741796041

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds007172.yaml; ls -la paper/; grep -n -i "step 1" docs/pipeline.md; sed -n 1,90p docs/pipeline.md; ls targets
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds007172' in v for v in o.values()): print(json.dumps(o,indent=1)[:6000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -n -i -E "openneuro|ds00|data availab|participants|hemispher.{0,40}EEG|fMRI|MEG" paper/*1879495*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; T=$(ls *.txt); wc $T; head -c 6000 $T; echo; echo =====; grep -n -i -E "g74vq|ds007172|openneuro|osf\.io|participants|sample|data availab|preregist|excluded" $T | cut -c1-900
```

```
616 11022 74105 10.3389-fpsyg.2026.1879495.txt
DOI: 10.3389/fpsyg.2026.1879495
Version: as served by PubMed Central
Source: PubMed Central (PMC13627375, open access JATS)
Stored: 2026-12-27
Extracted: JATS XML flattened
------------------------------------------------------------------------
Hemispheric segregation is evident in early perception, not just higher cognition

## Introduction

Functional hemispheric segregation, the organization of distinct cognitive functions into separate hemispheres, has so far been investigated mainly using behavioral measures or fMRI. Whether such segregation manifests at early perceptual stages, however, remains unknown. The present study is the first to test Gerrits' segregation bias model using EEG, examining lateralization of early ERP components (N1/N170) across language, face, and emotional face processing.

## Methods

The present study is based on an openly available EEG dataset obtained from OpenNeuro. We analyzed data from left-, mixed-, and right-handed participants to investigate the influence of handedness and sex on early functional hemispheric segregation. Hemispheric lateralization was assessed using early event-related potential components (N1/N170) across language, face, and emotional face processing tasks.

## Results

Consistent with predictions, typical lateralization patterns were most frequent, yet substantial individual variability was observed. Notably, “crowding” of multiple functions within one hemisphere – either left or right – was among the most common patterns, highlighting the probabilistic nature of hemispheric organization. These effects emerged at early perceptual stages, indicating that hemispheric segregation is not solely a consequence of later cognitive or decisional processes.
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='ds007172':
            print(json.dumps({k:v for k,v in o.items() if k not in('files','layout')},indent=1)[:9000]);print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in o.items()}); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/openneuro.json')))
E
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{snapshot(datasetId:\"ds007172\",tag:\"1.0.0\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements HowToAcknowledge} summary{subjects tasks modalities}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd 
grep -n -i -B2 -A6 "data_in" tools/paper_match.py docs/agents/paper-match.md | head -80
cat >> papers/match/openneuro-ds007172.yaml <<'E'
  verdict: primary
  by: agent
  reason: The paper re-analyses this dataset's EEG recordings (100 participants, words, faces and emotional faces tasks), which its own group uploaded. The OSF project it also names holds the preprocessed version of the same data and the handedness data, not a separate set of recordings; the paper ran its analysis from those preprocessed files.
  evidence:
  - source: Data availability statement
    quote: the analysis was conducted using an openly available dataset from OpenNeuro (OpenNeuro Dataset ds007172)
  - source: Data availability statement
    quote: The preprocessed data, as well as the data on handedness can be found in the OSF
  - source: Methods, Participants
    quote: The dataset comprised 100 native German speakers between 18–39 years
  - source: archive metadata
    quote: The dataset comprises 100 participants (53 females, 46 males, 1 diverse individual)
E
python tools/paper_match.py validate papers/match/openneuro-ds007172.yaml; git status --short papers
```

```
tools/paper_match.py-16-    primary       the dataset is the paper's data
tools/paper_match.py-17-    partial       the dataset holds part of the paper's data
tools/paper_match.py:18:    other_data    a paper whose data are elsewhere (`data_in` says where)
tools/paper_match.py-19-    background    a paper cited for context: a review, a method
tools/paper_match.py-20-    not_a_paper   a dataset, a protocol, software
tools/paper_match.py-21-    wrong_doi     the DOI is not the paper the archive means
tools/paper_match.py-22-
tools/paper_match.py-23-The cheap checks settle a paper as primary without an agent when its text carries its title and it
tools/paper_match.py-24-names this dataset and no other one, or when the archive says the paper describes the dataset
--
docs/agents/paper-match.md-12-Verdicts, one per paper:
docs/agents/paper-match.md-13-- `primary`: the dataset is the paper's data, or the data a paper re-analyses: its findings rest on what the dataset holds.
docs/agents/paper-match.md:14:- `partial`: the dataset holds part of the paper's data (some of its sessions, one of its modalities, one of its experiments) and some of its findings can be tested on it. Say which part in `reason`, and list the other datasets in `data_in` when the paper names them.
docs/agents/paper-match.md:15:- `other_data`: a research paper whose findings rest on data the dataset does not hold: the paper names another dataset as its data, or describes recordings (subjects, areas, stimuli, technique) the dataset does not hold. Say where the data are in `data_in` when the paper says.
docs/agents/paper-match.md-16-- `background`: a paper cited for context: a review, a method, an earlier study.
docs/agents/paper-match.md-17-- `not_a_paper`: a dataset, a protocol, software or a figure carries the DOI.
docs/agents/paper-match.md-18-- `wrong_doi`: the DOI resolves to a paper unrelated to the dataset (a mistyped DOI): say in `reason` which paper the archive seems to mean, with its DOI when you
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds007172.yaml; echo "exit $?"
```

```
exit 0
```

**Agent**

**doi:10.3389/fpsyg.2026.1879495: `primary`**

- **Deciding evidence:** the paper's Data availability statement says "the analysis was conducted using an openly available dataset from OpenNeuro (OpenNeuro Dataset ds007172)", and adds that the authors' own group produced and uploaded it.
- **Metadata agrees:** both the paper and the dataset's README describe 100 participants. The three tasks the paper analyses (words, faces, emotional faces) are among the dataset's tasks. The paper's 98 participants (53 females, 45 males) fit the README's 53 females, 46 males and 1 diverse individual after its two exclusions.
- **The other dataset it names, OSF g74vq:** the paper describes this as the preprocessed version of the same data plus the handedness data, so I did not lower the verdict to `partial`.

**For the claims and the attempt:**
- The authors ran their analysis from the preprocessed OSF files, so an attempt from ds007172 has to redo the preprocessing from the raw EEG.
- The paper points to OSF for handedness. I did not open `participants.tsv`, so I don't know whether the handedness scores are also in ds007172. The handedness findings depend on them.

The dataset's README cites an earlier paper by the same group as its description, Reinke, Deneke & Ocklenburg in *Laterality* (doi:10.1080/1357650X.2025.2591660). It is not among the papers listed for this run, so I gave it no verdict. A person may want to add it in triage.

The match file passes validation, and I have not committed anything.

## End of run

7 turns, 0 minutes, $0.29 at API prices, result: success.
