# ramachandran-2026 · reconcile · run 49238646130

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "Repeat attempts" -A 80 docs/protocol.md | head -150
```

```
Mon Dec 14 07:56:05 UTC 2026
677:## Repeat attempts
678-
679-When a dataset changes after an attempt, for example after its owners fix
680-what an attempt found, or when the protocol changes, a new attempt tests the
681-dataset again. It is made blind: it is an attempt in its own right, not a
682-check of the one before it.
683-
684-- **Blind.** The author's runs (author, author-answers and each
685-  author-revise) see no earlier attempt on the dataset: not its record, entry,
686-  questions, transcripts or notes, and not the repository's history.
687-  `tools/blind.sh` takes them out of the checkout before each run and puts
688-  them back after it, and the run may not fetch the registry's website. The
689-  author keeps the claims file, unless the earlier attempt is deprecated and
690-  a reader wrote it again, and writes a new entry under the same name, a new
691-  notebook from scratch, and the record under the next number (`-02`). The
692-  verifiers see only this attempt, as always. Each finding is recorded as the
693-  attempt found it, with nothing about earlier attempts in its statement.
694-- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
695-  (`docs/agents/reconcile.md`), compares it with the attempt before it and
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/reconcile.md; tools/blind.sh audit ramachandran-2026; ls entries/ramachandran-2026 earlier-entry attempts | grep -i -e rama -e ipynb -e yaml -e :
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/ramachandran-2026-01.yaml; ls -la earlier-entry; git log --oneline -3 -- attempts/ramachandran-2026-01.yaml
```

```
schema_version: 3
id: ramachandran-2026-01
datasets:
- archive: dandi
  id: "001363"
  version: 0.260826.1943
  doi: 10.48324/dandi.001363/0.260826.1943
  relation: primary
paper: doi:10.1038/s41378-026-01391-1
date: 2026-12-09
entry: ramachandran-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
git log --format='%H %ad %s' -5 -- attempts/ramachandran-2026-01.yaml; git log --oneline | head -5; git log --format='%H %s' -5 -- entries/ramachandran-2026
```

```
803e10ecb4ed24a08097475dd1d7cb7734a4313c Mon Dec 14 07:49:30 2026 +0000 Agent run on ramachandran-2026: author-revise-2 (success)
803e10ec Agent run on ramachandran-2026: author-revise-2 (success)
803e10ecb4ed24a08097475dd1d7cb7734a4313c Agent run on ramachandran-2026: author-revise-2 (success)
```

**Agent calls Bash**

```bash
git rev-parse --is-shallow-repository; git remote -v; git show --stat HEAD | head -30
```

```
true
origin	https://github.com/encorescience/encore-registry (fetch)
origin	https://github.com/encorescience/encore-registry (push)
commit 803e10ecb4ed24a08097475dd1d7cb7734a4313c
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Mon Dec 14 07:49:30 2026 +0000

    Agent run on ramachandran-2026: author-revise-2 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/49232596609
    
    Account: verified

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |    22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |    40 +
 .github/workflows/attempt-sequence.yml             |   149 +
 .github/workflows/attempt.yml                      |    63 +
 .github/workflows/check.yml                        |   242 +
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^findings:/,$p' attempts/ramachandran-2026-02.yaml; cat entries/ramachandran-2026/entry.yaml; python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/ramachandran-2026-01.yaml'));b=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml'))
da={o['claim']:o['outcome'] for o in a['outcomes']};db={o['claim']:o['outcome'] for o in b['outcomes']}
print([c for c in da if c in db and da[c]!=db[c]], set(da)^set(db))
E
```

```
<persisted-output>
Output too large (47.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dc25037d-8e3e-4265-aee5-11c8dc2915af/tool-results/bqwknsne8.txt

Preview (first 2KB):
findings:
- kind: data_missing
  statement: The units tables hold spike times only. No waveforms, channels, electrodes or cell-type labels
    are deposited for the 12696 units of the 213 files with units, so the RSU and FSU classification the
    paper's main results rest on cannot be made. 24 of the paper's 34 claims are blocked by it
    (fig7a-cell-type-sorting, the 22 claims that depend on it, and figs2-arf-spike-rate-correlation through
    fig4a-rsu-time-locked-pressure).
  severity: major
  notebook: reproduce_ramachandran_2026.ipynb
  output: finding-no-waveforms
- kind: data_missing
  statement: The 84 files of subjects BH677, BH678, BH694, BH695, BH696 and BH703 have sorted units but no
    trials table and no other stimulus times, so their spikes cannot be aligned to the ultrasound.
  severity: major
  notebook: reproduce_ramachandran_2026.ipynb
  output: finding-no-trials
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/ramachandran-2026-01.yaml'));b=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml'))
da={o['claim']:o['outcome'] for o in a['outcomes']};db={o['claim']:o['outcome'] for o in b['outcomes']}
print([c for c in da if c in db and da[c]!=db[c]], set(da)^set(db))
for i,f in enumerate(b['findings'],1): print(i,f.get('kind'),f.get('severity'),f.get('output'),'|',f['statement'],'\n')
print([k for k in b if k not in('outcomes','findings')])
E
cat entries/ramachandran-2026/entry.yaml
```

```
[] set()
1 data_missing major finding-no-waveforms | The units tables hold spike times only. No waveforms, channels, electrodes or cell-type labels are deposited for the 12696 units of the 213 files with units, so the RSU and FSU classification the paper's main results rest on cannot be made. 24 of the paper's 34 claims are blocked by it (fig7a-cell-type-sorting, the 22 claims that depend on it, and figs2-arf-spike-rate-correlation through fig4a-rsu-time-locked-pressure). 

2 data_missing major finding-no-trials | The 84 files of subjects BH677, BH678, BH694, BH695, BH696 and BH703 have sorted units but no trials table and no other stimulus times, so their spikes cannot be aligned to the ultrasound. 

3 data_missing major finding-raw-no-units | The raw traces are deposited for 5 subjects (BH589, BH625, BH627, BH633, BH643, 55 files, 181 GB) and none of these files has sorted units; the 13 subjects with units have no traces. No file links units to traces. 

