# openneuro-ds005169 · paper-match · run 51946502526

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds005169.yaml; ls -la paper/; grep -n -i "step 1\|^#" docs/pipeline.md | head -40; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds005169' in v for v in o.values()): print(json.dumps(o,indent=1)[:6000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Grep**

```json
{
 "pattern": "match",
 "path": "docs/pipeline.md",
 "output_mode": "content",
 "-C": 6
}
```

Result: not kept, because it reads the paper's text.

```
8-dataset per step, and the dashboard's Pipeline page shows them.
9-
10-## Steps
11-
12-| # | Step | Reads the paper | Runs as | Writes |
13-|---|---|---|---|---|
14:| 1 | Triage and paper match | yes | a person (triage); script, then an agent where the script cannot decide, in the `papers` environment (paper match) | `papers/triage.yaml`: a person's corrections to the papers a target names; `papers/match/<folder>.yaml`: whether each paper left is the paper behind the data |
15-| 2 | Paper text | yes | script, and a person for closed papers | the paper store (below); `papers/manifest.yaml` |
16-| 3 | Claims | yes | agent, `papers` environment | `claims/<folder>/<doi>.yaml` |
17-| 4 | Claims check | yes | a second agent, `papers` environment | `checks` at the end of the claims file |
18-| 5 | Attempt | yes | agent (author), `papers` environment | the entry, the attempt record |
19-| 6 | Verification | yes | agents (verifier rounds, revisions), `papers` environment | the record's verifications |
20-| 7 | Questions | yes | a reader, `papers` environment | answers in `questions/<folder>.yaml`, and amendments to the claims |
--
31-of attempted dandisets, which are candidates for a repeat attempt. Merging the
32-pull request puts the new targets in the runner's queue.
33-A person asks for a particular attempt, such as a repeat after a conversion was
34-fixed, with a run request ([queue.md](https://github.com/encorescience/encore-registry/blob/main/docs/queue.md)); requests run before the
35-targets the runner chooses itself.
36-
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; head -c 9000 10.1002-hbm.25749.txt; echo; echo =======; grep -n -i "data availab\|openneuro\|openly\|phosphene\|patients\|subjects\|visual\|retrospect" 10.1002-hbm.25749.txt | cut -c1-500 | head -120
```

