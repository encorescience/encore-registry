# schoppik-2017 · author-revise-3 · run 52106655464

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/schoppik-2017/verifier-3-report.md; ls -R entries/schoppik-2017 | head -60; ls transcripts/schoppik-2017; wc docs/protocol.md entries/schoppik-2017/*
```

```
Sun Dec 27 12:19:33 UTC 2026
# Verifier report, round 3: Schoppik et al. 2017

The claims file has 32 claims. The attempt record gives 23 reproduced, 1 not reproduced and 8 blocked. One outcome carries a `proposed` change, and I reviewed only that one.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| text-ascending-only | blocked (`metadata_insufficient`) | **Agree** | – | The 27 and 0 count what was traced (cells 27, 28). The raw stacks show untraced caudal fibres at several crossings (cells 29, 30). The images do not settle whose fibres they are, and no file names the two bifurcated neurons. The data can neither confirm nor contradict 25 and 2. |

## Checks behind the agreement

**Numbers derive from the data**
- **Traces (cell 27):** the largest caudal run is 37 µm and the smallest rostral run is 100 µm. No cell passes the 50 µm limit. No table description mentions a descending or bifurcated axon.
- **`.traces` files (cell 28):** the paths of all 33 tracings lie on the `processed.mat` traces, so they hold no extra branch.
- **Raw stacks (cell 29):** 25 of the 27 cells have one. At 8 µm depth, four stacks reach 2 noise units: cells 4 (3.1), 15 (3.6), 16 (2.7), and 18 and 19 at 5 dpf (2.3). Cells 8 and 17 pass only at 10 µm. These match the table in cell 32 and the record.

**What I see in the pictures**
- **Cell 15, 4 dpf (cells 29, 30):** an untraced fibre meets the axon at the elbow and runs caudally for about 45 µm. It then turns to the side. A short stub remains at 8 dpf.
- **Cells 4 and 16 (cell 30):** a caudal fibre continues from the elbow, and other processes join it. Its owner is unclear, as stated.
- **Cells 18 and 19, 8 dpf (cell 30):** a bright fibre runs caudally from a spot just above the crossing. Its owner is unclear, as stated.
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
find entries/schoppik-2017 -name '*.yaml' -o -name '*.yml' -o -name '*.md' | xargs wc; cat entries/schoppik-2017/README.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c375351d-60d4-48b5-ae6c-7a4c6a2538cf/tool-results/bxsnd0wsy.txt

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
56  720 4348 entries/schoppik-2017/README.md
  22  113  889 entries/schoppik-2017/entry.yaml
  78  833 5237 total
# Schoppik et al. (2017) from Zenodo record 3372782

Tests the findings of [Schoppik et al. (2017)](https://doi.org/10.1523/jneurosci.1711-17.2017) that
can be tested on [Zenodo record 3372782](https://doi.org/10.5281/zenodo.3372782), which holds traced
vestibular neurons of larval zebrafish, eye rotations during body tilts before and after ablation, eye
rotations evoked by channelrhodopsin, and the authors' MATLAB code.

| Claim | Outcome |
|---|---|
| 23 of 27 traced vestibular neurons project to nIV | Reproduced |
| 25 of 27 have only an ascending axon, 2 also descend | Not reproduced (27 and 0 in the traces). A change to blocked is proposed, since the images show a branch that was not traced |
| The projection to nIV is stable from 5 to 11 dpf | Reproduced |
| Ablating the neurons removes the vestibulo-ocular reflex (gain down 94.5%) | Reproduced |
| The remaining gain is the same nose-up and nose-down | Reproduced |
| Facial nucleus lesions do not change gain or range (two claims) | Reproduced (six fish, weak tests) |
| Nitroreductase and KillerRed ablation impair the reflex (two claims) | Reproduced |
| Light on channelrhodopsin fish turns the eyes down | Reproduced, on an assumption |
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/roles `claims`/,$p' docs/protocol.md | head -c 28000
```

```
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/roles `claims`/,$p' docs/protocol.md | tail -c +28001
```

````
at
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
[... 328 more lines not kept]
````

**Agent calls Bash**

```bash
wc attempts/schoppik-2017-01.yaml; grep -n "proposed\|ascending\|^[a-z]\|traced\|stack" attempts/schoppik-2017-01.yaml | cut -c1-260; cat tools/entry.py | head -80; git status --short
```

```
1240 12249 78964 attempts/schoppik-2017-01.yaml
1:schema_version: 3
2:id: schoppik-2017-01
3:datasets:
9:paper: doi:10.1523/jneurosci.1711-17.2017
10:date: 2026-12-27
11:entry: schoppik-2017
12:provenance:
23:outcomes:
27:  notes: The record has no count and not the stacks of Figure 1. lesion.tar.gz holds two-photon stacks
31:    count and stacks are the main block. The stacks that are there also lack the metadata to set the
37:  notes: The two-colour stacks of Tg(-6.7FRhcrtR:gal4VP16);Tg(UAS-KillerRed);Tg(isl1:GFP) fish are not
48:    stacks. The distance from trace to nearest nIV soma does not separate the classes (0.6 to 11.1 micrometres
52:  - The class of each neuron is taken from the authors' table (column `4?`). The stacks were not classed
58:- claim: text-ascending-only
61:  output: claim:text-ascending-only
63:    along the midline by more than 37 micrometres, so in the traces 27 have only an ascending axon and
65:    added descending branch of 75 micrometres in all 33 tracings. The raw stacks show that the tracing
67:    stack. In that of cell 15 (4 dpf) an untraced fibre leaves the axon at the elbow and runs caudally
68:    for about 40 micrometres. Untraced fibres are also joined to the axons of cells 4 and 16, where
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/schoppik-2017/reproduce_schoppik_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i in (0,1) or 24<=i<=34 or i>=len(nb['cells'])-3:
        print('=====',i,c['cell_type'],c.get('id'));print(s)
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('--out',o['output_type'],''.join(t)[:5000])
    else:
        print('=====',i,c['cell_type'],s[:90].replace('\n',' | '))
E
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c375351d-60d4-48b5-ae6c-7a4c6a2538cf/tool-results/b46qsg7h4.txt

Preview (first 2KB):
===== 0 markdown c000
# Reproducing Schoppik et al. (2017) from Zenodo record 3372782

Paper: Schoppik D et al. (2017). Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to
Extraocular Motoneuron Pools. *Journal of Neuroscience*.
[doi:10.1523/jneurosci.1711-17.2017](https://doi.org/10.1523/jneurosci.1711-17.2017). The claims
file was written from the full text in PubMed Central (PMC5700419), main text, Methods and legends;
the figures and movies were not seen.

Dataset: [Zenodo record 3372782](https://doi.org/10.5281/zenodo.3372782). The paper cites no version.
This record is the only version of its concept (3372781), so it is the one pinned. It holds four
archives (anatomy, behavior, chr2, lesion), the authors' MATLAB code and a README. All files are read
over HTTP and nothing is saved. The MD5 of each is checked below. The code is part of the record. It is
used for the lists of fish in each figure, for the model's rate function (`ratefn.mat`) and as a
variant of the analysis.

[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/b46qsg7h4.txt); grep -n "===== " $f | cut -c1-140; tail -c +2000 $f | head -c 26000
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c375351d-60d4-48b5-ae6c-7a4c6a2538cf/tool-results/bivuu01ha.txt

Preview (first 2KB):
1:===== 0 markdown c000
54:===== 1 code c001
73:===== 2 markdown ## Data check |  | Each check of the description against the values is stated under its output
74:===== 3 code print("MD5 of every file against the record's list:") | for key, (size, md5) in s.FILES.item
75:===== 4 markdown Every file matches its MD5. The README names the files. It does not describe the columns o
76:===== 5 code groups = {"vestibular lesion, before": s.VN_PRE, "vestibular lesion, after": s.VN_POST, "f
77:===== 6 code # The KillerRed experiment: the column that says whether a recording is a baseline, and th
78:===== 7 code # The table's velocity by step phase, and whether the eye follows it. | table = np.mean([rec
79:===== 8 markdown The KillerRed fish and their siblings are marked 0 ("none or baseline") in the manipulatio
80:===== 9 markdown ### Direction of the tilts and sign of the eye angle |  | Figure 7A's legend says that positiv
81:===== 10 code video = tilt["tilt_video"] | turn, raw = video["rotation"], video["raw"][:len(video["rotatio
82:===== 11 markdown A positive angle is a counterclockwise turn in the picture, with the nose to the left, and
83:===== 12 code # Recordings deposited twice: identical files, and identical first trials. | from collection
84:===== 13 code # What a search of every file name and of the three tables finds for the parts of the pape
85:===== 14 code # The two-photon stacks of lesion.tar.gz: one channel each, shown as maximum projections o
86:===== 15 markdown These stacks show the labeled neurons on both sides, bundles crossing the midline and the 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/b46qsg7h4.txt); tail -c +28000 $f
```

```
n falls from 4.46 to 0.22 degrees, by 95%, 
===== 79 markdown ### text-no-vertical-component |  | > The light-evoked eye rotation has no systematic vertical
===== 80 code owner = {n: int(i) for n, i in zip(cdb.filenum, cdb.ID)} | rows = [] | for name, v in light["v
===== 81 code print("The measures on videos made from a still picture of each fish's eye, moved by a kno
===== 82 markdown **Result: reproduced.** The made-up videos show which measure to trust. The rigid shift re
===== 83 markdown ### fig7c-panneuronal-eyes-down |  | > With channelrhodopsin in all neurons, light on the regi
===== 84 code pan = pd.DataFrame([{"recording": i, "fish": tdb.Directory[i], **s.light_response(s.light_
===== 85 markdown **Result: reproduced.** All six fish rotate the eyes down (positive, see "Direction of the
===== 86 markdown ### text-panneuronal-smaller |  | > The downward rotation evoked by activating all neurons is 
===== 87 code for keep in (202, 203): |     one = pan[(pan.recording != (203 if keep == 202 else 202))] |   
===== 88 markdown **Result: reproduced.** The six pan-neuronal fish have a median peak of 1.33 degrees again
===== 89 markdown ### fig7d-sparse-activation |  | > Light evokes a significant downward eye movement in 10 of t
===== 90 code box = anat["intensities"].copy() | box.columns = ["ID", "image", "xsize", "ysize", "xpos", "
===== 91 code print("Fish 120 and 123: type and brightness in the table, and their responses") | print(box
===== 92 markdown The table calls fish 120 sparse and fish 123 full. The authors' code makes fish 120 full a
===== 93 code for fixed in (True, False): |     x = as_drawn(fixed); x = x[x.type == 2] |     print(("Types 
===== 94 code # Does the response sit at the trial start? The 200 ms difference there against the same a
===== 95 markdown **Result: reproduced.** Of 12 sparse fish, 9 (signed rank) or 10 (rank sum) respond signif
===== 96 markdown ### fig7d-mlf-predicts-response |  | > Across the 27 sparsely labeled fish, the fluor
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '10,110p;565,760p' attempts/schoppik-2017-01.yaml
```

```
date: 2026-12-27
entry: schoppik-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52064712132
outcomes:
- claim: fig1-labeled-population
  outcome: blocked
  blocked_by: data_missing
  notes: The record has no count and not the stacks of Figure 1. lesion.tar.gz holds two-photon stacks
    of the labeled neurons on both sides before ablation. They have one channel, so in fish with isl1:GFP
    the facial motoneurons cannot be told from the labeled neurons, and in fish without it nothing marks
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '985,1240p' attempts/schoppik-2017-01.yaml; ls -la executed executed/schoppik-2017 2>&1; grep -n "ascending-only" -A25 claims/schoppik-2017.yaml
```

```
reason: Blocked (data_missing). No counts or images at 144 hpf.
    response: No change.
  - claim: text-early-nitroreductase-swim-bladder
    agrees: true
    outcome: blocked
    reason: Blocked (data_missing). Same as fig9-early-laser-ablation-swim-bladder.
    response: No change.
  - claim: text-late-ablation-swim-bladder-normal
    agrees: true
    outcome: reproduced
    reason: I see a bladder in all 17 laser-lesioned, 5 nfsb and 5 KillerRed fish in the cell 43 images.
      The contrast ratio has no uninflated control, and the verdict rests on looking at the images,
      taken shortly before the post-ablation recordings (problem 16).
    response: No change. The conclusion, which was removed from the verifier's copy, says both.
- date: '2026-12-27'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 2. The full executed notebook with the conclusions and the summary, the helper module,
    the attempt record, the README, the claims file and the paper's full text. Its report is transcripts/schoppik-2017/verifier-2-report.md.
    It agrees with 31 of 32 outcomes. It names two places where the wording of the claims file on the
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/schoppik-2017/reproduce_schoppik_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 23<=i<=33:
        print('=====',i,c['cell_type'],c.get('id'),c['metadata'].get('tags'));print(s)
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('--out',o['output_type'],''.join(t)[:3500])
E
```

```
===== 23 markdown c019 None
## Anatomy

### fig2-majority-project-to-niv

> Of 27 singly labeled vestibular neurons, 23 have a collateral to nIV (nose-up/eyes-down type) and
> the other 4 project exclusively to nIII.
===== 24 code c020 ['claim:fig2-majority-project-to-niv']
traces = anat["traceDB"].rename(columns={"4?": "nIV"})
per_cell = traces.groupby("CellID").nIV.agg(["min", "max", "size"])
assert (per_cell["min"] == per_cell["max"]).all()
print("Traced cells:", len(per_cell), "in", traces.Stack.nunique(), "tracings; from", traces["ConfocDB ID"].nunique(), "confocal records")
print("With a collateral to nIV (column `4?` = 1):", int(per_cell["max"].sum()), "; without:", int((per_cell["max"] == 0).sum()), "cells", per_cell.index[per_cell["max"] == 0].tolist())
cells = anat["cells"]
assert all(per_cell["max"][c["cell"]] == c["nIV"] for c in cells)
print("processed.mat gives every cell the same class.")
rows = []
for c in cells:
    d4 = np.linalg.norm(c["trace"][:, None] - c["nIV_pts"][None], axis=2).min() if len(c["nIV_pts"]) else np.nan
    rows.append({"cell": c["cell"], "age": c["age"], "nIV": c["nIV"], "trace points": len(c["trace"]), "nearest nIV soma (um)": d4,
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/schoppik-2017; grep -n -i "descend\|untraced\|c099\|c101\|bifurc\|24 and 25\|raw stack\|_01\b\|\.traces" reproduce_schoppik_2017.ipynb schoppik.py | cut -c1-260; cat ../../questions/schoppik-2017.yaml; grep -n -i "unambig" -r ../../paper | cut -c1-900; cat ../../executed/schoppik-2017/.clean-run.json ../../executed/schoppik-2017/result.json
```

```
reproduce_schoppik_2017.ipynb:647:    "> Of the 27 labeled neurons, 25 have only an ascending axon, and 2 have a bifurcated axon that both\n",
reproduce_schoppik_2017.ipynb:648:    "> ascends and descends along the MLF.\n",
reproduce_schoppik_2017.ipynb:650:    "No column says whether an axon bifurcates, so it is read from the traced points. x runs from rostral\n",
reproduce_schoppik_2017.ipynb:652:    "along it. A descending branch would run caudally along the midline from the crossing.\n",
reproduce_schoppik_2017.ipynb:655:    "below are this attempt's own. They are tested on traces to which a descending branch was added. The traces are\n",
reproduce_schoppik_2017.ipynb:656:    "also compared with the paths of the 34 deposited `.traces` files, which could hold branches that never\n",
reproduce_schoppik_2017.ipynb:657:    "reached `processed.mat`, and all are drawn. A branch that was never traced can only be seen in the images, so the raw stacks\n",
reproduce_schoppik_2017.ipynb:691:    "print(\"Rows whose description mentions a descending or bifurcated axon:\", int(notes.str.contains(\"descend|bifurc\", case=False).sum()))\n",
reproduce_schoppik_2017.ipynb:692:    "print(\"\\nThe same measure on the 33 traces with a descending branch added at the crossing, 10 um past the midline:\")\n",
reproduce_schoppik_2017.ipynb:711:    "# The paths of the .traces files, laid on the traces of processed.mat.\n",
reproduce_schoppik_2017.ipynb:732:    "name_of = lambda k: re.sub(r\"(\\.traces)+$\", \"\", k.split(\"/\")[-1])\n",
reproduce_schoppik_2017.ipynb:748:    "axon = np.vstack(anat[\"traces\"][\"anatomy/c013/c013 process.traces.traces\"])\n",
reproduce_schoppik_2017.ipynb:749:    "print(\"The axon of cell 1 has a file of its own (c013 process), in another view: x\", axon[:, 0].min().round(), \"to\", axon[:, 0].max().round(), \"um, y\", axon[:, 1].min().round(), \"to\", axon[:, 1].max().round(), \"u
reproduce_schoppik_2017.ipynb:750:    "print(\"   its paths, start to end al
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 215,475p entries/schoppik-2017/schoppik.py; python3 - <<'E'
import json
nb=json.load(open('executed/schoppik-2017/reproduce_schoppik_2017.ipynb'))
c=nb['cells'][29]
for o in c['outputs']:
    if 'text' in o: print(''.join(o['text'])[-1500:])
print(''.join(nb['cells'][1]['source']))
for o in nb['cells'][1]['outputs']: print(''.join(o.get('text',''))[:3000])
E
grep -n "c099\|c101" -r executed/schoppik-2017/*.ipynb | cut -c1-600
```

```
def _behavior(name, member, tar, store):
    base = name.split("/")[-1]
    if base.endswith(".mat"):
        data = tar.extractfile(member).read()
        with h5py.File(io.BytesIO(data)) as f:
            rec = {k: _value(v) for k, v in f["data"].items() if k in KEEP}
        store.setdefault("recordings", {})[int(base[:4])] = rec
        return hashlib.md5(data).hexdigest()
    if base.endswith(".csv"):
        store["table"] = pd.read_csv(io.BytesIO(tar.extractfile(member).read()))
        return ""
    if base.endswith(".dlm") and base[:-4] in RAW_TILTS + (TILT_VIDEO,):
        data = tar.extractfile(member).read()
        # columns 1 table position, 3 accelerometer, 4 eye angle, 6 step counter
        raw = pd.read_csv(io.BytesIO(data), sep="\t", header=None, usecols=[0, 2, 3, 5]).to_numpy(float)
        if base[:-4] == TILT_VIDEO:
            store.setdefault("tilt_video", {})["raw"] = raw
        else:
            cut = np.flatnonzero(np.diff(raw[:, 3]))[:25]
            store.setdefault("table_position", {})[base] = np.array(
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 95,214p entries/schoppik-2017/schoppik.py; grep -n "FILES = " -A14 entries/schoppik-2017/schoppik.py; ls executed/schoppik-2017/.venv/bin | head -30
```

```
Sun Dec 27 12:20:03 UTC 2026
             "130820 10.40.05", "130821 10.25.54", "130821 10.52.02", "130821 11.17.58", "130821 11.43.25",
             "130821 12.11.17", "130821 12.49.25")
TILT_VIDEO = "130626 17.26.28"   # the eye during a whole tilt sequence, with its raw file
TILT_VIDEO_EYE = (47, 53)        # row and column of the eye's centre in it, read off a frame
RAW_LIGHT_DATES = ("130320", "130506", "130507", "130521")


# ---------------------------------------------------------------- streaming

class TarStream(io.RawIOBase):
    """Decompressed bytes of a remote .tar.gz, fetched as parallel 32 MB ranges, with a running MD5."""

    def __init__(self, key, connections=12, chunk=2 ** 25):
        self.fs = fsspec.filesystem("http", block_size=2 ** 20)
        self.url, self.size, self.chunk, self.n = URL % key, FILES[key][0], chunk, connections
        self.pool, self.queue, self.next = ThreadPoolExecutor(connections), deque(), 0
        self.md5, self.buf = hashlib.md5(), memoryview(b"")
        self.inflate = isal_zlib.decompressobj(31)
        self._fill()
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/look.py <<'E'
import sys,io,tarfile,pickle
sys.path.insert(0,'entries/schoppik-2017')
import numpy as np, tifffile, schoppik as s
keep={}
st=s.TarStream("anatomy.tar.gz",14)
with tarfile.open(fileobj=io.BufferedReader(st,2**22),mode="r|",bufsize=2**20) as tar:
    for m in tar:
        b=m.name.split('/')[-1]
        if '/c099' in m.name or '/c101' in m.name:
            print(m.name,m.size,flush=True)
            if '@' in m.name: continue
            d=tar.extractfile(m).read(); keep[m.name]=d
            if b.endswith('.tif'):
                t=tifffile.TiffFile(io.BytesIO(d)); 
                for q in t.series:
                    a=q.asarray(); print(q.axes,a.shape,a.dtype,a.min(),a.max(),len(np.unique(a)),np.unique(a)[:20],(a>0).mean(),np.count_nonzero(a))
                print(t.imagej_metadata, t.pages[0].tags.get('ImageDescription'))
pickle.dump(keep,open(sys.argv[1],'wb'))
E
time executed/schoppik-2017/.venv/bin/python $TMPDIR/w/look.py $TMPDIR/w/k.pkl; date -u
```

```
./anatomy/c099 0
Traceback (most recent call last):
  File "/tmp/claude-1001/w/look.py", line 12, in <module>
    d=tar.extractfile(m).read(); keep[m.name]=d
      ^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'read'

real	3m14.157s
user	0m24.740s
sys	0m9.438s
Sun Dec 27 12:23:23 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/look.py <<'E'
import sys,io,os,tarfile,pickle,time
sys.path.insert(0,'entries/schoppik-2017')
import numpy as np, tifffile, schoppik as s
t0=time.time(); keep={}; seen=False
st=s.TarStream("anatomy.tar.gz",14)
with tarfile.open(fileobj=io.BufferedReader(st,2**22),mode="r|",bufsize=2**20) as tar:
    for m in tar:
        want='/c099/' in m.name or '/c101/' in m.name
        if want and m.isfile():
            print(m.name,m.size,round(time.time()-t0),flush=True)
            keep[m.name]=tar.extractfile(m).read()
            pickle.dump(keep,open(sys.argv[1],'wb'))
        have=[k for k in keep if '@' not in k and '/._' not in k]
        if len(have)==8: break
for k,d in keep.items():
    if k.endswith('.tif') and '/._' not in k and '@' not in k:
        t=tifffile.TiffFile(io.BytesIO(d))
        for q in t.series:
            a=q.asarray(); print(k,q.axes,a.shape,a.dtype,a.min(),a.max(),'nuniq',len(np.unique(a)),np.unique(a)[:12],'nonzero',np.count_nonzero(a),(a>0).mean())
        print(str(t.imagej_metadata)[:600])
sys.stdout.flush(); os._exit(0)
E
time executed/schoppik-2017/.venv/bin/python $TMPDIR/w/look.py $TMPDIR/w/k.pkl; date -u
```

**Agent calls Bash**

```bash
sed -n '340,370p' attempts/schoppik-2017-01.yaml; grep -n "A failure to\|not_reproduced\|proposed\|output" tools/entry.py | head -40; grep -n "text-sparse-fish-niv" entries/schoppik-2017/reproduce_schoppik_2017.ipynb; grep -n "proposed" -r tools/*.py schemas 2>/dev/null | head; git log --oneline -3; grep -n "claims-check\|verifier-3\|revise-3" -r .github/workflows/attempt.yml | head
```

```
./anatomy/c099/c099 ROI List.xls 4922 306
./anatomy/c099/c099.RoiSet.zip 25885 306
./anatomy/c099/c099.tif 96751855 306
./anatomy/c099/c099.traces 12471 307
./anatomy/c101/c101 ROI List.xls 4813 307
./anatomy/c101/c101 RoiSet.zip 25262 307
./anatomy/c101/c101.tif 56045303 308
./anatomy/c101/c101.traces 12290 308
./anatomy/c099/c099.tif ZYX (164, 768, 768) uint8 0 255 nuniq 2 [  0 255] nonzero 705 7.288242743267277e-06
{'ImageJ': '1.47n', 'images': 164, 'slices': 164, 'loop': False}
./anatomy/c101/c101.tif ZYX (95, 768, 768) uint8 0 255 nuniq 2 [  0 255] nonzero 646 1.1528862847222222e-05
{'ImageJ': '1.47n', 'images': 95, 'slices': 95, 'loop': False}

real	5m11.382s
user	0m25.476s
sys	0m9.750s
Sun Dec 27 12:28:52 UTC 2026
```

```
for the authors. Which fish does the Discussion compare with?
  deviations:
  - The authors' accepted trials are used as they are in the files.
  - Assumed that the comparison is with the fish of Figure 7B, the claims file's main reading, because
    they are shown beside the pan-neuronal fish for the same flash. Reading (b) would give partially
    reproduced.
  assumed: true
- claim: text-sparse-fish-niv-collaterals
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The files give 27 fish, 12 of them with expression in vestibular neurons (type 2 after the
    changes made in the deposited crunchChr2.m; 13 in the table as deposited), which confirms the first
    two counts. Whether each of the 12 has collaterals to nIV is not recorded. Only fish 126 also has
    a traced neuron, with a collateral. The projection images of the 12 fish are shown in the notebook.
    A projection in the MLF is seen in 9 and none can be made out in fish 52, 54 and 117. The images
    have one channel and are summed over depth. In fish 124 and 126 paired cell clusters that look like
    motor nuclei are visible, and in the other ten nothing marks nIV, so whether a branch ends there
    cannot be read from them.
- claim: fig7d-sparse-activation
  outcome: reproduced
[... 66 more lines not kept]
```

**Agent**

Both files are binary (0 and 255), with only about 700 lit voxels each, so they aren't raw stacks. I kept the bytes, so I can check whether they're masks of the tracing without another download.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/m.py <<'E'
import sys,io,pickle
sys.path.insert(0,'entries/schoppik-2017')
import numpy as np,tifffile,schoppik as s
from scipy.spatial import cKDTree
k=pickle.load(open(sys.argv[1],'rb'))
for f in('c099','c101'):
    a=tifffile.TiffFile(io.BytesIO(k[f'./anatomy/{f}/{f}.tif'])).asarray()
    p=np.vstack(s._trace_paths(k[f'./anatomy/{f}/{f}.traces'],'xyz')).astype(int)
    v=np.argwhere(a)[:,::-1]
    print(f,'path pts',len(p),'uniq',len(np.unique(p,axis=0)),'on trace',np.mean([a[z,y,x]>0 for x,y,z in p]))
    d=cKDTree(p).query(v)[0]; print(' mask vox',len(v),'exact',(d==0).sum(),'max d',d.max(), p.min(0),p.max(0),v.min(0),v.max(0))
E
time executed/schoppik-2017/.venv/bin/python $TMPDIR/w/m.py $TMPDIR/w/k.pkl; sed -n '425,475p' tools/entry.py; python tools/entry.py --help | head -30; nproc
```

```
c099 path pts 714 uniq 705 on trace 1.0
 mask vox 705 exact 705 max d 0.0 [154 280  39] [540 486 116] [154 280  39] [540 486 116]
c101 path pts 684 uniq 646 on trace 1.0
 mask vox 646 exact 646 max d 0.0 [170 265   0] [566 459  57] [170 265   0] [566 459  57]

real	0m1.870s
user	0m2.240s
sys	0m0.250s
        for rnd in (attempt.get("verifications") or [])[1:]:
            for r in rnd["results"]:
                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
        kinds = lookup(kinds_by_target, attempt) or {}
        for outcome in attempt.get("outcomes", []):
            # A claim on data in another archive names where they are, so it is never blocked for missing data,
            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
            # claims file is shared, and an earlier attempt may predate the claim's `elsewhere`.
            if kinds.get(outcome.get("claim")) == "elsewhere" and path == mine[-1]:
                if outcome.get("blocked_by") == "data_missing":
                    report.error(where, f"claim {outcome.get('claim')!r} has its data in another archive "
                                        "(`elsewhere`); test it there, or block it for the reason it cannot be "
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json,re
R=''
def sub(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
# helper
p=R+'entries/schoppik-2017/schoppik.py'; t=open(p).read()
t=sub(t,'''    if base.endswith(".traces"):
        data = tar''','''    if base in ("c099.tif", "c101.tif"):   # the only images in the folders of cells 24 and 25
        data = tar.extractfile(member).read()
        image = tifffile.TiffFile(io.BytesIO(data)).asarray()
        store.setdefault("masks", {})[base] = {"shape": image.shape, "values": np.unique(image), "lit": np.argwhere(image)[:, ::-1]}
        return hashlib.md5(data).hexdigest()
    if base.endswith(".traces"):
        data = tar''')
t=sub(t,'Cells 24 (c099) and 25 (c101) have no raw stack.','Cells 24 (c099) and 25 (c101) have no raw stack, only a mask of the tracing.')
open(p,'w').write(t)
# notebook
p=R+'entries/schoppik-2017/reproduce_schoppik_2017.ipynb'; raw=open(p).read(); nb=json.loads(raw)
dump=lambda n:json.dumps(n,indent=1,ensure_ascii=False)+'\n'
assert dump(nb)==raw,'roundtrip'
C={c['id']:c for c in nb['cells']}
def ed(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs: s=sub(s,a,b)
    C[i]['source']=s.splitlines(True)
ed('c000',('| text-ascending-only | tested |','| text-ascending-only | examined, blocked, metadata insufficient |'))
ed('c022',('### text-ascending-only\n','### text-ascending-only (blocked): what the traces and the images show\n'))
ed('c023b',('''if n.split("/")[-1].startswith(folder)])
''','''if n.split("/")[-1].startswith(folder)])
    mask, drawn = anat["masks"][folder + ".tif"], np.unique(np.vstack(voxels[folder + ".traces"]).astype(int), axis=0)
    shared = len(set(map(tuple, mask["lit"].tolist())) & set(map(tuple, drawn.tolist())))
    print(f"      {folder}.tif: shape {mask['shape']}, values {mask['values'].tolist()}, {len(mask['lit'])} voxels not zero; {folder}.traces has {len(drawn)} voxels, {shared} of them the same")
'''))
s=''.join(C['c024']['source'])
s=sub(s,s[:s.index('*Traces.*')],'''**Result: blocked (metadata insufficient).** The traces give 27 and 0, but the images show that this counts what was traced and not
what the neurons have, and nothing in the record says which two neurons the authors counted as bifurcated.

''')
s=sub(s,'turns to the side and leaves the stack. No other process is seen to join it. At 8 dpf a stub of about 12 micrometres is left. This is a descending branch as far as the image can show |',
 'turns to the side and leaves the stack. No other process is seen to join it. At 8 dpf a stub of about 12 micrometres is left. This is a probable branch, not a proven one. Since the fibre turns to the side, it could be the axon of a second neuron that reaches the midline and joins this one, and within 6 micrometres of depth its level is 1.7, under the limit of 2 |')
s=sub(s,'| 24, 25 | No raw stack in the record |','| 24, 25 | No raw stack in the record. The one image in each folder, `c099.tif` and `c101.tif`, is a mask of the tracing, with the same voxels as the `.traces` file |')
s=sub(s,s[s.index('*What follows.*'):],'''"Nothing joined" has a narrow meaning. The measure looks only at the elbow, within 6 to 10 micrometres of its depth and 30 micrometres
caudally, so a branch that leaves the axon elsewhere would be missed. Unlike the measure on the traces, it was not tested on a known or
added branch.

*What follows.* At least one of the 27 neurons probably has a caudal branch that the tracing left out, so 27 and 0 is no evidence
against the paper's 25 and 2. The images do not confirm those numbers either. One cell shows a probable branch, four or five more are
open, and two have no image. No description in the table says which two neurons are the bifurcated ones, so the data can neither
confirm nor contradict 25 and 2. In the traces every neuron only ascends, and near the elbow the images of most cells show no other
fibre joined, within the limits just given.

The Methods say that neurons were included only "if their axon could be traced unambiguously throughout its entirety to a distinct cell
body". A branch left out of a trace does not fit that. Two questions for the authors follow. Which two cells have the bifurcated axon,
and were the descending branches traced?''')
C['c024']['source']=s.splitlines(True)
ed('c111',
 ('| text-ascending-only | not reproduced, change to blocked proposed | 27 and 0 in the traces (25 and 2); an untraced descending fibre at cell 15 |',
  '| text-ascending-only | blocked, metadata insufficient | 27 and 0 in the traces (25 and 2), a probable untraced branch at cell 15, the two neurons not named |'),
 ('A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.\n\n',''),
 ('The raw stack of cell 15 has a caudal\n  branch that was not traced. Cells 24 and 25 have no raw stack.','The raw stack of cell 15 has a\n  probable caudal branch that was not traced. Cells 24 and 25 have no raw stack, only a mask of the tracing.'))
open(p,'w').write(dump(nb))
# readme
p=R+'entries/schoppik-2017/README.md'; t=open(p).read()
t=sub(t,'| 25 of 27 have only an ascending axon, 2 also descend | Not reproduced (27 and 0 in the traces). A change to blocked is proposed, since the images show a branch that was not traced |',
 '| 25 of 27 have only an ascending axon, 2 also descend | Blocked: metadata insufficient. The traces give 27 and 0, the images show a probable branch that was not traced, and nothing names the two neurons |')
t=sub(t,'''A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

''','')
t=sub(t,'that the traces leave out at least one descending branch, that','that the traces probably leave out a descending branch of cell 15, that')
open(p,'w').write(t)
# record
p=R+'attempts/schoppik-2017-01.yaml'; t=open(p).read()
i=t.index('- claim: text-ascending-only'); j=t.index('- claim: fig3-niv',i); b=t[i:j]
b=sub(b,'  outcome: not_reproduced\n','  outcome: blocked\n  blocked_by: metadata_insufficient\n')
b=b[:b.index('  proposed:')]
n0=b.index('  notes: '); n1=b.index('  deviations:')
import textwrap
def fold(key,s,ind='  '):
    assert ': ' not in s and ' #' not in s,s
    return textwrap.fill(key+': '+s,100,initial_indent=ind,subsequent_indent=ind+'  ',break_long_words=False,break_on_hyphens=False)+'\n'
b=b[:n0]+fold('notes',"""The counts of 27 and 0 describe what was traced and not what the neurons have, and no column, note or file says which two neurons the authors counted as bifurcated, so neither 25 nor 2 can be confirmed or contradicted. All 27 traces ascend, by at least 100 micrometres from the midline crossing. None runs caudally along the midline by more than 37 micrometres, so in the traces 27 have only an ascending axon and none also descends. The measure finds an added descending branch of 75 micrometres in all 33 tracings. 25 of the 27 cells have a raw stack. In that of cell 15 (4 dpf) an untraced fibre meets the axon at the elbow and runs caudally for about 40 micrometres. It is a probable branch. It turns to the side and leaves the stack, so it could be the axon of a second neuron, and its joined level is 1.7 noise units within 6 micrometres of depth and 3.6 within 8. A stub is left at 8 dpf. Untraced fibres are also joined to the axons of cells 4 and 16, where another process joins them and they may belong to a second neuron, and one starts just above the crossing of cells 18 and 19 at 8 dpf. In 18 other cells nothing is joined within 8 micrometres of depth, and cells 8 and 17 are joined only when 10 are allowed. The process seen beside cell 26 in the image of fish 126 crosses the axon 34 micrometres away in depth and leads to another soma. Cells 24 and 25 have no raw stack, only a mask of the tracing (a second reason, data_missing). In the traces all neurons only ascend. For the images this is shown only near the elbow, since a branch that leaves the axon elsewhere would be missed. The Methods include a neuron only "if their axon could be traced unambiguously throughout its entirety to a distinct cell body", which a branch left out would not fit. Question for the authors. Which two cells have the bifurcated axon, and were the descending branches traced?""")+b[n1:]
b=sub(b,'''The measure and its limit of 2 noise units are this
    attempt's own.''','''The measure and its limit of 2 noise units are this
    attempt's own. It looks only at the elbow and was not tested on a known or added branch.''')
t=t[:i]+b+t[j:]
t=sub(t,'''The traces leave branches out. In the raw stack of cell 15 (c075, 4 dpf)
    an untraced fibre leaves the axon at its rostral turn and runs caudally for about 40 micrometres,
    and near''','''The traces probably leave a branch out. In the raw stack of cell 15 (c075,
    4 dpf) an untraced fibre meets the axon at its rostral turn and runs caudally for about 40 micrometres,
    and near''')
t=sub(t,'''Their folders hold the tracing, a mask of it and the outlines of the motoneurons.''','''Their folders hold the tracing, a mask of it and the outlines of the motoneurons. The masks, c099.tif
    and c101.tif, hold only 0 and 255, and their 705 and 646 voxels are those of the .traces files.''')
t=t.rstrip('\n')+'\n'+"""- date: '2026-12-27'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
"""+fold('reviewed',"Round 3. The one proposed change of outcome, text-ascending-only from not_reproduced to blocked (metadata_insufficient), and the analysis behind it in the executed notebook. Its report is transcripts/schoppik-2017/verifier-3-report.md. It agrees with the change and corrects the wording in four places.")+"""  results:
  - claim: text-ascending-only
    agrees: true
    outcome: blocked
"""+fold('reason',"""Agree. The 27 and 0 count what was traced (cells 27, 28). The raw stacks show untraced caudal fibres at several crossings (cells 29, 30). The images do not settle whose fibres they are, and no file names the two bifurcated neurons. The data can neither confirm nor contradict 25 and 2. The branch of cell 15 is stated too firmly, and "a probable branch" would be accurate. "Nothing joined" has a narrow meaning, since the measure looks only at the elbow and was not tested on a known or added branch. The files of cells 24 and 25 are not shown, and one printed line would settle whether they are masks. The Methods say neurons were included only if the axon "could be traced unambiguously throughout its entirety", and an omitted branch conflicts with that. None of these changes the outcome.""",'    ')+fold('response',"""The outcome is changed to blocked (metadata_insufficient) and the proposal removed. The branch of cell 15 is now called probable in the notebook, the README, the notes and the finding, with the reasons for doubt. The narrow meaning of "nothing joined" is stated, also where the text says that most neurons only ascend. The notebook now prints the shape and values of c099.tif and c101.tif. They hold only 0 and 255, and their 705 and 646 voxels are exactly those of the .traces files, so they are masks of the tracing and not raw stacks. The sentence of the Methods is quoted beside the questions to the authors.""",'    ')
open(p,'w').write(t)
E
python3 $TMPDIR/w/edit.py && git diff attempts entries/schoppik-2017/README.md && python tools/entry.py check entries/schoppik-2017
cat > $TMPDIR/w/cell.py <<'E'
import sys,io,pickle,json,tarfile
sys.path.insert(0,'entries/schoppik-2017')
import numpy as np,schoppik as s
k=pickle.load(open(sys.argv[1],'rb')); anat={}
class T:
    def extractfile(self,m): return io.BytesIO(k[m])
for n in k:
    if n.endswith(('.tif','.traces')): s._anatomy(n[2:],n,T(),anat)
voxels=anat['voxels']; data={"anatomy":{"members":[(n[2:],0,'') for n in k]}}
nb=json.load(open('entries/schoppik-2017/reproduce_schoppik_2017.ipynb'))
src=''.join(next(c for c in nb['cells'] if c['id']=='c023b')['source'])
exec(src[src.index('for k in (24, 25)'):src.index('def show')])
E
executed/schoppik-2017/.venv/bin/python $TMPDIR/w/cell.py $TMPDIR/w/k.pkl
grep -n "—\|rather" entries/schoppik-2017/README.md attempts/schoppik-2017-01.yaml entries/schoppik-2017/reproduce_schoppik_2017.ipynb | cut -c1-160
```

```
diff --git a/attempts/schoppik-2017-01.yaml b/attempts/schoppik-2017-01.yaml
index a210db42..2474d1f2 100644
--- a/attempts/schoppik-2017-01.yaml
+++ b/attempts/schoppik-2017-01.yaml
@@ -56,23 +56,31 @@ outcomes:
   - 23
   - 4
 - claim: text-ascending-only
-  outcome: not_reproduced
+  outcome: blocked
+  blocked_by: metadata_insufficient
   notebook: reproduce_schoppik_2017.ipynb
   output: claim:text-ascending-only
-  notes: All 27 traces ascend, by at least 100 micrometres from the midline crossing. None runs caudally
-    along the midline by more than 37 micrometres, so in the traces 27 have only an ascending axon and
-    none also descends, against 25 and 2, where the claim allows no tolerance. The measure finds an
-    added descending branch of 75 micrometres in all 33 tracings. The raw stacks show that the tracing
-    left branches out, so the traces are no evidence against the paper. 25 of the 27 cells have a raw
-    stack. In that of cell 15 (4 dpf) an untraced fibre leaves the axon at the elbow and runs caudally
-    for about 40 micrometres. Untraced fibres are also joined to the axons of cells 4 and 16, where
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/schoppik-2017-01.yaml'; t=open(p).read()
a="""The files of cells 24 and 25 are not shown, and one
      printed line would settle whether they are masks. The Methods say"""
assert a in t
t=t.replace(a,"""The files of cells 24 and 25 are not shown. One
      printed line would settle it. The Methods say""")
a="""The masks, c099.tif
    and c101.tif, hold only 0 and 255, and their 705 and 646 voxels are those of the .traces files. The other 25 cells
    have a raw stack, so these two tracings are the only ones that cannot be checked against an image."""
assert a in t
t=t.replace(a,"""The masks, c099.tif
    and c101.tif, hold only 0 and 255, and their 705 and 646 voxels are those of the .traces files.
    The other 25 cells have a raw stack, so these two tracings are the only ones that cannot be checked
    against an image.""")
open(p,'w').write(t)
E
cat entries/schoppik-2017/entry.yaml | tail -12; grep -n -i "not reproduced\|proposed" entries/schoppik-2017/README.md entries/schoppik-2017/reproduce_schoppik_2017.ipynb | cut -c1-200
date -u; time python tools/entry.py all entries/schoppik-2017 2>&1 | tail -15; date -u
```

```
python: "3.13"
notebooks:
- path: reproduce_schoppik_2017.ipynb
  title: Reproducing Schoppik et al. (2017) from Zenodo record 3372782
  runtime_minutes: 17
helpers:
- schoppik.py
related:
- id: zenodo:3372782/3372782
  relation: uses_data
- id: doi:10.1523/jneurosci.1711-17.2017
  relation: reproduces
entries/schoppik-2017/reproduce_schoppik_2017.ipynb:2375:    "  (rho 0.32 to 0.33, p 0.08 to 0.10), so that reading would give not reproduced. The slight fall along the plateau decides this.\n",
entries/schoppik-2017/reproduce_schoppik_2017.ipynb:2378:    "  threshold the output falls in the code's rule (not reproduced), and with each neuron's own sum it passes with the recorded profile and f
entries/schoppik-2017/reproduce_schoppik_2017.ipynb:2591:    "  recorded profile. With a cosine profile and one percentile pooled over all neurons, the saturation with inputs is not reproduced.\n",
Sun Dec 27 12:30:11 UTC 2026
Installed kernelspec registry-schoppik-2017 in executed/schoppik-2017/.venv/share/jupyter/kernels/registry-schoppik-2017
0 error(s)
pass  reproduce_schoppik_2017.ipynb  (1323 s)

[... 5 more lines not kept]
```

**Agent**

The run passed in 22 minutes. The last check is whether the executed numbers still match the conclusions, and whether the tree is clean apart from my edits.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('executed/schoppik-2017/reproduce_schoppik_2017.ipynb'))
out={}
for c in nb['cells']:
    if c['cell_type']=='code':
        out[c['id']]=''.join(''.join(o.get('text','')) for o in c['outputs'])
        assert not any(o['output_type']=='error' for o in c['outputs'])
print(out['c023b'][-1100:]); print(out['c109'][:1800])
a='\n'.join(out.values())
for n in ['0.0133','0.0142','0.0079','44.6','4.46','1.33','0.094','0.41','Largest caudal run along the midline: 37','smallest rostral run: 100','29 of 29','0.21']: print(n,n in a)
E
python tools/entry.py check entries/schoppik-2017
python3 -c "
import yaml,collections
d=yaml.safe_load(open('attempts/schoppik-2017-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']),[o['claim'] for o in d['outcomes'] if 'proposed' in o],len(d['verifications']))"
git diff --stat; git diff | grep '^+' | grep -c '—\|rather'; date -u
```

```
225.3        99.3           0.0           0.0            0.0
23                         c088 psam-gal4 and cyt inj islet.lsm                    7.1        24.4           0.2           0.5            1.0
26                                   c189 pSam inj islet 69.lsm                   34.0        16.2           0.5           0.9            1.5
27                             c272 PSAM INJ ISLET ATH5MRFP.tif                    4.2        11.4           0.0           0.0            0.0
Joined at 2 noise units or more within 6, 8 or 10 um of the axon's depth: ['4', '8', '15', '16', '17', '18 and 19']
Largest value of the other stacks: 1.5
Cells without a raw stack: [24, 25]
   cell 24: ['c099 ROI List.xls', 'c099.RoiSet.zip', 'c099.tif', 'c099.traces']
      c099.tif: shape (164, 768, 768), values [0, 255], 705 voxels not zero; c099.traces has 705 voxels, 705 of them the same
   cell 25: ['c101 ROI List.xls', 'c101 RoiSet.zip', 'c101.tif', 'c101.traces']
      c101.tif: shape (95, 768, 768), values [0, 255], 646 voxels not zero; c101.traces has 646 voxels, 646 of them the same

76 grids in 234 s
                                       reading            basal      window, bin  R2 without  R2 with  lower     30    180  wins      p    verdict
MAIN recorded tau 1.5 ms larger, mean x inputs  (a) presynaptic       step, 1 ms      0.3798   0.3710   True 0.1465 0.5166    29 0.0000 reproduced
MAIN recorded tau 1.5 ms larger, mean x inputs  (a) presynaptic  whole run, 1 ms      0.4601   0.4656  False 0.2075 0.6191    29 0.0000  partially
MAIN recorded tau 1.5 ms larger, mean x inputs  (a) presynaptic      step, 10 ms      0.7983   0.8049  False 0.6195 0.8879    29 0.0000  partially
MAIN recorded tau 1.5 ms larger, mean x inputs  (a) presynaptic whole run, 10 ms      0.8374   0.8584  False 0.7154 0.9185    29 0.0000  partially
MAIN recorded tau 1.5 ms larger, mean x inputs (b) postsynaptic       step, 1 ms      0.3798   0.3344   True 0.1329 0.4645    29 0.0000 reproduced
MAIN recor
[... 27 more lines not kept]
```

**Agent**

Round 3 is applied. One outcome changed and no proposals stand.

**Outcome changed**
- `text-ascending-only` goes from not reproduced to **blocked (`metadata_insufficient`)**. The verifier agreed with this, the only proposed change, so I removed `proposed`.

The record now stands at 23 reproduced, 0 not reproduced and 9 blocked. No other outcome was touched.

**Wording corrected after the verifier's report** (notebook and record, and the README where it applies)
- **Cell 15:** the untraced fibre is now called a probable branch, with the reasons for doubt. It could be a second neuron's axon.
- **"Nothing joined":** the text now says the measure looks only at the elbow and was not tested on a known branch. The statement that most neurons only ascend carries the same limit.
- **Cells 24 and 25:** the notebook now prints what `c099.tif` and `c101.tif` hold. They contain only 0 and 255, and their 705 and 646 lit voxels are exactly those of the `.traces` files. They are masks of the tracing, so the finding that these cells have no raw stack holds.
- **Inclusion rule:** the Methods sentence that axons had to be traceable "unambiguously throughout its entirety" is now quoted beside the questions to the authors.

I also removed the sentence "A failure to reproduce here may be a failure of this attempt" from the README and the notebook summary. The protocol asks for it only when an outcome is not or partially reproduced, and none is now.

**Record and run**
- Round 3 is recorded under `verifications` with one result for the claim reviewed.
- `python tools/entry.py all entries/schoppik-2017` passed with 0 errors; the notebook took 22 minutes. The main numbers I spot-checked in the new outputs match the conclusions.
- Nothing was committed or pushed.

## End of run

23 turns, 33 minutes, $1.36 at API prices, result: success.
