# braunwarth-2026 · author-revise-1 · run 50716615431

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/braunwarth-2026/verifier-1-report.md; ls entries/braunwarth-2026 entries/braunwarth-2026/*; ls questions | head
```

```
Mon Dec 21 03:03:14 UTC 2026
**A. Outcomes**

The claims file has 21 claims. 10 are tested in the notebook and 11 (all EEG) are blocked.

| Claim | Outcome | Reason |
|---|---|---|
| sample | partially_reproduced | The counts of 26 and 23 hold only because cell 19 chose the exclusions to match Table 1, so the match is circular. Ages are within tolerance on either sample (cell 32: 22.58 and 71.57; available 22.56 and 71.24). The older group's sex count is 14 male / 9 female, against Table 1's 9/14. Cell 21 shows that no two exclusions can give 14 women, and the questionnaire agrees with E-Prime. |
| cognitive-tests | reproduced | Reconstructed sample: DSST t(47) = −6.76 and MWT-B t(46) = 8.39, means 41.48/60.69 and 27.59/20.04 (cell 34). The reconstructed match is partly circular (problem 2). The available sample also passes: t = −7.17 and 8.95, both within tolerance. |
| acc-learning-block | reproduced | Learning Block F(3,141) = 180.5 (type III) or 183.3 (type II) under O5 (a), inside 152.4–186.3, p < 0.001. Accuracy rises 0.691 → 0.846 (cell 36). The available sample is outside tolerance (F = 192). |
| acc-feedback-condition | reproduced | F(1,47) = 78.3 (III) or 73.7 (II), inside 67.8–82.9. Strong 0.849 > weak 0.735 (cell 38). |
| acc-age-interactions | partially_reproduced | All three effects are significant with younger higher. Age F = 18.36 and Age × Condition F = 21.00 are within tolerance. The three-way F is 4.20 (p = 0.007), outside 4.63–5.65, and no reading brings all three into tolerance (cell 40). |
| acc-blocks-within-groups | reproduced | Reconstructed sample, O5 (a), uncorrected: 8/8 increases significant and 4/4 LB3–LB4 not significant (cell 42). The criterion does not judge t tolerance; only 4/8 t are within it (problem 7). |
| acc-age-by-block | partially_reproduced | Reconstructed sample, O5 (a), uncorrected: the five stated differences are significant. Strong LB2 has p = 0.044, which breaks the "only LB1" part (7/8). The other readings are no bet
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,400p'
```

```
1:# Protocol for an attempt
2:
3:Version: `pilot-20`. Record this version in the attempt's provenance.
4:
5:This is what agents, or people, do to attempt a target and deposit the
6:result. A target is a dataset in a public archive and a paper it names. How
7:each archive's datasets are named, versioned and read is in
8:[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10:
11:An attempt has three roles, each a separate run with a separate context:
12:
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
16:- The **author** tests the claims on the dataset. It reads the paper to
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
19:  lacks it takes from the paper, citing the passage, and it asks a reader
20:  only when it believes the file misreads the paper.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '400,900p' docs/protocol.md
```

```
An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep braun; cat attempts/braunwarth-2026-01.yaml; cat entries/braunwarth-2026/entry.yaml; ls questions | grep braun; ls executed/ 2>/dev/null | grep braun; ls executed/braunwarth-2026 2>/dev/null
```

```
braunwarth-2026-01.yaml
schema_version: 3
id: braunwarth-2026-01
datasets:
- archive: osf
  id: qm37x
  version: '2026-11-06T15:26:42.128973'
  doi: 10.17605/osf.io/qm37x
  relation: primary
paper: doi:10.3389/fnagi.2026.1756618
date: '2026-12-21'
entry: braunwarth-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims | grep braun; python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/braunwarth-2026.yaml'))
print(c.keys() if isinstance(c,dict) else type(c))
for cl in c['claims']:
    if cl['id'] in ('sample','acc-age-by-block','rt-learning-block','acc-age-interactions','acc-blocks-within-groups'):
        print(yaml.safe_dump(cl, sort_keys=False, width=100))
EOF
```

```
braunwarth-2026.yaml
dict_keys(['schema_version', 'dataset', 'paper', 'claims', 'checks'])
id: sample
statement: The final sample is 26 younger adults (mean age 22.6, SD 2.7; 13 male, 13 female) and 23 older
  adults (mean age 71.6, SD 3.6; 9 male, 14 female).
source: Table 1; Abstract; Methods, Participants, paragraph 1
inferred: The ages and sex counts are only in Table 1 (the abstract gives the older mean as 71.9, SD 3.60);
  the group sizes are in the abstract and the df of every test.
expected:
- quantity: younger adults
  value: 26
  tolerance: 0
- quantity: older adults
  value: 23
  tolerance: 0
- quantity: younger mean age
  value: 22.6
  tolerance: 2.26
  unit: years
- quantity: older mean age
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "verifications:" attempts/*.yaml | head -5; grep -n "verifications" -A40 tools/*.py | grep -n "agrees\|response\|round\|reviewed\|findings\|outcome" | head -40
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
2:tools/build_site.py-46-verification decides, and it counts only if it agrees with every outcome.
43:tools/build_site.py:193:        said = [x for v in record.get("verifications") or [] for x in v.get("findings") or [] if x["finding"] == n]
44:tools/build_site.py-194-        agreed, note = (said[-1]["agrees"], said[-1].get("reason")) if said else (False, None)
46:tools/build_site.py-196-    review = next((x for x in (record.get("findings_review") or {}).get("findings") or [] if x["finding"] == n), {})
73:tools/build_site.py-223-    claims = {o["claim"] for o in attempt["outcomes"]}
74:tools/build_site.py-224-    agreed = {r["claim"] for r in latest.get("results", []) if r.get("agrees")}
102:tools/build_site.py-252-    text = f"{n / 1e6:.1f}M" if n >= 1e6 else f"{round(n / 1e3)}k" if n >= 1e4 else f"{n:,}"
115:tools/build_site.py:387:        disagreed = {r["claim"] for v in verifications for r in v["results"] if not r.get("agrees")}
144:tools/build_site.py-416-            "outcomes": [{
152:tools/build_site.py-424-                "outcome": o["outcome"],
159:tools/build_site.py-451-                "reviewed": squash(v.get("reviewed")),
160:tools/build_site.py-452-                "agreed": sum(1 for r in v["results"] if r.get("agrees")),
162:tools/build_site.py-454-                "disagreements": [{"claim": r["claim"], "outcome": r.get("outcome"),
164:tools/build_site.py-456-                                  for r in v["results"] if not r.get("agrees")],
169:tools/build_site.py-461-    # Findings about the data belong to a dataset: `findings` is from here on those about this row's dataset (a record
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/*.yaml | xargs ls -t | head -3; python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/allen-2026-01.yaml'))
v=a['verifications'][0]
print(yaml.safe_dump({k:(v[k] if k!='results' else v[k][:2]) for k in v}, sort_keys=False, width=100))
EOF
```

```
attempts/braunwarth-2026-01.yaml
attempts/zynudheen-2026-01.yaml
attempts/zhuang-2025-01.yaml
date: '2026-11-25'
kind: agent
by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
  and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
  claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had
  no attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
results:
- claim: fig1b-metabolic-rate
  agrees: true
  outcome: reproduced
  reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey
    control vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the
    paper's ANOVA has df 26 (29 squid), so F differs (3.80 vs 4.47).
  response: No change.
- claim: fig1c-ammonia-excretion
  agrees: true
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; wc -l braunwarth.py; python - <<'EOF'
import json
nb=json.load(open('reproduce_braunwarth_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(f"=== {i} {c['cell_type']} tags={c.get('metadata',{}).get('tags')} len={len(s)}")
    print(s[:600])
EOF
```

```
340 braunwarth.py
=== 0 markdown tags=None len=2686
# Reproducing Braunwarth & Ferdinand (2026) from OSF qm37x

Paper. Braunwarth JI, Ferdinand NK (2026). Age differences in socio-emotional feedback
processing during learning: an ERP study. *Frontiers in Aging Neuroscience*.
[doi:10.3389/fnagi.2026.1756618](https://doi.org/10.3389/fnagi.2026.1756618). The claims file
(`claims/braunwarth-2026.yaml`) was written from the version of record (Europe PMC, PMC13082964);
the paper has no supplement and links no analysis code.

Dataset. [OSF:qm37x](https://osf.io/qm37x/), "Learning through socio-emotional feedback and age
differences: An ERP study", DOI
=== 1 code tags=None len=660
import resource
import time
import warnings

import numpy as np
import pandas as pd

[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cat braunwarth.py
```

```
"""Loading and measures for Braunwarth & Ferdinand (2026) on OSF:qm37x.

Every file is streamed from OSF Storage at the version pinned in FILES (the version and
SHA-256 given by the registry's target list, targets/osf.json), read into memory with fsspec
and checked against its SHA-256. Nothing is written to disk.

Where parameters come from:
- RT_MIN_MS = 100: "For all behavioral analyses, trials with reaction times < 100 ms were
  excluded" (paper, Methods, Data analysis, paragraph 1).
- Reaction times use correct trials only (same paragraph; Figure 2 legend).
- Learning blocks are the column `blockviertel[Block]` (1 to 4), 180 trials each (Methods, Task
  and stimuli: "720 trials, which were divided into four learning blocks").
- Feedback condition: `condition` "emotional" is strong emotional feedback and "neutral_scr" is
  weak (morphed) emotional feedback. This mapping is an assumption from the names (the weak faces
  are morphs with neutral faces, Methods, Task and stimuli); the dataset does not document it.
  The accuracy difference (strong above weak, in the paper and here) is consistent with it.
- TABLE1 holds the paper's Table 1 values, used only to reconstruct which participants form the
  final sample (the dataset does not list the exclusions). See reconstruct_sample.
- mixed_anova: split-plot ANOVA computed per within-subject effect from orthonormal contrasts
  (the univariate approach, as in R's afex and ez). Type III (sum-to-zero, unweighted group
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('reproduce_braunwarth_2026.ipynb'))
for i in (0,15,16,19,20,50,51,56,57,61,62):
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== 0
# Reproducing Braunwarth & Ferdinand (2026) from OSF qm37x

Paper. Braunwarth JI, Ferdinand NK (2026). Age differences in socio-emotional feedback
processing during learning: an ERP study. *Frontiers in Aging Neuroscience*.
[doi:10.3389/fnagi.2026.1756618](https://doi.org/10.3389/fnagi.2026.1756618). The claims file
(`claims/braunwarth-2026.yaml`) was written from the version of record (Europe PMC, PMC13082964);
the paper has no supplement and links no analysis code.

Dataset. [OSF:qm37x](https://osf.io/qm37x/), "Learning through socio-emotional feedback and age
differences: An ERP study", DOI 10.17605/OSF.IO/QM37X, the project named in the paper's Data
availability statement. OSF does not version a project as a whole; each file is pinned at its own
version. The project's `published_version` in the registry's target list is
2026-11-06T15:26:42.128973 (its last modification). Every file of the project is at version 1, the
only version each has, and the live listing (below) gives the same 58 files, versions and SHA-256 as
the target list, so the version read is the only one published. The paper cites no file version.
Files read here, each streamed at version 1 and checked against its SHA-256:

| File | Version | SHA-256 |
|---|---|---|
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../../executed/braunwarth-2026 && ls; python - <<'EOF'
import json
nb=json.load(open('reproduce_braunwarth_2026.ipynb'))
for i in (15,19,21,24):
    c=nb['cells'][i]
    print("===",i)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else o.get('data',{}).get('text/plain',''))
EOF
```

```
reproduce_braunwarth_2026.ipynb
result.json
=== 15
First bytes of 301.eeg: 94fd7a04cf04e10207ff92073300cb05

Layouts ranked by smoothness (lower is smoother):
dtype  channels  roughness
  <f4        32     0.0000
  <f4        64     0.0000
  <i2        64     0.1502
  <f4        71     0.4696
  <f4        57     0.4698
  <f4        39     0.4700

As int16 x 64 channels: file length 41.71066666666666 min at the paper's 500 Hz; per-channel SD of the first 32768 samples (raw units), min/median/max: [ 90.2 240.4 896. ]
E-Prime: 301's learning trials span 36.3 min from first to last object onset
Header (.vhdr) or marker (.vmrk) files in the project: 0

=== 19
Younger, best five of 27
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; python - <<'EOF'
import json
nb=json.load(open('reproduce_braunwarth_2026.ipynb'))
for i in (1,30,47,59):
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
nb=json.load(open('../../executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i in (50,56,59):
    print("=== out",i)
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text','')))
EOF
```

```
=== 1
import resource
import time
import warnings

import numpy as np
import pandas as pd

import braunwarth as bw

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)

started = time.time()
raw = bw.load_raw_behaviour()
trials = bw.main_trials(raw)
info = bw.load_participants(raw)
demo = pd.read_excel(__import__("io").BytesIO(bw.read_bytes("demographics")))
[... 164 more lines not kept]
```

**Agent**

Let me prototype the new analyses in a scratch script first (robustness over near-tie samples, first-language crosstab).

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; mkdir -p $TMPDIR/s; cat > $TMPDIR/s/load.py <<'EOF'
import sys, io, pickle, time
sys.path.insert(0, 'entries/braunwarth-2026')
import pandas as pd, braunwarth as bw
t0=time.time()
raw = bw.load_raw_behaviour()
demo = pd.read_excel(io.BytesIO(bw.read_bytes("demographics")))
pickle.dump((raw, demo), open(sys.argv[1], 'wb'))
print(time.time()-t0)
EOF
python $TMPDIR/s/load.py $TMPDIR/s/data.pkl
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/s/load.py", line 3, in <module>
    import pandas as pd, braunwarth as bw
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* executed 2>/dev/null | head; grep -n "venv\|def cmd_run\|python -m" tools/entry.py | head -30
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 630,680p tools/entry.py; ls -a executed/braunwarth-2026
```

```
return None


def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; $P -c "import pandas; print(pandas.__version__)" && $P $TMPDIR/s/load.py $TMPDIR/s/data.pkl
```

```
3.1.2
8.769201755523682
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x1.py <<'EOF'
import sys, pickle
sys.path.insert(0, 'entries/braunwarth-2026')
import pandas as pd, braunwarth as bw
raw, demo = pickle.load(open(sys.argv[1],'rb'))
print(list(demo.columns))
for c in demo.columns:
    v=demo[c]
    if v.dtype==object:
        print(c, v.dropna().unique()[:15])
EOF
$P $TMPDIR/s/x1.py $TMPDIR/s/data.pkl
```

```
['CASE', 'CO01_01', 'ERQ1_CR', 'ERQ2_ES', 'ERQ3_CR', 'ERQ4_ES', 'ERQ5_CR', 'ERQ6_ES', 'ERQ7_CR', 'ERQ8_CR', 'ERQ9_ES', 'ERQ10_CR', 'IRI1_e', 'IRI2_f', 'IRI3_d', 'IRI4_p', 'IRI5_e', 'IRI6_d', 'IRI7_f', 'IRI8_d', 'IRI9_e', 'IRI10_p', 'IRI11_e', 'IRI12_f', 'IRI13_d', 'IRI14_p', 'IRI15_f', 'IRI16_p', 'LW01_01', 'LW01_02', 'LW01_03', 'LW01_04', 'LW01_05', 'LW01_06', 'LW01_07', 'LW01_08', 'LW01_09', 'LW01_10', 'LW02_01', 'LW02_02', 'LW02_03', 'LW02_04', 'LW02_05', 'LW02_06', 'LW02_07', 'LW02_08', 'LW02_09', 'LW02_10', 'LW10_01', 'LW10_02', 'LW10_03', 'LW10_04', 'LW10_05', 'LW10_06', 'LW10_07', 'LW10_08', 'LW10_09', 'LW10_10', 'LW04_01', 'LW04_02', 'LW04_03', 'LW04_04', 'LW04_05', 'LW04_06', 'LW04_07', 'LW04_08', 'LW04_09', 'LW04_10', 'LW05_01', 'LW05_02', 'LW05_03', 'LW05_04', 'LW05_05', 'LW05_06', 'LW05_07', 'LW05_08', 'LW05_09', 'LW05_10', 'LW11_01', 'LW11_02', 'LW11_03', 'LW11_04', 'LW11_05', 'LW11_06', 'LW11_07', 'LW11_08', 'LW11_09', 'LW11_10', 'LW07_01', 'LW07_02', 'LW07_03', 'LW07_04', 'LW07_05', 'LW07_06', 'LW07_07', 'LW07_08', 'LW07_09', 'LW07_10', 'LW08_01', 'LW08_02', 'LW08_03', 'LW08_04', 'LW08_05', 'LW08_06', 'LW08_07', 'LW08_08', 'LW08_09', 'LW08_10', 'LW12_01', 'LW12_02', 'LW12_03', 'LW12_04', 'LW12_05', 'LW12_06', 'LW12_07', 'LW12_08', 'LW12_09', 'LW12_10', 'Gender', 'Age', 'SD13', 'SD24', 'SD24_07', 'SD27', 'SD28_01', 'SD29']
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x2.py <<'EOF'
import sys, pickle
import pandas as pd
raw, demo = pickle.load(open(sys.argv[1],'rb'))
for c in ['SD13','SD24','SD24_07','SD27','SD28_01','SD29']:
    print(c, demo[c].dtype, demo[c].value_counts(dropna=False).to_dict())
EOF
$P $TMPDIR/s/x2.py $TMPDIR/s/data.pkl; grep -n -i "language\|Farsi\|Arabic\|German" paper/* | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 40,80p paper/*.txt 2>/dev/null || ls paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x3.py <<'EOF'
import sys, pickle
sys.path.insert(0, 'entries/braunwarth-2026')
import pandas as pd, braunwarth as bw
raw, demo = pickle.load(open(sys.argv[1],'rb'))
info = bw.load_participants(raw)
d = demo.rename(columns={"CO01_01": "subject"})
lang = d.SD28_01.str.strip().str.lower()
d['lang']=lang
print(d[['subject','Gender','Age','lang']].sort_values('subject').to_string())
EOF
$P $TMPDIR/s/x3.py $TMPDIR/s/data.pkl
```

```
/tmp/claude-1001/s/x3.py:8: PerformanceWarning: DataFrame is highly fragmented.  This is usually the result of calling `frame.insert` many times, which has poor performance.  Consider joining all columns at once using pd.concat(axis=1) instead. To get a de-fragmented frame, use `newframe = frame.copy()`
  d['lang']=lang
    subject  Gender  Age                    lang
46      123       1   26                   farsi
36      168       2   67                 deutsch
0       300       1   33                 deutsch
1       300       1   22                 deutsch
2       301       1   27                 deutsch
4       302       2   26                 deutsch
3       303       1   23                 deutsch
5       304       2   23                 deutsch
6       305       3   22                 deutsch
7       306       1   20                 deutsch
8       307       1   25                 deutsch
9       308       1   21                 deutsch
10      309       1   21                 deutsch
11      310       1   19                 deutsch
12      311       1   19                 deutsch
20      312       1   22                 deutsch
23      313       1   19                 deutsch
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x4.py <<'EOF'
import sys, pickle, time
sys.path.insert(0, 'entries/braunwarth-2026')
import numpy as np, pandas as pd, braunwarth as bw
raw, demo = pickle.load(open(sys.argv[1],'rb'))
info = bw.load_participants(raw); trials = bw.main_trials(raw)
young_c = sorted(i for i in info[info.group == "young"].index if i != 300)
old_c = sorted(info[info.group == "old"].index)
ry = bw.reconstruct_sample(info, "young", young_c)
ro = bw.reconstruct_sample(info, "old", old_c)
print((ry.distance<=0.1).sum(), (ro.distance<=0.1).sum(), (ro.distance<=0.2).sum())
t0=time.time()
def summary(ids):
    d = bw.cell_means(trials[trials.subject.isin(ids)], "exclude")
    acc = bw.mixed_anova(d, "acc", "subject", "group", ["condition", "block"], ss_type=3).set_index("effect")
    rt = bw.mixed_anova(d, "rt", "subject", "group", ["condition", "block"], ss_type=3).set_index("effect")
    out = dict(acc_LB_F=acc.F["block"], acc_cond_F=acc.F["condition"], acc_age_F=acc.F["group"],
               acc_agexcond_F=acc.F["group x condition"], acc_3way_F=acc.F["group x condition x block"])
    # acc-blocks-within-groups
    inc=flat=0
    for g in ("young","old"):
        for c in ("strong","weak"):
            w = d[(d.group == g) & (d.condition == c)].pivot(index="subject", columns="block", values="acc")
            for b in (1,2,3):
                r = bw.paired(w[b], w[b+1])
                if b<3: inc += (r["p"]<0.05) and r["t"]<0
                else: flat += r["p"]>=0.05
    out["acc_inc_sig"]=inc; out["acc_flat_ns"]=flat
    parts=0
    for c in ("strong","weak"):
        for b in (1,2,3,4):
            x = d[(d.condition == c) & (d.block == b)]
            r = bw.welch(x[x.group == "old"].acc, x[x.group == "young"].acc)
            if c=="strong" and b>1:
                out[f"p_strong_LB{b}"]=r["p"]; parts += r["p"]>=0.05
            else:
                parts += (r["p"]<0.05) and r["t"]<0
                if c=="strong": out["t_strong_LB1"]=r["t"]
    out["agebyblock_parts"]=parts
    out["rt_age_F"]=rt.F["group"]; out["rt_LB_F"]=rt.F["block"]
    w = d.pivot_table(index=["subject","condition"], columns="block", values="rt")
    for b in (1,2,3):
        r = bw.paired(w[b], w[b+1]); out[f"rt_t{b}{b+1}"]=r["t"]
    out["rt_p34"]=r["p"]
    out["rt_cond_F"]=rt.F["condition"]; out["rt_agexcond_F"]=rt.F["group x condition"]
    for g in ("old","young"):
        w = d[d.group == g].pivot_table(index=["subject","block"], columns="condition", values="rt")
        out[f"rt_t_{g}"]=bw.paired(w.strong, w.weak)["t"]
    return out
rows=[]
for _, y in ry[ry.distance<=0.1].iterrows():
    for _, o in ro[ro.distance<=0.1].iterrows():
        ex = tuple(y.excluded)+tuple(o.excluded)
        ids=[i for i in young_c+old_c if i not in ex]
        rows.append(dict(excluded=ex, dist=max(y.distance,o.distance), **summary(ids)))
df=pd.DataFrame(rows)
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
print(df.round(3).to_string())
print(time.time()-t0)
EOF
$P $TMPDIR/s/x4.py $TMPDIR/s/data.pkl
```

```
1 1 7
          excluded  dist  acc_LB_F  acc_cond_F  acc_age_F  acc_agexcond_F  acc_3way_F  acc_inc_sig  acc_flat_ns  t_strong_LB1  p_strong_LB2  p_strong_LB3  p_strong_LB4  agebyblock_parts  rt_age_F  rt_LB_F  rt_t12  rt_t23  rt_t34  rt_p34  rt_cond_F  rt_agexcond_F  rt_t_old  rt_t_young
0  (305, 357, 370)   0.0   180.512      78.336      18.36          20.996         4.2            8            4        -2.524         0.044         0.056         0.086                 7    46.474   45.494   8.211   5.417   1.854   0.067      70.38         13.571    -9.494      -6.758
0.05764651298522949
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; sed -i 's/ry\[ry.distance<=0.1\]/ry[ry.distance<=0.2+1e-9]/; s/ro\[ro.distance<=0.1\]/ro[ro.distance<=0.2+1e-9]/' $TMPDIR/s/x4.py; $P $TMPDIR/s/x4.py $TMPDIR/s/data.pkl
```

```
<persisted-output>
Output too large (43.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/09e2f771-83e1-4a60-b5b3-4477082a554e/tool-results/batubtllg.txt

Preview (first 2KB):
1 1 7
            excluded  dist  acc_LB_F  acc_cond_F  acc_age_F  acc_agexcond_F  acc_3way_F  acc_inc_sig  acc_flat_ns  t_strong_LB1  p_strong_LB2  p_strong_LB3  p_strong_LB4  agebyblock_parts  rt_age_F  rt_LB_F  rt_t12  rt_t23  rt_t34  rt_p34  rt_cond_F  rt_agexcond_F  rt_t_old  rt_t_young
0    (305, 357, 370)   0.0   180.512      78.336     18.360          20.996       4.200            8            4        -2.524         0.044         0.056         0.086                 7    46.474   45.494   8.211   5.417   1.854   0.067     70.380         13.571    -9.494      -6.758
1    (305, 354, 370)   0.1   185.398     106.393     17.629          24.861       3.924            8            4        -2.699         0.028         0.037         0.056                 6    44.414   44.449   8.486   4.980   1.771   0.080     95.276         20.727   -10.897      -6.758
2    (305, 354, 371)   0.1   182.680     105.580     18.582          24.588       3.362            8            4        -2.429         0.024         0.021         0.027                 5    44.268   44.467   8.495   5.044   2.000   0.048     82.838         16.693   -10.246      -6.758
3    (305, 357, 360)   0.1   177.598      73.764     17.614          19.025       4.527            8            4        -2.426         0.041         0.045         0.107                 6    52.606   48.062   8.148   5.788   2.165   0.033     66.793         12.545    -9.299      -6.758
4    (305, 357, 371)   0.1   178.851      77.832     19.343          20.803       3.590            8            4        -2.260         0.038         0.033         0.045                 5    46.320   45.650   8.220   5.479   2.082   0.040     62.376         10.989    -8.946      -6.758
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/braunwarth-2026.yaml'))
for cl in c['claims']:
    if cl['id'] in ('acc-learning-block','acc-feedback-condition','rt-age','rt-feedback-condition','cognitive-tests'):
        print(cl['id'], [(e['quantity'],e['value'],e.get('tolerance')) for e in cl['expected']]); print('  ', cl.get('criterion'))
EOF
```

```
cognitive-tests [('DSST t, older minus younger', -6.76, 0.676), ('MWT-B t, older minus younger', 8.39, 0.839), ('DSST mean, older', 41.5, 4.15), ('DSST mean, younger', 60.7, 6.07), ('MWT-B mean, older', 27.6, 2.76), ('MWT-B mean, younger', 20, 2.0)]
   Student's t-tests (df 47 implies equal variances; the MWT-B df of 46 implies one missing score). Reproduced when both differences are significant at p < 0.05 two-tailed in the stated direction and the values are within tolerance.
acc-learning-block [('F, Learning Block', 169.36, 16.94)]
   The behavioural mixed ANOVA on accuracy as fixed in the header, under readings O3, O4 and O5. Reproduced when the Learning Block effect has p < 0.05 with accuracy rising from LB1 to LB4 and F within tolerance under one reading.
acc-feedback-condition [('F, Feedback Condition', 75.32, 7.53)]
   As acc-learning-block, for the Feedback Condition effect, with strong above weak.
rt-age [('F, Age', 46.68, 4.67)]
   The behavioural mixed ANOVA on mean correct reaction times as fixed in the header, readings O3 and O4. Reproduced when the Age effect has p < 0.05, younger faster, F within tolerance under one reading.
rt-feedback-condition [('F, Feedback Condition', 64.95, 6.5), ('F, Age x Feedback Condition', 10.88, 1.09), ('t, older strong vs weak', -8.58, 0.86), ('t, younger strong vs weak', -6.63, 0.66)]
   As rt-age; paired t-tests under O1 (a), one row per participant and block (df 91 and 103), with O2. Reproduced when both ANOVA effects are significant, both groups are faster after strong feedback, the older group's |d| exceeds the younger's, and the values are within tolerance under one reading.
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x5.py <<'EOF'
import sys, time, resource
sys.path.insert(0, 'entries/braunwarth-2026')
import numpy as np, pandas as pd, braunwarth as bw
t0=time.time()
b = bw.read_bytes("eeg_301")
print("read", time.time()-t0, len(b))
x = np.frombuffer(b, "<i2").reshape(-1, 64)
print(x.shape)
dx = np.diff(x.astype(np.int32), axis=0)
rows=[]
for ch in range(64):
    v=x[:,ch]; d=dx[:,ch]
    mad=np.median(np.abs(d))
    rows.append(dict(ch=ch, n_unique=len(np.unique(v)), frac_flat=(d==0).mean(), sd=v.std(), mad_diff=mad,
        big_steps=int((np.abs(d)>max(20*mad,50)).sum()), mn=int(v.min()), mx=int(v.max())))
df=pd.DataFrame(rows); pd.set_option("display.width",200)
print(df.round(4).to_string())
print(time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
$P $TMPDIR/s/x5.py
```

```
read 8.678002834320068 160168960
(1251320, 64)
    ch  n_unique  frac_flat         sd  mad_diff  big_steps     mn     mx
0    0      4411     0.0147   435.1088      18.0         29  -1354   4085
1    1     16147     0.0141  3273.2392      19.0         37    223  19480
2    2      7998     0.0170  2024.8348      16.0         15   1027   9266
3    3      5057     0.0120   690.3988      23.0          0    370   5942
4    4     12300     0.0109  3206.4390      24.0          0   -595  11938
5    5      9004     0.0175  2091.3636      16.0         15   1312  10615
6    6      3427     0.0176   873.3945      16.0         34   -386   3279
7    7      6408     0.0156  1666.7202      17.0         48   1304   7862
8    8      9621     0.0149  2917.0268      18.0          4  -2528   7246
9    9      5933     0.0136  1119.2189      20.0          0   1602   7732
10  10      6004     0.0119  1274.4231      23.0          0   -515   5617
11  11      4356     0.0130  1320.8545      21.0          0   -562   3865
12  12      2477     0.0147   337.1675      18.0          4  -2103    582
13  13      9328     0.0168  2371.6855      16.0         83    -57   9529
14  14      4500     0.0186   685.5789      15.0         37  -4225    519
15  15     10236     0.0184  3060.1321      15.0        147  -7212   3053
16  16      4179     0.0175   801.8564      16.0        168   -939   3623
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x6.py <<'EOF'
import sys, pickle
import pandas as pd
raw, demo = pickle.load(open(sys.argv[1],'rb'))
r=raw[raw.Subject==301]
print([c for c in raw.columns if 'Onset' in c or 'Time' in c])
print(r.Running.value_counts())
m=r[r.Running=="Easyproc"]
cols=[c for c in raw.columns if 'OnsetTime' in c]
print(m[cols].notna().sum())
print(m[cols].head(3).T)
EOF
$P $TMPDIR/s/x6.py $TMPDIR/s/data.pkl
```

```
['Timeout[Session]', 'Timeout2[Session]', 'Reiz.OnsetDelay', 'Reiz.OnsetTime', 'Reiz.OnsetToOnsetTime', 'Reiz.RTTime', 'stimuluseasy.OnsetDelay', 'stimuluseasy.OnsetTime', 'stimuluseasy.OnsetToOnsetTime', 'stimuluseasy.RTTime', 'Timeout[Block]', 'Timeout2[Block]']
Running
Easyproc    720
List1        24
Uebung1       8
Name: count, dtype: int64
Reiz.OnsetTime                     0
Reiz.OnsetToOnsetTime              0
stimuluseasy.OnsetTime           720
stimuluseasy.OnsetToOnsetTime    720
dtype: int64
                                    760       761       762
Reiz.OnsetTime                      NaN       NaN       NaN
Reiz.OnsetToOnsetTime               NaN       NaN       NaN
stimuluseasy.OnsetTime         491013.0  493563.0  496180.0
stimuluseasy.OnsetToOnsetTime       0.0       0.0       0.0
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x7.py <<'EOF'
import sys, time, pickle
sys.path.insert(0, 'entries/braunwarth-2026')
import numpy as np, pandas as pd, braunwarth as bw
raw, demo = pickle.load(open(sys.argv[1],'rb'))
t0=time.time()
b = bw.read_bytes("eeg_301")
x = np.frombuffer(b, "<i2").reshape(-1, 64)
r=raw[(raw.Subject==301)&(raw.Running=="Easyproc")]
ev = r["stimuluseasy.OnsetTime"].to_numpy(float)  # ms
fs=500
rows=[]
for ch in range(64):
    d=np.abs(np.diff(x[:,ch].astype(np.int32)))
    order=np.argsort(d)[::-1]
    picked=[]; taken=np.zeros(len(d)//50+2,bool)
    for i in order[:20000]:
        if taken[i//50]: continue
        taken[max(0,i//50-1):i//50+2]=True; picked.append(i)
        if len(picked)>=1500: break
    st=np.sort(np.array(picked))*1000/fs  # ms
    diffs=(st[:,None]-ev[None,:]).ravel()
    h,_=np.histogram(diffs,bins=np.arange(-4e6,4e6,4))
    k=h.argmax()
    rows.append(dict(ch=ch, steps=len(st), peak=h[k], offset_ms=-4e6+4*k, background=round(len(diffs)/len(h),3)))
df=pd.DataFrame(rows)
print(df.sort_values("peak",ascending=False).head(10).to_string())
print("max peak",df.peak.max(),"median",df.peak.median(), time.time()-t0)
EOF
$P $TMPDIR/s/x7.py $TMPDIR/s/data.pkl
```

```
ch  steps  peak  offset_ms  background
11  11   1500    12  -323912.0        0.54
17  17   1500    12  -467236.0        0.54
13  13   1500    11  -566852.0        0.54
0    0   1500    11  -458672.0        0.54
16  16   1500    11  -784724.0        0.54
21  21   1500    11  -555492.0        0.54
15  15   1500    11  -515212.0        0.54
33  33   1500    11  -206184.0        0.54
48  48   1500    11 -1527728.0        0.54
50  50   1500    11 -1508368.0        0.54
max peak 12 median 10.0 49.28363919258118
```

**Agent calls Bash**

```bash
cd  P=executed/braunwarth-2026/.venv/bin/python; cat > $TMPDIR/s/x8.py <<'EOF'
import sys
sys.path.insert(0, 'entries/braunwarth-2026')
import numpy as np, braunwarth as bw
b = bw.read_bytes("eeg_301", nbytes=4*2**20)
f=np.frombuffer(b,"<f4")
a=np.abs(f)
print("nonfinite",(~np.isfinite(f)).mean(),"subnormal",((a>0)&(a<np.finfo(np.float32).tiny)).mean(),"zero",(f==0).mean(),
      "huge>1e6",(a>1e6).mean(), "plausible 1e-3..1e5", ((a>1e-3)&(a<1e5)).mean())
print(np.percentile(a[np.isfinite(a)],[1,25,50,75,99]))
EOF
$P $TMPDIR/s/x8.py
```

```
nonfinite 0.02159595489501953 subnormal 0.026619911193847656 zero 0.0 huge>1e6 0.2880868911743164 plausible 1e-3..1e5 0.0
[4.68642117e-39 1.44581895e-36 2.05835177e-33 1.61608536e+32
 2.88368799e+38]
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 21 03:07:37 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/braunwarth-2026/braunwarth.py",
 "old_string": "    continuous EEG gives a low value only at the true layout. A standard check, used only to\n    describe the file.\"\"\"\n    out = []\n    for dtype in (\"<i2\", \"<f4\"):\n        x = np.frombuffer(b, dtype).astype(float)\n        x = np.nan_to_num(x, nan=0.0, posinf=0.0, neginf=0.0)\n        for n in channel_counts:\n            m = len(x) // n * n\n            X = x[:m].reshape(-1, n)\n            r = np.median(np.abs(np.diff(X, axis=0)).mean(0) / (X.std(0) + 1e-9))\n            out.append(dict(dtype=dtype, channels=n, roughness=r))\n    return pd.DataFrame(out).sort_values(\"roughness\").reset_index(drop=True)",
 "new_string": "    continuous EEG gives a low value only at the true layout. A standard check, used only to\n    describe the file.\n\n    `plausible` is the fraction of values that are finite, at most 1e5 in magnitude and either\n    zero or at least 1e-3: an amplifier's samples in raw units or microvolts. A reading with few\n    plausible values is not the file's format, however smooth it scores (read as float32, the\n    bytes give values from 1e-39 to 1e38 and NaNs, and a few huge values make the score near 0),\n    so layouts are ranked by roughness among those with plausible > 0.99, then the others.\"\"\"\n    out = []\n    for dtype in (\"<i2\", \"<f4\"):\n        x = np.frombuffer(b, dtype).astype(float)\n        a = np.abs(x)\n        plausible = float((np.isfinite(x) & (a <= 1e5) & ((a == 0) | (a >= 1e-3))).mean())\n        x = np.nan_to_num(x, nan=0.0, posinf=0.0, neginf=0.0)\n        for n in channel_counts:\n            m = len(x) // n * n\n            X = x[:m].reshape(-1, n)\n            r = np.median(np.abs(np.diff(X, axis=0)).mean(0) / (X.std(0) + 1e-9))\n            out.append(dict(dtype=dtype, channels=n, plausible=plausible, roughness=r))\n    out = pd.DataFrame(out)\n    out[\"valid\"] = out.plausible > 0.99\n    return out.sort_values([\"valid\", \"roughness\"], ascending=[False, True]).reset_index(drop=True)\n\n\ndef step_onset_alignment(x, event_ms, fs=500, n_steps=1500, bin_ms=20, gap_ms=100):\n    \"\"\"Whether any channel of a continuous recording carries the task's events (a trigger or\n    photodiode channel standing in for missing markers). For each channel, the n_steps largest\n    sample-to-sample jumps, at least gap_ms apart, are taken as candidate event times; every\n    difference between a candidate and an E-Prime onset is binned (bin_ms), and the fullest\n    bin's count is the number of onsets matched at one constant offset. A channel that marks\n    the onsets gives about as many as there are onsets; without one the count stays near the\n    background (differences / bins). A standard check, used only to describe the file; the\n    parameters cannot change a result of the claims.\"\"\"\n    event_ms = np.asarray(event_ms, float)\n    span = x.shape[0] * 1000 / fs + event_ms.max()\n    bins = np.arange(-span, span + bin_ms, bin_ms)\n    blk = max(1, int(gap_ms * fs / 1000))\n    rows = []\n    for ch in range(x.shape[1]):\n        d = np.abs(np.diff(x[:, ch].astype(np.int32)))\n        # largest jump in each gap_ms block, then the n_steps largest blocks not adjacent to a kept one\n        nb = len(d) // blk\n        blocks = d[: nb * blk].reshape(nb, blk)\n        arg = blocks.argmax(1)\n        peak = blocks[np.arange(nb), arg]\n        kept, taken = [], np.zeros(nb + 2, bool)\n        for k in np.argsort(peak)[::-1]:\n            if taken[k] or taken[k + 2]:\n                continue\n            taken[k + 1] = True\n            kept.append(k * blk + arg[k])\n            if len(kept) >= n_steps:\n                break\n        st = np.sort(np.array(kept)) * 1000 / fs\n        h, edges = np.histogram((st[:, None] - event_ms[None, :]).ravel(), bins=bins)\n        i = h.argmax()\n        rows.append(dict(channel=ch, steps=len(st), matched=int(h[i]), offset_s=edges[i] / 1000,\n                         background=len(st) * len(event_ms) / len(h)))\n    return pd.DataFrame(rows)"
}
```

```
The file entries/braunwarth-2026/braunwarth.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/braunwarth-2026/braunwarth.py",
 "old_string": "    # One EEG file, read in part only, to show what the EEG files hold.",
 "new_string": "    # One EEG file, read first in part to show what the EEG files hold, then whole to look for\n    # a channel that carries the task's events."
}
```

```
The file entries/braunwarth-2026/braunwarth.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; cat >> braunwarth.py <<'EOF'


def sample_results(trials, ids, timeouts="exclude"):
    """The numbers the behavioural claims are judged on, for one choice of participants: the
    accuracy and RT ANOVA effects (type III and II), the accuracy block steps within groups, the
    accuracy age differences per condition and block, the RT block steps (O1 (a)) and the RT
    condition effect per group (O1 (a)), all with uncorrected p. Used to show how the outcomes
    depend on which participants are excluded (the paper does not name them)."""
    d = cell_means(trials[trials.subject.isin(ids)], timeouts)
    out = {}
    for dv in ("acc", "rt"):
        for ss in (3, 2):
            a = mixed_anova(d, dv, "subject", "group", ["condition", "block"], ss_type=ss).set_index("effect")
            for e in a.index:
                out[(dv, "F", e, ss)] = a.loc[e, "F"]
                out[(dv, "p", e, ss)] = a.loc[e, "p"]
    for g in ("young", "old"):
        for c in ("strong", "weak"):
            w = d[(d.group == g) & (d.condition == c)].pivot(index="subject", columns="block", values="acc")
            for b in (1, 2, 3):
                r = paired(w[b], w[b + 1])
                out[("acc_step", g, c, b)] = (r["t"], r["p"])
    for c in ("strong", "weak"):
        for b in (1, 2, 3, 4):
            x = d[(d.condition == c) & (d.block == b)]
            r = welch(x[x.group == "old"].acc, x[x.group == "young"].acc)
            out[("acc_age", c, b)] = (r["t"], r["p"])
    w = d.pivot_table(index=["subject", "condition"], columns="block", values="rt")
    for b in (1, 2, 3):
        r = paired(w[b], w[b + 1])
        out[("rt_step", b)] = (r["t"], r["p"])
    for g in ("old", "young"):
        w = d[d.group == g].pivot_table(index=["subject", "block"], columns="condition", values="rt")
        r = paired(w.strong, w.weak)
        out[("rt_cond", g)] = (r["t"], r["p"], r["d"])
    return out
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/robust_cell.py <<'EOF'
tol = lambda v, e, t: abs(v - e) <= t


def outcomes(r):
    """Each behavioural claim's outcome by its criterion, from bw.sample_results (O5 (a), O1 (a), uncorrected p)."""
    F = lambda dv, e: [r[(dv, "F", e, ss)] for ss in (3, 2)]
    sig = lambda dv, e: r[(dv, "p", e, 3)] < 0.05
    o = {}
    for claim, e, exp, t in (("acc-learning-block", "block", 169.36, 16.94), ("acc-feedback-condition", "condition", 75.32, 7.53)):
        o[claim] = "R" if sig("acc", e) and any(tol(f, exp, t) for f in F("acc", e)) else "P" if sig("acc", e) else "N"
    three = [("group", 19.88, 1.99), ("group x condition", 21.32, 2.13), ("group x condition x block", 5.14, 0.51)]
    allsig = all(sig("acc", e) for e, _, _ in three) and r[("acc_age", "weak", 1)][0] < 0
    o["acc-age-interactions"] = "R" if allsig and all(tol(F("acc", e)[0], x, t) for e, x, t in three) else "P" if allsig else "N"
    inc = sum(r[("acc_step", g, c, b)][1] < 0.05 and r[("acc_step", g, c, b)][0] < 0
              for g in ("young", "old") for c in ("strong", "weak") for b in (1, 2))
    flat = sum(r[("acc_step", g, c, 3)][1] >= 0.05 for g in ("young", "old") for c in ("strong", "weak"))
    o["acc-blocks-within-groups"] = "R" if inc == 8 and flat == 4 else "P" if inc >= 6 else "N"
    parts = sum(r[("acc_age", c, b)][1] < 0.05 and r[("acc_age", c, b)][0] < 0
                for c, b in (("strong", 1), ("weak", 1), ("weak", 2), ("weak", 3), ("weak", 4)))
    parts += sum(r[("acc_age", "strong", b)][1] >= 0.05 for b in (2, 3, 4))
    o["acc-age-by-block"] = "R" if parts == 8 else "P" if parts == 7 else "N"
    o["rt-age"] = "R" if sig("rt", "group") and any(tol(f, 46.68, 4.67) for f in F("rt", "group")) else "P" if sig("rt", "group") else "N"
    steps = [r[("rt_step", b)] for b in (1, 2, 3)]
    ok = [s[1] < 0.05 and s[0] > 0 for s in steps]
    intol = all(tol(s[0], e, t) for s, e, t in zip(steps, (7.79, 5.11, 2.23), (0.78, 0.51, 0.22)))
    o["rt-learning-block"] = ("R" if sig("rt", "block") and all(ok) and intol and any(tol(f, 42.07, 4.21) for f in F("rt", "block"))
                              else "P" if sig("rt", "block") and ok[0] and ok[1] else "N")
    (to, po, do), (ty, py, dy) = r[("rt_cond", "old")], r[("rt_cond", "young")]
    pattern = sig("rt", "condition") and sig("rt", "group x condition") and to < 0 and ty < 0 and po < 0.05 and py < 0.05 and abs(do) > abs(dy)
    vals = (any(tol(f, 64.95, 6.50) for f in F("rt", "condition")) and tol(F("rt", "group x condition")[0], 10.88, 1.09)
            and tol(to, -8.58, 0.86) and tol(ty, -6.63, 0.66))
    o["rt-feedback-condition"] = "R" if pattern and vals else "P" if pattern else "N"
    return o, dict(acc_LB_F=F("acc", "block")[0], acc_3way_F=F("acc", "group x condition x block")[0],
                   acc_strong_LB2_p=r[("acc_age", "strong", 2)][1], acc_strong_LB3_p=r[("acc_age", "strong", 3)][1],
                   acc_strong_LB4_p=r[("acc_age", "strong", 4)][1], acc_strong_LB1_p=r[("acc_age", "strong", 1)][1],
                   rt_LB34_t=steps[2][0], rt_LB34_p=steps[2][1], rt_agexcond_F=F("rt", "group x condition")[0])


near = [(tuple(y.excluded) + tuple(o.excluded), round(max(y.distance, o.distance), 1))
        for _, y in ry[ry.distance.round(1) <= 0.2].iterrows() for _, o in ro[ro.distance.round(1) <= 0.2].iterrows()]
rows = []
for ex, dist in near + [((), None)]:
    ids = [i for i in young_c + old_c if i not in ex]
    o, v = outcomes(bw.sample_results(trials, ids))
    rows.append(dict(excluded=ex if ex else "none (available)", distance=dist, **v, **o))
robust = pd.DataFrame(rows)
claims_b = ["acc-learning-block", "acc-feedback-condition", "acc-age-interactions", "acc-blocks-within-groups",
            "acc-age-by-block", "rt-age", "rt-learning-block", "rt-feedback-condition"]
show = robust[(robust.distance <= 0.1) | robust.distance.isna()]
print("Samples within 0.1 of Table 1 (and all available participants), O5 (a), uncorrected p; R/P/N = reproduced/partially/not:")
print(show.drop(columns=claims_b).round(3).to_string(index=False))
print(show[["excluded"] + claims_b].to_string(index=False))
print(f"\nOutcomes over the {int(robust.distance.notna().sum())} samples within 0.2 of Table 1 (younger {int((ry.distance.round(1) <= 0.2).sum())} "
      f"x older {int((ro.distance.round(1) <= 0.2).sum())} exclusion sets):")
print(pd.DataFrame({c: robust[robust.distance.notna()][c].value_counts() for c in claims_b}).fillna(0).astype(int).T.to_string())
EOF
cat > $TMPDIR/s/run_robust.py <<'EOF'
import sys, pickle, time
sys.path.insert(0, 'entries/braunwarth-2026')
import numpy as np, pandas as pd, braunwarth as bw
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40)
raw, demo = pickle.load(open(sys.argv[1],'rb'))
info = bw.load_participants(raw); trials = bw.main_trials(raw)
young_c = sorted(i for i in info[info.group == "young"].index if i != 300)
old_c = sorted(info[info.group == "old"].index)
ry = bw.reconstruct_sample(info, "young", young_c); ro = bw.reconstruct_sample(info, "old", old_c)
t0=time.time()
exec(open(sys.argv[2]).read())
print(time.time()-t0)
EOF
executed/braunwarth-2026/.venv/bin/python $TMPDIR/s/run_robust.py $TMPDIR/s/data.pkl $TMPDIR/s/robust_cell.py
```

```
Samples within 0.1 of Table 1 (and all available participants), O5 (a), uncorrected p; R/P/N = reproduced/partially/not:
        excluded  distance  acc_LB_F  acc_3way_F  acc_strong_LB2_p  acc_strong_LB3_p  acc_strong_LB4_p  acc_strong_LB1_p  rt_LB34_t  rt_LB34_p  rt_agexcond_F
 (305, 357, 370)       0.0   180.512       4.200             0.044             0.056             0.086             0.015      1.854      0.067         13.571
 (305, 354, 370)       0.1   185.398       3.924             0.028             0.037             0.056             0.010      1.771      0.080         20.727
 (305, 354, 371)       0.1   182.680       3.362             0.024             0.021             0.027             0.019      2.000      0.048         16.693
 (305, 357, 360)       0.1   177.598       4.527             0.041             0.045             0.107             0.019      2.165      0.033         12.545
 (305, 357, 371)       0.1   178.851       3.590             0.038             0.033             0.045             0.029      2.082      0.040         10.989
 (307, 357, 370)       0.1   188.118       3.526             0.045             0.057             0.092             0.029      2.002      0.048         14.888
 (307, 354, 370)       0.1   193.166       3.254             0.029             0.038             0.060             0.019      1.919      0.058         22.450
 (307, 354, 371)       0.1   190.634       2.752             0.025             0.022             0.029             0.036      2.146      0.034         18.216
 (307, 357, 360)       0.1   185.087       3.792             0.043             0.046             0.114             0.036      2.312      0.023         13.798
 (307, 357, 371)       0.1   186.701       2.977             0.040             0.034             0.048             0.052      2.229      0.028         12.161
 (316, 357, 370)       0.1   181.847       3.887             0.048             0.059             0.094             0.018      1.885      0.06
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/eeg_cell.py <<'EOF'
whole = bw.read_bytes("eeg_301")  # 160 MB, checked against its SHA-256
x = np.frombuffer(whole, "<i2").reshape(-1, 64)
onsets = r301["stimuluseasy.OnsetTime"].to_numpy(float)  # object onsets, ms on the E-Prime clock
summ = pd.DataFrame(dict(unique_values=[len(np.unique(x[:, c])) for c in range(64)],
                         flat_fraction=(np.diff(x, axis=0) == 0).mean(0)))
print(f"301.eeg as int16 x 64: {x.shape[0]} samples; distinct values per channel min {summ.unique_values.min()}, "
      f"median {int(summ.unique_values.median())}; fraction of unchanged samples per channel at most {summ.flat_fraction.max():.3f}")
align = bw.step_onset_alignment(x, onsets)
print(f"Onsets matched at one offset by each channel's {align.steps.iloc[0]} largest jumps (of {len(onsets)} onsets; "
      f"background {align.background.iloc[0]:.2f} per 20 ms bin): max {align.matched.max()}, median {int(align.matched.median())}")
print(align.sort_values("matched", ascending=False).head(5).round(2).to_string(index=False))
# positive control: the same channels with a 300-unit step added 1.234 s after each onset (+ 10 ms jitter)
rng = np.random.default_rng(zlib.crc32(b"braunwarth-2026/frn-age"))
ctrl = x[:, :4].astype(np.int32).copy()
at = ((onsets - onsets[0] + 60_000 + 1234 + rng.uniform(-10, 10, len(onsets))) * 500 / 1000).astype(int)
for i in at:
    ctrl[i:i + 100] += 300
print("Positive control (steps added after every onset):", bw.step_onset_alignment(ctrl, onsets - onsets[0] + 60_000).matched.tolist())
del whole, x, ctrl
EOF
cat > $TMPDIR/s/run_eeg.py <<'EOF'
import sys, pickle, time, zlib, resource
sys.path.insert(0, 'entries/braunwarth-2026')
import numpy as np, pandas as pd, braunwarth as bw
raw, demo = pickle.load(open(sys.argv[1],'rb'))
r301 = raw[(raw.Subject == 301) & (raw.Running == "Easyproc")]
t0=time.time()
exec(open(sys.argv[2]).read())
print(time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
executed/braunwarth-2026/.venv/bin/python $TMPDIR/s/run_eeg.py $TMPDIR/s/data.pkl $TMPDIR/s/eeg_cell.py
```

```
301.eeg as int16 x 64: 1251320 samples; distinct values per channel min 2107, median 5491; fraction of unchanged samples per channel at most 0.023
Onsets matched at one offset by each channel's 1500 largest jumps (of 720 onsets; background 2.09 per 20 ms bin): max 27, median 22
 channel  steps  matched  offset_s  background
      30   1500       27   -202.16        2.09
      40   1500       26  -1078.54        2.09
      37   1500       25   -202.16        2.09
      22   1500       25   -760.66        2.09
      47   1500       25   -315.10        2.09
Positive control (steps added after every onset): [404, 405, 406, 405]
41.79887628555298 0.574176
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import re
p='/tmp/claude-1001/s/eeg_cell.py'
s=open(p).read()
s=s.replace('# positive control: the same channels with a 300-unit step added 1.234 s after each onset (+ 10 ms jitter)\nrng = np.random.default_rng(zlib.crc32(b"braunwarth-2026/frn-age"))\n','# positive control: four channels with a 300-unit step added 1.234 s after each onset, 200 ms long\n')
s=s.replace(' + 1234 + rng.uniform(-10, 10, len(onsets))) * 500',' + 1234) * 500')
open(p,'w').write(s)
EOF
grep -n "rng\|1234" $TMPDIR/s/eeg_cell.py; echo $TMPDIR
```

```
14:at = ((onsets - onsets[0] + 60_000 + 1234) * 500 / 1000).astype(int)
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; python - <<'EOF'
import json
nb=json.load(open('reproduce_braunwarth_2026.ipynb'))
for i in (33,36,39,42,45,48,54,60):
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
print(nb['cells'][15]['metadata'], nb['metadata'].get('kernelspec'), nb['nbformat_minor'], list(nb['cells'][15].keys()))
EOF
```

```
=== 33
**Result: reproduced on the reconstructed sample, which was chosen to match Table 1.** It has 26
younger adults aged 22.58 (SD 2.67) and 23 older adults aged 71.57 (SD 3.60), so the counts match
and the ages are within tolerance, by construction. All participants with behaviour give 27 and 25,
which fail the counts. The younger sex counts (13 and 13) match, the older ones are reversed (14
male and 9 female against 9 and 14).
=== 36
**Result: reproduced.** On the reconstructed sample the DSST gives older 41.48 against younger
60.69, t(47) = -6.76, and the MWT-B older 27.59 against 20.04, t(46) = 8.39 (one older score is
"-" in the covariates), both p < 1e-7 and equal to the printed values. The means match by
construction; the t values and df were not used to choose the sample, and confirm it. On all
available participants the tests are also significant in the same direction.
=== 39
**Result: reproduced.** On the reconstructed sample with timeouts excluded, F(3, 141) = 180.5 (type
III) or 183.3 (type II), p < 0.001 under either O4 reading (Mauchly p < 0.001, epsilon 0.73), with
accuracy rising from 0.691 in LB1 to 0.846 in LB4; within tolerance. Counting timeouts as errors gives
F = 210.4 and 212.8, outside it, and all available participants give 192.2 to 225.7, also outside.
The F is within tolerance only on the reconstructed sample with timeouts excluded, so the outcome
rests on that sample and on O5 (a); the effect itself is significant under every reading.
=== 42
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; python - <<'EOF'
import json, uuid
p='reproduce_braunwarth_2026.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(c, s):
    lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
def md(s):
    c=dict(cell_type='markdown', id=uuid.uuid4().hex[:8], metadata={}, source=[]); setsrc(c,s); return c
def code(s, tags=None):
    c=dict(cell_type='code', execution_count=None, id=uuid.uuid4().hex[:8], metadata={'tags':tags} if tags else {}, outputs=[], source=[]); setsrc(c,s); return c
T='/tmp/claude-1001/s/'
# template cleanup
for i in (38,41,44):
    s=src(i).replace('    if "acc" == "rt" and mode == "incorrect":\n        continue  # timeouts never enter reaction times\n','').replace('O5=mode if "acc" == "acc" else "-"','O5=mode')
    setsrc(C[i],s)
for i in (53,56,59):
    s=src(i).replace('if "rt" == "rt" and mode == "incorrect":','if mode == "incorrect":').replace('O5=mode if "rt" == "acc" else "-"','O5="-"')
    setsrc(C[i],s)
for i in (38,41,44,53,56,59): assert '"acc" ==' not in src(i) and '"rt" ==' not in src(i), i
# cell 50 totals: the absence part always at uncorrected p
s=src(50)
old='''        ok = int(((stated[pc] < 0.05) & (stated.t < 0)).sum()) + int((nulls[pc] >= 0.05).sum())
        print(f"{name} {mode} {pc}: stated differences significant {int(((stated[pc] < 0.05) & (stated.t < 0)).sum())}/5, "
              f"strong LB2-LB4 not significant {int((nulls[pc] >= 0.05).sum())}/3, total {ok}/8; t within tolerance {int(stated.within_tol.astype(bool).sum())}/5")'''
new='''        ok = int(((stated[pc] < 0.05) & (stated.t < 0)).sum()) + int((nulls.p >= 0.05).sum())
        print(f"{name} {mode} {pc}: stated differences significant {int(((stated[pc] < 0.05) & (stated.t < 0)).sum())}/5, "
              f"strong LB2-LB4 not significant at uncorrected p (the criterion's test) {int((nulls.p >= 0.05).sum())}/3, "
              f"total {ok}/8 (with {pc} for the nulls {int((nulls[pc] >= 0.05).sum())}/3); t within tolerance {int(stated.within_tol.astype(bool).sum())}/5")'''
assert old in s; setsrc(C[50], s.replace(old,new))
# cell 15 layout printing
s=src(15)
old='print(scores.head(6).round(4).to_string(index=False))'
new='''print(scores.head(4).round(4).to_string(index=False))
print("Smoothest layouts among readings with implausible values (excluded from the ranking):")
print(scores[~scores.valid].head(3).round(4).to_string(index=False))'''
assert old in s; setsrc(C[15], s.replace(old,new))
# new cells, inserted from the end backwards
eeg_code=open(T+'eeg_cell.py').read().rstrip('\n')
robust_code=open(T+'robust_cell.py').read().rstrip('\n')
lang_code='''d = demo.rename(columns={"CO01_01": "subject"})
d = d.assign(first_language=d.SD28_01.str.strip().str.lower())
lang = d[d.subject.isin(recon)].groupby("subject").first_language.agg(lambda s: "/".join(sorted(set(s))))
print("First language (questionnaire `SD28_01`) in the reconstructed sample:")
print(pd.crosstab(lang, info.loc[lang.index, "group"]).to_string())
print("Table 1: younger German 22, Farsi 2, Arabic 1, Moroccan Arabic 1; older German 23")
near_ex = sorted({i for e in list(ry[ry.distance.round(1) <= 0.1].excluded) + list(ro[ro.distance.round(1) <= 0.1].excluded) for i in e})
print("First language of every participant excluded in a sample within 0.1 of Table 1:",
      d[d.subject.isin(near_ex)].groupby("subject").first_language.first().to_dict())
print("Questionnaire rows whose code is no participant's:")
print(d[~d.subject.isin(info.index) & ~d.subject.isin(eeg.subject)][["subject", "Age", "Gender", "first_language"]].to_string(index=False))'''
# robustness after 30
C.insert(31, md('''### How the outcomes depend on the excluded participants

The reconstruction (above) is an assumption: the paper does not name its exclusions. The next cell
re-runs the test of every behavioural claim, as its criterion judges it (timeouts excluded, O5
(a); follow-up t-tests on rows per participant and level, O1 (a); uncorrected p, as printed), on
every sample whose Table 1 statistics are within 0.1 of the printed ones (the younger and older
exclusion sets of distance 0 or 0.1 in the table above, combined), and counts the outcomes over all
samples within 0.2. R, P and N stand for reproduced, partially reproduced and not reproduced.'''))
C.insert(32, code(robust_code, ['sample-dependence']))
# language after 22
C.insert(23, md('''### First language, an independent check of the reconstruction

Table 1 also gives first languages, which were not used to reconstruct the sample.'''))
C.insert(24, code(lang_code, ['sanity']))
# trigger channel after 16
C.insert(17, md('''### Is there a channel that carries the task's events?

With no marker file, a trigger or photodiode channel recorded with the EEG could still locate the
events. The whole of 301.eeg is read as int16 over 64 channels; a digital trigger channel would hold
few distinct values and stay flat between events. For each channel, the 1,500 largest
sample-to-sample jumps are compared with the 720 object onsets of the E-Prime log: a channel that
marks the onsets would match most of them at one constant offset (`bw.step_onset_alignment`). A
positive control adds a step after every onset to four channels.'''))
C.insert(18, code(eeg_code, ['sanity']))
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
python - <<'EOF'
import json
nb=json.load(open('entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i,c in enumerate(nb['cells']): print(i, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:60].replace('\n',' '))
EOF
```

```
0 markdown None # Reproducing Braunwarth & Ferdinand (2026) from OSF qm37x  
1 code None import resource import time import warnings  import numpy as
2 markdown None ## Data check  ### What the project holds
3 code ['sanity'] listing = bw.list_osf_files() listing["folder"] = listing.pa
4 markdown None The project holds 58 files in OSF Storage, all at version 1:
5 markdown None ### Participants in each file
6 code ['sanity'] eeg = listing[listing.ext == "eeg"].copy() eeg["subject"] = 
7 markdown None The paper recruited 28 younger and 27 older adults and exclu
8 markdown None ### Trial structure
9 code ['sanity'] t = trials print("Learning trials per participant:", t.group
10 markdown None Each participant has 720 learning trials, 180 per block, wit
11 markdown None ### Duplicate recordings
12 code ['sanity'] seq = t.pivot_table(index="subject", columns="trial", values
13 markdown None No two participants share their trial sequence of reaction t
14 markdown None ### The EEG files
15 code ['sanity'] head = bw.read_bytes("eeg_301", nbytes=4 * 2**20) print("Fir
16 markdown None The `.eeg` files are BrainVision binary data with nothing be
17 markdown None ### Is there a channel that carries the task's events?  With
18 code ['sanity'] whole = bw.read_bytes("eeg_301")  # 160 MB, checked against 
19 code ['finding-eeg-no-header-markers'] print("Files in EEG_data:", len(eeg), "; .vhdr:", int((listi
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; python - <<'EOF'
import json
p='reproduce_braunwarth_2026.ipynb'
nb=json.load(open(p)); c=nb['cells'][36]; s=''.join(c['source'])
old=s[s.index('print(f"\\nOutcomes over the'):]
new='''for lim in (0.1, 0.2):
    within = robust[robust.distance <= lim]
    print(f"\\nOutcomes over the {len(within)} samples within {lim} of Table 1 (younger {int((ry.distance.round(1) <= lim).sum())} "
          f"x older {int((ro.distance.round(1) <= lim).sum())} exclusion sets):")
    print(pd.DataFrame({c: within[c].value_counts() for c in claims_b}).fillna(0).astype(int).T.to_string())'''
s=s.replace(old,new)
lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
tail -8 /dev/null; cd ../..; python tools/entry.py --help 2>&1 | head -20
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
```

**Agent**

Running the full entry now (expected a few minutes: 1 min before plus about 1 min for the new EEG read and robustness cells).

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/braunwarth-2026 2>&1 | tail -30
```

```
Mon Dec 21 03:10:48 UTC 2026
Installed kernelspec registry-braunwarth-2026 in executed/braunwarth-2026/.venv/share/jupyter/kernels/registry-braunwarth-2026
0 error(s)
pass  reproduce_braunwarth_2026.ipynb  (57 s)

real	1m5.448s
user	0m38.122s
sys	0m2.403s
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i in (15,18,26,36,56,69):
    print("=== out",i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else o)
EOF
```

```
=== out 15
First bytes of 301.eeg: 94fd7a04cf04e10207ff92073300cb05

Layouts ranked by smoothness (lower is smoother):
dtype  channels  plausible  roughness  valid
  <i2        64        1.0     0.1502   True
  <i2        63        1.0     1.0192   True
  <i2        65        1.0     1.0192   True
  <i2        38        1.0     1.0272   True
Smoothest layouts among readings with implausible values (excluded from the ranking):
dtype  channels  plausible  roughness  valid
  <f4        32        0.0     0.0000  False
  <f4        64        0.0     0.0000  False
  <f4        71        0.0     0.4696  False

As int16 x 64 channels: file length 41.71066666666666 min at the paper's 500 Hz; per-channel SD of the first 32768 samples (raw units), min/median/max: [ 90.2 240.4 896. ]
E-Prime: 301's learning trials span 36.3 min from first to last object onset
Header (.vhdr) or marker (.vmrk) files in the project: 0

=== out 18
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; cat > $TMPDIR/s/md.py <<'PYEOF'
import json, uuid
p='reproduce_braunwarth_2026.ipynb'
nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(c, s):
    s=s.strip('\n'); lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
def md(s):
    c=dict(cell_type='markdown', id=uuid.uuid4().hex[:8], metadata={}, source=[]); setsrc(c,s); return c
def put(i, start, s):
    assert src(i).startswith(start), (i, src(i)[:80]); setsrc(C[i], s)

# language cell: avoid fragmentation warning, tag as finding
s=src(26).replace('d = demo.rename(columns={"CO01_01": "subject"})\n', 'd = demo.rename(columns={"CO01_01": "subject"})[["subject", "Age", "Gender", "SD28_01"]].copy()\n')
setsrc(C[26], s); C[26]['metadata']['tags']=['finding-first-language']

put(16, "The `.eeg` files", """
The `.eeg` files are BrainVision binary data with nothing beside them: BrainVision stores the
channel count, channel names, data format and the scale in microvolts in a `.vhdr` header, and the
event markers in a `.vmrk` file, and the project has neither. The values are consistent with int16
samples multiplexed over 64 channels: among the readings whose values are plausible amplifier
samples, int16 over 64 channels is by far the smoothest (roughness 0.15, against 1.02 and above for
every other channel count). Read as float32 the bytes give no plausible value (plausible fraction 0:
values from about 1e-39 to 1e38, and NaNs), and the near-zero roughness of two float32 layouts is an
artefact of a few huge values inflating the SD, so those readings are excluded. At 500 Hz the
recording of participant 301 is about 41.7 minutes long, longer than the 36.3 minutes the E-Prime
log spans for the learning task, as expected for a recording that also covers practice and breaks.
This is consistent with the paper's 58 EEG and EOG channels plus references, but the order of the
channels, so which one is FCz, Fz, Cz or Pz, and the scale cannot be read from the files.
""")
C.insert(19, md("""
No channel of 301.eeg carries the task's events. Every channel holds at least 2,107 distinct values
and changes on at least 97.7% of samples, so none is a digital trigger channel. The largest jumps of
any channel match at most 27 of the 720 object onsets at one offset (median over channels 22), the
level that chance coincidences reach, while the positive control, with a step added after every
onset, matches 716 to 718. Without markers the feedback onsets cannot be located in the recording:
E-Prime's times are on the stimulus computer's clock, and nothing in the project ties that clock to
the EEG samples. Every EEG claim is therefore blocked. The clock of the EEG could not be established
for any participant. Only one file was read whole; the other 52 were not checked for such a channel.
"""))
# indexes after 18 shift by +1 from here
put(23, "One combination", """
One combination matches all six printed statistics in both groups: dropping younger 305 and older
357 and 370. It is the only exact match among 27 and 300 combinations; the next best (younger 307
or 316, older 354 and 370, 354 and 371, 357 and 360, or 357 and 371) are each 0.1 away on one
statistic. With them dropped, the younger group has 13 men and 13 women, as Table 1 says, but the
older group has 14 men and 9 women where Table 1 prints 9 and 14 (below). The analyses below use
this sample, as an assumption (the paper does not name its exclusions); every analysis is also
shown on all participants with behaviour (27 younger without 300, 25 older) as the second reading,
and the section "How the outcomes depend on the excluded participants" re-runs every behavioural
claim on the 15 samples within 0.1 of Table 1. Because the reconstruction uses Table 1's means and
SDs, the claim `sample` holds for it by construction, and so do the Student t values of
`cognitive-tests`, which are determined by the means, SDs and group sizes that were matched.
""")
put(25, "The older group's sex counts", """
The older group's sex counts are reversed with respect to Table 1: no choice of two older
exclusions can give 14 women, as only 10 of the 25 are recorded as female. The questionnaire's
`Gender` code agrees with E-Prime's `Sex` (code 1 with female, 2 with male), so the two files agree
with each other and disagree with the paper. Since the files give exactly the reverse of Table 1's
counts (14 and 9 against 9 and 14), the likelier explanation is that the two columns of Table 1
were swapped in the paper, not that the sample is wrong; the files cannot settle this.
""")
C.insert(28, md("""
The older group's first languages match Table 1 (23 German), counting the questionnaire rows coded
168 and the second 357 as participants 368 and 375, who have no row of their own (see below). The
younger group's do not quite: the files give 23 German, 1 Persian ("persich"), 1 Arabic and 1
"Spanish, Moroccan", against Table 1's 22 German, 2 Farsi, 1 Arabic and 1 Moroccan Arabic. Every
participant excluded in any sample within 0.1 of Table 1 is German-speaking, so no choice among them
changes these counts, and the check cannot tell the reconstruction from its near ties. The second
Farsi speaker may be the questionnaire row coded 123 (aged 26, a younger participant's age), whose
code is no participant's.
"""))
# robustness section now at 37 (code); add markdown after it
C.insert(38, md("""
The outcomes of acc-age-interactions (partially reproduced) and acc-blocks-within-groups
(reproduced) are the same on all 15 samples within 0.1 of Table 1. The others depend on which
participants were excluded: acc-learning-block is reproduced on 10 of the 15 (F 177.6 to 193.2
against the tolerance of 152.42 to 186.30), acc-feedback-condition on 9, rt-age on 12,
rt-learning-block on 4 (LB3-LB4 p 0.023 to 0.080) and rt-feedback-condition on 1, and
acc-age-by-block is partially reproduced on 3 and not reproduced on 12 (strong LB2 to LB4, the
differences the paper finds absent, reach p < 0.05 in one or more blocks: p 0.024 to 0.048 in LB2).
The three-way accuracy interaction F ranges from 2.75 to 4.53, below its tolerance on all 15. The
outcomes recorded are those of the exact match, the best-supported sample, and each outcome that
differs across the 15 is marked as resting on that assumption.
"""))
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
PYEOF
python $TMPDIR/s/md.py && python - <<'EOF'
import json
nb=json.load(open('entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i,c in enumerate(nb['cells'][36:],36): print(i, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:50].replace('\n',' '))
EOF
```

```
36 code ['sanity'] cm = {(name, mode): bw.cell_means(trials[trials.su
37 markdown None ### How the outcomes depend on the excluded partic
38 markdown None The outcomes of acc-age-interactions (partially re
39 code ['sample-dependence'] tol = lambda v, e, t: abs(v - e) <= t   def outcom
40 markdown None ## sample  > The final sample is 26 younger adults
41 code ['claim:sample'] for label, ids in (("reconstructed", recon), ("ava
42 markdown None **Result: reproduced on the reconstructed sample, 
43 markdown None ## cognitive-tests  > Younger adults score higher 
44 code ['claim:cognitive-tests'] for label, ids in (("reconstructed", recon), ("ava
45 markdown None **Result: reproduced.** On the reconstructed sampl
46 markdown None ## acc-learning-block  > Accuracy increases over t
47 code ['claim:acc-learning-block'] rows = [] for (name, mode), d in cm.items():     f
48 markdown None **Result: reproduced.** On the reconstructed sampl
49 markdown None ## acc-feedback-condition  > Accuracy is higher af
50 code ['claim:acc-feedback-condition'] rows = [] for (name, mode), d in cm.items():     f
51 markdown None **Result: reproduced.** F(1, 47) = 78.3 (type III)
52 markdown None ## acc-age-interactions  > Younger adults are more
53 code ['claim:acc-age-interactions'] rows = [] for (name, mode), d in cm.items():     f
54 markdown None **Result: partially reproduced.** All three effect
55 markdown None ## acc-blocks-within-groups  > In each age group a
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; cat > $TMPDIR/s/md2.py <<'PYEOF'
import json
p='reproduce_braunwarth_2026.ipynb'
nb=json.load(open(p)); C=nb['cells']
C[38], C[39] = C[39], C[38]
def src(i): return ''.join(C[i]['source'])
def setsrc(c, s):
    s=s.strip('\n'); lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
def put(i, start, s):
    assert src(i).startswith(start), (i, src(i)[:80]); setsrc(C[i], s)
put(42, "**Result: reproduced on", """
**Result: partially reproduced.** The reconstructed sample has 26 younger adults aged 22.58 (SD
2.67) and 23 older adults aged 71.57 (SD 3.60), so the counts match and the ages are within
tolerance, but by construction: the sample was chosen to match Table 1, and the data show only that
one such subset exists, and only one. All participants with behaviour give 27 and 25, which fail
the counts, though their ages (22.56 and 71.24) are within tolerance. The statement's sex counts
hold for the younger group (13 and 13) and are reversed for the older group (14 male and 9 female
against 9 and 14). The counts hold only on a sample chosen to match them, and part of the
statement does not hold, so the claim is partially reproduced.
""")
put(45, "**Result: reproduced.**", """
**Result: reproduced.** On the reconstructed sample the DSST gives older 41.48 against younger
60.69, t(47) = -6.76, and the MWT-B older 27.59 against 20.04, t(46) = 8.39 (one older score is
"-" in the covariates), both p < 1e-7 and equal to the printed values. The match is circular: the
sample was chosen to match the means and SDs of Table 1, and a Student t is determined by them and
the group sizes. On all available participants, which owe nothing to Table 1, the DSST gives
t(50) = -7.17 and the MWT-B t(49) = 8.95, both significant in the stated direction and within
tolerance, with every mean within tolerance, so the outcome does not rest on the reconstruction.
""")
put(48, "**Result: reproduced.**", """
**Result: reproduced.** On the reconstructed sample with timeouts excluded, F(3, 141) = 180.5 (type
III) or 183.3 (type II), p < 0.001 under either O4 reading (Mauchly p < 0.001, epsilon 0.73), with
accuracy rising from 0.691 in LB1 to 0.846 in LB4; within tolerance. Counting timeouts as errors gives
F = 210.4 and 212.8, outside it, and all available participants give 192.2 to 225.7, also outside.
Of the 15 samples within 0.1 of Table 1, 10 give a type III F within tolerance and 5 give F between
186.7 and 193.2, just above it. The outcome therefore rests on the reconstructed sample and on O5
(a); the effect itself is significant under every reading.
""")
put(51, "**Result: reproduced.**", """
**Result: reproduced.** F(1, 47) = 78.3 (type III) or 73.7 (type II), p < 0.001, strong 0.849
against weak 0.735, within tolerance under O5 (a); counting timeouts as errors gives 97.2 and 91.8.
On all available participants, 79.2 and 82.4 under O5 (a), also within tolerance. Of the 15 samples
within 0.1 of Table 1, 9 give F within tolerance and 6 (those dropping older 354) give the effect
with F outside it, so the outcome rests on the sample, as an assumption.
""")
put(54, "**Result: partially reproduced.**", """
**Result: partially reproduced.** All three effects are significant with younger adults more
accurate (0.847 against 0.729). On the reconstructed sample with timeouts excluded, Age F(1, 47) =
18.36 and Age x Feedback Condition F = 21.00 are within tolerance, but Age x Learning Block x
Feedback Condition is F(3, 141) = 4.20 (p = 0.007, 0.008 corrected), below the tolerance of 4.63 to
5.65. No reading brings it in: 3.85 with timeouts as errors, 3.47 and 3.07 on all available
participants, and 2.75 to 4.53 on the 15 samples within 0.1 of Table 1, all of which give partially
reproduced.
""")
put(57, "**Result: reproduced.**", """
**Result: reproduced.** On the reconstructed sample with timeouts excluded, all eight LB1-LB2 and
LB2-LB3 increases are significant (uncorrected, as printed) and none of the four LB3-LB4 steps is
(p 0.20 to 0.84). Four of the eight t values are within tolerance; younger strong LB2-LB3 (-3.31,
paper -2.97), younger weak LB1-LB2 (-9.08, paper -10.20), older strong LB1-LB2 (-8.87, paper -10.02)
and older strong LB2-LB3 (-3.27, paper -2.30) are outside. The criterion judges the pattern of
significance, which holds; the same pattern holds on all available participants, with timeouts
counted as errors, and on all 15 samples within 0.1 of Table 1. With Bonferroni over three steps
(O2 (b)) the older weak increases (p 0.025 and 0.030) fail, as the claims file anticipated.
""")
put(60, "**Result: partially reproduced.**", """
**Result: partially reproduced.** On the reconstructed sample with timeouts excluded and uncorrected
p (as printed), younger adults are more accurate after weak feedback in all four blocks (t -3.77 to
-4.99, all within tolerance) and after strong feedback in LB1 (t(44.4) = -2.52, p = 0.015, outside
the tolerance of -2.88 +/- 0.29). Of the strong LB2 to LB4 differences, LB3 (p = 0.056) and LB4
(p = 0.086) are not significant but LB2 is (t(41.3) = -2.08, p = 0.044): 7 of the 8 parts hold. The
criterion judges the absence part at the uncorrected p, as printed; with Bonferroni over four blocks
for the stated differences the strong LB1 difference (p = 0.061) fails as well, 6 of 8. Under the
other readings more parts fail: 5 of 8 hold with timeouts counted as errors, and 5 of 8 on all
available participants, where strong LB2 to LB4 all differ (p 0.022 to 0.049). Of the 15 samples
within 0.1 of Table 1, 3 give 7 of 8 parts and 12 give fewer (not reproduced). The outcome therefore
rests on the reconstructed sample and on O5 (a). Four of the five stated t values are within
tolerance (all but strong LB1).
""")
put(63, "**Result: reproduced.**", """
**Result: reproduced.** F(1, 47) = 46.47, p < 0.001, with younger adults at 448.6 ms and older at
547.2 ms; within tolerance. All available participants give 50.89, also within tolerance. Of the 15
samples within 0.1 of Table 1, 12 give F within tolerance and 3 (those dropping older 357 and 360)
give the effect with F above it, so the outcome rests on the sample, as an assumption.
""")
put(66, "**Result: partially reproduced.**", """
**Result: partially reproduced.** The Learning Block effect is F(3, 141) = 45.49 (type III) or 45.42
(type II), p < 0.001, within tolerance, with mean correct RT falling from 523.6 to 477.5 ms. Under
O1 (a) (df 97) LB1-LB2 (t = 8.21) and LB2-LB3 (t = 5.42) are significant and within tolerance, but
LB3-LB4 is not significant (t = 1.85, p = 0.067; paper 2.23, p = 0.028). On the
reconstructed sample it fails under both O1 readings (p 0.067 and 0.111), which the criterion calls
partially reproduced. On all available participants (df 103, not the paper's 97) LB3-LB4 gives
t = 2.24, p = 0.028, as printed, but there the Learning Block F (49.99) and LB1-LB2 t (8.74) are
outside tolerance. The LB3-LB4 step is near the threshold: on the 15 samples within 0.1 of Table 1
its p ranges from 0.023 to 0.080, and 4 of them reproduce the claim in full, so the outcome rests on
the sample, as an assumption.
""")
put(69, "**Result: partially reproduced.**", """
**Result: partially reproduced.** Both ANOVA effects are significant: Feedback Condition F(1, 47) =
70.38 (type III, within tolerance; 66.90 type II) and Age x Feedback Condition F = 13.57 (p < 0.001),
above the tolerance of 9.79 to 11.97. Both groups respond faster after strong feedback (older t(91)
= -9.49, d = -0.99; younger t(103) = -6.76, d = -0.66), with the larger effect in older adults; the
younger t is within tolerance and the older one just outside (-9.49 against -8.58 +/- 0.86). The
pattern holds, but two of the four values are outside tolerance. The criterion names no partial
outcome; partially reproduced is used as the protocol defines it, the effect present but the values
not all matching. Of the 15 samples within 0.1 of Table 1, 14 give the same outcome and 1 (dropping
305, 357 and 371, Age x Condition F = 10.99) reproduces the claim in full.
""")
put(70, "## EEG claims (blocked)", """
## EEG claims (blocked)

frn-age, frn-no-condition-effects, frn-halves-anova, frn-halves-age-differences, frn-halves-older,
frn-halves-younger, p3b-age, p3b-omnibus-effects, p3b-age-by-valence-and-condition, p3b-younger and
p3b-older all need feedback-locked epochs at FCz, Fz, Cz and Pz. The project's `.eeg` files have no
`.vhdr` header (channel names, order, format and scale) and no `.vmrk` marker file (the feedback
onsets), no other file of the project ties E-Prime's trial times to the EEG samples (cell
`finding-eeg-no-header-markers`), and no channel of the one file read whole carries the task's
events (section "Is there a channel that carries the task's events?"). The marker and header files
are missing data: no epoch can be cut, so none of these claims is tested.
""")
put(71, "## Summary", """
## Summary

| Claim | Outcome |
|---|---|
| sample | partially reproduced: the counts match only on a sample chosen to match them, and the older sex counts are reversed |
| cognitive-tests | reproduced on both samples |
| acc-learning-block | reproduced, resting on the reconstructed sample and O5 (a) |
| acc-feedback-condition | reproduced, resting on the reconstructed sample (also on all available participants) |
| acc-age-interactions | partially reproduced: the three-way F is 4.20 against 5.14 |
| acc-blocks-within-groups | reproduced on both samples and on every sample within 0.1 of Table 1 |
| acc-age-by-block | partially reproduced, resting on the reconstructed sample and O5 (a): strong LB2 also differs (p = 0.044) |
| rt-age | reproduced, resting on the reconstructed sample |
| rt-learning-block | partially reproduced, resting on the reconstructed sample: LB3-LB4 not significant (p = 0.067) |
| rt-feedback-condition | partially reproduced, resting on the reconstructed sample: Age x Condition F 13.57 against 10.88 |
| 11 FRN and P3b claims | blocked (data missing): no EEG header or marker files |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's. The paper's exclusions are not in the dataset; the
sample used is the unique one whose Table 1 statistics match (younger 305, older 357 and 370
dropped, beside 300, 359 and 367, which lack data), and all available participants are shown as
the second reading. Of the 15 samples within 0.1 of Table 1, all give the same outcome for
acc-age-interactions and acc-blocks-within-groups, and the other behavioural outcomes differ on some
of them, most of all acc-age-by-block (12 of 15 not reproduced) and rt-learning-block (4 of 15
reproduced). The ANOVAs are computed in Python with the univariate split-plot approach of R's afex
(type III) and ez (type II), not with the paper's R code, which is not published. "strong" and
"weak" are read from the condition names "emotional" and "neutral_scr".

What was found about the dataset. The EEG files lack their BrainVision header and marker files,
and the one file read whole has no channel that carries the task's events, so the EEG cannot be
read as recorded or epoched (the paper's ERP results cannot be tested). The excluded participants
are not recorded. The older group's sex counts in the files are reversed against Table 1, and the
younger group's first languages differ from Table 1 by one participant. The demographic
questionnaire has duplicated, mistyped and missing participant codes and no codebook. `fbvalence`
holds the valence for a correct response, not the feedback shown.
""")
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
PYEOF
python $TMPDIR/s/md2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/braunwarth-2026 2>&1 | tail -4; python - <<'EOF'
import json
nb=json.load(open('executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i in (26,41,44):
    print("=== out",i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else o)
EOF
```

```
Mon Dec 21 03:13:19 UTC 2026
Installed kernelspec registry-braunwarth-2026 in executed/braunwarth-2026/.venv/share/jupyter/kernels/registry-braunwarth-2026
0 error(s)
pass  reproduce_braunwarth_2026.ipynb  (57 s)
=== out 26
=== out 41
reconstructed young n=26, age 22.58 (SD 2.67), male 13, female 13
reconstructed old   n=23, age 71.57 (SD 3.60), male 14, female 9
available     young n=27, age 22.56 (SD 2.62), male 14, female 13
available     old   n=25, age 71.24 (SD 3.65), male 15, female 10
Expected: younger 26, 22.6 +/- 2.26; older 23, 71.6 +/- 7.16 (or 71.9)

=== out 44
reconstructed DSST  older 41.48 (n 23), younger 60.69 (n 26); Student t(47) = -6.76, p = 1.9e-08
reconstructed MWT-B older 27.59 (n 22), younger 20.04 (n 26); Student t(46) = 8.39, p = 7.9e-11
available     DSST  older 41.52 (n 25), younger 60.70 (n 27); Student t(50) = -7.17, p = 3.3e-09
available     MWT-B older 27.79 (n 24), younger 20.11 (n 27); Student t(49) = 8.95, p = 7e-12
Expected: DSST t -6.76 +/- 0.676, older 41.5, younger 60.7; MWT-B t 8.39 +/- 0.839, older 27.6, younger 20
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:40].replace('\n',' '))
for i in (18,27):
    print("=== out",i)
    for o in nb['cells'][i].get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else o)
EOF
```

```
0 markdown None # Reproducing Braunwarth & Ferdinand (20
1 code None import resource import time import warni
2 markdown None ## Data check  ### What the project hold
3 code ['sanity'] listing = bw.list_osf_files() listing["f
4 markdown None The project holds 58 files in OSF Storag
5 markdown None ### Participants in each file
6 code ['sanity'] eeg = listing[listing.ext == "eeg"].copy
7 markdown None The paper recruited 28 younger and 27 ol
8 markdown None ### Trial structure
9 code ['sanity'] t = trials print("Learning trials per pa
10 markdown None Each participant has 720 learning trials
11 markdown None ### Duplicate recordings
12 code ['sanity'] seq = t.pivot_table(index="subject", col
13 markdown None No two participants share their trial se
14 markdown None ### The EEG files
15 code ['sanity'] head = bw.read_bytes("eeg_301", nbytes=4
16 markdown None The `.eeg` files are BrainVision binary 
17 markdown None ### Is there a channel that carries the 
18 code ['sanity'] whole = bw.read_bytes("eeg_301")  # 160 
19 markdown None No channel of 301.eeg carries the task's
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; python - <<'EOF'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f))
    def find(o,path=''):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='verifications': print(f, path, json.dumps(v)[:3000])
                find(v,path+'/'+k)
        elif isinstance(o,list):
            for x in o: find(x,path)
    find(s)
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json /properties {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}}
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
s=open('attempts/braunwarth-2026-01.yaml').read()
a=yaml.safe_load(s)
out=yaml.safe_dump(a, sort_keys=False, width=100, allow_unicode=True)
print(out==s)
import difflib
print(''.join(list(difflib.unified_diff(s.splitlines(1), out.splitlines(1)))[:30]))
EOF
```

```
False
--- 
+++ 
@@ -31,20 +31,20 @@
   - 23
   - 22.58
   - 71.57
-  notes: The reconstructed sample has 26 younger adults aged 22.58 (SD 2.67) and 23 older adults
-    aged 71.57 (SD 3.60). It was chosen to match Table 1, so the counts and ages hold by
-    construction; what the data show is that one such subset exists, and only one (1 of 27 younger
-    and 1 of 300 older exclusion sets match all six printed statistics). All participants with
-    behaviour give 27 younger (22.56 years) and 25 older (71.24 years), which fail the counts. The
-    statement's sex counts hold for the younger group (13 and 13) and are reversed for the older
-    group (14 male and 9 female in the files against 9 and 14 in Table 1).
-  deviations:
-  - The excluded participants are not named in the paper or the dataset. Assumed that the final
-    sample is the one whose age, MWT and DSST means and SDs match Table 1 at its printed precision
-    (younger 305, older 357 and 370 dropped, besides 300, 359 and 367, which lack behaviour or
-    EEG). The match is unique, and the DSST and MWT-B t values of the paper, not used in choosing
-    it, come out equal on it. The paper's rule (more than 25% artifactual EEG trials, visual
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/rec.py <<'PYEOF'
import yaml
p='attempts/braunwarth-2026-01.yaml'
a=yaml.safe_load(open(p))
O={o['claim']:o for o in a['outcomes']}
ROB=("Re-run on the 15 samples whose Table 1 statistics are within 0.1 of the printed ones (cell "
     "`sample-dependence`): ")
o=O['sample']
o['outcome']='partially_reproduced'
o['notes']=("The reconstructed sample has 26 younger adults aged 22.58 (SD 2.67) and 23 older adults aged 71.57 "
 "(SD 3.60). It was chosen to match Table 1, so the counts and ages hold by construction; what the data show is "
 "that one such subset exists, and only one (1 of 27 younger and 1 of 300 older exclusion sets match all six "
 "printed statistics). All participants with behaviour give 27 younger (22.56 years) and 25 older (71.24 years), "
 "which fail the counts though the ages are within tolerance. The statement's sex counts hold for the younger "
 "group (13 and 13) and are reversed for the older group (14 male and 9 female in the files against 9 and 14 in "
 "Table 1), which more likely points to swapped columns in Table 1 than to a wrong sample. Outcome changed from "
 "reproduced after verification round 1: the counts match only on a sample chosen to match them, and part of the "
 "statement does not hold. First languages, not used in the reconstruction, match Table 1 for the older group "
 "and differ by one participant for the younger (23 German and 1 Persian in the files against 22 and 2); every "
 "near-tie exclusion is German-speaking, so this check does not tell the reconstruction from its near ties.")
o['deviations']=["The excluded participants are not named in the paper or the dataset. Assumed that the final sample "
 "is the one whose age, MWT and DSST means and SDs match Table 1 at its printed precision (younger 305, older 357 "
 "and 370 dropped, besides 300, 359 and 367, which lack behaviour or EEG). The match is unique; the next best "
 "samples are each 0.1 away on one statistic (younger 307 or 316, older 354 and 370, 354 and 371, 357 and 360, or "
 "357 and 371). Further support: the Welch df of acc-age-by-block (44.4, 41.4, 45.6, 32.1) track the paper's (44, "
 "41.1, 45.3, 31.8), and 305 is the only participant with questionnaire Gender code 3 (divers), where Table 1 "
 "lists none. The paper's rule (more than 25% artifactual EEG trials, visual impairment, task understanding) "
 "cannot be applied from the files."]
o=O['cognitive-tests']
o['notes']=("On the reconstructed sample DSST older 41.48 against younger 60.69, Student t(47) = -6.76, p = 1.9e-08; "
 "MWT-B older 27.59 against 20.04, t(46) = 8.39, p = 7.9e-11 (participant 373's MWT is \"-\" in the covariates, "
 "which gives df 46). This match is circular: the sample was chosen to match Table 1's means and SDs, which with "
 "the group sizes determine a Student t. On all available participants, which owe nothing to Table 1, DSST older "
 "41.52 against 60.70, t(50) = -7.17, p = 3.3e-09, and MWT-B 27.79 against 20.11, t(49) = 8.95, p = 7e-12, with "
 "every value within tolerance, so the outcome does not rest on the reconstruction.")
o=O['acc-learning-block']
o['notes']+=(" "+ROB+"10 give F within tolerance and 5 give F from 186.70 to 193.17, just above it.")
o=O['acc-feedback-condition']
o['assumed']=True
o['notes']+=(" "+ROB+"9 give F within tolerance and 6, those that drop older 354, give the effect with F outside it.")
o['deviations'].append("Run on the reconstructed sample (see sample), an assumption on which the outcome rests: "
 "6 of the 15 samples within 0.1 of Table 1 give F outside tolerance.")
o=O['acc-age-interactions']
o['notes']+=(" "+ROB+"all 15 give partially reproduced, with the three-way F from 2.75 to 4.53.")
o=O['acc-blocks-within-groups']
o['notes']+=(" "+ROB+"all 15 give the same pattern (reproduced).")
o=O['acc-age-by-block']
o['notes']+=(" The criterion judges the absence part at uncorrected p; the Bonferroni totals of the notebook apply "
 "the correction only to the stated differences. "+ROB+"3 give 7 of 8 parts and 12 give fewer (not reproduced), "
 "strong LB2 having p from 0.024 to 0.048 on all 15.")
o['deviations'][0]=("Rests on the reconstructed sample (see sample) and on reading O5 (a), timeouts excluded by the "
 "paper's RT < 100 ms rule; the other readings give 5 of 8 parts, and 12 of the 15 samples within 0.1 of Table 1 "
 "give fewer than 7.")
o=O['rt-age']
o['assumed']=True
o['notes']+=(" "+ROB+"12 give F within tolerance and 3, those that drop older 357 and 360, give F above it.")
o['deviations'].append("Rests on the reconstructed sample (see sample): 3 of the 15 samples within 0.1 of Table 1 "
 "give F outside tolerance.")
o=O['rt-learning-block']
o['assumed']=True
o['notes']+=(" The LB3-LB4 step is near the threshold: "+ROB.lower().replace('re-run','on')+"its p ranges from 0.023 to 0.080 "
 "and 4 of the 15 reproduce the claim in full.")
o['notes']=o['notes'].replace("threshold: on on the","threshold: on the")
o['deviations'].append("Rests on the reconstructed sample (see sample): 4 of the 15 samples within 0.1 of Table 1 "
 "give LB3-LB4 significant and every value within tolerance.")
o=O['rt-feedback-condition']
o['assumed']=True
o['notes']+=(" The criterion names no partial outcome; partially reproduced is used as the protocol defines it, the "
 "effect present but the values not all matching. "+ROB+"14 give the same outcome and 1 (dropping 305, 357 and "
 "371, Age x Condition F = 10.99) reproduces the claim in full.")
o['deviations'].append("Rests on the reconstructed sample (see sample): 1 of the 15 samples within 0.1 of Table 1 "
 "reproduces the claim in full.")
eeg=[c for c in O if c.startswith(('frn','p3b'))]
for c in eeg:
    O[c]['blocked_by']='data_missing'
O['frn-age']['notes']=("The 53 BrainVision .eeg files have no .vhdr header and no .vmrk marker file, and nothing else "
 "in the project ties the E-Prime trial times to the EEG samples. The samples are consistent with int16 over 64 "
 "channels, but the channel names and order (which is FCz), the scale and the feedback onsets cannot be read, so "
 "no feedback-locked epoch can be cut. No channel stands in for the markers: in the one file read whole (301.eeg) "
 "every channel holds at least 2,107 distinct values, and the largest jumps of any channel match at most 27 of "
 "the 720 object onsets at one offset, against 716 to 718 in a positive control. The header and marker files are "
 "missing data, so the claim is blocked as data_missing (metadata_insufficient before verification round 1); the "
 "channel names and scale they would give are also missing metadata.")
# findings
F=a['findings']
F[0]['statement']+=(" No channel stands in for the markers: in 301.eeg, read whole, every channel holds at least "
 "2,107 distinct values (no digital trigger channel), and the largest jumps of any channel match at most 27 of the "
 "720 E-Prime object onsets at one offset, where a positive control matches 716 to 718. The other 52 files were "
 "not checked for such a channel.")
F[2]['statement']+=(" Since the files give exactly the reverse of the printed counts, the likelier explanation is "
 "that Table 1's two columns were swapped in the paper; the files cannot settle this.")
F[5]['statement']=F[5]['statement'].replace(
 "sample, acc-learning-block and acc-age-by-block rest on it.",
 "every behavioural outcome but cognitive-tests, acc-age-interactions and acc-blocks-within-groups changes on some "
 "of the 15 samples within 0.1 of Table 1, most of all acc-age-by-block and rt-learning-block.")
assert "within 0.1" in F[5]['statement']
F.append(dict(kind='other', about='data', severity='minor', statement=(
 "The younger group's first languages in the demographic questionnaire (`SD28_01`) differ from Table 1 by one "
 "participant: the reconstructed younger sample has 23 German, 1 Persian, 1 Arabic and 1 \"Spanish, Moroccan\" "
 "speakers, where Table 1 prints 22 German, 2 Farsi, 1 Arabic and 1 Moroccan Arabic. No choice of younger "
 "exclusion can give 2 Farsi speakers, as only one younger participant's row says Persian. The questionnaire row "
 "coded 123 (Farsi, aged 26), whose code is no participant's, may be the second. The older group's languages (23 "
 "German) match."), notebook='reproduce_braunwarth_2026.ipynb', output='finding-first-language'))
R=lambda claim, agrees, outcome, reason, response: dict(claim=claim, agrees=agrees, outcome=outcome, reason=reason, response=response)
EEGR=("I checked the OSF API myself. There are 58 files, all in osfstorage: 53 .eeg, 3 .xlsx, 2 .csv, and no .vhdr "
 "or .vmrk files. The node has no child components, linked nodes or registrations. Without the marker files there "
 "are no feedback onsets, and without the headers no channel names or scale, so no part can be tested, including "
 "the trial counts. Blocked as data_missing.")
EEGresp=("Kept blocked; blocked_by changed from metadata_insufficient to data_missing, as the verifier gives it. Added "
 "the check it asked for: 301.eeg is read whole and no channel is a trigger or photodiode channel (at most 27 of "
 "720 onsets matched at one offset, against 716 to 718 in a positive control).")
results=[
 R('sample', False, 'partially_reproduced', "The counts of 26 and 23 hold only because cell 19 chose the exclusions to "
   "match Table 1, so the match is circular. Ages are within tolerance on either sample (22.58 and 71.57; available "
   "22.56 and 71.24). The older group's sex count is 14 male / 9 female, against Table 1's 9/14; no two exclusions "
   "can give 14 women, and the questionnaire agrees with E-Prime.",
   "Outcome changed to partially_reproduced, for the verifier's reasons. Added that the reversed sex counts more "
   "likely point to swapped columns in Table 1, and a first-language check of the reconstruction (cell "
   "finding-first-language, a new finding)."),
 R('cognitive-tests', True, 'reproduced', "DSST t(47) = -6.76 and MWT-B t(46) = 8.39 on the reconstructed sample, "
   "a match that is partly circular. The available sample also passes: t = -7.17 and 8.95, both within tolerance.",
   "No change of outcome. Corrected the text that said the t values were not used to choose the sample: they are "
   "determined by the matched means, SDs and n, so the outcome is now said to rest on the available sample's result."),
 R('acc-learning-block', True, 'reproduced', "Learning Block F(3,141) = 180.5 (type III) or 183.3 (type II) under O5 "
   "(a), inside 152.4 to 186.3, p < 0.001, accuracy rising 0.691 to 0.846. The available sample is outside tolerance "
   "(F = 192).", "No change of outcome. Added the re-run on the 15 samples within 0.1 of Table 1: 10 within "
   "tolerance, 5 from 186.70 to 193.17."),
 R('acc-feedback-condition', True, 'reproduced', "F(1,47) = 78.3 (III) or 73.7 (II), inside 67.8 to 82.9. Strong "
   "0.849 > weak 0.735.", "No change of outcome. The near-tie samples give F outside tolerance on 6 of 15, so the "
   "outcome is now marked as resting on the reconstructed sample (assumed)."),
 R('acc-age-interactions', True, 'partially_reproduced', "All three effects are significant with younger higher. "
   "Age F = 18.36 and Age x Condition F = 21.00 are within tolerance. The three-way F is 4.20 (p = 0.007), outside "
   "4.63 to 5.65, and no reading brings all three into tolerance.", "No change of outcome. Added that all 15 "
   "near-tie samples give the same outcome (three-way F 2.75 to 4.53)."),
 R('acc-blocks-within-groups', True, 'reproduced', "Reconstructed sample, O5 (a), uncorrected: 8/8 increases "
   "significant and 4/4 LB3-LB4 not significant. The criterion does not judge t tolerance; only 4/8 t are within it.",
   "No change of outcome. Added that all 15 near-tie samples give the same pattern."),
 R('acc-age-by-block', True, 'partially_reproduced', "Reconstructed sample, O5 (a), uncorrected: the five stated "
   "differences are significant. Strong LB2 has p = 0.044, which breaks the only-LB1 part (7/8). The other readings "
   "are no better on the paper's uncorrected null test (0/3 nulls hold).", "No change of outcome. The totals of the "
   "cell now judge the nulls at uncorrected p under every correction (problem 5). Added the near-tie re-run: 3 of 15 "
   "samples give 7 of 8 parts and 12 give fewer, stated in the notes and the deviation."),
 R('rt-age', True, 'reproduced', "F(1,47) = 46.47, inside 42.01 to 51.35. Older 547 ms against younger 449 ms.",
   "No change of outcome. 3 of the 15 near-tie samples give F above tolerance, so the outcome is now marked as "
   "resting on the reconstructed sample (assumed)."),
 R('rt-learning-block', True, 'partially_reproduced', "Learning Block F = 45.49 / 45.42 is within tolerance, LB1-LB2 "
   "t = 8.21 and LB2-LB3 t = 5.42 within tolerance. LB3-LB4 is t(97) = 1.85, p = 0.067, not significant, which is the "
   "LB3 vs LB4 alone fails case. On the available sample LB3-LB4 is significant (t = 2.24, p = 0.028), but LB1-LB2 "
   "and F are outside tolerance.", "No change of outcome. Added the near-tie re-run (LB3-LB4 p 0.023 to 0.080, 4 of 15 "
   "reproduce in full); the outcome is now marked as resting on the reconstructed sample (assumed)."),
 R('rt-feedback-condition', True, 'partially_reproduced', "Both ANOVA effects are significant, and both groups are "
   "faster after strong feedback, with older |d| 0.99 > younger 0.66. Age x Condition F = 13.57 is outside 9.79 to "
   "11.97 in every reading, and older t = -9.49 is just outside -9.44. The criterion defines no partial outcome; "
   "this is my call.", "No change of outcome. The notes and the conclusion now say that the criterion names no "
   "partial outcome and that the protocol's definition was applied. 1 of the 15 near-tie samples reproduces in full; "
   "the outcome is now marked as resting on the reconstructed sample (assumed)."),
]
for c in eeg:
    results.append(R(c, True, 'blocked', EEGR if c=='frn-age' else "Same as the other EEG claims: the header and marker "
      "files are missing, so channels cannot be identified and no epochs can be cut. Blocked as data_missing.", EEGresp))
a['verifications']=[dict(date='2026-12-21', kind='agent',
 by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed=("The first executed notebook with the conclusion cells and the summary removed, the helper module and the "
  "claims file, with the paper's full text. The verifier checked the OSF file list for the blocked claims itself and "
  "did not download the data or re-run the notebook. Its report is transcripts/braunwarth-2026/verifier-1-report.md. "
  "Its other points, answered in the revision: the robustness of the borderline results to the sample choice was not "
  "tested (problem 1; the notebook now re-runs every behavioural claim on the 15 samples within 0.1 of Table 1); the "
  "float32 EEG layouts scoring 0 were not explained (problem 4; they are now excluded for their implausible values "
  "and the text explains why); leftover template conditions (problem 6; removed); the criteria of "
  "acc-blocks-within-groups and acc-age-by-block list t tolerances they do not use, and rt-feedback-condition names "
  "no partial outcome (problem 7; the criteria were followed as written, and this is not a misreading of the paper, "
  "so no question was added for a reader)."),
 results=results)]
yaml.safe_dump(a, open(p,'w'), sort_keys=False, width=100, allow_unicode=True)
PYEOF
python $TMPDIR/s/rec.py && grep -n "on on\|rather\|—" attempts/braunwarth-2026-01.yaml; grep -n "threshold" attempts/braunwarth-2026-01.yaml
```

```
50:    the next best samples are each 0.1 away on one statistic (younger 307 or 316, older 354 and 370, 354
90:  - Run on the reconstructed sample (see sample), an assumption on which the outcome rests.
111:  - 'Run on the reconstructed sample (see sample), an assumption on which the outcome rests: 6 of the
174:    the correction only to the stated differences. Re-run on the 15 samples whose Table 1 statistics are
209:    LB1-LB2 t = 8.74 are outside tolerance. The LB3-LB4 step is near the threshold: on the 15 samples
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json, yaml
p='entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb'
nb=json.load(open(p)); C=nb['cells']
def fix(i, old, new):
    s=''.join(C[i]['source']); assert old in s, (i, old); s=s.replace(old,new)
    lines=s.split('\n'); C[i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
fix(23, "357 and 371) are each 0.1 away on one\nstatistic.", "357 and 371) each differ by 0.1 on at\nleast one statistic.")
fix(27, 'd[~d.subject.isin(info.index) & ~d.subject.isin(eeg.subject)]', 'd[~d.subject.isin(set(info.index) | set(cov.Subject) | set(eeg.subject))]')
fix(27, 'print("Questionnaire rows whose code is no participant\'s:")', 'print("Questionnaire rows whose code is no participant\'s in any other file:")')
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
s=open('attempts/braunwarth-2026-01.yaml').read()
a=yaml.safe_load(s)
o=a['outcomes'][0]; o['deviations'][0]=o['deviations'][0].replace("are each 0.1 away on one statistic","each differ by 0.1 on at least one statistic")
rl=[x for x in a['outcomes'] if x['claim']=='rt-learning-block'][0]
rl['notes']=rl['notes'].replace("near the threshold: on the 15 samples whose Table 1 statistics are within 0.1 of the printed ones (cell `sample-dependence`): its p ranges","near the threshold. On the 15 samples whose Table 1 statistics are within 0.1 of the printed ones (cell `sample-dependence`) its p ranges")
yaml.safe_dump(a, open('attempts/braunwarth-2026-01.yaml','w'), sort_keys=False, width=100, allow_unicode=True)
print(rl['notes'][-300:]); print(o['deviations'][0][:400])
EOF
```

```
, p = 0.028, but there F = 49.99 and LB1-LB2 t = 8.74 are outside tolerance. The LB3-LB4 step is near the threshold: on the 15 samples whose table 1 statistics are within 0.1 of the printed ones (cell `sample-dependence`): its p ranges from 0.023 to 0.080 and 4 of the 15 reproduce the claim in full.
The excluded participants are not named in the paper or the dataset. Assumed that the final sample is the one whose age, MWT and DSST means and SDs match Table 1 at its printed precision (younger 305, older 357 and 370 dropped, besides 300, 359 and 367, which lack behaviour or EEG). The match is unique; the next best samples each differ by 0.1 on at least one statistic (younger 307 or 316, older 3
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
p='attempts/braunwarth-2026-01.yaml'
a=yaml.safe_load(open(p))
rl=[x for x in a['outcomes'] if x['claim']=='rt-learning-block'][0]
old="near the threshold: on the 15 samples whose table 1 statistics are within 0.1 of the printed ones (cell `sample-dependence`): its p ranges"
assert old in rl['notes']
rl['notes']=rl['notes'].replace(old,"near the threshold. On the 15 samples whose Table 1 statistics are within 0.1 of the printed ones (cell `sample-dependence`) its p ranges")
yaml.safe_dump(a, open(p,'w'), sort_keys=False, width=100, allow_unicode=True)
EOF
date -u; python tools/entry.py all entries/braunwarth-2026 2>&1 | tail -3
```

```
Mon Dec 21 03:15:46 UTC 2026
Installed kernelspec registry-braunwarth-2026 in executed/braunwarth-2026/.venv/share/jupyter/kernels/registry-braunwarth-2026
0 error(s)
pass  reproduce_braunwarth_2026.ipynb  (55 s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
for i in (27,72):
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text','')) if 'text' in o else o)
for i in (47,50,53,56,62,65,68):
    out=''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
    print(i, len(out), 'Warning' in out)
EOF
cat entries/braunwarth-2026/README.md
```

```
First language (questionnaire `SD28_01`) in the reconstructed sample:
group                   old  young
first_language                    
arabisch                  0      1
deutsch                  21     23
persich                   0      1
spanisch, marokkanisch    0      1
Table 1: younger German 22, Farsi 2, Arabic 1, Moroccan Arabic 1; older German 23
First language of every participant excluded in a sample within 0.1 of Table 1: {305: 'deutsch', 307: 'deutsch', 316: 'deutsch', 354: 'deutsch', 357: 'deutsch', 360: 'deutsch', 370: 'deutsch', 371: 'deutsch'}
Questionnaire rows whose code is no participant's in any other file:
 subject  Age  Gender first_language
     999   16       1        deutsch
     168   67       2        deutsch
     123   26       1          farsi

Total run time 51 s; peak memory 0.67 GB

47 978 False
50 970 False
53 3065 False
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braunwarth-2026; python - <<'EOF'
s=open('README.md').read()
reps=[
("| Final sample of 26 younger and 23 older adults | Reproduced (on the reconstructed sample) |",
 "| Final sample of 26 younger and 23 older adults | Partially reproduced (counts match only on a sample chosen to match them; older sex counts reversed) |"),
("| Accuracy higher after strong than weak emotional feedback | Reproduced |","| Accuracy higher after strong than weak emotional feedback | Reproduced (on the reconstructed sample) |"),
("| Younger adults respond faster | Reproduced |","| Younger adults respond faster | Reproduced (on the reconstructed sample) |"),
("| Reaction times fall over blocks, each step significant | Partially reproduced |","| Reaction times fall over blocks, each step significant | Partially reproduced (on the reconstructed sample) |"),
("| Faster responses after strong feedback, more so in older adults | Partially reproduced |","| Faster responses after strong feedback, more so in older adults | Partially reproduced (on the reconstructed sample) |"),
("| FRN and P3b (11 claims) | Blocked: metadata insufficient |","| FRN and P3b (11 claims) | Blocked: data missing (no EEG header or marker files) |"),
("shown on all participants. The EEG files","shown on all participants and re-run on the 15 samples within 0.1 of Table 1, which show which\noutcomes depend on the choice. The EEG files"),
("duplicate recordings (behaviour and EEG); the layout of the EEG\nbinary files.",
 "duplicate recordings (behaviour and EEG); the layout of the EEG\nbinary files; whether any EEG channel carries the task's events (one file read whole, with a\npositive control); the first languages of the reconstructed sample against Table 1."),
("It takes under a minute, streaming about 8 MB.","It takes about a minute, streaming about 170 MB\n  (one EEG file is read whole)."),
("the t-tests.","the t-tests, the outcome numbers for any choice of participants, and the EEG layout and\n  event-channel checks."),
]
for a,b in reps:
    assert a in s, a; s=s.replace(a,b)
open('README.md','w').write(s)
EOF
grep -n "rather\|—" README.md reproduce_braunwarth_2026.ipynb braunwarth.py ../../attempts/braunwarth-2026-01.yaml | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb'
nb=json.load(open(p)); c=nb['cells'][0]; s=''.join(c['source'])
old="(first 4 MiB only, to describe the EEG files)"
assert old in s
s=s.replace(old,"(first 4 MiB to describe the EEG files, then whole to look for an event channel)")
s=s.replace("| frn-age, frn-no-condition-effects, frn-halves-anova, frn-halves-age-differences, frn-halves-older, frn-halves-younger | blocked |","| frn-age, frn-no-condition-effects, frn-halves-anova, frn-halves-age-differences, frn-halves-older, frn-halves-younger | blocked (data missing) |")
lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
date -u; python tools/entry.py all entries/braunwarth-2026 2>&1 | tail -3
```

```
Mon Dec 21 03:17:07 UTC 2026
Installed kernelspec registry-braunwarth-2026 in executed/braunwarth-2026/.venv/share/jupyter/kernels/registry-braunwarth-2026
0 error(s)
pass  reproduce_braunwarth_2026.ipynb  (57 s)
```

**Agent calls Bash**

```bash
cd  git status --short; python -c "
import json;nb=json.load(open('entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb'));print(sum(len(c.get('outputs',[])) for c in nb['cells']))"; python - <<'EOF'
import json
nb=json.load(open('executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb'))
out=''.join(''.join(o.get('text','')) for o in nb['cells'][38]['outputs'])
print(out[-1300:])
EOF
```

```
M attempts/braunwarth-2026-01.yaml
 M entries/braunwarth-2026/README.md
 M entries/braunwarth-2026/braunwarth.py
 M entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb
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
?? scripts
0
                    R                N      P                 P                     P
 (316, 357, 371)                  R                      R                    P                        R                N      R                 R                     P
none (available)                  P                      R                    P                        R                N      R                 P                     P

[... 22 more lines not kept]
```

**Agent**

I've answered every point in the round-1 report, re-run the entry, and recorded the round under `verifications`. `python tools/entry.py all entries/braunwarth-2026` gives 0 errors and the notebook passes in 57 s. Nothing is committed.

**Outcome changes**
- **`sample`**: changed from reproduced to partially reproduced, for the verifier's reasons. The counts of 26 and 23 hold only on a sample chosen to match Table 1, and the older group's sex counts are reversed (14 men and 9 women in the files, 9 and 14 in Table 1).
- **The 11 EEG claims**: still blocked, but the reason is now `data_missing` instead of `metadata_insufficient`, as the verifier gave it.
- **Marked as resting on the reconstructed sample**: `acc-feedback-condition`, `rt-age`, `rt-learning-block` and `rt-feedback-condition` now carry `assumed: true`. Their outcomes did not change, but they differ on some near-tie samples (see below).
- **All other outcomes are unchanged**, and the verifier agreed with each of them.

**What I added or corrected**
- **Near-tie samples (problem 1)**: a new cell (`sample-dependence`) re-runs every behavioural claim on the 15 samples whose Table 1 statistics are within 0.1 of the printed ones, and counts outcomes over the 154 samples within 0.2.
  - `acc-age-interactions` (partially reproduced) and `acc-blocks-within-groups` (reproduced) come out the same on all 15.
  - `acc-age-by-block` is the most fragile: 12 of the 15 would give not reproduced. `rt-learning-block` would be fully reproduced on 4 of the 15.
  - The recorded outcomes are still those of the exact match, which is the best-supported sample.
- **First languages (asked for in part C)**: they match Table 1 for the older group. The younger group is off by one participant (23 German and 1 Persian in the files, against 22 German and 2 Farsi). Everyone excluded in any near-tie sample speaks German, so this check cannot tell the reconstruction from its near ties. I added this as a new minor finding, at the end of the list.
- **Trigger or photodiode channel (part C)**: I read 301.eeg whole. No channel looks like a trigger channel, and no channel's largest jumps line up with more than 27 of the 720 E-Prime onsets. A positive control with steps added after each onset matches 716 to 718. The other 52 EEG files were not checked.
- **Smaller fixes**:
  - The text no longer says the `cognitive-tests` t values confirm the sample; that match is circular. The outcome now rests on the full set of participants with behavioural data, where it also holds.
  - The reversed sex counts are noted as more likely a column swap in Table 1.
  - The float32 EEG layouts are now excluded, because their values are implausible.
  - The `acc-age-by-block` totals now judge the "no difference" tests at uncorrected p in every row.
  - The leftover template conditions are removed.
  - The `rt-feedback-condition` text now says its criterion names no partial outcome.
- **Also updated**: the README, the notebook header and summary, finding 1, finding 3, and the questions to the authors.

**What I did not change**
- **Problem 7** (criteria that list t tolerances they don't use, and no partial outcome for `rt-feedback-condition`) is about how the criteria are built, not a place where the claims file misreads the paper. I followed the criteria as written and added no question to `questions/braunwarth-2026.yaml`.
- **The rest of the report**: I did not change any claim, and nothing in the report called for a new question to a reader.

## End of run

53 turns, 15 minutes, $3.53 at API prices, result: success.