4 metadata_insufficient major finding-identifier-units | The stimulation parameters are written only in each file's identifier, as PRF, a second number and an input voltage. The second number is a tone-burst duration in microseconds in some files and a number of 1.5 MHz cycles in others (1500_900_10V would be a 135% duty cycle in microseconds), 1500_600 fits both readings (90% or 60%), and BH677_300_15000_10V fits neither. The calibration from input voltage (10 to 50 V) to the paper's pressures, and the parameters of the sham ("control") recordings, are given nowhere. 

5 other major finding-device-label | The 7 subjects with units and trial times (BH670 to BH675, BH680) name the device A1x32-Poly3-10mm-50-177-A32, a rigid silicon probe, while the dandiset describes recordings with a flexible electrode and the 5 raw-trace subjects name a NET flexible electrode; the 6 subjects of the third kind name no device. The electrode type is the paper's central variable, and the files do not settle which label is right. 

6 
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/ramachandran-2026/ papers/ramachandran-2026 2>/dev/null; ls paper* 2>/dev/null | head; ls claims 2>/dev/null | grep rama; wc -l entries/ramachandran-2026/nettfus.py 2>/dev/null; git status --short
```

```
entries/ramachandran-2026/:
README.md
entry.yaml
nettfus.py
reproduce_ramachandran_2026.ipynb
requirements.in
requirements.lock.txt
paper:
10.1038-s41378-026-01391-1.supp-41378_2026_1391_MOESM1_ESM.pdf
10.1038-s41378-026-01391-1.txt

papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
ramachandran-2022.yaml
ramachandran-2025.yaml
ramachandran-2026.yaml
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
ls; ls papers | head -3; find . -path ./node_modules -prune -o -name 'nettfus.py' -print -o -name '*ramachandran-2026*' -print 2>/dev/null | grep -v '^./.git/' | head -20
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
earlier-entry
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ramachandran-2026/nettfus.py; grep -n -i -E "0\.6 ?%|300 ?(µs|us|μs)|tone.?burst|TBD" paper/10.1038-s41378-026-01391-1.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/entry.py --help 2>&1 | head -30; grep -n -i -E "earlier_findings|runtime|notebook limit|minutes" docs/protocol.md | head -20; python - <<'E'
import json
nb=json.load(open('entries/ramachandran-2026/reproduce_ramachandran_2026.ipynb'))
print(nb['metadata'])
for i,c in enumerate(nb['cells'][:12]):
    print(i,c['cell_type'],c['metadata'].get('tags'),''.join(c['source'])[:600].replace('\n','\n   '))
E
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 112 more lines not kept]
```

**Agent**

Writing a scratch check for earlier finding 3: population spike counts in 5 ms bins, correlated across all units files.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && cat > $TMPDIR/dup.py <<'E'
import sys, time, pickle; sys.path.insert(0,'.')
import numpy as np, pandas as pd, nettfus as nt
from concurrent.futures import ThreadPoolExecutor
t0=time.time()
assets=nt.list_assets()
def load(aid):
    f=nt.open_asset(aid)
    if 'units' not in f: return None
    ident=nt._str(f['identifier'][()])
    t=f['units/spike_times'][:]; idx=f['units/spike_times_index'][:]
    tr=None
    if 'intervals/trials' in f:
        tr=(f['intervals/trials/start_time'][:],f['intervals/trials/stop_time'][:])
    return dict(identifier=ident,t=t,idx=idx,trials=tr,start=nt._str(f['session_start_time'][()]))
with ThreadPoolExecutor(12) as ex: res=list(ex.map(load,assets.asset_id))
d={p:r for p,r in zip(assets.path,res) if r is not None}
print(len(d), time.time()-t0)
pickle.dump(d,open(sys.argv[1],'wb'))
E
python $TMPDIR/dup.py $TMPDIR/units.pkl
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dup.py", line 2, in <module>
    import numpy as np, pandas as pd, nettfus as nt
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls -a entries/ramachandran-2026; ls ~/.cache 2>/dev/null | head; which python python3 uv; grep -n -i -E "venv|\.venv|uv " tools/entry.py | head -20
```

```
.
..
README.md
entry.yaml
nettfus.py
reproduce_ramachandran_2026.ipynb
requirements.in
requirements.lock.txt
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 venv && uv pip install -q --python venv/bin/python -r entries/ramachandran-2026/requirements.lock.txt && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && $TMPDIR/venv/bin/python $TMPDIR/dup.py $TMPDIR/units.pkl
```

```
213 94.61846780776978
```

**Agent calls Bash**

```bash
cat > $TMPDIR/corr.py <<'E'
import pickle, numpy as np, pandas as pd, os
d=pickle.load(open(os.environ['TMPDIR']+'/units.pkl','rb'))
paths=sorted(d); T=900; edges=np.arange(0,T+1e-9,0.005)
M=np.array([np.histogram(d[p]['t'],edges)[0] for p in paths],float)
print('max spike time range', min(d[p]['t'].max() for p in paths), max(d[p]['t'].max() for p in paths), 'min t', min(d[p]['t'].min() for p in paths))
Z=(M-M.mean(1,keepdims=True)); Z/=np.linalg.norm(Z,axis=1,keepdims=True)
C=Z@Z.T; np.fill_diagonal(C,np.nan)
iu=np.triu_indices(len(paths),1); v=C[iu]
o=np.argsort(-v)
print('n pairs',len(v),'quantiles',np.nanpercentile(v,[50,99,99.9]))
for k in o[:40]:
    i,j=iu[0][k],iu[1][k]; print(round(v[k],3), d[paths[i]]['identifier'], paths[i].split('/')[1][:40], '|', d[paths[j]]['identifier'], paths[j].split('/')[1][:40])
E
$TMPDIR/venv/bin/python $TMPDIR/corr.py
```

