# nardo-2022 · author · run 50734577009

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries claims attempts | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45935869-3a50-4a45-9fa9-72e7aeabda9d/tool-results/byjzldi62.txt

Preview (first 2KB):
Mon Dec 21 05:28:24 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -400; cat docs/archives/physionet.md
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 446 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45935869-3a50-4a45-9fa9-72e7aeabda9d/tool-results/byjzldi62.txt"
}
```

```
1	Mon Dec 21 05:28:24 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/nardo-2022.yaml; ls paper; ls papers/datasets/ | grep -i nardo; cat papers/datasets/nardo-2022.yaml; ls questions | head -3
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45935869-3a50-4a45-9fa9-72e7aeabda9d/tool-results/bo0yrawq1.txt

Preview (first 2KB):
# Claims for Di Nardo, Morbidoni, Fioretti and Strazza (2022), Sensors 22(13), 4886,
# doi:10.3390/s22134886, on PhysioNet semg.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9269699, JATS
# flattened to paper/10.3390-s22134886.txt). Main text, Materials and Methods, Results,
# Discussion, figure legends, Table 1 (time delay on simulated signals) and Table 2 (SNR per
# subject). The paper has no supplement. No PDF was supplied, so Figures 1 to 10 were not seen,
# only their legends and the sentences that cite them; the per-subject values of Figures 7 to 10
# (bar plots) are therefore not available as numbers, and no claim rests on reading them.
#
# Code read: the paper links no code, and the Data Availability Statement names only the
# PhysioNet dataset. Every method below is from the Methods, the legends and the tables.
#
# Data the paper used. (1) Simulated sEMG (Methods 2.2), generated by the authors and not
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/nardo-2022.yaml"
}
```

```
1	# Claims for Di Nardo, Morbidoni, Fioretti and Strazza (2022), Sensors 22(13), 4886,
2	# doi:10.3390/s22134886, on PhysioNet semg.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC9269699, JATS
7	# flattened to paper/10.3390-s22134886.txt). Main text, Materials and Methods, Results,
8	# Discussion, figure legends, Table 1 (time delay on simulated signals) and Table 2 (SNR per
9	# subject). The paper has no supplement. No PDF was supplied, so Figures 1 to 10 were not seen,
10	# only their legends and the sentences that cite them; the per-subject values of Figures 7 to 10
11	# (bar plots) are therefore not available as numbers, and no claim rests on reading them.
12	#
13	# Code read: the paper links no code, and the Data Availability Statement names only the
14	# PhysioNet dataset. Every method below is from the Methods, the legends and the tables.
15	#
16	# Data the paper used. (1) Simulated sEMG (Methods 2.2), generated by the authors and not
17	# deposited: band-limited (80 to 120 Hz) zero-mean Gaussian noise truncated in time to model
18	# one muscle's activity, plus independent Gaussian background noise; fs = 1000 Hz, 1 s windows;
19	# four SNR levels (5, 10, 15, 20 dB); pairs of such signals whose overlap is the ground-truth
20	# co-contraction. (2) Walking data (Methods 2.3) of 30 healthy young adults from the Movement
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper papers/datasets | grep -i -e nardo -e txt -e pdf; cat papers/datasets/nardo-2022.yaml; ls questions | head -3; python -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.values())) if 'semg' in json.dumps(x)[:300]]
print(json.dumps(t[0],indent=1)[:6000])"
```

```
10.3390-s22134886.txt
nardo-2022.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3390/s22134886
title: Muscle Co-Contraction Detection in the Time–Frequency Domain
datasets:
- archive: physionet
  id: semg
  relation: primary
README.md
adams-2017.yaml
aimon-2019.yaml
{
 "id": "semg",
 "name": "Surface electromyographic signals collected during long-lasting ground walking of young able-bodied subjects",
 "url": "https://physionet.org/content/semg/1.0.1/",
 "doi": "10.13026/grdj-qx06",
 "published_version": "1.0.1",
 "core_doi": "10.13026/9q7v-6016",
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.values())) if x.get('id')=='semg'][0]
for f in t['files']: print(f['path'],f['size'])
print({k:v for k,v in t.items() if k not in ('files','description')})"; wc -c paper/10.3390-s22134886.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the protocol and claims file. The paper cites version 1.0.0, and the target is 1.0.1. Next I'm reading the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-s22134886.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls -la entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -250
```

```
Mon Dec 21 05:28:37 UTC 2026
total 140
drwxr-xr-x   2 runner runner  4096 Dec 21 05:22 .
drwxr-xr-x 483 runner runner 20480 Dec 21 05:22 ..
-rw-r--r--   1 runner runner  2144 Dec 21 05:22 README.md
-rw-r--r--   1 runner runner   907 Dec 21 05:22 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 21 05:22 omr.py
-rw-r--r--   1 runner runner 79403 Dec 21 05:22 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 21 05:22 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 21 05:22 requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas tools; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:12000])" 2>/dev/null || ls schemas
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['findings']['items']['properties'],indent=0)[3000:]); print([k for k in s['properties']])"; ls questions/ | tail -3; cat questions/README.md | head -40
```

```
output of that notebook shows the finding: a cell tag, as for an outcome.",
"type": "string",
"minLength": 1
}
}
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
zhai-2025.yaml
zhong-2026.yaml
zhu-2022.yaml
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['findings']['items']['properties'],indent=0)[2000:3200]);print(json.dumps(s['properties']['inputs'],indent=0))"; sed -n 1,80p tools/entry.py | head -80; grep -n "def \|physionet" tools/entry.py | head -80
```

```
For a finding about the data: the versions of the dataset the finding was seen in, as the archive names them (0.240503.0152). Unset: the version the attempt read. Give it when the finding was seen in another version, such as the one the paper cites, and list the version the attempt read too if the finding is there as well. With several `datasets`, the versions are of the one dataset the finding names.",
"type": "array",
"minItems": 1,
"uniqueItems": true,
"items": {
"type": "string",
"minLength": 1
}
},
"fixed_in": {
"description": "For a finding about the data: the first version of the dataset in which the attempt looked for the problem and it was gone. Unset: not known to be fixed. A fixed finding is kept in the record: it still matters for a paper that used the earlier version.",
"type": "string",
"minLength": 1
},
"notebook": {
"description": "Path of the notebook within the entry whose code shows the finding.",
"type": "string",
"minLength": 1
},
"output": {
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,475p tools/entry.py
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 275 more lines not kept]
```

**Agent**

Simulation claims are `data: elsewhere` (generated from Methods 2.2). I plan to run the simulation in the notebook. Next I'm surveying the dataset.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "import wfdb,pywt,scipy,pandas;print(wfdb.__version__,pywt.__version__,scipy.__version__)"; python - <<'EOF'
import urllib.request,hashlib
for p in ["RECORDS","Subject_info.csv","S01.hea","S2.hea"]:
    d=urllib.request.urlopen("https://physionet.org/files/semg/1.0.1/"+p).read()
    print(p,hashlib.sha256(d).hexdigest()); print(d.decode()[:3000])
EOF
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import wfdb,pywt,scipy,pandas;print(wfdb.__version__,pywt.__version__,scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'wfdb'
RECORDS 3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25
S1
S2
S3
S4
S5
S6
S7
S8
S9
S10
S11
S12
S13
S14
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev -p 3.13 && . dev/bin/activate && uv pip install -q wfdb PyWavelets scipy pandas numpy matplotlib fsspec aiohttp requests 2>&1 | tail -2; python -c "import wfdb,pywt;print(wfdb.__version__,pywt.__version__)"; nproc; free -g
```

```
6.3.0 1.8.0
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Swap:              2           0           2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import wfdb, urllib.request
for r in ["S01"]+[f"S{i}" for i in range(2,32)]:
    h=wfdb.rdheader(r,pn_dir="semg/1.0.1")
    print(r,h.sig_len,h.sig_len/2000/60, h.units[:3], [n for n in h.sig_name], h.comments)
EOF
```

```
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S01' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S2' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S3' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S4' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S5' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S6' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S7' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S8' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S9' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S10' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S11' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S12' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S13' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S14' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S15' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S16' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S17' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S18' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S19' as the path instead
<stdin>:3: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S20' as the p
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL https://physionet.org/files/semg/1.0.0/SHA256SUMS.txt | sort -k2 > v100.txt; curl -sL https://physionet.org/files/semg/1.0.1/SHA256SUMS.txt | sort -k2 > v101.txt; wc -l v100.txt v101.txt; diff v100.txt v101.txt; grep -E "S13.dat|S28.dat" v101.txt; curl -sI https://physionet.org/content/semg/1.0.0/ | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && for f in 1.0.0/S21.hea 1.0.1/S21.hea 1.0.1/S13.hea 1.0.1/S28.hea 1.0.0/S1.hea; do echo "== $f"; curl -sL https://physionet.org/files/semg/$f; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import wfdb, time, numpy as np, warnings
warnings.filterwarnings("ignore")
t=time.time()
for r in ["S01","S2","S21","S13"]:
    rec=wfdb.rdrecord(r,pn_dir="semg/1.0.1",physical=False)
    d=rec.d_signal
    print(r, time.time()-t, d.shape, "init", list(d[0]))
    for i,n in enumerate(rec.sig_name):
        x=d[:,i].astype(float)
        u=np.unique(d[:200000,i])
        dif=np.abs(np.diff(x[:200000]))
        print(f"  {i:2d} {n:14s} gain={rec.adc_gain[i]:9.3f} nuniq={len(u):6d} std={x.std():8.1f} frac_zero_diff={np.mean(dif==0):.3f} hf={np.std(np.diff(x))/x.std():.3f}")
EOF
```

```
S01 0.6376345157623291 (611001, 14) init [np.int64(-29127), np.int64(-32394), np.int64(-7422), np.int64(-303), np.int64(626), np.int64(1005), np.int64(-1773), np.int64(-30676), np.int64(-29250), np.int64(176), np.int64(4029), np.int64(4645), np.int64(3243), np.int64(-5242)]
   0 baso LT FOOT   gain=    2.069 nuniq=  1192 std= 24338.1 frac_zero_diff=0.781 hf=0.032
   1 gonio RT HIP   gain= 1350.877 nuniq=   351 std= 17553.4 frac_zero_diff=0.639 hf=0.007
   2 semg LT TIB.A  gain=   47.956 nuniq=  1483 std=  2201.2 frac_zero_diff=0.033 hf=0.373
   3 semg LT LAT.G  gain=   32.709 nuniq=  1184 std=   855.2 frac_zero_diff=0.052 hf=0.400
   4 semg LT REC.F  gain=  139.134 nuniq=   578 std=  2495.7 frac_zero_diff=0.035 hf=0.429
   5 semg LT HAM    gain=   50.859 nuniq=   857 std=   876.7 frac_zero_diff=0.057 hf=0.364
   6 semg LT LAT.V  gain=   34.418 nuniq=  1678 std=  1814.5 frac_zero_diff=0.061 hf=0.327
   7 baso RT FOOT   gain=    2.142 nuniq=  1176 std= 23535.6 frac_zero_diff=0.806 hf=0.034
   8 gonio RT KNEE  gain=  848.225 nuniq=   556 std= 17590.6 frac_zero_diff=0.561 hf=0.005
   9 semg RT TIB.A  gain=   32.045 nuniq=  2664 std=  2772.6 frac_zero_diff=0.029 hf=0.532
  10 semg RT LAT.G  gain=   43.907 nuniq=  1644 std=  1658.6 frac_zero_diff=0.048 hf=0.368
  11 semg RT REC.F  gain=   71.192 nuniq=   465 std=   727.1 frac_zero_diff=0.083 hf=0.429
  12 semg RT HAM    gain=  113.771 nuniq=   569 std=  1859.9 frac_zero_diff=0.053 hf=0.333
  13 semg RT LAT.V  gain=   76.244 nuniq=  1066 std=  2352.9 frac_zero_diff=0.069 hf=0.327
S2 1.1648147106170654 (634701, 14) init [np.int64(-28361), np.int64(-26301), np.int64(-3030), np.int64(-577), np.int64(1055), np.int64(2619), np.int64(-741), np.int64(-28343), np.int64(-22741), np.int64(-6106), np.int64(40), np.int64(-2759), np.int64(57), np.int64(-2018)]
   0 baso LT FOOT   gain=    2.071 nuniq=  1160 std= 21931.3 frac_zero_diff=0.792 hf=0.034
   1 gonio LT KNEE  gain=  899.730 nuniq=   528 std= 15553.7 frac_zero_diff=0.572 hf=0.
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import wfdb, numpy as np, warnings
warnings.filterwarnings("ignore")
rec=wfdb.rdrecord("S2",pn_dir="semg/1.0.1",sampto=100000)
b=rec.p_signal[:,0]; 
h,e=np.histogram(b,bins=60); 
for hh,ee in zip(h,e): print(f"{ee:7.3f} {hh}")
# show a stretch
x=b[20000:24000:20]; print(np.round(x,2))
EOF
```

```
-1040.228 12
-538.884 84
-37.540 18320
463.805 13
965.149 25
1466.493 18
1967.837 7
2469.181 39
2970.525 49
3471.869 1046
3973.214 39
4474.558 14
4975.902 2
5477.246 1
5978.590 13
6479.934 7
6981.278 13
7482.623 24
7983.967 1991
8485.311 12
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import pywt, numpy as np, inspect
print(pywt.central_frequency('db4'))
import pywt._cwt as c
print(inspect.getsource(c.cwt)[:4000])
EOF
```

```
0.7142857142857143
def cwt(data, scales, wavelet, sampling_period=1., method='conv', axis=-1,
        *, precision=12):
    """
    One dimensional Continuous Wavelet Transform.

    Parameters
    ----------
    data : array_like
        Input signal
    scales : array_like
        The wavelet scales to use. One can use
        ``f = scale2frequency(wavelet, scale)/sampling_period`` to determine
        what physical frequency, ``f``. Here, ``f`` is in hertz when the
        ``sampling_period`` is given in seconds.
    wavelet : Wavelet object or name
        Wavelet to use
    sampling_period : float
        Sampling period for the frequencies output (optional).
        The values computed for ``coefs`` are independent of the choice of
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/nardo-2022 && date -u
```

```
Mon Dec 21 05:31:06 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/nardo-2022/cocontraction.py",
 "content": "\"\"\"Loading and measures for Di Nardo et al. (2022) on PhysioNet semg 1.0.1.\n\nDataset: PHYSIONET:semg, version 1.0.1, DOI 10.13026/grdj-qx06, read with wfdb from\npn_dir=\"semg/1.0.1\". Paper: doi:10.3390/s22134886.\n\nWhere each parameter comes from is said beside it:\n  [claims]   the claims file, claims/nardo-2022.yaml (its header or a criterion);\n  [paper]    the passage of the paper quoted (author, step 1.6);\n  [assumed]  an assumption, with the reason;\n  [standard] a standard choice for a detail that cannot change a result.\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport urllib.request\n\nimport numpy as np\nimport pandas as pd\nimport pywt\nimport wfdb\nfrom scipy import signal, stats\n\nSLUG, VERSION, DOI = \"semg\", \"1.0.1\", \"10.13026/grdj-qx06\"\nPN_DIR = f\"{SLUG}/{VERSION}\"\nBASE = f\"https://physionet.org/files/{SLUG}/{VERSION}/\"\nFS = 2000.0  # [paper] Methods 2.3, \"A sampling rate of 2000 Hz\"; checked against each header\n\n# SHA-256 of the files read whole, from the version's SHA256SUMS.txt (target list).\nSHA256 = {\n    \"RECORDS\": \"3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25\",\n    \"Subject_info.csv\": \"3076c0c3d076fc176664788321494dedf4e501eb2b5fec91e811f730ed444cc7\",\n    \"SHA256SUMS.txt\": \"3f662005d82543bb2c6369ccf6137174d1be39e8dbdab230ba035f5f2c470aba\",\n}\n\n\ndef read_bytes(path: str, version: str = VERSION) -> bytes:\n    \"\"\"Read one file of the pinned version whole; check its SHA-256 when it is known.\"\"\"\n    data = urllib.request.urlopen(f\"https://physionet.org/files/{SLUG}/{version}/{path}\").read()\n    if version == VERSION and path in SHA256:\n        assert hashlib.sha256(data).hexdigest() == SHA256[path], f\"checksum of {path} differs\"\n    return data\n\n\ndef checksums(version: str = VERSION) -> pd.DataFrame:\n    \"\"\"The version's SHA256SUMS.txt as a table (path, sha256).\"\"\"\n    text = read_bytes(\"SHA256SUMS.txt\", version).decode()\n    rows = [line.split(maxsplit=1)[::-1] for line in text.splitlines() if line.strip()]\n    return pd.DataFrame(rows, columns=[\"path\", \"sha256\"])\n\n\ndef subject_info() -> pd.DataFrame:\n    return pd.read_csv(io.BytesIO(read_bytes(\"Subject_info.csv\")), sep=\";\", encoding=\"utf-8-sig\")\n\n\ndef record_names() -> list[str]:\n    \"\"\"Records as the files name them. RECORDS lists S1, but version 1.0.1 holds S01.hea and S01.dat.\"\"\"\n    sums = checksums()\n    return sorted((p[:-4] for p in sums.path if p.endswith(\".hea\")), key=lambda r: int(r[1:]))\n\n\n# ---------------------------------------------------------------- channels\n\ndef classify_channels(d: np.ndarray) -> list[str]:\n    \"\"\"Kind of each channel from its values, independent of the header labels.\n\n    A footswitch (basographic) channel holds a few steady levels, so most successive\n    samples are equal and the signal changes slowly; a goniometer changes slowly; sEMG\n    changes fast. hf is the SD of the first difference over the SD of the signal.\n    \"\"\"\n    kinds = []\n    for x in d.T.astype(float):\n        hf = np.std(np.diff(x)) / (np.std(x) + 1e-12)\n        if hf > 0.15:\n            kinds.append(\"semg\")\n        else:\n            # A coded footswitch spends most of the time on a few levels 1/7 of its range apart.\n            span = np.percentile(x, 99.5) - np.percentile(x, 0.5)\n            lv = (x - np.percentile(x, 0.5)) / (span / 7 + 1e-12)\n            near = np.mean(np.abs(lv - np.round(lv)) < 0.15)\n            kinds.append(\"baso\" if near > 0.85 else \"gonio\")\n    return kinds\n\n\ndef channel_map(names: list[str], kinds: list[str]) -> dict:\n    \"\"\"TA and GL channels of each leg and the footswitch of each leg, from the data.\n\n    The layout found in every record is: footswitch LT, then the left-leg channels, then\n    footswitch RT, then right-leg channels; sEMG channels come in the order TIB.A, LAT.G,\n    REC.F, HAM, LAT.V within each leg (the order the headers give). The footswitch of\n    each leg is the first `baso` channel of its half; TA and GL are the first two sEMG\n    channels after it.\n    \"\"\"\n    baso = [i for i, k in enumerate(kinds) if k == \"baso\"]\n    assert len(baso) == 2, (names, kinds)\n    out = {}\n    for leg, start, stop in ((\"LT\", baso[0], baso[1]), (\"RT\", baso[1], len(kinds))):\n        emg = [i for i in range(start, stop) if kinds[i] == \"semg\"]\n        assert len(emg) == 5, (leg, names, kinds)\n        out[leg] = {\"baso\": start, \"TA\": emg[0], \"GL\": emg[1]}\n    return out\n\n\ndef load(record: str, sampto: int | None = None):\n    \"\"\"Read one record of the pinned version with wfdb (digital values and header).\"\"\"\n    rec = wfdb.rdrecord(record, pn_dir=PN_DIR, physical=False, sampto=sampto)\n    return rec\n\n\ndef physical(rec, i: int) -> np.ndarray:\n    return (rec.d_signal[:, i].astype(float) - rec.baseline[i]) / rec.adc_gain[i]\n\n\n# ---------------------------------------------------------------- footswitches and strides\n\nPHASES = (\"H\", \"F\", \"P\", \"S\")\n\n\ndef foot_levels(rec, i: int) -> np.ndarray:\n    \"\"\"Eight-level code (0 to 7) of a footswitch channel.\n\n    [paper] Methods 2.3: \"An eight-level coded basographic signal was acquired from three\n    foot switches ... beneath the heel, first, and fifth metatarsal heads\". The level is\n    read as the signal over 1/7 of its range (swing, no switch closed, is the top level).\n    \"\"\"\n    x = rec.d_signal[:, i].astype(float)\n    lo, hi = np.percentile(x, 0.5), np.percentile(x, 99.5)\n    return np.clip(np.round(7 * (x - lo) / (hi - lo)), 0, 7).astype(int)\n\n\ndef phases_from_levels(lv: np.ndarray) -> np.ndarray:\n    \"\"\"Levels to H, F, P, S coded 0 to 3.\n\n    [paper] Methods 2.3: \"Foot-switch signals were converted to the following four levels:\n    heel contact (H), flat foot contact (F), push off (P), and swing (S).\" The bit of each\n    switch is read from the data: level = 7 - (4 heel + 2 fifth met + 1 first met), as level 3\n    (heel alone) follows swing and level 4 (both metatarsals, no heel) precedes swing in every\n    stride. [standard] the usual reduction of Agostini et al. (the paper's ref. 35): H heel\n    alone, F heel with any metatarsal, P metatarsal without heel, S none.\n    \"\"\"\n    closed = 7 - lv\n    heel = (closed & 4) > 0\n    met = (closed & 3) > 0\n    ph = np.full(lv.shape, 3)\n    ph[heel & ~met] = 0\n    ph[heel & met] = 1\n    ph[~heel & met] = 2\n    return ph\n\n\ndef strides(ph: np.ndarray, fs: float = FS, min_phase_ms: float = 20.0):\n    \"\"\"Strides as (start, stop) sample pairs, heel strike to next heel strike.\n\n    A heel strike is the first sample of a stance (H or F) after a swing. Phases shorter\n    than min_phase_ms are merged into the one before them first ([standard] debouncing of\n    switch chatter). [paper] ref. 35 (Agostini et al.) also drops strides that do not run\n    in the order H, F, P, S or whose duration is an outlier; the paper does not say whether\n    that was done here, so two counts are given: all heel-strike-to-heel-strike cycles,\n    and those that keep the order H(F)P S with a duration within the [assumed] range\n    0.6 to 2.0 s and within 3 median absolute deviations of the subject's median.\n    \"\"\"\n    ph = ph.copy()\n    n_min = int(min_phase_ms * fs / 1000)\n    change = np.flatnonzero(np.diff(ph)) + 1\n    bounds = np.r_[0, change, len(ph)]\n    for a, b in zip(bounds[:-1], bounds[1:]):\n        if b - a < n_min and a > 0:\n            ph[a:b] = ph[a - 1]\n    stance = ph < 3\n    hs = np.flatnonzero(stance[1:] & ~stance[:-1]) + 1\n    cyc = np.c_[hs[:-1], hs[1:]]\n    ok = []\n    for a, b in cyc:\n        seq = ph[a:b]\n        runs = seq[np.r_[0, np.flatnonzero(np.diff(seq)) + 1]]\n        ok.append(runs[0] in (0, 1) and runs[-1] == 3 and np.all(np.diff(runs) >= 0))\n    ok = np.array(ok, bool)\n    dur = (cyc[:, 1] - cyc[:, 0]) / fs\n    if len(dur):\n        med = np.median(dur[ok]) if ok.any() else np.median(dur)\n        mad = stats.median_abs_deviation(dur[ok] if ok.any() else dur, scale=\"normal\")\n        ok &= (dur >= 0.6) & (dur <= 2.0) & (np.abs(dur - med) <= 3 * mad)\n    return cyc, ok, ph\n\n\n# ---------------------------------------------------------------- filtering and denoising\n\ndef bandpass(x: np.ndarray, fs: float = FS, lo: float = 20.0, hi: float = 450.0) -> np.ndarray:\n    \"\"\"[paper] Methods 2.3, \"bandpass filtered (20-450 Hz)\"; [claims] header, a zero-phase\n    fourth-order Butterworth, stated there as an assumption (type and order not given).\"\"\"\n    sos = signal.butter(4, [lo, hi], btype=\"band\", fs=fs, output=\"sos\")\n    return signal.sosfiltfilt(sos, x)\n\n\ndef denoise(x: np.ndarray, mode: str = \"sln\", wavelet: str = \"db4\", level: int = 6) -> np.ndarray:\n    \"\"\"Wavelet denoising with the soft Donoho threshold.\n\n    [paper] Methods 2.1: \"CWT denoising [28]. The soft Donoho threshold was employed ...\n    The sEMG signal was reconstructed by revised CWT coefficients.\" [claims] header,\n    readings (a) mode \"sln\": 6-level db4 decomposition, universal threshold\n    sigma*sqrt(2 ln N), sigma from the median absolute deviation of the finest detail over\n    0.6745, soft, on every detail level (MATLAB wden sqtwolog, s, sln); (b) mode \"mln\":\n    sigma estimated on each level. Reading (c), thresholding CWT coefficients and an inverse\n    CWT, is not run: a db4 CWT has no inverse in PyWavelets.\n    \"\"\"\n    coeffs = pywt.wavedec(x, wavelet, level=level)\n    thr_all = np.sqrt(2 * np.log(len(x)))\n    sigma1 = np.median(np.abs(coeffs[-1])) / 0.6745\n    out = [coeffs[0]]\n    for c in coeffs[1:]:\n        sigma = sigma1 if mode == \"sln\" else np.median(np.abs(c)) / 0.6745\n        out.append(pywt.threshold(c, sigma * thr_all, mode=\"soft\"))\n    return pywt.waverec(out, wavelet)[: len(x)]\n\n\n# ---------------------------------------------------------------- CWT with db4\n\n_PSI = {}\n\n\ndef _db4_psi():\n    \"\"\"db4 wavelet function. [paper] Methods 2.1: \"the Daubechies of order 4 (factorization\n    in 6 levels) as the mother wavelet\"; the 6 levels are read as the cascade iterations\n    that give the wavelet's shape.\"\"\"\n    if \"db4\" not in _PSI:\n        _, psi, t = pywt.Wavelet(\"db4\").wavefun(level=6)\n        _PSI[\"db4\"] = (psi, t)\n    return _PSI[\"db4\"]\n\n\ndef scales_for(fs: float, fmin: float = 20.0, fmax: float = 450.0, n: int = 32):\n    \"\"\"Scales whose db4 pseudo-frequency (centre frequency times fs over scale, as MATLAB\n    scal2frq) spans fmin to fmax, log-spaced. [claims] header, a standard choice.\"\"\"\n    cf = pywt.central_frequency(\"db4\")\n    freqs = np.geomspace(fmax, fmin, n)\n    return cf * fs / freqs, freqs\n\n\ndef cwt_db4(x: np.ndarray, scales: np.ndarray) -> np.ndarray:\n    \"\"\"C[a, b] = 1/sqrt(a) sum_n x[n] psi((n - b)/a), the wavelet centred on b.\"\"\"\n    psi, t = _db4_psi()\n    out = np.empty((len(scales), len(x)))\n    for k, a in enumerate(scales):\n        tt = np.arange(0, t[-1] * a + 1) / a\n        w = np.interp(tt, t, psi) / np.sqrt(a)\n        out[k] = signal.fftconvolve(x, w[::-1], mode=\"same\")\n    return out\n\n\n# ---------------------------------------------------------------- co-contraction by CWT\n\ndef runs(mask: np.ndarray) -> list[tuple[int, int]]:\n    \"\"\"Contiguous runs of True as (start, stop) with stop exclusive.\"\"\"\n    m = np.r_[False, mask, False].astype(int)\n    d = np.diff(m)\n    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))\n\n\ndef coscalogram_intervals(w1: np.ndarray, w2: np.ndarray, freqs: np.ndarray, reading: str = \"a\",\n                          frac: float = 0.01):\n    \"\"\"Co-contraction intervals in one stride from the coscalogram W1 * conj(W2).\n\n    [paper] Methods 2.1: onset and offset are \"the beginning ... and the end of the time\n    interval when the coscalogram function surpassed 1% of the cross-energy-density peak in\n    the selected stride\". [claims] header readings: (a) the sum over scales of |C| at each\n    time exceeds 1% of its stride maximum; (b) any time-frequency point with |C| above 1% of\n    the stride's peak |C|; (c) as (b) on the signed C. Each contiguous run is one\n    co-contraction. Frequency content: (a) maximum and minimum frequency of the points\n    above the 1% threshold inside the interval (for reading (a) of the time threshold, the\n    points of |C| above 1% of the stride peak |C|).\n    Returns a list of (start, stop, fmax, fmin).\n    \"\"\"\n    c = w1 * w2  # real wavelet: the conjugate changes nothing\n    a = np.abs(c)\n    if reading == \"a\":\n        prof = a.sum(axis=0)\n        mask = prof > frac * prof.max()\n        tf = a > frac * a.max()\n    elif reading == \"b\":\n        tf = a > frac * a.max()\n        mask = tf.any(axis=0)\n    else:\n        tf = c > frac * c.max()\n        mask = tf.any(axis=0)\n    out = []\n    for s, e in runs(mask):\n        sub = tf[:, s:e].any(axis=1)\n        if sub.any():\n            f = freqs[sub]\n            out.append((s, e, f.max(), f.min()))\n        else:\n            out.append((s, e, np.nan, np.nan))\n    return out\n\n\n# ---------------------------------------------------------------- double threshold (Bonato et al.)\n\ndef noise_sigma(x: np.ndarray, fs: float = FS, win_ms: float = 50.0, frac: float = 0.10) -> float:\n    \"\"\"SD of the lowest-energy 10% of 50 ms windows: [assumed] the noise level for the\n    detector and SNR reading (c) of the claims header.\"\"\"\n    n = int(win_ms * fs / 1000)\n    k = len(x) // n\n    e = (x[: k * n].reshape(k, n) ** 2).mean(axis=1)\n    q = np.sort(e)[: max(1, int(frac * k))]\n    return float(np.sqrt(q.mean()))\n\n\ndef double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta: float = 0.05,\n                     alpha: float = 0.05, min_ms: float = 30.0) -> np.ndarray:\n    \"\"\"Bonato et al. (1998) double-threshold detector, the paper's ref. 36.\n\n    The test statistic is the sum of squares of two successive samples over the noise\n    variance, chi-square with 2 degrees of freedom under noise; the first threshold zeta\n    gives a per-test false alarm p_zeta; an activation is declared where at least r0 of m\n    successive tests exceed zeta, r0 the smallest giving a false alarm below alpha.\n    [claims] header: Bonato's settings, false alarm 0.05, activations shorter than 30 ms\n    discarded, stated there as an assumption; m = 15 pair tests (15 ms at 2 kHz) and\n    p_zeta = 0.05 are [assumed], as the paper gives no values. Returns a boolean mask.\n    \"\"\"\n    n2 = len(x) // 2\n    z = (x[: 2 * n2: 2] ** 2 + x[1: 2 * n2: 2] ** 2) / sigma_n ** 2\n    zeta = -2 * np.log(p_zeta)\n    r0 = next(r for r in range(1, m + 1) if stats.binom.sf(r - 1, m, p_zeta) < alpha)\n    hit = (z > zeta).astype(int)\n    cnt = np.convolve(hit, np.ones(m, int), mode=\"same\")\n    act2 = cnt >= r0\n    act = np.repeat(act2, 2)\n    act = np.r_[act, np.zeros(len(x) - len(act), bool)]\n    n_min = int(min_ms * fs / 1000)\n    for s, e in runs(act):\n        if e - s < n_min:\n            act[s:e] = False\n    return act\n\n\n# ---------------------------------------------------------------- SNR\n\ndef snr_db(x: np.ndarray, active: np.ndarray) -> float:\n    \"\"\"[paper] Equation 3, SNR = 10 log10(sigma_s^2 / sigma_n^2); sigma_s from samples inside\n    activations and sigma_n from samples outside them ([claims] header, SNR reading (a)).\"\"\"\n    return float(10 * np.log10(np.var(x[active]) / np.var(x[~active])))\n\n\ndef snr_db_floor(x: np.ndarray, active: np.ndarray, fs: float = FS) -> float:\n    \"\"\"SNR reading (c): sigma_n from the lowest-energy 10% of 50 ms windows.\"\"\"\n    return float(10 * np.log10(np.var(x[active]) / noise_sigma(x, fs) ** 2))\n\n\ndef compare(a, b):\n    \"\"\"[paper] Methods 2.4: Shapiro-Wilk on each; two-tailed non-paired t-test when both are\n    normal, otherwise Mann-Whitney. Returns (test name, p).\"\"\"\n    a, b = np.asarray(a, float), np.asarray(b, float)\n    a, b = a[np.isfinite(a)], b[np.isfinite(b)]\n    normal = all(len(v) >= 3 and stats.shapiro(v).pvalue > 0.05 for v in (a, b))\n    if normal:\n        return \"t-test\", float(stats.ttest_ind(a, b).pvalue)\n    return \"Mann-Whitney\", float(stats.mannwhitneyu(a, b, alternative=\"two-sided\").pvalue)\n\n\ndef compare_many(groups):\n    \"\"\"[paper] Methods 2.4: ANOVA when every group is normal, otherwise Kruskal-Wallis.\"\"\"\n    groups = [np.asarray(g, float) for g in groups]\n    normal = all(stats.shapiro(g).pvalue > 0.05 for g in groups)\n    if normal:\n        return \"ANOVA\", float(stats.f_oneway(*groups).pvalue)\n    return \"Kruskal-Wallis\", float(stats.kruskal(*groups).pvalue)\n"
}
```

