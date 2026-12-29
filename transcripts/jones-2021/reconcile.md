# jones-2021 · reconcile · run 48928605304

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "^#" docs/protocol.md | head -80; ls; ls entries/jones-2021 earlier-entry attempts | head -50
```

```
Sat Dec 12 04:14:52 UTC 2026
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 677,745p docs/protocol.md; sed -n 199,215p docs/protocol.md; grep -n -i "time" docs/protocol.md | head -30
```

```
## Repeat attempts

When a dataset changes after an attempt, for example after its owners fix
what an attempt found, or when the protocol changes, a new attempt tests the
dataset again. It is made blind: it is an attempt in its own right, not a
check of the one before it.

- **Blind.** The author's runs (author, author-answers and each
  author-revise) see no earlier attempt on the dataset: not its record, entry,
  questions, transcripts or notes, and not the repository's history.
  `tools/blind.sh` takes them out of the checkout before each run and puts
  them back after it, and the run may not fetch the registry's website. The
  author keeps the claims file, unless the earlier attempt is deprecated and
  a reader wrote it again, and writes a new entry under the same name, a new
  notebook from scratch, and the record under the next number (`-02`). The
  verifiers see only this attempt, as always. Each finding is recorded as the
  attempt found it, with nothing about earlier attempts in its statement.
- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
  (`docs/agents/reconcile.md`), compares it with the attempt before it and
  writes a `reconciliation` block in the new record. It first checks, with
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/reconcile.md 2>/dev/null | head -150; tools/blind.sh audit jones-2021
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/jones-2021/; sed -n 2860,2872p transcripts/jones-2021/author.md | cut -c1-300; cat attempts/jones-2021-01.yaml
```

```
<persisted-output>
Output too large (66.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7970d48c-b37b-4089-8685-4a35db68b6cf/tool-results/ble0mybr7.txt

Preview (first 2KB):
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
o('tables6-sex-swr-size','not_reproduced',"Vehicle sessions, 26 females and 27 males at rest. SWR size 7.74 SD (F) against 7.83 (M), p = 0.64; the smallest sex p is CA3 SWR length (p = 0.036); no feature passes reading (a).",measured=[7.74,7.83],
  dev=["Random intercept only, as for tables4-genotype-baseline; rest features are the 22 of the rest family without CSD, run features the 36 of the run family."]),
o('sex-stratified-effects','not_reproduced',"None of the eight named exceptions has a significant sex interaction in the stated direction: SST-Cre SW amplitude p = 0.11; SST-Cre CA1 FG power p = 0.022 (not significant); the significant run MUA interactions (PV-Cre CA3 p = 4e-05, SST-Cre DG under (a)
  dev=["Holm per genotype over the 58 rest and run features; 'FG power' read as CA1 FG power, CA3 and DG shown."]),
]
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/jones-2021-01.yaml
```

```
<persisted-output>
Output too large (64.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7970d48c-b37b-4089-8685-4a35db68b6cf/tool-results/b7gmk144b.txt

Preview (first 2KB):
schema_version: 3
id: jones-2021-01
datasets:
- archive: dandi
  id: '000165'
  version: 0.211118.1526
  doi: 10.48324/dandi.000165/0.211118.1526
  relation: primary
paper: doi:10.1016/j.celrep.2021.110159
date: 2026-11-15
entry: jones-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
for f in ['attempts/jones-2021-01.yaml','attempts/jones-2021-02.yaml']:
    d=yaml.safe_load(open(f))
    print('=====',f, d['provenance']['agent'])
    for o in d['outcomes']:
        print(o['claim'], o['outcome'], o.get('blocked_by',''), o.get('measured',''))
    print('-- findings')
    for i,x in enumerate(d.get('findings',[]),1):
        print(i, {k:v for k,v in x.items()})
    print('keys', list(d.keys()))
EOF
```

```
===== attempts/jones-2021-01.yaml {'harness': 'Claude Code', 'model': 'claude-opus-5-5', 'protocol': 'pilot-14'}
fig1-tables1-expression blocked data_missing 
figs1ef-exvivo-cno blocked data_missing 
fig2ef-csd-sr not_reproduced  
fig3b-mua-during-swr not_reproduced  
fig3c-swr-rate-bidirectional not_reproduced  
fig3d-swr-chains not_reproduced  
fig3e-swr-length-sst not_reproduced  
swr-longer-100ms-sst not_reproduced  [38.1, 40.7]
fig3f-swr-frequency-pv reproduced  
fig3g-sw-amplitude-pv not_reproduced  
figs2a-swr-size-pv reproduced  
tables2-fast-ripples-pv blocked data_missing 
tables2-detection-unchanged not_reproduced  
tables2-rest-sg-pv partially_reproduced  [130.1, 192.4]
fig4d-swr-sg-power-pv not_reproduced  
fig4e-swr-sg-coherence-pv not_reproduced  
figs2cd-sg-predicts-sw-frequency not_reproduced  [0.13, 0.18]
ca3-swr-overlap not_reproduced  25.32
figs3-ca3-swr-pv not_reproduced  
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='reconciliation': print(path+'/'+k, json.dumps(v,indent=1)[:6000])
            find(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,path+f'[{i}]')
find(s)
print(json.dumps(s.get('$defs',s.get('definitions',{})).keys().__repr__()))
EOF
grep -l "reconciliation:" attempts/*.yaml | head
```

```
/properties/reconciliation {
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
   "format": "date"
  },
  "blind": {
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h -B2 -A3 "status: not_checked" attempts/*-0[23].yaml | head -60; ls entries/*/earlier_findings.ipynb | head -3
```

```
(0.675 and 0.756 of position bins, the earlier 68% and 76%), with the other 12 sessions at 0.996 or more.
  - finding: 13
    status: not_checked
    note: It records a check that passed (rated none in the record's findings review), not a problem, and under pilot-20
      such a check is not a finding; earlier_findings.ipynb (finding-earlier-13-counts) gives the same counts on this
      version (34 labelled files, 965 label trials, 14 mice, and 12, 11, 15 and 15 files per rank).
--
      tones were scored and port-entry matching that does not settle it in several files.
  - finding: 15
    status: not_checked
    note: It records a check that passed (rated none in the findings review), that the paper's processed HMM-GLM input
      matches the labelled trials and gives their neural offset; it was not repeated, as it is not a problem, and the
      missing offset it bears on is finding 1.
--
      the dandiset description nor any file says that these sessions or MS10-170307 are outside the paper's analysis (earlier_findings.ipynb).
  - finding: 10
    status: not_checked
    note: The finding is about the content of version 0.210812.1514, a published version that version 0.261115.0311 does not
      change. All 51 files of version 0.261115.0311 have a trials table (earlier_findings.ipynb).
  - finding: 11
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/jones-2021-01.yaml'))
print(yaml.safe_dump(d['findings_review'],width=150,sort_keys=False))
EOF
```

```
date: 2026-11-19
basis: Each finding about the data was rated from its statement alone, against the definitions of docs/protocol.md (the attempt record), and every critical
  rating was then read a second time. The attempt did not rate them.
findings:
- finding: 1
  severity: critical
  confirmed: true
  checked: 2026-11-19
  note: rest_home_cage.ipynb cell 8 prints 261 of 311 sessions with a clear CA1 MUA peak, lag median -0.145 s (quartiles -0.395 to -0.055, min -1.985, max
    0.945), 26 sessions within 20 ms, and mean SWR MUA 0.389 SD (median -0.2) as deposited against 1.729 after the shift. The shifted value is raised partly
    by construction, since each lag is chosen at the peak, and the lag code itself is in a helper module that is not printed.
- finding: 2
  severity: major
  confirmed: false
  checked: 2026-11-19
  note: rest_home_cage.ipynb cell 3 prints Beverly, Worf (PV), Picard and Riker (SST) with sequence CCCCCCC and sessions 8,9,10,12,15,16,17, and cell 5
    excludes them, leaving 14 PV and 14 SST mice. The outputs show missing vehicle sessions that a user would see at once, and do not show that any label
    is wrong.
- finding: 3
  severity: major
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h -i -B3 -A4 "question" attempts/*-0[23].yaml | grep -A6 "status:" | head -60
```

```
status: still_present
    now: 5
    note: Finding 5 asks the same question on the 5.2% and 5.1% of variance in FREM3 input resistance, with the same squared
      Pearson R values on log10 input resistance, 4.99% and 5.08%.
  outcomes:
  - claim: fig2f-gouwens-variance-partition
    earlier: blocked
--
    status: still_present
    now: 10
    note: Finding 10 of asari-2009-02 asks the same question, which stimuli form each property's ensemble
      and whether a probe counts once per ensemble, with the same totals (95, 110, 96, 82) and MHT counts
      (71, 57).
  - finding: 8
    status: still_present
    now: 8
    note: Finding 8 of asari-2009-02 asks the same question on the A1 spike detector and the spontaneous
      and evoked windows, noting that GetSpikes.m extracts whole-cell spikes by hand.
  - finding: 9
    status: still_present
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jones-2021; ls -la; cat entry.yaml; ls ../../earlier-entry; c=$(git log -1 --format=%H -- ../../attempts/jones-2021-01.yaml); echo $c; git show $c:entries/jones-2021/entry.yaml | head -40
```

```
total 276
drwxr-xr-x   2 runner runner   4096 Dec 12 04:04 .
drwxr-xr-x 417 runner runner  20480 Dec 12 04:04 ..
-rw-r--r--   1 runner runner   3844 Dec 12 04:04 README.md
-rw-r--r--   1 runner runner    984 Dec 12 04:04 entry.yaml
-rw-r--r--   1 runner runner  50677 Dec 12 04:04 interneurons.py
-rw-r--r--   1 runner runner   8543 Dec 12 04:04 interneurons_stats.py
-rw-r--r--   1 runner runner 141435 Dec 12 04:04 reproduce_jones_2021.ipynb
-rw-r--r--   1 runner runner     32 Dec 12 04:04 requirements.in
-rw-r--r--   1 runner runner  36348 Dec 12 04:04 requirements.lock.txt
schema_version: 1
name: jones-2021
type: reproduction
title: Interneuron suppression and hippocampal SWRs and gamma (Aery Jones et al. 2021)
description: Tests the findings of Aery Jones, Rao, Zilberter and colleagues (2021) on dandiset 000165, which
  holds the LFP, MUA spike times and position of 64 PV-Cre, SST-Cre and PV-Cre/SST-Cre mice in home
  cage and linear track sessions after vehicle or CNO. It detects SWRs, CA3 SWRs and dentate spikes
  during rest and measures theta and gamma during running, and fits the paper's linear mixed models
  per genotype. Histology, slice recordings and fast ripples are not in the dandiset.
license: Apache-2.0
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^def \|^import\|^from\|dandi\|cache\|CACHE" entries/jones-2021/interneurons.py | head -80; cat entries/jones-2021/requirements.in
```

```
47:import json
48:import os
49:import socket
50:import time
51:import urllib.request
57:import h5py
58:import numpy as np
59:import pandas as pd
60:import remfile
61:from scipy import fft, signal, stats, optimize
62:from scipy.ndimage import gaussian_filter1d
66:API = "https://api.dandiarchive.org/api"
74:def _get(url):
85:def list_assets():
87:    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
100:def open_asset(asset_id):
114:def _s(x):
118:def read_meta(f):
133:def site_role(label):
158:def region_of(role):
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jones-2021; python - <<'EOF'
import json,re
nb=json.load(open('reproduce_jones_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    outs=''
    for o in c.get('outputs',[]):
        outs+=''.join(o.get('text',''))+''.join(o.get('data',{}).get('text/plain',''))
    txt=src+outs
    for kw in ['int16','32767','conversion','microvolt','uV','scale','0.195','unit']:
        for m in re.finditer(kw,txt):
            print(i,c['cell_type'],c.get('metadata',{}).get('tags'),kw,'|',txt[max(0,m.start()-150):m.start()+150].replace('\n',' '))
            break
EOF
```

```
5 code ['sanity'] conversion | print("Labels of the SWR sites:", sessions.swr_label.value_counts().to_dict()) print("\nLFP starting_time (s):", sorted(sessions.lfp_t0.unique()), "; conversion:", sorted(sessions.conversion.unique()), "; unit:", sorted(sessions.lfp_unit.unique())) print("First position timestamp (s):", sorted(sessi
5 code ['sanity'] unit | lue_counts().to_dict()) print("\nLFP starting_time (s):", sorted(sessions.lfp_t0.unique()), "; conversion:", sorted(sessions.conversion.unique()), "; unit:", sorted(sessions.lfp_unit.unique())) print("First position timestamp (s):", sorted(sessions.pos_t0.round(3).unique())[:5], "; first MUA spike t
21 code ['claim:fig3b-mua-during-swr'] unit | variant([F(f"swr_mua_{r}_label", swr, f"mua_{r}_label", cohort2) for r in ("CA1", "CA3", "DG")], ["PV", "SST"], 24) print("\nMean MUA during SWRs (SD units), as deposited, realigned and at the labelled site, by region:") print(swr[swr.cohort > 1][[f"mua_{r}{k}" for k in ("", "_aligned", "_label") fo
48 code ['claim:tables2-rest-sg-pv'] uV | "PV CA1 mean vehicle", round(d.loc[("PV", "CA1", "mean")].vehicle, 2), "CNO", round(d.loc[("PV", "CA1", "mean")].cno, 2), "(expected 109.51 and 127.6 uV2)") outcome("tables2-rest-sg-pv", {rd: res[(rd, "cohort 2")] for rd in "ab"})
49 markdown None unit |  (CA1 mean p = 0.0005; SD p <= 0.036 in each region) and the SST-Cre mean fell in CA3 (p = 0.0006) and DG (p = 0.029). Neither reading has Table S2's units (PV-Cre CA1 vehicle 121678 or 3437 against 109.51). Without the seven cohort 2 mice whose session dates are out of order and with sessions 1 to 
66 code ['claim:figs3-dentate-spikes'] unit | k (sessions with a clear lag), cohort 2") v = variant([F("ds_mua_aligned", ds, "mua_DG_aligned", cohort2)], ["PV", "SST"], 24) print("Mean DS MUA (SD units), as deposited and realigned:", ds[ds.cohort > 1][["mua_DG", "mua_DG_aligned"]].mean().round(3).to_dict())
```

**Agent calls Bash**

```bash
cd earlier-entry; python - <<'EOF'
import json,re
for f in ['rest_home_cage.ipynb','run_linear_track.ipynb','csd_cohort1.ipynb']:
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        src=''.join(c['source'])
        outs=''
        for o in c.get('outputs',[]):
            outs+=''.join(o.get('text',''))+''.join(o.get('data',{}).get('text/plain',''))
        txt=src+'\n#OUT\n'+outs
        if re.search(r'int16|32767|0\.0 s|== *0\.0|first spike|spike at|start_time|68\.8|0\.195',txt):
            print('=====',f,i,c.get('metadata',{}).get('tags'))
            print(txt[:3000])
EOF
```

```
===== rest_home_cage.ipynb 6 ['sanity']
S = J.session_table(results)
S = S[S.animal.notna()] if "animal" in S else S
print("Sessions skipped:", S[S.skipped.notna()][["session", "skipped"]].to_string() if S.skipped.notna().any() else "none")
S = S[S.skipped.isna()].reset_index(drop=True)
chk = pd.DataFrame([dict(session=results[i]["meta"]["session_id"], group=g,
                         lfp_min=results[i]["lfp_range"][0], lfp_max=results[i]["lfp_range"][1],
                         conversion=results[i]["conv"], pos_hz=results[i]["pos"]["pos_hz"], lfp_t0=results[i]["pos"]["lfp_t0"],
                         pos_t0=results[i]["pos"]["pos_t0"],
                         pos_end_minus_lfp_end=results[i]["pos"]["pos_t1"] - results[i]["n_samples"] / 1000,
                         x_range=np.ptp(results[i]["pos"]["x_range"]), y_range=np.ptp(results[i]["pos"]["y_range"]),
                         rest_min=results[i]["rest_s"] / 60, swr=len(results[i]["swr"]),
                         artifacts=results[i]["n_artifact"],
                         ripple_mean=results[i]["ripple_band"]["mean"], ripple_sd=results[i]["ripple_band"]["sd"],
                         zero_spikes=results[i]["n_zero_spikes"], n_ca1_pyr=len(results[i]["regions"]["ca1_pyr"]),
                         n_ca1_sr=len(results[i]["regions"]["ca1_sr"]), n_ca3=len(results[i]["regions"]["ca3"]),
                         n_dg=len(results[i]["regions"]["dg"]),
                         ca3_swr=len(results[i].get("ca3_swr", [])), ds=len(results[i].get("ds", [])),
                         mua_lag=results[i]["mua_lag"], mua_lag_ratio=results[i]["mua_lag_peak_ratio"],
                         seconds=results[i]["seconds"], maxrss_gb=results[i]["maxrss_kb"] / 1e6)
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jones-2021; sed -n 60,135p interneurons.py; sed -n 336,347p interneurons.py; python - <<'EOF'
import json
nb=json.load(open('reproduce_jones_2021.ipynb'))
for i in [1,2,3,4,5]:
    c=nb['cells'][i]
    print('=====',i,c.get('metadata',{}).get('tags'))
    print(''.join(c['source'])[:2500])
    for o in c.get('outputs',[]):
        print('#OUT', (''.join(o.get('text',''))+''.join(o.get('data',{}).get('text/plain','')))[:3000])
EOF
```

```
import remfile
from scipy import fft, signal, stats, optimize
from scipy.ndimage import gaussian_filter1d

DANDISET = "000165"
VERSION = "0.211118.1526"
API = "https://api.dandiarchive.org/api"
FS = 1000.0

BANDS = {"ripple": (125, 200), "sw": (None, 30), "sg_rest": (30, 50), "theta": (5, 11),
         "sg": (20, 50), "fg": (50, 110), "ds": (5, 100)}


# ---------------------------------------------------------------- archive access
def _get(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception:
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help 2>&1 | head -30; grep -n "^## \|lock\|run " docs/protocol.md | sed -n 1,200p | grep -n -i "lock\|run" | head -30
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
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def cmd_run\|def run\|argv\|notebook\b\|--only\|output_dir\|executed" tools/entry.py | head -40; ls ~/.cache 2>/dev/null; ls /tmp | head
```

```
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
17:- every notebook in the directory is listed in entry.yaml, and exists;
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
26:notebook through a Jupyter kernel installed in that environment, in the entry
27:directory. The executed copies
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
39:executed/<name>/handover/. Run the entry first.
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
70:REUSE_DAYS = 30                           # executed copies older than this are made again
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 24,66p tools/entry.py; grep -n "REUSE\|reuse" tools/entry.py | head; ls executed 2>&1 | head
```

```
`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.
"""

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/jones-2021-01.yaml')); b=yaml.safe_load(open('attempts/jones-2021-02.yaml'))
A={o['claim']:o for o in a['outcomes']}; B={o['claim']:o for o in b['outcomes']}
for k in B:
    if B[k]['outcome']!=A[k]['outcome'] and B[k]['outcome']=='blocked':
        print('#####',k, A[k]['outcome'],'->',B[k]['outcome'])
        print('02:',B[k].get('notes'))
        break
EOF
```

```
##### fig5b-mua-run not_reproduced -> blocked
02: Every linear track mouse is in cohort 3, whose track sessions 1 to 3 are all labelled vehicle and 4 to 6 CNO (finding 4), where the paper alternates treatments daily; the contrast cannot be told apart from session order, and the 8 empty-vector mice of this cohort show 11 significant treatment effects. On the deposited labels the notebook's rule gives not_reproduced under both log readings; this is not taken as the outcome.
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/jones-2021-01.yaml')); b=yaml.safe_load(open('attempts/jones-2021-02.yaml'))
A={o['claim']:o for o in a['outcomes']}; B={o['claim']:o for o in b['outcomes']}
for k in B:
    if B[k]['outcome']!=A[k]['outcome']:
        print('#####',k, A[k]['outcome'],'->',B[k]['outcome'])
        if B[k]['outcome']=='blocked':
            print('02:',B[k].get('notes')[:400])
            print('01:',A[k].get('notes')[:300])
EOF
```

```
##### fig2ef-csd-sr not_reproduced -> partially_reproduced
##### fig3d-swr-chains not_reproduced -> reproduced
##### fig3e-swr-length-sst not_reproduced -> partially_reproduced
##### fig3g-sw-amplitude-pv not_reproduced -> partially_reproduced
##### figs2a-swr-size-pv reproduced -> not_reproduced
##### tables2-rest-sg-pv partially_reproduced -> not_reproduced
##### fig4d-swr-sg-power-pv not_reproduced -> partially_reproduced
##### fig5b-mua-run not_reproduced -> blocked
02: Every linear track mouse is in cohort 3, whose track sessions 1 to 3 are all labelled vehicle and 4 to 6 CNO (finding 4), where the paper alternates treatments daily; the contrast cannot be told apart from session order, and the 8 empty-vector mice of this cohort show 11 significant treatment effects. On the deposited labels the notebook's rule gives not_reproduced under both log readings; this is
01: CA1 unchanged after correction (p = 0.14 and 0.046); CA3 and DG do not increase, all four coefficients negative (p from 0.09 to 0.82). 8 PV-Cre and 7 SST-Cre mice. Position and LFP agree to within about 2 s on the track (theta/delta power against speed peaks at zero lag, mean r 0.134 against 0.009 a
##### fig5d-sg-power-run not_reproduced -> blocked
02: Every linear track mouse is in cohort 3, whose track sessions 1 to 3 are all labelled vehicle and 4 to 6 CNO (finding 4), where the paper alternates treatments daily; the contrast cannot be told apart from session order, and the 8 empty-vector mice of this cohort show 11 significant treatment effects. On the deposited labels the notebook's rule gives not_reproduced under both log readings; this is
01: Five of nine parts hold (SST-Cre decreases in CA3 p = 0.00064 and DG p = 1.2e-06; the three absences). The PV-Cre CA1 increase does not (coefficient -0.10, p = 0.71), nor any genotype test (p = 0.19, 0.45, 0.44).
##### fig5e-sg-coherence-run not_reproduced -> blocked
02: Every linear track mouse is in cohort 3, whose track sessions 1 to 3 are all labell
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/pilot-notes.md | head -60
```

```
1:# Pilot notes
16:## Protocol pilot-3 (2026-10-13)
59:## Protocol pilot-4 (2026-10-14)
88:## Protocol pilot-5 (2026-10-14)
113:## Protocol pilot-6 (2026-10-14), at the end of the pilot
138:## After the pilot: the first batch (2026-10-14)
156:## Protocol pilot-7 (2026-10-15): data in other archives
218:## Protocol pilot-8 (2026-10-19): the paper's own words
281:## Protocol pilot-9 (2026-10-20): the full text or nothing
320:## Protocol pilot-10 (2026-10-20): the reader and the author
381:## Protocol pilot-12 (2026-10-27): blind repeat attempts
403:## Protocol pilot-13 (2026-10-31): a notebook may take an hour
414:## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on
```

**Agent calls Bash**

```bash
cd  sed -n 414,600p docs/pilot-notes.md; cat protocol.lock; grep -rn "pilot-1[5-9]\|pilot-20" docs tools schemas --include=* | head -30
```

```
## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on

Records were filed by dataset, so a paper whose data are split across dandisets
(Semenov 2026 on 7, Churchland 2010 on 4) was tested once per dandiset, each
time with its own claims, and a paper that reuses a dataset had nowhere to go.
Records are now filed by paper (docs/paper-first.md): one claims file for the
paper, claims naming their datasets only when there are several, and one
attempt that uses as many of the paper's datasets as can be loaded. A dataset
it could not use is listed under `missing_datasets`, and the claims that need
it are blocked with `dataset_missing`, so that a later attempt can add it.
v0.1.12
docs/pilot-notes/peterson-2021-02.md:4:under pilot-18. Seven claims reproduced (four on an assumption), four
docs/pilot-notes/tingley-2018-02.md:4:under pilot-15. Eight claims reproduced, eight partially, thirteen not
docs/pilot-notes/gao-2018-02.md:22:file was updated to pilot-15 for both datasets from the version of record
docs/pilot-notes/zhai-2025-02.md:3:The second attempt, made blind to the first (zhai-2025-01) under pilot-15,
docs/pilot-notes/pelot-2020-02.md:17:pilot-18 with 43 claims, and was blind to the earlier attempt. The claims
docs/pilot-notes/paula-2026-01.md:117:first clean run; and the pilot-19 code in `entry.py` reads `notebook` and
docs/protocol.md:3:Version: `pilot-20`. Record this version in the attempt's provenance.
docs/protocol.md:618:  Attempts made before `pilot-20` could also record a check that passed, as
docs/protocol.md:622:  Attempts made before `pilot-19` were not asked for a finding's code or
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 605,640p docs/protocol.md; sed -n 330,345p tools/entry.py; python - <<'EOF'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f))
    r=d.get('reconciliation')
    if r and r.get('protocol'):
        print(f, d['provenance']['agent'].get('protocol'), '::', r['protocol'][:900]); print()
EOF
```

```
it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
  their order from then on, and a new one goes at the end. The site presents
  a critical finding as one only when a verifier agreed.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
  shown with the problems.

  Attempts made before `pilot-19` were not asked for a finding's code or
  versions, and a finding without `versions` is about the version its attempt
  read.
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls claims | grep jones; git log --format="%h %ad %s" --date=short -- claims/jones-2021.yaml | head; git log --format="%h %ad %s" --date=short -- attempts/jones-2021-01.yaml | head; git log --oneline | wc -l
```

```
jones-2019.yaml
jones-2021.yaml
jones-2026.yaml
2ed54c5 2026-12-12 Agent run on jones-2021: author-revise-2 (success)
2ed54c5 2026-12-12 Agent run on jones-2021: author-revise-2 (success)
1
```

**Agent calls Bash**

```bash
cd  head -40 claims/jones-2021.yaml; grep -n "amend\|2026-1[12]" claims/jones-2021.yaml | head -20; ls questions | grep -i jones
```

```
# Claims for Aery Jones, Rao, Zilberter, ..., Huang & Frank (2021), Cell Reports 37, 110159,
# tested on dandiset 000165.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-10,
# protocol pilot-14 as stated in docs/protocol.md.
#
# Text read: the accepted author manuscript in PubMed Central (PMC9069800, NIHMS1795940), full
# text with STAR Methods and figure legends, and its main supplement PDF
# (NIHMS1795940-supplement-Main_supplement.pdf: Figures S1 to S7 and Tables S1 to S6), as
# stored under paper/. The version of record was not read. Supplementary Table S7 (an xlsx file,
# effects stratified by sex) is not under paper/ and was not read; only the claim
# sex-stratified-effects needs it.
#
# Code read: github.com/emilyasterjones/interneurons_modulate_drive, tag v1.0.0, commit 63b1acb
# (archived as Zenodo doi:10.5281/zenodo.5618979), MATLAB. It holds preprocessing (ripple,
# dentate spike and MUA extraction, position and velocity), rest analyses (ripple rates and
# descriptors, SWR-triggered MUA, spectrograms, coherence, CSD, SW amplitude, instantaneous
# frequency, dentate spikes), run analyses (continuous spectrograms, coherence, comodulation,
# instantaneous frequency, MUA, velocity) and the statistics (calcLMM.m, calcjointLMM.m,
# calcInteraction.m, calcunpairedLMM.m, HBcorrect.m, runcalcLMM_figs.m). It reads FilterFramework
# data structures, not the NWB files.
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1295,1400p claims/jones-2021.yaml; sed -n 40,140p claims/jones-2021.yaml
```

```
source: Results, consistency, paragraph 1; Table S7
  quote: The effect of suppressing interneurons was in the same direction and magnitude in both sexes
    on most features (Table S7) with a few exceptions. Suppressing SST+ interneurons decreased SW
    amplitude in females but had the opposite effect in males, leading to no effect overall, and
    enhanced FG power to a greater degree in females than in males. Interestingly, suppressing
    either or both interneuron classes led to a greater increase in DG and CA3 MUA during movement
    in females
  criterion: Table S7 (xlsx) was not available to the reader; its p-values and the features it
    covers are not recorded here. Per genotype, the likelihood ratio test of feature ~ treatment +
    (treatment|animal) against feature ~ treatment:sex + (treatment:sex|animal) (Quantification,
    paragraph 2; code runcalcLMM_figs.m Table S6 section, calcInteraction.m on males and
    females), Holm-Bonferroni per genotype over the features. Reproduced when the named exceptions
    have a significant sex interaction with the stated signs (females larger, or opposite signs
    for SST-Cre SW amplitude) and at most a few other features do; the count of other significant
    interactions is reported. "FG power" is read as CA1 FG power, the paper's main FG power
    feature; CA3 and DG are shown as variants.
checks:
- date: 2026-11-10
  kind: agent
  model: claude-opus-5-5
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 292,400p docs/protocol.md
```

```
5. Decide now which claims are blocked, and why; a block that depends on a
   selection (too few units under the claim's own rule) is decided once the
   selection is made. Give the main reason under
   `blocked_by` and any others in the notes:
   - `data_missing`: something the claim needs is not in the dataset and
     not public anywhere else, or for an outside input, not public. When the
     paper deposited it in another public archive, the claim is
     `data: elsewhere` instead (step 4).
   - `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
   - `methods_underspecified`: neither the paper nor its code fixes the
     procedure well enough to repeat it, and no choice has a defensible basis
     (step 6; see also chance levels, under "Record the attempt").
   - `data_unreadable` and `too_large`.
   - `dataset_missing`: the claim rests on one of the paper's datasets that
     this attempt could not use; the record lists it under
     `missing_datasets`.
   - `not_runnable`: the paper's method cannot be run here, because its
     software cannot be installed in a locked environment or it cannot run
     within the time limit. Say what was tried. For an outside input that is
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF' > $TMPDIR/diff.txt
import yaml
a=yaml.safe_load(open('attempts/jones-2021-01.yaml')); b=yaml.safe_load(open('attempts/jones-2021-02.yaml'))
A={o['claim']:o for o in a['outcomes']}; B={o['claim']:o for o in b['outcomes']}
for k in B:
    if B[k]['outcome']!=A[k]['outcome']:
        print('#####',k, A[k]['outcome'],'->',B[k]['outcome'])
        for lab,o in (('01',A[k]),('02',B[k])):
            print('--',lab, yaml.safe_dump({x:o[x] for x in o if x!='claim'},width=200,sort_keys=False))
EOF
wc -c $TMPDIR/diff.txt; head -c 30000 $TMPDIR/diff.txt
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7970d48c-b37b-4089-8685-4a35db68b6cf/tool-results/b0pxncxkp.txt

Preview (first 2KB):
41739 /tmp/claude-1001/diff.txt
##### fig2ef-csd-sr not_reproduced -> partially_reproduced
-- 01 outcome: not_reproduced
notebook: csd_cohort1.ipynb
output: claim:fig2ef-csd-sr
notes: Cohort 1, 5 PV-Cre and 4 SST-Cre mice, 62 sessions. With PV+ suppression the peak CA1-sr source (+6540 file units per mm2, p = 4.4e-11) and sink (+16200, p = 0.0014) increase; with SST+ suppression
  both rise in every mouse but not significantly (source p = 0.0078, sink p = 0.015). The genotype tests are not significant (p = 0.65 and 0.23), as claimed. Two of four treatment effects hold; the partial
  rule needs three. With the code's 5 SD SWRs and the log transform (reading b) the SST-Cre source is significant (p = 0.0012), three of four.
deviations:
- CSD as minus the second difference across depth of the (a + 2b + c)/4 smoothed LFP, spacing 50 um from the probe name (A1x32-6mm-50), in file units per mm2; peak source and sink over the CA1-sr sites
  in the 100 ms after SWR onset (criterion; Methods, Analysis of neural data, paragraph 4).
- SWRs as in the rest notebook (3 SD, boundaries where the envelope crosses its mean, edge and artifact rules).
- Holm decided with the rest notebook's SST-Cre p-values (the family stops at its second rank, 0.05/23); the two CSD comparisons are not recomputed with the others.

-- 02 outcome: partially_reproduced
notebook: reproduce_jones_2021.ipynb
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/diff.txt"
}
```

```
1	##### fig2ef-csd-sr not_reproduced -> partially_reproduced
2	-- 01 outcome: not_reproduced
3	notebook: csd_cohort1.ipynb
4	output: claim:fig2ef-csd-sr
5	notes: Cohort 1, 5 PV-Cre and 4 SST-Cre mice, 62 sessions. With PV+ suppression the peak CA1-sr source (+6540 file units per mm2, p = 4.4e-11) and sink (+16200, p = 0.0014) increase; with SST+ suppression
6	  both rise in every mouse but not significantly (source p = 0.0078, sink p = 0.015). The genotype tests are not significant (p = 0.65 and 0.23), as claimed. Two of four treatment effects hold; the partial
7	  rule needs three. With the code's 5 SD SWRs and the log transform (reading b) the SST-Cre source is significant (p = 0.0012), three of four.
8	deviations:
9	- CSD as minus the second difference across depth of the (a + 2b + c)/4 smoothed LFP, spacing 50 um from the probe name (A1x32-6mm-50), in file units per mm2; peak source and sink over the CA1-sr sites
10	  in the 100 ms after SWR onset (criterion; Methods, Analysis of neural data, paragraph 4).
11	- SWRs as in the rest notebook (3 SD, boundaries where the envelope crosses its mean, edge and artifact rules).
12	- Holm decided with the rest notebook's SST-Cre p-values (the family stops at its second rank, 0.05/23); the two CSD comparisons are not recomputed with the others.
13	
14	-- 02 outcome: partially_reproduced
15	notebook: reproduce_jones_2021.ipynb
16	output: claim:fig2ef-csd-sr
17	notes: Cohort 1, 5 PV-Cre and 4 SST-Cre single-shank mice, whose sessions alternate. Peak source rose in PV-Cre (p = 2.2e-15) and peak sink in PV-Cre (p = 2.2e-10) and SST-Cre (p = 0.0010); the SST-Cre
18	  source rose (log coefficient 0.077) with p = 0.0030, not significant under Holm over the rest family. Genotype tests not significant (source p = 0.66, sink p = 0.16). Every mouse's mean source and sink
19	  are higher under CNO. With SWRs of 5 SD or more the PV-Cre effects hold (p = 7.1e-07, 9.4e-06) and the SST-Cre effects lie between 0.05/24 and 0.05 (p = 0.0043,
[... 515 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/jones-2021.yaml'))
for x in c['claims']:
    if x['id'] in ('fig3g-sw-amplitude-pv','fig2ef-csd-sr','tables4-genotype-baseline','tables2-rest-sg-pv','figs2a-swr-size-pv','fig3e-swr-length-sst','fig4d-swr-sg-power-pv'):
        print('#####',x['id']); print(x['statement']); print('CRIT:',x['criterion']); print('EXP:',x.get('expected'))
EOF
```

```
##### fig2ef-csd-sr
During SWRs, current source density sources and sinks in CA1 stratum radiatum increase when either PV+ or SST+ interneurons are suppressed, with no difference between genotypes.
CRIT: Cohort 1 only. CSD as the second spatial derivative of the LFP after smoothing with a triangular kernel; per SWR, the peak source and the peak sink in CA1-sr within the 100 ms after SWR onset (Methods, Analysis of neural data, paragraph 4). The Methods do not give the kernel; the code's RTCSD.m smooths each site with its neighbours as (a + 2b + c)/4, followed here. Method M. Reproduced when source magnitude and sink magnitude each increase significantly with CNO in both genotypes and the genotype test is not significant; partially reproduced when three of the four treatment effects hold.
EXP: None
##### fig3e-swr-length-sst
Suppressing SST+ interneurons lengthens CA1 SWRs, an effect not seen with PV+ suppression, and the genotypes differ.
CRIT: SWR length from detection start to end, per event (code ripdescript.m). Method M. Reproduced when the SST-Cre effect is a significant increase, the PV-Cre effect not significant after correction, and the genotype test significant. Partially reproduced when the SST-Cre increase holds but one of the other two does not.
EXP: None
##### fig3g-sw-amplitude-pv
PV+, but not SST+, suppression increases sharp-wave amplitude in CA1, and the genotypes differ.
CRIT: SW amplitude is the maximum absolute value of the Hilbert envelope of the 0-30 Hz filtered trace during each SWR (Methods, paragraph 2), on the CA1-sr site (code runcalcSWamp.m chooses the site; the Methods do not name the layer). The data-point count for this feature in Table S3 (df 381794 against 112503 for SWR events) suggests one value per SWR and site; readings (a) one value per SWR at one CA1-sr site; (b) one value per SWR per CA1-sr site. Method M. Reproduced when the PV-Cre increase is significant, the SST-Cre effect is not, and the genotype test is significant.
EXP: 
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "partial" docs/protocol.md | head -30
```

```
266:     their notes say how the partial link bears on them. A label that
521:  - `partially_reproduced`: the effect is present but weaker, or holds only in
634:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
```

**Agent calls Bash**

```bash
cd  sed -n 510,535p docs/protocol.md; grep -n -i "partial" docs/agents/*.md | head; python - <<'EOF'
import json
nb=json.load(open('entries/jones-2021/reproduce_jones_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c.get('metadata',{}).get('tags') or []
    if 'claim:fig3g-sw-amplitude-pv' in t or 'claim:tables2-rest-sg-pv' in t:
        print('=====',i,t); print(''.join(c['source']))
        print('--- next md:',''.join(nb['cells'][i+1]['source'])[:1500])
EOF
```

```
`reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
  - `not_reproduced`: the analysis ran and the result differs.
  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
    When the paper states a chance level or false-positive rate for a
    selection, compute it with your procedure. If yours is far from the
    paper's, the procedures differ, and the outcome is `blocked` with
    `methods_underspecified` even though the analysis ran.

[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd  grep -n "csd\|CSD" entries/jones-2021/interneurons.py | head -30; grep -n "def .*csd\|CSD\|csd" earlier-entry/jones2021.py | head -30
```

```
Sat Dec 12 04:17:56 UTC 2026
31:  mean) / SD (code, maxthresh). SWR-locked windows (SG power, coherence, CSD) start at the
32:  threshold crossing (code RTspecgram3.m, RTcoh.m and RTCSD.m use `threshind`; Methods, "0-100 ms
722:    # CSD on single-shank probes: smooth each site (a + 2b + c)/4 (code RTCSD.m), second spatial
734:            csd = -(sm[:, :-2] - 2 * sm[:, 1:-1] + sm[:, 2:])  # column j is site j+1
735:            part = csd[:, lo_i - 1:hi_i]
738:        df["csd_source"] = src
739:        df["csd_sink"] = snk
554:def process_csd(asset_id: str) -> dict:
556:    "ca1-pyr 1" site, rest, edge and artifact rules). CSD: each site smoothed with its neighbours as
557:    (a + 2b + c) / 4 (code RTCSD.m, cited in the claims file), then minus the second difference across
606:            csd = -(sm[:, :-2] - 2 * sm[:, 1:-1] + sm[:, 2:]) / h ** 2     # at rows[1:-1]
608:            c = csd[:, keep]
1007:    fn = {"HomeCage": process_homecage, "LinearTrack": process_track, "CSD": process_csd}[kind]
```

**Agent calls Bash**

```bash
cd  sed -n 715,745p entries/jones-2021/interneurons.py; sed -n 554,625p earlier-entry/jones2021.py
```

```
ds["mua_DG"] = (cnt / (dur[isds] / FS) - meta["rest_mua_DG"]) / rest_bins["DG"].std(ddof=1)
        sh = _aligned(spk, meta)
        cnt = np.searchsorted(sh, rm[isds] / FS) - np.searchsorted(sh, lm[isds] / FS, side="right")
        ds["mua_DG_aligned"] = np.where(np.isnan(sh).all() and len(sh), np.nan,
                                        (cnt / (dur[isds] / FS) - meta["rest_mua_DG"]) / rest_bins["DG"].std(ddof=1))
        out["ds"] = ds
        out["rate_ds"] = pd.DataFrame(dict(rate=np.histogram(pks[isds], edges)[0] / 60.0))
    # CSD on single-shank probes: smooth each site (a + 2b + c)/4 (code RTCSD.m), second spatial
    # difference, sign so that a source is positive; peak source and sink over CA1-sr sites in the
    # 100 ms after SWR onset
    if meta["device"].startswith("A1x32") and st["CA1-sr"] and len(s):
        order = np.argsort(meta["rel_y"])
        srpos = [int(np.where(order == c)[0][0]) for c in st["CA1-sr"]]
        lo_i, hi_i = max(min(srpos), 2), min(max(srpos), lfp.shape[1] - 3)
        src, snk = [], []
        for a in tc:
            seg = lfp[a:a + 100][:, order].astype(float)
            sm = seg.copy()
            sm[:, 1:-1] = (seg[:, :-2] + 2 * seg[:, 1:-1] + seg[:, 2:]) / 4
            csd = -(sm[:, :-2] - 2 * sm[:, 1:-1] + sm[:, 2:])  # column j is site j+1
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 133,210p entries/jones-2021/interneurons.py; sed -n 366,412p entries/jones-2021/interneurons.py; sed -n 570,600p docs/protocol.md
```

```
def site_role(label):
    """Region of an electrode label: CA1-pyr, CA1-sr, CA1-slm, CA3-pyr, CA3-sr, DG-hil, DG-gc."""
    w = label.split()
    if not w:
        return None
    a = w[0]
    if a.startswith("ca1-pyr"):
        return "CA1-pyr"
    if a == "ca1-sr":
        return "CA1-sr"
    if a == "ca1-slm":
        return "CA1-slm"
    if a.startswith("ca3-pyr"):
        return "CA3-pyr"
    if a == "ca3-sr":
        return "CA3-sr"
    if a in ("dg-hil",) or (a == "dg-val" and len(w) > 1 and w[1] == "hil"):
        return "DG-hil"
    if a in ("dg-gc", "dg-low") and (a == "dg-gc" or (len(w) > 1 and w[1] == "gc")):
        return "DG-gc"
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jones-2021; python -c "import h5py,remfile,scipy,pandas;print('ok')" 2>&1; timeout 600 python - <<'EOF'
import time, numpy as np, interneurons as J
t=time.time()
a=J.list_assets(); print(len(a), a.kind.value_counts().to_dict(), time.time()-t)
r=a.iloc[0]; print(r.path)
f=J.open_asset(r.asset_id)
d=f["processing/ecephys/LFP/ElectricalSeries/data"]
print(d.dtype, d.shape, dict(d.attrs))
idx=f["units/spike_times_index"][()]; st=f["units/spike_times"]
starts=np.r_[0, idx[:-1]]
print(len(idx), st.shape)
nz=starts[starts<idx]
print(st[list(np.unique(nz))][:40])
print(list(f["units"].keys()))
print(time.time()-t)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py,remfile,scipy,pandas;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd entries/jones-2021; uv venv -q -p 3.13 $TMPDIR/venv && uv pip install -q -p $TMPDIR/venv/bin/python -r requirements.lock.txt 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import h5py,remfile;print('ok')"
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/jones-2021; timeout 900 $TMPDIR/venv/bin/python - <<'EOF'
import time, numpy as np, interneurons as J
t=time.time()
a=J.list_assets(); print(len(a), a.kind.value_counts().to_dict(), round(time.time()-t,1))
r=a.iloc[0]; print(r.path)
f=J.open_asset(r.asset_id)
d=f["processing/ecephys/LFP/ElectricalSeries/data"]
print(d.dtype, d.shape, {k:(v if not hasattr(v,'decode') else v) for k,v in d.attrs.items()})
idx=f["units/spike_times_index"][()]; st=f["units/spike_times"]
starts=np.r_[0, idx[:-1]]
print(len(idx), st.shape)
nz=np.unique(starts[starts<idx])
print(st[list(nz)][:40])
print(list(f["units"].keys()))
print(round(time.time()-t,1))
t=time.time(); x=d[()]; print('read lfp', round(time.time()-t,1), x.min(), x.max())
EOF
```

```
572 {'HomeCage': 402, 'LinearTrack': 170} 0.5
sub-Adobo/sub-Adobo_ses-Adobo01_HomeCage_behavior+ecephys.nwb
int16 (1503275, 32) {'conversion': np.float64(1.0), 'resolution': np.float64(-1.0), 'unit': 'microvolts'}
32 (124315,)
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.
 0. 0. 0. 0. 0. 0. 0.]
['electrodes', 'id', 'spike_times', 'spike_times_index']
2.4
read lfp 2.0 -28119 20676
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/jones-2021-01.yaml'))
for i in (4,8,10,14):
    print(i, d['findings'][i-1]['statement']); print()
EOF
ls entries/amjad-2025/; python - <<'EOF'
import json
nb=json.load(open('entries/asari-2009/earlier_findings.ipynb'))
for c in nb['cells'][:6]:
    print(c['cell_type'], c.get('metadata'), ''.join(c['source'])[:600]); print('---')
EOF
```

```
4 The scale of the LFP values is unclear. The unit attribute says microvolts, and the ripple-band envelope over rest (mean 68.8 file units over 311 home cage sessions) is close to Table S2's 72.39 uV. But the SW amplitude in vehicle sessions is about 3000 file units against Table S4's 375 and 385 uV, the rest SG power matches Table S2 neither in file units nor scaled by 0.195, and values reach the int16 limits in 123 of 311 home cage sessions.

8 Every unit's spike train begins with a spike at exactly 0.0 s (about 31 per session, one per site), which is not a recorded spike.

10 Question for the authors. The dentate spike detection as the Methods describe it (peaks of the z-scored 5-100 Hz trace, amplitude to the nearest minimum, z-scored log amplitude above 0.75, length 5 to 25 ms) finds 8.58 events per second of rest, close to Table S4's rates of 9.18 and 8.45 Hz. Table S4 gives the dentate spike amplitude in uV, where the Methods z-score the trace. On which trace and in which units was the amplitude measured?

14 Question for the authors. Which tapers did the SWR-triggered spectrogram and coherence use (the Methods give the 100 ms window), and were vehicle epochs z-scored by their own statistics? Was instantaneous frequency during run pooled over the sites of a region, or taken at one site?

README.md
amjad.py
earlier_findings.ipynb
entry.yaml
reproduce_amjad_2025.ipynb
requirements.in
requirements.lock.txt
markdown {} # Earlier findings of asari-2009-01, checked on CRCNS ac-1

Paper. Asari H, Zador AM (2009). Long-lasting context dependence constrains neural encoding
models in rodent auditory cortex. J Neurophysiol 102:2638-2656.
[doi:10.1152/jn.00577.2009](https://doi.org/10.1152/jn.00577.2009)
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jones-2021; $TMPDIR/venv/bin/python - <<'EOF'
import nbformat as nbf
md=nbf.v4.new_markdown_cell; code=nbf.v4.new_code_cell
cells=[]
cells.append(md("""# Earlier findings of jones-2021-01, checked on dandiset 000165, version 0.211118.1526

Paper. Aery Jones EA, Rao A, Zilberter M, et al. (2021). Dentate gyrus and CA3 GABAergic interneurons
bidirectionally modulate signatures of internal and external drive to CA1. Cell Reports 37, 110159.
[doi:10.1016/j.celrep.2021.110159](https://doi.org/10.1016/j.celrep.2021.110159)

Dataset. [DANDI:000165, version 0.211118.1526](https://dandiarchive.org/dandiset/000165/0.211118.1526),
the version both jones-2021-01 and jones-2021-02 read. Files are streamed with the helpers of
`interneurons.py`.

The reconcile run (docs/protocol.md, "Repeat attempts") checks here the findings of jones-2021-01
that jones-2021-02 did not report: 4 (the scale of the LFP), 8 (a spike at 0.0 s in every unit),
and the questions 10 and 14. The other earlier findings are reported by jones-2021-02 and are not
repeated here. Every file is read once (LFP, units and metadata), five processes at a time."""))
cells.append(code("""import multiprocessing as mp
import time

import numpy as np
import pandas as pd

import interneurons as J

pd.set_option("display.width", 200)
T0 = time.time()
print("dandiset", J.DANDISET, "version", J.VERSION)
LIMITS = (-32768, 32767)


def scan(row):
    \"\"\"Per file: the LFP's dtype, unit and conversion, its extreme values and the samples at the int16
    limits, the mean ripple-band (125-200 Hz) envelope over the whole session at the SWR site
    ('ca1-pyr 1'), and per unit the number of spikes at exactly 0.0 s and the first spike after 0.\"\"\"
    path, asset_id, kind, subject = row
    for k in range(3):
        try:
            f = J.open_asset(asset_id)
            meta = J.read_meta(f)
            ds = f["processing/ecephys/LFP/ElectricalSeries/data"]
            out = dict(path=path, kind=kind, subject=subject, session=meta["session_id"], dtype=str(ds.dtype),
                       unit=J._s(ds.attrs["unit"]), conversion=float(ds.attrs["conversion"]))
            lfp = ds[()]
            idx = f["units/spike_times_index"][()]
            st = f["units/spike_times"][()]
            f.close()
            break
        except Exception as e:
            if k == 2:
                return dict(path=path, error=repr(e))
            time.sleep(5)
    out["n"] = lfp.shape[0]
    out["lfp_min"], out["lfp_max"] = int(lfp.min()), int(lfp.max())
    at = (lfp == LIMITS[0]) | (lfp == LIMITS[1])
    out["samples_at_limits"] = int(at.sum())
    out["sites_at_limits"] = int(at.any(0).sum())
    del at
    sw = J.sites(meta["locations"])["swr"]
    out["ripple_env_mean"] = float(J.envelope(J.bandpass(lfp[:, sw[0]].astype(float), J.BANDS["ripple"])).mean()) if sw else np.nan
    del lfp
    lo, zeros, firsts, nonempty = 0, [], [], 0
    for hi in idx:
        s = st[lo:hi]
        lo = hi
        if len(s):
            nonempty += 1
            zeros.append(int((s == 0.0).sum()))
            pos = s[s > 0]
            firsts.append(float(pos.min()) if len(pos) else np.nan)
    out["units"] = len(idx)
    out["units_with_spikes"] = nonempty
    out["units_with_zero_spike"] = int(sum(z > 0 for z in zeros))
    out["zero_spikes"] = int(sum(zeros))
    out["first_positive_spike_median"] = float(np.nanmedian(firsts)) if firsts else np.nan
    out["first_positive_spike_min"] = float(np.nanmin(firsts)) if firsts else np.nan
    return out


assets = J.list_assets()
t = time.time()
with mp.get_context("fork").Pool(5) as pool:
    rows = pool.map(scan, list(assets[["path", "asset_id", "kind", "subject"]].itertuples(index=False, name=None)), chunksize=1)
D = pd.DataFrame(rows)
print(len(assets), "files read in", round((time.time() - t) / 60, 1), "min")"""))
c=code("""print("Files by kind:", D.kind.value_counts().to_dict())
print("Failed reads:", D["error"].notna().sum() if "error" in D else 0)
D = D[D["error"].isna()] if "error" in D else D
print("LFP dtype:", D.dtype.value_counts().to_dict(), "; unit attribute:", D.unit.value_counts().to_dict(),
      "; conversion:", D.conversion.value_counts().to_dict())
print("Samples per file:", D.n.min(), "to", D.n.max())
print("Units per file:", D.units.min(), "to", D.units.max(), "; with spikes:", D.units_with_spikes.min(), "to", D.units_with_spikes.max())
dup = D[D.session.duplicated(keep=False)]
print("Session ids deposited more than once:", dup[["path", "session"]].to_string(index=False) if len(dup) else "none")""")
c.metadata["tags"]=["sanity"]; cells.append(c)
cells.append(md("""## Earlier finding 4

> The scale of the LFP values is unclear. The unit attribute says microvolts, and the ripple-band
> envelope over rest (mean 68.8 file units over 311 home cage sessions) is close to Table S2's 72.39
> uV. But the SW amplitude in vehicle sessions is about 3000 file units against Table S4's 375 and
> 385 uV, the rest SG power matches Table S2 neither in file units nor scaled by 0.195, and values
> reach the int16 limits in 123 of 311 home cage sessions.

The unit and conversion of the LFP, the files whose LFP reaches the int16 limits, and the mean
ripple-band envelope at the SWR site over the whole session (not only rest, so somewhat larger than
the earlier value over rest), by kind of session. The SW amplitude and rest SG power are measured in
`reproduce_jones_2021.ipynb` (claim:fig3g-sw-amplitude-pv, claim:tables2-rest-sg-pv)."""))
c=code("""print("unit attribute:", D.unit.unique().tolist(), "; conversion:", D.conversion.unique().tolist(), "; dtype:", D.dtype.unique().tolist())
for kind, d in D.groupby("kind"):
    lim = d[(d.lfp_min <= LIMITS[0]) | (d.lfp_max >= LIMITS[1])]
    print(f"{kind}: {len(lim)} of {len(d)} files reach the int16 limits; samples at the limits per such file, median",
          int(lim.samples_at_limits.median()) if len(lim) else 0, "max", int(lim.samples_at_limits.max()) if len(lim) else 0,
          "; sites per such file, median", lim.sites_at_limits.median() if len(lim) else 0)
    print(f"   mean ripple-band envelope at the SWR site over the session (file units): median {d.ripple_env_mean.median():.1f},"
          f" quartiles {d.ripple_env_mean.quantile(0.25):.1f} to {d.ripple_env_mean.quantile(0.75):.1f}, mean over files {d.ripple_env_mean.mean():.1f}")
    print(f"   LFP range over files: {d.lfp_min.min()} to {d.lfp_max.max()}")""")
c.metadata["tags"]=["finding-earlier-4-lfp-scale"]; cells.append(c)
cells.append(md("""## Earlier finding 8

> Every unit's spike train begins with a spike at exactly 0.0 s (about 31 per session, one per site),
> which is not a recorded spike.

Per file, the units with a spike at exactly 0.0 s, and the first spike after 0 in each unit."""))
c=code("""d = D.assign(frac=D.units_with_zero_spike / D.units_with_spikes)
print("Files in which every unit with spikes has a spike at exactly 0.0 s:", int((d.frac == 1).sum()), "of", len(d))
print("Files with no such unit:", d[d.units_with_zero_spike == 0][["path", "units_with_spikes"]].to_string(index=False))
print("Spikes at 0.0 s per file: median", int(d.zero_spikes.median()), "range", int(d.zero_spikes.min()), "to", int(d.zero_spikes.max()),
      "; at most one per unit:", bool((d.zero_spikes == d.units_with_zero_spike).all()))
print("Units with spikes per file: median", int(d.units_with_spikes.median()))
print("First spike after 0 s in a unit (s), median over files of the per-file median:", round(d.first_positive_spike_median.median(), 3),
      "; smallest over all units and files:", round(d.first_positive_spike_min.min(), 6))""")
c.metadata["tags"]=["finding-earlier-8-zero-spikes"]; cells.append(c)
cells.append(md("""## Earlier finding 10

> Question for the authors. The dentate spike detection as the Methods describe it (peaks of the
> z-scored 5-100 Hz trace, amplitude to the nearest minimum, z-scored log amplitude above 0.75,
> length 5 to 25 ms) finds 8.58 events per second of rest, close to Table S4's rates of 9.18 and 8.45
> Hz. Table S4 gives the dentate spike amplitude in uV, where the Methods z-score the trace. On which
> trace and in which units was the amplitude measured?

This is a question about the paper's method, which the dataset cannot answer, so it is not checked
here. jones-2021-02 does not ask it."""))
cells.append(md("""## Earlier finding 14

> Question for the authors. Which tapers did the SWR-triggered spectrogram and coherence use (the
> Methods give the 100 ms window), and were vehicle epochs z-scored by their own statistics? Was
> instantaneous frequency during run pooled over the sites of a region, or taken at one site?

This is a question about the paper's method, which the dataset cannot answer, so it is not checked
here. jones-2021-02 took the tapers from the paper's code (tapers [3 5]) and asks a different
z-scoring question (its finding 10, part 3)."""))
cells.append(code('print("run time (min):", round((time.time() - T0) / 60, 1))'))
nb=nbf.v4.new_notebook(); nb.cells=cells
nb.metadata["kernelspec"]={"name":"python3","display_name":"Python 3","language":"python"}
nbf.write(nb,'earlier_findings.ipynb')
EOF
date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'nbformat'
Sat Dec 12 04:20:05 UTC 2026
```

**Agent calls Bash**

```bash
python -c "import nbformat; print(nbformat.__version__)"; which python
```

```
5.11.1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/mknb.py",
 "content": "import nbformat as nbf\n\nmd = nbf.v4.new_markdown_cell\ncode = nbf.v4.new_code_cell\ncells = []\ncells.append(md(\"\"\"# Earlier findings of jones-2021-01, checked on dandiset 000165, version 0.211118.1526\n\nPaper. Aery Jones EA, Rao A, Zilberter M, et al. (2021). Dentate gyrus and CA3 GABAergic interneurons\nbidirectionally modulate signatures of internal and external drive to CA1. Cell Reports 37, 110159.\n[doi:10.1016/j.celrep.2021.110159](https://doi.org/10.1016/j.celrep.2021.110159)\n\nDataset. [DANDI:000165, version 0.211118.1526](https://dandiarchive.org/dandiset/000165/0.211118.1526),\nthe version both jones-2021-01 and jones-2021-02 read. Files are streamed with the helpers of\n`interneurons.py`.\n\nThe reconcile run (docs/protocol.md, \"Repeat attempts\") checks here the findings of jones-2021-01\nthat jones-2021-02 did not report: 4 (the scale of the LFP), 8 (a spike at 0.0 s in every unit),\nand the questions 10 and 14. The other earlier findings are reported by jones-2021-02 and are not\nrepeated here. Every file is read once (LFP, units and metadata), five processes at a time.\"\"\"))\ncells.append(code(\"\"\"import multiprocessing as mp\nimport time\n\nimport numpy as np\nimport pandas as pd\n\nimport interneurons as J\n\npd.set_option(\"display.width\", 200)\nT0 = time.time()\nprint(\"dandiset\", J.DANDISET, \"version\", J.VERSION)\nLIMITS = (-32768, 32767)\n\n\ndef scan(row):\n    \\\"\\\"\\\"Per file: the LFP's dtype, unit and conversion, its extreme values and the samples at the int16\n    limits, the mean ripple-band (125-200 Hz) envelope over the whole session at the SWR site\n    ('ca1-pyr 1'), and per unit the number of spikes at exactly 0.0 s and the first spike after 0.\\\"\\\"\\\"\n    path, asset_id, kind, subject = row\n    for k in range(3):\n        try:\n            f = J.open_asset(asset_id)\n            meta = J.read_meta(f)\n            ds = f[\"processing/ecephys/LFP/ElectricalSeries/data\"]\n            out = dict(path=path, kind=kind, subject=subject, session=meta[\"session_id\"], dtype=str(ds.dtype),\n                       unit=J._s(ds.attrs[\"unit\"]), conversion=float(ds.attrs[\"conversion\"]))\n            lfp = ds[()]\n            idx = f[\"units/spike_times_index\"][()]\n            st = f[\"units/spike_times\"][()]\n            f.close()\n            break\n        except Exception as e:\n            if k == 2:\n                return dict(path=path, error=repr(e))\n            time.sleep(5)\n    out[\"n\"] = lfp.shape[0]\n    out[\"lfp_min\"], out[\"lfp_max\"] = int(lfp.min()), int(lfp.max())\n    at = (lfp == LIMITS[0]) | (lfp == LIMITS[1])\n    out[\"samples_at_limits\"] = int(at.sum())\n    out[\"sites_at_limits\"] = int(at.any(0).sum())\n    del at\n    sw = J.sites(meta[\"locations\"])[\"swr\"]\n    out[\"ripple_env_mean\"] = float(J.envelope(J.bandpass(lfp[:, sw[0]].astype(float), J.BANDS[\"ripple\"])).mean()) if sw else np.nan\n    del lfp\n    lo, zeros, firsts, nonempty = 0, [], [], 0\n    for hi in idx:\n        s = st[lo:hi]\n        lo = hi\n        if len(s):\n            nonempty += 1\n            zeros.append(int((s == 0.0).sum()))\n            pos = s[s > 0]\n            firsts.append(float(pos.min()) if len(pos) else np.nan)\n    out[\"units\"] = len(idx)\n    out[\"units_with_spikes\"] = nonempty\n    out[\"units_with_zero_spike\"] = int(sum(z > 0 for z in zeros))\n    out[\"zero_spikes\"] = int(sum(zeros))\n    out[\"first_positive_spike_median\"] = float(np.nanmedian(firsts)) if firsts else np.nan\n    out[\"first_positive_spike_min\"] = float(np.nanmin(firsts)) if firsts else np.nan\n    return out\n\n\nassets = J.list_assets()\nt = time.time()\nwith mp.get_context(\"fork\").Pool(5) as pool:\n    rows = pool.map(scan, list(assets[[\"path\", \"asset_id\", \"kind\", \"subject\"]].itertuples(index=False, name=None)), chunksize=1)\nD = pd.DataFrame(rows)\nprint(len(assets), \"files read in\", round((time.time() - t) / 60, 1), \"min\")\"\"\"))\nc = code(\"\"\"print(\"Files by kind:\", D.kind.value_counts().to_dict())\nprint(\"Failed reads:\", int(D[\"error\"].notna().sum()) if \"error\" in D else 0)\nD = D[D[\"error\"].isna()] if \"error\" in D else D\nprint(\"LFP dtype:\", D.dtype.value_counts().to_dict(), \"; unit attribute:\", D.unit.value_counts().to_dict(),\n      \"; conversion:\", D.conversion.value_counts().to_dict())\nprint(\"Samples per file:\", D.n.min(), \"to\", D.n.max())\nprint(\"Units per file:\", D.units.min(), \"to\", D.units.max(), \"; with spikes:\", D.units_with_spikes.min(), \"to\", D.units_with_spikes.max())\ndup = D[D.session.duplicated(keep=False)]\nprint(\"Session ids deposited more than once:\", dup[[\"path\", \"session\"]].to_string(index=False) if len(dup) else \"none\")\"\"\")\nc.metadata[\"tags\"] = [\"sanity\"]\ncells.append(c)\ncells.append(md(\"\"\"## Earlier finding 4\n\n> The scale of the LFP values is unclear. The unit attribute says microvolts, and the ripple-band\n> envelope over rest (mean 68.8 file units over 311 home cage sessions) is close to Table S2's 72.39\n> uV. But the SW amplitude in vehicle sessions is about 3000 file units against Table S4's 375 and\n> 385 uV, the rest SG power matches Table S2 neither in file units nor scaled by 0.195, and values\n> reach the int16 limits in 123 of 311 home cage sessions.\n\nThe unit and conversion of the LFP, the files whose LFP reaches the int16 limits, and the mean\nripple-band envelope at the SWR site over the whole session (not only rest, so somewhat larger than\nthe earlier value over rest), by kind of session. The SW amplitude and rest SG power are measured in\n`reproduce_jones_2021.ipynb` (claim:fig3g-sw-amplitude-pv, claim:tables2-rest-sg-pv).\"\"\"))\nc = code(\"\"\"print(\"unit attribute:\", D.unit.unique().tolist(), \"; conversion:\", D.conversion.unique().tolist(), \"; dtype:\", D.dtype.unique().tolist())\nfor kind, d in D.groupby(\"kind\"):\n    lim = d[(d.lfp_min <= LIMITS[0]) | (d.lfp_max >= LIMITS[1])]\n    print(f\"{kind}: {len(lim)} of {len(d)} files reach the int16 limits; samples at the limits per such file, median\",\n          int(lim.samples_at_limits.median()) if len(lim) else 0, \"max\", int(lim.samples_at_limits.max()) if len(lim) else 0,\n          \"; sites per such file, median\", lim.sites_at_limits.median() if len(lim) else 0)\n    print(f\"   mean ripple-band envelope at the SWR site over the session (file units): median {d.ripple_env_mean.median():.1f},\"\n          f\" quartiles {d.ripple_env_mean.quantile(0.25):.1f} to {d.ripple_env_mean.quantile(0.75):.1f}, mean over files {d.ripple_env_mean.mean():.1f}\")\n    print(f\"   LFP range over files: {d.lfp_min.min()} to {d.lfp_max.max()}\")\"\"\")\nc.metadata[\"tags\"] = [\"finding-earlier-4-lfp-scale\"]\ncells.append(c)\ncells.append(md(\"\"\"## Earlier finding 8\n\n> Every unit's spike train begins with a spike at exactly 0.0 s (about 31 per session, one per site),\n> which is not a recorded spike.\n\nPer file, the units with a spike at exactly 0.0 s, and the first spike after 0 in each unit.\"\"\"))\nc = code(\"\"\"d = D.assign(frac=D.units_with_zero_spike / D.units_with_spikes)\nprint(\"Files in which every unit with spikes has a spike at exactly 0.0 s:\", int((d.frac == 1).sum()), \"of\", len(d))\nprint(\"Files with no such unit:\", d[d.units_with_zero_spike == 0][[\"path\", \"units_with_spikes\"]].to_string(index=False))\nprint(\"Spikes at 0.0 s per file: median\", int(d.zero_spikes.median()), \"range\", int(d.zero_spikes.min()), \"to\", int(d.zero_spikes.max()),\n      \"; at most one per unit:\", bool((d.zero_spikes == d.units_with_zero_spike).all()))\nprint(\"Units with spikes per file: median\", int(d.units_with_spikes.median()))\nprint(\"First spike after 0 s in a unit (s), median over files of the per-file median:\", round(d.first_positive_spike_median.median(), 3),\n      \"; smallest over all units and files:\", round(d.first_positive_spike_min.min(), 6))\"\"\")\nc.metadata[\"tags\"] = [\"finding-earlier-8-zero-spikes\"]\ncells.append(c)\ncells.append(md(\"\"\"## Earlier finding 10\n\n> Question for the authors. The dentate spike detection as the Methods describe it (peaks of the\n> z-scored 5-100 Hz trace, amplitude to the nearest minimum, z-scored log amplitude above 0.75,\n> length 5 to 25 ms) finds 8.58 events per second of rest, close to Table S4's rates of 9.18 and 8.45\n> Hz. Table S4 gives the dentate spike amplitude in uV, where the Methods z-score the trace. On which\n> trace and in which units was the amplitude measured?\n\nThis is a question about the paper's method, which the dataset cannot answer, so it is not checked\nhere. jones-2021-02 does not ask it.\"\"\"))\ncells.append(md(\"\"\"## Earlier finding 14\n\n> Question for the authors. Which tapers did the SWR-triggered spectrogram and coherence use (the\n> Methods give the 100 ms window), and were vehicle epochs z-scored by their own statistics? Was\n> instantaneous frequency during run pooled over the sites of a region, or taken at one site?\n\nThis is a question about the paper's method, which the dataset cannot answer, so it is not checked\nhere. jones-2021-02 took the tapers from the paper's code (tapers [3 5]) and asks a different\nz-scoring question (its finding 10, part 3).\"\"\"))\ncells.append(code('print(\"run time (min):\", round((time.time() - T0) / 60, 1))'))\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/jones-2021/earlier_findings.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/mknb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python $TMPDIR/mknb.py && cd entries/jones-2021 && $TMPDIR/venv/bin/python - <<'EOF'
# quick subset test of the scan on 6 files
import json
nb=json.load(open('earlier_findings.ipynb'))
src=''.join(nb['cells'][1]['source']).replace('assets = J.list_assets()','assets = J.list_assets().iloc[[0,1,200,400,450,571]]')
exec(src)
for i in (2,4,6):
    exec(''.join(nb['cells'][i]['source']))
EOF
```

```
dandiset 000165 version 0.211118.1526
6 files read in 0.2 min
Files by kind: {'HomeCage': 4, 'LinearTrack': 2}
Failed reads: 0
LFP dtype: {'int16': 6} ; unit attribute: {'microvolts': 6} ; conversion: {1.0: 6}
Samples per file: 1495877 to 4093653
Units per file: 32 to 32 ; with spikes: 29 to 31
Session ids deposited more than once: none
unit attribute: ['microvolts'] ; conversion: [1.0] ; dtype: ['int16']
HomeCage: 1 of 4 files reach the int16 limits; samples at the limits per such file, median 116 max 116 ; sites per such file, median 10.0
   mean ripple-band envelope at the SWR site over the session (file units): median 64.3, quartiles 50.0 to 75.8, mean over files 61.5
   LFP range over files: -28119 to 32767
LinearTrack: 0 of 2 files reach the int16 limits; samples at the limits per such file, median 0 max 0 ; sites per such file, median 0
   mean ripple-band envelope at the SWR site over the session (file units): median 11.1, quartiles 10.7 to 11.4, mean over files 11.1
   LFP range over files: -5973 to 5721
Files in which every unit with spikes has a spike at exactly 0.0 s: 6 of 6
Files with no such unit: Empty DataFrame
Columns: [path, units_with_spikes]
Index: []
Spikes at 0.0 s per file: median 31 range 29 to 31 ; at most one per unit: True
[... 2 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/jones-2021/entry.yaml",
 "old_string": "  runtime_minutes: 55\nhelpers:",
 "new_string": "  runtime_minutes: 55\n- path: earlier_findings.ipynb\n  title: Earlier findings of jones-2021-01, checked on version 0.211118.1526\n  runtime_minutes: 10\nhelpers:"
}
```

```
The file entries/jones-2021/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  cp entries/jones-2021/requirements.lock.txt $TMPDIR/lock.bak; python tools/entry.py lock entries/jones-2021 2>&1 | tail -5; git diff --stat entries/jones-2021/requirements.lock.txt; python tools/entry.py check entries/jones-2021 2>&1 | tail -20
```

```
wrote jones-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py run entries/jones-2021 2>&1 | tail -20; date -u
```

```
Sat Dec 12 04:21:10 UTC 2026
Installed kernelspec registry-jones-2021 in executed/jones-2021/.venv/share/jupyter/kernels/registry-jones-2021
took 61 minutes; the limit is 60
FAIL  reproduce_jones_2021.ipynb  (3639 s)
pass  earlier_findings.ipynb  (741 s)
Sat Dec 12 05:34:13 UTC 2026
```

**Agent calls Bash**

```bash
cd  sed -n 426,436p docs/protocol.md; ls -la executed/jones-2021/
```

```
passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
total 440
drwxr-xr-x 3 runner runner   4096 Dec 12 05:34 .
drwxr-xr-x 3 runner runner   4096 Dec 12 04:21 ..
drwxr-xr-x 5 runner runner   4096 Dec 12 04:21 .venv
-rw-r--r-- 1 runner runner  15534 Dec 12 05:34 earlier_findings.ipynb
-rw-r--r-- 1 runner runner 417399 Dec 12 05:21 reproduce_jones_2021.ipynb
-rw-r--r-- 1 runner runner    301 Dec 12 05:34 result.json
```

**Agent calls Bash**

```bash
cd  cat executed/jones-2021/result.json; python - <<'EOF'
import json
nb=json.load(open('executed/jones-2021/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        print('---', c['metadata'].get('tags'))
        for o in c.get('outputs',[]):
            print(''.join(o.get('text',''))+''.join(o.get('data',{}).get('text/plain','')), o.get('ename',''))
EOF
```

```
{
 "entry": "jones-2021",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_jones_2021.ipynb",
   "ok": false,
   "seconds": 3639,
   "error": "took 61 minutes; the limit is 60"
  },
  {
   "notebook": "earlier_findings.ipynb",
   "ok": true,
   "seconds": 741,
   "error": null
  }
 ]
}
--- None
dandiset 000165 version 0.211118.1526
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper/ 2>/dev/null | head; grep -rl "72.39" paper/ claims/jones-2021.yaml 2>/dev/null | head; grep -n "375\|357\|416" claims/jones-2021.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "72.39" paper/*.txt | head -3; pdftotext paper/10.1016-j.celrep.2021.110159.supp.pdf $TMPDIR/supp.txt 2>&1 | head -2; grep -n -i "SW amplitude\|sharp.wave amp\|72.39" $TMPDIR/supp.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "Table S[0-9]" paper/*.txt | sed -n 1,60p | cut -c1-120; grep -n -B3 -A3 "^375\|^385\|^357\|^416" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/jones-2021/reproduce_jones_2021.ipynb'))
for c in nb['cells']:
    t=c.get('metadata',{}).get('tags') or []
    if any(x in t for x in ['claim:fig3g-sw-amplitude-pv','claim:tables2-rest-sg-pv']):
        print('---',t)
        for o in c.get('outputs',[]):
            s=''.join(o.get('text',''))+''.join(o.get('data',{}).get('text/plain',''))
            print(s[-2500:])
EOF
```

```
--- ['claim:fig3g-sw-amplitude-pv']
0  True 3423.047653 4031.376007  71430        6
 sw_amp PV vs SST       a True -0.096500 21.851817 9.360663e-03 False         NaN         NaN 136971       11
 sw_amp PV vs SST       b True -0.096500 21.851817 9.360663e-03 False         NaN         NaN 136971       11
 sw_amp       SST       a True  0.068125 18.274650 1.915051e-05  True 3047.084779 3298.636587  65541        5
 sw_amp       SST       b True  0.068125 18.274650 1.915051e-05  True 3047.084779 3298.636587  65541        5
fig3g-sw-amplitude-pv, cohort 2, dates in order: reading (a) partially_reproduced; reading (b) partially_reproduced

cohort 2, sessions 1 to 6:
feature      test reading  log      coef      stat            p  sig    veh_mean    cno_mean      N  animals
 sw_amp        PV       a True  0.191048 49.778203 1.736641e-12 True 3373.434441 4073.500372  73323        7
 sw_amp        PV       b True  0.191048 49.778203 1.736641e-12 True 3373.434441 4073.500372  73323        7
 sw_amp PV vs SST       a True -0.124674 26.168964 1.916881e-03 True         NaN         NaN 161352       15
 sw_amp PV vs SST       b True -0.124674 26.168964 1.916881e-03 True         NaN         NaN 161352       15
 sw_amp       SST       a True  0.066375 18.492533 1.707546e-05 True 3069.395141 3285.349775  88029        8
 sw_amp       SST       b True  0.066375 18.492533 1.707546e-05 True 3069.395141 3285.349775  88029        8
fig3g-sw-amplitude-pv, cohort 2, sessions 1 to 6: reading (a) partially_reproduced; reading (b) partially_reproduced

cohort 2, whole session:
feature      test reading  log      coef      stat            p   sig    veh_mean    cno_mean      N  animals
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^[a-z_]*:" attempts/jones-2021-02.yaml; grep -n "^- kind\|^  - kind" attempts/jones-2021-02.yaml | tail -3; tail -30 attempts/jones-2021-02.yaml
```

```
1:schema_version: 3
2:id: jones-2021-02
3:datasets:
9:paper: doi:10.1016/j.celrep.2021.110159
10:date: '2026-12-11'
11:entry: jones-2021
12:provenance:
23:inputs:
27:outcomes:
589:findings:
697:verifications:
671:- kind: code_mismatch
676:- kind: methods_unavailable
685:- kind: metadata_error
    outcome: not_reproduced
    reason: I agree with every other outcome.
    response: No change.
  - claim: sex-stratified-effects
    agrees: true
    outcome: blocked
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 640,697p attempts/jones-2021-02.yaml; grep -n "found:\|on_prompt" schemas/attempt.schema.json | head; grep -h -B2 -A12 "found: on_prompt" attempts/asari-2009-02.yaml | head -30
```

```
statement: Every session description says the recording started 1 hour after CNO injection, including the 272
    sessions whose pharmacology field says Vehicle.
- kind: metadata_error
  about: data
  severity: major
  notebook: reproduce_jones_2021.ipynb
  output: sanity
  statement: Position and LFP may not share a clock. The position track ends up to 2160 s before or 1229 s after
    the LFP (36 sessions more than 5 s after, 8 more than 5 s before). In track sessions CA1 theta amplitude follows
    speed best at a lag of -1.7 s (median; 10% to 90% from -5.6 to 23.4 s), within 1 s in only 36 of 170 sessions.
    This check is consistent with offsets but does not prove them, as theta and speed need not peak together. In
    home cage sessions the same check finds |lag| <= 1 s in 93 of 402 (a weak check, as the mice move little). LFP
    time outside the position span (up to 36 min in a session) is treated as neither rest nor run. In cohort 2 home
    cage sessions rest covers 8803 of 9471 minutes, and the six SWR features computed over the whole session, which
    does not use position, give the same outcomes as in rest (output claim:fig3d-swr-chains and the other SWR claims).
- kind: metadata_insufficient
  about: data
  severity: minor
  notebook: reproduce_jones_2021.ipynb
  output: sanity
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls papers/author-notes/ 2>/dev/null | grep -i jones; sed -n 345,400p tools/entry.py
```

```
key = paper_records.key_of_doi(attempt["paper"])
            there = [n["issue"] for n in (author_notes.load(key) if key else []) if str(n["date"]) <= str(attempt.get("date"))]
            named = (attempt.get("provenance") or {}).get("author_notes") or []
            for issue in named:
                if issue not in there:
                    report.error(where, f"`provenance: author_notes` names {issue}, which is not a note in "
                                        f"papers/author-notes/{key}.yaml")
            if there and not named:
                report.error(where, f"the paper's authors had sent notes (papers/author-notes/{key}.yaml) when this "
                                    "attempt was made; list those it used under `provenance: author_notes`")
        for n, f in enumerate(attempt.get("findings") or [], 1):
            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
                                                                   "paper_inconsistency") else "data")
            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
                                    f"(`datasets:`, from {', '.join(used)})")
            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
            # the attempt record). Earlier attempts were not asked.
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='/tmp/claude-1001/mknb.py'
s=open(p).read()
s=s.replace("""that jones-2021-02 did not report: 4 (the scale of the LFP), 8 (a spike at 0.0 s in every unit),
and the questions 10 and 14.""","""that jones-2021-02 did not report: 4 (the scale of the LFP), 8 (a spike at 0.0 s in every unit),
the questions 10 and 14, and 13, a check that passed.""")
s=s.replace("""cells.append(md(\"\"\"## Earlier finding 14""","""cells.append(md(\"\"\"## Earlier finding 13

> On the linear track, position and LFP agree to within about 2 s: the log theta/delta power ratio
> correlates with speed at zero lag (mean r 0.134, positive in 141 of 170 sessions) and not with speed
> shifted by 30 s or more (mean 0.009). The sub-second spike offset found in the home cage could be
> checked on the track in only 24 of 170 sessions, those with a clear CA1 MUA peak around SWRs in
> still periods (median lag -0.245 s).

This records a check that passed, not a problem, so it is not checked again here. jones-2021-02
checks the same two clocks in `reproduce_jones_2021.ipynb` (cells tagged `sanity` and
`finding-mua-clock`): its finding 1 says the spike offset is not established on the track (22 of 170
sessions with a clear peak), and its finding 6 reports position and LFP clocks that may differ.\"\"\"))
cells.append(md(\"\"\"## Earlier finding 14""")
open(p,'w').write(s)
EOF
python $TMPDIR/mknb.py; grep -c "Earlier finding" entries/jones-2021/earlier_findings.ipynb
```

```
6
```

**Agent calls Bash**

```bash
cd  grep -o '"finding-[a-z0-9-]*"' entries/jones-2021/reproduce_jones_2021.ipynb | sort -u; date -u
```

```
"finding-cohort3-order"
"finding-duplicate-session"
"finding-mua-clock"
"finding-no-vehicle-sessions"
"finding-session-dates"
"finding-session-description"
Sat Dec 12 05:36:01 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/new_findings.yaml",
 "content": "- kind: other\n  about: data\n  severity: major\n  notebook: earlier_findings.ipynb\n  output: finding-earlier-4-lfp-scale\n  statement: The scale of the LFP is unclear. Every file stores the LFP as int16 with unit microvolts and conversion\n    1.0. In home cage sessions the mean ripple-band (125-200 Hz) envelope at the SWR site is 60.9 file units (median\n    over 402 files), close to Table S2's 72.39 uV, but the SW amplitude in vehicle sessions is about 3000 file units\n    (3372.0 PV-Cre, 3028.5 SST-Cre) against Table S4's 375.21 and 384.95 uV, rest SG power in PV-Cre CA1 is 129656.22\n    (squared envelope) or 3654.23 (multitaper) against Table S2's 109.51 uV2 (reproduce_jones_2021.ipynb, outputs\n    claim:fig3g-sw-amplitude-pv and claim:tables2-rest-sg-pv), and the LFP reaches the int16 limits in 135 of 402\n    files. In track sessions the same envelope is 11.6 file units (median over 170 files) and no file reaches the\n    limits, so the two kinds of session may not share a scale.\n  found: on_prompt\n- kind: format_error\n  about: data\n  severity: minor\n  notebook: earlier_findings.ipynb\n  output: finding-earlier-8-zero-spikes\n  statement: In all 572 files every unit with spikes has a spike at exactly 0.0 s (median 31 per file, one per site),\n    and the next spike of a unit comes a median 0.817 s later. These spikes are not recorded spikes; an analysis of\n    spike counts near the start of a session, or of first-spike times, has to drop them.\n  found: on_prompt\n"
}
```

```
File created successfully at: /tmp/claude-1001/new_findings.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='/tmp/claude-1001/new_findings.yaml'
s=open(p).read()
s=s.replace("""  statement: In all 572 files every unit with spikes has a spike at exactly 0.0 s (median 31 per file, one per site),
    and the next spike of a unit comes a median 0.817 s later. These spikes are not recorded spikes; an analysis of
    spike counts near the start of a session, or of first-spike times, has to drop them.""","""  statement: In all 572 files every unit with spikes has a spike at exactly 0.0 s (median 31 per file), and the next
    spike of a unit comes a median 0.817 s later. A spike at the same instant on every site is not plausible as a
    recorded spike; an analysis of spike counts at the start of a session, or of first-spike times, has to drop
    them.""")
open(p,'w').write(s)
EOF
grep -n "one per site\|plausible" $TMPDIR/new_findings.yaml
```

```
21:    spike of a unit comes a median 0.817 s later. A spike at the same instant on every site is not plausible as a
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/recon.yaml",
 "content": "reconciliation:\n  earlier: jones-2021-01\n  date: '2026-12-12'\n  blind: true\n  findings:\n  - finding: 1\n    status: still_present\n    now: 1\n    note: Finding 1 of jones-2021-02 reports the same session-specific offset of the MUA spike times from the LFP in\n      home cage sessions (median lag -122 ms, 286 of 316 sessions beyond 20 ms), and the same effect on CA1 MUA during\n      SWRs (0.44 SD as deposited and 2.01 after the shift, against 0.39 and 1.73 earlier).\n  - finding: 2\n    status: still_present\n    now: 3\n    note: Finding 3 names the same four mice (Beverly and Worf, PV-Cre; Picard and Riker, SST-Cre) with only sessions\n      8, 9, 10, 12, 15, 16 and 17, all labelled CNO.\n  - finding: 3\n    status: still_present\n    now: 4\n    note: Finding 4 reports the same cohort 3 order, vehicle in sessions 1 to 3 and CNO in 4 to 6 on the track and\n      in the home cage, and empty-vector mice that change with the label (11 significant effects, against 4 rest and\n      9 run features earlier).\n  - finding: 4\n    status: still_present\n    now: 12\n    note: jones-2021-02 did not report it. earlier_findings.ipynb (finding-earlier-4-lfp-scale) shows unit microvolts\n      and conversion 1.0 in all 572 files, the int16 limits reached in 135 of 402 home cage files, and a mean ripple-band\n      envelope of 60.9 file units at home cage SWR sites against 11.6 on the track; jones-2021-02's own outputs give\n      SW amplitudes of about 3000 file units and rest SG power of 129656.22 or 3654.23 against 109.51 uV2.\n  - finding: 5\n    status: still_present\n    now: 4\n    note: Finding 4 reports that 146 of the 170 track sessions share the start date 2018-07-11, across mice and session\n      numbers, so the start times cannot order them; this is the same field of the same files.\n  - finding: 6\n    status: still_present\n    now: 2\n    note: Finding 2 reports the same two Chakotay01 home cage files, with identical LFP samples on all 32 sites and\n      identical spike times (174198 spikes); earlier_findings.ipynb also reads the session id Chakotay01_HomeCage in\n      both.\n  - finding: 7\n    status: still_present\n    now: 8\n    note: Finding 8 reports cohort 3 home cage and track sessions of about 25 min against the paper's 60 and 30 min;\n      the 7 home cage sessions of most cohort 1 and 2 mice, against the paper's 6, are in finding 3.\n  - finding: 8\n    status: still_present\n    now: 13\n    note: jones-2021-02's finding 1 notes only that the first spike of a session is at 0. earlier_findings.ipynb (finding-earlier-8-zero-spikes)\n      finds a spike at exactly 0.0 s in every unit with spikes in all 572 files (median 31 per file), with the next\n      spike of a unit a median 0.817 s later.\n  - finding: 9\n    status: still_present\n    now: 7\n    note: Finding 7 reports that nothing in the files describes the 'mua' tag, and finding 5 the vehicle sessions whose\n      description says the recording started 1 hour after CNO injection; the 'ca1-pyr 1' and 'dg-val gc' tokens are\n      read by jones-2021-02 without a finding.\n  - finding: 10\n    status: not_checked\n    note: It asks the paper's authors in which units the dentate spike amplitude of Table S4 was measured, which the\n      data cannot answer; jones-2021-02 does not ask it (earlier_findings.ipynb, earlier finding 10).\n  - finding: 11\n    status: still_present\n    now: 10\n    note: Finding 10 asks the same question about which features were logged (part 4, the threshold for right-skewed\n      errors) and asks about the SWR threshold (part 2); how SWR start and end were defined is not asked again.\n  - finding: 12\n    status: still_present\n    now: 1\n    note: Finding 1 reports the same offset of the spike times from the LFP. It does not ask which alignment the paper's\n      analysis used, but the problem the question rests on is the same.\n  - finding: 13\n    status: not_checked\n    note: It records a check that passed (rated none in the findings review), so it was not repeated; the limit it\n      gives, a spike offset checkable in only 24 of 170 track sessions, is in finding 1 of jones-2021-02 (22 of 170),\n      and its finding 6 reads the track's position and LFP clocks as possibly offset (median lag -1.7 s, within 1 s\n      in 36 of 170).\n  - finding: 14\n    status: not_checked\n    note: It asks the paper's authors about the tapers, the z-scoring of vehicle epochs and the sites used for instantaneous\n      frequency, which the data cannot answer; jones-2021-02 took the tapers from the paper's code (tapers [3 5]) and\n      asks a different z-scoring question (finding 10, part 3).\n  outcomes:\n  - claim: fig2ef-csd-sr\n    earlier: not_reproduced\n    cause: reading\n    choice: Whether the 100 ms CSD window after SWR onset starts at the SWR's start boundary, where the envelope first\n      crosses its mean (jones-2021-01), or at the 3 SD threshold crossing that detects it, as the paper's RTCSD.m does\n      (jones-2021-02).\n    note: Both use the 5 PV-Cre and 4 SST-Cre mice of cohort 1 and the same (a + 2b + c)/4 smoothing. The SST-Cre sink\n      increase has p = 0.015 in jones-2021-01 (jones2021.py, process_csd, window lfp[a:a + SWR_WIN] from the event start)\n      and p = 0.0010 in jones-2021-02 (interneurons.py, _rest, window lfp[a:a + 100] from the threshold crossing), while\n      the SST-Cre source fails Holm in both (0.0078, 0.0030), so three of four effects hold only in the later attempt.\n      The ripple filters also differ (equiripple against Butterworth), and no run separated the two causes.\n    confidence: medium\n  - claim: fig3d-swr-chains\n    earlier: not_reproduced\n    cause: data_used\n    note: jones-2021-02 judged the rest claims on cohort 2 alone (7 PV-Cre, 8 SST-Cre), leaving out cohort 3 because\n      its vehicle sessions all precede its CNO sessions, and there both decreases pass Holm (PV p = 8.1e-07, SST p\n      = 6.3e-06). On all mice it gets PV p = 0.016 and SST p = 0.042, not_reproduced, as jones-2021-01 did on cohorts\n      2 and 3 (PV p = 0.48, SST p = 0.0064).\n    confidence: high\n  - claim: fig3e-swr-length-sst\n    earlier: not_reproduced\n    cause: data_used\n    note: On cohort 2, which jones-2021-02 judged, the SST-Cre lengthening passes Holm (p = 0.00012) and the genotype\n      test does not (p = 0.034), a partial outcome. On all mice jones-2021-02 gets SST p = 0.0034 and a significant\n      PV-Cre decrease (p = 0.00042), not_reproduced, the outcome jones-2021-01 had on cohorts 2 and 3 (SST p = 0.011).\n    confidence: high\n  - claim: fig3g-sw-amplitude-pv\n    earlier: not_reproduced\n    cause: label\n    note: Both attempts find the same pattern, PV-Cre amplitude up (p = 7.8e-08 earlier, 5.6e-13 on cohort 2), SST-Cre\n      amplitude also up significantly (p = 0.00207, 0.00042) and the genotype test not significant (p = 0.53, 0.0032\n      short of Holm); jones-2021-02 on all mice gives the same. The criterion names no partial outcome; jones-2021-01\n      called this not_reproduced, and jones-2021-02's rule_sw (cell claim:fig3g-sw-amplitude-pv) calls any significant\n      PV-Cre increase partially_reproduced.\n    confidence: high\n  - claim: figs2a-swr-size-pv\n    earlier: reproduced\n    cause: data_used\n    note: jones-2021-01 on cohorts 2 and 3 finds the PV-Cre decrease significant (-0.42 SD, p = 2.1e-05), and jones-2021-02\n      finds the same on all mice (7.85 to 7.29 SD, p = 1.7e-05). On cohort 2 alone, which jones-2021-02 judged, the\n      decrease is 7.59 to 7.27 SD with p = 0.026, short of Holm.\n    confidence: high\n  - claim: tables2-rest-sg-pv\n    earlier: partially_reproduced\n    cause: label\n    note: On all mice both attempts find the PV-Cre parts holding (CA1 mean p = 0.0005, SD up in CA1, CA3 and DG) and\n      SST-Cre baseline SG falling in CA3 and DG; jones-2021-01 called that partially_reproduced, while jones-2021-02's\n      cell claim:tables2-rest-sg-pv gives this criterion, which names no partial outcome, only reproduced or not_reproduced.\n      On cohort 2, which jones-2021-02 judged, the PV-Cre CA1 increase also fails (p = 0.057 and 0.056).\n    confidence: medium\n  - claim: fig4d-swr-sg-power-pv\n    earlier: not_reproduced\n    cause: data_used\n    note: On cohort 2 jones-2021-02 finds PV-Cre CA1 and CA3 up, SST-Cre CA1 not significant (p = 0.031) and the CA1\n      genotype test significant (p = 0.00021), a partial outcome. On all mice it finds SST-Cre CA1 up (p = 0.0010) and\n      genotype p = 0.73, not_reproduced, as jones-2021-01 had on cohorts 2 and 3 (genotype p = 0.11), where cohort 3\n      CNO sessions are z-scored by a vehicle session 16 to 20 days earlier.\n    confidence: high\n  - claim: fig5b-mua-run\n    earlier: not_reproduced\n    cause: label\n    note: Both attempts tested the cohort 3 track sessions, whose vehicle sessions all precede the CNO sessions. jones-2021-01\n      took the labels as given (CA1 unchanged, CA3 and DG not up), and jones-2021-02 blocked the claim as metadata_insufficient\n      because the contrast is confounded with session order, while its notebook gives not_reproduced on the deposited\n      labels.\n    supports: blocked\n    confidence: high\n  - claim: fig5d-sg-power-run\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (five of nine parts, PV-Cre CA1 p = 0.71),\n      and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: fig5e-sg-coherence-run\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (CA1-CA3 SG coherence down with PV+ suppression,\n      p = 0.0024), and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced on the deposited\n      labels.\n    supports: blocked\n    confidence: high\n  - claim: fig5f-sg-frequency-pv\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (PV-Cre CA1 p = 0.44), and jones-2021-02\n      blocked the claim for the confound, its notebook giving not_reproduced on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: fig5g-sg-theta-modulation\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (PV-Cre decreases in CA3 and DG, p = 0.018\n      and 0.00098), and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced on the deposited\n      labels.\n    supports: blocked\n    confidence: high\n  - claim: fig6b-fg-power-sst\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (SST-Cre CA1 p = 0.080, DG down p = 1.1e-05),\n      and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: figs4e-sg-fg-inverse\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast, with the same numbers. jones-2021-01 found SG and FG power changes positively correlated\n      (CA3 r = 0.92, DG r = 0.81) and jones-2021-02 the same on the deposited labels (CA3 r = 0.92, DG r = 0.83), but\n      blocked the claim for the confound.\n    supports: blocked\n    confidence: high\n  - claim: fig6e-sg-fg-ratio\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (PV-Cre CA1 p = 0.32, genotype tests p =\n      0.17, 0.040, 0.051), and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced on\n      the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: fig6f-fg-coherence-unchanged\n    earlier: reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (no FG coherence effect, p 0.20 to 0.50),\n      and jones-2021-02 blocked the claim for the confound, its notebook giving reproduced on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: fig6g-fg-frequency-sst\n    earlier: partially_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (SST-Cre up in CA3 and DG, not CA1), and\n      jones-2021-02 blocked the claim for the confound, its notebook giving partially_reproduced on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: fig6h-fg-theta-modulation-sst\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (SST-Cre CA1 p = 0.085), and jones-2021-02\n      blocked the claim for the confound, its notebook giving not_reproduced on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: figs4h-fg-theta-modulation-pv\n    earlier: partially_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (PV-Cre DG down p = 2.1e-06, CA3 p = 0.0098),\n      and jones-2021-02 blocked the claim for the confound, its notebook giving partially_reproduced on the deposited\n      labels.\n    supports: blocked\n    confidence: high\n  - claim: figs5-theta-power-ca1\n    earlier: not_reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (CA1 theta power not up, PV-Cre p = 0.34,\n      SST-Cre p = 0.80), and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced on\n      the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: figs5-theta-coherence-frequency\n    earlier: reproduced\n    cause: label\n    note: The same cohort 3 contrast. jones-2021-01 took the labels as given (PV-Cre DG theta frequency up, p = 0.00049,\n      on the pooled reading it assumed), and jones-2021-02 blocked the claim for the confound, its notebook giving reproduced\n      on the deposited labels.\n    supports: blocked\n    confidence: high\n  - claim: figs6-double-like-pv\n    earlier: not_reproduced\n    cause: label\n    note: The claimed exceptions, SG theta modulation in CA3 and DG, are run features of cohort 3. jones-2021-01 took\n      the labels as given (p = 0.60 and 0.52), and jones-2021-02 blocked the claim for the confound, its notebook giving\n      not_reproduced on the deposited labels.\n    confidence: high\n  - claim: figs6-double-unlike-sst\n    earlier: not_reproduced\n    cause: label\n    note: Five of the eight SST vs P/S tests are run features of cohort 3. jones-2021-01 took the labels as given (none\n      of the eight significant), and jones-2021-02 blocked the claim for the confound, its notebook giving not_reproduced\n      on the deposited labels; the three rest tests fail in both (SW amplitude p = 0.68 and 0.65).\n    confidence: high\n  - claim: figs6-empty-vector-control\n    earlier: not_reproduced\n    cause: label\n    note: All 8 empty-vector mice are in cohort 3. Both attempts find them changing with the label (4 rest and 9 run\n      features in jones-2021-01, 11 of 58 tests in jones-2021-02); jones-2021-01 recorded this as not_reproduced, and\n      jones-2021-02 took it as evidence of the confound and blocked the claim.\n    supports: blocked\n    confidence: high\n  - claim: running-speed-unchanged\n    earlier: not_reproduced\n    cause: label\n    note: Both find run speed higher on CNO days (4.70 against 5.24 cm/s, p = 0.012; 4.71 against 5.12 cm/s, p = 0.042)\n      in cohort 3 track mice. jones-2021-01 took the labels as given, also showing speed rising across the three vehicle\n      sessions before any CNO session, and jones-2021-02 blocked the claim for the confound.\n    supports: blocked\n    confidence: high\n  - claim: tables4-genotype-baseline\n    earlier: reproduced\n    cause: reading\n    choice: Whether a region's SG frequency comes from the interpeak intervals pooled over all its sites (jones-2021-01)\n      or from one site per region, the highest-MUA cell-layer site (jones-2021-02).\n    note: Both use the vehicle track sessions of 8 PV-Cre and 7 SST-Cre mice, with all eight means within tolerance.\n      Pooled, jones-2021-01 finds all four tests significant (CA3 SG frequency p = 0.00056); with one site jones-2021-02\n      finds CA3 SG frequency p = 0.0027, short of Holm, and jones-2021-01's own one-site variant gives CA3 p = 0.31 untransformed\n      and 0.00052 logged. jones-2021-02 also fits a random intercept only.\n    confidence: medium\n  - claim: sex-stratified-effects\n    earlier: not_reproduced\n    cause: label\n    note: Seven of the eight named exceptions are run features of cohort 3. jones-2021-01 took the labels as given (no\n      named exception significant), and jones-2021-02 blocked the claim for the confound, its notebook finding none of\n      the eight in the stated direction on the deposited labels; the rest exception fails in both (SST-Cre SW amplitude\n      p = 0.40 and 0.11).\n    confidence: high\n  protocol: The earlier attempt was made under pilot-14 and this one under pilot-20. docs/pilot-notes.md has no headings\n    for pilot-15 to pilot-20, so the changes are read from docs/protocol.md and tools/entry.py. From pilot-15 a finding\n    of kind other or selection_undocumented says whether it is about the data or the paper; from pilot-17 an attempt\n    names the notes from the paper's authors it used (jones-2021 has none); from pilot-18 the attempt rates each finding\n    about the data (the earlier findings were rated later, under findings_review); from pilot-19 a critical or major\n    finding names the notebook cell that shows it; and from pilot-20 a check that passed is not a finding, so the earlier\n    finding 13, rated none, has no counterpart. These changes shape the findings, not the outcomes; the claims file\n    is the one written on 2026-11-10 for both, and no outcome that differs here comes from the protocol.\n"
}
```

```
File created successfully at: /tmp/claude-1001/recon.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml,re
p='attempts/jones-2021-02.yaml'
s=open(p).read()
nf=open('/tmp/claude-1001/new_findings.yaml').read()
rc=open('/tmp/claude-1001/recon.yaml').read()
assert s.count('\nverifications:\n')==1
s=s.replace('\nverifications:\n','\n'+nf+'verifications:\n')
if not s.endswith('\n'): s+='\n'
s+=rc
open(p,'w').write(s)
d=yaml.safe_load(open(p))
print(len(d['findings']), d['findings'][11]['found'], d['findings'][12]['output'])
r=d['reconciliation']; print(len(r['findings']), len(r['outcomes']))
# checks
a=yaml.safe_load(open('attempts/jones-2021-01.yaml'))
A={o['claim']:o['outcome'] for o in a['outcomes']}; B={o['claim']:o['outcome'] for o in d['outcomes']}
diff=[k for k in B if k in A and A[k]!=B[k]]
print(sorted(diff)==sorted(o['claim'] for o in r['outcomes']), all(A[o['claim']]==o['earlier'] for o in r['outcomes']))
for line in (nf+rc).splitlines():
    body=line.split(':',1)[1] if re.match(r'\s*-?\s*[a-z_]+:',line) else line
    if ': ' in body or '—' in line or 'rather' in line: print('BAD',line)
EOF
```

```
13 on_prompt finding-earlier-8-zero-spikes
14 27
True True
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/jones-2021 2>&1 | tail -15; git status --short; git diff --stat
```

```
0 error(s)
 M attempts/jones-2021-02.yaml
 M entries/jones-2021/entry.yaml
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
?? earlier-entry/
?? entries/jones-2021/earlier_findings.ipynb
?? scripts
 attempts/jones-2021-02.yaml   | 329 ++++++++++++++++++++++++++++++++++++++++++
 entries/jones-2021/entry.yaml |   3 +
 2 files changed, 332 insertions(+)
```

**Agent calls Bash**

```bash
cd  ls -la .bashrc .bash_profile .gitconfig .profile .ripgreprc .zprofile .zshrc .mcp.json; ls -la .idea .vscode scripts | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 04:02 scripts
```

**Agent**

I've written the reconciliation and `python tools/entry.py check entries/jones-2021` passes with 0 errors. One problem: in my run of the entry, the blind attempt's main notebook `reproduce_jones_2021.ipynb` ran to the end but took 61 minutes (3639 s), over the 60-minute limit, so the run marked it FAIL. I didn't change that notebook, since it belongs to the blind attempt. The new `earlier_findings.ipynb` passed (741 s). After that run I added one markdown-only section (for earlier finding 13), which doesn't change any output. Nothing is committed.

**1. Blind:** yes (`blind: true`). The audit printed five lines. Three point to the protocol's pilot-notes link, one is the clone of the paper's own code repository, and one is the runner URL in the record the author wrote. None shows any earlier attempt's results.

**2. Earlier findings** (both attempts read the same version, 0.211118.1526, so nothing could have been fixed):

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | MUA spike times on a different clock from the LFP | still_present | 1 |
| 2 | Four mice have only CNO sessions | still_present | 3 |
| 3 | Cohort 3 has all vehicle sessions before CNO | still_present | 4 |
| 4 | LFP scale unclear | still_present (checked here, added with `found: on_prompt`) | 12 |
| 5 | Track session start times | still_present | 4 |
| 6 | Chakotay01 deposited twice | still_present | 2 |
| 7 | Session lengths and counts differ from the paper | still_present | 8 |
| 8 | A spike at exactly 0.0 s in every unit | still_present (checked here, added with `found: on_prompt`) | 13 |
| 9 | Undocumented electrode label tokens and session description | still_present | 7 (finding 5 covers the description) |
| 10 | Question on dentate spike amplitude units | not_checked: a question the data can't answer | |
| 11 | Question on which features were logged | still_present | 10 |
| 12 | Question on clock alignment | still_present | 1 |
| 13 | A check that passed (rated none) | not_checked: not a problem | |
| 14 | Question on tapers and z-scoring | not_checked: a question the data can't answer | |

What the new checks showed:
- **Finding 4:** every one of the 572 files says microvolts with conversion 1.0. The LFP hits the int16 limits in 135 of 402 home cage files. The ripple-band envelope is 60.9 file units in the home cage but 11.6 on the track. I rated it major.
- **Finding 8:** every unit with spikes, in all 572 files, has a spike at exactly 0.0 s. I rated it minor.

**3. New findings of jones-2021-02:** 6, 9 and 11.

**4. Outcomes that changed** (27 claims):
- **Different mice, `data_used`** (fig3d, fig3e, figs2a, fig4d): jones-2021-02 judged the rest claims on cohort 2 only. Its own all-mice numbers give the earlier outcome in each case.
- **Same numbers, criterion applied differently, `label`:**
  - fig3g: same pattern in both, but the later notebook's rule turns any significant PV-Cre increase into a partial result, though the criterion names no partial outcome.
  - tables2-rest-sg-pv: the earlier attempt called the same all-mice pattern partial; the later one allows only reproduced or not reproduced.
  - The 19 run and figs6/sex claims: both attempts saw the same cohort 3 confound. jones-2021-01 tested on the labels; jones-2021-02 blocked them, though its notebook gives the earlier outcomes on the labels. For 15 of them I set `supports: blocked`.
- **Different defensible method choice, `reading`:**
  - fig2ef-csd-sr: the CSD window starts at the SWR's start boundary in one attempt and at the threshold crossing in the other. Medium confidence, because the filters also differ.
  - tables4-genotype-baseline: SG frequency from peaks pooled over a region's sites versus one site per region. Medium confidence.
- No errors found in either attempt's code.

**5. What didn't fit the protocol:**
- `docs/pilot-notes.md` has no headings after pilot-14, so I described pilot-15 to pilot-20 from `docs/protocol.md` and `tools/entry.py`. None of those changes explains a changed outcome.
- The main notebook's 61-minute run is over the 60-minute author limit, though under the 80 minutes the pull request's checks allow.
- Within jones-2021-02, the partial-outcome rule isn't applied consistently: fig3g gets a partial result although its criterion names none, while tables2 is refused one for that same reason.

## End of run

64 turns, 83 minutes, $4.90 at API prices, result: success.