```
max spike time range 671.3349307774228 1387.78103808 min t 0.00045056
n pairs 22578 quantiles [4.32322430e-05 4.26935748e-02 7.90818646e-01]
0.904 30_300_30V sub-BH674_ses-20250627T171900_ecephys.nw | BH678_30_300_30v sub-BH678_ses-20250911T232052.nwb
0.902 30_300_40V sub-BH674_ses-20250627T160600_ecephys.nw | BH678_30_300_40v sub-BH678_ses-20250911T232357.nwb
0.902 30_300_50V sub-BH674_ses-20250627T154200_ecephys.nw | BH678_30_300_50v sub-BH678_ses-20250911T232747.nwb
0.894 30_300_20V sub-BH674_ses-20250627T172700_ecephys.nw | BH678_30_300_20v sub-BH678_ses-20250911T231629.nwb
0.89 30_300_10V sub-BH674_ses-20250627T173800_ecephys.nw | BH678_30_300_10v sub-BH678_ses-20250911T231202.nwb
0.885 1500_900_10V sub-BH674_ses-20250627T163400_ecephys.nw | BH678_1500_900_10v sub-BH678_ses-20250911T235430.nwb
0.878 3000_150_10V sub-BH680_ses-20250626T172600_ecephys.nw | BH703_1500_600_10v sub-BH703_ses-20250917T152858.nwb
0.877 1500_600_10V sub-BH674_ses-20250627T165200_ecephys.nw | BH678_1500_600_10v sub-BH678_ses-20250911T235118.nwb
0.868 1500_6_10V sub-BH674_ses-20250627T164000_ecephys.nw | BH678_1500_6_10v sub-BH678_ses-20250911T233812.nwb
0.868 4500_100_10V sub-BH674_ses-20250627T171100_ecephys.nw | BH678_4500_100_10v sub-BH678_ses-20250912T000253.nwb
0.866 3000_150_10V sub-BH674_ses-20250627T175300_ecephys.nw | BH678_3000_150_10v sub-BH678_ses-20250911T235908.nwb
0.864 1500_60_10V sub-BH674_ses-20250627T164600_ecephys.nw | BH678_1500_60_10v sub-BH678_ses-20250911T234242.nwb
0.864 30_15000_10V sub-BH674_ses-20250627T174800_ecephys.nw | BH678_30_15000_10v sub-BH678_ses-20250911T233035.nwb
0.86 300_1500_10V sub-BH674_ses-20250627T162300_ecephys.nw | BH678_300_1500_10v sub-BH678_ses-20250911T233437.nwb
0.8 30_300_40V sub-BH675_ses-20250717T223600_ecephys.nw | BH677_30_300_40v sub-BH677_ses-20250903T143728.nwb
0.8 30_300_40V sub-BH670_ses-20250606T163400_ecephys.nw | 30_300_50V sub-BH670_ses-20250609T212700_ecephys.nw
0.799 30_300_10V sub-BH675_ses-20250717T214400_ecephys.nw 
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat requirements.in; cat README.md | head -40; date -u
```

```
h5py
matplotlib
numpy
pandas
remfile
requests
scipy
# Ramachandran et al. (2026) from dandiset 001363

Tests the findings of [Ramachandran et al. (2026)](https://doi.org/10.1038/s41378-026-01391-1) on
[DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943. The paper
records rat somatosensory cortex with flexible NET electrodes during transcranial focused ultrasound, sorts
units into regular and fast spiking units (RSU, FSU) from their waveforms, and compares their responses
across pressures, duty cycles and pulse repetition frequencies.

| Claim | Outcome |
|---|---|
| Rigid against flexible electrode artifacts (Figure 1G to 1N, three claims) | Blocked: data missing (no rigid-electrode traces) |
| Signal quality over six weeks (Supplementary Figure 1C) | Blocked: data missing |
| Simulated displacement and radiation force (Figure 2, four claims) | Blocked: data missing |
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,80p README.md
```