```
File created successfully at: entries/nardo-2022/cocontraction.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now testing channel classification and stride segmentation on all 31 records.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, numpy as np, cocontraction as cc
t=time.time()
names=cc.record_names(); print(names)
tot={"LT":[0,0],"RT":[0,0]}
for r in names:
    rec=cc.load(r)
    kinds=cc.classify_channels(rec.d_signal)
    cm=cc.channel_map(rec.sig_name,kinds)
    mism=[(i,rec.sig_name[i],k) for i,k in enumerate(kinds) if not rec.sig_name[i].startswith(k)]
    s=f"{r:4s} "
    for leg in ("LT","RT"):
        ph=cc.phases_from_levels(cc.foot_levels(rec,cm[leg]["baso"]))
        cyc,ok,_=cc.strides(ph)
        tot[leg][0]+=len(cyc); tot[leg][1]+=ok.sum()
        frac=np.bincount(ph,minlength=4)/len(ph)
        s+=f"{leg} n={len(cyc)} ok={ok.sum()} ph={np.round(frac,2)} TA={rec.sig_name[cm[leg]['TA']]} GL={rec.sig_name[cm[leg]['GL']]} | "
    print(s, "MISLABEL" if mism else "", mism)
print(tot, time.time()-t)
EOF
```

```
['S01', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'S11', 'S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S18', 'S19', 'S20', 'S21', 'S22', 'S23', 'S24', 'S25', 'S26', 'S27', 'S28', 'S29', 'S30', 'S31']
S01  LT n=268 ok=253 ph=[0.06 0.32 0.24 0.38] TA=semg LT TIB.A GL=semg LT LAT.G | RT n=269 ok=258 ph=[0.07 0.31 0.19 0.43] TA=semg RT TIB.A GL=semg RT LAT.G |   []
S2   LT n=254 ok=233 ph=[0.04 0.21 0.34 0.41] TA=semg LT TIB.A GL=semg LT LAT.G | RT n=255 ok=219 ph=[0.04 0.22 0.32 0.42] TA=semg RT TIB.A GL=semg RT LAT.G |   []
S3   LT n=228 ok=196 ph=[0.1  0.25 0.21 0.43] TA=semg LT TIB.A GL=semg LT LAT.G | RT n=224 ok=211 ph=[0.09 0.3  0.17 0.43] TA=semg RT TIB.A GL=semg RT LAT.G |   []
S4   LT n=238 ok=213 ph=[0.05 0.34 0.24 0.36] TA=semg LT TIB.A GL=semg LT LAT.G | RT n=240 ok=218 ph=[0.05 0.34 0.24 0.38] TA=semg RT TIB.A GL=semg RT LAT.G |   []
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
  File "entries/nardo-2022/cocontraction.py", line 96, in channel_map
    assert len(baso) == 2, (names, kinds)
           ^^^^^^^^^^^^^^
AssertionError: (['baso LT FOOT', 'gonio LT KNEE', 'semg LT TIB.A', 'semg LT LAT.G', 'semg LT REC.F', 'semg LT HAM', 'semg LT LAT.V', 'baso RT FOOT', 'gonio RT KNEE', 'semg RT TIB.A', 'semg RT LAT.G', 'semg RT REC.F', 'semg RT HAM', 'semg RT LAT.V'], ['baso', 'gonio', 'semg', 'semg', 'semg', 'semg', 'semg', 'gonio', 'gonio', 'semg', 'semg', 'semg', 'semg', 'semg'])
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, cocontraction as cc
for r in ["S5","S2","S21","S13"]:
    rec=cc.load(r)
    for i,n in enumerate(rec.sig_name):
        x=rec.d_signal[:,i].astype(float)
        h,_=np.histogram(x,bins=100)
        top3=np.sort(h)[-4:].sum()/len(x)
        hf=np.std(np.diff(x))/np.std(x)
        if hf<0.15: print(r,i,n,round(top3,3),round(hf,4))
EOF
```

```
S5 0 baso LT FOOT 0.823 0.0402
S5 1 gonio LT KNEE 0.185 0.0065
S5 7 baso RT FOOT 0.827 0.0442
S5 8 gonio RT KNEE 0.181 0.0063
S2 0 baso LT FOOT 0.921 0.0339
S2 1 gonio LT KNEE 0.115 0.0065
S2 7 baso RT FOOT 0.9 0.0345
S2 8 gonio RT KNEE 0.126 0.0071
S21 0 baso LT FOOT 0.913 0.0324
S21 1 semg LT TIB.A 0.124 0.0068
S21 7 gonio RT HIP 0.901 0.0324
S21 8 gonio RT KNEE 0.131 0.0078
S13 0 baso LT FOOT 0.859 0.0325
S13 6 baso RT FOOT 0.938 0.0318
S13 7 gonio RT HIP 0.114 0.0089
S13 8 gonio RT KNEE 0.166 0.0065
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
old=s[s.index("        else:\n            # A coded footswitch"):s.index("    return kinds")]
new='''        else:
            # A coded footswitch spends most of the time on a few levels: the four fullest
            # of 100 equal bins over its range hold most samples (over 0.7; goniometers below 0.3).
            h, _ = np.histogram(x, bins=100)
            kinds.append("baso" if np.sort(h)[-4:].sum() / len(x) > 0.5 else "gonio")
'''
s=s.replace(old,new); open(p,"w").write(s)
EOF
grep -n "fullest" -A3 cocontraction.py
```

```
78:            # A coded footswitch spends most of the time on a few levels: the four fullest
79-            # of 100 equal bins over its range hold most samples (over 0.7; goniometers below 0.3).
80-            h, _ = np.histogram(x, bins=100)
81-            kinds.append("baso" if np.sort(h)[-4:].sum() / len(x) > 0.5 else "gonio")
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, numpy as np, cocontraction as cc
t=time.time()
names=cc.record_names()
tot={"LT":[0,0],"RT":[0,0]}
for r in names:
    rec=cc.load(r)
    kinds=cc.classify_channels(rec.d_signal)
    cm=cc.channel_map(rec.sig_name,kinds)
    mism=[(i,rec.sig_name[i],k) for i,k in enumerate(kinds) if not rec.sig_name[i].startswith(k)]
    s=f"{r:4s} "
    for leg in ("LT","RT"):
        ph=cc.phases_from_levels(cc.foot_levels(rec,cm[leg]["baso"]))
        cyc,ok,_=cc.strides(ph)
        tot[leg][0]+=len(cyc); tot[leg][1]+=ok.sum()
        frac=np.bincount(ph,minlength=4)/len(ph)
        s+=f"{leg} n={len(cyc)} ok={ok.sum()} ph={np.round(frac,2)} TA={rec.sig_name[cm[leg]['TA']][5:]} GL={rec.sig_name[cm[leg]['GL']][5:]} | "
    print(s, "MISLABEL" if mism else "", mism)
print(tot, time.time()-t)
EOF
```

```
S01  LT n=268 ok=253 ph=[0.06 0.32 0.24 0.38] TA=LT TIB.A GL=LT LAT.G | RT n=269 ok=258 ph=[0.07 0.31 0.19 0.43] TA=RT TIB.A GL=RT LAT.G |   []
S2   LT n=254 ok=233 ph=[0.04 0.21 0.34 0.41] TA=LT TIB.A GL=LT LAT.G | RT n=255 ok=219 ph=[0.04 0.22 0.32 0.42] TA=RT TIB.A GL=RT LAT.G |   []
S3   LT n=228 ok=196 ph=[0.1  0.25 0.21 0.43] TA=LT TIB.A GL=LT LAT.G | RT n=224 ok=211 ph=[0.09 0.3  0.17 0.43] TA=RT TIB.A GL=RT LAT.G |   []
S4   LT n=238 ok=213 ph=[0.05 0.34 0.24 0.36] TA=LT TIB.A GL=LT LAT.G | RT n=240 ok=218 ph=[0.05 0.34 0.24 0.38] TA=RT TIB.A GL=RT LAT.G |   []
S5   LT n=295 ok=291 ph=[0.08 0.16 0.32 0.44] TA=LT TIB.A GL=LT LAT.G | RT n=303 ok=283 ph=[0.   0.21 0.33 0.45] TA=RT TIB.A GL=RT LAT.G |   []
S6   LT n=271 ok=268 ph=[0.06 0.31 0.21 0.43] TA=LT TIB.A GL=LT LAT.G | RT n=271 ok=270 ph=[0.05 0.32 0.22 0.42] TA=RT TIB.A GL=RT LAT.G |   []
S7   LT n=270 ok=243 ph=[0.07 0.24 0.3  0.4 ] TA=LT TIB.A GL=LT LAT.G | RT n=270 ok=240 ph=[0.05 0.29 0.24 0.41] TA=RT TIB.A GL=RT LAT.G |   []
S8   LT n=222 ok=179 ph=[0.03 0.3  0.27 0.41] TA=LT TIB.A GL=LT LAT.G | RT n=222 ok=184 ph=[0.03 0.26 0.31 0.4 ] TA=RT TIB.A GL=RT LAT.G |   []
S9   LT n=235 ok=207 ph=[0.05 0.31 0.19 0.45] TA=LT TIB.A GL=LT LAT.G | RT n=233 ok=217 ph=[0.04 0.33 0.23 0.4 ] TA=RT TIB.A GL=RT LAT.G |   []
S10  LT n=215 ok=190 ph=[0.07 0.35 0.19 0.39] TA=LT TIB.A GL=LT LAT.G | RT n=214 ok=192 ph=[0.07 0.34 0.21 0.38] TA=RT TIB.A GL=RT LAT.G |   []
S11  LT n=228 ok=214 ph=[0.08 0.4  0.2  0.33] TA=LT TIB.A GL=LT LAT.G | RT n=225 ok=219 ph=[0.06 0.35 0.24 0.35] TA=RT TIB.A GL=RT LAT.G |   []
S12  LT n=301 ok=291 ph=[0.1  0.2  0.2  0.51] TA=LT TIB.A GL=LT LAT.G | RT n=302 ok=284 ph=[0.08 0.26 0.18 0.48] TA=RT TIB.A GL=RT LAT.G |   []
S13  LT n=221 ok=216 ph=[0.05 0.32 0.19 0.45] TA=LT TIB.A GL=LT LAT.G | RT n=220 ok=218 ph=[0.03 0.34 0.2  0.43] TA=RT TIB.A GL=RT LAT.G |   []
S14  LT n=286 ok=267 ph=[0.08 0.31 0.18 0.43] TA=LT TIB.A GL=LT LAT.G | RT n=286 ok=259 ph=[0.18 0.24 0.17 0.41] TA=RT TIB.A GL=
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, wfdb
rec=wfdb.rdrecord("S24",pn_dir="semg/1.0.1",physical=False)
for i in [2,3,4,5]:
    x=rec.d_signal[:,i].astype(float); h,_=np.histogram(x,bins=100)
    print(i, rec.sig_name[i], np.std(np.diff(x))/np.std(x), np.sort(h)[-4:].sum()/len(x), np.percentile(x,[0,1,50,99,100]), np.mean(np.abs(x)>32000))
EOF
```

```
2 semg LT TIB.A 0.5599843329100164 0.765935994622652 [-32767.  -4441.   2392.   8132.  32767.] 5.896214826621803e-06
3 semg LT LAT.G 0.4091835126055382 0.8121190799546385 [-32767.  -3427.   3597.   9771.  32767.] 5.896214826621803e-06
4 semg LT REC.F 0.14649334566224426 0.7003484662962534 [-32767. -11096.  -2552.   6512.  32767.] 7.86161976882907e-06
5 semg LT HAM 0.3547259738761637 0.7460991625409541 [-32767.  -4340.   1085.   5642.  32767.] 5.896214826621803e-06
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
a=s.index("    kinds = []\n    for x in d.T"); b=s.index("    return kinds")
new='''    kinds = []
    for x in d.T.astype(float):
        hf = np.std(np.diff(x)) / (np.std(x) + 1e-12)
        # A coded footswitch spends most of the time on a few levels: the four fullest of 100
        # equal bins between its 0.5th and 99.5th percentiles hold most samples.
        h, _ = np.histogram(x, bins=100, range=tuple(np.percentile(x, [0.5, 99.5])))
        steps = np.sort(h)[-4:].sum() / len(x)
        if hf > 0.1:
            kinds.append("semg")
        elif hf > 0.015 and steps > 0.5:
            kinds.append("baso")
        else:
            kinds.append("gonio")
'''
s=s[:a]+new+s[b:]; open(p,"w").write(s)
EOF
sed -n 66,90p cocontraction.py
```

```
"""Kind of each channel from its values, independent of the header labels.

    A footswitch (basographic) channel holds a few steady levels, so most successive
    samples are equal and the signal changes slowly; a goniometer changes slowly; sEMG
    changes fast. hf is the SD of the first difference over the SD of the signal.
    """
    kinds = []
    for x in d.T.astype(float):
        hf = np.std(np.diff(x)) / (np.std(x) + 1e-12)
        # A coded footswitch spends most of the time on a few levels: the four fullest of 100
        # equal bins between its 0.5th and 99.5th percentiles hold most samples.
        h, _ = np.histogram(x, bins=100, range=tuple(np.percentile(x, [0.5, 99.5])))
        steps = np.sort(h)[-4:].sum() / len(x)
        if hf > 0.1:
            kinds.append("semg")
        elif hf > 0.015 and steps > 0.5:
            kinds.append("baso")
        else:
            kinds.append("gonio")
    return kinds
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
a=s.index("def cwt_db4"); b=s.index("# ---------------------------------------------------------------- co-contraction by CWT")
new='''def cwt_db4(x: np.ndarray, scales: np.ndarray, nfft: int | None = None) -> np.ndarray:
    """C[a, b] = 1/sqrt(a) sum_n x[n] psi((n - b)/a), the wavelet centred on b, by FFT
    (linear, zero-padded convolution)."""
    psi, t = _db4_psi()
    kernels = []
    for a in scales:
        tt = np.arange(0, t[-1] * a + 1) / a
        kernels.append((np.interp(tt, t, psi) / np.sqrt(a))[::-1])
    longest = max(len(k) for k in kernels)
    n = nfft or int(2 ** np.ceil(np.log2(len(x) + longest)))
    X = np.fft.rfft(x, n)
    out = np.empty((len(scales), len(x)))
    for i, k in enumerate(kernels):
        y = np.fft.irfft(X * np.fft.rfft(k, n), n)
        h = (len(k) - 1) // 2
        out[i] = y[h:h + len(x)]
    return out


class CWTBank:
    """The db4 kernels for a set of scales, transformed once for a fixed FFT length."""

    def __init__(self, scales: np.ndarray, nfft: int):
        psi, t = _db4_psi()
        self.nfft = nfft
        self.K, self.h = [], []
        for a in scales:
            tt = np.arange(0, t[-1] * a + 1) / a
            k = (np.interp(tt, t, psi) / np.sqrt(a))[::-1]
            self.K.append(np.fft.rfft(k, nfft))
            self.h.append((len(k) - 1) // 2)
        self.K = np.array(self.K)
        self.longest = max(int(t[-1] * a + 1) for a in scales)

    def __call__(self, x: np.ndarray) -> np.ndarray:
        assert len(x) + self.longest <= self.nfft
        y = np.fft.irfft(np.fft.rfft(x, self.nfft)[None, :] * self.K, self.nfft, axis=1)
        return np.array([y[i, h:h + len(x)] for i, h in enumerate(self.h)])


'''
s=s[:a]+new+s[b:]; open(p,"w").write(s)
EOF
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF'
import numpy as np, cocontraction as cc, time
x=np.random.default_rng(0).standard_normal(2300)
sc,f=cc.scales_for(2000.)
a=cc.cwt_db4(x,sc); B=cc.CWTBank(sc,8192); b=B(x)
print(np.abs(a-b).max(), np.abs(a).max())
t=time.time()
for _ in range(100): B(x)
print((time.time()-t)/100)
# check frequency mapping: sine at 100 Hz
s=np.sin(2*np.pi*100*np.arange(4000)/2000); w=B(s[:2300]); print(f[np.argmax((w[:,500:1800]**2).mean(1))])
s=np.sin(2*np.pi*300*np.arange(4000)/2000); w=B(s[:2300]); print(f[np.argmax((w[:,500:1800]**2).mean(1))])
EOF
```

```
1.7763568394002505e-15 3.9358810201476198
0.0019347596168518067
90.22187725600348
272.34446872363554
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/nardo-2022/cocontraction.py <<'EOF'


# ---------------------------------------------------------------- one leg of one record

def overlaps(a: np.ndarray, b: np.ndarray) -> list[tuple[int, int]]:
    """Co-contraction by DT: the runs where both activation masks are on ([paper] Methods 2.3,
    "the superimposition between the activation intervals, assessed by DT, for TA and GL in
    the same stride")."""
    return runs(a & b)


def process_leg(rec, leg: str, cmap: dict, denoise_modes=("sln", "mln"), readings=("a", "b", "c"),
                cwt_mode: str = "sln", fs: float = FS):
    """Everything the claims need from one leg of one record.

    Returns (snr, strides_df, cocos_df):
      snr: one row per muscle and denoising mode with SNR readings (a), (b), (c) of the raw
        (band-passed) and the denoised signal;
      strides_df: one row per stride (start, stop, toe-off, kept by the outlier rule);
      cocos_df: one row per co-contraction, by method (CWT reading a/b/c, or DT), with onset and
        offset in samples from the heel strike and, for CWT, its maximum and minimum frequency.
    """
    ch = cmap[leg]
    ph = phases_from_levels(foot_levels(rec, ch["baso"]))
    cyc, ok, ph = strides(ph, fs)
    sig = {m: bandpass(physical(rec, ch[m]), fs) for m in ("TA", "GL")}
    den = {(m, mode): denoise(sig[m], mode) for m in sig for mode in denoise_modes}
    act = {}
    snr_rows = []
    for m in sig:
        for mode in denoise_modes:
            d = den[(m, mode)]
            a = double_threshold(d, noise_sigma(d, fs), fs)
            act[(m, mode)] = a
            row = {"muscle": m, "denoise": mode, "active_frac": a.mean()}
            for kind, x in (("raw", sig[m]), ("den", d)):
                row[f"{kind}_a"] = snr_db(x, a)
                per = []
                for s, e in cyc[ok]:
                    aa = a[s:e]
                    if 0.05 < aa.mean() < 0.95:
                        per.append(snr_db(x[s:e], aa))
                row[f"{kind}_b"] = float(np.mean(per)) if per else np.nan
                row[f"{kind}_c"] = snr_db_floor(x, a, fs)
            snr_rows.append(row)
    snr = pd.DataFrame(snr_rows)

    scales, freqs = scales_for(fs)
    lens = cyc[:, 1] - cyc[:, 0]
    nfft = int(2 ** np.ceil(np.log2(lens.max() + 7 * scales.max() + 2))) if len(lens) else 1024
    bank = CWTBank(scales, nfft)
    rows, srows = [], []
    for k, (s, e) in enumerate(cyc):
        p = ph[s:e]
        swing = np.flatnonzero(p == 3)
        toe = int(swing[0]) if len(swing) else e - s
        srows.append({"stride": k, "start": s, "stop": e, "toe_off": toe, "ok": bool(ok[k])})
        if not ok[k]:
            continue
        w1, w2 = bank(den[("TA", cwt_mode)][s:e]), bank(den[("GL", cwt_mode)][s:e])
        for r in readings:
            for j, (a0, a1, fmax, fmin) in enumerate(coscalogram_intervals(w1, w2, freqs, r)):
                rows.append({"stride": k, "method": f"cwt_{r}", "n": j, "on": a0, "off": a1,
                             "fmax": fmax, "fmin": fmin})
        for j, (a0, a1) in enumerate(overlaps(act[("TA", cwt_mode)][s:e], act[("GL", cwt_mode)][s:e])):
            rows.append({"stride": k, "method": "dt", "n": j, "on": a0, "off": a1,
                         "fmax": np.nan, "fmin": np.nan})
    cocos = pd.DataFrame(rows, columns=["stride", "method", "n", "on", "off", "fmax", "fmin"])
    return snr, pd.DataFrame(srows), cocos
EOF
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, resource, numpy as np, pandas as pd, cocontraction as cc
pd.set_option("display.width",200)
t=time.time()
rec=cc.load("S2"); cm=cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))
print("load",time.time()-t)
snr,st,co=cc.process_leg(rec,"RT",cm)
print("proc",time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
print(snr.round(2))
print(co.groupby("method").size()/st.ok.sum())
co=co.merge(st,on="stride")
co["on_pct"]=100*co.on/(co.stop-co.start); co["off_pct"]=100*co.off/(co.stop-co.start)
print(co.groupby("method")[["on_pct","off_pct","fmax","fmin"]].describe().round(1).T)
EOF
```

```
load 0.8405210971832275
proc 1.3270478248596191 0.327656 GB
  muscle denoise  active_frac  raw_a  raw_b  raw_c  den_a  den_b  den_c
0     TA     sln         0.83  24.95  24.88  25.67  30.82  31.26  32.23
1     TA     mln         0.83  19.03  19.40  25.67  47.17  49.84  50.79
2     GL     sln         0.78  27.33  26.32  28.03  35.73  34.95  37.54
3     GL     mln         0.83  23.69  23.35  27.79  54.27  54.97  56.81
method
cwt_a    42.063927
cwt_b    42.675799
cwt_c    65.173516
dt        8.534247
dtype: float64
method          cwt_a   cwt_b    cwt_c      dt
on_pct  count  9212.0  9346.0  14273.0  1869.0
        mean     50.0    49.6     50.7    44.9
        std      29.5    29.3     30.2    30.4
        min       0.0     0.0      0.0     0.0
        25%      21.9    21.1     23.8    18.6
        50%      57.7    56.8     54.9    46.2
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, cocontraction as cc
for r,leg in [("S2","RT"),("S5","RT"),("S10","LT"),("S01","RT")]:
    rec=cc.load(r); cm=cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))
    for m in ("TA","GL"):
        x=cc.bandpass(cc.physical(rec,cm[leg][m])); d=cc.denoise(x,"sln")
        sr=cc.noise_sigma(x); sd=cc.noise_sigma(d)
        a1=cc.double_threshold(x,sr); a2=cc.double_threshold(d,sr); a3=cc.double_threshold(d,sd)
        print(r,leg,m,"frac raw/raw",a1.mean().round(2),"den/rawsigma",a2.mean().round(2),"den/densigma",a3.mean().round(2),
              "SNR raw a1", round(cc.snr_db(x,a1),1), "den a1",round(cc.snr_db(d,a1),1), "raw c", round(cc.snr_db_floor(x,a1),1),"den c",round(cc.snr_db_floor(d,a1),1), "sd/sr",round(sd/sr,3))
EOF
```

