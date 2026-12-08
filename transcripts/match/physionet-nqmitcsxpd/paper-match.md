# physionet-nqmitcsxpd · paper-match · run 46480503084

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/physionet-nqmitcsxpd.yaml; sed -n '/## 1/,/## 2/p' docs/pipeline.md | head -80; ls paper/ | grep -i srep34468
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#\|^##" docs/pipeline.md | head -30; f=paper/10.1038-srep34468.txt; wc -l $f; head -40 $f; grep -n -i "physionet\|data avail\|available\|subjects\|participants\|recruited\|nqmitcsxpd\|neuroQWERTY\|MIT-CS" $f | head -40; python -c "
import json;d=json.load(open('targets/physionet.json'));
x=[e for e in (d if isinstance(d,list) else d.get('datasets',d.values())) if 'nqmitcsxpd' in json.dumps(e)];print(json.dumps(x,indent=1)[:3000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1038-srep34468.txt; sed -n 37,104p docs/pipeline.md; grep -n -i "physionet\|data avail\|subjects were\|participants\|recruited\|nqmitcsxpd\|neuroQWERTY\|MIT-CS\|early PD\|de novo" $f | head -30; python -c "
import json;d=json.load(open('targets/physionet.json'));
x=[e for e in (d if isinstance(d,list) else d.get('datasets',d.values())) if 'nqmitcsxpd' in json.dumps(e)];print(json.dumps(x,indent=1)[:2500])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'));
L=d if isinstance(d,list) else list(d.values())[-1]
L=[e for sub in (L if isinstance(L[0],list) else [L]) for e in sub]
e=[e for e in L if e.get('id')=='nqmitcsxpd'][0]
e=dict(e);fs=e.pop('files');print(json.dumps(e,indent=1)[:4000]);print(len(fs),[f['path'] for f in fs][:30])"; grep -n -i "data avail\|availab\|physionet" paper/10.1038-srep34468.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> papers/match/physionet-nqmitcsxpd.yaml <<'EOF'
  verdict: primary
  by: agent
  reason: The dataset holds keystroke logs from 85 subjects with and without PD, matching the paper's two cohorts (31 early PD and controls, 54 de novo PD and controls) whose typing hold times its findings rest on. The paper says it releases the datasets it used.
  evidence:
  - source: archive metadata
    quote: The neuroQWERTY MIT-CSXPD database contains keystroke logs collected from 85 subjects with and without parkinsons disease (PD).
  - source: Abstract
    quote: discriminated early PD groups from controls with an AUC = 0.81 (n = 42/43
  - source: Discussion
    quote: we are making the datasets used in this paper available to the research community.
EOF
python tools/paper_match.py validate papers/match/physionet-nqmitcsxpd.yaml
```

```
(Bash completed with no output)
```

**Agent**

I judged the one paper `primary`. The match file `papers/match/physionet-nqmitcsxpd.yaml` passes validation.

- **doi:10.1038/srep34468**, "Computer keyboard interaction as an indicator of early Parkinson's disease": **primary** (`by: agent`).
  - **Deciding evidence:** the archive describes the dataset as "keystroke logs collected from 85 subjects with and without parkinsons disease (PD)". The paper's findings rest on 85 subjects (42 PD, 43 controls), split into two cohorts of 31 and 54 that it analyses as two separate datasets. The dataset's files are also in two folders, and the one I saw is named `MIT-CS1PD`.
  - **Supporting evidence:** the Discussion says "we are making the datasets used in this paper available to the research community."

I kept the `checks` block the script wrote. I did not commit, as instructed.

## End of run

6 turns, 0 minutes, $0.21 at API prices, result: success.