```
- `reproduce_ramachandran_2026.ipynb`: the data check, the flexible half of the artifact claims, and a table
  of all-unit responses by condition that tests no claim. It takes about 13 minutes, most of it streaming
  file metadata, spike times and five whole raw recordings for the spectrum of reading F1.
- `nettfus.py`: listing and reading the files, the stimulation parameters from the identifiers, unit
  responses, pulse-phase locking, spikes shared between units and the spectral measures. Other notebooks on this dandiset can import it.
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mknb.py <<'PYEOF'
import json
cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s.strip("\n")})
def code(s, tag=None):
    cells.append({"cell_type": "code", "metadata": {"tags": [tag]} if tag else {}, "execution_count": None,
                  "outputs": [], "source": s.strip("\n")})

md("""
# Earlier findings of ramachandran-2026-01, checked on version 0.260826.1943

The reconcile run of attempt `ramachandran-2026-02` checks here the findings of the earlier attempt
`ramachandran-2026-01` that the blind attempt did not report, on
[DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943, the version both
attempts used. Earlier findings 1, 2, 4, 5 and 6 are the blind attempt's findings 1, 2, 6, 4 and 5, and are not
checked again. Finding 3 and finding 9 have no counterpart. Findings 7 and 8 match the blind attempt's findings
7 and 10 in their main values; the parts those do not cover are checked here as well.

Files are streamed with the entry's helper `nettfus.py`.
""")
code("""
import numpy as np
import pandas as pd
import h5py
from concurrent.futures import ThreadPoolExecutor
import nettfus as nt

pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
assets = nt.list_assets()
files = nt.survey(assets, workers=8)
files["n"] = range(len(files))

def subject_sex(asset_id):
    f = nt.open_asset(asset_id)
    return nt._str(f["general/subject/sex"][()]) if "general/subject/sex" in f else None

with ThreadPoolExecutor(8) as ex:
    files["sex"] = list(ex.map(subject_sex, files.asset_id))
U = files[files.n_units > 0].reset_index(drop=True)
with ThreadPoolExecutor(12) as ex:
    loaded = list(ex.map(nt.load_units, U.asset_id))
""")
code("""
print("dandiset 001363, version", nt.DANDISET_VERSION, "|", len(files), "files,", files.subject.nunique(), "subjects")
print("files with units:", len(U), "| units:", sum(len(u) for u, _, _ in loaded),
      "| with trials:", int((U.n_trials > 0).sum()), "| raw-trace files:", int(files.raw_shape.notna().sum()))
""", "sanity")

md("""
## Earlier finding 3: recordings deposited more than once

Earlier statement: "Recordings are deposited more than once under different subjects or conditions, matched by
the correlation of population spike counts in 5 ms bins (0.45 to 0.89, against at most 0.24 for other pairs).
Thirteen of BH674's files are BH678's, re-sorted; all fourteen of BH677's are BH675's; BH674's and BH675's
shams are BH703's and BH696's; BH680's 3000_150_10V is BH703's 1500_600_10v. Among files with trials, BH670's
30_300_40V (6 June 2025) and 30_300_50V (9 June) are one recording, as are BH670 and BH673 3000_150_10V, BH670
and BH672 4500_100_10V, and BH672 and BH673 30_300_30V, each pair also with identical trial tables. The files do
not say which label is right."

Each file's spikes, all units together, are counted in 5 ms bins from 0 to 900 s of its own clock (the shortest
file's last spike is at 671 s), and every pair of the 213 files with units is correlated.
""")
code("""
edges = np.arange(0, 900 + 1e-9, 0.005)
M = np.array([np.histogram(np.concatenate(u), edges)[0] for u, _, _ in loaded], float)
Z = M - M.mean(1, keepdims=True)
Z /= np.linalg.norm(Z, axis=1, keepdims=True)
C = Z @ Z.T
iu = np.triu_indices(len(U), 1)
r = C[iu]
order = np.argsort(-r)
pairs = pd.DataFrame({"r": r[order].round(3),
                      "file_a": U.path.values[iu[0][order]], "id_a": U.identifier.values[iu[0][order]],
                      "file_b": U.path.values[iu[1][order]], "id_b": U.identifier.values[iu[1][order]],
                      "a": iu[0][order], "b": iu[1][order]})
print(len(r), "pairs; median r", round(float(np.median(r)), 4), "| 99th percentile", round(float(np.percentile(r, 99)), 3))
high = pairs[pairs.r > 0.3]
print(len(high), "pairs above 0.3; the next pair has r", pairs.r.iloc[len(high)])
print(high[["r", "file_a", "id_a", "file_b", "id_b"]].to_string(index=False))
""", "finding-duplicate-recordings")
code("""
# The same pairs grouped by subject, and the trial tables of the pairs whose files both have trials.
high = high.assign(subj_a=[p.split("/")[0] for p in high.file_a], subj_b=[p.split("/")[0] for p in high.file_b])
print(high.groupby(["subj_a", "subj_b"]).r.agg(["size", "min", "max"]).to_string())
print()
for row in high.itertuples():
    (_, sa, ea), (_, sb, eb) = loaded[row.a], loaded[row.b]
    if len(sa) and len(sb):
        same = len(sa) == len(sb) and np.array_equal(sa, sb) and np.array_equal(ea, eb)
        print(f"{row.id_a} ({row.file_a.split('/')[0]}) and {row.id_b} ({row.file_b.split('/')[0]}): r {row.r},",
              f"trials {len(sa)} and {len(sb)}, identical start and stop times: {same}")
""")

md("""
## Earlier finding 7: trial counts and trial durations

Earlier statement: "Units files hold 500 trials and BH672's recordings of 12 May 2025 hold 346 to 495, where
the Methods give 505; one raw file (BH643 30_15000_50V) holds 46 trials. Trials last 2.2 s in units files and
1.5 s in raw files, and what stop_time marks is not described."

The trial counts are the blind attempt's finding 7. The durations are checked here.
""")
code("""
dur = []
for row, (_, start, stop) in zip(U.itertuples(), loaded):
    if len(start):
        dur.append({"kind": "units", "path": row.path, "median_s": np.median(stop - start), "min_s": (stop - start).min(), "max_s": (stop - start).max()})
A_ = files[files.raw_shape.notna() & (files.n_trials > 0)]
def raw_durations(asset_id):
    f = nt.open_asset(asset_id)
    d = f["intervals/trials/stop_time"][:] - f["intervals/trials/start_time"][:]
    return np.median(d), d.min(), d.max()
with ThreadPoolExecutor(8) as ex:
    for p, (m, lo, hi) in zip(A_.path, ex.map(raw_durations, A_.asset_id)):
        dur.append({"kind": "raw", "path": p, "median_s": m, "min_s": lo, "max_s": hi})
dur = pd.DataFrame(dur)
print(dur.groupby("kind").agg(files=("path", "size"), median_s=("median_s", "median"),
                              min_s=("min_s", "min"), max_s=("max_s", "max")).round(4).to_string())
desc = files.loc[files.n_trials > 0, "trial_columns"].unique().tolist()
print("trial table columns:", desc)
""", "finding-trial-durations")

md("""
## Earlier finding 8: subjects, ages and sex

Earlier statement: "The archive counts 18 subjects where the paper reports 10 rats, and two subject ids (BH677,
BH678) repeat other animals' recordings. Subjects with trials are all aged P24W, for recordings a year apart;
the subjects without trials have sex U, where the paper used male rats."

The subject count is the blind attempt's finding 10, and BH677 and BH678 are under finding 3 above. Ages and sex
are checked here.
""")
code("""
files["has_trials"] = files.n_trials > 0
files["year"] = files.session_start.str[:4]
print(files.groupby(["has_trials", "subject"]).agg(age=("age", lambda s: ",".join(sorted(set(map(str, s))))),
                                                    sex=("sex", lambda s: ",".join(sorted(set(map(str, s))))),
                                                    years=("year", lambda s: ",".join(sorted(set(s))))).to_string())
""", "finding-age-sex")

md("""
## Earlier finding 9: the TBD of the 30 Hz, 0.6% condition

Earlier statement: "The Methods give the 30 Hz, 0.6% condition a TBD of 300 us, which at 30 Hz is 0.9% duty
cycle. 0.6% at 30 Hz is 200 us, 300 cycles of 1.5 MHz, which is what the files' code 30_300 gives when N is read
as cycles."

The Methods (Ultrasound setup and experimental design, paragraph 2) still say "a PRF of 30 Hz and a 0.6% DC,
using a TBD of 300 µs". The files are the check on the data side.
""")
code("""
prf, tbd_us = 30, 300
print("30 Hz with a TBD of 300 us:", prf * tbd_us * 1e-6 * 100, "% DC | 0.6% DC at 30 Hz needs", 0.6 / 100 / prf * 1e6, "us,",
      0.6 / 100 / prf * nt.F0_HZ, "cycles of 1.5 MHz")
p = pd.DataFrame([nt.parse_identifier(i) for i in files.identifier])
f30 = files[(p.prf == 30) & (p.field2 == 300)]
print(len(f30), "files coded 30_300, subjects", ",".join(sorted(f30.subject.unique())),
      "| read as cycles:", p.loc[f30.index, "field2_unit"].eq("cycles").all(),
      "| DC", sorted(p.loc[f30.index, "dc"].unique()))
""", "finding-30hz-tbd")
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
      "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"c{i:02d}"
json.dump(nb, open("earlier_findings.ipynb", "w"), indent=1)
PYEOF
$TMPDIR/venv/bin/python $TMPDIR/mknb.py && $TMPDIR/venv/bin/python -c "import json;print(json.load(open('reproduce_ramachandran_2026.ipynb'))['nbformat_minor'])"
```