```
S2 RT TA frac raw/raw 0.77 den/rawsigma 0.64 den/densigma 0.83 SNR raw a1 24.0 den a1 28.2 raw c 26.0 den c 32.6 sd/sr 0.455
S2 RT GL frac raw/raw 0.64 den/rawsigma 0.5 den/densigma 0.78 SNR raw a1 26.9 den a1 32.5 raw c 28.9 den c 38.4 sd/sr 0.328
S5 RT TA frac raw/raw 0.81 den/rawsigma 0.72 den/densigma 0.84 SNR raw a1 16.1 den a1 19.3 raw c 17.8 den c 22.2 sd/sr 0.56
S5 RT GL frac raw/raw 0.66 den/rawsigma 0.48 den/densigma 0.75 SNR raw a1 13.7 den a1 16.8 raw c 15.7 den c 20.4 sd/sr 0.542
S10 LT TA frac raw/raw 0.85 den/rawsigma 0.72 den/densigma 0.88 SNR raw a1 21.6 den a1 26.2 raw c 23.0 den c 30.5 sd/sr 0.396
S10 LT GL frac raw/raw 0.66 den/rawsigma 0.48 den/densigma 0.76 SNR raw a1 21.2 den a1 25.9 raw c 23.3 den c 30.7 sd/sr 0.414
S01 RT TA frac raw/raw 0.79 den/rawsigma 0.66 den/densigma 0.85 SNR raw a1 25.3 den a1 29.1 raw c 27.7 den c 34.7 sd/sr 0.433
S01 RT GL frac raw/raw 0.62 den/rawsigma 0.45 den/densigma 0.73 SNR raw a1 19.6 den a1 22.7 raw c 21.8 den c 26.6 sd/sr 0.565
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
s=s.replace('''def coscalogram_intervals(w1: np.ndarray, w2: np.ndarray, freqs: np.ndarray, reading: str = "a",
                          frac: float = 0.01):''','''def clean_mask(mask: np.ndarray, n_min: int) -> np.ndarray:
    """Fill gaps shorter than n_min samples, then drop runs shorter than n_min."""
    m = mask.copy()
    r = runs(m)
    for (s0, e0), (s1, e1) in zip(r[:-1], r[1:]):
        if s1 - e0 < n_min:
            m[e0:s1] = True
    for s0, e0 in runs(m):
        if e0 - s0 < n_min:
            m[s0:e0] = False
    return m


def coscalogram_intervals(w1: np.ndarray, w2: np.ndarray, freqs: np.ndarray, reading: str = "a",
                          frac: float = 0.01, n_min: int = 0):''')
s=s.replace('''    co-contraction. Frequency content:''','''    co-contraction. With n_min > 0, gaps and runs shorter than n_min samples are merged and
    dropped (clean_mask): [assumed] the coefficients of a real wavelet oscillate, so |C| dips
    to near zero within one burst and the raw rule splits a burst into many runs; the 30 ms
    used is the minimum activation length of the DT reference ([claims] header). Frequency content:''')
s=s.replace('''        mask = tf.any(axis=0)
    out = []''','''        mask = tf.any(axis=0)
    if n_min:
        mask = clean_mask(mask, n_min)
    out = []''')
open(p,"w").write(s)
EOF
grep -n "n_min" cocontraction.py | head
```

```
Mon Dec 21 05:34:21 UTC 2026
166:    n_min = int(min_phase_ms * fs / 1000)
170:        if b - a < n_min and a > 0:
291:def clean_mask(mask: np.ndarray, n_min: int) -> np.ndarray:
292:    """Fill gaps shorter than n_min samples, then drop runs shorter than n_min."""
296:        if s1 - e0 < n_min:
299:        if e0 - s0 < n_min:
305:                          frac: float = 0.01, n_min: int = 0):
313:    co-contraction. With n_min > 0, gaps and runs shorter than n_min samples are merged and
333:    if n_min:
334:        mask = clean_mask(mask, n_min)
```

**Agent**

It's 05:34, so there's more time than I thought. Next I'm looking at what the cleaned CWT rule gives on one leg.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, cocontraction as cc
rec=cc.load("S2"); cm=cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))
leg="RT"
ph=cc.phases_from_levels(cc.foot_levels(rec,cm[leg]["baso"])); cyc,ok,ph=cc.strides(ph)
x={m:cc.bandpass(cc.physical(rec,cm[leg][m])) for m in ("TA","GL")}
d={m:cc.denoise(x[m]) for m in x}
sc,fr=cc.scales_for(2000.); B=cc.CWTBank(sc,8192)
res=[]
for k,(s,e) in enumerate(cyc[ok][:60]):
    w1,w2=B(d["TA"][s:e]),B(d["GL"][s:e])
    a=np.abs(w1*w2); prof=a.sum(0)
    for r in "abc":
        for nm in (0,60):
            iv=cc.coscalogram_intervals(w1,w2,fr,r,n_min=nm)
            res.append((k,r,nm,len(iv), sum(e1-s1 for s1,e1,_,_ in iv)/(e-s)))
    if k<3:
        # profile shape: fraction above 1%,5%,10%,50%
        print([np.mean(prof>q*prof.max()).round(2) for q in (0.01,0.05,0.1,0.25,0.5)], [np.mean(a>q*a.max()).round(3) for q in (0.01,0.05,0.1)])
df=pd.DataFrame(res,columns=["k","r","nmin","n","cover"])
print(df.groupby(["r","nmin"])[["n","cover"]].describe().round(2))
EOF
```

```
[np.float64(0.67), np.float64(0.36), np.float64(0.19), np.float64(0.06), np.float64(0.01)] [np.float64(0.259), np.float64(0.083), np.float64(0.037)]
[np.float64(0.57), np.float64(0.26), np.float64(0.14), np.float64(0.03), np.float64(0.01)] [np.float64(0.215), np.float64(0.068), np.float64(0.031)]
[np.float64(0.47), np.float64(0.17), np.float64(0.08), np.float64(0.02), np.float64(0.01)] [np.float64(0.18), np.float64(0.051), np.float64(0.022)]
           n                             ...                              
       count   mean    std   min    25%  ...   min   25%   50%   75%   max
r nmin                                   ...                              
a 0     60.0  42.13  10.57  20.0  34.75  ...  0.17  0.43  0.55  0.63  0.79
  60    60.0   4.07   1.16   1.0   3.00  ...  0.19  0.54  0.68  0.77  1.00
b 0     60.0  43.18  10.89  17.0  36.75  ...  0.18  0.49  0.63  0.69  0.88
  60    60.0   3.83   1.17   1.0   3.00  ...  0.26  0.61  0.75  0.83  1.00
c 0     60.0  61.65  17.37  24.0  56.75  ...  0.13  0.41  0.50  0.60  0.73
  60    60.0   3.88   1.21   2.0   3.00  ...  0.15  0.53  0.70  0.81  0.93

[6 rows x 16 columns]
Shell cwd was reset to
```

**Agent**

Cleaning at 30 ms gives about 4 co-contractions per stride, against about 42 without it. Next I'm writing the simulation (Methods 2.2) in the helper.

**Agent calls Bash**

```bash
cat >> entries/nardo-2022/cocontraction.py <<'EOF'


# ---------------------------------------------------------------- simulation (Methods 2.2)

SIM_FS = 1000.0  # [paper] Methods 2.2, "a sampling frequency of fs = 1000 Hz, and a time window of =1 s"
SIM_SNRS = (5, 10, 15, 20)  # [paper] Methods 2.2


def simulate_muscle(rng, snr: float, centre: float, sd: float, alpha: float, fs: float = SIM_FS,
                    T: float = 1.0):
    """One simulated sEMG signal and its ground-truth onset and offset (samples).

    [paper] Methods 2.2: a zero-mean Gaussian series band-pass filtered at 80 and 120 Hz,
    "truncated to simulate the sEMG activity due to the muscle activation", with time
    support 2 x alpha x sigma, plus independent zero-mean Gaussian background noise; the
    level set by the SNR of Equation 3. Read here as: the band-limited series is modulated
    by a Gaussian function of time with SD `sd`, truncated at +-alpha*sd (the dashed red
    truncated Gaussian of Figure 2), so that the activity runs from centre - alpha*sd to
    centre + alpha*sd. [assumed] fourth-order zero-phase Butterworth band-pass; sigma_s is
    the SD of the activity over its support and sigma_n that of the background noise (1).
    """
    n = int(T * fs)
    t = np.arange(n) / fs
    sos = signal.butter(4, [80, 120], btype="band", fs=fs, output="sos")
    bl = signal.sosfiltfilt(sos, rng.standard_normal(n))
    bl /= bl.std()
    on, off = centre - alpha * sd, centre + alpha * sd
    env = np.exp(-0.5 * ((t - centre) / sd) ** 2) * ((t >= on) & (t <= off))
    act = env * bl
    sup = (t >= on) & (t <= off)
    act *= 10 ** (snr / 20) / act[sup].std()
    x = act + rng.standard_normal(n)
    return x, int(np.ceil(on * fs)), int(np.floor(off * fs))


def simulate_pair(rng, snr: float, fs: float = SIM_FS):
    """Two simulated muscles whose activities overlap; the overlap is the ground-truth
    co-contraction ([paper] Methods 2.2, the yellow area of Figure 2).

    [assumed] (the paper gives no values): activity SD uniform in 40 to 100 ms, alpha uniform
    in 1.5 to 2.5 (support 120 to 500 ms), first centre uniform in 0.30 to 0.45 s, the second
    after it by a uniform fraction 0.3 to 0.8 of the sum of the two half-supports, so that
    they always overlap, and both supports inside the 1 s window.
    """
    while True:
        sd1, sd2 = rng.uniform(0.04, 0.10, 2)
        a1, a2 = rng.uniform(1.5, 2.5, 2)
        c1 = rng.uniform(0.30, 0.45)
        c2 = c1 + rng.uniform(0.3, 0.8) * (a1 * sd1 + a2 * sd2)
        if c1 - a1 * sd1 > 0.02 and c2 + a2 * sd2 < 0.98:
            break
    x1, on1, off1 = simulate_muscle(rng, snr, c1, sd1, a1, fs)
    x2, on2, off2 = simulate_muscle(rng, snr, c2, sd2, a2, fs)
    return x1, x2, (max(on1, on2), min(off1, off2))


def run_simulation(seed: int, n_pairs: int = 100, reading: str = "a", n_min_ms: float = 30.0,
                   denoise_mode: str = "sln", fs: float = SIM_FS) -> pd.DataFrame:
    """The CWT method on simulated pairs at each SNR. One row per detected interval, and one
    per pair with no detection. A detection is a true positive when it overlaps the
    ground-truth interval ([claims] sim-detection-accuracy criterion); onset and offset
    errors are taken from the true positive that overlaps it most.
    The signals go through the experimental pipeline: band-pass 20 to 450 Hz, denoising,
    CWT over 20 to 450 Hz, the 1% rule over the whole 1 s window."""
    rng = np.random.default_rng(seed)
    scales, freqs = scales_for(fs)
    bank = CWTBank(scales, 4096)
    n_min = int(n_min_ms * fs / 1000)
    rows = []
    for snr in SIM_SNRS:
        for k in range(n_pairs):
            x1, x2, (g_on, g_off) = simulate_pair(rng, snr, fs)
            d1 = denoise(bandpass(x1, fs), denoise_mode)
            d2 = denoise(bandpass(x2, fs), denoise_mode)
            iv = coscalogram_intervals(bank(d1), bank(d2), freqs, reading, n_min=n_min)
            ov = [max(0, min(e, g_off) - max(s, g_on)) for s, e, _, _ in iv]
            best = int(np.argmax(ov)) if iv and max(ov) > 0 else -1
            for j, (s, e, _, _) in enumerate(iv):
                rows.append({"snr": snr, "pair": k, "gt_on": g_on, "gt_off": g_off, "on": s, "off": e,
                             "tp": ov[j] > 0, "matched": j == best})
            if not iv:
                rows.append({"snr": snr, "pair": k, "gt_on": g_on, "gt_off": g_off, "on": np.nan,
                             "off": np.nan, "tp": False, "matched": False})
    df = pd.DataFrame(rows)
    df["td_on"] = (df.on - df.gt_on) / fs * 1000
    df["td_off"] = (df.off - df.gt_off) / fs * 1000
    return df
EOF
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, cocontraction as cc, time, zlib
t=time.time()
for r in "abc":
    df=cc.run_simulation(zlib.crc32(b"nardo-2022/sim-detection-accuracy"), n_pairs=50, reading=r)
    m=df[df.matched]
    g=df.groupby("snr")
    print(r, time.time()-t)
    print(pd.DataFrame({"recall":g.apply(lambda d: d[d.matched].pair.nunique()/50),
                        "precision":g.apply(lambda d: d.tp.sum()/d.on.notna().sum()),
                        "ndet":g.apply(lambda d: d.on.notna().sum()/50),
                        "td_on":m.groupby("snr").td_on.mean(),"td_on_sd":m.groupby("snr").td_on.std(),"td_on_med":m.groupby("snr").td_on.median(),
                        "td_off":m.groupby("snr").td_off.mean(),"td_off_sd":m.groupby("snr").td_off.std()}).round(2))
EOF
```

```
a 0.912128210067749
     recall  precision  ndet  td_on  td_on_sd  td_on_med  td_off  td_off_sd
snr                                                                        
5      0.92       0.53  1.74   4.33     49.23       16.0  -15.98      35.90
10     0.98       0.86  1.14  12.49     40.79       15.0  -11.88      26.73
15     1.00       0.98  1.02  -0.58     20.22       -1.0   -2.86      17.77
20     1.00       1.00  1.00  -2.82     18.39       -5.0    4.40      17.47
b 1.9078655242919922
     recall  precision  ndet  td_on  td_on_sd  td_on_med  td_off  td_off_sd
snr                                                                        
5      0.96       0.47  2.06  -8.54     55.44        3.5  -10.17      36.40
10     0.98       0.88  1.12  -1.90     75.58        9.0   -9.16      29.68
15     1.00       0.98  1.02  -6.16     27.74       -3.0   -0.62      18.18
20     1.00       0.98  1.02  -7.54     19.13       -8.5    6.34      18.43
c 2.898813486099243
     recall  precision  ndet  td_on  td_on_sd  td_on_med  td_off  td_off_sd
snr                                                                        
5      0.98       0.60  1.68 -29.94     86.09       -3.0    5.82      64.78
10     1.00       0.85  1.18   9.80     45.39       10.5   -5.84      38.26
15     1.00       0.94  1.06  -4.44     26.71       -1.5   -1.56      19.13
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
a=s.index("def process_leg("); b=s.index("# ---------------------------------------------------------------- simulation")
new='''CWT_CONFIGS = {
    # label: (denoising, threshold reading, minimum run and gap in ms)
    "cwt_a": ("sln", "a", 30.0),
    "cwt_b": ("sln", "b", 30.0),
    "cwt_c": ("sln", "c", 30.0),
    "cwt_a_mln": ("mln", "a", 30.0),
    "cwt_a_nomerge": ("sln", "a", 0.0),
}
DT_CONFIGS = {
    # label: (denoising, where the noise SD comes from)
    "dt": ("sln", "denoised"),
    "dt_rawsigma": ("sln", "bandpassed"),
    "dt_mln": ("mln", "denoised"),
}


def process_leg(rec, leg: str, cmap: dict, fs: float = FS):
    """Everything the claims need from one leg of one record.

    Returns (snr, strides_df, cocos_df):
      snr: one row per muscle and denoising mode, with SNR readings (a), (b), (c) of the raw
        (band-passed, not denoised) and of the denoised signal, all with the activation mask
        of the DT on that denoised signal ([assumed]: the same mask for raw and denoised, so
        that only the signal changes);
      strides_df: one row per stride: start and stop (samples), the ends of H and F and the
        toe-off (samples from the heel strike), and whether the stride is kept;
      cocos_df: one row per co-contraction in a kept stride, by method (CWT_CONFIGS and
        DT_CONFIGS), with onset and offset in samples from the heel strike and, for CWT,
        the maximum and minimum frequency.
    """
    ch = cmap[leg]
    ph = phases_from_levels(foot_levels(rec, ch["baso"]))
    cyc, ok, ph = strides(ph, fs)
    sig = {m: bandpass(physical(rec, ch[m]), fs) for m in ("TA", "GL")}
    den = {(m, mode): denoise(sig[m], mode) for m in sig for mode in ("sln", "mln")}
    act = {}
    for label, (mode, src) in DT_CONFIGS.items():
        for m in sig:
            ref = den[(m, mode)] if src == "denoised" else sig[m]
            act[(label, m)] = double_threshold(den[(m, mode)], noise_sigma(ref, fs), fs)
    snr_rows = []
    for m in sig:
        for mode, label in (("sln", "dt"), ("mln", "dt_mln")):
            d, a = den[(m, mode)], act[(label, m)]
            row = {"muscle": m, "denoise": mode, "active_frac": float(a.mean())}
            for kind, x in (("raw", sig[m]), ("den", d)):
                row[f"{kind}_a"] = snr_db(x, a)
                per = [snr_db(x[s:e], a[s:e]) for s, e in cyc[ok] if 0.05 < a[s:e].mean() < 0.95]
                row[f"{kind}_b"] = float(np.mean(per)) if per else np.nan
                row[f"{kind}_c"] = snr_db_floor(x, a, fs)
            snr_rows.append(row)
    snr = pd.DataFrame(snr_rows)

    scales, freqs = scales_for(fs)
    lens = cyc[:, 1] - cyc[:, 0]
    nfft = int(2 ** np.ceil(np.log2(lens.max() + 7 * scales.max() + 2))) if len(lens) else 1024
    bank = CWTBank(scales, nfft)
    rows, srows = [], []
    for k, (s, e) in enumerate(cyc):
        p = ph[s:e]
        first = {q: (int(np.flatnonzero(p >= q)[0]) if (p >= q).any() else e - s) for q in (1, 2, 3)}
        srows.append({"stride": k, "start": int(s), "stop": int(e), "h_end": first[1], "f_end": first[2],
                      "toe_off": first[3], "ok": bool(ok[k])})
        if not ok[k]:
            continue
        w = {mode: (bank(den[("TA", mode)][s:e]), bank(den[("GL", mode)][s:e])) for mode in ("sln", "mln")}
        for label, (mode, reading, min_ms) in CWT_CONFIGS.items():
            for j, (a0, a1, fmax, fmin) in enumerate(coscalogram_intervals(
                    *w[mode], freqs, reading, n_min=int(min_ms * fs / 1000))):
                rows.append((k, label, j, a0, a1, fmax, fmin))
        for label in DT_CONFIGS:
            for j, (a0, a1) in enumerate(overlaps(act[(label, "TA")][s:e], act[(label, "GL")][s:e])):
                rows.append((k, label, j, a0, a1, np.nan, np.nan))
    cocos = pd.DataFrame(rows, columns=["stride", "method", "n", "on", "off", "fmax", "fmin"])
    return snr, pd.DataFrame(srows), cocos


def process_all(records: list[str], legs=("LT", "RT"), fs: float = FS):
    """process_leg over records and legs, read one record at a time. Adds `record` and `leg`."""
    snrs, strs, cos, chans = [], [], [], []
    for r in records:
        rec = load(r)
        assert rec.fs == fs, (r, rec.fs)
        kinds = classify_channels(rec.d_signal)
        cmap = channel_map(rec.sig_name, kinds)
        for leg in legs:
            snr, st, co = process_leg(rec, leg, cmap, fs)
            for df in (snr, st, co):
                df.insert(0, "leg", leg)
                df.insert(0, "record", r)
            snrs.append(snr), strs.append(st), cos.append(co)
            chans.append({"record": r, "leg": leg, **{f"{m}_label": rec.sig_name[cmap[leg][m]]
                                                       for m in ("baso", "TA", "GL")}})
        del rec
    return (pd.concat(snrs, ignore_index=True), pd.concat(strs, ignore_index=True),
            pd.concat(cos, ignore_index=True), pd.DataFrame(chans))


'''
s=s[:a]+new+s[b:]; open(p,"w").write(s)
EOF
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, resource, cocontraction as cc
t=time.time()
snr,st,co,ch=cc.process_all(["S2","S21"])
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(snr.round(1)); print(ch); print(co.groupby(["record","leg","method"]).size().unstack())
EOF
```

```
3.9418182373046875 0.350412
   record leg muscle denoise  ...  raw_c  den_a  den_b  den_c
0      S2  LT     TA     sln  ...   22.7   27.4   27.4   28.9
1      S2  LT     TA     mln  ...   22.7   46.4   47.4   48.8
2      S2  LT     GL     sln  ...   24.5   30.7   28.5   31.7
3      S2  LT     GL     mln  ...   24.4   44.1   46.0   50.2
4      S2  RT     TA     sln  ...   25.7   30.8   31.3   32.2
5      S2  RT     TA     mln  ...   25.7   47.2   49.8   50.8
6      S2  RT     GL     sln  ...   28.0   35.7   35.0   37.5
7      S2  RT     GL     mln  ...   27.8   54.3   55.0   56.8
8     S21  LT     TA     sln  ...   24.6   32.9   33.4   34.0
9     S21  LT     TA     mln  ...   24.6   53.8   54.6   54.6
10    S21  LT     GL     sln  ...   20.7   26.6   26.2   28.7
11    S21  LT     GL     mln  ...   20.3   53.6   53.0   54.4
12    S21  RT     TA     sln  ...   25.6   32.9   33.8   34.1
13    S21  RT     TA     mln  ...   25.6   51.7   53.7   53.7
14    S21  RT     GL     sln  ...   20.8   26.6   25.4   28.6
15    S21  RT     GL     mln  ...   20.4   48.1   50.9   54.3

[16 rows x 11 columns]
[... 14 more lines not kept]
```

**Agent**

About 2 s per record, so the whole dataset takes about a minute. Running all 31 records now.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, resource, cocontraction as cc, pickle
t=time.time()
res=cc.process_all(cc.record_names())
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(res,open("all.pkl","wb"))
snr,st,co,ch=res
print(ch[ch.TA_label.str[-6:]!="TIB.A"]); print(ch[ch.GL_label.str[-6:]!="LAT.G"])
print(st.groupby("leg").ok.agg(["size","sum"]))
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "entries/nardo-2022/cocontraction.py", line 512, in process_all
    cmap = channel_map(rec.sig_name, kinds)
  File "entries/nardo-2022/cocontraction.py", line 102, in channel_map
    assert len(emg) == 5, (leg, names, kinds)
           ^^^^^^^^^^^^^
AssertionError: ('RT', ['baso LT FOOT', 'semg LT TIB.A', 'semg LT LAT.G', 'semg LT REC.F', 'semg LT HAM', 'semg LT LAT.V', 'baso RT FOOT', 'gonio RT HIP', 'gonio RT KNEE', 'semg RT TIB.A', 'semg RT LAT.G', 'semg RT REC.F', 'semg RT HAM', 'semg RT LAT.V'], ['baso', 'semg', 'semg', 'semg', 'semg', 'semg', 'baso', 'gonio', 'gonio', 'semg', 'semg', 'semg', 'gonio', 'semg'])
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
s=s.replace('''        assert len(emg) == 5, (leg, names, kinds)
        out[leg] = {"baso": start, "TA": emg[0], "GL": emg[1]}''','''        # Five sEMG channels per leg; a near-silent one can read as slow, so only the first
        # two, TA and GL, must be there and must follow the footswitch and the goniometers.
        assert len(emg) >= 2 and all(kinds[i] != "semg" for i in range(start, emg[0])), (leg, names, kinds)
        out[leg] = {"baso": start, "TA": emg[0], "GL": emg[1], "n_semg": len(emg)}''')
open(p,"w").write(s)
EOF
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, resource, cocontraction as cc, pickle
t=time.time()
res=cc.process_all(cc.record_names())
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(res,open("all.pkl","wb"))
snr,st,co,ch=res
print(ch[ch.TA_label.str[-5:]!="TIB.A"]); print(ch[ch.GL_label.str[-5:]!="LAT.G"])
print(st.groupby("leg").ok.agg(["size","sum"]))
EOF
```

```
55.70932388305664 0.559104
   record leg    baso_label       TA_label       GL_label
40    S21  LT  baso LT FOOT  semg LT LAT.G  semg LT REC.F
   record leg    baso_label       TA_label       GL_label
40    S21  LT  baso LT FOOT  semg LT LAT.G  semg LT REC.F
     size   sum
leg            
LT   7167  6633
RT   7191  6655
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' 2>&1 | grep -v Warn
import pickle, numpy as np, pandas as pd
pd.set_option("display.width",250); pd.set_option("display.max_columns",30)
snr,st,co,ch=pickle.load(open("all.pkl","rb"))
snr=snr[snr.record!="S28"]
for mode in ("sln","mln"):
  for r in "abc":
    for leg in ("RT","LT","mean"):
        d=snr[snr.denoise==mode]
        if leg=="mean": d=d.groupby(["record","muscle"])[[f"raw_{r}",f"den_{r}"]].mean().reset_index()
        else: d=d[d.leg==leg]
        out=[]
        for m in ("TA","GL"):
            x=d[d.muscle==m]
            raw,den=x[f"raw_{r}"],x[f"den_{r}"]
            out.append(f"{m} raw {raw.mean():.1f}({raw.std():.1f}) den {den.mean():.1f}({den.std():.1f}) impr {100*(den.mean()-raw.mean())/raw.mean():.1f}% rise {np.mean(den>raw):.2f}")
        print(mode,r,leg," | ".join(out))
print(snr.groupby(["muscle","denoise"]).active_frac.describe())
EOF
```

