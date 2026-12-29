# yang-2019 · author-revise-2 · run 49582103945

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/yang-2019/verifier-2-report.md; ls entries/yang-2019 transcripts/yang-2019 questions 2>/dev/null | head -50
```

```
Tue Dec 15 16:08:38 UTC 2026
**Verifier report, round 2: yang-2019-01 (doi:10.1093/cercor/bhz324, EBRAINS 93YQ-6QM v1)**

Counts come from the claims file and the attempt record. There are 33 claims and 33 outcomes, with matching ids:
- 14 blocked
- 12 reproduced
- 5 reproduced with `assumed: true`
- 1 not_reproduced
- 1 partially_reproduced

Cell indices below are 0-based positions in the re-executed notebook.

**1. Outcomes and assumptions**

I agree with 32 of the 33 outcomes. For fig6 I agree with the substance, with one reservation (below). Points that need comment:

- **fig1ij, fig3a, fig3b-ct, fig3b-cc, fig3c, fig3d, fig4b, fig4c, fig4e, fig5 amplitude, kinetics, supp5:** agree. fig3a (CC part), fig3b-cc and the kinetics groups with 5 or fewer connections cannot fail at their n, and the notes now say so.
- **fig4f-ct-mepsc-amplitude-unchanged, not_reproduced:** agree. ACh against ACh with DHbE gives exact two-sided p = 0.0156, with all 7 cells rising (cell 56). The criterion requires neither comparison to reach P < 0.05.
- **supp4-cc-mepsc-dhbe, reproduced, assumed:** agree, and the assumption is stated.
  - The claims file names a normal approximation as a reading without giving its sidedness. One-sided is consistent with its exact one-sided reading.
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/## Author/,/## Verifier/p' docs/protocol.md | head -400; grep -n "step 6\|Hand over\|proposed\|round 2\|Round 2" docs/protocol.md | head -40
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,720p docs/protocol.md
```

```
passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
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
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep yang; wc -l attempts/yang-2019-01.yaml; ls questions | grep yang; ls executed/yang-2019 2>/dev/null; cat entries/yang-2019/README.md; cat entries/yang-2019/entry.yaml
```

```
yang-2019-01.yaml
yang-2025-01.yaml
yang-2025-02.yaml
yang-2026-01.yaml
yang-2026-electrophysiological-01.yaml
yang-2026-electrophysiological-02.yaml
yang-2026-flexible-01.yaml
852 attempts/yang-2019-01.yaml
yang-2026.yaml
reproduce_yang_2019.ipynb
result.json
# Yang, Günter, Qi, Radnikow & Feldmeyer (2020) from EBRAINS 10.25493/93YQ-6QM