```
5
```

**Agent**

Notebook written. Adding it to `entry.yaml` and the README, then lock, check and run.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ramachandran-2026/entry.yaml",
 "old_string": "  runtime_minutes: 13\nhelpers:",
 "new_string": "  runtime_minutes: 13\n- path: earlier_findings.ipynb\n  title: Earlier findings of ramachandran-2026-01, checked on version 0.260826.1943\n  runtime_minutes: 5\nhelpers:"
}
```

```
The file entries/ramachandran-2026/entry.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ramachandran-2026/README.md",
 "old_string": "- `nettfus.py`: listing",
 "new_string": "- `earlier_findings.ipynb`: the reconcile run's check of the findings of the earlier attempt\n  `ramachandran-2026-01` that this attempt did not report.\n- `nettfus.py`: listing"
}
```

```
The file entries/ramachandran-2026/README.md has been updated successfully.
```

**Agent calls Bash**

```bash
cd  && cp entries/ramachandran-2026/requirements.lock.txt $TMPDIR/lock.bak && python tools/entry.py lock entries/ramachandran-2026 2>&1 | tail -5; diff $TMPDIR/lock.bak entries/ramachandran-2026/requirements.lock.txt | head; python tools/entry.py check entries/ramachandran-2026 2>&1 | tail -15
```

```
wrote ramachandran-2026/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py run entries/ramachandran-2026 --output-dir $TMPDIR/run 2>&1 | tail -20; date -u; git status --short entries
```

```
Mon Dec 14 08:00:26 UTC 2026
[32m    786[39m [38;5;66;03m# Total elapsed time of the request (approximately)[39;00m
[32m    787[39m elapsed = preferred_clock() - start

[36mFile [39m[32m/tmp/claude-1001/run/.venv/lib/python3.13/site-packages/requests/adapters.py:711[39m, in [36mHTTPAdapter.send[39m[34m(self, request, stream, timeout, verify, cert, proxies)[39m
[32m    696[39m     resp = conn.urlopen(
[32m    697[39m         method=request.method,
[32m    698[39m         url=url,
[32m   (...)[39m[32m    707[39m         chunked=chunked,
[32m    708[39m     )
[32m    710[39m [38;5;28;01mexcept[39;00m (ProtocolError, [38;5;167;01mOSError[39;00m) [38;5;28;01mas[39;00m err:
[32m--> [39m[32m711[39m     [38;5;28;01mraise[39;00m [38;5;167;01mConnectionError[39;00m(err, request=request)
[32m    713[39m [38;5;28;01mexcept[39;00m MaxRetryError [38;5;28;01mas[39;00m e:
[32m    714[39m     [38;5;28;01mif[39;00m [38;5;28misinstance[39m(e.reason, ConnectTimeoutError):
[32m    715[39m         [38;5;66;03m# TODO: Remove this in 3.0.0: see #2811[39;00m

[31mConnectionError[39m: ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))


pass  reproduce_ramachandran_2026.ipynb  (726 s)
[... 5 more lines not kept]
```

**Agent**

The blind notebook passed (726 s). Mine failed on a transient `ConnectionResetError` while streaming. I'll cut the threads to 6 and run it on its own to iterate.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && sed -i 's/ThreadPoolExecutor(12)/ThreadPoolExecutor(6)/; s/ThreadPoolExecutor(8) as ex:\\n    files\[\\"sex\\"\]/X/' earlier_findings.ipynb && grep -o 'ThreadPoolExecutor([0-9]*)' earlier_findings.ipynb; ls $TMPDIR/run/.venv/bin | grep -i jupyter | head -3
```

```
ThreadPoolExecutor(6)
ThreadPoolExecutor(8)
jupyter
jupyter-dejavu
jupyter-execute
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && $TMPDIR/run/.venv/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR/out --ExecutePreprocessor.timeout=3000 2>&1 | tail -3 && $TMPDIR/venv/bin/python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/out/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c['outputs']:
            print(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']))
E
```

```
Exit code 1
/bin/bash: line 1: cd: entries/ramachandran-2026: No such file or directory
```

**Agent calls Bash**

```bash
$TMPDIR/run/.venv/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR/out --ExecutePreprocessor.timeout=3000 2>&1 | tail -3 && $TMPDIR/venv/bin/python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/out/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c['outputs']:
            print(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']))
E
```

```
Exit code 1
[31mSyntaxError[39m[31m:[39m invalid syntax


Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/out/earlier_findings.ipynb'
```

**Agent calls Bash**

```bash
$TMPDIR/run/.venv/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR/out 2>&1 | grep -v '^\s*$' | tail -15
```

```
assets = nt.list_assets()
files = nt.survey(assets, workers=8)
files["n"] = range(len(files))
def subject_sex(asset_id):
    f = nt.open_asset(asset_id)
    return nt._str(f["general/subject/sex"][()]) if "general/subject/sex" in f else None
with X = list(ex.map(subject_sex, files.asset_id))
U = files[files.n_units > 0].reset_index(drop=True)
with ThreadPoolExecutor(6) as ex:
    loaded = list(ex.map(nt.load_units, U.asset_id))
------------------
  [36mCell[39m[36m [39m[32mIn[1][39m[32m, line 17[39m
[31m    [39m[31mwith X = list(ex.map(subject_sex, files.asset_id))[39m
           ^
[31mSyntaxError[39m[31m:[39m invalid syntax
```

**Agent**

My second sed expression clobbered a line. I'll regenerate the notebook from the script with 6 workers.

**Agent calls Bash**

```bash
sed -i 's/ThreadPoolExecutor(12)/ThreadPoolExecutor(6)/; s/ThreadPoolExecutor(8)/ThreadPoolExecutor(6)/g' $TMPDIR/mknb.py && $TMPDIR/venv/bin/python $TMPDIR/mknb.py && $TMPDIR/run/.venv/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR/out --ExecutePreprocessor.timeout=3000 2>&1 | grep -v '^\s*$' | tail -4 && $TMPDIR/venv/bin/python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/out/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c['outputs']:
            print(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']))
E
```

```
[NbConvertApp] Converting notebook earlier_findings.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 22099 bytes to /tmp/claude-1001/out/earlier_findings.ipynb
dandiset 001363, version 0.260826.1943 | 268 files, 18 subjects
files with units: 213 | units: 12696 | with trials: 129 | raw-trace files: 55

22578 pairs; median r 0.0 | 99th percentile 0.043
36 pairs above 0.3; the next pair has r 0.254
    r                                              file_a               id_a                                              file_b                id_b
0.904 sub-BH674/sub-BH674_ses-20250627T171900_ecephys.nwb         30_300_30V         sub-BH678/sub-BH678_ses-20250911T232052.nwb    BH678_30_300_30v
0.902 sub-BH674/sub-BH674_ses-20250627T160600_ecephys.nwb         30_300_40V         sub-BH678/sub-BH678_ses-20250911T232357.nwb    BH678_30_300_40v
0.902 sub-BH674/sub-BH674_ses-20250627T154200_ecephys.nwb         30_300_50V         sub-BH678/sub-BH678_ses-20250911T232747.nwb    BH678_30_300_50v
0.894 sub-BH674/sub-BH674_ses-20250627T172700_ecephys.nwb         30_300_20V         sub-BH678/sub-BH678_ses-20250911T231629.nwb    BH678_30_300_20v
0.890 sub-BH674/sub-BH674_ses-20250627T173800_ecephys.nwb         30_300_10V         sub-BH678/sub-BH678_ses-20250911T231202.nwb    BH678_30_300_10v
0.885 sub-BH674/sub-BH674_ses-20250627T163400_ecephys.nwb       1500_900_10V         sub-BH678/sub-BH678_ses-20250911T235430.nwb  BH678_1500_900_10v
0.878 sub-BH680/sub-BH680_ses-20250626T172600_ecephys.nwb       3000_150_10V         sub-BH703/sub-BH703_ses-20250917T152858.nwb  BH703_1500_600_10v
0.877 sub-BH674/sub-BH674_ses-20250627T165200_ecephys.nwb       1500_600_10V         sub-BH678/sub-BH678_ses-20250911T235118.nwb  BH67
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && sed -i 's/print("30 Hz with a TBD of 300 us:", prf \* tbd_us \* 1e-6 \* 100,/print("30 Hz with a TBD of 300 us:", round(prf * tbd_us * 1e-4, 2),/; s/"| DC", sorted(p.loc\[f30.index, "dc"\].unique()))/"| DC", sorted(p.loc[f30.index, "dc"].unique().tolist()))/' $TMPDIR/mknb.py && grep -n -E 'round\(prf|tolist\(\)\)\)' $TMPDIR/mknb.py; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,k,path=''):
    if isinstance(o,dict):
        for kk,v in o.items():
            if kk==k: print(path+'/'+kk); print(json.dumps(v,indent=1)[:5000])
            find(v,k,path+'/'+kk)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,k,path+f'[{i}]')
find(s,'reconciliation')
f=s.get('$defs',s.get('definitions',{}))
print(list(f))
E
```

```
153:print("30 Hz with a TBD of 300 us:", round(prf * tbd_us * 1e-4, 2), "% DC | 0.6% DC at 30 Hz needs", 0.6 / 100 / prf * 1e6, "us,",
159:      "| DC", sorted(p.loc[f30.index, "dc"].unique().tolist()))
/properties/reconciliation
{
 "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "earlier",
  "date",
  "blind",
  "findings"
 ],
 "properties": {
  "earlier": {
   "description": "The id of the attempt compared with.",
   "type": "string"
  },
  "date": {
   "type": "string",
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']
print(json.dumps(f,indent=1)[:4000])
E
grep -l "on_prompt" attempts/*.yaml | head -3
```

```
{
 "description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "kind",
   "statement"
  ],
  "properties": {
   "kind": {
    "enum": [
     "metadata_error",
     "data_missing",
     "identifier_missing",
     "metadata_insufficient",
     "selection_undocumented",
     "methods_unavailable",
     "format_error",
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A12 "on_prompt" attempts/calvigioni-2023-02.yaml | head -40; grep -n -A12 "^reconciliation" attempts/calvigioni-2023-02.yaml | head -30
```

```
608-  about: data
609-  severity: minor
610:  found: on_prompt
611-  statement: The trials table's opto_pulse_ts column, described only as 'individual pulses
612-    timestamps', has no unit, and its values are not seconds. In every file the first value of the
613-    first block-2 trial is 11,574.1 times the time of that pulse in the OptogeneticSeries (1e9 /
614-    86400). The pulse times in seconds are in the OptogeneticSeries timestamps.
615-  versions:
616-  - 0.230417.1502
617-  - 0.261121.1750
618-  notebook: earlier_findings.ipynb
619-  output: earlier-finding-6
620-- kind: other
621-  about: data
622-  severity: minor
623:  found: on_prompt
624-  statement: Three sessions hold more tone events in AudStim_10kHz than the task has tone trials,
625-    629 in 268951, 520 in 273853 and 570 in 273858, against 200 in the other files (250 in 259112,
626-    201 in 258416). In these three files the trials table flags the light-alone blocks 5 to 12 as
627-    10 kHz tone trials, with tone events at their starts, where the paper's blocks 5 to 8 have light
[... 33 more lines not kept]
```

**Agent**

Regenerating the notebook and running the whole entry again.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026 && $TMPDIR/venv/bin/python $TMPDIR/mknb.py && cd ../.. && date -u && python tools/entry.py run entries/ramachandran-2026 --output-dir $TMPDIR/run 2>&1 | tail -4; date -u
```

```
Mon Dec 14 08:19:23 UTC 2026
Installed kernelspec registry-ramachandran-2026 in /tmp/claude-1001/run/.venv/share/jupyter/kernels/registry-ramachandran-2026
pass  reproduce_ramachandran_2026.ipynb  (747 s)
pass  earlier_findings.ipynb  (256 s)
Mon Dec 14 08:36:13 UTC 2026
```

**Agent**

Both notebooks pass (747 s and 256 s). Checking the final cell's output, then writing the record.

**Agent calls Bash**

```bash
ls $TMPDIR/run; f=$(find $TMPDIR/run -name earlier_findings.ipynb -not -path '*/.venv/*' | head -1); python -c "
import json,sys;nb=json.load(open('$f'))
c=nb['cells'][-1];print(''.join(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']) for o in c['outputs']))"; sed -i 's/  runtime_minutes: 5$/  runtime_minutes: 4/' entries/ramachandran-2026/entry.yaml
```

```
earlier_findings.ipynb
reproduce_ramachandran_2026.ipynb
result.json
30 Hz with a TBD of 300 us: 0.9 % DC | 0.6% DC at 30 Hz needs 200.0 us, 300.0 cycles of 1.5 MHz
58 files coded 30_300, subjects BH670,BH672,BH673,BH674,BH675,BH677,BH678,BH680,BH694,BH695,BH696,BH703 | read as cycles: True | DC [0.6]
```

**Agent calls Bash**

```bash
grep -n -E "^[a-z_]+:|output: finding-shared-spikes" attempts/ramachandran-2026-02.yaml; tail -5 attempts/ramachandran-2026-02.yaml
```

```
1:schema_version: 3
2:id: ramachandran-2026-02
3:datasets:
9:paper: doi:10.1038/s41378-026-01391-1
10:date: 2026-12-14
11:entry: ramachandran-2026
12:provenance:
23:outcomes:
225:findings:
338:  output: finding-shared-spikes
339:verifications:
      label is right, so major is defensible.)
    response: Changed to critical, the verifier's rating. The finding lists several problems, and the protocol
      rates the worst; units whose trains are another unit's, or that are the ultrasound pulses shared with up
      to 12 other units, are spike trains that hold another unit's spikes, and nothing in the files shows it.
      Finding 5 is kept major, which the verifier found defensible.
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ramachandran-2026-02.yaml",
 "offset": 322,
 "limit": 20
}
```

```
322	- kind: other
323	  about: data
324	  statement: Many sorted spikes are held by more than one unit of the same file. In 211 of the 213 files with
325	    units, the fraction of spikes that another unit of the file has on the same or the next sample (median per
326	    subject 0.07 to 0.37) is more than twice the chance level from trains moved by 10 to 50 ms (0.01 to 0.06),
327	    and in kind B unit pairs share up to 77% of their spikes. In three files at 30 Hz PRF (BH696_30_300_30v,
328	    BH696_30_300_50v and BH703_30_300_50v), 25 units are the ultrasound pulses; each shares more than 90% of
329	    its spikes with up to 12 other units, about 48% of their intervals are the 33.3 ms pulse period, and their
330	    median interval is the 1.8 s between trials. BH677_30_300_50v and BH696_30_300_50v also hold 16 units of 1
331	    to 5 spikes whose trains are identical to another unit's. In the kind B files whose spikes lock to the
332	    pulses, shared spikes rise in the time-locked window (above 1.5 times the baseline share in 18 of 28
333	    files, in none of 56 others). The units tables name no channel, so a neuron sorted on several channels
334	    cannot be told apart from an artifact on all of them, and a dead time of at least 1.27 ms in every unit
335	    keeps a refractory check from showing either.
336	  severity: critical
337	  notebook: reproduce_ramachandran_2026.ipynb
338	  output: finding-shared-spikes
339	verifications:
340	- date: '2026-12-14'
341	  kind: agent
```

**Agent**

Adding findings 13 and 14 (`found: on_prompt`) and the reconciliation block.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ramachandran-2026-02.yaml",
 "old_string": "  output: finding-shared-spikes\nverifications:",
 "new_string": "  output: finding-shared-spikes\n- kind: metadata_error\n  severity: critical\n  found: on_prompt\n  statement: Recordings are deposited more than once under different subjects or conditions. The population\n    spike counts in 5 ms bins of 36 pairs of the 213 files with units correlate at 0.457 to 0.904, against at\n    most 0.254 for the other 22542 pairs. Thirteen files of BH674 match BH678's files of the same condition\n    (0.860 to 0.904), and all 14 of BH677's match BH675's (0.781 to 0.800); the shams of BH674 and BH675 match\n    those of BH703 and BH696 (0.752 and 0.726); BH680's 3000_150_10V matches BH703's 1500_600_10v (0.878), and\n    both correlate with BH703_1500_300_10v (0.496 and 0.511). Among files with trials, BH670's 30_300_40V\n    (2025-06-06) and 30_300_50V (2025-06-09), BH670 and BH673 3000_150_10V, BH670 and BH672 4500_100_10V, and\n    BH672 and BH673 30_300_30V are pairs, each with identical trial start and stop times. The files do not say\n    which label is right.\n  notebook: earlier_findings.ipynb\n  output: finding-duplicate-recordings\n- kind: paper_inconsistency\n  found: on_prompt\n  statement: The Methods give the 30 Hz, 0.6% DC condition a TBD of 300 µs, which at 30 Hz is a 0.9% duty\n    cycle. A 0.6% duty cycle at 30 Hz needs 200 µs, 300 cycles of 1.5 MHz, which is how the 58 files coded\n    30_300 read when the second field is taken as cycles.\n  notebook: earlier_findings.ipynb\n  output: finding-30hz-tbd\nverifications:"
}
```

```
The file attempts/ramachandran-2026-02.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cat >> attempts/ramachandran-2026-02.yaml <<'E'
reconciliation:
  earlier: ramachandran-2026-01
  date: '2026-12-14'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 1
    note: Finding 1 reports the same units tables with spike_times as the only column, for 12696 units in 213
      files, and raw-trace files with no units.
  - finding: 2
    status: still_present
    now: 2
    note: Finding 2 names the same 84 files of BH677, BH678, BH694, BH695, BH696 and BH703, with no trials
      table or other stimulus times.
  - finding: 3
    status: still_present
    now: 13
    note: Finding 12 of this attempt is about spikes shared by units within one file, not files repeated
      across subjects. In earlier_findings.ipynb the same pairs correlate at 0.457 to 0.904 (next pair 0.254),
      and the four pairs with trials have identical trial tables; added as finding 13.
  - finding: 4
    status: still_present
    now: 6
    note: Finding 6 reports the same pair, sub-BH643_ecephys.nwb and sub-BH643_ses-20241220T195303_ecephys.nwb
      (BH643_4500_67_50V), with identical samples and trial times.
  - finding: 5
    status: still_present
    now: 4
    note: Finding 4 reports the same identifier codes, with the second field in microseconds or cycles,
      1500_600 fitting both and BH677_300_15000_10V neither, no calibration from voltage to pressure and no
      description of the control recordings.
  - finding: 6
    status: still_present
    now: 5
    note: Finding 5 reports the same device, A1x32-Poly3-10mm-50-177-A32, in the units files with trials,
      against the flexible NET electrode of the paper and of the raw files.
  - finding: 7
    status: still_present
    now: 7
    note: Finding 7 reports the same trial counts against the 505 of the Methods, 346 to 499 mostly in BH672's
      files of 2025-05-12 and 46 in BH643_30_15000_50V. The part it does not cover also holds in
      earlier_findings.ipynb, with trials of 2.2 s in all 129 units files with trials, 1.5 s in all 55 raw
      files, and only start_time and stop_time in the trials tables.
  - finding: 8
    status: still_present
    now: 10
    note: Finding 10 reports the same 18 subjects against the paper's 10 rats, and the repeats under BH677 and
      BH678 are in finding 13. The rest also holds in earlier_findings.ipynb, where all 12 subjects with
      trials are P24W over 2024 and 2025 and the 6 without trials have sex U.
  - finding: 9
    status: still_present
    now: 14
    note: This attempt does not report it. The Methods still give a TBD of 300 µs for 30 Hz and 0.6% DC, which
      is 0.9%, and the 58 files coded 30_300 give 0.6% only when read as cycles (earlier_findings.ipynb);
      added as finding 14.
E
python tools/entry.py check entries/ramachandran-2026 2>&1 | tail -5; grep -n ': .*: ' attempts/ramachandran-2026-02.yaml | sed -n '1,0p'; python - <<'E'
import yaml,re
b=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml'))
r=b['reconciliation']
for x in r['findings']: print(x['finding'],x['status'],x.get('now'), b['findings'][x['now']-1]['kind'])
txt=open('attempts/ramachandran-2026-02.yaml').read().split('reconciliation:')[1]
print('emdash' , '—' in txt, 'rather' in txt)
E
```

```
0 error(s)
1 still_present 1 data_missing
2 still_present 2 data_missing
3 still_present 13 metadata_error
4 still_present 6 other
5 still_present 4 metadata_insufficient
6 still_present 5 other
7 still_present 7 other
8 still_present 10 selection_undocumented
9 still_present 14 paper_inconsistency
emdash False False
```

**Agent calls Bash**

```bash
git diff --stat; git diff attempts/ramachandran-2026-02.yaml | grep '^-' | head; git status --short entries attempts; date -u
```

```
attempts/ramachandran-2026-02.yaml   | 77 ++++++++++++++++++++++++++++++++++++
 entries/ramachandran-2026/README.md  |  2 +
 entries/ramachandran-2026/entry.yaml |  3 ++
 tools/build_site.py                  | 15 +++----
 tools/runner/chain.sh                | 37 ++++++++++++-----
 tools/runner/describe.py             | 12 ++++++
 tools/runner/run_requests.py         | 67 +++++++++++++++++++++++++------
 tools/site_assets/app.css            | 13 +++---
 8 files changed, 189 insertions(+), 37 deletions(-)
--- a/attempts/ramachandran-2026-02.yaml
 M attempts/ramachandran-2026-02.yaml
 M entries/ramachandran-2026/README.md
 M entries/ramachandran-2026/entry.yaml
?? entries/ramachandran-2026/earlier_findings.ipynb
Mon Dec 14 08:37:05 UTC 2026
```

**Agent**

I've written the `reconciliation` block for `ramachandran-2026-02` and added two `found: on_prompt` findings (13 and 14). `python tools/entry.py check entries/ramachandran-2026` reports 0 errors. `entry.py run` passed both notebooks: `reproduce_ramachandran_2026.ipynb` in 747 s and the new `earlier_findings.ipynb` in 256 s. The new notebook is listed in `entry.yaml`, and I added a line about it to the README. Nothing is committed. The changes under `tools/` were already in the working tree before I started; I didn't make them.

**1. Blind.** Yes, `blind: true`. The audit printed four lines. Two are the runner URL, one appearing inside the record the author was writing. The other two are the pilot-notes link in the protocol text. None shows an earlier attempt's record, entry or results.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Units hold spike_times only, no waveforms | still_present | 1 |
| 2 | 84 files of 6 subjects have no trials | still_present | 2 |
| 3 | Recordings deposited more than once across subjects or conditions | still_present (checked) | 13 (on_prompt) |
| 4 | BH643_4500_67_50V raw file deposited twice | still_present | 6 |
| 5 | Stimulation parameters coded only in identifiers | still_present | 4 |
| 6 | Units files name a rigid silicon probe | still_present | 5 |
| 7 | Trial counts against 505; trial durations 2.2 s and 1.5 s | still_present | 7 |
| 8 | 18 subjects against 10 rats; ages all P24W, sex U | still_present | 10 |
| 9 | Methods give TBD 300 µs for 30 Hz, 0.6% (that is 0.9%) | still_present (checked) | 14 (on_prompt) |

- **Earlier 3:** the blind finding 12 is about spikes shared between units inside one file, not about files repeated across subjects. My check found 36 pairs of files whose spike counts correlate at 0.457 to 0.904, against at most 0.254 for every other pair. These cover all the pairs the earlier attempt named. The four pairs among files with trials also have identical trial tables. Two further pairs not in the earlier statement both involve BH703_1500_300_10v (0.496 and 0.511); I included them in finding 13.
- **Earlier 7 and 8:** the blind findings 7 and 10 only cover part of each, so I checked the rest in the notebook. The trial durations, the identical ages and the sex U entries are all still there; the notes say so.

**3. New findings:** blind findings 3, 8, 9, 11 and 12 match no earlier finding.

**4. Outcomes that changed:** none. Both attempts recorded all 34 claims as blocked with data_missing, so there are no `outcomes` items.

**5. What did not fit the protocol**
- The `earlier-entry/` copy was empty and the clone is shallow, so the `git show $c:...` route returns the blind entry, not the earlier one. Since no outcome differs, I didn't need the earlier code. A reconciliation where outcomes do differ would be stuck here.
- One status per earlier finding doesn't fit well when a blind finding covers only part of it, as with earlier 7 and 8. I marked both `still_present`, pointed them at the partial match, and put the uncovered parts in the note instead of adding separate findings.
- The first `entry.py run` failed on a transient connection reset while streaming. With fewer download threads (6) the rerun passed.

## End of run

39 turns, 41 minutes, $1.72 at API prices, result: success.