```
sln a RT TA raw 21.1(4.1) den 26.5(6.0) impr 25.8% rise 1.00 | GL raw 20.2(4.5) den 25.0(5.5) impr 24.0% rise 1.00
sln a LT TA raw 20.7(3.1) den 25.7(4.6) impr 24.2% rise 1.00 | GL raw 20.3(4.0) den 25.2(5.0) impr 24.2% rise 1.00
sln a mean TA raw 20.9(3.3) den 26.1(5.0) impr 25.0% rise 1.00 | GL raw 20.2(4.0) den 25.1(4.8) impr 24.1% rise 1.00
sln b RT TA raw 20.8(4.1) den 26.7(6.0) impr 28.7% rise 1.00 | GL raw 19.5(4.8) den 24.5(5.9) impr 25.8% rise 1.00
sln b LT TA raw 20.4(3.1) den 25.9(4.7) impr 27.0% rise 1.00 | GL raw 19.7(4.1) den 24.7(5.1) impr 25.9% rise 1.00
sln b mean TA raw 20.6(3.3) den 26.3(5.0) impr 27.8% rise 1.00 | GL raw 19.6(4.1) den 24.6(5.1) impr 25.8% rise 1.00
sln c RT TA raw 21.7(3.9) den 27.6(5.6) impr 27.1% rise 1.00 | GL raw 21.2(4.4) den 27.1(5.4) impr 27.6% rise 1.00
sln c LT TA raw 21.4(3.1) den 27.0(4.4) impr 25.9% rise 1.00 | GL raw 21.3(4.0) den 27.2(5.0) impr 27.6% rise 1.00
sln c mean TA raw 21.6(3.2) den 27.3(4.7) impr 26.5% rise 1.00 | GL raw 21.3(3.9) den 27.1(4.8) impr 27.6% rise 1.00
mln a RT TA raw 14.1(4.0) den 39.6(6.8) impr 181.3% rise 1.00 | GL raw 15.8(4.5) den 46.8(7.1) impr 195.8% rise 1.00
mln a LT TA raw 13.8(4.0) den 38.4(6.8) impr 178.1% rise 1.00 | GL raw 16.0(3.9) den 46.9(5.8) impr 193.4% rise 1.00
mln a mean TA raw 13.9(3.7) den 39.0(6.4) impr 179.7% rise 1.00 | GL raw 15.9(3.9) den 46.9(5.6) impr 194.6% rise 1.00
mln b RT TA raw 13.8(4.0) den 44.5(6.4) impr 223.1% rise 1.00 | GL raw 15.3(4.7) den 48.5(7.1) impr 217.8% rise 1.00
mln b LT TA raw 13.6(4.1) den 44.2(6.4) impr 224.6% rise 1.00 | GL raw 15.5(4.0) den 48.7(6.1) impr 213.6% rise 1.00
mln b mean TA raw 13.7(3.8) den 44.4(6.0) impr 223.8% rise 1.00 | GL raw 15.4(4.0) den 48.6(5.9) impr 215.7% rise 1.00
mln c RT TA raw 21.7(4.2) den 46.0(5.5) impr 112.5% rise 1.00 | GL raw 20.8(4.6) den 50.8(6.1) impr 144.2% rise 1.00
mln c LT TA raw 21.4(3.1) den 45.8(5.4) impr 114.5% rise 1.00 | GL raw 21.0(4.1) den 50.7(5.3) impr 141.3% rise 1.00
mln c mean TA raw 2
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, cocontraction as cc
for r in ["S2","S5","S10","S18","S22"]:
    rec=cc.load(r); cm=cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))
    for m in ("TA","GL"):
        x=cc.bandpass(cc.physical(rec,cm["RT"][m]))
        for mode in ("sln","mln"):
            d=cc.denoise(x,mode); sr=cc.noise_sigma(x)
            a=cc.double_threshold(d,sr); ar=cc.double_threshold(x,sr)
            print(r,m,mode,"frac den/rawsig",a.mean().round(2),"raw/raw",ar.mean().round(2),"SNR raw,den a:",round(cc.snr_db(x,a),1),round(cc.snr_db(d,a),1),
              " with raw mask:",round(cc.snr_db(x,ar),1),round(cc.snr_db(d,ar),1))
EOF
```

```
S2 TA sln frac den/rawsig 0.64 raw/raw 0.77 SNR raw,den a: 22.4 25.5  with raw mask: 24.0 28.2
S2 TA mln frac den/rawsig 0.4 raw/raw 0.77 SNR raw,den a: 16.3 25.1  with raw mask: 24.0 37.1
S2 GL sln frac den/rawsig 0.5 raw/raw 0.64 SNR raw,den a: 26.4 30.8  with raw mask: 26.9 32.5
S2 GL mln frac den/rawsig 0.29 raw/raw 0.64 SNR raw,den a: 22.1 32.7  with raw mask: 26.9 45.2
S5 TA sln frac den/rawsig 0.72 raw/raw 0.81 SNR raw,den a: 14.5 17.0  with raw mask: 16.1 19.3
S5 TA mln frac den/rawsig 0.08 raw/raw 0.81 SNR raw,den a: 9.3 20.1  with raw mask: 16.1 24.7
S5 GL sln frac den/rawsig 0.48 raw/raw 0.66 SNR raw,den a: 13.3 15.8  with raw mask: 13.7 16.8
S5 GL mln frac den/rawsig 0.11 raw/raw 0.66 SNR raw,den a: 12.3 21.1  with raw mask: 13.7 29.6
S10 TA sln frac den/rawsig 0.7 raw/raw 0.83 SNR raw,den a: 18.8 22.0  with raw mask: 21.4 25.7
S10 TA mln frac den/rawsig 0.25 raw/raw 0.83 SNR raw,den a: 12.5 22.5  with raw mask: 21.4 36.4
S10 GL sln frac den/rawsig 0.54 raw/raw 0.71 SNR raw,den a: 17.2 20.7  with raw mask: 18.2 22.8
S10 GL mln frac den/rawsig 0.17 raw/raw 0.71 SNR raw,den a: 14.3 26.8  with raw mask: 18.2 38.3
S18 TA sln frac den/rawsig 0.76 raw/raw 0.85 SNR raw,den a: 19.3 22.2  with raw mask: 22.2 26.8
S18 TA mln frac den/rawsig 0.3 raw/raw 0.85 SNR raw,den a: 11.2 17.4  with raw mask: 22.2 34.3
S18 GL sln frac den/rawsig 0.58 raw/raw 0.75 SNR raw,den a: 22.4 25.8  with raw mask: 23.6 28.0
S18 GL mln frac den/rawsig 0.23 raw/raw 0.75 SNR raw,den a: 19.7 32.3  with raw mask: 23.6 44.3
S22 TA sln frac den/rawsig 0.72 raw/raw 0.82 SNR raw,den a: 17.9 20.4  with raw mask: 19.7 22.8
S22 TA mln frac den/rawsig 0.22 raw/raw 0.82 SNR raw,den a: 12.0 20.0  with raw mask: 19.7 35.6
S22 GL sln frac den/rawsig 0.54 raw/raw 0.69 SNR raw,den a: 22.7 25.1  with raw mask: 23.3 26.1
S22 GL mln frac den/rawsig 0.2 raw/raw 0.69 SNR raw,den a: 22.0 39.0  with raw mask: 23.3 45.5
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
old=s[s.index("    snr_rows = []\n    for m in sig:\n        for mode, label"):s.index("    snr = pd.DataFrame(snr_rows)")]
new='''    snr_rows = []
    for m in sig:
        for mode in ("sln", "mln"):
            d = den[(m, mode)]
            for src in ("denoised", "bandpassed"):
                ref = d if src == "denoised" else sig[m]
                a = double_threshold(d, noise_sigma(ref, fs), fs)
                row = {"muscle": m, "denoise": mode, "mask": src, "active_frac": float(a.mean())}
                for kind, x in (("raw", sig[m]), ("den", d)):
                    row[f"{kind}_a"] = snr_db(x, a)
                    per = [snr_db(x[s:e], a[s:e]) for s, e in cyc[ok] if 0.05 < a[s:e].mean() < 0.95]
                    row[f"{kind}_b"] = float(np.mean(per)) if per else np.nan
                    row[f"{kind}_c"] = snr_db_floor(x, a, fs)
                snr_rows.append(row)
'''
s=s.replace(old,new)
s=s.replace('''      snr: one row per muscle and denoising mode, with SNR readings (a), (b), (c) of the raw
        (band-passed, not denoised) and of the denoised signal, all with the activation mask
        of the DT on that denoised signal ([assumed]: the same mask for raw and denoised, so
        that only the signal changes);''','''      snr: one row per muscle, denoising mode and DT mask, with SNR readings (a), (b), (c) of
        the raw (band-passed, not denoised) and of the denoised signal, all with the activation
        mask of the DT on that denoised signal ([assumed]: the same mask for raw and denoised,
        so that only the signal changes); the DT noise SD from the denoised signal itself or
        from the band-passed signal (`mask`);''')
open(p,"w").write(s)
EOF
date -u
```

```
Mon Dec 21 05:38:25 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, resource, cocontraction as cc, pickle, numpy as np, pandas as pd
t=time.time()
res=cc.process_all(cc.record_names())
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(res,open("all.pkl","wb"))
snr=res[0]; snr=snr[snr.record!="S28"]
rows=[]
for (mode,mask),d0 in snr.groupby(["denoise","mask"]):
  for r in "abc":
    for leg in ("RT","LT","mean"):
        d=d0 if leg=="mean" else d0[d0.leg==leg]
        d=d.groupby(["record","muscle"])[[f"raw_{r}",f"den_{r}"]].mean().reset_index()
        row={"denoise":mode,"mask":mask,"snr":r,"leg":leg}
        for m in ("TA","GL"):
            x=d[d.muscle==m]; raw,den=x[f"raw_{r}"],x[f"den_{r}"]
            row.update({f"{m}_raw":raw.mean(),f"{m}_den":den.mean(),f"{m}_imp":100*(den.mean()-raw.mean())/raw.mean()})
        rows.append(row)
pd.set_option("display.width",250)
print(pd.DataFrame(rows).round(1))
EOF
```

```
59.975130796432495 0.557648
   denoise        mask snr   leg  ...  TA_imp  GL_raw  GL_den  GL_imp
0      mln  bandpassed   a    RT  ...    72.9    17.6    30.2    71.6
1      mln  bandpassed   a    LT  ...    66.3    17.5    30.1    72.0
2      mln  bandpassed   a  mean  ...    69.6    17.6    30.2    71.8
3      mln  bandpassed   b    RT  ...    85.9    17.2    31.6    83.6
4      mln  bandpassed   b    LT  ...    82.4    17.0    31.4    83.9
5      mln  bandpassed   b  mean  ...    84.1    17.1    31.5    83.8
6      mln  bandpassed   c    RT  ...    97.1    27.1    57.6   112.6
7      mln  bandpassed   c    LT  ...    97.7    27.1    57.2   111.4
8      mln  bandpassed   c  mean  ...    97.4    27.1    57.4   112.0
9      mln    denoised   a    RT  ...   181.3    15.8    46.8   195.8
10     mln    denoised   a    LT  ...   178.1    16.0    46.9   193.4
11     mln    denoised   a  mean  ...   179.7    15.9    46.9   194.6
12     mln    denoised   b    RT  ...   223.1    15.3    48.5   217.8
13     mln    denoised   b    LT  ...   224.6    15.5    48.7   213.6
14     mln    denoised   b  mean  ...   223.8    15.4    48.6   215.7
15     mln    denoised   c    RT  ...   112.5    20.8    50.8   144.2
16     mln    denoised   c    LT  ...   114.5    21.0    50.7   141.3
17     mln    denoised   c  mean  ...   113.5    20.9    50.8   142.7
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import pickle, numpy as np, pandas as pd, cocontraction as cc
pd.set_option("display.width",250); pd.set_option("display.max_columns",30)
snr,st,co,ch=pickle.load(open("all.pkl","rb"))
st=st[st.record!="S28"]; co=co[co.record!="S28"]
print("strides all", st.groupby("leg").size().to_dict(), len(st), "kept", st.groupby("leg").ok.sum().to_dict(), st.ok.sum())
co=co.merge(st[["record","leg","stride","start","stop","h_end","f_end","toe_off"]],on=["record","leg","stride"])
co["dur"]=co.stop-co.start
# counts per method
cnt=co.groupby(["method"]).size(); print(cnt)
per_subj=co[co.leg=="RT"].groupby(["method","record"]).size().unstack(0); print(per_subj.min())
# early stance: first co-contraction with onset in H or F (on < f_end)
es=co[co.on<co.f_end].sort_values("n").groupby(["record","leg","stride","method"]).first().reset_index()
es["on_ms"]=es.on/2; es["off_ms"]=es.off/2
for leg in ("RT","LT"):
  for cw,dt in (("cwt_a","dt"),("cwt_b","dt"),("cwt_c","dt"),("cwt_a","dt_rawsigma")):
    a=es[(es.leg==leg)&(es.method==cw)]; b=es[(es.leg==leg)&(es.method==dt)]
    sa=a.groupby("record")[["on_ms","off_ms"]].mean(); sb=b.groupby("record")[["on_ms","off_ms"]].mean()
    res=[]
    for q in ("on_ms","off_ms"):
        res.append((q, round(sa[q].mean(),1), round(sb[q].mean(),1), cc.compare(sa[q],sb[q])))
    nsig=0
    for rcd in sa.index:
        for q in ("on_ms","off_ms"):
            if cc.compare(a[a.record==rcd][q], b[b.record==rcd][q])[1]<0.05: nsig+=1
    print(leg,cw,dt,res,"per-subject significant",nsig,"/",2*len(sa))
EOF
```

```
strides all {'LT': 6946, 'RT': 6971} 13917 kept {'LT': 6417, 'RT': 6437} 12854
method
cwt_a             40288
cwt_a_mln         41377
cwt_a_nomerge    543830
cwt_b             36610
cwt_c             39201
dt               103361
dt_mln           104095
dt_rawsigma       71694
dtype: int64
method
cwt_a             254
cwt_a_mln         180
cwt_a_nomerge    3614
cwt_b             246
cwt_c             249
dt                616
dt_mln            603
dt_rawsigma       261
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && python - <<'EOF'
p="cocontraction.py"; s=open(p).read()
old='''    out = []
    for s, e in runs(mask):
        sub = tf[:, s:e].any(axis=1)
        if sub.any():
            f = freqs[sub]
            out.append((s, e, f.max(), f.min()))
        else:
            out.append((s, e, np.nan, np.nan))
    return out'''
new='''    out = []
    for s, e in runs(mask):
        sub = tf[:, s:e].any(axis=1)
        f = freqs[sub] if sub.any() else np.array([np.nan])
        own = a[:, s:e]
        f2 = freqs[(own > frac * own.max()).any(axis=1)]
        out.append((s, e, np.nanmax(f), np.nanmin(f), f2.max(), f2.min()))
    return out'''
assert old in s; s=s.replace(old,new)
s=s.replace('''    points of |C| above 1% of the stride peak |C|).
    Returns a list of (start, stop, fmax, fmin).''','''    points of |C| above 1% of the stride peak |C|); (b) of the scales whose |C| inside the
    interval exceeds 1% of the interval's own peak.
    Returns a list of (start, stop, fmax, fmin, fmax_b, fmin_b).''')
s=s.replace("ov = [max(0, min(e, g_off) - max(s, g_on)) for s, e, _, _ in iv]","ov = [max(0, min(e, g_off) - max(s, g_on)) for s, e, *_ in iv]")
s=s.replace("for j, (s, e, _, _) in enumerate(iv):","for j, (s, e, *_) in enumerate(iv):")
s=s.replace('''            for j, (a0, a1, fmax, fmin) in enumerate(coscalogram_intervals(
                    *w[mode], freqs, reading, n_min=int(min_ms * fs / 1000))):
                rows.append((k, label, j, a0, a1, fmax, fmin))
        for label in DT_CONFIGS:
            for j, (a0, a1) in enumerate(overlaps(act[(label, "TA")][s:e], act[(label, "GL")][s:e])):
                rows.append((k, label, j, a0, a1, np.nan, np.nan))
    cocos = pd.DataFrame(rows, columns=["stride", "method", "n", "on", "off", "fmax", "fmin"])''','''            for j, iv in enumerate(coscalogram_intervals(*w[mode], freqs, reading,
                                                          n_min=int(min_ms * fs / 1000))):
                rows.append((k, label, j, *iv))
        for label in DT_CONFIGS:
            for j, (a0, a1) in enumerate(overlaps(act[(label, "TA")][s:e], act[(label, "GL")][s:e])):
                rows.append((k, label, j, a0, a1, np.nan, np.nan, np.nan, np.nan))
    cocos = pd.DataFrame(rows, columns=["stride", "method", "n", "on", "off", "fmax", "fmin", "fmax_b", "fmin_b"])''')
# clock check: RMS of denoised TA and GL in stance and swing, and with strides shifted by half a cycle
old2='''        srows.append({"stride": k, "start": int(s), "stop": int(e), "h_end": first[1], "f_end": first[2],
                      "toe_off": first[3], "ok": bool(ok[k])})'''
new2='''        row = {"stride": k, "start": int(s), "stop": int(e), "h_end": first[1], "f_end": first[2],
               "toe_off": first[3], "ok": bool(ok[k])}
        # Clock check: RMS of each denoised muscle in stance and in swing, from the footswitch
        # times as they are and shifted by half the stride.
        half = (e - s) // 2
        for m in ("TA", "GL"):
            x = den[(m, "sln")]
            for tag, off in (("", 0), ("_shift", half)):
                a0, a1 = s + off, e + off
                if a1 <= len(x):
                    seg = x[a0:a1]
                    row[f"{m}_stance{tag}"] = float(np.sqrt(np.mean(seg[:first[3]] ** 2)))
                    row[f"{m}_swing{tag}"] = float(np.sqrt(np.mean(seg[first[3]:] ** 2)))
        srows.append(row)'''
assert old2 in s; s=s.replace(old2,new2)
open(p,"w").write(s)
EOF
cd $TMPDIR && . dev/bin/activate && PYTHONPATH=entries/nardo-2022 python - <<'EOF' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import time, resource, cocontraction as cc, pickle, numpy as np, pandas as pd
t=time.time()
res=cc.process_all(cc.record_names())
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(res,open("all.pkl","wb"))
st=res[1]; st=st[st.ok]
g=st.groupby(["record","leg"])
r=pd.DataFrame({"GL":g.GL_stance.median()/g.GL_swing.median(),"GLs":g.GL_stance_shift.median()/g.GL_swing_shift.median(),
                "TA":g.TA_stance.median()/g.TA_swing.median(),"TAs":g.TA_stance_shift.median()/g.TA_swing_shift.median()})
print(r.round(2).to_string())
EOF
```

```
68.16777873039246 0.629188
               GL   GLs    TA    TAs
record leg                          
S01    LT    5.32  0.16  0.46   4.20
       RT    8.05  0.11  0.42   5.61
S10    LT   12.05  0.08  0.56   3.66
       RT    6.41  0.18  0.57   3.92
S11    LT    6.87  0.14  0.65   4.52
       RT    5.68  0.17  0.73   2.93
S12    LT    7.01  0.13  0.32   2.42
       RT    5.77  0.17  0.34   3.43
S13    LT   34.00  0.03  0.21  12.28
       RT   25.35  0.04  0.18  11.02
S14    LT   10.76  0.09  0.48   2.75
       RT    6.25  0.16  0.61   3.89
S15    LT    8.00  0.11  0.23   6.05
       RT    6.56  0.13  0.41   3.68
S16    LT    6.19  0.14  0.31   4.68
       RT    6.69  0.13  0.40   4.93
S17    LT    6.59  0.15  0.29  25.16
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls entries/fouke-2025/; python -c "
import nbformat; nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
print(nb.metadata); 
for c in nb.cells[:4]: print(c.cell_type, c.metadata, c.source[:1500]); print('----')
"
```