Tests the findings of [Yang et al. (2020)](https://doi.org/10.1093/cercor/bhz324) that can be
tested on EBRAINS [10.25493/93YQ-6QM](https://doi.org/10.25493/93YQ-6QM) (version v1), the lab's
folder of patch-clamp recordings from layer 6 of rat barrel cortex. The dataset holds the authors'
Igor analysis files, summary workbooks, per-cell lab notebooks and raw HEKA recordings, with no
index that ties them to the paper's figures. This attempt tests the claims whose analysis files can
be tied to an experiment: the nicotinic responses (Figure 3), the dose-response curves (Figures 1J
and 3C), the mEPSC changes (Figure 4, Supplementary Figure 4) and the paired recordings (Figures 5 to 7 and Supplementary
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/yang-2019-01.yaml
```

```
<persisted-output>
Output too large (55.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/97884feb-30b9-4596-bfd8-796557b1b061/tool-results/b6r361eyj.txt

Preview (first 2KB):
schema_version: 3
id: yang-2019-01
datasets:
- archive: ebrains
  id: 93YQ-6QM
  version: v1
  doi: 10.25493/93YQ-6QM
  relation: primary
paper: doi:10.1093/cercor/bhz324
date: '2026-12-15'
entry: yang-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/yang-2019-01.yaml"
}
```

```
1	schema_version: 3
2	id: yang-2019-01
3	datasets:
4	- archive: ebrains
5	  id: 93YQ-6QM
6	  version: v1
7	  doi: 10.25493/93YQ-6QM
8	  relation: primary
9	paper: doi:10.1093/cercor/bhz324
10	date: '2026-12-15'
11	entry: yang-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 697 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/yang-2019-01.yaml",
 "offset": 717
}
```

```
717	  - claim: fig3b-ct-depolarized-1mm
718	    agrees: true
719	    outcome: reproduced
720	    reason: 'Summary file, 12 cells: +7.74 +- 3.02 mV, all positive, exact p = 0.00024 one-sided and 0.00049 two-sided
721	      (cell 24). Values match the traces for 8 of the 12 cells. The steady-state reading shows no change (+0.14
722	      mV); the response peaks in washout.'
723	    response: No change.
724	  - claim: fig3b-cc-no-response-1mm
725	    agrees: true
726	    outcome: reproduced
727	    reason: P >= 0.19 in every reading (cell 26). With n = 4 an exact test cannot reject, so this outcome is uninformative.
728	    response: No change of outcome; the conclusion and notes now say the outcome is a failure to find an effect
729	      in 4 cells.
730	  - claim: fig3c-nicotinic-ec50
731	    agrees: true
732	    outcome: reproduced
733	    reason: Reading (a) 1.18 +- 0.25 mM, (c) 1.22 mM (cell 28). The ratio to the DP EC50 is 44, under two orders
734	      of magnitude, but the criterion tests only the EC50.
735	    response: No change.
736	  - claim: fig3d-dhbe-blocks-nicotinic
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json
nb=json.load(open('reproduce_yang_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c['cell_type'],c['metadata'].get('tags'),repr(''.join(c['source'])[:150]))
EOF
```

```
0 markdown None '# Reproducing Yang et al. (2020) from EBRAINS 10.25493/93YQ-6QM\n\n**Paper.** Yang D, Günter R, Qi G, Radnikow G, Feldmeyer D (2020). Muscarinic and Nic'
1 code ['sanity'] 'import collections\nimport io\nimport re\nimport time\nimport warnings\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport l6ach as L\n'
2 markdown None "## Data check\n\nThe dataset is the lab's working folder: Igor packed experiments (`.pxp`) with the authors'\nanalyses, raw HEKA Patchmaster files (`.dat"
3 markdown None "### Nicotinic experiments: traces against the authors' stored values\n\nEach cell's file holds its consecutive traces (control, drug, washout; sampled a"
4 code ['sanity'] 'NIC = L.ACH + "nicotinic analysis/"\n# (file, class, {condition: (trace before, drug trace, washout trace)}); wave names as in each file.\n# 21092018 E:'
5 markdown None 'The traces are in volts at 10 kHz (0.1 ms intervals), and the 1 mM and 30 uM applications last 50\nto 70 s, as the Figure 3A legend says (50 s). For th'
6 code ['sanity'] 'def wave_values(path, names):\n    w = L.load_pxp(path)\n    return {n: np.asarray(w[n][0], float) for n in names}\n\nS = {}\nS["ct30"] = wave_values(NIC +'
7 markdown None 'The summary files hold one value per cell and condition: resting potentials in mV, mEPSC\nfrequencies in Hz and amplitudes in pA, and dose-response val'
8 code ['sanity'] "# Check the summary files against the traces where both exist: the first values of the 30 uM and\n# 1 mM summary files are the authors' rounded baselin"
9 code ['sanity'] '# The workbook "nicotinic analysis.xls": its per-cell rows and the class sections (CT 30 uM, CT 1 mM,\n# CC 30 uM, CC 1 mM) that the summary files foll'
10 markdown None '### Paired recordings: files and the workbook\n\nThe workbook `L6A paired ACh analysis/ Ach effec on L6A PSP.xls` lists each connection with its\nlabels '
11 code ['sanity'] 'wb = L.read_excel(L.PA + " Ach effec on L6A PSP.xls")\nprint("workbook sheets:
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls claims | grep yang-2019; grep -n "fig6-ct-uepsp-enhanced" -A40 claims/yang-2019.yaml | head -60
```

```
yang-2019.yaml
850:- id: fig6-ct-uepsp-enhanced
851-  statement: At the seven connections with a presynaptic CT PC (two CT-CT, one CT-CC, four
852-    CT-interneuron), 30 uM ACh increases uEPSP amplitude from 0.10 +- 0.08 to 0.15 +- 0.10 mV and
853-    reduces the PPR from 3.0 +- 1.7 to 0.8 +- 0.6.
854-  source: Results, ACh Induces a Reduction of Presynaptic Neurotransmitter Release in CC L6A PCs but
855-    an Increase in CT PCs, paragraph 2; Figure 6D
856-  quote: In all synaptic connections established by CT PCs, ACh significantly enhanced the EPSP
857-    amplitude (0.10 ± 0.08 vs. 0.15 ± 0.10 mV; n = 7 pairs, P < 0.05) and reduced the PPR (3.0 ±
858-    1.7 vs. 0.8 ± 0.6; n = 7 pairs, P < 0.05; Fig. 6 )
859-  statistics:
860-  - about: uEPSP amplitude
861-    test: Wilcoxon signed-rank test
862-    p: 0.05
863-    p_relation: "<"
864-    n: 7 pairs
865-  - about: PPR
866-    test: Wilcoxon signed-rank test
867-    p: 0.05
868-    p_relation: "<"
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/yang-2019/reproduce_yang_2019.ipynb'))
for i in [5,8,11,21,22,23]:
    c=nb['cells'][i]
    print('=====',i, c['metadata'].get('tags'))
    print(''.join(c['source']))
    print('--- out')
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',''))[:6000] if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:3000])
EOF
```

```
===== 5 None
The traces are in volts at 10 kHz (0.1 ms intervals), and the 1 mM and 30 uM applications last 50
to 70 s, as the Figure 3A legend says (50 s). For the 1 mM applications of the 8 traced CT cells,
the peak reading is within 0.6 mV of the authors' stored `effect` minus `baseline`, so the stored
`effect` values are peak values: the steady-state values stay near baseline in these cells,
because the depolarization develops after the 50 s application, during washout. In one DHbE
application (09012019 C) the stored effect (5.75 mV) is larger than the peak found within 180 s of
washout (2.77 mV), as the trace keeps rising after it. For the 30 uM applications, where there is
no response, the peak reading takes the largest fluctuation and differs from the stored values by
up to 3.4 mV (13092018 C), and the steady-state reading by up to 1.4 mV (20092018 C).
--- out
===== 8 ['sanity']
# Check the summary files against the traces where both exist: the first values of the 30 uM and
# 1 mM summary files are the authors' rounded baseline and effect values of the traced cells. Each
# traced cell is matched to a distinct summary row (assignment minimising the summed differences).
from scipy.optimize import linear_sum_assignment
tr = nic[nic.cond.isin(["30uM", "1mM"])].copy()
for key, cond, cls in [("ct30", "30uM", "CT"), ("cc30", "30uM", "CC"), ("ct1mM", "1mM", "CT"), ("cc1mM", "1mM", "CC")]:
    sub = tr[(tr.cond == cond) & (tr["class"] == cls)]
    base, eff = S[key]["wave0"], S[key]["wave1"]
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json
nb=json.load(open('reproduce_yang_2019.ipynb'))
print(''.join(nb['cells'][1]['source']))
EOF
grep -n "^def \|^[A-Z_]* = " l6ach.py | head -50
```

```
import collections
import io
import re
import time
import warnings

import numpy as np
import pandas as pd
from scipy import stats

import l6ach as L

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
started = time.time()

files = pd.DataFrame(L.list_files())
files = files[files.bytes > 0]
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; ls ../../.venv* ../../executed/yang-2019 2>/dev/null; which python; python -c "import l6ach" && echo ok; ls $TMPDIR; ls ~/.cache 2>/dev/null | head
```

```
../../executed/yang-2019:
reproduce_yang_2019.ipynb
result.json
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import l6ach
  File "entries/yang-2019/l6ach.py", line 51, in <module>
    import aiohttp
ModuleNotFoundError: No module named 'aiohttp'
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
```

**Agent calls Bash**

```bash
cd  grep -n "venv\|def cmd_\|uv " tools/entry.py | head -40
```

```
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
cd  sed -n 630,700p tools/entry.py; ls -a executed/yang-2019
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
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; PY=../../executed/yang-2019/.venv/bin/python; cat > $TMPDIR/og.py <<'EOF'
import pickle, re, time, pandas as pd
from concurrent.futures import ThreadPoolExecutor
import l6ach as L
t=time.time()
files = pd.DataFrame(L.list_files()); files=files[files.bytes>0]
def notebook_entries(path):
    book = L.read_excel(path)
    types = []
    for _, row in book[list(book)[0]].iterrows():
        vals = [v.strip() for v in row.values if isinstance(v, str) and v.strip()]
        for k, v in enumerate(vals):
            if v.lower() == "cell type:":
                nxt = vals[k + 1] if k + 1 < len(vals) else ""
                types.append("" if nxt.endswith(":") else nxt)
    text = " | ".join(v for d in book.values() for v in d.values.ravel() if isinstance(v, str))
    return types, book, text
og = files[files.name.str.contains("OG data") & files.name.str.endswith(".xls")].name.tolist()
with ThreadPoolExecutor(8) as ex:
    res = dict(zip(og, ex.map(notebook_entries, og)))
pickle.dump((files,res), open(__import__('os').environ['TMPDIR']+'/og.pkl','wb'))
print(time.time()-t)
EOF
time $PY $TMPDIR/og.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/og.py", line 3, in <module>
    import l6ach as L
ModuleNotFoundError: No module named 'l6ach'

real	0m0.645s
user	0m0.542s
sys	0m0.031s
```

**Agent calls Bash**

```bash
cd entries/yang-2019; time PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/og.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/og.py", line 19, in <module>
    res = dict(zip(og, ex.map(notebook_entries, og)))
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 453, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/og.py", line 7, in notebook_entries
    book = L.read_excel(path)
  File "entries/yang-2019/l6ach.py", line 133, in read_excel
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; sed -i '1i import xlrd' $TMPDIR/og.py; time PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/og.py
```

```
154.33023715019226

real	2m35.436s
user	0m4.294s
sys	0m0.235s
```

**Agent**

Now let me look at what the lab notebooks hold, to classify the DHbE, atropine and TRO/PIR notebooks from their contents.

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/a.py <<'EOF'
import pickle,os,re
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
for p,(types,book,text) in res.items():
    n=p.split('/')[-1]
    if re.search(r"dh\S?e|dhb|dhß",text,re.I):
        print('=====',p); print(types)
        print(re.sub(r'\s+',' ',text)[:900])
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/a.py
```

```
===== Acetylcholine modulation in S1 cortex layer 6/L6A paired-recodings OG data(ACh)/2019/Feb/BC 19022019 P18/BC 19022019 B.xls
['CT like', 'CC like']
cell | 14022019AB | Solutions: | date: | internal: K-gluconate super saline (with 3 mg/ml biocytin) | K-gluconate saline (5mg/ml biocytin) 90 | age of animal: | * | external: 2 mM Ca Ringer | Standard Ringer+Komponente 2 | weight: | > 10 g | µm thick thalamocortical | brain rep. | slicing | temperature | 31 | slice no.: | of | slice angle | 50° with 10° ramp, right hemisphere | stimulate pipette | Vo 63 mV | Recording pipette | cell type: | CT like | cell type: | CC like | pipette resistance: | 7.23 | MΩ | pipette resistance: | 6.05 | MΩ | time recorded: | min | time recorded: | min | min | CS | 66.74 | pF | CS | 62.03 | pF | pF | RSeries: | 37.8 | MΩ | RSeries: | 40.1 | MΩ | MΩ | Vm: | -70 | mV( | Vm: | -68 | mV | mV | filter frequency: | 2.9 | kHz | filter frequency: | kHz | kHz | amplifier gain: | 0.1 | pA/mV | amplifier gain: | pA/mV | pA/mV | depth of cell: | -30.6 | µm | depth of p
===== Acetylcholine modulation in S1 cortex layer 6/L6A paired-recodings OG data(ACh)/2019/Feb/BC 21022019 P20/BC 21022019 A.xls
['CT like', 'CC like']
cell | 21022019A | Solutions: | date: | internal: K-gluconate super saline (with 3 mg/ml biocytin) | K-gluconate saline (5mg/ml biocytin) 90 | age of animal: | * | external: 2 mM Ca Ringer | Standard Ringer+Komponente 2 | weight: | > 10 g | µm thick thalamocortical | brain rep. | slicing | temperature | 31 | slice no.: | of | slice angle | 50° with 10° ramp, right hemisphere | stimulate pipette | Vo 63 mV | Recording pipette | cell type: | CT like | cell type: | CC like | pipette resistance: | 7.23 | MΩ | pipette resistance: | 6.05 | MΩ | time recorded: | min | time recorded: | min | min | CS | 48.36 | pF | CS | 62.03 | pF | pF | RSeries: | 51.0 | MΩ | RSeries: | 40.1 | MΩ | MΩ | Vm: | -69 | mV( | Vm: | -68 | mV | mV | filter frequency: | 2.9 | kHz | filter frequency: | kHz | kHz | am
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/a.py <<'EOF'
import pickle,os,re
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
for p,(types,book,text) in res.items():
    if re.search(r"dh\S?e|dhb|dhß",text,re.I):
        t=re.sub(r'\s+',' ',text)
        i=t.find('temperature:')
        print('=====',p.split('/')[-1]); print(t[i:i+1500])
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/a.py | head -80
```

```
===== BC 19022019 B.xls
temperature: | 30.7 | °C | 641.2 | (x,y,z)=(0,0,0) µm | file: | AB | .amp/dat/pul/pgf | distance from WM | µM | stained slice transferred to: | slice processed: | general comments: | group | exp. | no. of sweeps | comment | 1 | 1 | 10 | Postsynaptic cell | | | | 10 | Presynaptic cell | | | exp. name | group | series | no. of sweeps | comment | analysis file name | comment | stimulus | group | series | no. of sweeps | comment | analysis file name | comment | Test post | 1 | 1 | 10 | If curve 1s | 2 | -100pA | 10 pA steps | If curve 1s | 3 | -20pA | 25 pA steps | IV curve short | 4 | -100pA | 20 pA steps | AP ramp | 5 | 10 | 0pA | 50 pA steps | Date: | Age of animal: | | Solutions: | internal: K-gluconate saline (5mg/ml biocytin) 90 | slicing started: 12:10 | finished: | cell | 12022019 AB | Slice no.: | of | stimulus | group | series | no. of sweeps | comment | CTRL (TTX GABAzone) | 3 | 2 | 30 | Ach (TTX GABAzne) | 3 | 40 | 40pA | DHßE Ach | 4 | 45 | washout | 5 | 30
===== BC 21022019 A.xls
temperature: | 30.3 | °C | (x,y,z)=(0,0,0) µm | file: | A | .amp/dat/pul/pgf | distance from WM | µM | stained slice transferred to: | slice processed: | general comments: | group | exp. | no. of sweeps | comment | 1 | 1 | 10 | Postsynaptic cell | | | | 10 | Presynaptic cell | | | exp. name | group | series | no. of sweeps | comment | analysis file name | comment | stimulus | group | series | no. of sweeps | comment | analysis file name | comment | Test post | 1 | 1 | 10 | If curve 1s | 2 | -100pA | 10 pA steps | If curve 1s | 3 | -20pA | 25 pA steps | IV curve short | 4 | -100pA | 20 pA steps | AP ramp | 5 | 10 | 0pA | 50 pA steps | Date: | Age of animal: | | Solutions: | internal: K-gluconate saline (5mg/ml biocytin) 90 | slicing started: 12:10 | finished: | cell | 12022019 AB | Slice no.: | of | stimulus | group | series | no. of sweeps | comment | pA | ctrl | 2 | 1 | 20 | CTRL (TTX GABAzone) | 2 | 25 | Ach (TTX GABAzne) | 3 | 26 | DHßE Ach | 4 | 35 | -2
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/a.py <<'EOF'
import pickle,os,re
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
def tail(t):
    t=re.sub(r'\s+',' ',t); i=t.rfind('Slice no.:'); return t[i+10:i+700]
for p,(types,book,text) in res.items():
    ttx=bool(re.search('ttx',text,re.I)); mm=bool(re.search(r'1\s*mm',text,re.I))
    tro=bool(re.search(r"(?<!a)tro\b|tropicamid|\bpir|pirenz",text,re.I))
    if tro and not ttx:
        print('TRO/PIR', p.split('/')[-3:], types); print('   ',tail(text))
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/a.py | head -80
```

```
TRO/PIR ['2018', 'BC 19122017 P18', 'BC 19122017 Cd.xls'] ['Ex', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 1 | 30 | 30pA | Ach(30M) | 2 | 50 | 30pA | Ach PIR | 3 | 67 | 30pA | -63 | Ach PIR Meca | 4 | 70 | 30pA
TRO/PIR ['Feb', 'BC 01022018 P20', 'BC 01022018 AB.xls'] ['nFS', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 1 | 30 | 30pA | Ach(30M) | 2 | 50 | 30pA | Ach PIR | 3 | 67 | 30pA | -63 | Ach PIR Meca | 4 | 70 | 30pA
TRO/PIR ['Feb', 'BC 01022018 P20', 'BC 01022018 CD.xls'] ['CC', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | R pre | L post | CTRL | 2 | 13 | 80 | 30pA | Ach(30M) | 14 | 80 | 30pA | AchTRO | 3 | 100 | 30pA | -72
TRO/PIR ['Feb', 'BC 27022018 P18', 'BC 27022018 AB.xls'] ['EX', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 1 | 30 | 30pA | Ach(30M) | 2 | 50 | 30pA | Ach PIR | 3 | 67 | 30pA | -63 | Ach PIR Meca | 4 | 70 | 30pA
TRO/PIR ['Feb', 'BC 27022018 P18', 'BC 27022018 CD.xls'] ['EX', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 1 | 30 | 30pA | Ach(30M) | 2 | 50 | 30pA | Ach PIR | 3 | 67 | 30pA | -63 | Ach PIR Meca | 4 | 70 | 30pA
TRO/PIR ['Feb', 'BC 27022018 P18', 'BC 27022018 GH.xls'] ['EX', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 1 | 30 | 30pA | Ach(30M) | 2 | 50 | 30pA | Ach PIR | 3 | 67 | 30pA | -63 | Ach PIR Meca | 4 | 70 | 30pA
TRO/PIR ['Janaury', 'BC 10012018 P19', 'BC 10012018 AB.xls'] ['Ex', 'Ex(CC like)']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 1 | 30 | 30pA | Ach(30M) | 2 | 50 | 30pA | Ach PIR | 3 | 67 | 30pA | -63 | Ach PIR Meca | 4 | 70 | 30pA
TRO/PIR ['Janaury', 'BC 16012018 P18', 'BC 16012018 AB 2.xls'] ['nFS', 'Ex(CC like)'
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/b.py <<'EOF'
import pickle,os,re
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
def tail(t):
    t=re.sub(r'\s+',' ',t); i=t.rfind('Slice no.:'); return t[i+10:i+400]
for p,(types,book,text) in res.items():
    a100=bool(re.search(r"ach\W*\(?100",text,re.I)); atro=bool(re.search('atro',text,re.I))
    if a100 or atro:
        print('A100' if a100 else '    ','ATRO' if atro else '    ', p.split('/')[-1], types); print('   ',tail(text)[:300])
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/b.py | head -200
```

```
ATRO BC 06092018 A.xls ['EX', '']
     | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL | 1 | 9 | 30 | 1mMAch ATRO | 10 | 1 | 30
     ATRO BC 06092018 B.xls ['CC like', '']
     | of | stimulus | group | series | no. of sweeps | comment | L pre | R post | CTRL | 1 | 8 | 19 | 9 | 25 | 1mMAch+ATRO | 1 | 10 | 40 | -65
     ATRO BC 07092018 A.xls ['nFS', '']
     | of | stimulus | group | series | no. of sweeps | R post | CTRL | 2 | 2 | 20 | 1mM Ach ATRO | 2 | 3 | 2 | wahout | 2 | 4 | 30 | 1mM Ach ATRO | 2 | 5 | 2 | wahout | 2 | 6 | 23
     ATRO BC 07092018 B.xls ['CT like', '']
     | of | stimulus | group | series | no. of sweeps | R post | CTRL | 2 | 2 | 20 | 1mM Ach | 2 | 3 | 5 | spike | wahout | 2 | 4 | 60 | 1mM Ach | 2 | 5 | 5 | spike | wahout | 2 | 6 | 60 | 1mM Ach ATRO | 2 | 7 | 5 | wahout | 8
     ATRO BC 07092018 C.xls ['CC like', '']
     | of | stimulus | group | series | no. of sweeps | R post | CTRL | 2 | 2 | 20 | 1mM Ach ATRO | 2 | 7 | 5 | wahout | 8
     ATRO BC 12092018 A.xls ['CT like', '']
     | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL | 3 | 1 | 20 | ATRO | 20 | 1mM Ach+ ATRO
     ATRO BC 12092018 B.xls ['CT like', '']
     | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL | 2 | 1 | 20 | ATRO | 2 | 20 | 1mM Ach+ ATRO | 3 | 5 | ATRO | 4 | 30
     ATRO BC 12092018 C.xls ['CC like', '']
     | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL | 2 | 1 | 20 | ATRO | 2 | 30 | 1mM Ach+ ATRO | 3 | 5 | ATRO | 4 | 40
     ATRO BC 12092018 D.xls ['CC like', '']
     | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL | 3 | 1 | 20 | ATRO | 2 | 30 | 1mM Ach+ ATRO | 3 | 5 | ATRO | 4 | 31
     ATRO BC 12092018 E.xls ['CT like', '']
     | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL | 2 | 1 | 20 | ATRO | 2 | 30 | 1mM Ach+ ATRO | 3 | 5 | ATRO | 4 | 31
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/c.py <<'EOF'
import pickle,os,re,pandas as pd
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
KW = {"ACh 100uM": r"ach\W*\(?100", "ACh 30uM": r"ach\W*\(?30", "1 mM": r"1\s*mm", "puff": r"puff", "ATRO": r"atro",
      "TRO": r"(?<!a)tro\b|tropicamid", "PIR": r"\bpir|pirenz", "DHbE": r"dh\S?e|dhb|dhß", "MLA": r"\bmla",
      "MEC": r"\bmec", "voltage clamp": r"voltage.clamp|\bvc\b", "TTX": r"ttx"}
def series(t):
    t = re.sub(r"\s+", " ", t); return t[t.rfind("Slice no.:"):]
def kind(t):
    s = series(t)
    concs = set(re.findall(r"ach\s*(\d+(?:\.\d+)?\s*[µu]?m)", s, re.I))
    if len(concs) >= 4: return "dose-response series"
    if re.search("ttx", s, re.I): return "mEPSC (TTX)"
    if re.search(r"\bpre\b", s, re.I) and re.search(r"\bpost\b", s, re.I) or re.search(r"\bppr\b", s, re.I): return "paired recording"
    if re.search(r"1\s*mm", s, re.I): return "1 mM ACh"
    if re.search(r"\bmec", s, re.I): return "30 uM ACh in MEC"
    return "other"
og_text={p:v[2] for p,v in res.items()}
idx=[p.split("/")[-1] for p in og_text]
ogk = pd.DataFrame({k: [bool(re.search(p, t, re.I)) for t in og_text.values()] for k, p in KW.items()}, index=idx)
ogk["kind"]=[kind(t) for t in og_text.values()]
ser=pd.Series([series(t)[:250] for t in og_text.values()],index=idx)
for k in ["ACh 100uM","ATRO","TRO","PIR","DHbE","TTX"]:
    print(k, ogk[ogk[k]].kind.value_counts().to_dict())
for k in ["ATRO","TRO","PIR","DHbE"]:
    for n in ogk.index[ogk[k] & (ogk.kind.isin(["other","30 uM ACh in MEC"]))]:
        print(k, n, ogk.kind[n], ser[n][:200])
print(ogk.kind.value_counts())
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/c.py
```

```
ACh 100uM {'dose-response series': 25, 'other': 8}
ATRO {'1 mM ACh': 30, 'dose-response series': 20, 'other': 4, 'paired recording': 1}
TRO {'paired recording': 16, 'mEPSC (TTX)': 10, '30 uM ACh in MEC': 1}
PIR {'paired recording': 16, '30 uM ACh in MEC': 7}
DHbE {'mEPSC (TTX)': 15, '1 mM ACh': 3}
TTX {'mEPSC (TTX)': 24, 'dose-response series': 5}
ATRO BC 21092018 B.xls other Slice no.: | of | stimulus | group | series | no. of sweeps | comment | R post | CTRL(200nM ATRO) | 2 | 1 | 32 | 30 µM Ach (ATRO) | 2 | 5 | Washout (ATRO) | 3 | 30 | 30 µM Ach (ATRO) | 2 | 5 | Washout
ATRO BC 14052019 B.xls other Slice no.: | of | stimulus | group | series | no. of sweeps | comment | Right | ctrl | 3 | 1 | 33 | mV | Ach (30) | 2 | 30 | mV | Ach+Atro (200nM) | 3 | 50 | mV
ATRO BC 14052019 C.xls other Slice no.: | of | stimulus | group | series | no. of sweeps | comment | Right | ctrl | 3 | 1 | 30 | mV | Ach (30) | 2 | 30 | mV | Ach+Atro (200nM) | 3 | 40 | mV
ATRO BC 14052019 D.xls other Slice no.: | of | stimulus | group | series | no. of sweeps | comment | Right | ctrl | 2 | 1 | 20 | mV | Ach (30) | 2 | 31 | mV | Ach+Atro (200nM) | 3 | 35 | mV
TRO BC 06062019 AB.xls 30 uM ACh in MEC Slice no.: | of | stimulus | group | series | no. of sweeps | comment | L CC | R CT | CTRL (Mec 1µM ) | 2 | 1 | 30 | ACh30 | 2 | 10 | wash | 3 | 35 | -72 | Ctrl(MEC+TRO) | 4 | 30 | -74 | _ACh30 (TRO) 
PIR BC 04062019 B.xls 30 uM ACh in MEC Slice no.: | of | stimulus | group | series | no. of sweeps | comment | R CC | CTRL (Mec 1µM ) | 2 | 1 | 35 | ACh30 | 2 | 10 | wash | 1 | 40 | Ctrl(MEC+PIR) | 4. | 2 | 30 | _ACh30 (PIR) | 3 | 10 | Was
PIR BC 04062019 C.xls 30 uM ACh in MEC Slice no.: | of | stimulus | group | series | no. of sweeps | comment | R CC | CTRL (Mec 1µM ) | 3 | 1 | 20 | ACh30 | 2 | 10 | firing | wash | 3 | 40 | Ctrl(MEC+PIR) | 4 | 20 | _ACh30 (PIR) | 5 | 10 |
PIR BC 04062019 D.xls 30 uM ACh in MEC Slice no.: | of | stimulus | group | series | no. of sweeps | comment | R CC | CTRL (Mec 1
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "id: fig1efh-m4-m1-block\|id: fig1cdg-atropine-block\|id: supp3-foxp2" -A8 claims/yang-2019.yaml; grep -n -i "bath appl\|puff" paper/*.md 2>/dev/null | head; ls paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o -i ".\{200\}\(pirenzepine\|puff\).\{200\}" paper/10.1093-cercor-bhz324.txt | head -12
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/yang-2019; cat requirements.in; grep -i "pillow\|imageio" requirements.lock.txt | head; cat > $TMPDIR/d.py <<'EOF'
import pickle,os
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
FX = "FoxP2 neurons in S1 cortex layer 6/"
j=files[files.name.str.startswith(FX)&files.name.str.lower().str.endswith('.jpg')]
print(len(j), j.bytes.sum()/1e6, j.bytes.max()/1e6)
allimg=files[files.name.str.lower().str.contains(r'\.(jpg|jpeg|tif|tiff|png|bmp|lsm|czi|oib|nd2)$')]
print(len(allimg)); print(allimg.name.str.split('/').str[0].value_counts()); print(allimg.name.str.extract(r'\.(\w+)$')[0].str.lower().value_counts())
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/d.py
```

```
aiohttp
fsspec
igor2
numbers-parser
numpy
openpyxl
pandas
requests
scipy
xlrd
/tmp/claude-1001/d.py:6: UserWarning: This pattern is interpreted as a regular expression, and has match groups. To actually get the groups, use str.extract.
  allimg=files[files.name.str.lower().str.contains(r'\.(jpg|jpeg|tif|tiff|png|bmp|lsm|czi|oib|nd2)$')]
68 3.734668 0.077086
772
name
Acetylcholine modulation in S1 cortex layer 6    704
FoxP2 neurons in S1 cortex layer 6                68
Name: count, dtype: int64
0
jpg    772
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; ../../executed/yang-2019/.venv/bin/python -c "import PIL; print(PIL.__version__)" ; uv pip install --quiet --python ../../executed/yang-2019/.venv/bin/python pillow && ../../executed/yang-2019/.venv/bin/python -c "import PIL; print(PIL.__version__)"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL; print(PIL.__version__)
    ^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
13.0.0
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/e.py <<'EOF'
import pickle,os,io,time,numpy as np,pandas as pd
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
import l6ach as L
files,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))
imgs=files[files.name.str.lower().str.endswith('.jpg')].name.tolist()
t=time.time()
def stat(p):
    try: b=L.read_bytes(p)
    except Exception as e: return p,None
    im=Image.open(io.BytesIO(b)); a=np.asarray(im.convert('RGB'),float)
    m=a.mean(axis=(0,1)); g=a.mean(axis=2)
    sat=(a.max(axis=2)-a.min(axis=2)).mean()
    return p,dict(mode=im.mode,w=im.size[0],h=im.size[1],r=m[0],g=m[1],b=m[2],dark=(g<30).mean(),sat=sat)
with ThreadPoolExecutor(8) as ex: out=list(ex.map(stat,imgs))
print(time.time()-t)
df=pd.DataFrame([dict(name=p,**(s or {})) for p,s in out])
df.to_pickle(os.environ['TMPDIR']+'/img.pkl')
pd.set_option('display.width',250)
print(df.describe())
print(df.sort_values('sat',ascending=False).head(15).to_string())
print(df.sort_values('dark',ascending=False).head(15).to_string())
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/e.py
```

```
208.23899340629578
                 w            h  ...        dark         sat
count   771.000000   771.000000  ...  771.000000  771.000000
mean    746.494163   560.116732  ...    0.136557    0.284725
std     107.388569    80.510461  ...    0.266449    2.315328
min     733.000000   550.000000  ...    0.000000    0.000000
25%     733.000000   550.000000  ...    0.000000    0.000000
50%     733.000000   550.000000  ...    0.000124    0.000000
75%     733.000000   550.000000  ...    0.107487    0.000000
max    1600.000000  1200.000000  ...    0.832449   27.155883

[8 rows x 7 columns]
                                                                                                                name mode       w       h           r           g           b      dark        sat
754                                                           FoxP2 neurons in S1 cortex layer 6/BC 291118 B 10X.jpg  RGB  1600.0  1200.0  178.724265  189.119548  205.713055  0.002929  27.155883
755                                                            FoxP2 neurons in S1 cortex layer 6/BC 291118 B 4X.jpg  RGB  1600.0  1200.0  157.310155  165.655603  177.584408  0.000000  21.907829
750                                                           FoxP2 neurons in S1 cortex layer 6/BC 291118 A 10X.jpg  RGB  1600.0  1200.0  196.462904  204.675989  215.647197  0.000044  21.389487
746                                                           FoxP2 neurons in S1 cortex layer 6/BC 271118 B 10X.jpg  RGB  1600.0  1200.0  188.072942  194.544571  205.172131  0.000144  20.938427
766                                                         FoxP2 neurons in S1 cortex layer 6/BC 301118 D,E 10X.jpg  RGB  1600.0  1200.0  174.098556  175.136965  179.605867  0.000216  19.487169
760                                                          FoxP2 neurons in S1 cortex layer 6/BC 301118 A,B 4X.jpg  RGB  1600.0  1200.0  177.864103  184.126613  189.009217  0.000000  17.715925
767                                          
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/f.py <<'EOF'
import os,io
from PIL import Image
import l6ach as L
T=os.environ['TMPDIR']
for i,p in enumerate(["FoxP2 neurons in S1 cortex layer 6/BC 240918 A large.jpg","FoxP2 neurons in S1 cortex layer 6/BC 240918 A small.jpg",
  "Acetylcholine modulation in S1 cortex layer 6/L6A paired-recodings OG data(ACh)/E-E/BC 24082015 AB/BC 240815 AB b.jpg",
  "FoxP2 neurons in S1 cortex layer 6/BC 291118 B 10X.jpg"]):
    Image.open(io.BytesIO(L.read_bytes(p))).convert('RGB').resize((480,360)).save(f"{T}/img{i}.png")
EOF
PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/f.py; ls $TMPDIR/*.png
```

```
/tmp/claude-1001/img0.png
/tmp/claude-1001/img1.png
/tmp/claude-1001/img2.png
/tmp/claude-1001/img3.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -l "proposed:" attempts/*.yaml | head -3; grep -n "Round 2" -m3 attempts/*.yaml | head -5; ls schemas 2>/dev/null || ls tools
```

```
attempts/gable-2026-01.yaml
attempts/gabriel-2025-01.yaml
attempts/gao-2018-02.yaml
attempts/adams-2017-01.yaml:564:  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusion cells
attempts/alonso-2020-01.yaml:662:  reviewed: 'Round 2: the three executed notebooks in full, with the conclusions and summaries, the helper module,
attempts/amjad-2025-02.yaml:417:  reviewed: 'Round 2: the full executed notebook after the round-1 revision (conclusion cells and summary included),
attempts/andreassen-2022-01.yaml:661:  reviewed: 'Round 2. The full executed notebook of the revised run, the helper module, the claims file,
attempts/andrews-2024-01.yaml:507:  reviewed: 'Round 2. The full executed notebook of the first revision, the helper module, the claims file
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd  grep -n "proposed:" -B3 -A6 attempts/gao-2018-02.yaml | head -30; awk '/^verifications:/,0' attempts/gao-2018-02.yaml | grep -n "findings:" -A8 | head -30; python -c "
import json;s=json.load(open('tools/attempt.schema.json'))
import re
t=json.dumps(s)
i=t.find('\"proposed\"');print(t[i:i+900])
"
```

```
Exit code 1
1452-      record states the disagreement fairly.
1453-    response: >-
1454-      The verified outcome is kept, as round 2 may not change it, and a change to not_reproduced is
1455:      proposed under proposed: the criterion has no partial condition, and the analysis behind it is
1456-      the one in cell 74. The result cell, the summary and the README say a change is proposed.
1457-  - claim: fig4bc-fastigial-targets-alm-thalamus
1458-    agrees: true
1459-    outcome: blocked
1460-    reason: >-
1461-      Agrees with the stated outcome; the verifier found nothing in its conclusions that the outputs
888:  findings:
889-  - finding: 1
890-    status: still_present
891-    now: 1
892-    note: >-
893-      Finding 1 reports the same missing data (CN recordings, lick times, behavior-only sessions,
894-      VGAT-ChR2-EYFP experiments, anatomy) in both datasets. It counts 24 of 46 claims as untestable
895-      where gao-2018-01 counted 26 of 45, as the claims file now has 46 claims and gao-2018-02 tested
896-      the ALM half of two Fig. 2 claims.
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$(ls -d */attempt.schema.json schemas/attempt.schema.json 2>/dev/null | head -1); echo $f; python -c "
import json;s=json.load(open('$f'))
t=json.dumps(s)
for k in ['\"proposed\"','\"verifications\"']:
    i=t.find(k);print(t[i:i+1500]);print('-----')
"; grep -n "^  proposed:" -A8 attempts/gao-2018-02.yaml | head -20
```

```
schemas/attempt.schema.json
"proposed": {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "reason": {"type": "string", "minLength": 1}}}}, "allOf": [{"if": {"properties": {"outcome": {"const": "blocked"}}}, "then": {"required": ["blocked_by", "notes"]}}, {"if": {"properties": {"assumed": {"const": true}}, "required": ["assumed"]}, "then": {"required": ["deviations"], "properties": {"deviations": {"minItems": 1}, "outcome": {"not": {"const": "blocked"}}}}}]}}, "verifications": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {
-----
"verifications": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type"
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/yang-2019/reproduce_yang_2019.ipynb'))
for i in [46,56,57,74,75,77,78,88,89]:
    c=nb['cells'][i]
    print('=====',i, c['metadata'].get('tags'))
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',''))[:4000] if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:2000])
EOF
```

```
===== 46 None
## mEPSC claims (Figure 4)

The per-cell mEPSC frequency (Hz) and mean amplitude (pA) of each condition are in the summary
files of `SPon analysis DHßE TRO`: `CC Spon TRO fre .pxp` and `CC Amplitude histo.pxp` (CC cells:
control, ACh, ACh with TRO) and `Frequency.pxp` and `CT DHßE.pxp` (CT cells: control, ACh, ACh with
DHbE). The event lists behind them (SpAcAn output) are in Apple Numbers files that this entry does
not read, so the values are the authors' and are not recomputed.

### fig4b-cc-mepsc-frequency-down

> 30 uM ACh decreases the mEPSC frequency of CC L6A PCs from 2.8 +- 0.8 to 2.2 +- 1.0 Hz (n = 7),
> and this is reversed by the M4 antagonist tropicamide (2.2 +- 1.0 to 2.8 +- 1.0 Hz).
===== 56 ['claim:fig4f-ct-mepsc-amplitude-unchanged']
c, a, d = (S["ct_amp"][f"wave{i}"] for i in range(3))
print(f"control {msd(c)}, ACh {msd(a)}, ACh+DHbE {msd(d)} pA")
r1 = wil(c, a, "less"); r2 = wil(a, d, "greater"); res4f = (r1, r2)
print("control vs ACh:", fmt(r1)); print("ACh vs ACh+DHbE:", fmt(r2))
print("cells decreasing with ACh:", int(np.sum(a < c)), "of", len(c), "; increasing with DHbE:", int(np.sum(d > a)))
print("variant, control vs ACh+DHbE:", fmt(wil(c, d, "greater")))
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/yang-2019/reproduce_yang_2019.ipynb'))
print(nb['nbformat'],nb['nbformat_minor'], nb['cells'][4].get('id'))
for i in [4,20]:
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source']))
    for o in c.get('outputs',[]): print('--- out'); print(''.join(o.get('text',''))[:3000])
EOF
```

```
4 5 bffc8e0f
===== 4
NIC = L.ACH + "nicotinic analysis/"
# (file, class, {condition: (trace before, drug trace, washout trace)}); wave names as in each file.
# 21092018 E: its 1 mM application is the wave "Vmem" (its baseline matches the authors' stored
# baseline, -75.09 mV); the file also holds a wave named "30µM", which nicotinic analysis.xls does
# not list for this cell, so it is not used.
NIC_CELLS = [
    ("13092018 A CTlike.pxp", "CT", {"1mM": ("ctrl", "1mM ACh", "washout")}),
    ("13092018 B CTlike", "CT", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("13092018 C CTlike.pxp", "CT", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("13092018 D CClike.pxp", "CC", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("20092018 A CTlike.pxp", "CT", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("20092018 C CTlike.pxp", "CT", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("20092018 D CTlike.pxp", "CT", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "Vmem")}),
    ("21092018 A CTlike 1mM.pxp", "CT", {"1mM": ("ctrl", "1mM", "wash1")}),
    ("21092018 C CClike.pxp", "CC", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("21092018 D CClike.pxp", "CC", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
    ("21092018 E CTlike 1mM.pxp", "CT", {"1mM": ("wash1", "Vmem", "wash2")}),
    ("21092018 F CClike.pxp", "CC", {"30uM": ("ctrl", "30µM", "wash1"), "1mM": ("wash1", "1mM", "wash2")}),
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json,re
nb=json.load(open('reproduce_yang_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    for pat in ['immunofluor','about 1 mV','voltage','SP = ','twelve','image','puff','DHbE in a paired']:
        for m in re.finditer(pat,s): print(i,pat,'|',s[max(0,m.start()-150):m.end()+150].replace('\n',' '))
EOF
```

```
2 image | er to November 2018 (continuous traces with 30 uM ACh then dopamine, firing and passive-property analyses), their lab notebooks, and rig and biocytin images; its inventory is below. The raw HEKA files (`.dat`) under it and under `L6A paired-recodings OG data(ACh)` are not read (no HEKA reader is used her
6 SP =  | ave1"]) S["cc1mM"] = wave_values(NIC + "CC 1mM.pxp", ["wave0", "wave1"]) S["dhbe"] = wave_values(NIC + "DHßE analysis (n=7).pxp", ["wave0", "wave1"]) SP = L.ACH + "SPon analysis DHßE TRO/" S["cc_freq"] = wave_values(SP + "CC Spon TRO fre .pxp", ["wave0", "wave1", "wave2"]) S["cc_amp"] = wave_values(SP + 
22 image | # The folder's images, by the kind their names give. No name refers to a stain, a fluorescent dye or a # channel (FoxP2, M4, Alexa, fluorescence, green, red), so no image
22 image | images, by the kind their names give. No name refers to a stain, a fluorescent dye or a # channel (FoxP2, M4, Alexa, fluorescence, green, red), so no image is identified as the FoxP2 or M4 # immunostaining of Supplementary Figure 3. from concurrent.futures import ThreadPoolExecutor jpgs = pd.Series(sorte
22 image | ndswith((".jpg", ".tif", ".tiff", ".png"))])) kind = jpgs.str.extract(r"(small|large|middle|in between|4X|10X)", expand=False).fillna("other") print("images by kind:", kind.value_counts().to_dict()) print("images of kind 'other':", list(jpgs[kind == "other"])) base = files.name.str.split("/").str[-1] sta
22 image | s.str.extract(r"(small|large|middle|in between|4X|10X)", expand=False).fillna("other") print("images by kind:", kind.value_counts().to_dict()) print("images of kind 'other':", list(jpgs[kind == "other"])) base = files.name.str.split("/").str[-1] stain = files.name[base.str.contains(r"foxp2|\bm4\b|alexa|f
23 voltage | ed in all text of each notebook (case-insensitive): 100 uM ACh, 30 uM ACh, 1 mM, puff, # atropine, tropicamide, pirenzepine, DHbE, MLA, mecamylamine, voltage clamp, TTX. og = files[files.name.str.contains("OG data") & file
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Tue Dec 15 16:20:50 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/yang-2019; cat > $TMPDIR/edit.py <<'PYEOF'
import json, uuid
P = "reproduce_yang_2019.ipynb"
nb = json.load(open(P))
C = nb["cells"]
src = lambda i: "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def code(tag, s):
    return {"cell_type": "code", "execution_count": None, "id": uuid.uuid4().hex[:8],
            "metadata": {"tags": [tag]} if tag else {}, "outputs": [], "source": s.splitlines(keepends=True)}
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))

# --- cell 22: image colours
assert src(22).startswith("# The folder's images")
setsrc(22, src(22).rstrip("\n") + '''

# Every image of the dataset (both top folders), by colour. An immunofluorescence image of FoxP2 or
# M4 staining is a coloured signal on a dark background. Per image: the mean spread between its three
# channels (0 for a grayscale image), its mean brightness (0 to 255) and the fraction of dark pixels
# (mean of the channels below 30).
from PIL import Image

def image_stats(path):
    try:
        a = np.asarray(Image.open(io.BytesIO(L.read_bytes(path))).convert("RGB"), float)
    except FileNotFoundError:
        return None
    return {"colour": float((a.max(axis=2) - a.min(axis=2)).mean()), "brightness": float(a.mean()),
            "dark": float((a.mean(axis=2) < 30).mean())}

all_img = files.name[files.name.str.lower().str.endswith((".jpg", ".jpeg", ".tif", ".tiff", ".png", ".bmp"))].tolist()
with ThreadPoolExecutor(16) as ex:
    img = pd.DataFrame([{"image": p, **s} for p, s in zip(all_img, ex.map(image_stats, all_img)) if s])
img["kind"] = np.where(img.colour < 1, "grayscale",
                       np.where(img.dark > 0.5, "colour, dark background", "colour, light background"))
img["folder"] = img.image.str.split("/").str[0]
print(f"\\n{len(all_img)} images in the dataset, {len(img)} fetched; by kind and folder:")
print(pd.crosstab(img.kind, img.folder).to_string())
print(img.groupby("kind")[["colour", "brightness", "dark"]].agg(["min", "max"]).round(2).to_string())
print("grayscale images with more than half their pixels dark:", int(((img.kind == "grayscale") & (img.dark > 0.5)).sum()))
print("colour images:", img[img.kind != "grayscale"].image.str.split("/").str[-1].tolist())
''')

# --- cell 23: classify the lab notebooks
assert src(23).startswith("# The lab notebooks")
rep(23, "    og_text = dict(zip(og, ex.map(lambda p: notebook_entries(p)[2], og)))",
        "    og_nb = dict(zip(og, ex.map(notebook_entries, og)))\nog_text = {p: v[2] for p, v in og_nb.items()}")
rep(23, "# atropine, tropicamide, pirenzepine, DHbE, MLA, mecamylamine, voltage clamp, TTX.",
        "# atropine, tropicamide, pirenzepine, DHbE, MLA, mecamylamine, voltage clamp, TTX. The words voltage\n"
        "# clamp and VC are not used even in the mEPSC notebooks (those naming TTX), which are voltage-clamp\n"
        "# recordings, so their absence says nothing about the recording mode.")
setsrc(23, src(23).rstrip("\n") + '''

# What each notebook records, from its series rows (the text after its last "Slice no.:"), by these
# rules in order: four or more ACh concentrations, a dose-response series; TTX, mEPSCs; a "pre" and
# a "post" cell or a PPR, a paired recording; 1 mM, a 1 mM ACh application; mecamylamine, ACh in
# mecamylamine; otherwise "other".
def og_series(text):
    s = re.sub(r"\\s+", " ", text)
    return s[s.rfind("Slice no.:") + 10:]

def og_kind(text):
    s = og_series(text)
    if len(set(re.findall(r"ach\\s*(\\d+(?:\\.\\d+)?\\s*[µu]?m)", s, re.I))) >= 4:
        return "dose-response series"
    if re.search("ttx", s, re.I):
        return "mEPSC (TTX)"
    if (re.search(r"\\bpre\\b", s, re.I) and re.search(r"\\bpost\\b", s, re.I)) or re.search(r"\\bppr\\b", s, re.I):
        return "paired recording"
    if re.search(r"1\\s*mm", s, re.I):
        return "1 mM ACh"
    if re.search(r"\\bmec", s, re.I):
        return "ACh in MEC"
    return "other"

ogk["kind"] = [og_kind(t) for t in og_text.values()]
ogk["types"] = [v[0] for v in og_nb.values()]
ogk["series"] = [og_series(t)[:230] for t in og_text.values()]
print("\\nnotebooks by kind:", ogk.kind.value_counts().to_dict())
for k in ["ACh 100uM", "ATRO", "TRO", "PIR", "DHbE", "TTX"]:
    print(f"naming {k}: {ogk[ogk[k]].kind.value_counts().to_dict()}")
print("naming TRO or PIR:", ogk[ogk.TRO | ogk.PIR].kind.value_counts().to_dict())
atro_conc = collections.Counter(m.replace(" ", "").lower() for t in og_text.values()
                                for m in re.findall(r"atro\\w*\\W{0,3}(\\d+\\s*[nµu]M)", t, re.I))
print("atropine concentrations named next to the word:", dict(atro_conc))
print("DHbE notebooks:", ogk[ogk.DHbE].kind.to_dict())
sel = ogk[["ACh 100uM", "ATRO", "TRO", "PIR", "DHbE"]].any(axis=1) & ogk.kind.isin(["other", "ACh in MEC"])
print("\\nnotebooks naming 100 uM ACh, ATRO, TRO, PIR or DHbE that are of kind other or ACh in MEC (cell types; series):")
for n in ogk.index[sel]:
    print(f"  {n} [{ogk.kind[n]}] {ogk.types[n]}: {ogk.series[n]}")
''')

# --- new finding cells, after cell 20 (question-mark names)
assert "finding-question-mark-names" in C[20]["metadata"]["tags"]
new = [
code("finding-sweep0", '''# In the Igor EPSP analysis files the wave "sweep0" is the stored average "EPSPWave_Average", not a
# sweep, and each file holds one more sweepN wave than stored per-sweep amplitudes. Over the 86 files
# read in the paired-recording check above, then one file in full:
print(f"sweep0 equals EPSPWave_Average in {sum(x for x, _ in s0)} of {len(s0)} files; "
      f"sweepN waves minus per-sweep amplitudes: {dict(collections.Counter(d for _, d in s0))}")
name, (label, folder, conds) = next(iter(L.PAIRS.items()))
f = L.PA + folder + "/" + next(iter(conds.values()))
w = L.load_pxp(f, keep=lambda n: n.startswith(("sweep", "EPSPWave_Average", "EPSPWave_Amplitude")))
sw = sorted((k for k in w if re.fullmatch(r"sweep\\d+", k)), key=lambda k: int(k[5:]))
avg = np.asarray(w["EPSPWave_Average"][0], float)
print(f"{f}: {len(sw)} sweepN waves ({sw[0]} to {sw[-1]}), {len(w['EPSPWave_Amplitude'][0])} per-sweep amplitudes; "
      f"max |sweep0 - average| {np.max(np.abs(np.asarray(w['sweep0'][0], float) - avg)) * 1e3:.4f} mV, "
      f"max |sweep1 - average| {np.max(np.abs(np.asarray(w['sweep1'][0], float) - avg)) * 1e3:.3f} mV")
'''),
code("finding-wave-names", '''# Wave names in the nicotinic analysis files do not always name the condition. Each long wave of two
# files with its length (s) and median (mV), the file's stored baselines (mV), and the folder's files
# without an extension.
for f in ["21092018 E CTlike 1mM.pxp", "13092018 A CTlike.pxp"]:
    w = L.load_pxp(NIC + f)
    print(f, {k: (round(len(v[0]) * v[1]), round(1e3 * float(np.median(v[0])), 2)) for k, v in w.items() if len(v[0]) > 10000})
    print("    stored baseline:", [round(float(v), 2) for v in w["baseline"][0] if np.isfinite(v)])
print("files of 'nicotinic analysis' without an extension:",
      [n[len(NIC):] for n in files.name if n.startswith(NIC) and "." not in n.split("/")[-1]])
'''),
code("finding-ct-amplitude-tests", '''# The CT mEPSC amplitudes of Figure 4F. The legend prints P = 0.4258 for control against ACh and
# P = 0.0781 for ACh against ACh with DHbE. The dataset's per-cell values, with their stored labels,
# and the exact two-sided Wilcoxon test of each pair of conditions:
w = L.load_pxp(SP + "CT DHßE.pxp")
print("labels:", [x.decode("latin1") for x in w["textWave0"][0]])
c, a, d = (x[np.isfinite(x)] for x in (np.asarray(w[f"wave{k}"][0], float) for k in range(3)))
for name, x, y in [("control vs ACh", c, a), ("ACh vs ACh+DHbE", a, d), ("control vs ACh+DHbE", c, d)]:
    print(f"{name}: {x.mean():.2f} to {y.mean():.2f} pA, higher in {int(np.sum(y > x))} of {len(x)}, "
          f"exact two-sided p = {stats.wilcoxon(x, y, method='exact').pvalue:.4f}")
'''),
]
C[21:21] = new
off = len(new)
J = lambda i: i + off  # old index -> new index for cells after 20

# --- markdown fixes
rep(J(57), "The paper's printed P = 0.0781 equals the control against ACh value here; its P = 0.4258 is not reproduced by any comparison of these values.",
    "The paper prints P = 0.0781 for ACh against ACh with DHbE and P = 0.4258 for control against ACh (Figure 4F legend). Here 0.0781 is the value of control against ACh, a different comparison from the one the paper gives it to, and no comparison of these values gives 0.4258 (cell `finding-ct-amplitude-tests`).")
rep(J(75), "All other comparisons give p >= 0.15.", "All other comparisons give p > 0.14 (the smallest, CC-interneuron latency, p = 0.148).")
assert src(J(78)).startswith("**Result: Partially reproduced.**")
setsrc(J(78), src(J(78)).rstrip("\n") + " The rating of partially reproduced is a judgment of this attempt, not the criterion's: under the criterion's reading (b), every connection changing in the stated direction, together with the four means within tolerance, the workbook's values above meet its condition for reproduced (all four checks print True), and the recomputed amplitudes do not (3 of 4). The outcome was rated partial only because the dataset holds 4 of the paper's 7 connections. As the verified outcome cannot change in this round, a change to reproduced, resting on the workbook's values as fig5-cc-ppr-up and fig7ab do, is proposed in the attempt record for the next verification round.\n")
s = src(J(88))
s = s.replace("| fig6-ct-uepsp-enhanced | partially reproduced |", "| fig6-ct-uepsp-enhanced | partially reproduced (change to reproduced proposed) |")
s = s.replace("(5 s bin medians; the peak reading matches the authors' stored values\nwithin about 1 mV)",
              "(5 s bin medians; for the 1 mM applications the peak reading matches the authors' stored values\nwithin 0.43 mV, and for the 30 uM applications, where there is no response, within 2.64 mV)")
s = s.replace("There are no\nmorphological reconstructions and no immunofluorescence images, so",
              "There are no\nmorphological reconstructions, and no file is named as an immunofluorescence image: of the 771\nimages that can be fetched, 759 are grayscale and 12 are colour images on a light background, none\na coloured signal on a dark background as a fluorescence image would be. So")
s = s.replace("The lab notebooks name no puff application,\nvoltage-clamp recording, MLA, DHbE in a paired recording or mEPSC recording in atropine.",
              "The lab notebooks name no puff application, no 20 uM atropine, no MLA, no DHbE in a paired\nrecording and no mEPSC recording in atropine.")
s = s.replace("**What was found about the dataset.**", "**What was found about the dataset.**", 1)
assert "within 0.43 mV" in s and "771" in s and "20 uM atropine" in s and "proposed" in s
s = s.replace("1J; 4 of 7 CT-presynaptic connections; 5 of 6 TRO connections; 4 of 5 CC cells with DHbE).",
              "1J; 4 of 7 CT-presynaptic connections; 5 of 6 TRO connections; 4 of 5 CC cells with DHbE). The CT\nmEPSC amplitudes give P values that differ from those the paper prints for Figure 4F.")
setsrc(J(88), s)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
print("ok", len(C))
PYEOF
git diff --stat; python $TMPDIR/edit.py && git diff --stat
```

```
ok 93
 entries/yang-2019/reproduce_yang_2019.ipynb | 170 +++++++++++++++++++++++++---
 1 file changed, 155 insertions(+), 15 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json
P="reproduce_yang_2019.ipynb"; nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    if "within 0.43 mV" in s:
        s=s.replace("for the 1 mM applications the peak reading matches the authors' stored values\nwithin 0.43 mV, and for the 30 uM applications, where there is no response, within 2.64 mV",
                    "the peak reading matches the authors' stored values within 0.43 mV for\nthe CT cells and 0.82 mV for the CC cells with 1 mM, and within 2.64 mV for the 30 uM applications,\nwhere there is no response")
        assert "0.82 mV" in s
        c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
git diff reproduce_yang_2019.ipynb | head -60; tail -c 200 reproduce_yang_2019.ipynb | od -c | tail -3
```

```
diff --git a/entries/yang-2019/reproduce_yang_2019.ipynb b/entries/yang-2019/reproduce_yang_2019.ipynb
index da20a212..912e370f 100644
--- a/entries/yang-2019/reproduce_yang_2019.ipynb
+++ b/entries/yang-2019/reproduce_yang_2019.ipynb
@@ -593,6 +593,76 @@
     "    print(f\"{name} ({size} bytes): {ok}\")\n"
    ]
   },
+  {
+   "cell_type": "code",
+   "execution_count": null,
+   "id": "af719f61",
+   "metadata": {
+    "tags": [
+     "finding-sweep0"
+    ]
+   },
+   "outputs": [],
+   "source": [
+    "# In the Igor EPSP analysis files the wave \"sweep0\" is the stored average \"EPSPWave_Average\", not a\n",
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json,re
P="reproduce_yang_2019.ipynb"; nb=json.load(open(P))
for c in nb['cells']:
    t=c['metadata'].get('tags',[])
    s=''.join(c['source'])
    if 'finding-sweep0' in t:
        s=s.replace("name, (label, folder, conds) = next(iter(L.PAIRS.items()))","_, (_, s0_folder, s0_conds) = next(iter(L.PAIRS.items()))")
        s=s.replace('f = L.PA + folder + "/" + next(iter(conds.values()))','s0_file = L.PA + s0_folder + "/" + next(iter(s0_conds.values()))')
        s=s.replace('w = L.load_pxp(f,','s0_w = L.load_pxp(s0_file,').replace('for k in w if','for k in s0_w if')
        s=s.replace('w["EPSPWave_Average"]','s0_w["EPSPWave_Average"]').replace("w['EPSPWave_Amplitude']","s0_w['EPSPWave_Amplitude']")
        s=s.replace("w['sweep0']","s0_w['sweep0']").replace("w['sweep1']","s0_w['sweep1']").replace('print(f"{f}:','print(f"{s0_file}:')
    if 'finding-wave-names' in t:
        s=s.replace('for f in [','for wn_file in [').replace('w = L.load_pxp(NIC + f)','wn_w = L.load_pxp(NIC + wn_file)')
        s=s.replace('print(f, {','print(wn_file, {').replace('in w.items()','in wn_w.items()').replace('w["baseline"]','wn_w["baseline"]')
    if 'finding-ct-amplitude-tests' in t:
        s=s.replace('w = L.load_pxp(SP','ct_w = L.load_pxp(SP').replace('w["textWave0"]','ct_w["textWave0"]').replace('w[f"wave{k}"]','ct_w[f"wave{k}"]')
        s=s.replace('c, a, d = (x[','ct_c, ct_a, ct_d = (x[').replace('[("control vs ACh", c, a), ("ACh vs ACh+DHbE", a, d), ("control vs ACh+DHbE", c, d)]','[("control vs ACh", ct_c, ct_a), ("ACh vs ACh+DHbE", ct_a, ct_d), ("control vs ACh+DHbE", ct_c, ct_d)]')
        s=s.replace('for name, x, y in','for cmp_name, x, y in').replace('print(f"{name}:','print(f"{cmp_name}:')
    c['source']=s.splitlines(keepends=True)
    if any(x.startswith('finding-') for x in t) and t[0] in ('finding-sweep0','finding-wave-names','finding-ct-amplitude-tests'):
        print(s)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
```

```
# In the Igor EPSP analysis files the wave "sweep0" is the stored average "EPSPWave_Average", not a
# sweep, and each file holds one more sweepN wave than stored per-sweep amplitudes. Over the 86 files
# read in the paired-recording check above, then one file in full:
print(f"sweep0 equals EPSPWave_Average in {sum(x for x, _ in s0)} of {len(s0)} files; "
      f"sweepN waves minus per-sweep amplitudes: {dict(collections.Counter(d for _, d in s0))}")
_, (_, s0_folder, s0_conds) = next(iter(L.PAIRS.items()))
s0_file = L.PA + s0_folder + "/" + next(iter(s0_conds.values()))
s0_w = L.load_pxp(s0_file, keep=lambda n: n.startswith(("sweep", "EPSPWave_Average", "EPSPWave_Amplitude")))
sw = sorted((k for k in s0_w if re.fullmatch(r"sweep\d+", k)), key=lambda k: int(k[5:]))
avg = np.asarray(s0_w["EPSPWave_Average"][0], float)
print(f"{s0_file}: {len(sw)} sweepN waves ({sw[0]} to {sw[-1]}), {len(s0_w['EPSPWave_Amplitude'][0])} per-sweep amplitudes; "
      f"max |sweep0 - average| {np.max(np.abs(np.asarray(s0_w['sweep0'][0], float) - avg)) * 1e3:.4f} mV, "
      f"max |sweep1 - average| {np.max(np.abs(np.asarray(s0_w['sweep1'][0], float) - avg)) * 1e3:.3f} mV")

# Wave names in the nicotinic analysis files do not always name the condition. Each long wave of two
# files with its length (s) and median (mV), the file's stored baselines (mV), and the folder's files
# without an extension.
for wn_file in ["21092018 E CTlike 1mM.pxp", "13092018 A CTlike.pxp"]:
    wn_w = L.load_pxp(NIC + wn_file)
    print(wn_file, {k: (round(len(v[0]) * v[1]), round(1e3 * float(np.median(v[0])), 2)) for k, v in wn_w.items() if len(v[0]) > 10000})
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json,re
P="reproduce_yang_2019.ipynb"; nb=json.load(open(P))
for c in nb['cells']:
    if 'finding-sweep0' in c['metadata'].get('tags',[]):
        s=''.join(c['source']); s=re.sub(r'\bsw\b','s0_sw',s); s=re.sub(r'\bavg\b','s0_avg',s); c['source']=s.splitlines(keepends=True)
for i,c in enumerate(nb['cells'][27:],27):
    s=''.join(c['source'])
    for v in ['sel','img','all_img','atro_conc','sw','avg','og_nb','x','y']:
        if re.search(r'\b%s\b'%v,s) and c['cell_type']=='code': print(i,v)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
```

```
27 x
27 y
29 y
59 x
59 y
62 x
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json,re
nb=json.load(open("reproduce_yang_2019.ipynb"))
for i in [27,29,59,62]:
    s=''.join(nb['cells'][i]['source'])
    for m in re.finditer(r'.*\b[xy]\b.*',s): print(i,m.group(0)[:150])
EOF
```

```
27 def wil(x, y, direction):
27     r = L.wilcoxon_readings(x, y, direction)
27     t = stats.ttest_rel(y, x, nan_policy="omit")
29     for y in Y:
29             pc, _ = L.fit_hill(conc, y, p0)
59     labels = [x.decode("latin1") for x in w["textWave0"][0]] if "textWave0" in w else "none"
59     v = [x[np.isfinite(x)] for x in v]
59     print(f"{f}: labels {labels}; values equal to CT DHßE.pxp's: {all(np.allclose(x, y) for x, y in zip(v, (c, a, d)))}; "
59 print("Amplitude CT DHE.pxp:", {k: len(x[0]) for k, x in w.items()}, "(pooled event amplitudes and cumulative distributions)")
59 print(pd.DataFrame([r[:8] for r in ct_num[1:] if isinstance(r[0], str)], columns=[str(x) for x in ct_num[0][:8]]).to_string(index=False))
62 print("Frequency CC (TRO DHßE).pxp:", {k: len(x[0]) for k, x in w.items()})
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - > $TMPDIR/t23.py <<'EOF'
import json
nb=json.load(open("reproduce_yang_2019.ipynb"))
c=[c for c in nb['cells'] if ''.join(c['source']).startswith('# The lab notebooks')][0]
s=''.join(c['source'])
i=s.index('KW = {')
print("import pickle,os,re,collections,pandas as pd\nfiles,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))\nog_nb={p:(v[0],None,v[2]) for p,v in res.items()}\nog_text = {p: v[2] for p, v in og_nb.items()}\n"+s[i:])
fs=[c for c in nb['cells'] if c['metadata'].get('tags',[None])[0] in ('finding-wave-names','finding-ct-amplitude-tests','finding-sweep0')]
print("import numpy as np\nfrom scipy import stats\nimport l6ach as L\nNIC = L.ACH + 'nicotinic analysis/'\nSP = L.ACH + 'SPon analysis DHßE TRO/'\ns0=[(True,1)]*84+[(False,1),(False,21)]")
for f in fs: print(''.join(f['source']))
EOF
time PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/t23.py
```

```
Exit code 1
200 lab notebooks; notebooks naming each condition: {'ACh 100uM': 33, 'ACh 30uM': 92, '1 mM': 57, 'puff': 0, 'ATRO': 55, 'TRO': 27, 'PIR': 23, 'DHbE': 18, 'MLA': 0, 'MEC': 47, 'voltage clamp': 0, 'TTX': 29}
with TTX and ATRO (mEPSCs in atropine): []
with DHbE: ['BC 19022019 B.xls', 'BC 21022019 A.xls', 'BC 21022019 B.xls', 'BC 22022019 A.xls', 'BC 22022019 B.xls', 'BC 22022019 C.xls', 'BC 22022019 D.xls', 'BC 28022019 A.xls', 'BC 28022019 B.xls', 'BC 28022019 C.xls', 'BC 28022019 D.xls', 'BC 09012019 A.xls', 'BC 09012019 C.xls', 'BC 09012019 D.xls', 'BC 13032019 A.xls', 'BC 13032019 B.xls', 'BC 13032019 C.xls', 'BC 13032019 D.xls']
with 100 uM ACh and no MEC (bath ACh without blockers): ['BC 16062019 A.xls', 'BC 16062019 B.xls', 'BC 16062019 C.xls', 'BC 16062019 D.xls', 'BC 19062019 A.xls', 'BC 19062019 B.xls', 'BC 19062019 C.xls', 'BC 19062019 D.xls']

notebooks by kind: {'paired recording': 83, '1 mM ACh': 30, 'other': 26, 'dose-response series': 25, 'mEPSC (TTX)': 24, 'ACh in MEC': 12}
naming ACh 100uM: {'dose-response series': 25, 'other': 8}
naming ATRO: {'1 mM ACh': 30, 'dose-response series': 20, 'other': 4, 'paired recording': 1}
naming TRO: {'paired recording': 16, 'mEPSC (TTX)': 10, 'ACh in MEC': 1}
naming PIR: {'paired recording': 16, 'ACh in MEC': 7}
naming DHbE: {'mEPSC (TTX)': 15, '1 mM ACh': 3}
naming TTX: {'mEPSC (TTX)': 24, 'dose-response series': 5}
naming TRO or PIR: {'paired recording': 31, 'mEPSC (TTX)': 10, 'ACh in MEC': 8}
atropine concentrations named next to the word: {'200nm': 23}
DHbE notebooks: {'BC 19022019 B.xls': 'mEPSC (TTX)', 'BC 21022019 A.xls': 'mEPSC (TTX)', 'BC 21022019 B.xls': 'mEPSC (TTX)', 'BC 22022019 A.xls': 'mEPSC (TTX)', 'BC 22022019 B.xls': 'mEPSC (TTX)', 'BC 22022019 C.xls': 'mEPSC (TTX)', 'BC 22022019 D.xls': 'mEPSC (TTX)', 'BC 28022019 A.xls': 'mEPSC (TTX)', 'BC 28022019 B.xls': 'mEPSC (TTX)', 'BC 28022019 C.xls': 'mEPSC (TTX)', 'BC 28022019 D.xls': 'mEPSC (TTX)', 'BC 09012019 A.xls': '1 mM ACh', 'BC 090120
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json,re
P="reproduce_yang_2019.ipynb"; nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source']); t=c['metadata'].get('tags',[])
    if 'finding-sweep0' in t:
        old_tail=s[s.index('s0_avg = '):]
        new_tail='''s0_avg = np.asarray(s0_w["EPSPWave_Average"][0], float)
s0_diff = {k: np.max(np.abs(np.asarray(s0_w[k][0], float)[:len(s0_avg)] - s0_avg[:len(s0_w[k][0])])) * 1e3 for k in ["sweep0", "sweep1"]}
print(f"{s0_file}: {len(s0_sw)} sweepN waves ({s0_sw[0]} to {s0_sw[-1]}), {len(s0_w['EPSPWave_Amplitude'][0])} per-sweep amplitudes; "
      f"max |sweep0 - average| {s0_diff['sweep0']:.4f} mV, max |sweep1 - average| {s0_diff['sweep1']:.3f} mV")
'''
        s=s.replace(old_tail,new_tail)
    if s.startswith('# The lab notebooks'):
        old='''atro_conc = collections.Counter(m.replace(" ", "").lower() for t in og_text.values()
                                for m in re.findall(r"atro\\w*\\W{0,3}(\\d+\\s*[nµu]M)", t, re.I))'''
        assert old in s
        s=s.replace(old,'''atro_conc = collections.Counter((m[0] or m[1]).replace(" ", "").lower() for t in og_text.values()
                                for m in re.findall(r"(\\d+\\s*[nµu]M)\\W{0,3}atro|atro\\w*\\W{0,3}(\\d+\\s*[nµu]M)", t, re.I))''')
        s=s.replace('print("atropine concentrations named next to the word:", dict(atro_conc))','print("atropine concentrations named next to the word (occurrences):", dict(atro_conc))')
    c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
python - > $TMPDIR/t23.py <<'EOF'
import json
nb=json.load(open("reproduce_yang_2019.ipynb"))
c=[c for c in nb['cells'] if ''.join(c['source']).startswith('# The lab notebooks')][0]
s=''.join(c['source'])
i=s.index('ogk["kind"]')
print("import pickle,os,re,collections,pandas as pd\nfiles,res=pickle.load(open(os.environ['TMPDIR']+'/og.pkl','rb'))\nog_nb={p:(v[0],None,v[2]) for p,v in res.items()}\nog_text = {p: v[2] for p, v in og_nb.items()}\n"+s[s.index('KW = {'):s.index('print(f"{len(ogk)}')]+s[s.index('def og_series'):s.index('print("DHbE notebooks')])
fs=[c for c in nb['cells'] if c['metadata'].get('tags',[None])[0] in ('finding-wave-names','finding-ct-amplitude-tests','finding-sweep0')]
print("import numpy as np\nfrom scipy import stats\nimport l6ach as L\nNIC = L.ACH + 'nicotinic analysis/'\nSP = L.ACH + 'SPon analysis DHßE TRO/'\ns0=[(True,1)]*84+[(False,1),(False,21)]\nfiles=files")
for f in fs: print(''.join(f['source']))
EOF
time PYTHONPATH=. ../../executed/yang-2019/.venv/bin/python $TMPDIR/t23.py 2>&1 | grep -v "^  BC"
```

```
notebooks by kind: {'paired recording': 83, '1 mM ACh': 30, 'other': 26, 'dose-response series': 25, 'mEPSC (TTX)': 24, 'ACh in MEC': 12}
naming ACh 100uM: {'dose-response series': 25, 'other': 8}
naming ATRO: {'1 mM ACh': 30, 'dose-response series': 20, 'other': 4, 'paired recording': 1}
naming TRO: {'paired recording': 16, 'mEPSC (TTX)': 10, 'ACh in MEC': 1}
naming PIR: {'paired recording': 16, 'ACh in MEC': 7}
naming DHbE: {'mEPSC (TTX)': 15, '1 mM ACh': 3}
naming TTX: {'mEPSC (TTX)': 24, 'dose-response series': 5}
naming TRO or PIR: {'paired recording': 31, 'mEPSC (TTX)': 10, 'ACh in MEC': 8}
atropine concentrations named next to the word (occurrences): {'200nm': 42}
sweep0 equals EPSPWave_Average in 84 of 86 files; sweepN waves minus per-sweep amplitudes: {1: 85, 21: 1}
Acetylcholine modulation in S1 cortex layer 6/L6A paired ACh analysis/e-e/BC30072015 P20 Analysis/control.pxp: 42 sweepN waves (sweep0 to sweep41), 41 per-sweep amplitudes; max |sweep0 - average| 0.0000 mV, max |sweep1 - average| 1.157 mV
21092018 E CTlike 1mM.pxp {'ctrl': (300, -68.59), 'I_hold': (600, 0.0), '30µM': (50, -69.19), 'wash1': (370, -73.28), 'Vmem': (50, -75.56), 'wash2': (600, -75.69), 'Vmem_full': (1370, -73.98)}
    stored baseline: [-75.09]
13092018 A CTlike.pxp {'ctrl': (300, -71.09), 'I_hold': (510, 0.0), '1mM ACh': (50, -71.63), 'washout': (600, -69.88), '30µM': (510, -70.44), 'Vmem_full': (1460, -70.75)}
    stored baseline: [-71.3, -71.3, -71.27]
files of 'nicotinic analysis' without an extension: ['13092018 B CTlike']
labels: ['ctrl', 'Ach', 'DH§E']
control vs ACh: 8.87 to 8.07 pA, higher in 2 of 7, exact two-sided p = 0.0781
ACh vs ACh+DHbE: 8.07 to 9.10 pA, higher in 7 of 7, exact two-sided p = 0.0156
control vs ACh+DHbE: 8.87 to 9.10 pA, higher in 4 of 7, exact two-sided p = 0.6875
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/^pandas$/pandas\npillow/' entries/yang-2019/requirements.in; cat entries/yang-2019/requirements.in; python tools/entry.py lock entries/yang-2019 2>&1 | tail -5; git diff --stat
```

```
aiohttp
fsspec
igor2
numbers-parser
numpy
openpyxl
pandas
pillow
requests
scipy
xlrd
wrote yang-2019/requirements.lock.txt (Python 3.13, with hashes)
 entries/yang-2019/reproduce_yang_2019.ipynb | 171 +++++++++++++++++++++++++---
 entries/yang-2019/requirements.in           |   1 +
 entries/yang-2019/requirements.lock.txt     |  85 ++++++++++++++
 3 files changed, 242 insertions(+), 15 deletions(-)
```

**Agent calls Bash**

```bash
cd  git diff entries/yang-2019/requirements.lock.txt | grep "^[+-][a-z]"
```

```
+pillow==13.0.0 \
```

**Agent calls Bash**

```bash
cd  grep -n "def entry_hash" -A20 tools/entry.py
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
p="README.md"; s=open(p).read()
reps=[("| ACh enhances CT-presynaptic connections (Fig 6) | Partially reproduced |","| ACh enhances CT-presynaptic connections (Fig 6) | Partially reproduced (a change to reproduced is proposed) |"),
("the counts of cells and connections against the paper; and inventories of the FoxP2 folder and of the conditions named in the lab notebooks beside the raw recordings.",
 "the counts of cells and connections against the paper; inventories of the FoxP2 folder and of the conditions and kinds of recording named in the lab notebooks beside the raw recordings; and the colours of every image in the dataset."),
("The dataset holds no immunofluorescence images, and four files whose names contain \"?\" cannot be fetched.",
 "No file is named as an immunofluorescence image, and none of the 771 images that can be fetched is a coloured signal on a dark background, as a fluorescence image would be (759 are grayscale, 12 are colour bright-field views). The CT mEPSC amplitudes give P values that differ from those printed for Figure 4F, the folder's EPSP analysis files hold the average as their first sweep, and four files whose names contain \"?\" cannot be fetched."),
("It takes about twelve minutes, most of it streaming\n  about 2 GB","It takes about 18 minutes, most of it streaming\n  about 2 GB")]
for a,b in reps:
    assert a in s, a[:50]; s=s.replace(a,b)
open(p,"w").write(s)
p="entry.yaml"; s=open(p).read(); s=s.replace("runtime_minutes: 12","runtime_minutes: 18"); open(p,"w").write(s)
EOF
grep -n "runtime" entry.yaml; grep -n "18 minutes\|2 GB" README.md
```

```
15:  runtime_minutes: 18
53:- `reproduce_yang_2019.ipynb`: the analysis. It takes about 18 minutes, most of it streaming
54:  about 2 GB of analysis files from the EBRAINS data proxy.
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/yang-2019 2>&1 | tail -30; date -u
```

```
Tue Dec 15 16:23:12 UTC 2026
error: entries/yang-2019/reproduce_yang_2019.ipynb: reads an image file; figures must be computed from the data
1 error(s)
Tue Dec 15 16:23:18 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "reads an image file" -B25 tools/entry.py | head -50
```

```
469-                nb = nbformat.read(entry_dir / notebook, as_version=4)
470-                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
471-                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
472-    return report
473-
474-
475-def _local_data(code: str, start: int) -> bool:
476-    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
477-    the one local path an entry on a local dataset may name."""
478-    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
479-    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')
480-
481-
482-# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
483-# from one run to the next (docs/protocol.md, Author, step 3).
484-UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
485-GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")
486-
487-
488-def _derivation_checks(report: Report, where, code: str) -> None:
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "READS_A_FIGURE =" -A4 tools/entry.py
```

```
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75-LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76-LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
77-
78-
```

**Agent calls Bash**

```bash
cd  grep -n "_derivation_checks(" tools/entry.py
```

```
249:        _derivation_checks(report, rel / name, code)
252:            _derivation_checks(report, rel / name, (entry_dir / name).read_text())
488:def _derivation_checks(report: Report, where, code: str) -> None:
```

**Agent calls Bash**

```bash
cd  grep -n "latest verification\|verified outcome\|may not differ\|agreed with" tools/*.py | head
```

```
tools/build_site.py:3047:        code = (f" In {round(100 * n_code / n_papers)}% of the papers, the published code disagreed with the paper."
tools/build_site.py:3860:    tier_note = {"runs": "No verification has agreed with every outcome yet."}
tools/build_site.py:3867:         "values": {k: f"{label}. " + tier_note.get(k, "The latest verification is of kind "
tools/entry.py:447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
```

**Agent calls Bash**

```bash
cd  sed -n 420,450p tools/entry.py
```

```
report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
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
                                        "tested, not `data_missing`")
                if outcome.get("outcome") != "blocked" and not attempt.get("inputs"):
                    report.error(where, f"claim {outcome.get('claim')!r} was tested on data in another archive; "
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/yang-2019; python - <<'EOF'
import json
P="reproduce_yang_2019.ipynb"; nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    if s.startswith("# The folder's images"):
        s=s[:s.index("\n\n# Every image of the dataset")]+"\n"
        c['source']=s.splitlines(keepends=True)
    if s.startswith("## Summary"):
        old="There are no\nmorphological reconstructions, and no file is named as an immunofluorescence image: of the 771\nimages that can be fetched, 759 are grayscale and 12 are colour images on a light background, none\na coloured signal on a dark background as a fluorescence image would be. So"
        assert old in s
        s=s.replace(old,"There are no\nmorphological reconstructions, and no file is named as an immunofluorescence image (FoxP2, M4,\nAlexa, fluorescence or staining), so")
        c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
p="README.md"; s=open(p).read()
a="No file is named as an immunofluorescence image, and none of the 771 images that can be fetched is a coloured signal on a dark background, as a fluorescence image would be (759 are grayscale, 12 are colour bright-field views)."
assert a in s; s=s.replace(a,"No file has a name that identifies it as an immunofluorescence image (FoxP2, M4, Alexa, fluorescence or staining).")
s=s.replace("; and the colours of every image in the dataset.",".").replace("the counts of cells and connections against the paper; inventories","the counts of cells and connections against the paper; and inventories")
open(p,"w").write(s)
EOF
sed -i '/^pillow$/d' requirements.in; git checkout requirements.lock.txt; git diff README.md; python - <<'EOF'
import json
nb=json.load(open("reproduce_yang_2019.ipynb"))
for c in nb['cells']:
    s=''.join(c['source'])
    if s.startswith("## Summary"): print(s[-1500:])
EOF
```

```
Updated 1 path from the index
diff --git a/entries/yang-2019/README.md b/entries/yang-2019/README.md
index 3848fabe..8512a7ea 100644
--- a/entries/yang-2019/README.md
+++ b/entries/yang-2019/README.md
@@ -26,7 +26,7 @@ Table 1).
 | ACh raises PPR at CC-presynaptic connections (Fig 5) | Reproduced, on an assumption |
 | ACh raises CV and failure rate (Fig 5E) | Reproduced, on an assumption |
 | Rise time, latency and decay time unchanged (Supp Table 1) | Reproduced |
-| ACh enhances CT-presynaptic connections (Fig 6) | Partially reproduced |
+| ACh enhances CT-presynaptic connections (Fig 6) | Partially reproduced (a change to reproduced is proposed) |
 | TRO reverses the ACh effect at CC-presynaptic connections (Fig 7A,B) | Reproduced, on an assumption |
 | PPR with ACh and TRO below control (Fig 7B) | Reproduced, on an assumption |
 | One CC-CT pair recovers with PIR and TRO, not PIR alone (Supp Fig 5) | Reproduced |
@@ -42,15 +42,15 @@ Checks made on the data: the nicotinic traces' sampling (10 kHz, volts) and appl
 (50 to 70 s); the agreement of the membrane potentials measured here with the values the authors
 stored in each file and in the summary files; the agreement of the uEPSP amplitudes and PPRs
 recomputed from the sweeps with the summary workbook (amplitudes match closely; CV and failure
-rate less so); the agreement of the folder's several mEPSC summary files with each other and with the Numbers sheets; the counts of cells and connections against the paper; and inventories of the FoxP2 folder and of the conditions named in the lab notebooks beside the raw recordings. Several experiments hold
+rate less so); the agreement of the folder's several mEPSC summary files with each other and with the Numbers sheets; the counts of cells and connections against the paper; and inventories of the FoxP2 folder and of the conditions and kinds of recording named in the lab notebooks beside the raw recordings. Several experiments hold
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/It takes about 18 minutes/It takes about 15 minutes/' entries/yang-2019/README.md; sed -i 's/runtime_minutes: 18/runtime_minutes: 15/' entries/yang-2019/entry.yaml; git diff --stat; date -u; python tools/entry.py all entries/yang-2019 2>&1 | tail -30; date -u
```

```
entries/yang-2019/README.md                 |   8 +-
 entries/yang-2019/entry.yaml                |   2 +-
 entries/yang-2019/reproduce_yang_2019.ipynb | 142 +++++++++++++++++++++++++---
 3 files changed, 133 insertions(+), 19 deletions(-)
Tue Dec 15 16:23:51 UTC 2026
Installed kernelspec registry-yang-2019 in executed/yang-2019/.venv/share/jupyter/kernels/registry-yang-2019
0 error(s)
pass  reproduce_yang_2019.ipynb  (919 s)
Tue Dec 15 16:39:19 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/yang-2019/reproduce_yang_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c['metadata'].get('tags',[])
    if any(x in t for x in ['finding-sweep0','finding-wave-names','finding-ct-amplitude-tests']) or ''.join(c['source']).startswith(('# The lab notebooks','print(f"notebook ran')):
        print('=====',i,t)
        for o in c.get('outputs',[]): print(''.join(o.get('text',''))[-2500:] if 'text' in o else o)
# compare claim outputs to previous executed (git HEAD)
EOF
git show HEAD:executed/yang-2019/reproduce_yang_2019.ipynb > /dev/null 2>&1 && echo tracked || echo "executed not tracked"
```

```
===== 21 ['finding-sweep0']
sweep0 equals EPSPWave_Average in 84 of 86 files; sweepN waves minus per-sweep amplitudes: {1: 85, 21: 1}

Acetylcholine modulation in S1 cortex layer 6/L6A paired ACh analysis/e-e/BC30072015 P20 Analysis/control.pxp: 42 sweepN waves (sweep0 to sweep41), 41 per-sweep amplitudes; max |sweep0 - average| 0.0000 mV, max |sweep1 - average| 1.157 mV

===== 22 ['finding-wave-names']
21092018 E CTlike 1mM.pxp {'ctrl': (300, -68.59), 'I_hold': (600, 0.0), '30µM': (50, -69.19), 'wash1': (370, -73.28), 'Vmem': (50, -75.56), 'wash2': (600, -75.69), 'Vmem_full': (1370, -73.98)}
    stored baseline: [-75.09]

13092018 A CTlike.pxp {'ctrl': (300, -71.09), 'I_hold': (510, 0.0), '1mM ACh': (50, -71.63), 'washout': (600, -69.88), '30µM': (510, -70.44), 'Vmem_full': (1460, -70.75)}
    stored baseline: [-71.3, -71.3, -71.27]
files of 'nicotinic analysis' without an extension: ['13092018 B CTlike']

===== 23 ['finding-ct-amplitude-tests']
labels: ['ctrl', 'Ach', 'DH§E']
control vs ACh: 8.87 to 8.07 pA, higher in 2 of 7, exact two-sided p = 0.0781
ACh vs ACh+DHbE: 8.07 to 9.10 pA, higher in 7 of 7, exact two-sided p = 0.0156
control vs ACh+DHbE: 8.87 to 9.10 pA, higher in 4 of 7, exact two-sided p = 0.6875

===== 26 ['sanity']
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/yang-2019/reproduce_yang_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c['metadata'].get('tags',[])
    if any(x in t for x in ['claim:supp4-cc-mepsc-dhbe','claim:fig6-ct-uepsp-enhanced']):
        print('=====',i,t)
        for o in c.get('outputs',[]): print(''.join(o.get('text',''))[:1500])
EOF
```

```
===== 62 ['claim:supp4-cc-mepsc-dhbe']
Frequency CC (TRO DHßE).pxp: {'wave0': 935, 'wave1': 671, 'wave2': 935, 'wave3': 711, 'ctrl': 100, 'ACh': 100, 'TRO': 100, 'TRODHE': 100}

             cell cond  freq_Hz  n_events_listed  amp_listed_pA
    BC 21022019 B ctrl     3.74               61         10.988
    BC 21022019 B  ach     3.30               61          9.747
    BC 21022019 B  tro     4.33               61          9.934
    BC 21022019 B dhbe     3.51               61          9.552
    BC 21022019 C ctrl     2.42               61          8.752
    BC 21022019 C  ach     0.96               61          8.860
    BC 21022019 C  tro     1.52               61          8.903
    BC 21022019 C dhbe     1.08               61          7.632
BC 21022019 E new ctrl     1.61               30          9.973
BC 21022019 E new  ach     1.03               30          7.765
BC 21022019 E new  tro     1.58               30          8.561
BC 21022019 E new dhbe     0.86               30          8.614
    BC 28022019 B ctrl     2.63               61          8.656
    BC 28022019 B  ach     2.19               61          7.358
    BC 28022019 B  tro     2.98               61          8.193
    BC 28022019 B dhbe     2.48               61          7.653
[... 17 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "  notes: Not tested. No analysis file of the dataset holds the bath application of 100 uM ACh in current clamp.\n    Of the 200 lab notebooks beside the raw HEKA files (OG data), 8 name 100 uM ACh without mecamylamine or 1 mM\n    (BC 16062019 A to D and BC 19062019 A to D; 3 CC, 3 CT, one FS and one cell without a type), against the paper's\n    29 cells; the other 25 naming 100 uM ACh are dose-response series. Their recordings are raw HEKA files (.dat),\n    which this attempt did not read (no HEKA reader is used), and no file ties them to the paper's figures.",
 "new_string": "  notes: Not tested. No analysis file of the dataset holds the bath application of 100 uM ACh in current clamp.\n    Of the 200 lab notebooks beside the raw HEKA files (OG data), 33 name 100 uM ACh. 25 are dose-response series,\n    and 8 (BC 16062019 A to D and BC 19062019 A to D) record control, 100 uM ACh and wash in one cell each, with\n    the cell types FS, CC, CT, CT, none, CC, CC and CT (3 CC, 3 CT, one FS and one cell without a type), against\n    the paper's 29 cells. Their recordings are raw HEKA files (.dat), which this attempt did not read (no HEKA reader\n    is used), and no file ties them to the paper's figures."
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "  notes: Not tested. No analysis file holds the voltage-clamp ACh currents with 20 uM atropine. None of the 200\n    lab notebooks under OG data uses the words voltage clamp or VC; the 55 that name atropine are the 1 mM ACh experiments\n    in 200 nM atropine and dose-response series. Their recordings are raw HEKA files (.dat), which this attempt\n    did not read (no HEKA reader is used), and no file ties them to the paper's figures.",
 "new_string": "  notes: Not tested. No analysis file holds the voltage-clamp ACh currents with 20 uM atropine. Of the 200 lab\n    notebooks under OG data, the 55 that name atropine are 30 applications of 1 mM ACh, 20 dose-response series,\n    one paired recording and 4 others (an L5 neuron given 30 uM ACh in atropine, and three interneurons given 30\n    uM ACh and then ACh with atropine). The only atropine concentration written beside the word is 200 nM (42 times);\n    none names 20 uM. The notebooks do not state the recording mode (the words voltage clamp and VC appear in none,\n    not even the mEPSC notebooks, which are voltage-clamp recordings), so that search shows nothing about it. The\n    recordings are raw HEKA files (.dat), which this attempt did not read (no HEKA reader is used), and no file ties\n    them to the paper's figures."
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "  notes: Not tested. No analysis file holds the puff responses with TRO or PIR, and none of the 200 lab notebooks\n    under OG data names a puff application; those naming TRO or PIR are paired recordings and mEPSC recordings.\n    Their recordings are raw HEKA files (.dat), which this attempt did not read (no HEKA reader is used), and no\n    file ties them to the paper's figures.",
 "new_string": "  notes: Not tested. No analysis file holds the puff responses with TRO or PIR, and none of the 200 lab notebooks\n    under OG data names a puff application. Those naming TRO or PIR are 31 paired recordings, 10 mEPSC recordings\n    and 8 bath applications of 30 uM ACh in mecamylamine followed by ACh with PIR (7) or TRO (1), in BC 04062019\n    B to D, BC 06062019 AB, CD and EF and BC 29052019 A and B. Those 8 are bath applications, and the claim's experiment\n    is a puff application (Methods and Figure 1 legend). Their recordings are raw HEKA files (.dat), which this attempt\n    did not read (no HEKA reader is used), and no file ties them to the paper's figures."
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/yang-2019/reproduce_yang_2019.ipynb'))
for c in nb['cells']:
    s=''.join(c['source'])
    if s.startswith('# The lab notebooks'):
        out=''.join(''.join(o.get('text','')) for o in c['outputs'])
        print(out[:1800])
"
```

```
200 lab notebooks; notebooks naming each condition: {'ACh 100uM': 33, 'ACh 30uM': 92, '1 mM': 57, 'puff': 0, 'ATRO': 55, 'TRO': 27, 'PIR': 23, 'DHbE': 18, 'MLA': 0, 'MEC': 47, 'voltage clamp': 0, 'TTX': 29}
with TTX and ATRO (mEPSCs in atropine): []
with DHbE: ['BC 19022019 B.xls', 'BC 21022019 A.xls', 'BC 21022019 B.xls', 'BC 22022019 A.xls', 'BC 22022019 B.xls', 'BC 22022019 C.xls', 'BC 22022019 D.xls', 'BC 28022019 A.xls', 'BC 28022019 B.xls', 'BC 28022019 C.xls', 'BC 28022019 D.xls', 'BC 09012019 A.xls', 'BC 09012019 C.xls', 'BC 09012019 D.xls', 'BC 13032019 A.xls', 'BC 13032019 B.xls', 'BC 13032019 C.xls', 'BC 13032019 D.xls']
with 100 uM ACh and no MEC (bath ACh without blockers): ['BC 16062019 A.xls', 'BC 16062019 B.xls', 'BC 16062019 C.xls', 'BC 16062019 D.xls', 'BC 19062019 A.xls', 'BC 19062019 B.xls', 'BC 19062019 C.xls', 'BC 19062019 D.xls']

notebooks by kind: {'paired recording': 83, '1 mM ACh': 30, 'other': 26, 'dose-response series': 25, 'mEPSC (TTX)': 24, 'ACh in MEC': 12}
naming ACh 100uM: {'dose-response series': 25, 'other': 8}
naming ATRO: {'1 mM ACh': 30, 'dose-response series': 20, 'other': 4, 'paired recording': 1}
naming TRO: {'paired recording': 16, 'mEPSC (TTX)': 10, 'ACh in MEC': 1}
naming PIR: {'paired recording': 16, 'ACh in MEC': 7}
naming DHbE: {'mEPSC (TTX)': 15, '1 mM ACh': 3}
naming TTX: {'mEPSC (TTX)': 24, 'dose-response series': 5}
naming TRO or PIR: {'paired recording': 31, 'mEPSC (TTX)': 10, 'ACh in MEC': 8}
atropine concentrations named next to the word (occurrences): {'200nm': 42}
DHbE notebooks: {'BC 19022019 B.xls': 'mEPSC (TTX)', 'BC 21022019 A.xls': 'mEPSC (TTX)', 'BC 21022019 B.xls': 'mEPSC (TTX)', 'BC 22022019 A.xls': 'mEPSC (TTX)', 'BC 22022019 B.xls': 'mEPSC (TTX)', 'BC 22022019 C.xls': 'mEPSC (TTX)', 'BC 22022019 D.xls':
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "    fluorescence or staining. Seen while preparing (not run in the notebook, and not the basis of the block): the\n    images opened were rig infrared views and bright-field biocytin views.'",
 "new_string": "    fluorescence or staining. Seen while preparing (not run in the notebook, and not the basis of the block): the\n    images opened were rig infrared views and bright-field biocytin views. The notebook shows only that no file\n    name refers to a stain; the content of the images could not be checked in it, as the registry''s checks do not\n    let an entry decode image files. On what the outputs show, the reason is metadata_insufficient, and a change\n    of reason is proposed (verifier, round 2).'\n  proposed:\n    outcome: blocked\n    blocked_by: metadata_insufficient\n    reason: The notebook shows only that no file name in the dataset refers to FoxP2, M4, a fluorescent dye or staining\n      (the image inventory of the FoxP2 folder and the search of all file names). It does not show that no image\n      holds the staining, as the image contents are not examined in the notebook. So what the outputs show is that\n      no file is identified as the immunostaining, which is metadata_insufficient, as the round-2 verifier said."
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "    two label their waves control, ACh and DHbE in that order, and the Summary sheet of ''spon 20190225 CT.numbers''\n    lists the same values under the same headings; ''Amplitude CT DHE.pxp'' holds pooled events only. The paper\n    prints P = 0.4258 and 0.0781; the dataset''s control against ACh gives 0.0781, and no comparison gives 0.4258\n    (see the findings).'",
 "new_string": "    two label their waves control, ACh and DHbE in that order, and the Summary sheet of ''spon 20190225 CT.numbers''\n    lists the same values under the same headings; ''Amplitude CT DHE.pxp'' holds pooled events only. The Figure\n    4F legend prints P = 0.4258 for control against ACh and P = 0.0781 for ACh against ACh with DHbE. Here 0.0781\n    is the value of control against ACh, a different comparison from the one the paper gives it to, and no comparison\n    of these values gives 0.4258 (finding-ct-amplitude-tests).'"
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "    control, ACh, TRO and DHbE only. None of the 200 lab notebooks under OG data names both TTX and atropine; the\n    mEPSC notebooks (those naming TTX) name DHbE, TRO or mecamylamine.'",
 "new_string": "    control, ACh, TRO and DHbE only. None of the 200 lab notebooks under OG data names both TTX and atropine; the\n    29 naming TTX are 24 mEPSC recordings and 5 dose-response series.'"
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "and not with the text. All other comparisons give p >= 0.15 (CC-CC latency 0.94, decay 0.30; CC-interneuron\n    latency 0.15).",
 "new_string": "and not with the text. All other comparisons give p > 0.14 (CC-CC latency 0.94, decay 0.30; CC-interneuron\n    latency 0.148, the smallest)."
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "    AB, whose second response in ACh is below baseline). The effect holds in the 4 connections the dataset has.\n  deviations:",
 "new_string": "    AB, whose second response in ACh is below baseline). The effect holds in the 4 connections the dataset has.\n    The rating of partially reproduced is a judgment of this attempt, not the criterion's. Under the criterion's\n    reading (b), every connection changing in the stated direction, with the four means within tolerance, reading\n    W meets its condition for reproduced (all four checks print True); reading R does not (amplitude up in 3 of\n    4). The outcome was rated partial only because the dataset holds 4 of the paper's 7 connections. A change to\n    reproduced is proposed for the next round, as the verified outcome cannot change in round 2.\n  proposed:\n    outcome: reproduced\n    reason: The criterion decides the outcome, and under its reading (b) (every connection changes in the stated\n      direction) with the four means within tolerance, the workbook's values (reading W) meet its condition for reproduced\n      on the 4 connections in the dataset (cell claim:fig6-ct-uepsp-enhanced prints True for all four checks). The\n      partial rating rested only on the dataset holding 4 of the paper's 7 connections, which the criterion does not\n      make a condition. The proposed outcome rests on reading W, as fig5-cc-ppr-up and fig7ab-tropicamide-blocks-cc\n      do, and would carry assumed true; on the recomputed values (reading R) the amplitude rises in 3 of 4 connections\n      only. The missing connections stay recorded as a deviation and in finding-missing-cells.\n  deviations:"
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/yang-2019-01.yaml",
 "old_string": "    no such connection. The one CT-presynaptic connection with a later condition, BC 19122017 CD, has ACh with PIR\n    and ACh with PIR and mecamylamine. Of the 200 lab notebooks under OG data, none names MLA, and the 18 naming\n    DHbE are mEPSC recordings and 1 mM ACh experiments, none a paired recording.",
 "new_string": "    no such connection. The one CT-presynaptic connection with a later condition, BC 19122017 CD, has ACh with PIR\n    and ACh with PIR and mecamylamine. Of the 200 lab notebooks under OG data, none names MLA, and the 18 naming\n    DHbE are 15 mEPSC recordings (naming TTX) and 3 applications of 1 mM ACh in atropine (BC 09012019 A, C and D),\n    none a paired recording."
}
```

```
The file attempts/yang-2019-01.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p="attempts/yang-2019-01.yaml"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a[:60]; s=s.replace(a,b)
rep("""- kind: metadata_insufficient
  about: data
  severity: minor
  statement: In the Igor EPSP analysis files""","""- kind: metadata_insufficient
  about: data
  severity: minor
  notebook: reproduce_yang_2019.ipynb
  output: finding-sweep0
  statement: In the Igor EPSP analysis files""")
rep("""- kind: metadata_insufficient
  about: data
  severity: minor
  statement: Wave names in the nicotinic""","""- kind: metadata_insufficient
  about: data
  severity: minor
  notebook: reproduce_yang_2019.ipynb
  output: finding-wave-names
  statement: Wave names in the nicotinic""")
# remove stale duplicate finding 9
dup9 = s[s.index("- kind: other\n  about: paper\n  statement: The text and Supplementary Table 1"):s.index("- kind: paper_inconsistency")]
assert "Only the normal approximation" not in dup9 and dup9.count("- kind")==1
s=s.replace(dup9,"")
# remove stale methods_unavailable (old 12)
i=s.index("- kind: methods_unavailable\n  statement: Questions for the paper's authors on the uEPSP measures.")
j=s.index("- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_yang_2019.ipynb\n  output: finding-question-mark-names")
assert s[i:j].count("- kind")==1 and "0.60" in s[i:j]
s=s[:i]+s[j:]
rep("- kind: code_mismatch\n  statement: Questions for the paper's authors on the uEPSP measures and tests.",
    "- kind: methods_unavailable\n  statement: Questions for the paper's authors on the uEPSP measures and tests.")
new = """- kind: other
  about: data
  severity: major
  notebook: reproduce_yang_2019.ipynb
  output: finding-ct-amplitude-tests
  statement: The CT mEPSC amplitudes of Figure 4F in 'CT DHßE.pxp' (the same 7 per-cell values as 'Amplitude CT (DH).pxp',
    'Amplitude.pxp' and the Numbers sheet, labelled control, ACh, DHbE) do not give the P values the figure legend
    prints. The legend gives P = 0.4258 for control against ACh and 0.0781 for ACh against ACh with DHbE. The files
    give exact two-sided Wilcoxon p = 0.0781 for control against ACh and 0.0156 for ACh against ACh with DHbE (higher
    in 7 of 7 cells), and no comparison gives 0.4258. An analysis of these files finds DHbE raising the amplitude,
    where the paper reports no change. The files do not show whether their values or labels differ from those behind
    the figure, or whether the legend has the values in the wrong place.
"""
s=s.rstrip("\n")
k=s.index("verifications:\n")
s=s[:k]+new+s[k:]+"\n"
open(p,"w").write(s)
EOF
awk '/^findings:/,/^verifications:/' attempts/yang-2019-01.yaml | grep -n "^- kind\|output:"
```

```
2:- kind: data_missing
6:  output: finding-missing-cells
14:- kind: data_missing
18:  output: finding-no-reconstructions
23:- kind: metadata_insufficient
27:  output: finding-no-index
33:- kind: metadata_error
37:  output: finding-tro-column
44:- kind: metadata_insufficient
48:  output: finding-sweep0
52:- kind: metadata_insufficient
56:  output: finding-wave-names
61:- kind: selection_undocumented
68:- kind: other
75:- kind: paper_inconsistency
79:- kind: methods_unavailable
89:- kind: other
93:  output: finding-question-mark-names
97:- kind: other
101:  output: finding-ct-amplitude-tests
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "^  - claim:" attempts/yang-2019-01.yaml | wc -l; grep -n "^- claim:" attempts/yang-2019-01.yaml | awk '{print $3}' | tr '\n' ' '
```

```
Tue Dec 15 16:40:43 UTC 2026
33
fig1ab-ach100-hp-dp fig1ab-firing-change fig1-persistent-monophasic fig1cdg-atropine-block fig1efh-m4-m1-block fig1ij-muscarinic-ec50 fig2-class-counts fig2b-cc-ct-morphology supp2-cc-ct-intrinsic supp3-foxp2 fig2c-cc-hyperpolarized-30um fig2c-ct-depolarized-30um fig2d-response-vs-axon-span fig3a-atropine-30um-no-effect fig3b-ct-depolarized-1mm fig3b-cc-no-response-1mm fig3c-nicotinic-ec50 fig3d-dhbe-blocks-nicotinic fig4b-cc-mepsc-frequency-down fig4c-cc-mepsc-amplitude-unchanged fig4e-ct-mepsc-frequency-up fig4f-ct-mepsc-amplitude-unchanged ct-mepsc-atropine-no-effect supp4-cc-mepsc-dhbe fig5-cc-uepsp-amplitude-down fig5-cc-ppr-up fig5e-cc-cv-failure-up supp-table1-kinetics-unchanged fig6-ct-uepsp-enhanced fig7ab-tropicamide-blocks-cc fig7b-tropicamide-ppr-below-control supp5-cc-ct-pair-pir-tro fig7c-dhbe-blocks-ct-enhancement
```

**Agent calls Bash**

```bash
cd  cat >> attempts/yang-2019-01.yaml <<'EOF'
- date: '2026-12-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 2. The full executed notebook after the round-1 revision, with its conclusion cells and summary,
    the helper module l6ach.py, the claims file and the attempt record, with the paper''s full text. Its report
    is transcripts/yang-2019/verifier-2-report.md. It agreed with 32 of the 33 outcomes, and with fig6 on substance
    with one reservation. No finding is rated critical, so it reviewed none; it would keep finding 4 (finding-tro-column)
    at major. Its points not tied to one claim, and the replies. (1) The summary said the peak reading matches the
    stored values within about 1 mV, which holds for the 1 mM applications only; it now gives 0.43 mV (CT) and 0.82
    mV (CC) at 1 mM and 2.64 mV at 30 uM. (2) The summary and README said the dataset holds no immunofluorescence
    images, where the outputs show only that no file name refers to a stain; both now say that. (3) Notes on fig1ab,
    fig1cdg, fig1efh and fig7c gave details no output showed; the lab-notebook cell now classifies each notebook
    by the series it records (dose-response, mEPSC, paired, 1 mM ACh, ACh in mecamylamine, other), prints the counts
    per condition, the atropine concentrations named and the series of the notebooks outside those kinds, and the
    notes now give only what it prints. This corrected two notes: the notebooks naming TRO or PIR include 8 bath
    applications of 30 uM ACh in mecamylamine (fig1efh), and those naming atropine include 4 other recordings (fig1cdg);
    the 4 DHbE notebooks the verifier could not place are mEPSC recordings. (4) The README runtime is now 15 minutes
    (the run took 15.2). (5) Findings 9 and 12 were stale duplicates of findings 8 and 11 and are removed, so the
    former findings 10, 11 and 13 are now 9, 10 and 11; finding 10 (the questions for the authors) is now of kind
    methods_unavailable and gives the Spearman r of cell 12 (0.72). (6) Finding 5 (sweep0) now names a cell of its
    own, finding-sweep0, and finding 6 (wave names) one too, finding-wave-names. (7) A new finding 12, with its cell
    finding-ct-amplitude-tests, records that the CT mEPSC amplitudes do not give the P values of the Figure 4F legend.
    The analysis code of the claims is unchanged and every number in the claim cells is as before.'
  results:
  - claim: fig1ab-ach100-hp-dp
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims. The notes give a breakdown of the 8 notebooks (3 CC, 3 CT, one FS
      and one cell without a type) and say the other 25 are dose-response series, details not shown in any output.
    response: The lab-notebook cell now prints the 8 notebooks with their cell types and series and classes the other
      25 as dose-response series; the notes give what it prints.
  - claim: fig1ab-firing-change
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: fig1-persistent-monophasic
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: fig1cdg-atropine-block
    agrees: true
    outcome: blocked
    reason: Cell 23 finds 0 notebooks with voltage clamp or VC. The 29 mEPSC notebooks (those naming TTX) are voltage-clamp
      recordings, so this search cannot detect such experiments. The block still stands, but this is not evidence
      for it. The notes' statement that the 55 naming atropine are the 1 mM and dose-response series is not shown
      in any output.
    response: The notes no longer use the voltage-clamp search as evidence, and the cell's comment says it shows nothing
      about the recording mode. The cell now classes the 55 atropine notebooks (30 of 1 mM ACh, 20 dose-response,
      one paired, 4 others, printed in full) and prints the atropine concentrations named (200 nM, 42 times; none
      20 uM); the notes give these.
  - claim: fig1efh-m4-m1-block
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims. The notes' statement that those naming TRO or PIR are paired recordings
      and mEPSC recordings is not shown in any output.
    response: The cell now classes them (31 paired, 10 mEPSC, 8 bath applications of 30 uM ACh in mecamylamine with
      PIR or TRO); the notes are corrected to say so and that the 8 are bath, not puff, applications.
  - claim: fig1ij-muscarinic-ec50
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig2-class-counts
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: fig2b-cc-ct-morphology
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: supp2-cc-ct-intrinsic
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: supp3-foxp2
    agrees: true
    outcome: blocked
    reason: The notebook shows only that no file name refers to a stain (cell 22). The image viewing is not run in
      the notebook, and not the basis of the block. On what the outputs show, the reason is metadata_insufficient.
      To keep data_missing, the image check needs to be in the notebook.
    response: An image check (the colour of every image, which would show a coloured signal on a dark background)
      was written but cannot be part of the entry, as the registry's checks do not let an entry decode image files.
      The verified outcome (blocked, data_missing) is kept, as round 2 may not change it, and a change of reason to
      metadata_insufficient is proposed under proposed. The notes, the summary and the README now say only that no
      file name refers to a stain.
  - claim: fig2c-cc-hyperpolarized-30um
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: fig2c-ct-depolarized-30um
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: fig2d-response-vs-axon-span
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: No change.
  - claim: fig3a-atropine-30um-no-effect
    agrees: true
    outcome: reproduced
    reason: Agrees. The CC part cannot fail at its n, and the notes now say so.
    response: No change.
  - claim: fig3b-ct-depolarized-1mm
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig3b-cc-no-response-1mm
    agrees: true
    outcome: reproduced
    reason: Agrees. It cannot fail at its n, and the notes now say so.
    response: No change.
  - claim: fig3c-nicotinic-ec50
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig3d-dhbe-blocks-nicotinic
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig4b-cc-mepsc-frequency-down
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig4c-cc-mepsc-amplitude-unchanged
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig4e-ct-mepsc-frequency-up
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig4f-ct-mepsc-amplitude-unchanged
    agrees: true
    outcome: not_reproduced
    reason: ACh against ACh with DHbE gives exact two-sided p = 0.0156, with all 7 cells rising (cell 56). The criterion
      requires neither comparison to reach P < 0.05. The sentence that the paper's printed P = 0.0781 equals the control
      against ACh value has the right numbers, but the paper prints 0.0781 for ACh against ACh with DHbE and 0.4258
      for control against ACh (Fig. 4F legend), so the match is with a different comparison than the paper's, and
      the sentence reads as agreement. The notes say see the findings, but no finding covers this mismatch.
    response: The conclusion cell and the notes now say that 0.0781 here is the value of control against ACh, a
      different comparison from the one the paper gives it to, and that no comparison gives 0.4258. A new finding
      (12) with its own cell, finding-ct-amplitude-tests, records the mismatch.
  - claim: ct-mepsc-atropine-no-effect
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims.
    response: The notes now give the classification of the 29 notebooks naming TTX (24 mEPSC recordings, 5 dose-response
      series), which the cell prints.
  - claim: supp4-cc-mepsc-dhbe
    agrees: true
    outcome: reproduced
    reason: Agrees, and the assumption is stated. One-sided is consistent with its exact one-sided reading of the
      normal approximation. The result is fragile, with 4 cells, exact one-sided p = 0.0625 (its floor at n = 4)
      and p = 0.0502 with a continuity correction (cell 59). The amplitude half is an absence test that cannot fail
      at n = 4, and uses only the first 30 to 61 listed events; this is stated.
    response: No change; the notes already give these values and the assumption.
  - claim: fig5-cc-uepsp-amplitude-down
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig5-cc-ppr-up
    agrees: true
    outcome: reproduced
    reason: Agrees. It rests on reading W, which is stated. The noise-bias analysis (cell 68) and the column matching
      (cell 80) make W a reasonable choice. The noise bias accounts for the PPR differences between R and W.
    response: No change.
  - claim: fig5e-cc-cv-failure-up
    agrees: true
    outcome: reproduced
    reason: Agrees within the letter of the claims file. It rests on two stacked assumptions, both stated, reading
      W and the one-sided normal approximation for the CC-interneuron failure rate (p = 0.0455, against exact one-sided
      0.0547 and continuity-corrected 0.0542, cell 71). On the values recomputed from the sweeps (reading R), neither
      set of changes holds, and the noise bias does not account for the R and W differences in CV and failure rate.
    response: No change; the notes already give both assumptions and the reading-R result.
  - claim: supp-table1-kinetics-unchanged
    agrees: true
    outcome: reproduced
    reason: Agrees; the groups with 5 or fewer connections cannot fail at their n, and the notes now say so. The
      sentence that all other comparisons give p >= 0.15 is wrong, as the CC-interneuron latency has p = 0.1484 (cell
      74).
    response: The conclusion and the notes now say p > 0.14, with the CC-interneuron latency at 0.148 the smallest.
  - claim: fig6-ct-uepsp-enhanced
    agrees: true
    outcome: partially_reproduced
    reason: Agrees on substance. The criterion's reading (b) is that every connection changes in the stated direction,
      and under reading W, with the means within tolerance, that is the condition for reproduced (cell 77, all four
      True). So the downgrade rests only on the dataset holding 4 of the paper's 7 connections. The record does not
      state this as the reason and does not mark it as a judgment, and should do one or the other.
    response: The conclusion cell and the notes now state that the partial rating is a judgment of this attempt
      resting only on the 4 of 7 connections. As the criterion decides the outcome, a change to reproduced (on reading
      W, assumed) is proposed under proposed for a third round; the verified outcome is kept.
  - claim: fig7ab-tropicamide-blocks-cc
    agrees: true
    outcome: reproduced
    reason: Agrees. It rests on reading W, which is stated. The match is weak for the failure column (the washout
      failure values lie 5.7% from the recomputed third condition against 6.9% from control) and clear for CV (0.12
      against 0.32). CV and failure rate still differ between R and W, which the noise bias does not account for.
    response: No change; the notes already give these distances.
  - claim: fig7b-tropicamide-ppr-below-control
    agrees: true
    outcome: reproduced
    reason: Agrees. It rests on reading W, which is stated; for the PPR column the match is clear, 0.040 against 0.23.
    response: No change.
  - claim: supp5-cc-ct-pair-pir-tro
    agrees: true
    outcome: reproduced
    reason: Agrees.
    response: No change.
  - claim: fig7c-dhbe-blocks-ct-enhancement
    agrees: true
    outcome: blocked
    reason: Agrees with all 14 blocked claims. The notes say the 18 naming DHbE are mEPSC recordings and 1 mM ACh
      experiments, none a paired recording, but cell 23 lists the 18 names only; 22022019 B, 28022019 D, 13032019
      B and 09012019 A are not accounted for.
    response: The cell now classes each of the 18 (15 mEPSC recordings naming TTX, among them 22022019 B, 28022019
      D and 13032019 B, and 3 applications of 1 mM ACh in atropine, 09012019 A, C and D); the notes give this.
EOF
python -c "import yaml;d=yaml.safe_load(open('attempts/yang-2019-01.yaml'));print(len(d['verifications']),len(d['verifications'][1]['results']),len(d['findings']))"
```

```
2 33 12
```

**Agent calls Bash**

```bash
cd  sed -i 's/    the 4 DHbE notebooks the verifier could not place are mEPSC recordings. (4)/    of the 4 DHbE notebooks the verifier could not place, 3 are mEPSC recordings and 09012019 A a 1 mM ACh application. (4)/' attempts/yang-2019-01.yaml; grep -c "09012019 A a 1 mM" attempts/yang-2019-01.yaml; git diff -U0 | grep "^+" | grep -n "—\|rather" ; python tools/entry.py --help 2>&1 | head -20
```

```
1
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/yang-2019 2>&1 | tail -15; python tools/entry.py all entries/yang-2019 2>&1 | tail -5
```

```
0 error(s)
0 error(s)
pass  reproduce_yang_2019.ipynb  (919 s, reused)
reused the executed copies of 2026-12-15 16:39 UTC: nothing the run reads has changed since (hash ca6c43f49b0d). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent calls Bash**

```bash
cd  git diff -U0 attempts/ | grep "^+" | grep -v "^+++" | sed 's/^+//' | grep -vE "^\s*(- )?[a-z_]+:( |$)" | grep ": "; echo ---; git diff -U0 attempts/ | grep "^+" | grep -E "^\+\s*(- )?[a-z_]+: .*: " | head; ls tools | head -40
```

```
notes now give only what it prints. This corrected two notes: the notebooks naming TRO or PIR include 8 bath
---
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
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
[... 22 more lines not kept]
```

**Agent**

Round 2 is answered and recorded. No outcome changed: all 33 are as the verifier agreed, and I proposed two changes for a third round. The entry re-ran in a clean environment and passed (15.2 min), and `python tools/entry.py check` reports 0 errors. The analysis code for the claims is unchanged, and every number in the claim cells came out the same.

**Proposed outcome changes (for round 3)**
- **fig6-ct-uepsp-enhanced:** I propose changing it to `reproduced`, resting on the workbook's values (reading W), as fig5 PPR and fig7ab do. Under the criterion's reading (b), with all four means within tolerance, the claim cell prints True for every check. The only reason for the partial rating was that the dataset holds 4 of the paper's 7 connections, and the criterion does not make that a condition. The conclusion cell and the notes now call the partial rating a judgment.
- **supp3-foxp2:** I propose changing the block reason from `data_missing` to `metadata_insufficient`. I wrote the image check the verifier asked for, a colour classification of all 772 images, but `entry.py check` does not let an entry decode image files (the rule against reading figures). So the notebook can only show that no file name refers to a stain, and on that evidence the verifier's reason is the right one. I removed the image code and kept the requirements as they were.

**Corrections and added outputs**
- **Lab-notebook cell:** it now sorts all 200 lab notebooks by what they record (dose-response, mEPSC, paired, 1 mM ACh, ACh in mecamylamine, other) and prints the atropine concentrations named. This corrected several notes:
  - **fig1efh:** besides paired and mEPSC recordings, 8 notebooks are bath applications of 30 µM ACh in mecamylamine with PIR or TRO. They are bath, not puff, applications.
  - **fig1cdg:** the notes no longer use the voltage-clamp word search as evidence. They now say that the only atropine concentration named is 200 nM, never 20 µM.
  - **fig7c:** of the 18 notebooks naming DHbE, 15 are mEPSC recordings and 3 are 1 mM ACh applications.
  - **fig1ab:** the 8-cell breakdown now matches a printed output.
- **Text fixes:**
  - **fig4f:** the conclusion and notes now say that 0.0781 here comes from a different comparison than the one the paper prints it for.
  - **Kinetics:** "p >= 0.15" is now "p > 0.14 (smallest 0.148)".
  - **Summary peak agreement:** now 0.43 / 0.82 mV at 1 mM and 2.64 mV at 30 µM.
  - **Image claim:** the summary and README now say only that no file name refers to a stain, instead of "no immunofluorescence images".
  - **Runtime:** the README and entry.yaml give 15 minutes.
- **Findings:**
  - I removed the stale duplicates (old 9 and 12), so old findings 10, 11 and 13 are now 9, 10 and 11. The record states this, and none was rated critical.
  - The questions to the authors are now of kind `methods_unavailable`.
  - Findings 5 and 6 now name their own cells, `finding-sweep0` and `finding-wave-names`.
  - A new finding 12 (major), with cell `finding-ct-amplitude-tests`, records that the CT mEPSC amplitudes do not give the P values in the Figure 4F legend.
- **Round 2 record:** written under `verifications`, with the verifier's reason and my response for all 33 claims. There is no `findings` entry for the round because no finding is rated critical.

**Not done**
- I added no question to `questions/yang-2019.yaml`, because the verifier reported no place where the claims file misreads the paper.
- The raw HEKA files are still unread, as before.

## End of run

76 turns, 33 minutes, $4.85 at API prices, result: success.
