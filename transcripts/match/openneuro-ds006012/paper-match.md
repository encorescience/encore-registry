# openneuro-ds006012 · paper-match · run 53301321680

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds006012.yaml; grep -n -i -A45 "step 1" docs/pipeline.md | head -120; ls -la paper; grep -n -i -E "openneuro|data availab|ds00|osf\.io|participants|MEG|7T|3T" paper/10.7554-elife.106464.txt | cut -c1-400 | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
for f in glob.glob('targets/**/openneuro.json',recursive=True):
    d=json.load(open(f))
    def w(o):
        if isinstance(o,dict):
            if any(isinstance(v,str) and 'ds006012' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    w(d)
E
curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{snapshot(datasetId:\"ds006012\",tag:\"1.0.1\"){readme description{Name Authors ReferencesAndLinks DatasetDOI} summary{subjects sessions tasks modalities size totalFiles} files{filename directory}}}"}' | head -c 8000
```

Result: the fetched text is not kept.

**Agent**

The dataset is the paper's MEG half. I'll check the `data_in` format and how the sibling dataset was written up.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds006010.yaml; grep -n "data_in" -A6 docs/pipeline.md tools/paper_match.py | head -70; grep -rh -A4 "data_in" papers/match | head -20; sed -n '519,523p' paper/10.7554-elife.106464.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds006012.yaml <<'E'
  verdict: partial
  by: agent
  reason: The dataset holds the raw MEG data of the paper's passive oddball experiment with geometric
    shapes in 20 adults, with anatomical MRI. The fMRI experiments rest on OpenNeuro ds006010 and the
    online behavioral experiment on data in the authors' GitHub repository, so only the MEG findings
    can be tested here.
  evidence:
  - source: Data availability
    quote: raw MEG data at https://openneuro.org/datasets/ds006012/versions/1.0.1
  - source: Methods, Participants (MEG)
    quote: Twenty healthy French adults (13 females; 21–42 years old, mean
  - source: archive metadata
    quote: MEG dataset of N=20 participants
  - source: archive metadata
    quote: We separately share the fMRI dataset at
  data_in:
  - OpenNeuro:ds006010
  - https://github.com/mathias-sm/AGeometricShapeRegularityEffectHumanBrain
E
python tools/paper_match.py validate papers/match/openneuro-ds006012.yaml; git status --short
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
?? papers/match/openneuro-ds006012.yaml
?? scripts
```

**Agent**

The validator printed nothing, so I'm checking its exit code.

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds006012.yaml; echo "exit $?"; grep -n "validate" -A12 tools/paper_match.py | tail -40
```

```
exit 0
6:    python tools/paper_match.py validate FILE ...      # check match files against schemas/paper-match.schema.json
7-    python tools/paper_match.py tally STORE            # the cheap checks over every target, counted; writes nothing
8-
9-PAPERS is a directory of the dataset's paper texts, `<doi with / as ->.txt`, as tools/get_papers.sh
10-writes them; STORE is a checkout of the paper store, one such directory per dataset.
11-
12-An archive's metadata names papers loosely: a review cited as background, a paper whose data are in
13-another dataset, a mistyped DOI. papers/triage.yaml holds a person's corrections; papers/match/<folder>.yaml
14-then judges each paper that is left, with one verdict:
15-
16-    primary       the dataset is the paper's data
17-    partial       the dataset holds part of the paper's data
18-    other_data    a paper whose data are elsewhere (`data_in` says where)
--
191:def validate(paths: list[Path]) -> int:
192-    from jsonschema import Draft202012Validator
193-    schema = Draft202012Validator(json.loads((PROTOCOL / "schemas" / "paper-match.schema.json").read_text()))
194-    bad = 0
195-    for path in paths:
[... 20 more lines not kept]
```

**Agent**

**Verdict for doi:10.7554/elife.106464, "A geometric shape regularity effect in the human brain": `partial`**

- **Deciding evidence:** the paper's Data availability section names this dataset for one of its modalities: "raw MEG data at https://openneuro.org/datasets/ds006012/versions/1.0.1".
- **Supporting evidence:** the archive README describes an "MEG dataset of N=20 participants", which matches the paper's MEG cohort of twenty adults. The title and authors match too.
- **What can be tested here:** the MEG findings from the passive oddball experiment with geometric shapes. The dataset also holds anatomical MRI.
- **What cannot be tested here:** the fMRI findings rest on OpenNeuro ds006010. The online behavioral findings (330 participants) rest on data in the authors' GitHub repository. Both are listed in `data_in`.
- **Possible discrepancy:** the README says the published analyses used data without the defacing applied to this release, so small numerical differences are possible. This is not in the match file.

`papers/match/openneuro-ds006012.yaml` passes validation. I did not open or download any data files.

## End of run

6 turns, 0 minutes, $0.26 at API prices, result: success.