```
Mon Dec 21 05:41:41 UTC 2026
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
[... 54 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "\"\"\"Builds entries/nardo-2022/reproduce_nardo_2022.ipynb. Conclusions are read from conclusions.yaml.\"\"\"\nimport sys\nfrom pathlib import Path\n\nimport nbformat\nimport yaml\n\nENTRY = Path(\"entries/nardo-2022\")\nCONC = yaml.safe_load(open(Path(__file__).with_name(\"conclusions.yaml\"))) if Path(__file__).with_name(\"conclusions.yaml\").exists() else {}\ncells = []\n\n\ndef md(text, tags=None):\n    c = nbformat.v4.new_markdown_cell(text.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(text, tags=None):\n    c = nbformat.v4.new_code_cell(text.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef result(cid):\n    md(CONC.get(cid, \"**Result: to be written.**\"))\n\n\nmd(open(Path(__file__).with_name(\"header.md\")).read())\n\ncode('''\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport cocontraction as cc\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\nstarted = time.time()\nprint(f\"PhysioNet {cc.SLUG} version {cc.VERSION} (DOI {cc.DOI}), read from {cc.BASE}\")\n''')\n\nmd('''\n## Data check\n\nThe files of version 1.0.1 and their checksums, the headers of every record, the subject table, which\nchannel holds what, the footswitch coding and the strides, and the clock shared by the footswitches and\nthe sEMG. Each check of the description against the values is stated under its output.\n''')\n\ncode('''\nsums = cc.checksums()\nprint(f\"SHA256SUMS.txt of {cc.VERSION}: {len(sums)} files\")\nfor f in (\"RECORDS\", \"Subject_info.csv\"):\n    print(f, \"SHA-256\", cc.SHA256[f], \"(checked on reading)\")\nrecords_listed = cc.read_bytes(\"RECORDS\").decode().split()\nrecords = cc.record_names()\nprint(\"RECORDS lists:\", \" \".join(records_listed))\nprint(\"Header files present:\", \" \".join(records))\nprint(\"Listed but absent:\", sorted(set(records_listed) - set(records)), \"; present but unlisted:\", sorted(set(records) - set(records_listed)))\n\ninfo = cc.subject_info()\nprint(\"\\\\nSubject_info.csv columns:\", list(info.columns))\nprint(info.to_string(index=False))\n\nheads = []\nfor r in records:\n    h = cc.wfdb.rdheader(r, pn_dir=cc.PN_DIR)\n    heads.append({\"record\": r, \"fs\": h.fs, \"n_sig\": h.n_sig, \"minutes\": round(h.sig_len / h.fs / 60, 2),\n                  \"units\": \",\".join(sorted(set(h.units))), \"labels\": \"; \".join(h.sig_name)})\nheads = pd.DataFrame(heads)\nprint(\"\\\\nSampling rates:\", heads.fs.unique(), \"; channels per record:\", heads.n_sig.unique())\nprint(\"Recording length (min): median\", heads.minutes.median(), \"range\", heads.minutes.min(), \"to\", heads.minutes.max())\nprint(heads[[\"record\", \"fs\", \"minutes\", \"units\"]].to_string(index=False))\n''', [\"sanity\"])\n\nmd('''\nThe project page describes 31 subjects, walking \"for around 5 min\"; the paper uses 30 subjects and states\nabout 5 min each. The headers give 2000 Hz for every record, as the paper states, and 14 channels:\na footswitch, a goniometer and five sEMG channels per leg. The record lengths run from about 2 to 5.3 min.\nThe `.dat` files of version 1.0.0, the version the paper cites, are byte for byte those of 1.0.1 (below).\n''')\n\ncode('''\nold = cc.checksums(\"1.0.0\").set_index(\"path\").sha256\nnew = sums.set_index(\"path\").sha256\nprint(\"Files only in 1.0.0:\", sorted(set(old.index) - set(new.index)))\nprint(\"Files only in 1.0.1:\", sorted(set(new.index) - set(old.index)))\nprint(\"Same path, different content:\", [p for p in old.index.intersection(new.index) if old[p] != new[p]])\ndat_old = {p.replace(\"S1.\", \"S01.\"): v for p, v in old.items() if p.endswith(\".dat\")}\nprint(\"Every .dat identical between versions (S1 renamed S01):\",\n      all(dat_old[p] == new[p] for p in new.index if p.endswith(\".dat\")))\n''', [\"sanity\"])\n\ncode('''\n# A recording deposited twice: two records with the same signal file.\ndat = sums[sums.path.str.endswith(\".dat\")]\ndups = dat[dat.duplicated(\"sha256\", keep=False)]\nprint(dups.to_string(index=False))\nh13, h28 = (cc.wfdb.rdheader(r, pn_dir=cc.PN_DIR) for r in (\"S13\", \"S28\"))\nprint(\"Headers equal apart from the record name:\",\n      (h13.sig_len, h13.adc_gain, h13.baseline, h13.sig_name) == (h28.sig_len, h28.adc_gain, h28.baseline, h28.sig_name))\nprint(info[info[\"N.\"].isin([13, 28])].to_string(index=False))\n''', [\"finding-duplicate-s13-s28\"])\n\nmd('''\nS13 and S28 hold the same recording: the signal files have the same SHA-256, and the headers and the\nsubject table give the same values. The dataset therefore holds 30 distinct recordings, the number of\nsubjects the paper uses. S28 is left out of every count and test below. Which of the two subjects the\nrecording belongs to cannot be told from the files (see the per-subject SNR claim).\n''')\n\ncode('''\n# Channel kinds from the values (footswitch, goniometer, sEMG) against the header labels.\nkinds_rows = []\nfor r in records:\n    rec = cc.load(r)\n    kinds = cc.classify_channels(rec.d_signal)\n    cmap = cc.channel_map(rec.sig_name, kinds)\n    wrong = [f\"{i}:{rec.sig_name[i]} holds {k}\" for i, k in enumerate(kinds) if not rec.sig_name[i].startswith(k)]\n    kinds_rows.append({\"record\": r, \"label_mismatches\": \"; \".join(wrong) or \"-\",\n                       \"LT TA/GL used\": f\"{rec.sig_name[cmap['LT']['TA']]} / {rec.sig_name[cmap['LT']['GL']]}\",\n                       \"RT TA/GL used\": f\"{rec.sig_name[cmap['RT']['TA']]} / {rec.sig_name[cmap['RT']['GL']]}\",\n                       \"sEMG LT/RT\": f\"{cmap['LT']['n_semg']}/{cmap['RT']['n_semg']}\"})\n    del rec\nkinds_df = pd.DataFrame(kinds_rows)\nprint(kinds_df[kinds_df.label_mismatches != \"-\"].to_string(index=False))\nprint(\"\\\\nRecords whose labels match the values in every channel:\", int((kinds_df.label_mismatches == \"-\").sum()), \"of\", len(kinds_df))\n''', [\"finding-s21-labels\"])\n\nmd('''\nA footswitch channel holds a few steady levels, a goniometer changes slowly and sEMG changes fast\n(`cc.classify_channels`). In S21, in both versions, the label of channel 1 says left TA and the values\nare those of a goniometer, the channel labelled right footswitch holds sEMG and the one labelled right hip\ngoniometer holds the right footswitch: the left-leg labels are shifted by one channel. Here the channels\nare taken from the values: for S21 the left TA and GL are the channels labelled LT LAT.G and LT REC.F. The\nclock check below, where GL is active in stance and TA in swing for every leg, supports this mapping.\n''')\n\ncode('''\n# Units in the headers. Version 1.0.1 labels every channel of S01 and S21 mV, where 1.0.0 had V, deg and uV.\nfor v in (\"1.0.0\", \"1.0.1\"):\n    for r in ((\"S1\" if v == \"1.0.0\" else \"S01\"), \"S21\", \"S2\"):\n        h = cc.wfdb.rdheader(r, pn_dir=f\"{cc.SLUG}/{v}\")\n        print(v, r, dict(zip(h.sig_name[:3], h.units[:3])), \"... sEMG gain\", h.adc_gain[2], \"adu per\", h.units[2])\nrec = cc.load(\"S2\", sampto=200000)\nx = cc.physical(rec, 2)\nprint(\"S2 LT TIB.A (uV): 1st and 99th percentile\", np.percentile(x, [1, 99]).round(1))\nb = cc.physical(rec, 0)\nprint(\"S2 LT FOOT footswitch, stated V: range\", b.min().round(0), \"to\", b.max().round(0))\n''', [\"finding-units\"])\n\nmd('''\nWith the same gains, an sEMG channel spans about +-1000 units: microvolts as 1.0.0 states, not millivolts as\n1.0.1 states for S01 and S21. The footswitch values (thousands of \"V\") are a code, not a voltage. Only\nratios of amplitudes are used here (SNR, thresholds relative to a peak), so the unit does not change a result.\n''')\n\ncode('''\n# Footswitch coding: the eight levels, and the phases H, F, P, S over one record.\nrec = cc.load(\"S2\")\ncmap = cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))\nlv = cc.foot_levels(rec, cmap[\"RT\"][\"baso\"])\nx = rec.d_signal[:, cmap[\"RT\"][\"baso\"]].astype(float)\nspan = (np.percentile(x, 99.5) - np.percentile(x, 0.5)) / 7\nresid = np.abs((x - np.percentile(x, 0.5)) / span - lv)\nprint(\"S2 RT: share of samples at each level 0..7:\", np.round(np.bincount(lv, minlength=8) / len(lv), 3))\nprint(\"share within 0.15 level of an integer:\", np.mean(resid < 0.15).round(3))\nph = cc.phases_from_levels(lv)\ncyc, ok, ph = cc.strides(ph)\nseq = ph[cyc[ok][0][0]:cyc[ok][0][1]]\nruns_ = seq[np.r_[0, np.flatnonzero(np.diff(seq)) + 1]]\nprint(\"first kept stride, phase order:\", \"\".join(cc.PHASES[i] for i in runs_),\n      \"; durations (ms):\", [len(r) // 2 for r in np.split(seq, np.flatnonzero(np.diff(seq)) + 1)])\ndel rec\n''', [\"sanity\"])\n\nmd('''\nThe footswitch signal sits on eight levels a seventh of its range apart, as an eight-level code of three\nswitches would. Swing (no switch closed) is the top level; a stride begins with level 3 (heel alone) and\nends with level 4 (both metatarsal heads, no heel) and level 6 before swing, which gives the bits used to\nreduce the code to H, F, P and S (`cc.phases_from_levels`).\n''')\n\nmd('''\n### Processing every record\n\nEach leg of each record is band-pass filtered (20 to 450 Hz), denoised, cut into strides from its own\nfootswitch, and in each kept stride the db4 CWT of TA and GL, the coscalogram and its intervals are computed\nunder every reading (`cc.CWT_CONFIGS`), with the DT reference under its variants (`cc.DT_CONFIGS`). One record\nis read at a time.\n''')\n\ncode('''\nt0 = time.time()\nsnr_all, strides_all, cocos_all, chans = cc.process_all(records)\nprint(f\"processed {len(records)} records, both legs, in {time.time() - t0:.0f} s\")\nDUP = \"S28\"   # the second copy of S13\nsnr_df = snr_all[snr_all.record != DUP].copy()\nst = strides_all[strides_all.record != DUP].copy()\nco = cocos_all[cocos_all.record != DUP].merge(\n    st[[\"record\", \"leg\", \"stride\", \"start\", \"stop\", \"h_end\", \"f_end\", \"toe_off\"]], on=[\"record\", \"leg\", \"stride\"])\nco[\"dur\"] = co.stop - co.start\nco[\"on_ms\"], co[\"off_ms\"] = co.on / cc.FS * 1000, co.off / cc.FS * 1000\nco[\"on_pct\"], co[\"off_pct\"] = 100 * co.on / co.dur, 100 * co.off / co.dur\nsubjects = [r for r in records if r != DUP]\nprint(\"records used:\", len(subjects), \"; strides:\", len(st), \"; kept by the outlier rule:\", int(st.ok.sum()))\nprint(\"stride duration (s), kept: median\", round(((st.stop - st.start)[st.ok] / cc.FS).median(), 3),\n      \"range\", round(((st.stop - st.start)[st.ok] / cc.FS).min(), 3), \"to\", round(((st.stop - st.start)[st.ok] / cc.FS).max(), 3))\nprint(\"co-contractions by method:\")\nprint(co.groupby(\"method\").size().to_string())\n''', [\"sanity\"])\n\ncode('''\n# Clock check: GL should be active in stance and TA in swing. RMS ratio stance/swing per record and leg,\n# with the footswitch times as they are and shifted by half a stride.\nk = st[st.ok]\ng = k.groupby([\"record\", \"leg\"])\nclock = pd.DataFrame({\n    \"GL stance/swing\": g.GL_stance.median() / g.GL_swing.median(),\n    \"GL shifted\": g.GL_stance_shift.median() / g.GL_swing_shift.median(),\n    \"TA stance/swing\": g.TA_stance.median() / g.TA_swing.median(),\n    \"TA shifted\": g.TA_stance_shift.median() / g.TA_swing_shift.median()})\nprint(clock.describe().round(2).to_string())\nprint(\"legs with GL ratio > 1:\", int((clock[\"GL stance/swing\"] > 1).sum()), \"of\", len(clock),\n      \"; with TA ratio < 1:\", int((clock[\"TA stance/swing\"] < 1).sum()), \"of\", len(clock))\nprint(\"after the half-stride shift, GL > 1:\", int((clock[\"GL shifted\"] > 1).sum()), \"; TA < 1:\", int((clock[\"TA shifted\"] < 1).sum()))\n''', [\"sanity\"])\n\nmd('''\nIn every leg of every record the gastrocnemius is stronger in stance and the tibialis anterior in swing,\nand both reverse when the strides are shifted by half a cycle. The footswitch of each leg and the two\nmuscles taken for it share one clock, and the channels taken for TA and GL behave as those muscles do.\n''')\n\nmd('''\n## Simulated signals (Methods 2.2)\n\nThe paper's simulated signals were not deposited and no code is linked. The claims file marks these claims\n`data: elsewhere`. They are tested on signals generated here as Methods 2.2 describes, with the values the\npaper does not give set as assumptions (`cc.simulate_pair`): 100 pairs per SNR. One simulation serves the\nfive simulation claims, which depend on sim-detection-accuracy. Its seed is that claim's; it is also run\nunder the seed plus 1000 to 4000.\n''')\n\ncode('''\nSEED = zlib.crc32(b\"nardo-2022/sim-detection-accuracy\")\nt0 = time.time()\nsims = {(r, s): cc.run_simulation(SEED + s, n_pairs=100, reading=r)\n        for r in (\"a\", \"b\", \"c\") for s in (0, 1000, 2000, 3000, 4000)}\nprint(f\"simulated {len(sims)} sets of 400 pairs in {time.time() - t0:.0f} s; seed {SEED}\")\n\n\ndef sim_summary(df):\n    m = df[df.matched]\n    g = df.groupby(\"snr\")\n    out = pd.DataFrame({\n        \"pairs\": g.pair.nunique(),\n        \"detected\": m.groupby(\"snr\").pair.nunique(),\n        \"detections\": g.on.count(),\n        \"true_pos\": g.tp.sum()})\n    out[\"recall %\"] = 100 * out.detected / out.pairs\n    out[\"precision %\"] = 100 * out.true_pos / out.detections\n    for q in (\"on\", \"off\"):\n        out[f\"TD {q} mean\"] = m.groupby(\"snr\")[f\"td_{q}\"].mean()\n        out[f\"TD {q} SD\"] = m.groupby(\"snr\")[f\"td_{q}\"].std()\n        out[f\"TD {q} median\"] = m.groupby(\"snr\")[f\"td_{q}\"].median()\n        out[f\"AE {q} mean\"] = m.groupby(\"snr\")[f\"td_{q}\"].apply(lambda v: v.abs().mean())\n        out[f\"AE {q} median\"] = m.groupby(\"snr\")[f\"td_{q}\"].apply(lambda v: v.abs().median())\n    return out\n''')\n\nmd('''\n### sim-detection-accuracy\n\n> On simulated sEMG pairs at every SNR (5, 10, 15, 20 dB) the CWT approach detects every simulated\n> co-contraction interval and no false ones (recall and precision 100%).\n''')\n\ncode('''\nrows = []\nfor (r, s), df in sims.items():\n    summ = sim_summary(df)\n    rows.append({\"reading\": r, \"seed\": SEED + s, \"recall %\": 100 * summ.detected.sum() / summ.pairs.sum(),\n                 \"precision %\": 100 * summ.true_pos.sum() / summ.detections.sum()})\npooled = pd.DataFrame(rows)\nfor r in (\"a\", \"b\", \"c\"):\n    print(f\"reading {r}, claim's seed, per SNR:\")\n    print(sim_summary(sims[(r, 0)])[[\"pairs\", \"detected\", \"detections\", \"true_pos\", \"recall %\", \"precision %\"]].round(1).to_string())\nprint(\"\\\\npooled over SNRs, every reading and seed:\")\nprint(pooled.round(1).to_string(index=False))\nprint(\"\\\\nrange over the five seeds:\")\nprint(pooled.groupby(\"reading\")[[\"recall %\", \"precision %\"]].agg([\"min\", \"max\"]).round(1).to_string())\nprint(\"\\\\nexpected: recall 100 +- 10 %, precision 100 +- 10 %\")\n''', [\"claim:sim-detection-accuracy\"])\n\nresult(\"sim-detection-accuracy\")\n\nmd('''\n### sim-ae-5db-higher\n\n> On simulated signals the absolute error of co-contraction onset and offset at 5 dB SNR is significantly\n> higher than at 10, 15 and 20 dB.\n''')\n\ncode('''\ndef ae_tests(df):\n    m = df[df.matched]\n    out = []\n    for q in (\"on\", \"off\"):\n        a5 = m[m.snr == 5][f\"td_{q}\"].abs()\n        for snr in (10, 15, 20):\n            b = m[m.snr == snr][f\"td_{q}\"].abs()\n            test, p = cc.compare(a5, b)\n            out.append({\"event\": q, \"vs\": snr, \"AE 5 dB mean\": a5.mean(), \"AE other mean\": b.mean(),\n                        \"AE 5 dB median\": a5.median(), \"AE other median\": b.median(), \"test\": test, \"p\": p,\n                        \"holds\": p < 0.05 and a5.mean() > b.mean()})\n    return pd.DataFrame(out)\n\n\nfor r in (\"a\", \"b\", \"c\"):\n    t = ae_tests(sims[(r, 0)])\n    print(f\"reading {r}, claim's seed:\")\n    print(t.round(4).to_string(index=False))\n    print(\"comparisons that hold:\", int(t.holds.sum()), \"of 6\\\\n\")\nprint(\"comparisons that hold, by reading and seed:\")\nprint(pd.DataFrame({(r, SEED + s): [int(ae_tests(sims[(r, s)]).holds.sum())] for r in (\"a\", \"b\", \"c\")\n                    for s in (0, 1000, 2000, 3000, 4000)}).T.rename(columns={0: \"of 6\"}).unstack().to_string())\n''', [\"claim:sim-ae-5db-higher\"])\n\nresult(\"sim-ae-5db-higher\")\n\nmd('''\n### sim-ae-decreases-with-snr\n\n> The absolute error of the simulated co-contraction onset and offset decreases as SNR rises from 5 to 20 dB.\n''')\n\ncode('''\ndef ae_trend(df):\n    s = sim_summary(df)\n    res = {}\n    for q in (\"on\", \"off\"):\n        mean, med = s[f\"AE {q} mean\"].values, s[f\"AE {q} median\"].values\n        res[q] = {\"mean\": np.round(mean, 2), \"median\": np.round(med, 2),\n                  \"falls every step\": bool(np.all(np.diff(mean) < 0) and np.all(np.diff(med) < 0)),\n                  \"20 dB below 5 dB\": bool(mean[-1] < mean[0] and med[-1] < med[0])}\n    return res\n\n\nfor r in (\"a\", \"b\", \"c\"):\n    for s in (0, 1000, 2000, 3000, 4000):\n        res = ae_trend(sims[(r, s)])\n        print(f\"reading {r} seed {SEED + s}:\", {q: (v[\"falls every step\"], v[\"20 dB below 5 dB\"]) for q, v in res.items()})\n    print(f\"  claim's seed, AE (ms) at 5, 10, 15, 20 dB:\", ae_trend(sims[(r, 0)]))\n''', [\"claim:sim-ae-decreases-with-snr\"])\n\nresult(\"sim-ae-decreases-with-snr\")\n\nmd('''\n### sim-ae-stable-above-5db\n\n> For SNR above 5 dB the CWT detection error of onset and offset does not change significantly.\n''')\n\ncode('''\nfor r in (\"a\", \"b\", \"c\"):\n    for s in (0, 1000, 2000, 3000, 4000):\n        m = sims[(r, s)][lambda d: d.matched]\n        line = []\n        for q in (\"on\", \"off\"):\n            groups = [m[m.snr == snr][f\"td_{q}\"].abs() for snr in (10, 15, 20)]\n            test, p = cc.compare_many(groups)\n            pairs = [cc.compare(groups[i], groups[j])[1] for i, j in ((0, 1), (0, 2), (1, 2))]\n            line.append(f\"{q}: {test} p={p:.3g}, medians {[round(g.median(), 1) for g in groups]}, pairwise p {np.round(pairs, 3).tolist()}\")\n        print(f\"reading {r} seed {SEED + s}: \" + \" | \".join(line))\n''', [\"claim:sim-ae-stable-above-5db\"])\n\nresult(\"sim-ae-stable-above-5db\")\n\nmd('''\n### sim-td-within-5ms\n\n> The mean and median time delay of simulated co-contraction onset and offset lie within plus or minus 5 ms\n> at every SNR, so the estimates are not biased.\n''')\n\ncode('''\nfor r in (\"a\", \"b\", \"c\"):\n    for s in (0, 1000, 2000, 3000, 4000):\n        summ = sim_summary(sims[(r, s)])\n        vals = summ[[\"TD on mean\", \"TD on median\", \"TD off mean\", \"TD off median\"]]\n        n_in = int((vals.abs() <= 5.5).values.sum())\n        if s == 0:\n            print(f\"reading {r}, claim's seed, TD (ms):\")\n            print(vals.round(2).to_string())\n        print(f\"reading {r} seed {SEED + s}: {n_in} of 16 within -5.5 to 5.5 ms; range {vals.values.min():.1f} to {vals.values.max():.1f}\")\n''', [\"claim:sim-td-within-5ms\"])\n\nresult(\"sim-td-within-5ms\")\n\nmd('''\n### table1-td-values\n\n> Mean time delay and its SD per SNR, onset 0.52 (14.6), 0.96 (6.9), 0.10 (6.4), -1.16 (4.3) ms and offset\n> -1.80 (7.9), 0.76 (4.3), 0.52 (4.0), 0.20 (2.5) ms at 5, 10, 15 and 20 dB; the SD falls as SNR rises.\n''')\n\ncode('''\npaper_mean = {\"on\": [0.52, 0.96, 0.10, -1.16], \"off\": [-1.80, 0.76, 0.52, 0.20]}\npaper_sd = {\"on\": [14.6, 6.9, 6.4, 4.3], \"off\": [7.9, 4.3, 4.0, 2.5]}\nfor r in (\"a\", \"b\", \"c\"):\n    for s in (0, 1000, 2000, 3000, 4000):\n        summ = sim_summary(sims[(r, s)])\n        means_ok = sum(abs(summ[f\"TD {q} mean\"].values[i] - paper_mean[q][i]) <= paper_sd[q][i] for q in (\"on\", \"off\") for i in range(4))\n        sd_ok = sum(abs(summ[f\"TD {q} SD\"].values[i] - paper_sd[q][i]) <= 0.1 * paper_sd[q][i] for q in (\"on\", \"off\") for i in range(4))\n        falls = all(np.all(np.diff(summ[f\"TD {q} SD\"].values) < 0) for q in (\"on\", \"off\"))\n        if s == 0:\n            print(f\"reading {r}, claim's seed:\")\n            print(pd.DataFrame({f\"{q} {k}\": summ[f\"TD {q} {k}\"].values for q in (\"on\", \"off\") for k in (\"mean\", \"SD\")},\n                               index=summ.index).round(2).to_string())\n        print(f\"reading {r} seed {SEED + s}: means within tolerance {means_ok} of 8, SDs within 10% {sd_ok} of 8, SD falls 5 to 20 dB for both: {falls}\")\n''', [\"claim:table1-td-values\"])\n\nresult(\"table1-td-values\")\n\nmd('''\n## Walking data: SNR before and after denoising\n\nSNR (Equation 3) for TA and GL of each subject, raw (band-passed) and denoised, under each reading: the\ndenoising (sln, mln), the SNR estimate ((a) inside against outside the DT activations over the recording,\n(b) the same per stride, averaged, (c) noise from the quietest 10% of 50 ms windows), the leg (right, left,\nboth averaged), and, as a variant of the DT settings, the noise SD that sets the DT threshold (from the\ndenoised signal itself, or from the band-passed signal).\n''')\n\ncode('''\ndef snr_table(denoise, mask, reading, leg):\n    d = snr_df[(snr_df.denoise == denoise) & (snr_df[\"mask\"] == mask)]\n    if leg != \"both\":\n        d = d[d.leg == leg]\n    d = d.groupby([\"record\", \"muscle\"])[[f\"raw_{reading}\", f\"den_{reading}\"]].mean().reset_index()\n    return d.pivot(index=\"record\", columns=\"muscle\").rename(columns={f\"raw_{reading}\": \"raw\", f\"den_{reading}\": \"den\"})\n\n\ngrid = []\nfor dn in (\"sln\", \"mln\"):\n    for mask in (\"denoised\", \"bandpassed\"):\n        for rd in \"abc\":\n            for leg in (\"RT\", \"LT\", \"both\"):\n                t = snr_table(dn, mask, rd, leg)\n                row = {\"denoise\": dn, \"dt_noise\": mask, \"snr\": rd, \"leg\": leg}\n                for m in (\"TA\", \"GL\"):\n                    raw, den = t[(\"raw\", m)], t[(\"den\", m)]\n                    row[f\"{m} rises\"] = int((den > raw).sum())\n                    test, p = cc.compare(raw, den)\n                    row[f\"{m} test\"], row[f\"{m} p\"] = test, p\n                    row[f\"{m} paired p\"] = stats.wilcoxon(den, raw).pvalue\n                grid.append(row)\ngrid = pd.DataFrame(grid)\n''')\n\nmd('''\n### snr-denoising-improves\n\n> Wavelet denoising raises the SNR of every walking sEMG signal, and the denoised SNR distributions differ\n> significantly from the raw ones for both TA and GL.\n''')\n\ncode('''\nprint(grid.to_string(index=False, float_format=lambda v: f\"{v:.3g}\"))\nok = grid[(grid[\"TA rises\"] == 30) & (grid[\"GL rises\"] == 30) & (grid[\"TA p\"] < 0.05) & (grid[\"GL p\"] < 0.05)]\nprint(f\"\\\\nreadings with all 60 signals rising and both tests p < 0.05: {len(ok)} of {len(grid)}\")\nmain = grid[(grid.denoise == \"sln\") & (grid.dt_noise == \"denoised\") & (grid.snr == \"a\") & (grid.leg == \"RT\")].iloc[0]\nprint(\"first reading (sln, DT noise from the denoised signal, SNR (a), right leg):\",\n      f\"TA rises {main['TA rises']}/30, {main['TA test']} p = {main['TA p']:.2g};\",\n      f\"GL rises {main['GL rises']}/30, {main['GL test']} p = {main['GL p']:.2g}\")\n''', [\"claim:snr-denoising-improves\"])\n\nresult(\"snr-denoising-improves\")\n\nmd('''\n### table2-snr-summary\n\n> Across the 30 subjects the SNR rises from 14.5 (SD 7.0) to 19.5 (SD 8.0) dB for TA and from 14.0 (SD 5.5) to\n> 18.7 (SD 7.1) dB for GL, an average improvement of 34.5% and 33.6%, with denoised SNR ranging from 4.3 to\n> 39.1 dB.\n''')\n\ncode('''\nexpected = [(\"TA raw mean\", 14.5), (\"TA den mean\", 19.5), (\"GL raw mean\", 14.0), (\"GL den mean\", 18.7),\n            (\"TA raw SD\", 7.0), (\"TA den SD\", 8.0), (\"GL raw SD\", 5.5), (\"GL den SD\", 7.1),\n            (\"TA raw median\", 13.8), (\"TA den median\", 18.9), (\"GL raw median\", 14.4), (\"GL den median\", 18.4),\n            (\"TA improvement %\", 34.5), (\"GL improvement %\", 33.6)]\nsumm_rows = []\nfor dn in (\"sln\", \"mln\"):\n    for mask in (\"denoised\", \"bandpassed\"):\n        for rd in \"abc\":\n            for leg in (\"RT\", \"LT\", \"both\"):\n                t = snr_table(dn, mask, rd, leg)\n                v = {}\n                for m in (\"TA\", \"GL\"):\n                    for kind in (\"raw\", \"den\"):\n                        x = t[(kind, m)]\n                        v[f\"{m} {kind} mean\"], v[f\"{m} {kind} SD\"], v[f\"{m} {kind} median\"] = x.mean(), x.std(), x.median()\n                    v[f\"{m} improvement %\"] = 100 * (v[f\"{m} den mean\"] - v[f\"{m} raw mean\"]) / v[f\"{m} raw mean\"]\n                within = [abs(v[k] - e) <= 0.1 * e for k, e in expected]\n                den_all = pd.concat([t[(\"den\", \"TA\")], t[(\"den\", \"GL\")]])\n                summ_rows.append({\"denoise\": dn, \"dt_noise\": mask, \"snr\": rd, \"leg\": leg,\n                                  **{k: v[k] for k, _ in expected},\n                                  \"means+impr within\": sum(within[:4]) + sum(within[12:]), \"all within\": sum(within),\n                                  \"den min\": den_all.min(), \"den max\": den_all.max()})\nsumm = pd.DataFrame(summ_rows)\nprint(summ.round(1).to_string(index=False))\nprint(\"\\\\nexpected:\", dict(expected))\nbest = summ.sort_values([\"means+impr within\", \"all within\"], ascending=False).iloc[0]\nprint(\"\\\\nmost values within tolerance:\", best[[\"denoise\", \"dt_noise\", \"snr\", \"leg\", \"means+impr within\", \"all within\"]].to_dict())\nprint(\"readings with all four means and both improvements within tolerance:\", int((summ[\"means+impr within\"] == 6).sum()))\nprint(\"readings with at least 7 of the 14 values within tolerance:\", int((summ[\"all within\"] >= 7).sum()))\n''', [\"claim:table2-snr-summary\"])\n\nresult(\"table2-snr-summary\")\n\nmd('''\n### table2-per-subject-snr\n\n> Table 2 lists each subject's raw and denoised SNR for TA and GL (for example subject 1, TA 8.9 to 17.7 dB\n> and GL 13.1 to 39.1 dB; subject 10, TA 2.4 to 4.3 dB).\n''')\n\ncode('''\nfrom scipy.optimize import linear_sum_assignment\n\n# Table 2 of the paper is read from the claims file's claim only through its two examples; the full table is\n# printed in the paper (Table 2). Its values per subject (TA raw, TA den, GL raw, GL den) are needed to compare;\n# they are typed from the paper's Table 2 below, as the reference the claim is tested against.\ntable2 = pd.DataFrame([\n    (8.9, 17.7, 13.1, 39.1), (4.7, 8.5, 5.8, 17.6), (13.3, 17.5, 16.4, 17.5), (9.8, 12.7, 5.0, 7.7),\n    (7.3, 9.1, 8.7, 10.5), (12.6, 19.2, 16.1, 18.5), (24.7, 30.8, 10.7, 15.4), (23.5, 32.3, 20.5, 33.0),\n    (4.5, 9.3, 3.3, 7.3), (2.4, 4.3, 6.0, 8.2), (27.3, 35.4, 16.3, 21.7), (22.1, 29.7, 11.3, 16.8),\n    (17.2, 21.7, 13.1, 19.4), (16.4, 19.3, 18.5, 20.7), (5.5, 9.8, 13.9, 18.5), (18.1, 24.3, 14.9, 15.4),\n    (25.3, 32.9, 17.4, 20.5), (27.1, 31.2, 25.8, 30.7), (11.5, 18.1, 12.7, 15.1), (16.2, 18.9, 17.0, 20.1),\n    (14.2, 16.7, 18.1, 19.4), (12.2, 16.4, 13.9, 15.8), (20.2, 25.6, 12.9, 17.4), (11.8, 20.9, 18.9, 21.7),\n    (13.1, 18.8, 21.0, 24.4), (17.8, 19.9, 20.5, 23.7), (14.6, 17.6, 15.6, 18.3), (5.4, 9.8, 3.9, 8.5),\n    (17.3, 20.5, 12.5, 15.1), (10.6, 15.7, 16.8, 23.1)],\n    columns=[\"TA raw\", \"TA den\", \"GL raw\", \"GL den\"], index=range(1, 31))\nprint(\"Table 2 means, as a check of the typing:\", table2.mean().round(1).to_dict(), \"(paper: 14.5, 19.5, 14.0, 18.7)\")\n\n\ndef ours(dn, mask, rd, leg):\n    t = snr_table(dn, mask, rd, leg)\n    return pd.DataFrame({\"TA raw\": t[(\"raw\", \"TA\")], \"TA den\": t[(\"den\", \"TA\")],\n                         \"GL raw\": t[(\"raw\", \"GL\")], \"GL den\": t[(\"den\", \"GL\")]})\n\n\nby_number = {k + 1: r for k, r in enumerate(subjects)}            # S28 left out: S29 is subject 28, S31 subject 30\nby_number_s1_30 = {k: (f\"S{k:02d}\" if k == 1 else f\"S{k}\") for k in range(1, 31)}   # S1 to S30 as numbered, S28 = S13\nrows = []\nfor dn in (\"sln\", \"mln\"):\n    for mask in (\"denoised\", \"bandpassed\"):\n        for rd in \"abc\":\n            for leg in (\"RT\", \"LT\", \"both\"):\n                o = ours(dn, mask, rd, leg)\n                o_all = o.copy()\n                o_all.loc[\"S28\"] = o.loc[\"S13\"]\n                res = {\"denoise\": dn, \"dt_noise\": mask, \"snr\": rd, \"leg\": leg}\n                for name, mapping in ((\"number, S28 out\", by_number), (\"number S1-S30\", by_number_s1_30)):\n                    mine = o_all.loc[[mapping[k] for k in table2.index]].set_axis(table2.index)\n                    res[name] = int((((mine - table2).abs() <= 0.1 * table2.abs()).all(axis=1)).sum())\n                cost = ((o[[\"TA raw\", \"GL raw\"]].values[:, None, :] - table2[[\"TA raw\", \"GL raw\"]].values[None, :, :]) ** 2).sum(-1)\n                ri, ci = linear_sum_assignment(cost)\n                mine = o.iloc[ri].set_axis(table2.index[ci])\n                res[\"best matching\"] = int((((mine - table2.loc[mine.index]).abs() <= 0.1 * table2.loc[mine.index].abs()).all(axis=1)).sum())\n                rows.append(res)\nper = pd.DataFrame(rows)\nprint(per.to_string(index=False))\nprint(\"\\\\nlargest number of subjects with all four values within 10%:\", int(per[[\"number, S28 out\", \"number S1-S30\", \"best matching\"]].values.max()), \"of 30\")\no = ours(\"sln\", \"denoised\", \"a\", \"RT\")\nprint(\"\\\\nfirst reading, per record (dB):\")\nprint(o.round(1).to_string())\nprint(\"\\\\nTable 2, subjects 13 and 28:\", table2.loc[[13, 28]].values.tolist())\n''', [\"claim:table2-per-subject-snr\"])\n\nresult(\"table2-per-subject-snr\")\n\nmd('''\n## Walking data: co-contraction\n\nThe CWT readings (`cwt_a`, `cwt_b`, `cwt_c`: the three threshold readings, gaps and runs under 30 ms merged\nand dropped; `cwt_a_mln`: denoising (b); `cwt_a_nomerge`: reading (a) without the 30 ms rule) and the DT\nreference (`dt`: DT on the denoised signal with its own noise SD; `dt_rawsigma`: the noise SD from the\nband-passed signal; `dt_mln`: denoising (b)). Right leg first, left leg and both legs as the other readings.\n''')\n\nmd('''\n### stride-count\n\n> The walking data of the thirty subjects comprise 16,315 strides, with at least 100 co-contraction bursts per\n> subject.\n''')\n\ncode('''\ncnt = pd.DataFrame({\n    \"all cycles\": st.groupby(\"leg\").size(),\n    \"kept\": st.groupby(\"leg\").ok.sum()})\ncnt.loc[\"both\"] = cnt.sum()\nprint(cnt.to_string())\nprint(\"expected 16315 +- 1632, i.e.\", 16315 - 1632, \"to\", 16315 + 1632)\nprint(\"\\\\nstrides per subject (kept), both legs: median\", int(st[st.ok].groupby(\"record\").size().median()),\n      \"range\", int(st[st.ok].groupby(\"record\").size().min()), \"to\", int(st[st.ok].groupby(\"record\").size().max()))\nprint(\"recording minutes x strides: the 30 records hold\", round(heads[heads.record != DUP].minutes.sum(), 1),\n      \"min; at the median stride time of\", round(((st.stop - st.start)[st.ok] / cc.FS).median(), 3), \"s, 5 min per subject\",\n      \"would give about\", int(2 * 30 * 300 / ((st.stop - st.start)[st.ok] / cc.FS).median()), \"strides over both legs\")\nper_subj = co[co.method.str.startswith(\"cwt_\") & (co.method != \"cwt_a_nomerge\")].groupby([\"method\", \"leg\", \"record\"]).size()\nmins = per_subj.groupby([\"method\", \"leg\"]).min().unstack()\nboth = co[co.method.str.startswith(\"cwt_\")].groupby([\"method\", \"record\"]).size().groupby(\"method\").min()\nmins[\"both legs\"] = both\nprint(\"\\\\nfewest CWT co-contractions in any subject (expected at least 90):\")\nprint(mins.to_string())\n''', [\"claim:stride-count\"])\n\nresult(\"stride-count\")\n\nmd('''\n### same-number-of-intervals\n\n> CWT and DT identify the same number of co-contraction intervals in the whole walking dataset.\n''')\n\ncode('''\ncounts = co.groupby([\"method\", \"leg\"]).size().unstack()\ncounts[\"both\"] = counts.sum(axis=1)\nprint(counts.to_string())\nrows = []\nfor cw in (\"cwt_a\", \"cwt_b\", \"cwt_c\", \"cwt_a_mln\", \"cwt_a_nomerge\"):\n    for dt in (\"dt\", \"dt_rawsigma\", \"dt_mln\"):\n        for leg in (\"RT\", \"LT\", \"both\"):\n            a, b = counts.loc[cw, leg], counts.loc[dt, leg]\n            rows.append({\"cwt\": cw, \"dt\": dt, \"leg\": leg, \"cwt n\": a, \"dt n\": b, \"difference %\": 100 * (a - b) / b})\ncmp_ = pd.DataFrame(rows)\nprint(cmp_.round(1).to_string(index=False))\nprint(\"\\\\nsmallest absolute difference under the claims file's readings (cwt_a/b/c against dt):\",\n      cmp_[cmp_.cwt.isin([\"cwt_a\", \"cwt_b\", \"cwt_c\"]) & (cmp_.dt == \"dt\")][\"difference %\"].abs().min().round(1), \"%\")\nprint(\"smallest over every variant:\", cmp_[\"difference %\"].abs().min().round(1), \"%\")\n''', [\"claim:same-number-of-intervals\"])\n\nresult(\"same-number-of-intervals\")\n\nmd('''\n### fig8-cwt-dt-population\n\n> Averaged over the population, the onset and offset of the early-stance co-contraction found by CWT do not\n> differ significantly from those found by the DT reference.\n''')\n\ncode('''\n# Early-stance co-contraction: the first of the stride with onset in H or F (before the end of F).\nes = co[co.on < co.f_end].sort_values(\"n\").groupby([\"record\", \"leg\", \"stride\", \"method\"]).first().reset_index()\n\n\ndef population(cw, dt, leg):\n    a, b = es[(es.method == cw) & (es.leg == leg)], es[(es.method == dt) & (es.leg == leg)]\n    out = {\"cwt\": cw, \"dt\": dt, \"leg\": leg}\n    for q in (\"on_ms\", \"off_ms\"):\n        sa, sb = a.groupby(\"record\")[q].mean(), b.groupby(\"record\")[q].mean()\n        out[f\"{q} cwt\"], out[f\"{q} dt\"] = sa.mean(), sb.mean()\n        out[f\"{q} test\"], out[f\"{q} p\"] = cc.compare(sa, sb)\n        out[f\"{q} pooled p\"] = cc.compare(a[q], b[q])[1]\n    out[\"strides with one, cwt/dt\"] = f\"{len(a)}/{len(b)}\"\n    return out\n\n\npop = pd.DataFrame([population(cw, dt, leg) for cw in (\"cwt_a\", \"cwt_b\", \"cwt_c\", \"cwt_a_mln\")\n                    for dt in (\"dt\", \"dt_rawsigma\", \"dt_mln\") for leg in (\"RT\", \"LT\")])\nprint(pop.to_string(index=False, float_format=lambda v: f\"{v:.3g}\"))\nprint(\"\\\\nreadings where neither subject-mean test is significant:\",\n      int(((pop[\"on_ms p\"] >= 0.05) & (pop[\"off_ms p\"] >= 0.05)).sum()), \"of\", len(pop))\n''', [\"claim:fig8-cwt-dt-population\"])\n\nresult(\"fig8-cwt-dt-population\")\n\nmd('''\n### fig8-cwt-dt-each-subject\n\n> In every single subject the early-stance co-contraction onset and offset by CWT do not differ significantly\n> from those by DT.\n''')\n\ncode('''\nrows = []\nfor cw in (\"cwt_a\", \"cwt_b\", \"cwt_c\"):\n    for dt in (\"dt\", \"dt_rawsigma\"):\n        for leg in (\"RT\", \"LT\"):\n            a, b = es[(es.method == cw) & (es.leg == leg)], es[(es.method == dt) & (es.leg == leg)]\n            ps = []\n            for r in subjects:\n                for q in (\"on_ms\", \"off_ms\"):\n                    x, y = a[a.record == r][q], b[b.record == r][q]\n                    if len(x) >= 3 and len(y) >= 3:\n                        ps.append(cc.compare(x, y)[1])\n            ps = np.array(ps)\n            rows.append({\"cwt\": cw, \"dt\": dt, \"leg\": leg, \"tests\": len(ps), \"significant\": int((ps < 0.05).sum()),\n                         \"significant, Bonferroni\": int((ps < 0.05 / len(ps)).sum())})\nprint(pd.DataFrame(rows).to_string(index=False))\na, b = es[(es.method == \"cwt_a\") & (es.leg == \"RT\")], es[(es.method == \"dt\") & (es.leg == \"RT\")]\nprint(\"\\\\nfirst reading (cwt_a against dt, right leg), mean onset and offset (ms) per subject:\")\nprint(pd.DataFrame({\"cwt on\": a.groupby(\"record\").on_ms.mean(), \"dt on\": b.groupby(\"record\").on_ms.mean(),\n                    \"cwt off\": a.groupby(\"record\").off_ms.mean(), \"dt off\": b.groupby(\"record\").off_ms.mean()}).round(0).to_string())\n''', [\"claim:fig8-cwt-dt-each-subject\"])\n\nresult(\"fig8-cwt-dt-each-subject\")\n\nmd('''\n### fig7-early-stance-late-swing\n\n> Co-contraction of TA and GL occurs in early stance, during weight acceptance, and in late swing, with a high\n> occurrence rate in late swing, as reported in earlier studies of ankle co-contraction.\n''')\n\ncode('''\nPH5 = [\"early stance (H)\", \"mid stance (F)\", \"push off (P)\", \"early swing\", \"late swing\"]\n\n\ndef occurrence(method, leg):\n    c = co[(co.method == method) & (co.leg == leg)]\n    s = st[st.ok & (st.leg == leg)].copy()\n    s[\"dur\"] = s.stop - s.start\n    bounds = np.c_[np.zeros(len(s)), s.h_end, s.f_end, s.toe_off, s.toe_off + (s.dur - s.toe_off) / 2, s.dur]\n    b = pd.DataFrame(bounds, columns=[\"b0\", \"b1\", \"b2\", \"b3\", \"b4\", \"b5\"], index=s.set_index([\"record\", \"stride\"]).index)\n    c = c.join(b, on=[\"record\", \"stride\"])\n    out = {}\n    for i, name in enumerate(PH5):\n        lo, hi = c[f\"b{i}\"], c[f\"b{i + 1}\"]\n        hit = c[(c.on < hi) & (c.off > lo) & (hi > lo)]\n        n_hit = hit.groupby(\"record\").stride.nunique()\n        out[name] = (n_hit / s.groupby(\"record\").size()).reindex(subjects).fillna(0)\n    return pd.DataFrame(out)\n\n\nfor method in (\"cwt_a\", \"cwt_b\", \"cwt_c\", \"cwt_a_mln\"):\n    for leg in (\"RT\", \"LT\"):\n        occ = occurrence(method, leg)\n        mean = occ.mean()\n        found = (occ > 0.1).sum()\n        rank = list(mean.sort_values(ascending=False).index)\n        print(f\"{method} {leg}: mean occurrence rate\", mean.round(2).to_dict())\n        print(f\"   subjects with a rate above 0.1: {found.to_dict()}; ranking: {rank}\")\n        print(\"   late swing above mid stance, push off and early swing:\",\n              bool(mean[\"late swing\"] > mean[[\"mid stance (F)\", \"push off (P)\", \"early swing\"]].max()))\nprint(\"\\\\nlegs with no H phase (heel switch never alone) in the kept strides:\",\n      st[st.ok].groupby([\"record\", \"leg\"]).h_end.max().pipe(lambda v: v[v == 0]).index.tolist())\n''', [\"claim:fig7-early-stance-late-swing\"])\n\nresult(\"fig7-early-stance-late-swing\")\n\nmd('''\n### fig9-max-frequency-swing-higher\n\n> The maximum frequency of co-contraction varies widely between subjects and within strides, and is higher in\n> swing than in stance, both on average and at its peak.\n''')\n\ncode('''\ndef bars(method, leg, grouping, fcol, min_share=0.0):\n    c = co[(co.method == method) & (co.leg == leg)].copy()\n    c[\"phase\"] = np.where(c.on < c.toe_off, \"stance\", \"swing\")\n    if grouping == \"order\":\n        c[\"group\"] = c.groupby([\"record\", \"stride\", \"phase\"]).cumcount()\n    else:  # the five phases of fig7, by onset\n        dur = c.dur\n        sw_mid = c.toe_off + (dur - c.toe_off) / 2\n        c[\"group\"] = np.select([c.on < c.h_end, c.on < c.f_end, c.on < c.toe_off, c.on < sw_mid], [0, 1, 2, 3], 4)\n    n_str = st[st.ok & (st.leg == leg)].groupby(\"record\").size()\n    g = c.groupby([\"record\", \"phase\", \"group\"])\n    out = pd.DataFrame({\"mean\": g[fcol].mean(), \"sd_within\": g[fcol].std(), \"strides\": g.stride.nunique()}).reset_index()\n    out[\"share\"] = out.strides / out.record.map(n_str)\n    return out[out.share >= min_share]\n\n\nrows = []\nfor method in (\"cwt_a\", \"cwt_b\", \"cwt_c\"):\n    for leg in (\"RT\", \"LT\"):\n        for grouping in (\"order\", \"phase5\"):\n            for fcol in (\"fmax\", \"fmax_b\"):\n                for min_share in (0.0, 0.1):\n                    b = bars(method, leg, grouping, fcol, min_share)\n                    st_, sw_ = b[b.phase == \"stance\"][\"mean\"], b[b.phase == \"swing\"][\"mean\"]\n                    rows.append({\"method\": method, \"leg\": leg, \"grouping\": grouping, \"freq\": fcol, \"min share\": min_share,\n                                 \"bars stance/swing\": f\"{len(st_)}/{len(sw_)}\",\n                                 \"mean stance\": st_.mean(), \"mean swing\": sw_.mean(), \"max stance\": st_.max(), \"max swing\": sw_.max(),\n                                 \"mean higher\": sw_.mean() > st_.mean(), \"peak higher\": sw_.max() > st_.max(),\n                                 \"bar range\": f\"{b['mean'].min():.0f}-{b['mean'].max():.0f}\",\n                                 \"median SD within\": b.sd_within.median()})\nf9 = pd.DataFrame(rows)\nprint(f9.round(1).to_string(index=False))\nprint(\"\\\\nreadings with both higher in swing:\", int((f9[\"mean higher\"] & f9[\"peak higher\"]).sum()), \"of\", len(f9),\n      \"; with one of the two:\", int((f9[\"mean higher\"] ^ f9[\"peak higher\"]).sum()), \"; neither:\", int((~f9[\"mean higher\"] & ~f9[\"peak higher\"]).sum()))\n''', [\"claim:fig9-max-frequency-swing-higher\"])\n\nresult(\"fig9-max-frequency-swing-higher\")\n\nmd('''\n### fig10-min-frequency-variable-in-stance\n\n> The minimum frequency of co-contraction also varies, mainly in the stance phase.\n''')\n\ncode('''\nrows = []\nfor method in (\"cwt_a\", \"cwt_b\", \"cwt_c\"):\n    for leg in (\"RT\", \"LT\"):\n        for grouping in (\"order\", \"phase5\"):\n            for fcol in (\"fmin\", \"fmin_b\"):\n                for min_share in (0.0, 0.1):\n                    b = bars(method, leg, grouping, fcol, min_share)\n                    st_, sw_ = b[b.phase == \"stance\"][\"mean\"], b[b.phase == \"swing\"][\"mean\"]\n                    rows.append({\"method\": method, \"leg\": leg, \"grouping\": grouping, \"freq\": fcol, \"min share\": min_share,\n                                 \"SD stance bars\": st_.std(), \"SD swing bars\": sw_.std(),\n                                 \"mean stance\": st_.mean(), \"mean swing\": sw_.mean(), \"stance more variable\": st_.std() > sw_.std()})\nf10 = pd.DataFrame(rows)\nprint(f10.round(1).to_string(index=False))\nprint(\"\\\\nreadings where the SD across stance bars exceeds that across swing bars:\", int(f10[\"stance more variable\"].sum()), \"of\", len(f10))\n''', [\"claim:fig10-min-frequency-variable-in-stance\"])\n\nresult(\"fig10-min-frequency-variable-in-stance\")\n\ncode('''\n# One representative stride: the coscalogram of TA and GL and the intervals by each reading.\nrec = cc.load(\"S5\")\ncmap = cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))\ns0 = st[(st.record == \"S5\") & (st.leg == \"RT\") & st.ok].iloc[10]\nsig = {m: cc.denoise(cc.bandpass(cc.physical(rec, cmap[\"RT\"][m]))) for m in (\"TA\", \"GL\")}\nscales, freqs = cc.scales_for(cc.FS)\nbank = cc.CWTBank(scales, 8192)\nw1, w2 = bank(sig[\"TA\"][s0.start:s0.stop]), bank(sig[\"GL\"][s0.start:s0.stop])\nC = np.abs(w1 * w2)\nt = np.arange(s0.stop - s0.start) / cc.FS * 1000\nfig, ax = plt.subplots(2, 1, figsize=(9, 5), sharex=True)\nax[0].plot(t, sig[\"TA\"][s0.start:s0.stop], lw=0.5, label=\"TA\")\nax[0].plot(t, sig[\"GL\"][s0.start:s0.stop], lw=0.5, label=\"GL\")\nax[0].axvline(s0.toe_off / cc.FS * 1000, color=\"k\", ls=\"--\")\nax[0].legend()\nax[1].pcolormesh(t, freqs, np.log10(C + C.max() * 1e-6), shading=\"auto\")\nax[1].set_yscale(\"log\")\nfor r, y in ((\"a\", 25), (\"b\", 35), (\"c\", 50)):\n    for a0, a1, *_ in cc.coscalogram_intervals(w1, w2, freqs, r, n_min=60):\n        ax[1].plot([a0 / 2, a1 / 2], [y, y], lw=3, color=\"w\")\nax[1].set_xlabel(\"ms from heel strike\")\nax[1].set_ylabel(\"Hz\")\nplt.show()\nprint(\"S5 RT stride 10: |C| spans\", f\"{C.min():.3g}\", \"to\", f\"{C.max():.3g}\", \"; toe-off at\", s0.toe_off / 2, \"ms; stride\",\n      (s0.stop - s0.start) / 2, \"ms\")\ndel rec\n''')\n\nmd(open(Path(__file__).with_name(\"summary.md\")).read() if Path(__file__).with_name(\"summary.md\").exists() else \"## Summary\\n\\nTo be written.\")\n\ncode('''\nprint(f\"notebook ran in {(time.time() - started) / 60:.1f} min\")\n''')\n\nnb = nbformat.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}\nnbformat.write(nb, ENTRY / \"reproduce_nardo_2022.ipynb\")\nprint(\"written\", len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
echo $TMPDIR; date -u
```

