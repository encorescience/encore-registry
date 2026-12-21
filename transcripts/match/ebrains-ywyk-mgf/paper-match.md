# ebrains-ywyk-mgf · paper-match · run 50864684591

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
sed -n '1,/^## 2/p' docs/pipeline.md | head -150; cat papers/match/ebrains-ywyk-mgf.yaml; ls paper/ | grep -i 698542
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.64898-2026.01.08.698542.txt; wc -l $f; head -40 $f; grep -n -i -E "availab|ebrains|zenodo|doi.org|github|deposit|mice were|animals|17.2|n ?= ?[0-9]" $f | head -60; python3 -c "
import json;d=json.load(open('targets/ebrains.json'));
it=d if isinstance(d,list) else d.get('datasets',d.get('targets',list(d.values())))
for x in it:
  if 'ywyk' in json.dumps(x).lower(): print(json.dumps(x,indent=1)[:4000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.64898-2026.01.08.698542.txt; grep -n -i -E "data availab|ebrains|10.25493|resting-state fMRI|rs-fMRI|fMRI" $f | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.64898-2026.01.08.698542.txt; sed -n 1594,1604p $f; sed -n 1189,1200p $f; sed -n 1536,1541p $f; sed -n 2160,2170p $f
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> papers/match/ebrains-ywyk-mgf.yaml <<'EOF'
  verdict: partial
  by: agent
  reason: The dataset holds the paper's resting-state fMRI from 13 mice, so its functional connectivity, ICA network and lateralization findings can be tested on it. The atlas, ex vivo diffusion and in vivo MRS findings rest on other data, the atlas in two other EBRAINS datasets and the rest available on request.
  evidence:
  - source: archive metadata
    quote: resting-state functional magnetic resonance imaging (rs-fMRI) volumes acquired from 13 adult mice (6 male, 7 female) at 17.2 T under dexmedetomidine anesthesia
  - source: Methods
    quote: 13 mice scanned with rs-fMRI.
  - source: Data availability
    quote: of this study are available from the corresponding authors upon
  data_in:
  - EBRAINS:BCZD-T18
  - EBRAINS:2SN7-JH7
EOF
python tools/paper_match.py validate papers/match/ebrains-ywyk-mgf.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -rh -A2 "data_in:" papers/match/ | head -12; echo rc=$?
```

```
data_in:
  - Zenodo:18295485
--
  data_in:
  - DANDI:001278
  evidence:
--
  data_in:
  - DANDI:001344
  - DANDI:001346
--
  data_in:
rc=0
```

**Agent**

I gave the one paper the archive links to this dataset a verdict of **partial**. I wrote it to `papers/match/ebrains-ywyk-mgf.yaml` and it passes validation.

**doi:10.64898/2026.01.08.698542** (Sicardi et al., HypoAtlas at 17.2 T). The full text in `paper/` is the Nature Communications version, which has a different title from the preprint's.
- **What decided it:** the dataset holds only the paper's resting-state fMRI. The archive describes "rs-fMRI volumes acquired from 13 adult mice (6 male, 7 female) at 17.2 T", and the Methods use the same cohort: "13 mice scanned with rs-fMRI". The paper's functional connectivity, network and lateralization findings can be tested on this dataset.
- **What it does not hold:** the paper's other findings rest on other data.
  - The atlas template and segmentation are in two other EBRAINS datasets, which the paper's Data availability section names: EBRAINS:BCZD-T18 and EBRAINS:2SN7-JH7. I listed both under `data_in`.
  - The ex vivo diffusion and in vivo spectroscopy data are not deposited. The paper says they are "available from the corresponding authors upon request".

I kept the `checks` the script wrote and did not commit.

## End of run

7 turns, 0 minutes, $0.25 at API prices, result: success.