```
DOI: 10.1002/hbm.25749
Version: as served by europe_pmc
Source: europe_pmc (PMC8886668, open access JATS)
Stored: 2026-12-08
Extracted: JATS XML flattened
------------------------------------------------------------------------
Imaging the effective networks associated with cortical function through intracranial high‐frequency stimulation

## Abstract

Direct electrical stimulation (DES) is considered to be the gold standard for mapping cortical function. A careful mapping of the eloquent cortex is key to successful resective or ablative surgeries, with a minimal postoperative deficit, for treatment of drug‐resistant epilepsy. There is accumulating evidence suggesting that not only local, but also remote activations play an equally important role in evoking clinical effects. By introducing a new intracranial stimulation paradigm and signal analysis methodology allowing to disambiguate EEG responses from stimulation artifacts we highlight the spatial extent of the networks associated with clinical effects. Our study includes 26 patients that underwent stereoelectroencephalographic investigations for drug‐resistant epilepsy, having 337 depth electrodes with 4,351 contacts sampling most brain structures. The routine high‐frequency electrical stimulation protocol for eloquent cortex mapping was altered in a subtle way, by alternating the polarity of the biphasic pulses in a train, causing the splitting the spectral lines of the artifactual components, exposing the underlying tissue response. By performing a frequency‐domain analysis of the EEG responses during DES we were able to capture remote activations and highlight the effect's network. By using standard intersubject averaging and a fine granularity HCP‐MMP parcellation, we were able to create local and distant connectivity maps for 614 stimulations evoking specific clinical effects. The clinical value of such maps is not only for a better understanding of the extent of the effects' networks guiding the invasive ex
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{snapshot(datasetId:\"ds005169\",tag:\"1.0.0\"){readme description{Name Authors ReferencesAndLinks HowToAcknowledge Acknowledgements Funding DatasetDOI} summary{subjects sessions tasks modalities}}}"}'; echo; echo ====; curl -sS -m 60 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:40456440%20src:med&resultType=core&format=json' | head -c 9000; echo; echo ===; curl -sSL -m 60 -A 'Mozilla/5.0' https://www.brainstimjrnl.com/article/S1935-861X\(25\)00249-0/fulltext | head -c 500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ..; sed -n '863,884p;1080,1110p' paper/10.1002-hbm.25749.txt; grep -n -i "hallucin\|S1[0-9]\b\|Figure S2" paper/10.1002-hbm.25749.txt | cut -c1-300; sed -n '639,652p;721,730p' paper/10.1002-hbm.25749.txt; sed -n 1,200p docs/agents/paper-match.md | grep -n -i "schema\|field\|partial\|background" ; ls papers/match | head -5; grep -rl "background" papers/match | head -3
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: no output.

Result: not kept, because it reads the paper's text.

**Agent calls WebSearch**

```json
{
 "query": "\"Multi-modal connectivity of the brain underlying visual hallucinations evoked by high-frequency intracranial stimulations\" data availability OpenNeuro ds005169"
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.sciencedirect.com/science/article/pii/S1935861X25002499",
 "prompt": "Give the article title, and quote exactly the Data availability statement and any mention of OpenNeuro."
}
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://doi.org/10.1016/j.brs.2025.05.138",
 "prompt": "Quote exactly the Data availability statement and any mention of OpenNeuro."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat papers/match/002028.yaml; grep -l "verdict: partial" papers/match/* | head -1 | xargs cat; grep -n "data_in" -A3 tools/paper_match.py | head -60
```

Result: the fetched text is not kept.

```
# Whether each paper DANDI:002028 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 002028
date: '2026-11-19'
papers:
- doi: 10.1016/j.neuron.2007.07.013
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: checks
  reason: The archive says the paper describes the dataset, and the paper names no dataset.
- doi: 10.1038/nature06105
  relation: IsDescribedBy
  checks:
[... 78 more lines not kept]
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.brainstimjrnl.com/article/S1935-861X(25)00250-5/fulltext",
 "prompt": "Quote exactly the Data sharing / Data availability section (2.8) and any mention of OpenNeuro."
}
```

Result: the fetched text is not kept.

**Agent**

The publisher blocks the 2025 paper's full text (403), so I'm judging it from the Europe PMC abstract and the archive metadata. Writing the verdicts now.

**Agent calls Bash**

```bash
python - <<'E'
p='papers/match/openneuro-ds005169.yaml'
s=open(p).read()
a="""  checks:
    text: false
"""
b="""    names_others: []
"""
assert s.count(a)==1 and s.count(b)==1
s=s.replace(a,a+"""  verdict: primary
  by: agent
  reason: The dataset holds the stereo-EEG recordings around stimulations that evoked visual hallucinations in this paper's 22 patients, with the same 14 clinical categories and shared authors. The full text could not be opened, so this rests on the abstract; the dataset lists 115 stimulations and the paper 130, because some patients did not qualify for the network analysis and have no recordings in it.
  evidence:
  - source: abstract (Europe PMC)
    quote: in 22 patients we elicited 130 visual hallucinations
  - source: abstract (Europe PMC)
    quote: The responses were further classified in 14 clinical categories.
  - source: archive metadata
    quote: The responses are classified in 14 clinical categories
  - source: archive metadata
    quote: they were kept in order to match the number of patients in the companion manuscript
""")
s=s.replace(b,b+"""  verdict: partial
  by: agent
  reason: The paper maps all clinical effects of stimulation in 26 patients and deposits its data on the authors' own site; this dataset holds only stimulations that evoked visual effects, so at most the visual threshold and activation maps can be tested on it. It is uncertain how many patients are shared, since neither source states an overlap; it is inferred from the common stimulation protocol, authors and hospital.
  evidence:
  - source: Data availability statement
    quote: The source code and anonymized data are available at http://epi.fizica.unibuc.ro/apstim
  - source: Patient selection
    quote: We selected 26 patients explored by stereo‐electroencephalography (SEEG) in the Emergency University Hospital Bucharest between 2017 and 2021
  - source: Methods, clinical effects
    quote: Most common of these responses were simple visual hallucinations
  - source: archive metadata
    quote: Alternating polarity protocol allows disambiguating neuronal responses time-locked to the stimulation pulses
  data_in:
  - http://epi.fizica.unibuc.ro/apstim
""")
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds005169.yaml; git status --short
```

```
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? papers/match/openneuro-ds005169.yaml
?? scripts
```

**Agent calls Bash**

```bash
sed -i 's/the dataset lists 115 stimulations and the paper 130, because some patients did not qualify for the network analysis and have no recordings in it\./the dataset lists 115 stimulations and the paper 130, and the README says patients who did not qualify for the network analysis have no recordings in it./' papers/match/openneuro-ds005169.yaml
python tools/paper_match.py validate papers/match/openneuro-ds005169.yaml; echo rc=$?; cat papers/match/openneuro-ds005169.yaml
```

```
rc=0
# Whether each paper OpenNeuro:ds005169 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005169
date: '2026-12-26'
papers:
- doi: 10.1016/j.brs.2025.05.138
  relation: metadata
  checks:
    text: false
  verdict: primary
  by: agent
  reason: The dataset holds the stereo-EEG recordings around stimulations that evoked visual hallucinations in this paper's 22 patients, with the same 14 clinical categories and shared authors. The full text could not be opened, so this rests on the abstract; the dataset lists 115 stimulations and the paper 130, and the README says patients who did not qualify for the network analysis have no recordings in it.
  evidence:
  - source: abstract (Europe PMC)
    quote: in 22 patients we elicited 130 visual hallucinations
  - source: abstract (Europe PMC)
    quote: The responses were further classified in 14 clinical categories.
[... 25 more lines not kept]
```

**Agent**

One paper is `primary` and the other is `partial`. `papers/match/openneuro-ds005169.yaml` passes validation; I did not commit it or open any data files.

- **doi:10.1016/j.brs.2025.05.138: `primary`.** The abstract and the dataset README describe the same data: visual hallucinations evoked in 22 patients by high-frequency stimulation, sorted into 14 clinical categories. The README also mentions a "companion manuscript" with the same number of patients.
  - **Full text not read:** the publisher returned 403, so this verdict rests on the abstract and the archive metadata. A web search summary said the paper's data sharing section names ds005169. I could not check that, so it is not in the file.
  - **Counts differ:** the paper reports 130 hallucinations, while the README lists 115 stimulations. The README says patients who did not qualify for the network analysis have no recordings in the dataset. An attempt should expect some values not to match exactly.

- **doi:10.1002/hbm.25749: `partial`, and uncertain.** Its data statement puts the data at http://epi.fizica.unibuc.ro/apstim, not in this dataset. It maps all clinical effects in 26 patients, and the README cites it for the stimulation method.
  - **What can be tested:** at most its visual threshold and activation maps, because ds005169 holds only stimulations that evoked visual effects.
  - **Why it is uncertain:** neither source says the two share patients. I inferred an overlap from the shared protocol, authors and hospital. If a person finds there is none, the verdict should be `other_data`.

An attempt should use the 2025 paper. Its full text is not in the paper store, so someone will need to supply it before the claims step.

## End of run

14 turns, 1 minutes, $0.54 at API prices, result: success.