```
/tmp/claude-1001
Mon Dec 21 05:44:07 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/header.md",
 "content": "# Reproducing Di Nardo et al. (2022) from PhysioNet semg\n\n**Paper.** Di Nardo F, Morbidoni C, Fioretti S, Strazza A (2022). Muscle co-contraction detection in the\ntime-frequency domain. *Sensors* 22(13), 4886. [doi:10.3390/s22134886](https://doi.org/10.3390/s22134886).\nThe claims file was written from the version of record (open access, PMC9269699), with no supplement; the\npaper links no code.\n\n**Dataset.** [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/), \"Surface electromyographic signals\ncollected during long-lasting ground walking of young able-bodied subjects\", version 1.0.1, DOI\n10.13026/grdj-qx06, read anonymously from `https://physionet.org/files/semg/1.0.1/` with `wfdb`\n(`pn_dir=\"semg/1.0.1\"`). The paper cites version 1.0.0 (accessed 30 May 2022). Version 1.0.1 is pinned\nbecause it is the latest published version and the one this attempt was asked to read; the data check below\nshows that its signal files are byte for byte those of 1.0.0, so the analysis reads the same signals the\npaper could have read. The versions differ in two headers: 1.0.1 renames S1 to S01 and corrects the channel\norder of its header, and relabels the units of S01 and S21. Files read whole and their SHA-256:\n`RECORDS` 3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25, `Subject_info.csv`\n3076c0c3d076fc176664788321494dedf4e501eb2b5fec91e811f730ed444cc7, `SHA256SUMS.txt`\n3f662005d82543bb2c6369ccf6137174d1be39e8dbdab230ba035f5f2c470aba. The WFDB records (`S01` to `S31`, `.hea`\nand `.dat`) are read by `wfdb`; their SHA-256 are those of `SHA256SUMS.txt`, printed in the data check.\n\n**What the dataset holds.** 31 records of about 2 to 5 min of walking, 2000 Hz, each with a footswitch, a\ngoniometer and five sEMG channels (TA, GL, RF, HAM, VL) per leg, and a table of subjects. Two records (S13 and\nS28) are the same recording, so there are 30 distinct recordings, the number of subjects the paper uses. The\nsimulated signals of the paper's Methods 2.2 are not deposited; they are generated here as the Methods\ndescribe, with the values the paper leaves open set as assumptions.\n\n**Method.** The paper's pipeline as `cocontraction.py` implements it, with the source of each parameter in its\ndocstrings: band-pass 20 to 450 Hz, wavelet denoising with the soft Donoho threshold, a db4 CWT over 20 to 450 Hz\nper stride, the coscalogram of TA and GL, and co-contraction where it exceeds 1% of the stride's peak; the\nreference is Bonato's double-threshold detector (DT) on the denoised TA and GL. Strides are cut from each leg's\nfootswitch. Where the paper leaves a detail open, every reading named in the claims file is run.\n\n| Claim | Tested | Data |\n|---|---|---|\n| sim-detection-accuracy | yes | simulation |\n| sim-ae-5db-higher | yes | simulation |\n| sim-ae-decreases-with-snr | yes | simulation |\n| sim-ae-stable-above-5db | yes | simulation |\n| sim-td-within-5ms | yes | simulation |\n| table1-td-values | yes | simulation |\n| snr-denoising-improves | yes | dataset |\n| table2-snr-summary | yes | dataset |\n| table2-per-subject-snr | yes | dataset |\n| stride-count | yes | dataset |\n| fig8-cwt-dt-population | yes | dataset |\n| fig8-cwt-dt-each-subject | yes | dataset |\n| same-number-of-intervals | yes | dataset |\n| fig7-early-stance-late-swing | yes | dataset |\n| fig9-max-frequency-swing-higher | yes | dataset |\n| fig10-min-frequency-variable-in-stance | yes | dataset |\n"
}
```

```
File created successfully at: /tmp/claude-1001/header.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q nbformat nbconvert ipykernel pyyaml 2>&1|tail -1; python build_nb.py && cd entries/nardo-2022 && time jupyter nbconvert --to notebook --execute reproduce_nardo_2022.ipynb --output $TMPDIR/exec.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -5
```

```
written 74 cells
[NbConvertApp] Converting notebook reproduce_nardo_2022.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 312093 bytes to /tmp/claude-1001/exec.ipynb

real	2m4.982s
user	1m39.092s
sys	0m2.406s
```

**Agent**

The full notebook runs in about 2 minutes. Reading the outputs now.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import nbformat
nb=nbformat.read("exec.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    tags=c.metadata.get("tags",[])
    out="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
    err=[o for o in c.outputs if o.output_type=="error"]
    print(f"=== cell {i} {tags}"); print(out[:6000])
    if err: print("ERROR", err[0].ename, err[0].evalue)
EOF
```

```
<persisted-output>
Output too large (63.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45935869-3a50-4a45-9fa9-72e7aeabda9d/tool-results/bqynvi3mm.txt

Preview (first 2KB):
=== cell 1 []
PhysioNet semg version 1.0.1 (DOI 10.13026/grdj-qx06), read from https://physionet.org/files/semg/1.0.1/

=== cell 3 ['sanity']
SHA256SUMS.txt of 1.0.1: 65 files
RECORDS SHA-256 3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25 (checked on reading)
Subject_info.csv SHA-256 3076c0c3d076fc176664788321494dedf4e501eb2b5fec91e811f730ed444cc7 (checked on reading)
RECORDS lists: S1 S2 S3 S4 S5 S6 S7 S8 S9 S10 S11 S12 S13 S14 S15 S16 S17 S18 S19 S20 S21 S22 S23 S24 S25 S26 S27 S28 S29 S30 S31
Header files present: S01 S2 S3 S4 S5 S6 S7 S8 S9 S10 S11 S12 S13 S14 S15 S16 S17 S18 S19 S20 S21 S22 S23 S24 S25 S26 S27 S28 S29 S30 S31
Listed but absent: ['S1'] ; present but unlisted: ['S01']

Subject_info.csv columns: ['N.', 'Signal name', 'Gender', 'Age (years)', 'Height (cm)', 'Weight (Kg)']
 N. Signal name Gender  Age (years)  Height (cm)  Weight (Kg)
  1    Subject1      F         25.0        152.0         45.0
  2    Subject2      M         24.0        182.0         70.0
  3    Subject3      F         24.0        158.0         49.0
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45935869-3a50-4a45-9fa9-72e7aeabda9d/tool-results/bqynvi3mm.txt",
 "offset": 40,
 "limit": 330
}
```

```
40	 27   Subject27      F         23.0        160.0         48.0
41	 28   Subject28      M         26.0        183.0         76.0
42	 29   Subject29      M         21.0        186.0         86.0
43	 30   Subject30      M         23.0        178.0         66.0
44	 31   Subject31      F          NaN          NaN          NaN
45	
46	Sampling rates: [2000] ; channels per record: [14]
47	Recording length (min): median 4.26 range 2.02 to 5.33
48	record   fs  minutes    units
49	   S01 2000     5.09       mV
50	    S2 2000     5.29 V,deg,uV
51	    S3 2000     4.72 V,deg,uV
52	    S4 2000     4.47 V,deg,uV
53	    S5 2000     5.33 V,deg,uV
54	    S6 2000     5.17 V,deg,uV
55	    S7 2000     5.16 V,deg,uV
56	    S8 2000     4.23 V,deg,uV
57	    S9 2000     4.25 V,deg,uV
58	   S10 2000     4.17 V,deg,uV
59	   S11 2000     4.32 V,deg,uV
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45935869-3a50-4a45-9fa9-72e7aeabda9d/tool-results/bqynvi3mm.txt",
 "offset": 370,
 "limit": 400
}
```

```
370	    sln bandpassed   c   RT        30 Mann-Whitney 3.32e-06     1.86e-09        30       t-test 1.43e-05     1.86e-09
371	    sln bandpassed   c   LT        30       t-test 1.15e-06     1.86e-09        30       t-test 2.92e-06     1.86e-09
372	    sln bandpassed   c both        30       t-test 1.01e-06     1.86e-09        30       t-test  1.5e-06     1.86e-09
373	    mln   denoised   a   RT        30       t-test 3.96e-25     1.86e-09        30       t-test 6.08e-28     1.86e-09
374	    mln   denoised   a   LT        30       t-test 3.03e-24     1.86e-09        30       t-test 7.48e-32     1.86e-09
375	    mln   denoised   a both        30       t-test 4.63e-26     1.86e-09        30       t-test 1.24e-32     1.86e-09
376	    mln   denoised   b   RT        30       t-test 4.21e-30     1.86e-09        30       t-test 4.05e-29     1.86e-09
377	    mln   denoised   b   LT        30       t-test 6.66e-30     1.86e-09        30       t-test 1.03e-32     1.86e-09
378	    mln   denoised   b both        30       t-test 1.64e-31     1.86e-09        30       t-test 4.08e-33     1.86e-09
379	    mln   denoised   c   RT        30 Mann-Whitney 3.02e-11     1.86e-09        30       t-test 2.44e-29     1.86e-09
380	    mln   denoised   c   LT        30       t-test 2.16e-29     1.86e-09        30       t-test 5.36e-32     1.86e-09
381	    mln   denoised   c both        30 Mann-Whitney 3.02e-11     1.86e-09        30       t-test 1.41e-32     1.86e-09
382	    mln bandpassed   a   RT        30       t-test 1.91e-18     1.86e-09        30       t-test 2.92e-15     1.86e-09
383	    mln bandpassed   a   LT        30 Mann-Whitney  4.2e-10     1.86e-09        30       t-test 3.52e-18     1.86e-09
384	    mln bandpassed   a both        30 Mann-Whitney 3.02e-11     1.86e-09        30       t-test 1.45e-18     1.86e-09
385	    mln bandpassed   b   RT        30 Mann-Whitney 4.08e-11     1.86e-09        30       t-test 1.24e-16     1.86e-09
386	    mln bandpassed   b   LT        30 Mann-W
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python - <<'EOF'
p="build_nb.py"; s=open(p).read()
# fig7 decimals
s=s.replace('print(f"{method} {leg}: mean occurrence rate", mean.round(2).to_dict())','print(f"{method} {leg}: mean occurrence rate", mean.round(4).to_dict())')
s=s.replace('''print(f10.round(1).to_string(index=False))''','''print(f10.round(3).to_string(index=False))''')
# 1.0.0 S1 header cell after units cell
anchor = "md('''\nWith the same gains, an sEMG channel spans"
add = """code('''
# Version 1.0.0's header of S1 against its signal file (the same bytes as 1.0.1's S01.dat).
h0 = cc.wfdb.rdheader("S1", pn_dir=f"{cc.SLUG}/1.0.0")
rec = cc.load("S01")
kinds = cc.classify_channels(rec.d_signal)
first = rec.d_signal[0]
print("channel | 1.0.0 label | 1.0.0 first value | 1.0.1 label | 1.0.1 first value | first sample in the file | values hold")
for i in range(14):
    print(i, "|", h0.sig_name[i], "|", h0.init_value[i], "|", rec.sig_name[i], "|", rec.init_value[i], "|", first[i], "|", kinds[i])
print("1.0.0 labels that disagree with the values:", sum(not h0.sig_name[i].startswith(kinds[i]) for i in range(14)), "of 14")
print("1.0.1 labels that disagree with the values:", sum(not rec.sig_name[i].startswith(kinds[i]) for i in range(14)), "of 14")
del rec
''', ["finding-s1-header-1.0.0"])

"""
assert anchor in s
s=s.replace(anchor, add+anchor,1)
# extra tags
s=s.replace('''print(heads[["record", "fs", "minutes", "units"]].to_string(index=False))
\'\'\', ["sanity"])''','''print(heads[["record", "fs", "minutes", "units"]].to_string(index=False))
\'\'\', ["sanity", "finding-records-s01"])''')
s=s.replace('''\'\'\', ["claim:stride-count"])''','''\'\'\', ["claim:stride-count", "finding-stride-count"])''')
open(p,"w").write(s)
EOF
grep -n "finding-" build_nb.py
```

```
Mon Dec 21 05:47:36 UTC 2026
85:''', ["sanity", "finding-records-s01"])
114:''', ["finding-duplicate-s13-s28"])
139:''', ["finding-s21-labels"])
161:''', ["finding-units"])
175:''', ["finding-s1-header-1.0.0"])
644:''', ["claim:stride-count", "finding-stride-count"])
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="build_nb.py"; s=open(p).read()
old='''# Table 2 of the paper is read from the claims file's claim only through its two examples; the full table is
# printed in the paper (Table 2). Its values per subject (TA raw, TA den, GL raw, GL den) are needed to compare;
# they are typed from the paper's Table 2 below, as the reference the claim is tested against.'''
new='''# The reference values of this claim: Table 2 of the paper, per subject (TA raw, TA denoised, GL raw,
# GL denoised, dB), as printed there. The claims file quotes two of its rows; the criterion compares all 30.'''
assert old in s; s=s.replace(old,new)
old2='''clock check below, where GL is active in stance and TA in swing for every leg, supports this mapping.'''
new2='''clock check below, where GL is active in stance and TA in swing for every leg, supports this mapping. In S25 the
channel labelled RT HAM changes slowly, as no other sEMG channel does; it is not used here.'''
assert old2 in s; s=s.replace(old2,new2)
open(p,"w").write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python build_nb.py && cd entries/nardo-2022 && jupyter nbconvert --to notebook --execute reproduce_nardo_2022.ipynb --output $TMPDIR/exec.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -1; cd $TMPDIR && python - <<'EOF'
import nbformat
nb=nbformat.read("exec.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    tags=c.metadata.get("tags",[])
    if not any(t in tags for t in ["finding-s1-header-1.0.0","claim:fig7-early-stance-late-swing"]) and "fig10" not in str(tags): continue
    out="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
    print(f"=== cell {i} {tags}"); print(out[:5000])
EOF
```

```
written 75 cells
[NbConvertApp] Writing 314885 bytes to /tmp/claude-1001/exec.ipynb
=== cell 11 ['finding-s1-header-1.0.0']
channel | 1.0.0 label | 1.0.0 first value | 1.0.1 label | 1.0.1 first value | first sample in the file | values hold
0 | baso LT FOOT | -29127 | baso LT FOOT | -29127 | -29127 | baso
1 | semg LT TIB.A | -7422 | gonio RT HIP | -32394 | -32394 | gonio
2 | semg LT LAT.G | -303 | semg LT TIB.A | -7422 | -7422 | semg
3 | semg LT REC.F | 626 | semg LT LAT.G | -303 | -303 | semg
4 | semg LT HAM | 1005 | semg LT REC.F | 626 | 626 | semg
5 | semg LT LAT.V | -1773 | semg LT HAM | 1005 | 1005 | semg
6 | baso RT FOOT | -30676 | semg LT LAT.V | -1773 | -1773 | semg
7 | gonio RT HIP | -32394 | baso RT FOOT | -30676 | -30676 | baso
8 | gonio RT KNEE | -29250 | gonio RT KNEE | -29250 | -29250 | gonio
9 | semg RT TIB.A | 176 | semg RT TIB.A | 176 | 176 | semg
10 | semg RT LAT.G | 4029 | semg RT LAT.G | 4029 | 4029 | semg
11 | semg RT REC.F | 4645 | semg RT REC.F | 4645 | 4645 | semg
12 | semg RT HAM | 3243 | semg RT HAM | 3243 | 3243 | semg
13 | semg RT LAT.V | -5242 | semg RT LAT.V | -5242 | -5242 | semg
1.0.0 labels that disagree with the values: 3 of 14
1.0.1 labels that disagree with the values: 0 of 14
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import nbformat
nb=nbformat.read("exec.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    tags=c.metadata.get("tags",[])
    out="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
    if "claim:fig9-max-frequency-swing-higher" in tags or "claim:fig10-min-frequency-variable-in-stance" in tags: print(out[-1500:])
    if i>=71: print(i, out)
EOF
```

```
RT   phase5 fmax_b        0.1             87/54        428.3       435.0       449.4      450.0         True         True   318-450              27.6
 cwt_c  LT    order   fmax        0.0            131/92        345.4       350.9       434.3      450.0         True         True   197-450              81.9
 cwt_c  LT    order   fmax        0.1             91/57        362.0       354.1       434.3      439.9        False         True   233-440              84.8
 cwt_c  LT    order fmax_b        0.0            131/92        428.3       439.2       450.0      450.0         True        False   347-450              27.0
 cwt_c  LT    order fmax_b        0.1             91/57        429.2       438.5       450.0      450.0         True        False   355-450              27.4
 cwt_c  LT   phase5   fmax        0.0             89/60        367.5       340.4       436.2      448.3        False         True   195-448              81.6
 cwt_c  LT   phase5   fmax        0.1             88/58        368.0       339.6       436.2      448.3        False         True   195-448              81.3
 cwt_c  LT   phase5 fmax_b        0.0             89/60        430.1       437.4       449.1      450.0         True         True   338-450              27.1
 cwt_c  LT   phase5 fmax_b        0.1             88/58        430.2       437.8       449.1      450.0         True         True   338-450              27.0

readings with both higher in swing: 9 of 48 ; with one of the two: 31 ; neither: 8

012                 False
 cwt_c  RT   phase5   fmin        0.0           1.227          3.684       21.347      23.457                 False
 cwt_c  RT   phase5   fmin        0.1           1.186          2.735       21.327      23.042                 False
 cwt_c  RT   phase5 fmin_b        0.0           0.009          0.027       20.003      20.010                 False
 cwt_c  RT   phase5 fmin_b        0.1           0.009          0.028       20.003      20.011                 False
 cwt_c  LT 
[... 14 more lines not kept]
```

**Agent**

Outcomes are settled: 4 reproduced (fig9 and fig10 only by edge cases), 1 partially reproduced, 11 not reproduced. Writing the conclusions, summary and entry files now.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/conclusions.yaml",
 "content": "sim-detection-accuracy: >-\n  **Result: not reproduced.** Pooled over the four SNRs, recall is 97.8% and precision 79.1% under threshold\n  reading (a) and the claim's seed; recall stays within 97.2 to 99.5% and precision within 69.4 to 80.8% over\n  every reading and the five seeds. Recall is within the claim's tolerance; precision is not, because the method\n  finds extra intervals at 5 and 10 dB (164 and 134 detections for 100 pairs under reading (a)). At 15 and 20 dB\n  both are 100% under reading (a). The simulation's parameters are assumptions (`cc.simulate_pair`), since the paper\n  gives none.\nsim-ae-5db-higher: >-\n  **Result: reproduced.** Under reading (a) and the claim's seed, the absolute error at 5 dB is larger than at 10,\n  15 and 20 dB in all six comparisons, each with p below 0.05 (the 5 dB against 10 dB offset comparison has p =\n  0.0189). Over the five seeds, 6, 6, 5, 5 and 4 of the six comparisons hold under reading (a); readings (b) and (c)\n  give 5 of 6 under the claim's seed, the offset at 10 dB missing (p = 0.064 and 0.052).\nsim-ae-decreases-with-snr: >-\n  **Result: reproduced.** Under the claim's seed, the mean and the median absolute error fall at every step from 5\n  to 20 dB for both onset and offset under all three readings (reading (a), onset means 38.55, 30.87, 15.94 and\n  10.91 ms). Under three of the four other seeds one step rises in reading (a), while the error at 20 dB stays\n  below that at 5 dB in every case.\nsim-ae-stable-above-5db: >-\n  **Result: not reproduced.** The paper's multi-group test over 10, 15 and 20 dB (Kruskal-Wallis, as the errors\n  are not normal) finds the errors differ, under the claim's seed and reading (a) for the onset (p = 3.1e-05,\n  medians 16.5, 12.0 and 9.0 ms) and for the offset (p = 0.00018, medians 16.0, 11.0 and 9.0 ms). The offset test\n  is significant under every reading and seed shown.\nsim-td-within-5ms: >-\n  **Result: partially reproduced.** Under reading (a) and the claim's seed, 12 of the 16 mean and median time\n  delays lie within -5.5 to 5.5 ms; the four outside are the 5 dB values (onset mean 19.86 and median 20.0 ms,\n  offset mean -18.87 and median -15.0 ms). Under the other four seeds 10 or 11 lie within the range, and readings\n  (b) and (c) give 7 to 10.\ntable1-td-values: >-\n  **Result: not reproduced.** Under reading (a) and the claim's seed, 5 of the 8 mean time delays are within the\n  paper's SD of its means and none of the 8 SDs is within 10% of the paper's: the SDs here are 12.5 to 56.2 ms,\n  against 2.5 to 14.6 ms in Table 1. Under every reading and seed at most 6 of the 8 means are within tolerance.\nsnr-denoising-improves: >-\n  **Result: reproduced.** Under every one of the 36 readings, denoising raises the SNR of all 30 TA and all 30 GL\n  signals, and the paper's test (Mann-Whitney or t-test by Shapiro-Wilk) gives p below 0.05 for both muscles; under\n  the first reading (sln denoising, SNR (a), right leg) p = 3e-05 for TA and 0.00043 for GL.\ntable2-snr-summary: >-\n  **Result: not reproduced.** No reading gives the paper's values. Under the first reading (sln, SNR (a), right\n  leg) the mean SNR is 21.1 dB raw and 26.5 dB denoised for TA and 20.2 and 25.0 dB for GL, improvements of 25.8%\n  and 24.0%, against 14.5, 19.5, 14.0 and 18.7 dB and 34.5% and 33.6% in the paper. At most one of the four means\n  and two improvements, and at most four of the 14 listed values, are within tolerance under any of the 36\n  readings. The SNR depends strongly on how signal and noise are separated, which the paper does not say.\ntable2-per-subject-snr: >-\n  **Result: not reproduced.** Under any reading and any of the three ways of matching records to the paper's\n  subjects, at most 1 of the 30 subjects has all four SNR values within 10% of Table 2. The per-record values follow\n  the summary above: raw SNR mostly 16 to 27 dB, where Table 2 has 2.4 to 27.3 dB.\nstride-count: >-\n  **Result: not reproduced.** The 30 distinct recordings hold 6946 strides on the left leg and 6971 on the right,\n  13,917 in all (12,854 after the outlier rule), below the tolerance range of 14,683 to 17,947 around the paper's\n  16,315. Every subject has at least 254 CWT co-contractions on one leg under every threshold reading, so the second\n  part holds. The recordings total 129.2 min; 5 min per subject would give about 16,838 strides.\nsame-number-of-intervals: >-\n  **Result: not reproduced.** Over all kept strides of both legs CWT finds 40,288 co-contraction intervals\n  (reading (a)) and DT 103,361, 61.0% fewer by CWT; over the claims file's readings the smallest difference is 60.5%,\n  and over every variant here 41.5%. Without the 30 ms rule CWT finds 543,830.\nfig8-cwt-dt-population: >-\n  **Result: not reproduced.** Over the 30 subject means, the CWT early-stance co-contraction ends at 369 ms after\n  heel strike on the right leg and the DT one at 109 ms (Mann-Whitney p = 1.8e-10), and the onsets differ too (16.0\n  against 1.7 ms, p = 5.6e-05). In none of the 24 combinations of readings and variants are both tests non-significant;\n  the offset differs in every one.\nfig8-cwt-dt-each-subject: >-\n  **Result: not reproduced.** In the first reading (CWT (a) against DT, right leg) 50 of the 60 per-subject tests\n  are significant (46 after Bonferroni correction); over the readings shown, 48 to 59 of 60 are.\nfig7-early-stance-late-swing: >-\n  **Result: reproduced.** Co-contraction is found in early stance (H) in 29 of 30 subjects and in late swing in all\n  30, and late swing has the highest mean occurrence rate, 0.9992 on the right leg under reading (a), above mid\n  stance (0.9824), push off (0.9957) and early swing (0.9847); the same holds for every threshold reading and both\n  legs. The rates are near 1 in every phase but early stance (0.845), so the ranking rests on differences under 0.005.\n  With denoising (b) late swing (0.8613) falls below push off (0.8825).\nfig9-max-frequency-swing-higher: >-\n  **Result: reproduced.** Under 9 of the 48 combinations of readings shown, both the mean and the largest swing bar\n  exceed those of stance (for example CWT (a), right leg, five-phase grouping, frequency reading (b): means 436.4\n  against 427.0 Hz, largest 450.0 against 449.4 Hz). Under the first reading (CWT (a), right leg, order grouping,\n  frequency reading (a)) only the mean is higher (350.6 against 350.0 Hz) and the largest bars are both 450.0 Hz,\n  the top of the analysed band. Bars range from 165 to 450 Hz across subjects and the median SD over strides within\n  a subject is 78.3 Hz, so the variability the paper describes is there. Many maxima sit at the band edge, which\n  limits what the comparison can show.\nfig10-min-frequency-variable-in-stance: >-\n  **Result: reproduced.** The SD across stance bars exceeds that across swing bars under 1 of the 48 combinations\n  of readings (CWT (a), left leg, order grouping, frequency reading (a): 1.935 against 1.920 Hz); under the other\n  47 the swing bars vary more (first reading 2.653 against 4.735 Hz). The minimum frequencies lie within 4 Hz of\n  20 Hz, the bottom of the analysed band, in every reading. The claim passes by its own rule on a difference of\n  0.015 Hz, and the evidence for it is weak.\n"
}
```

```
File created successfully at: /tmp/claude-1001/conclusions.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="conclusions.yaml"; s=open(p).read()
rep=[("the SDs here are 12.5 to 56.2 ms","the SDs here are 11.2 to 56.2 ms"),
("Every subject has at least 254 CWT co-contractions on one leg under every threshold reading, so the second\n  part holds.","Every subject has at least 246 CWT co-contractions on each leg under every threshold reading, so the second\n  part holds."),
("the summary above: raw SNR mostly 16 to 27 dB, where Table 2 has 2.4 to 27.3 dB.","the summary above: under the first reading raw TA SNR runs from 5.5 to 26.8 dB, where Table 2 has 2.4 to 27.3 dB."),
("The minimum frequencies lie within 4 Hz of\n  20 Hz, the bottom of the analysed band, in every reading.","The mean minimum frequency is 20.0 to 23.5 Hz\n  in every reading, close to 20 Hz, the bottom of the analysed band."),
]
for a,b in rep:
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
p="build_nb.py"; s=open(p).read()
a='''print("readings with at least 7 of the 14 values within tolerance:", int((summ["all within"] >= 7).sum()))'''
assert a in s
s=s.replace(a,a+'''
print("largest number within tolerance in any reading: means and improvements", int(summ["means+impr within"].max()),
      "of 6; all values", int(summ["all within"].max()), "of 14")''')
open(p,"w").write(s)
EOF
date -u
```

```
Mon Dec 21 05:51:02 UTC 2026
Shell cwd was reset to
```

**Agent**

Now the summary section, README, entry.yaml and requirements.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/summary.md",
 "content": "## Summary\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\ndifferences from the paper's method.\n\n| Claim | Outcome | Rests on an assumption |\n|---|---|---|\n| sim-detection-accuracy | not reproduced (precision 79.1%) | yes, simulation settings |\n| sim-ae-5db-higher | reproduced (6 of 6; 4 to 6 over seeds) | yes, simulation settings |\n| sim-ae-decreases-with-snr | reproduced (seed-sensitive) | yes, simulation settings |\n| sim-ae-stable-above-5db | not reproduced | yes, simulation settings |\n| sim-td-within-5ms | partially reproduced (12 of 16; seed-sensitive) | yes, simulation settings |\n| table1-td-values | not reproduced | yes, simulation settings |\n| snr-denoising-improves | reproduced | yes, SNR estimate and DT settings |\n| table2-snr-summary | not reproduced | yes, SNR estimate and DT settings |\n| table2-per-subject-snr | not reproduced | yes, SNR estimate and DT settings |\n| stride-count | not reproduced (13,917 strides) | yes, stride rule |\n| same-number-of-intervals | not reproduced | yes, DT settings and 30 ms rule |\n| fig8-cwt-dt-population | not reproduced | yes, DT settings and 30 ms rule |\n| fig8-cwt-dt-each-subject | not reproduced | yes, DT settings and 30 ms rule |\n| fig7-early-stance-late-swing | reproduced (rates near 1 in every phase) | yes, 30 ms rule |\n| fig9-max-frequency-swing-higher | reproduced (9 of 48 readings) | yes, 30 ms rule and grouping |\n| fig10-min-frequency-variable-in-stance | reproduced (1 of 48 readings, by 0.015 Hz) | yes, 30 ms rule and grouping |\n\n**How the analysis differs from the paper's.** The paper links no code and leaves open most settings of the\ndetectors. The simulated signals are generated here with assumed durations, overlaps and counts. The 1% coscalogram\nrule, applied as written, splits each burst into many runs, because the coefficients of the real db4 wavelet\noscillate; runs and gaps under 30 ms (the DT's minimum activation) are merged and dropped. The DT settings (window,\nfirst threshold, noise estimate) are not in the paper and were chosen here; the DT activations cover most of each\nstride, which is why DT finds many short overlaps and its early-stance co-contraction is short. SNR is estimated\nthree ways, as the claims file names, because the paper does not say how signal and noise were separated. The\nfrequency content of a co-contraction spans nearly the whole analysed band (20 to 450 Hz) under the 1% rule, so the\nmaximum and minimum frequencies sit near its edges.\n\n**What was found about the dataset.**\n\n- S13 and S28 are one recording deposited twice: their signal files have the same SHA-256 and their rows in\n  `Subject_info.csv` are equal. The dataset holds 30 distinct recordings, not 31. In the paper's Table 2, subjects\n  13 and 28 have different SNRs, so the paper had two recordings there.\n- In S21 (both versions) the left-leg channel labels are shifted by one: the channel labelled left TA holds a\n  goniometer, the one labelled right footswitch holds sEMG, and the one labelled right hip goniometer holds the\n  right footswitch.\n- In version 1.0.0 the header of S1 had the same kind of shift; 1.0.1 corrected it, renamed the record S01, and\n  left `RECORDS` listing S1.\n- Version 1.0.1 labels every channel of S01 and S21 in mV, where 1.0.0 gave V, deg and uV; at the same gains the\n  sEMG values are microvolts.\n- The recordings last 2.0 to 5.3 min (median 4.26), against \"around 5 min\" in the description, and hold 13,917\n  strides, against the paper's 16,315.\n\nChecks that passed: the sampling rate (2000 Hz) in every header; the `.dat` files of 1.0.0 and 1.0.1 are the same;\nthe footswitch signals are an eight-level code that reduces to H, F, P and S; the footswitch of each leg and its\nTA and GL share one clock (GL stronger in stance and TA in swing in all 60 legs, reversed by a half-stride shift).\n"
}
```

```
File created successfully at: /tmp/claude-1001/summary.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && cat > requirements.in <<'EOF'
matplotlib
numpy
pandas
PyWavelets
scipy
wfdb
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: nardo-2022
type: reproduction
title: Muscle co-contraction in the time-frequency domain (Di Nardo et al. 2022)
description: Tests the findings of Di Nardo, Morbidoni, Fioretti and Strazza (2022) on PhysioNet semg
  version 1.0.1, the walking sEMG and footswitch recordings of 31 young adults. It applies the paper's
  CWT coscalogram detector of TA and GL co-contraction and its double-threshold reference to every
  stride, estimates the SNR before and after wavelet denoising, and repeats the simulation study on
  signals generated as the Methods describe.
license: Apache-2.0
notebooks:
- path: reproduce_nardo_2022.ipynb
  title: Reproducing Di Nardo et al. (2022) from PhysioNet semg
  runtime_minutes: 3
helpers:
- cocontraction.py
related:
- id: physionet:semg/1.0.1
  relation: uses_data
- id: doi:10.3390/s22134886
  relation: reproduces
EOF
cat ../fouke-2025/README.md; python -c "import json;print(json.load(open('../../schemas/entry.schema.json'))['properties'].keys())"
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 15 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/nardo-2022/README.md",
 "content": "# Di Nardo, Morbidoni, Fioretti & Strazza (2022) from PhysioNet semg\n\nTests the findings of [Di Nardo et al. (2022)](https://doi.org/10.3390/s22134886) on\n[PhysioNet semg 1.0.1](https://physionet.org/content/semg/1.0.1/), the walking sEMG and footswitch\nrecordings the paper used, and repeats the paper's simulation study on signals generated as its Methods\ndescribe.\n\n| Claim | Outcome |\n|---|---|\n| Simulation: every co-contraction detected, no false ones | Not reproduced |\n| Simulation: larger error at 5 dB than at 10, 15 and 20 dB | Reproduced |\n| Simulation: error falls as SNR rises | Reproduced |\n| Simulation: no change in error above 5 dB | Not reproduced |\n| Simulation: mean and median time delay within 5 ms | Partially reproduced |\n| Simulation: Table 1 time delays | Not reproduced |\n| Denoising raises the SNR of every signal | Reproduced |\n| Table 2 SNR summary | Not reproduced |\n| Table 2 SNR per subject | Not reproduced |\n| 16,315 strides, at least 100 co-contractions per subject | Not reproduced |\n| CWT and DT find the same number of co-contractions | Not reproduced |\n| CWT and DT early-stance onset and offset agree over the population | Not reproduced |\n| CWT and DT agree in every subject | Not reproduced |\n| Co-contraction in early stance and late swing | Reproduced |\n| Maximum frequency higher in swing | Reproduced |\n| Minimum frequency more variable in stance | Reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper links no code, and most settings of its detectors are not stated, so most outcomes rest on\nassumptions that the notebook states and varies. The attempt record, with the reasons and the differences\nfrom the paper's method, is [`attempts/nardo-2022-01.yaml`](../../attempts/nardo-2022-01.yaml).\n\nChecks made on the data, shown in the notebook: the file list and checksums against `SHA256SUMS.txt`, and\nthe differences from version 1.0.0; the sampling rate and channels of every header; which channel holds a\nfootswitch, a goniometer or sEMG, from the values; the eight-level footswitch code and its reduction to\ngait phases; and the clock shared by each footswitch and its leg's TA and GL. Problems found: S13 and S28 are\none recording deposited twice; S21's left-leg labels are shifted by one channel; `RECORDS` lists S1, which\n1.0.1 renamed S01; 1.0.1 labels the units of S01 and S21 as mV; and the recordings hold fewer strides than\nthe paper reports.\n\n- `reproduce_nardo_2022.ipynb`: the analysis. It takes about three minutes, about half of it reading the\n  records.\n- `cocontraction.py`: loading the records with the channels taken from the values, footswitch phases and\n  strides, band-pass and wavelet denoising, the db4 CWT and coscalogram intervals, the double-threshold\n  detector, SNR, and the simulation. Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/nardo-2022/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python build_nb.py && cd  && python tools/entry.py lock entries/nardo-2022 2>&1 | tail -3 && cat entries/nardo-2022/entry.yaml | grep python; python tools/entry.py check entries/nardo-2022 2>&1 | tail -20
```

```
written 75 cells
wrote nardo-2022/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
0 error(s)
```

**Agent**

Check passes. Writing the attempt record now, then the clean run.

**Agent calls Write**

```json
{
 "file_path": "attempts/nardo-2022-01.yaml",
 "content": "schema_version: 3\nid: nardo-2022-01\ndatasets:\n- archive: physionet\n  id: semg\n  version: 1.0.1\n  doi: 10.13026/grdj-qx06\n  relation: primary\npaper: doi:10.3390/s22134886\ndate: 2026-12-21\nentry: nardo-2022\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50734577009\ninputs:\n- what: Simulated sEMG pairs for the six simulation claims, generated in the notebook as Methods 2.2 of the paper\n    describes (80 to 120 Hz band-limited Gaussian noise modulated by a truncated Gaussian, plus Gaussian background\n    noise, 1000 Hz, 1 s, SNR 5 to 20 dB), with the values the paper leaves open set as assumptions\n    (cocontraction.simulate_pair); the paper's own simulated signals were not deposited.\n  source: doi:10.3390/s22134886\noutcomes:\n- claim: sim-detection-accuracy\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:sim-detection-accuracy\n  measured:\n  - 97.8\n  - 79.1\n  assumed: true\n  notes: Pooled over the four SNRs (100 pairs each), recall 97.8% and precision 79.1% under threshold reading (a) and\n    the claim's seed. Over the three threshold readings and five seeds, recall is 97.2 to 99.5% and precision 69.4 to\n    80.8%. Precision falls short because extra intervals are found at 5 and 10 dB (164 and 134 detections for 100 pairs\n    under reading (a), precision 57.9% and 73.9%); at 15 and 20 dB recall and precision are 100% under reading (a).\n    Seeds give precision 77.4 to 80.1% under reading (a), all outside the tolerance.\n  deviations:\n  - The simulated signals are generated here; the paper gives no number of pairs, activity durations, truncation\n    (alpha), overlaps or filter order. 100 pairs per SNR, activity SD 40 to 100 ms, alpha 1.5 to 2.5, a second activity\n    starting inside the first, and a fourth-order Butterworth were assumed (cocontraction.simulate_pair). The\n    simulation is the claim's data, so the outcome rests on these assumptions.\n  - Anderson's whiteness test (Methods 2.2) was not applied to the simulated signals.\n  - Runs and gaps of the 1% coscalogram rule shorter than 30 ms are merged and dropped, an assumption (see\n    same-number-of-intervals).\n  - A detection counts as a true positive when it overlaps the ground-truth overlap, as the criterion sets.\n- claim: sim-ae-5db-higher\n  outcome: reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:sim-ae-5db-higher\n  assumed: true\n  seed_sensitive: true\n  notes: Under reading (a) and the claim's seed all six comparisons hold (Mann-Whitney, as the errors are not normal);\n    5 dB against 10 dB gives p = 0.0029 for the onset and 0.0189 for the offset, the others p below 1e-4. Mean onset\n    AE is 38.5 ms at 5 dB against 30.9, 15.9 and 10.9 ms. Under the five seeds 6, 6, 5, 5 and 4 of the six comparisons\n    hold (reading (a)); readings (b) and (c) give 5 of 6 under the claim's seed, the offset against 10 dB missing\n    (p = 0.064 and 0.052). The detection claim this depends on is not reproduced on precision; the AE is taken from\n    the detection that overlaps the ground truth most.\n  deviations:\n  - Rests on the assumed simulation settings (see sim-detection-accuracy).\n- claim: sim-ae-decreases-with-snr\n  outcome: reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:sim-ae-decreases-with-snr\n  assumed: true\n  seed_sensitive: true\n  notes: Under the claim's seed the mean and median AE fall at every step for onset and offset under all three\n    readings; reading (a) onset means 38.55, 30.87, 15.94 and 10.91 ms, medians 27.0, 16.5, 12.0 and 9.0 ms. Under\n    seeds plus 1000, 3000 and 4000 one step rises in reading (a) (partially reproduced), and under every seed and\n    reading the AE at 20 dB is below that at 5 dB.\n  deviations:\n  - Rests on the assumed simulation settings (see sim-detection-accuracy).\n- claim: sim-ae-stable-above-5db\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:sim-ae-stable-above-5db\n  assumed: true\n  notes: The paper's multi-group test (Kruskal-Wallis, the AE not being normal) over 10, 15 and 20 dB is significant\n    under the claim's seed and reading (a) for the onset (p = 3.1e-05, medians 16.5, 12.0 and 9.0 ms) and the offset\n    (p = 0.00018, medians 16.0, 11.0 and 9.0 ms). Under the five seeds the onset p is 3.1e-05, 0.027, 0.026, 0.112 and\n    0.00012, and the offset p is below 0.003 in all; readings (b) and (c) give the offset p below 0.02 in every seed.\n    The outcome is the same under all seeds. The pairwise variant mostly finds 10 against 20 dB significant.\n  deviations:\n  - Rests on the assumed simulation settings (see sim-detection-accuracy); with fewer pairs per SNR the test would\n    have less power, and the paper does not give its number.\n- claim: sim-td-within-5ms\n  outcome: partially_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:sim-td-within-5ms\n  assumed: true\n  seed_sensitive: true\n  notes: Under reading (a) and the claim's seed, 12 of 16 values are within -5.5 to 5.5 ms; the four outside are at\n    5 dB (onset mean 19.86, median 20.0 ms; offset mean -18.87, median -15.0 ms). Under the other seeds 10, 10, 11 and\n    10 of 16 are within (not reproduced); readings (b) and (c) give 7 to 10.\n  deviations:\n  - Rests on the assumed simulation settings (see sim-detection-accuracy).\n- claim: table1-td-values\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:table1-td-values\n  measured:\n  - 19.86\n  - -2.74\n  - -1.56\n  - -4.99\n  - -18.87\n  - -2.04\n  - -1.26\n  - 4.34\n  - 46.84\n  - 56.15\n  - 21.09\n  - 12.54\n  - 33.39\n  - 42.71\n  - 18.89\n  - 11.17\n  assumed: true\n  notes: Under reading (a) and the claim's seed 5 of the 8 means are within the paper's SD (the 5 dB onset and offset\n    and the 20 dB offset means are not), and none of the 8 SDs is within 10%; the SDs here are 11.2 to 56.2 ms against\n    2.5 to 14.6 ms. Under every reading and seed at most 6 of 8 means hold, and the SD falls from 5 to 20 dB for both\n    events under 2 of the 5 seeds in reading (a). The SDs depend on the simulation settings the paper does not give.\n  deviations:\n  - Rests on the assumed simulation settings (see sim-detection-accuracy).\n- claim: snr-denoising-improves\n  outcome: reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:snr-denoising-improves\n  assumed: true\n  notes: Under all 36 combinations of denoising (sln, mln), DT noise estimate, SNR reading (a, b, c) and leg, the SNR\n    rises in all 30 TA and 30 GL signals, and the paper's unpaired test gives p below 0.05 for both muscles. First\n    reading (sln, DT noise from the denoised signal, SNR (a), right leg) TA Mann-Whitney p = 3e-05, GL t-test p =\n    0.00043; the paired Wilcoxon variant gives p = 1.9e-09 for both. Raw is the band-passed signal before denoising.\n  deviations:\n  - The paper does not say how sigma_s and sigma_n are separated; the three readings of the claims file are run, with\n    activations from the DT on the denoised signal and the same mask for the raw and the denoised signal (assumed).\n  - The denoising wavelet and depth are not stated (Methods 2.1 gives db4 and 6 levels for the CWT); db4 with 6 levels\n    and the universal soft threshold, with one noise level (sln) or one per level (mln), as the claims file names.\n    The CWT-coefficient reading (c) of the claims file was not run, as a db4 CWT has no inverse in PyWavelets.\n  - DT settings assumed (see same-number-of-intervals).\n  - S28, a copy of S13, is left out; the paper's 30 subjects are taken as the 30 distinct recordings.\n- claim: table2-snr-summary\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:table2-snr-summary\n  measured:\n  - 21.1\n  - 26.5\n  - 20.2\n  - 25.0\n  - 4.1\n  - 6.0\n  - 4.5\n  - 5.5\n  - 21.0\n  - 25.4\n  - 19.6\n  - 24.5\n  - 25.8\n  - 24.0\n  assumed: true\n  notes: Measured values are the first reading (sln, DT noise from the denoised signal, SNR (a), right leg). Under\n    none of the 36 readings are all four means and both improvements within tolerance; at most one of these six, and\n    at most four of the 14 listed values, are within tolerance in any reading, short of the half needed for partially\n    reproduced. Raw SNR means run from about 14 to 27 dB and improvements from 15% to over 200% across readings, so the\n    result is driven by the SNR estimate, which the paper does not describe. With mln denoising the raw TA mean is 14.1\n    dB (paper 14.5) but the denoised mean is 39.6 dB (paper 19.5). Denoised SNR ranges 6.8 to 38.9 dB under the first\n    reading (paper 4.3 to 39.1).\n  deviations:\n  - As for snr-denoising-improves; every reading of the claims file was run, with the DT noise estimate as an added\n    variant.\n- claim: table2-per-subject-snr\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:table2-per-subject-snr\n  assumed: true\n  notes: Under every SNR reading and three matchings of records to subjects (by number with S28 left out, by number\n    S1 to S30 with S28 as S13, and the assignment that best matches raw TA and GL SNR), at most 1 of 30 subjects has\n    all four values within 10% of Table 2, far below the 15 needed for partially reproduced. The paper's subjects 13\n    and 28 have different SNRs (TA raw 17.2 and 5.4 dB), while the dataset's S13 and S28 are one recording, so at\n    least one subject's recording differs from the one the paper analysed.\n  deviations:\n  - As for snr-denoising-improves. The reference values are the paper's Table 2, typed into the notebook.\n- claim: stride-count\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:stride-count\n  measured:\n  - 13917\n  - 246\n  assumed: true\n  notes: Heel strike to heel strike cycles in the 30 distinct recordings number 6946 (left) and 6971 (right), 13,917\n    for both legs, below the tolerance range (14,683 to 17,947); 12,854 are kept by the outlier rule. Per leg the count\n    is less than half the paper's. The fewest CWT co-contractions in any subject on one leg are 246 (reading (b), right\n    leg; 254 under reading (a)), above 90, so that part holds. The 30 recordings total 129.2 min; at the median stride\n    of 1.069 s, 5 min per subject would give about 16,838 strides.\n  deviations:\n  - The paper does not say whether strides of one leg or both are counted, nor how strides are selected; heel strike is\n    the start of a stance after swing in the footswitch phases, phases under 20 ms are merged (a standard choice), and\n    the outlier rule (order H, F, P, S; 0.6 to 2.0 s; within 3 MAD of the median) follows the paper's ref. 35 in spirit\n    with thresholds assumed.\n  - The footswitch code is read from the data (level = 7 - 4 heel - 2 fifth metatarsal - 1 first metatarsal); the\n    paper gives only the four phases.\n- claim: same-number-of-intervals\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:same-number-of-intervals\n  measured:\n  - 40288\n  - 103361\n  assumed: true\n  notes: Over all kept strides of both legs CWT reading (a) finds 40,288 intervals and DT 103,361 (61.0% fewer by\n    CWT; right leg 19,690 against 51,240). Over the claims file's readings the smallest difference is 60.5%, and over\n    every variant shown 41.5% (CWT with mln denoising against DT with the noise estimated on the band-passed signal).\n    The 1% rule without the 30 ms merging gives 543,830 runs. The DT activations cover most of each stride (mean share\n    of samples about 0.75 to 0.84 by muscle), so DT overlaps break into many short pieces.\n  deviations:\n  - The 1% coscalogram rule applied literally splits each burst into about 42 runs per stride, because the\n    coefficients of the real db4 wavelet oscillate. Runs and gaps under 30 ms are merged and dropped, the minimum\n    activation the claims file gives for the DT; this is an assumption, and the literal rule is shown as a variant.\n  - Bonato's DT settings are not in the paper. Assumed - the test of two successive samples, first threshold at a\n    per-test false alarm of 0.05, a window of 15 tests, r0 the smallest giving a false alarm below 0.05, activations\n    under 30 ms dropped, and the noise SD from the quietest 10% of 50 ms windows of the denoised signal; the noise SD\n    from the band-passed signal and the mln denoising are shown as variants.\n  - CWT scales cover 20 to 450 Hz in 32 log-spaced steps (pseudo-frequency as MATLAB scal2frq), a standard choice from\n    the claims file; the db4 wavelet is the cascade at 6 levels, reading \"factorization in 6 levels\" (Methods 2.1).\n- claim: fig8-cwt-dt-population\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:fig8-cwt-dt-population\n  assumed: true\n  notes: On subject means of the right leg (first reading) the CWT early-stance co-contraction starts at 16.0 ms and\n    ends at 369 ms after heel strike, the DT one at 1.7 and 109 ms (Mann-Whitney p = 5.6e-05 for the onset and 1.8e-10\n    for the offset). In all 24 combinations shown the offset differs (p below 1e-07); the onset is not significant in\n    5 of them. Pooled strides give smaller p still.\n  deviations:\n  - As for same-number-of-intervals. Early stance is the first co-contraction with onset in H or F, as the criterion\n    reads it.\n- claim: fig8-cwt-dt-each-subject\n  outcome: not_reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:fig8-cwt-dt-each-subject\n  assumed: true\n  notes: First reading (CWT (a) against DT, right leg) 50 of 60 per-subject tests significant, 46 after Bonferroni; over\n    the readings and variants shown 48 to 59 of 60 (43 to 56 after Bonferroni).\n  deviations:\n  - As for fig8-cwt-dt-population.\n- claim: fig7-early-stance-late-swing\n  outcome: reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:fig7-early-stance-late-swing\n  assumed: true\n  notes: Under reading (a), right leg, co-contraction overlaps early stance (H) in 29 of 30 subjects at a rate above 0.1\n    (S5 right leg has no H phase) and late swing in all 30; mean occurrence rates are 0.845 (H), 0.9824 (F), 0.9957\n    (P), 0.9847 (early swing) and 0.9992 (late swing), late swing highest. The same holds under readings (b) and (c)\n    and on the left leg. The rates are near 1 in every phase after heel contact, so the ranking rests on differences\n    under 0.005; CWT co-contraction covers most of each stride under the 1% rule. With mln denoising late swing (0.861)\n    is below push off (0.883), which would make the claim partially reproduced.\n  deviations:\n  - The phase split and occurrence measure are the criterion's; the CWT settings are as for same-number-of-intervals.\n- claim: fig9-max-frequency-swing-higher\n  outcome: reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:fig9-max-frequency-swing-higher\n  assumed: true\n  notes: Both the mean and the largest swing bar exceed stance in 9 of the 48 combinations shown (threshold reading,\n    leg, grouping, frequency reading, and a variant keeping only groups present in at least 10% of strides), for\n    example CWT (a), right leg, five-phase grouping, frequency reading (b) (means 436.4 against 427.0 Hz, largest 450.0\n    against 449.4 Hz). The first reading gives only the mean (350.6 against 350.0 Hz; largest bars both 450.0 Hz), 31\n    of 48 give one of the two, and 8 give neither. Many bars sit at 450 Hz, the top of the analysed band, so the\n    comparison of peaks is limited by the band. Bars range 165 to 450 Hz across subjects under the first reading, and\n    the median SD over strides within a subject is 78.3 Hz.\n  deviations:\n  - Grouping reading (b) of the claims file, clustering onsets in percent of the gait cycle, is run as grouping by the\n    five phases of fig7 by onset; grouping (a) is stance or swing and order within the phase.\n  - CWT settings as for same-number-of-intervals.\n- claim: fig10-min-frequency-variable-in-stance\n  outcome: reproduced\n  notebook: reproduce_nardo_2022.ipynb\n  output: claim:fig10-min-frequency-variable-in-stance\n  assumed: true\n  notes: The SD across stance bars exceeds that across swing bars in 1 of the 48 combinations (CWT (a), left leg, order\n    grouping, frequency reading (a), all groups - 1.935 against 1.920 Hz), which the criterion's rule (under one\n    reading) makes reproduced. In the other 47 the swing bars vary more (first reading 2.653 against 4.735 Hz). Mean\n    minimum frequencies are 20.0 to 23.5 Hz in every reading, near the 20 Hz bottom of the analysed band, and with\n    frequency reading (b) nearly every minimum is 20 Hz. The evidence for the claim is weak.\n  deviations:\n  - As for fig9-max-frequency-swing-higher.\nfindings:\n- kind: other\n  about: data\n  severity: critical\n  statement: Records S13 and S28 are one recording deposited twice. Their signal files have the same SHA-256\n    (5f94940d...), their headers are equal apart from the record name, and their rows in Subject_info.csv give the\n    same sex, age, height and weight. The dataset holds 30 distinct recordings, not the 31 subjects it describes, and\n    one subject's own recording is not in it. In the paper's Table 2 subjects 13 and 28 have different SNRs.\n  versions:\n  - 1.0.0\n  - 1.0.1\n  notebook: reproduce_nardo_2022.ipynb\n  output: finding-duplicate-s13-s28\n- kind: metadata_error\n  severity: critical\n  statement: In S21 the left-leg channel labels are shifted by one channel, in both versions. The channel labelled\n    \"semg LT TIB.A\" holds a goniometer signal, \"baso RT FOOT\" holds sEMG and \"gonio RT HIP\" holds the right footswitch,\n    so the channels labelled LT LAT.G, REC.F, HAM and LAT.V hold the left TA, GL, RF and HAM. Read by its labels, the\n    left TA of S21 is a goniometer and the left GL is the TA.\n  versions:\n  - 1.0.0\n  - 1.0.1\n  notebook: reproduce_nardo_2022.ipynb\n  output: finding-s21-labels\n- kind: metadata_error\n  severity: critical\n  statement: In version 1.0.0 the header of S1 lists the channels in the wrong order. It labels channel 1 \"semg LT\n    TIB.A\" where the signal file holds a goniometer, and channels 6 and 7 the right footswitch and hip goniometer where\n    they hold sEMG and the footswitch; the initial values in the header confirm the order. Version 1.0.1 corrected the\n    header (now S01.hea), and its labels agree with the values.\n  versions:\n  - 1.0.0\n  fixed_in: 1.0.1\n  notebook: reproduce_nardo_2022.ipynb\n  output: finding-s1-header-1.0.0\n- kind: format_error\n  severity: minor\n  statement: In version 1.0.1 RECORDS lists S1, but the record is S01 (S01.hea and S01.dat), so tools that read the\n    records listed in RECORDS do not find it.\n  versions:\n  - 1.0.1\n  notebook: reproduce_nardo_2022.ipynb\n  output: finding-records-s01\n- kind: metadata_error\n  severity: minor\n  statement: Version 1.0.1 labels every channel of S01 and S21 in mV, footswitches and goniometers included, where\n    1.0.0 gave V, deg and uV; with the same gains the sEMG values span about plus or minus 1000 units, microvolts. In\n    every record the footswitch channels are labelled V (or mV) while their values are an eight-level code in the\n    thousands.\n  versions:\n  - 1.0.1\n  notebook: reproduce_nardo_2022.ipynb\n  output: finding-units\n- kind: other\n  about: data\n  severity: major\n  statement: The recordings are shorter than described and hold fewer strides than the paper reports. They last 2.0 to\n    5.3 min (median 4.26; S18 2.35 and S22 2.02 min), where the project describes around 5 min of walking per subject,\n    and the 30 distinct recordings hold 13,917 heel-strike-to-heel-strike cycles over both legs, where the paper\n    reports 16,315 strides for its 30 subjects. Whether part of the walking was not deposited cannot be told from the\n    files.\n  notebook: reproduce_nardo_2022.ipynb\n  output: finding-stride-count\n- kind: methods_unavailable\n  statement: The detectors' settings are not given, and they decide the comparison of CWT with DT. For the authors - (1)\n    the 1% coscalogram rule, applied as written to a real db4 CWT, splits each burst into about 42 runs per stride;\n    was a minimum duration or gap used, and was the threshold applied to the absolute coscalogram, summed over scales,\n    or point by point? (2) Which CWT scales were used? (3) Which settings of Bonato's double-threshold detector (window\n    m, r0, first threshold, minimum activation and gap) and which noise estimate, on the denoised or the raw signal?\n    Here runs and gaps under 30 ms were merged and dropped and the DT settings assumed; under them CWT finds 61% fewer\n    co-contractions than DT, and the early-stance offsets differ by about 260 ms.\n- kind: methods_unavailable\n  statement: How the SNR of Table 2 was estimated is not given. For the authors - how were the signal and noise SDs of\n    Equation 3 separated (activation intervals, rest periods, or another way), on which leg, and what wavelet, depth\n    and threshold rescaling did the \"CWT denoising\" use? Three estimates and two denoising rescalings were run here;\n    raw SNR means range from about 14 to 27 dB and improvements from 15% to over 200% between them, and none gives\n    Table 2.\n- kind: methods_unavailable\n  statement: The simulation's settings are not given. For the authors - how many signal pairs per SNR, which ranges of\n    sigma and alpha, how the two activities were placed to overlap, which band-pass filter, and how detections were\n    matched to the ground truth? Under the settings assumed here precision is about 79% and the time-delay SDs are 2 to\n    4 times those of Table 1.\n- kind: methods_unavailable\n  statement: Which data and grouping the walking results use is not given. For the authors - which leg or legs, which\n    of the dataset's 31 records are the paper's 30 subjects (S13 and S28 are the same recording), how strides were\n    selected (the deposited recordings hold 13,917 cycles against 16,315), and how co-contractions were grouped across\n    strides into the bars of Figures 7, 9 and 10?\n"
}
```

```
File created successfully at: attempts/nardo-2022-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="build_nb.py"; s=open(p).read()
a='''print("smallest over every variant:", cmp_["difference %"].abs().min().round(1), "%")'''
assert a in s
s=s.replace(a,a+'''
print("runs per kept stride without the 30 ms rule:", round(counts.loc["cwt_a_nomerge", "both"] / st.ok.sum(), 1),
      "; with it:", round(counts.loc["cwt_a", "both"] / st.ok.sum(), 2), "(CWT a),", round(counts.loc["dt", "both"] / st.ok.sum(), 2), "(DT)")
print("share of samples inside DT activations (DT on the sln-denoised signal, its own noise SD), by muscle:")
print(snr_df[(snr_df.denoise == "sln") & (snr_df["mask"] == "denoised")].groupby("muscle").active_frac.describe().round(3).to_string())''')
open(p,"w").write(s)
EOF
cd  && sed -i 's/precision is about 79% and the time-delay SDs are 2 to\n    4 times/X/' attempts/nardo-2022-01.yaml && python - <<'EOF'
p="attempts/nardo-2022-01.yaml"; s=open(p).read()
a="Under the settings assumed here precision is about 79% and the time-delay SDs are 2 to\n    4 times those of Table 1."
assert a in s
s=s.replace(a,"Under the settings assumed here precision is about 79% and the time-delay SDs are 3 to\n    10 times those of Table 1.")
open(p,"w").write(s)
import yaml; d=yaml.safe_load(open(p)); print(len(d["outcomes"]), len(d["findings"]))
EOF
cd $TMPDIR && . dev/bin/activate && python build_nb.py && cd  && date -u && time python tools/entry.py all entries/nardo-2022 2>&1 | tail -15
```

```
16 10
written 75 cells
Mon Dec 21 05:53:09 UTC 2026
Installed kernelspec registry-nardo-2022 in executed/nardo-2022/.venv/share/jupyter/kernels/registry-nardo-2022
0 error(s)
pass  reproduce_nardo_2022.ipynb  (127 s)

real	2m16.828s
user	1m47.332s
sys	0m4.707s
```

**Agent**

The clean run passes (127 s). Checking the executed copy against the numbers in the conclusions and the record.

**Agent calls Bash**

```bash
ls executed/nardo-2022/ && python - <<'EOF'
import nbformat, re
nb=nbformat.read("executed/nardo-2022/reproduce_nardo_2022.ipynb",4)
want=["claim:sim-detection-accuracy","claim:sim-ae-5db-higher","claim:sim-td-within-5ms","claim:table1-td-values","claim:same-number-of-intervals","claim:stride-count","claim:fig8-cwt-dt-population","claim:fig8-cwt-dt-each-subject"]
for c in nb.cells:
    if c.cell_type!="code": continue
    tags=c.metadata.get("tags",[])
    out="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
    if any(t in tags for t in want):
        print("===",tags); print(out[-2200:])
    if "claim:table2-snr-summary" in tags: print(out[-700:])
    if "claim:table2-per-subject-snr" in tags: print(out[-1800:-1300])
EOF
```

```
reproduce_nardo_2022.ipynb
result.json
=== ['claim:sim-detection-accuracy']
                                 
5      100        93         164        95      93.0         57.9
10     100        98         134        99      98.0         73.9
15     100       100         100       100     100.0        100.0
20     100       100         100       100     100.0        100.0
reading b, claim's seed, per SNR:
     pairs  detected  detections  true_pos  recall %  precision %
snr                                                              
5      100        96         191        98      96.0         51.3
10     100       100         140       100     100.0         71.4
15     100       100         102       100     100.0         98.0
20     100       100         100       100     100.0        100.0
reading c, claim's seed, per SNR:
     pairs  detected  detections  true_pos  recall %  precision %
snr                                                              
5      100        98         160       101      98.0         63.1
10     100       100         133       100     100.0         75.2
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p="conclusions.yaml"; s=open(p).read()
a="At most one of the four means\n  and two improvements, and at most four of the 14 listed values, are within tolerance under any of the 36\n  readings."
assert a in s
s=s.replace(a,"At most two of the four means\n  and two improvements, and at most five of the 14 listed values, are within tolerance under any of the 36\n  readings.")
open(p,"w").write(s)
p="attempts/nardo-2022-01.yaml"; s=open(p).read()
a="at most one of these six, and\n    at most four of the 14 listed values, are within tolerance in any reading"
assert a in s
s=s.replace(a,"at most two of these six, and\n    at most five of the 14 listed values, are within tolerance in any reading (mln denoising, SNR (b), right leg)")
open(p,"w").write(s)
EOF
grep -n "at most" $TMPDIR/conclusions.yaml | head; cd $TMPDIR && . dev/bin/activate && python build_nb.py && cd  && python tools/entry.py all entries/nardo-2022 2>&1 | tail -3 && python tools/entry.py handover entries/nardo-2022 2>&1 | tail -3; date -u
```

```
31:  against 2.5 to 14.6 ms in Table 1. Under every reading and seed at most 6 of the 8 means are within tolerance.
40:  and two improvements, and at most five of the 14 listed values, are within tolerance under any of the 36
44:  subjects, at most 1 of the 30 subjects has all four SNR values within 10% of Table 2. The per-record values follow
written 75 cells
Installed kernelspec registry-nardo-2022 in executed/nardo-2022/.venv/share/jupyter/kernels/registry-nardo-2022
0 error(s)
pass  reproduce_nardo_2022.ipynb  (125 s)
wrote executed/nardo-2022/handover
Mon Dec 21 05:58:10 UTC 2026
```

**Agent calls Bash**

```bash
git status --short; grep -nE "[^ ]: [^ ]" attempts/nardo-2022-01.yaml | grep -vE "^[0-9]+:\s*(- )?[a-z_]+: " | head; grep -c "—" attempts/nardo-2022-01.yaml entries/nardo-2022/README.md $TMPDIR/conclusions.yaml entries/nardo-2022/cocontraction.py; grep -il "rather" attempts/nardo-2022-01.yaml entries/nardo-2022/* ; ls executed/nardo-2022/handover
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
?? attempts/nardo-2022-01.yaml
?? entries/nardo-2022/
?? scripts
attempts/nardo-2022-01.yaml:0
entries/nardo-2022/README.md:0
/tmp/claude-1001/conclusions.yaml:0
entries/nardo-2022/cocontraction.py:0
grep: entries/nardo-2022/__pycache__: Is a directory
cocontraction.py
nardo-2022.yaml
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
rm -rf entries/nardo-2022/__pycache__; grep -c "—" entries/nardo-2022/reproduce_nardo_2022.ipynb; grep -ci "rather" entries/nardo-2022/reproduce_nardo_2022.ipynb; ls entries/nardo-2022; python tools/entry.py check entries/nardo-2022 | tail -1; git status --short entries attempts
```

```
0
0
README.md
cocontraction.py
entry.yaml
reproduce_nardo_2022.ipynb
requirements.in
requirements.lock.txt
0 error(s)
?? attempts/nardo-2022-01.yaml
?? entries/nardo-2022/
```

**Agent**

I've written, locked, run and handed over the attempt: the entry is `entries/nardo-2022/`, the record is `attempts/nardo-2022-01.yaml`, and the handover is in `executed/nardo-2022/handover/`. `entry.py all` passes with 0 errors and the notebook ran clean in 125 s. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| sim-detection-accuracy | not reproduced: recall 97.8%, precision 79.1% |
| sim-ae-5db-higher | reproduced (6 of 6 comparisons), seed-sensitive (4 to 6 across seeds) |
| sim-ae-decreases-with-snr | reproduced, seed-sensitive |
| sim-ae-stable-above-5db | not reproduced (Kruskal-Wallis p = 3e-05 onset, 2e-04 offset) |
| sim-td-within-5ms | partially reproduced (12 of 16), seed-sensitive |
| table1-td-values | not reproduced (5 of 8 means in range, no SD within 10%) |
| snr-denoising-improves | reproduced under all 36 readings |
| table2-snr-summary | not reproduced (best reading: 5 of 14 values) |
| table2-per-subject-snr | not reproduced (at most 1 of 30 subjects) |
| stride-count | not reproduced (13,917 against 16,315) |
| same-number-of-intervals | not reproduced (CWT finds 61% fewer than DT) |
| fig8-cwt-dt-population | not reproduced |
| fig8-cwt-dt-each-subject | not reproduced (50 of 60 tests significant) |
| fig7-early-stance-late-swing | reproduced, but occurrence rates are near 1 in every phase |
| fig9-max-frequency-swing-higher | reproduced in 9 of 48 readings; values sit at the 450 Hz top of the band |
| fig10-min-frequency-variable-in-stance | reproduced in 1 of 48 readings, by 0.015 Hz; weak |

Every outcome is marked as resting on an assumption, because the paper links no code and leaves the detector, SNR and simulation settings open. The simulation claims were tested on signals generated in the notebook as Methods 2.2 describes.

**2. Dataset, assumptions, questions**

What the data show:
- **Duplicate recording (critical):** S13 and S28 have byte-identical signal files and identical subject rows, so the dataset holds 30 distinct recordings, not 31. The paper's Table 2 gives different SNRs for subjects 13 and 28.
- **S21 labels (critical, both versions):** the left-leg labels are shifted by one channel. The channel labelled "LT TIB.A" holds a goniometer.
- **S1 header in 1.0.0 (critical, fixed in 1.0.1):** the channel order was wrong.
- **RECORDS (minor):** it lists S1, but 1.0.1 renamed the record S01.
- **Units (minor):** 1.0.1 labels every channel of S01 and S21 as mV; the sEMG values are microvolts.
- **Fewer strides (major):** recordings last 2.0 to 5.3 min, where the description says about 5. They hold 13,917 strides, against the paper's 16,315.

Checks that passed:
- The 1.0.0 and 1.0.1 signal files are identical.
- Every record is sampled at 2000 Hz.
- The footswitch signal is an eight-level code that reduces to the four gait phases.
- Each footswitch shares a clock with its leg's TA and GL in all 60 legs.

Main assumptions:
- Runs and gaps of the 1% coscalogram rule under 30 ms are merged and dropped. Applied as written, the rule splits each burst into about 42 runs per stride.
- I chose the double-threshold (DT) detector settings myself; the paper gives none.
- I set the simulation values the paper doesn't give, using 100 pairs per SNR.
- S28 is left out of every count and test.

Four questions for the paper's authors are recorded as findings: the detector settings, how SNR was estimated, the simulation settings, and which subjects, legs, strides and groupings were used. I asked a reader no questions.

**3. Where the protocol was unclear**
1. The protocol says to pin the version the paper cites (1.0.0); the prompt pinned 1.0.1. I followed the prompt and showed the signal files are the same in both.
2. `data: elsewhere` and `inputs` don't fit a simulation the author generates. I listed it as an input with the paper's DOI as its source.
3. One simulation serves five claims, while the protocol gives each claim its own seed. I used the seed of the claim the others depend on and reported the five-seed ranges for each.
4. The "reproduced under one reading" rule, spread across 48 reading combinations, lets fig9 and fig10 pass on edge cases. I applied it as written and said so in the notes.
5. No finding kind fits "counts differ from the paper's". I used `other` with `about: data`.
6. The per-subject claim needs the paper's 120-number Table 2 as reference values. That sits uneasily with the rule against embedded numbers; I typed it into the notebook and labelled it.
7. For the duplicate, it was unclear whether "nothing in the files shows it" applies when the checksum list reveals it. I rated it critical for the verifier to review.

**4. Runtime and failures**
The run took about 40 minutes, 05:22 to about 06:00 UTC, and the notebook runs in about 2 minutes. Nothing failed. One documented reading of the denoising (thresholding CWT coefficients and inverting) was not run, because PyWavelets has no inverse for a db4 CWT.

## End of run

68 turns, 30 minutes, $6.82 at API prices, result: success.
