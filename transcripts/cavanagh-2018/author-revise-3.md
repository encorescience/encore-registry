# cavanagh-2018 · author-revise-3 · run 53102365159

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short; ls -R entries/cavanagh-2018 | head -60; ls transcripts/cavanagh-2018 attempts* 2>/dev/null; cat transcripts/cavanagh-2018/verifier-3-report.md; wc docs/protocol.md; grep -rl "cavanagh-2018" --include=*.yaml --include=*.yml --include=*.md --include=*.py --include=*.json . | head -30
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ec164fc-22be-4513-bfe6-03b9cff58dd3/tool-results/bmnwyafn0.txt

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
Fri Jan  1 07:13:45 UTC 2027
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
entries/cavanagh-2018:
README.md
entry.yaml
oddball.py
oddball_stats.py
reproduce_cavanagh_2018.ipynb
requirements.in
requirements.lock.txt
[... 946 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,420p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,819p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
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
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/cavanagh-2018-01.yaml entries/cavanagh-2018/*; ls -la executed/cavanagh-2018 data cache 2>/dev/null | head -40; cat executed/cavanagh-2018/.clean-run.json; cat executed/cavanagh-2018/result.json | head -80; cat transcripts/cavanagh-2018/author-revise-2-report.md; df -h . ; nproc; free -g
```

```
1728  19829 125748 attempts/cavanagh-2018-01.yaml
    75    862   5281 entries/cavanagh-2018/README.md
    23    120    922 entries/cavanagh-2018/entry.yaml
   537   3280  24631 entries/cavanagh-2018/oddball.py
   338   2029  13904 entries/cavanagh-2018/oddball_stats.py
  2989  23556 176737 entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb
     7      7     54 entries/cavanagh-2018/requirements.in
   913   1848  74166 entries/cavanagh-2018/requirements.lock.txt
  6610  51531 421443 total
executed/cavanagh-2018:
total 1088
drwxr-xr-x 3 runner runner    4096 Jan  1 06:30 .
drwxr-xr-x 3 runner runner    4096 Jan  1 07:13 ..
-rw-r--r-- 1 runner runner     321 Jan  1 06:30 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 05:44 .venv
-rw-r--r-- 1 runner runner 1092010 Jan  1 06:30 reproduce_cavanagh_2018.ipynb
-rw-r--r-- 1 runner runner     175 Jan  1 06:30 result.json
{
 "entry": "cavanagh-2018",
 "hash": "3d37466f011c4ed5cc048fdcb035972b9c9744a5eb3cde6fb148cbb54a988e74",
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cavanagh-2018/README.md entries/cavanagh-2018/entry.yaml
```

```
# Cavanagh et al. (2018) from OpenNeuro ds003490

Tests the findings of [Cavanagh et al. (2018)](https://doi.org/10.1016/j.clinph.2017.11.023) on
[OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0: EEG of
25 people with Parkinson's disease, ON and OFF medication, and 25 controls in an auditory oddball
task. All 35 claims could be tested.

| Claim | Outcome |
|---|---|
| Groups matched in sex, age, education, MMSE, NAART and BDI | Reproduced |
| Target counts within one: ON and CTL 100%, OFF 92% | Partially reproduced (assumption) |
| UPDRS does not differ between ON and OFF | Reproduced |
| Years since diagnosis correlate with levodopa dose | Reproduced |
| Late standard ERP larger in PD, ON and OFF | Partially reproduced |
| Novel ERP larger ON, a trend OFF | Reproduced |
| PD larger at frontal midline sites in every condition | Partially reproduced |
| P3a tends to be larger in PD, not significantly | Reproduced |
| A 1 Hz high-pass reverses the P3a trend | Partially reproduced |
| No EEG contrast differs between ON and OFF | Reproduced |
| Controls' novel ERP gets smaller, 400 to 700 ms | Not reproduced |
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,620p attempts/cavanagh-2018-01.yaml
```

```
<persisted-output>
Output too large (45KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ec164fc-22be-4513-bfe6-03b9cff58dd3/tool-results/byks73h4c.txt

Preview (first 2KB):
schema_version: 3
id: cavanagh-2018-01
datasets:
- archive: openneuro
  id: ds003490
  version: 1.1.0
  doi: 10.18112/openneuro.ds003490.v1.1.0
  relation: primary
paper: doi:10.1016/j.clinph.2017.11.023
date: 2026-12-31
entry: cavanagh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,1000p attempts/cavanagh-2018-01.yaml
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ec164fc-22be-4513-bfe6-03b9cff58dd3/tool-results/bfsndhmsw.txt

Preview (first 2KB):
    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
  - The support vector machine is solved with an own implementation of the standard dual (box constraint
    1), in place of MATLAB's fitcsvm.
  - The first 50 coefficients run from 0 to 64.5 Hz, not 1 to 50 Hz as the paper says; those past number
    39 mirror lower ones (O4).
- claim: fig5a-novelty-best-condition
  outcome: partially_reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig5a-novelty-best-condition
  notes: ON standard 58, target 56, novelty 66%; OFF 74, 74 and 78%. Novelty is highest in both and the
    states differ by 12 points (criterion 8.2). Over five seeds the difference is 12 to 16 points, over
    the readings 10 to 14, in the checks 14 to 16. Under seed + 3000 OFF novelty only equals OFF standards
    (78%).
  deviations:
  - The components are fitted with another optimiser of the same model (logistic infomax by Picard, on
    every second sample) in place of runica, which the paper's code calls without options. The numerical
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1728p attempts/cavanagh-2018-01.yaml
```

```
<persisted-output>
Output too large (47.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ec164fc-22be-4513-bfe6-03b9cff58dd3/tool-results/boxm38tiz.txt

Preview (first 2KB):
  severity: major
  notebook: reproduce_cavanagh_2018.ipynb
  output: finding-medication-label
  statement: The files disagree on which session of sub-018 (patient 820) was ON medication. participants.tsv
    and code/PDDys_4BIDS.xlsx say session 1, code/ONOFF_4Oddball.mat, which the paper's scripts read,
    says session 2. Thirteen patients ON first, as the paper states, fits the first two (13 against 12).
    If the scripts were run with this file, the paper's ON and OFF sets have this patient's sessions exchanged.
    Four claims change outcome with the label (fig3c-ctl-off-itpc-change, fig5c-confidence-years-dx-on-only,
    fig7-about-thirty-features, fig7-delta-most-discriminating).
- kind: metadata_insufficient
  about: data
  severity: major
  notebook: reproduce_cavanagh_2018.ipynb
  output: finding-sound-delay
  statement: The onsets of standard and target tones in the events.tsv files are the triggers, and the
    tones sounded 450 ms later; novel sounds started at their trigger. The README, dataset_description.json
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
lscpu | head -25; cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a=sys.argv[2:]
for i in a:
    lo,hi=(i.split('-')+[i])[:2] if '-' in i else (i,i)
    for k in range(int(lo),int(hi)+1):
        c=nb['cells'][k]; print(f'=== {k} {c["cell_type"]} {c["metadata"].get("tags","")}')
        s=''.join(c['source'])
        if c['cell_type']=='markdown' or '--' : print(s if c['cell_type']=='markdown' else s[:0])
        for o in c.get('outputs',[]):
            print('>>',''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
python3 $TMPDIR/show.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 0-75
```

```
<persisted-output>
Output too large (130.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ec164fc-22be-4513-bfe6-03b9cff58dd3/tool-results/b4hnq6wgd.txt

Preview (first 2KB):
Architecture:                            x86_64
CPU op-mode(s):                          32-bit, 64-bit
Address sizes:                           48 bits physical, 48 bits virtual
Byte Order:                              Little Endian
CPU(s):                                  4
On-line CPU(s) list:                     0-3
Vendor ID:                               AuthenticAMD
Model name:                              AMD EPYC 7763 64-Core Processor
CPU family:                              25
Model:                                   1
Thread(s) per core:                      2
Core(s) per socket:                      2
Socket(s):                               1
Stepping:                                1
BogoMIPS:                                4890.85
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc rep_good nopl tsc_reliable nonstop_tsc cpuid extd_apicid aperfmperf tsc_known_freq pni pclmulqdq ssse3 fma cx16 pcid sse4_1 sse4_2 movbe popcnt aes xsave avx f16c rdrand hypervisor lahf_lm cmp_legacy svm cr8_legacy abm sse4a misalignsse 3dnowprefetch osvw topoext vmmcall fsgsbase bmi1 avx2 smep bmi2 erms invpcid rdseed adx smap clflushopt clwb sha_ni xsaveopt xsavec xgetbv1 xsaves user_shstk clzero xsaveerptr rdpru arat npt nrip_save tsc_scale vmcb_clean flushbyasid decodeassists pausefilter pfthreshold v_vmsave_vmload umip vaes vpclmulqdq rdpid fsrm
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 76-155
```

```
Exit code 1
=== 76 code ['claim:fig2c-on-no-correlation']

>> [reproduced] main: VEOG rule
    last minus first: rho = -0.29, p = 0.171 (n = 24); first minus last: rho = 0.29
[reproduced] O1(b): template rule
    last minus first: rho = -0.22, p = 0.298 (n = 24); first minus last: rho = 0.22
[reproduced] medication as in the paper's code
    last minus first: rho = -0.31, p = 0.135 (n = 24); first minus last: rho = 0.31
[reproduced] cut recording kept for change
    last minus first: rho = -0.29, p = 0.154 (n = 25); first minus last: rho = 0.29
checks (not readings of the paper):
  [reproduced] VEOG rule at 1 to 20 Hz
    last minus first: rho = -0.38, p = 0.067 (n = 24); first minus last: rho = 0.38
  [reproduced] VEOG rule, ICA restart 1
    last minus first: rho = -0.33, p = 0.111 (n = 24); first minus last: rho = 0.33
  [reproduced] VEOG rule, ICA restart 2
    last minus first: rho = -0.32, p = 0.130 (n = 24); first minus last: rho = 0.32
--> fig2c-on-no-correlation: reproduced; readings that differ: none; checks that differ: none

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
E=executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb; python3 $TMPDIR/show.py $E 0-154 > $TMPDIR/all.txt 2>/dev/null || python3 $TMPDIR/show.py $E 0-153 > $TMPDIR/all.txt; wc $TMPDIR/all.txt; tail -5 $TMPDIR/all.txt | cut -c1-300; python3 - <<'X'
import json
a=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'));b=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
print(len(a['cells']),len(b['cells']),[i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if ''.join(x['source'])!=''.join(y['source'])])
print(''.join(b['cells'][1]['source'])); print(''.join(b['cells'][151]['source']))
X
python3 $TMPDIR/show.py $E 0-6
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/show.py", line 6, in <module>
    c=nb['cells'][k]; print(f'=== {k} {c["cell_type"]} {c["metadata"].get("tags","")}')
      ~~~~~~~~~~~^^^
IndexError: list index out of range
  2899  47156 302109 /tmp/claude-1001/all.txt
- The medication label of `sub-018` differs between `participants.tsv` and the table used by the paper's code.
- The 450 ms between trigger and sound for standards and targets is not documented in the dataset.
- One target count is 75 (15 targets were played) and one person has none; there is one pair of counts per person, and the sheet does not say from which visit.
- In 10 of 75 recordings the VEOG channel has little in common with Fp1 and Fp2, so it may not have recorded the blinks.
- The task is named Rest, and channel types and units are not given.
153 153 []
import oddball as o                  # first: it limits linear algebra to one thread per process
import oddball_stats as s

import io, sys, time, warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from multiprocessing import get_context
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
E=executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb; python3 $TMPDIR/show.py $E 150-153
```

```
Exit code 1
=== 150 markdown 
## Summary

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| Groups matched in sex, age, education, MMSE, NAART and BDI (`table1-groups-matched`) | reproduced |  |  |
| Target counts within one: ON and CTL 100%, OFF 92% (`target-counts-accurate`) | partially reproduced | yes |  |
| UPDRS does not differ between ON and OFF (`updrs-no-medication-change`) | reproduced |  |  |
| Years since diagnosis correlate with levodopa dose (`years-dx-levodopa-dose`) | reproduced |  |  |
| Late standard ERP larger in PD, ON and OFF (`fig1-standard-enhanced-in-pd`) | partially reproduced |  |  |
| Novel ERP larger ON, a trend OFF (`fig1-novel-enhanced-on`) | reproduced |  |  |
| PD larger at frontal midline sites in every condition (`fig1-topography-frontal-midline`) | partially reproduced |  |  |
| P3a tends to be larger in PD, not significantly (`p3a-trend-larger-in-pd`) | reproduced |  |  |
| A 1 Hz high-pass reverses the P3a trend (`p3a-highpass-1hz-reverses-trend`) | partially reproduced |  |  |
| No EEG contrast differs between ON and OFF (`no-on-off-eeg-differences`) | reproduced |  |  |
| Controls' novel ERP gets smaller, 400 to 700 ms (`fig2a-controls-habituate`) | not reproduced |  |  |
| ON, the novel ERP gets larger, 700 to 900 ms (`fig2a-on-sensitization`) | partially reproduced |  |  |
| PD change over trials larger than controls' (`fig2a-pd-ctl-change-differs`) | not reproduced | yes |  |
| Group difference over frontal midline after a Laplacian (`fig2b-laplacian-frontal-midline`) | reproduced |  |  |
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
git log --stat -3 | head -60; python tools/entry.py --help; sed -n 1,60p tools/entry.py; grep -n "proposed\|agrees" tools/*.py | head -60
```

```
commit bcf1e75e4686c1f76cb1a38d8bdef19a7c335689
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Fri Jan 1 06:43:28 2027 +0000

    Agent run on cavanagh-2018: verifier-3 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/53095718511
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |     88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |     39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |     22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |     54 +
 .github/workflows/attempt.yml                      |     63 +
 .github/workflows/check.yml                        |    246 +
 .github/workflows/colab.yml                        |     80 +
 .github/workflows/intake.yml                       |    117 +
 .github/workflows/manifest.yml                     |     92 +
 .github/workflows/notify.yml                       |     69 +
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cp executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/v3copy.ipynb; cp executed/cavanagh-2018/.clean-run.json $TMPDIR/; date -u; python tools/entry.py run --fresh entries/cavanagh-2018 2>&1 | tail -20; date -u
```

```
Fri Jan  1 07:14:23 UTC 2027
Installed kernelspec registry-cavanagh-2018 in executed/cavanagh-2018/.venv/share/jupyter/kernels/registry-cavanagh-2018
pass  reproduce_cavanagh_2018.ipynb  (2814 s)
Fri Jan  1 08:01:24 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,sys
def outs(c): return [ ''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c.get('outputs',[])]
a,b=[json.load(open(p))['cells'] for p in sys.argv[1:3]]
n=0
for i,(x,y) in enumerate(zip(a,b)):
    X,Y='\n'.join(outs(x)).split('\n'),'\n'.join(outs(y)).split('\n')
    if X!=Y:
        n+=1; print('cell',i,[ (p[:200],q[:200]) for p,q in zip(X,Y) if p!=q][:2])
print('cells differing',n)
E
python3 $TMPDIR/cmp.py $TMPDIR/v3copy.ipynb executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb
```

```
cell 4 [('75 recordings read and preprocessed in 26.1 min', '75 recordings read and preprocessed in 26.6 min')]
cell 15 [("    40: EEG = pop_epoch( EEG, All_STIM, [-2 2], 'newname', 'Epochs', 'epochinfo', 'yes');", ''), ('    43: EEG.VEOG=squeeze(EEG.data(64,:,:));', "    40: EEG = pop_epoch( EEG, All_STIM, [-2 2], 'newname', 'Epochs', 'epochinfo', 'yes');")]
cell 18 [('code/Step1_PreProcess_ODDBALL.m -> [\'% Load BrainVision data\', \'if subj==810 && session==1\', "A = pop_loadbv(datalocation,[num2str(subj),\'_\',num2str(session),\'_ODDBALL.vhdr\']);", "B = pop_loadbv(datal', ''), ('', 'code/Step1_PreProcess_ODDBALL.m -> [\'% Load BrainVision data\', \'if subj==810 && session==1\', "A = pop_loadbv(datalocation,[num2str(subj),\'_\',num2str(session),\'_ODDBALL.vhdr\']);", "B = pop_loadbv(datal')]
cell 22 [('', 'dataset_description.json | mentions 450: False | delay: False'), ('dataset_description.json | mentions 450: False | delay: False', '')]
cell 26 [('', "channels.tsv: {'type': ['n/a'], 'units': ['n/a']} | last names ['VEOG', 'X', 'Y', 'Z']"), ("channels.tsv: {'type': ['n/a'], 'units': ['n/a']} | last names ['VEOG', 'X', 'Y', 'Z']", '')]
cell 53 [('', "variant, mean 324-376 ms (Step3), main: VEOG rule -> ('P', 'ON-CTL t = 0.22, p = 0.82, difference 0.10; OFF-CTL t = 0.29, p = 0.77, difference 0.12; both t values below those at 0.1 Hz: True')"), ("variant, mean 324-376 ms (Step3), main: VEOG rule -> ('P', 'ON-CTL t = 0.22, p = 0.82, difference 0.10; OFF-CTL t = 0.29, p = 0.77, difference 0.12; both t values below those at 0.1 Hz: True')", "variant, mean 324-376 ms (Step3), O1(b): template rule -> ('P', 'ON-CTL t = 0.24, p = 0.81, difference 0.11; OFF-CTL t = 0.29, p = 0.77, difference 0.13; both t values below those at 0.1 Hz: True')")]
cell 151 [('notebook run time 46 min', 'notebook run time 47 min')]
cells differing 7
```

**Agent**

This machine reproduces the verifier's executed copy digit for digit, so the text can be corrected against stable numbers. Next I'm checking every conclusion and record note against those outputs.

**Agent calls Bash**

```bash
python3 - <<'X'
import os
T=os.environ.get('TMPDIR')
import re
s=open(T+'/all.txt').read()
p=re.split(r'(?m)^(?==== \d+ )',s)
d={int(re.match(r'=== (\d+)',x)[1]):x for x in p if x.startswith('=== ')}
def w(n,a,b):
    t=''.join(d[i] for i in range(a,b+1)); t='\n'.join(l[:900] for l in t.split('\n') if l.strip())
    open(f'{T}/part{n}.txt','w').write(t); print(n,a,b,len(t))
for n,(a,b) in enumerate([(7,40),(41,63),(64,84),(85,101),(102,112),(113,128),(129,139),(140,149)]): w(n,a,b)
open(T+'/sum.txt','w').write(d[150])
X
echo $TMPDIR
```

```
0 7 40 47408
1 41 63 38156
2 64 84 45113
3 85 101 26540
4 102 112 20574
5 113 128 38634
6 129 139 17042
7 140 149 33398
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part0.txt"
}
```

```
1	=== 7 markdown 
2	## Data check
3	=== 8 code ['sanity']
4	>>                group  standard presented  target presented  novel presented  standard kept  target kept  novel kept  bad_channels  epochs_rejected  ica_rank  removed_veog  removed_template   same  veog_r  median_sd  ica_steps
5	recording                                                                                                                                                                                                                        
6	sub-001_ses-01    PD                 135                30               30            133           30          29             2                3        57             2                 1  False    0.11      220.7         75
7	sub-001_ses-02    PD                 137                30               30            133           29          29             2                6        57             1                 1   True    0.20      384.1        120
8	sub-002_ses-01    PD                 137                30               30            134           28          28             1                7        58             1                 1  False    0.04      223.4         96
9	sub-002_ses-02    PD                 135                30               30            129           29          29             2                8        57             1                 1  False    0.03      156.5        106
10	sub-003_ses-01   CTL                 137                30               30            135           29          30             3                3        56             1                 1   True    0.63      246.2         95
11	sub-004_ses-01    PD                 137                30               30            132           30          28             2                7        57             1                 1  False    0.12       87.5         83
12	sub-004_ses-02    PD                 134                30               30            132           29       
[... 330 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part1.txt"
}
```

```
1	=== 41 code ['claim:fig1-standard-enhanced-in-pd']
2	>> [partially_reproduced] main: VEOG rule
3	    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1928 (threshold 287, p = 0.002); 400-700 ms difference 1.51, t = 3.18
4	    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 582-600 ms +, 704-720 ms +, 526-534 ms +; largest mass 32 (threshold 245, p = 0.195); 400-700 ms difference 1.15, t = 1.95
5	[partially_reproduced] O1(b): template rule
6	    ON-CTL: significant 250-1500 ms +; all p<=.05 runs 250-1500 ms +, 130-208 ms +, 0-42 ms +, 76-108 ms +; largest mass 1936 (threshold 274, p = 0.002); 400-700 ms difference 1.52, t = 3.14
7	    OFF-CTL: significant none; all p<=.05 runs 394-430 ms +, 298-330 ms +, 910-938 ms +, 132-158 ms +, 580-606 ms +, 700-722 ms +, 822-838 ms +, 522-536 ms +; largest mass 40 (threshold 244, p = 0.168); 400-700 ms difference 1.17, t = 1.98
8	[partially_reproduced] medication as in the paper's code
9	    ON-CTL: significant 252-1500 ms +; all p<=.05 runs 252-1500 ms +, 116-218 ms +, 0-42 ms +, 78-112 ms +; largest mass 1972 (threshold 293, p = 0.002); 400-700 ms difference 1.55, t = 3.24
10	    OFF-CTL: significant none; all p<=.05 runs 582-600 ms +, 916-930 ms +, 144-154 ms +, 310-320 ms +, 710-716 ms +; largest mass 20 (threshold 255, p = 0.245); 400-700 ms difference 1.11, t = 1.90
11	[partially_reproduced] cut recording left out
12	    ON-CTL: significant 278-1500 ms +; all p<=.05 runs 278-1500 ms +, 130-200 ms +, 0-42 ms +, 80-102 ms +; largest mass 1843 (threshold 248, p = 0.002); 400-700 ms difference 1.48, t = 3.04
13	    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 582-600 ms +, 704-720 ms +, 526-534 ms +; largest mass 32 (threshold 240, p = 0.194); 400-700 ms difference 1.15, t = 1.95
14	main reading under the four further seeds:
15	  [partially_reproduced] se
[... 342 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part2.txt"
}
```

```
1	=== 64 code ['claim:fig2a-on-sensitization']
2	>> [partially_reproduced] main: VEOG rule
3	    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 134, p = 0.009); mean 700-900 ms -1.93, t = -2.96, p = 0.007
4	[partially_reproduced] O1(b): template rule
5	    ON (n = 24), last minus first third: significant 654-826 ms -; all p<=.05 runs 654-826 ms -, 868-896 ms -; largest mass 240 (threshold 117, p = 0.012); mean 700-900 ms -1.71, t = -2.73, p = 0.012
6	[partially_reproduced] medication as in the paper's code
7	    ON (n = 24), last minus first third: significant 648-840 ms -; all p<=.05 runs 648-840 ms -, 576-614 ms -, 862-898 ms -; largest mass 314 (threshold 140, p = 0.009); mean 700-900 ms -2.22, t = -3.15, p = 0.005
8	[partially_reproduced] cut recording kept for change
9	    ON (n = 25), last minus first third: significant 648-838 ms -; all p<=.05 runs 648-838 ms -, 576-616 ms -, 860-898 ms -; largest mass 318 (threshold 130, p = 0.008); mean 700-900 ms -2.10, t = -3.24, p = 0.003
10	main reading under the four further seeds:
11	  [partially_reproduced] seed + 1000
12	    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 130, p = 0.010); mean 700-900 ms -1.93, t = -2.96, p = 0.007
13	  [partially_reproduced] seed + 2000
14	    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 131, p = 0.011); mean 700-900 ms -1.93, t = -2.96, p = 0.007
15	  [partially_reproduced] seed + 3000
16	    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 125, p = 0.009); mean 700-900 ms -1.93, t = -2.96, p = 0.007
17	  [partially_reproduced] seed + 4000
18	    ON (n = 24), last minus first third
[... 441 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/cavanagh-2018-01.yaml",
 "offset": 25,
 "limit": 480
}
```

```
25	  outcome: reproduced
26	  notebook: reproduce_cavanagh_2018.ipynb
27	  output: claim:table1-groups-matched
28	  measured:
29	  - 16
30	  - 16
31	  - 69.68
32	  - 69.32
33	  notes: 16 and 16 men, 9 and 9 women; mean age 69.68 and 69.32 years, t(48) = 0.14, p = 0.89. Education
34	    17.24 and 16.40 years (paper 17.24 and 16.42), t = 0.98, p = 0.33. Parental education 12.92 and 11.98
35	    (paper 12.98 and 12.11), t(46) = 1.07, p = 0.29. MMSE t = -0.27, NAART t = -0.37, BDI t = 1.31, p
36	    = 0.20. The t values equal those of Table 1.
37	  deviations:
38	  - One entry of education, 16+, is read as 16.
39	  - Parental education is missing for two people (46 degrees of freedom, where the paper has 48), and
40	    how the paper combined the two parents is not stated; their mean is used.
41	- claim: target-counts-accurate
42	  outcome: partially_reproduced
43	  notebook: reproduce_cavanagh_2018.ipynb
44	  output: claim:target-counts-accurate
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part3.txt"
}
```

```
1	=== 85 markdown 
2	### Phase consistency to novels at 2 to 4 Hz
3	> At the FCz electrode, novelty conditions were represented by ~2-4 Hz phase consistency
4	>
5	> (Results, Habituation to Novel Events, paragraph 2; Figure 3A)
6	Claim `fig3a-novel-low-frequency-itpc`: The response to novel sounds at FCz is characterized by inter-trial phase consistency at about 2 to 4 Hz.
7	Test: ITPC at FCz over all novel trials, wavelets of width 4/(2 pi f) at 50 frequencies from 1 to 50 Hz.
8	=== 86 code ['claim:fig3a-novel-low-frequency-itpc']
9	>> [reproduced] main: VEOG rule
10	    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.305; map from 0.109 to 0.483
11	[reproduced] O1(b): template rule
12	    maximum 0.481 at 2.61 Hz, 336 ms; largest value in 2-4 Hz 0.481, time-average there 0.305; map from 0.111 to 0.481
13	[reproduced] medication as in the paper's code
14	    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.305; map from 0.109 to 0.483
15	[reproduced] cut recording left out
16	    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.305; map from 0.109 to 0.483
17	checks (not readings of the paper):
18	  [reproduced] VEOG rule at 1 to 20 Hz
19	    maximum 0.481 at 2.61 Hz, 340 ms; largest value in 2-4 Hz 0.481, time-average there 0.305; map from 0.114 to 0.481
20	  [reproduced] VEOG rule, ICA restart 1
[... 178 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part4.txt"
}
```

```
1	=== 102 markdown 
2	**Result: reproduced.** In the 2 to 4 Hz band 324 of 6759 points have p <= 0.05 with the larger decline in controls, and no cluster survives correction (largest mass 413 against 3567, p = 0.90). All readings, seeds, checks and variants agree.
3	The uncorrected part is weak evidence. The criterion asks for one point only, and that is easy to meet by chance: when the labels of controls and ON patients are shuffled, 71% of shuffles have such a point, and 18% have as large a share of points as the 4.8% found here.
4	=== 103 markdown 
5	### Three PCA factors: P3a, P3b and novelty P3
6	> Three temporal factors (TFs) stood out in the time ranges of interest: TF1 appears to reflect the P3a component; TF2 appears to reflect the P3b component, and TF6 may reflect the novelty P3 (nP3) component
7	>
8	> (Results, Principal Components Analysis; Figure 4A and 4B)
9	Claim `fig4ab-pca-factors`: A temporal PCA of the novel ERPs with seven promax-rotated factors gives three factors in the time ranges of interest, one like the P3a (P3a time range, frontal midline maximum), one like the P3b (parietal midline maximum) and one late factor with a frontal midline maximum that may be the novelty P3.
10	Test: Temporal PCA of the novel ERPs of all sets with seven promax-rotated factors; factors matched by the latency of their loading and by their map.
11	=== 104 code ['claim:fig4ab-pca-factors']
12	>> [reproduced] main: VEOG rule
13	    explained [24.2 21.8  7.   6.3  4.   3.1  2.3]%
14	    factor 1: loading peaks at 680 ms, in 325-375 ms 0.03 of its maximum; map at Fz peak (132 ms) largest at FCz, at Pz peak (676 ms) largest at Pz
15	    factor 2: loading peaks at 364 ms, in 325-375 ms 1.00 of its maximum; map at Fz peak (374 ms) largest at FCz, at Pz peak (148 ms) largest at FC3
16	    factor 3: loading peaks at 510 ms, in 325-375 ms 0.17 of its maximum; map at Fz peak (442 ms) largest at Fz, at Pz peak (600 ms) largest at Pz
17	    factor 4: loading peaks at 236 ms, i
[... 154 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part5.txt"
}
```

```
1	=== 113 code ['claim:fig5b-max-accuracy']
2	>> [reproduced] main: VEOG rule, amplitude
3	    OFF novelty 84% (sensitivity 80, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 84%; all: ON standard 56, ON target 56, ON novel 66, OFF standard 80, OFF target 74, OFF novel 84
4	[reproduced] O3(b): squared amplitude
5	    OFF novelty 82% (sensitivity 84, specificity 80; binomial p against 50% = 0.0000); highest: OFF novel 82%; all: ON standard 52, ON target 56, ON novel 64, OFF standard 74, OFF target 66, OFF novel 82
6	[reproduced] O1(b): template rule
7	    OFF novelty 86% (sensitivity 84, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 86%; all: ON standard 62, ON target 62, ON novel 62, OFF standard 78, OFF target 76, OFF novel 86
8	[reproduced] O1(b) and O3(b)
9	    OFF novelty 80% (sensitivity 80, specificity 80; binomial p against 50% = 0.0000); highest: OFF novel 80%; all: ON standard 56, ON target 56, ON novel 64, OFF standard 74, OFF target 70, OFF novel 80
10	[reproduced] medication as in the paper's code
11	    OFF novelty 82% (sensitivity 80, specificity 84; binomial p against 50% = 0.0000); highest: OFF novel 82%; all: ON standard 62, ON target 62, ON novel 64, OFF standard 80, OFF target 66, OFF novel 82
12	[reproduced] cut recording left out
13	    OFF novelty 84% (sensitivity 80, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 84%; all: ON standard 56, ON target 52, ON novel 67, OFF standard 80, OFF target 74, OFF novel 84
14	[reproduced] matched set cut to the short recording
15	    OFF novelty 80% (sensitivity 72, specificity 88; binomial p against 50% = 0.0000); highest: OFF novel 80%; all: ON standard 62, ON target 56, ON novel 68, OFF standard 74, OFF target 74, OFF novel 80
16	main reading under the four further seeds:
17	  [reproduced] seed + 1000
18	    OFF novelty 82% (sensitivity 80, specificity 84; binomial p against 50% = 0.0000); highest: OFF novel 82%; all: ON standard 56, ON t
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part6.txt"
}
```

```
1	=== 129 markdown 
2	**Result: reproduced.** The mean over ON and OFF rises from 63 to 68 and 69%, so the claim holds under reading (b). It comes from OFF medication alone, 64, 72 and 80%. ON medication accuracy is 62, 65 and 58%, lower in the last third than in the first, so reading (a) fails.
3	The step from the middle to the last third is about one person of 50, and the steady rise is not stable. All readings, seeds and ICA restarts give it here, but the VEOG at 1 to 20 Hz gives 65, 68 and 67%, which would be partial, and only 43% of 100 further draws of the trials give a mean that rises steadily. In the copy of the second verification round one of the five seeds and squared amplitude did not give it.
4	=== 130 markdown 
5	### OFF, confidence and years: correlation grows over thirds
6	> The OFF group showed an expected pattern of increasing correlation as time elapses
7	>
8	> (Results, Pattern Classification, paragraph 2; Figure 6C and its legend)
9	Claim `fig6c-off-correlation-grows`: OFF medication, the correlation between classifier confidence and years since diagnosis increases over the thirds of the novel trials and is also present for the difference between the last and first thirds.
10	Test: Confidence of the classifiers of each third and of the difference against years since diagnosis, OFF.
11	=== 131 code ['claim:fig6c-off-correlation-grows']
12	>> [reproduced] main: VEOG rule, amplitude
13	    Spearman: reproduced; first 0.20 (p = 0.346), middle 0.35 (p = 0.083), last 0.52 (p = 0.008), difference 0.14 (p = 0.502)
14	    Pearson: reproduced; first 0.02 (p = 0.919), middle 0.36 (p = 0.074), last 0.70 (p = 0.000), difference 0.13 (p = 0.528)
15	[partially_reproduced] O3(b): squared amplitude
16	    Spearman: partially_reproduced; first 0.20 (p = 0.349), middle -0.01 (p = 0.945), last 0.52 (p = 0.007), difference 0.27 (p = 0.193)
17	    Pearson: partially_reproduced; first 0.26 (p = 0.202), middle -0.06 (p = 0.776), last 0.79 (p = 0.000), difference 0.76 (
[... 132 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part7.txt"
}
```

```
1	=== 140 markdown 
2	### About 30 of 3000 features are enough
3	> Each iterative procedure reduced the feature set to around 1% of the size (the median number of retained features was just above 30)
4	>
5	> (Results, Pattern Classification, paragraph 3; Figure 7 legend)
6	Claim `fig7-about-thirty-features`: Iterative removal reduces the 3000 classification features to about 1%, with a median of just above 30 features kept.
7	Test: Features removed one at a time in random order, and put back when the accuracy falls below 95% of the accuracy with all 3000; 50 repeats for each of four contrasts.
8	=== 141 code ['claim:fig7-about-thirty-features']
9	>> [reproduced] main: VEOG rule, amplitude
10	    (b) median over all repeats 29.5 (1.0% of 3000); (a) OFF-CTL, all novel trials: 23.0 (quartiles 16 to 31), accuracy 84% with all, median 84% after; ON-CTL, all novel trials: 34.5 (quartiles 25 to 46), accuracy 66% with all, median 74% after; OFF-CTL, last third: 28.5 (quartiles 22 to 36), accuracy 82% with all, median 82% after; ON-CTL, last third: 33.0 (quartiles 24 to 44), accuracy 60% with all, median 71% after
11	[not_reproduced] seed + 1000
12	    (b) median over all repeats 24.0 (0.8% of 3000); (a) OFF-CTL, all novel trials: 20.0 (quartiles 14 to 27), accuracy 82% with all, median 83% after; ON-CTL, all novel trials: 52.5 (quartiles 38 to 71), accuracy 68% with all, median 76% after; OFF-CTL, last third: 24.5 (quartiles 18 to 33), accuracy 80% with all, median 82% after; ON-CTL, last third: 12.5 (quartiles 8 to 21), accuracy 56% with all, median 67% after
13	[not_reproduced] seed + 2000
14	    (b) median over all repeats 21.5 (0.7% of 3000); (a) OFF-CTL, all novel trials: 17.0 (quartiles 13 to 21), accuracy 80% with all, median 82% after; ON-CTL, all novel trials: 51.0 (quartiles 37 to 64), accuracy 68% with all, median 76% after; OFF-CTL, last third: 37.5 (quartiles 26 to 44), accuracy 84% with all, median 85% after; ON-CTL, last third: 8.0 (quartiles 4 to 15), accura
[... 262 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/cavanagh-2018-01.yaml",
 "offset": 501,
 "limit": 480
}
```

```
501	- claim: fig3c-ctl-off-itpc-change
502	  outcome: reproduced
503	  notebook: reproduce_cavanagh_2018.ipynb
504	  output: claim:fig3c-ctl-off-itpc-change
505	  notes: 'Cluster from 1.5 to 3.3 Hz, 14 to 750 ms, controls higher, mass 4281, threshold 3377, p = 0.027
506	    (five seeds 0.024 to 0.029). Code''s width p = 0.016, code''s paired test p = 0.018. Template rule
507	    for blinks p = 0.046, reproduced (0.056 in the copy read in verification round 2); code''s medication
508	    labels p = 0.066, partially reproduced. The three checks agree with the main result (p 0.031 to 0.032).
509	    Question for the authors: in which session was patient 820 ON medication, and which label did the
510	    published analysis use?'
511	  deviations:
512	  - The components are fitted with another optimiser of the same model (logistic infomax by Picard, on
513	    every second sample) in place of runica, which the paper's code calls without options. The numerical
514	    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
515	    solution for some recordings still differs between machines.
516	  - Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1),
517	    so the two automatic rules in their APPLE_PDDys.m are run in place of it; both give this outcome.
518	  - The dataset disagrees with itself on which session of sub-018 (820) was ON. Assumed is participants.tsv,
519	    because it agrees with PDDys_4BIDS.xlsx and with the paper's 13 patients who were ON first. The label
520	    in the paper's ONOFF_4Oddball.mat gives a different outcome.
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/cavanagh-2018-01.yaml",
 "offset": 981
}
```

```
981	    reason: Proposed because the protocol takes the outcome under the claim's own seed. In the final run
982	      that seed has midline higher in four of four contrasts, which the criterion calls reproduced, where
983	      the verified copy, made on another machine, had three. The evidence for the change is weak. The
984	      deciding contrast leads by 1.42 against 1.33%. The four further seeds, six of the eight readings
985	      with 20 repeats and both checks with the last digits of the features changed give partially reproduced,
986	      and the VEOG at 1 to 20 Hz not reproduced. Notebook, cell claim:fig7-midline-features.
987	findings:
988	- kind: data_missing
989	  about: data
990	  severity: major
991	  notebook: reproduce_cavanagh_2018.ipynb
992	  output: finding-cut-recording
993	  statement: Session 1 of sub-009 (patient 810, ON medication) holds 63 of 200 sounds (44 standards, 10
994	    targets, 9 novels) and ends 0.8 s after the last. The paper's code (code/Step1_PreProcess_ODDBALL.m)
995	    merges a second file, 810_1_ODDBALLb, for this session, and that file is not in the dataset. No analysis
996	    of change over the task can use this session. Nothing in the README or participants.tsv says that
997	    it is cut.
998	- kind: metadata_error
999	  about: data
1000	  severity: major
[... 729 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-3000 $TMPDIR/sum.txt | sed -n '44,200p'; date -u
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The numbers of Table 1 and the classification of OFF patients against controls (78%, the paper has 82%, within tolerance) come out as reported or close to it, as do the decline of phase consistency in controls and its absence in PD. The late ERP enhancement holds ON medication and is weaker OFF.

The change of the ERP over novel trials at Fz differs between the groups in the direction opposite to the paper's words: the change is lower in PD. ON medication the voltage falls (p = 0.007 for 700 to 900 ms); in controls it tends to rise, which is not significant by itself (p = 0.164). The Methods and the code compute the first third minus the last, and the words fit last minus first, so the paper's words and its computation may disagree. The two claims on this change that are reproduced (Laplacian and components) show only that a difference exists. They do not support less habituation of the ERP in PD. OFF medication, more years since diagnosis go with a larger drop of the ERP and not a smaller one. That correlation sits on the threshold of significance (rho = 0.40, p = 0.048 here, 0.054 in the verified copy).

The correlations of classifier confidence with years since diagnosis depend on the feature, the coefficient, the order of trials or the draw of trials, and no test here shows that ON and OFF differ. The number of features that are enough varies with the seed, between 22 and 30, and the set that is kept can change with the last digits of the features.

The next cell prints the outcomes the criteria gave in this run, and the readings that differ.
Fri Jan  1 08:01:48 UTC 2027
```

**Agent calls Bash**

```bash
E=executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb; python3 $TMPDIR/show.py $E 151-151 | head -50 | cut -c1-400; grep -n "machine\|verified\|round\|processor" entries/cavanagh-2018/*.py | head -30
python3 - <<'X'
import yaml
t=open('attempts/cavanagh-2018-01.yaml').read(); d=yaml.safe_load(t)
for w in (100,102,104,105,106,108,110):
    print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==t)
print(d['verifications'][0].keys()); print(d['outcomes'][6].keys())
X
grep -n "proposed\|assumed\|seed_sensitive" -A12 schema*/*attempt* | head -120; ls schemas 2>/dev/null
python3 - <<'X'
import yaml
c=yaml.safe_load(open('claims/cavanagh-2018.yaml'))
for x in c['claims']:
    if x['id'] in('fig7-about-thirty-features','fig7-midline-features','fig6c-on-correlation-falls','habituation-novel-only','fig5c-confidence-years-dx-on-only','fig2c-off-correlation-frontal-midline','fig2c-off-habituation-years-dx','fig1-topography-frontal-midline'): print(x['id'],x.get('criterion'),x.get('expected'),'\n')
X
```

**Agent calls Bash**

```bash
sed -n 395,470p tools/entry.py; sed -n 1,80p docs/agents/author-revise-3.md 2>/dev/null; git status --short | grep -v '^??'
```

```
=== 151 code []

>>                                                      outcome five seeds agree
table1-groups-matched                             reproduced                 
target-counts-accurate                  partially_reproduced                 
updrs-no-medication-change                        reproduced                 
years-dx-levodopa-dose                            reproduced                 
fig1-standard-enhanced-in-pd            partially_reproduced             True
fig1-novel-enhanced-on                            reproduced             True
fig1-topography-frontal-midline         partially_reproduced                 
p3a-trend-larger-in-pd                            reproduced                 
p3a-highpass-1hz-reverses-trend         partially_reproduced                 
no-on-off-eeg-differences                         reproduced             True
fig2a-controls-habituate                      not_reproduced             True
fig2a-on-sensitization                  partially_reproduced             True
fig2a-pd-ctl-change-differs                   not_reproduced             True
fig2b-laplacian-frontal-midline                   reproduced             True
fig2c-off-habituation-years-dx                not_reproduced                 
fig2c-on-no-correlation                           reproduced                 
fig2c-off-correlation-frontal-midline         not_reproduced                 
[... 109 more lines not kept]
```

```
report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
                if shown not in listed:
                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif shown in present and tag:
                    cells = nbformat.read(entry_dir / shown, as_version=4).cells
                    if not any(tag in c.metadata.get("tags", []) for c in cells):
                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
        seen = set()
        for item in (attempt.get("findings_review") or {}).get("findings") or []:
            number, its = item["finding"], attempt.get("findings") or []
            if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
[... 65 more lines not kept]
```

**Agent**

Round-tripping the YAML is lossless, so I can edit it by script. Notebook text first.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb_edit.py <<'E'
import json
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
src=lambda i:''.join(C[i]['source'])
def put(i,t):
    assert C[i]['cell_type']=='markdown',i
    C[i]['source']=t.splitlines(True)
def sub(i,*pairs):
    t=src(i)
    for a,b in pairs:
        assert t.count(a)==1,(i,a,t.count(a)); t=t.replace(a,b)
    put(i,t)
def res(i,t):
    assert src(i).startswith('**Result:'),i
    put(i,t.strip())

sub(5,("That is corrected, and this copy, made on another machine than the one read in the second verification round, still has other ICA solutions for some recordings. The cause was not found.",
 "That is corrected, and a run made after it on another machine still had other ICA solutions for some recordings. The cause was not found."),
 ("The numbers below are those of this copy. On another machine they can move, and outcomes close to a threshold can change. Five did between these two copies, and the summary lists them.",
 "The numbers in the text are those of the copy read in the third verification round, and a later run on another day repeated them digit for digit. On another machine they can move, and outcomes close to a threshold can change. In one earlier run, made for the second revision, five claims got another outcome. The summary lists them."))
sub(10,("in 53 of 75 recordings","in 52 of 75 recordings"),("is only 0.29","is only 0.26"))
sub(13,("The highest raw correlation is below 0.2 in 25 recordings and below 0.1 in 15. In 11 of the 25 the removed component correlates above 0.5 with the VEOG at 1 to 20 Hz, so there the low value comes from drift and the component does hold blinks. In none of these 11 does the correlation of Fp1 and Fp2 with the VEOG stay above 0.5 afterwards.",
 "The highest raw correlation is below 0.2 in 26 recordings and below 0.1 in 15. In 12 of the 26 the removed component correlates above 0.5 with the VEOG at 1 to 20 Hz, so there the low value comes from drift and the component does hold blinks. In 11 of these 12 the correlation of Fp1 and Fp2 with the VEOG is below 0.5 afterwards. In the other, `sub-045_ses-01`, it stays at 0.79, so the removal is not complete."),
 ("leaves a kurtosis of 187","leaves a kurtosis of 189"),("in 59 of 75 recordings","in 58 of 75 recordings"),
 ("It changes the outcome of five: `fig5c-confidence-years-dx-on-only`, `fig6b-accuracy-increases-over-tertiles`, `fig6c-on-correlation-falls`, `fig7-about-thirty-features` and `fig7-midline-features`. All five rest on the classifier, and each is close to a threshold.",
 "It changes the outcome of six: `fig1-topography-frontal-midline`, the two claims on the OFF correlation of Figure 2C, `fig5c-confidence-years-dx-on-only`, `fig6b-accuracy-increases-over-tertiles` and `fig7-delta-most-discriminating`. Each is close to a threshold."))

res(42,"""**Result: partially reproduced.** ON medication the ERP to standards at FCz is larger than in controls from 262 to 1500 ms (cluster mass 1928 against a threshold of 287, p = 0.002). OFF medication no cluster survives: the largest has mass 32 against 245. The OFF difference over 400 to 700 ms has the same direction and is smaller (1.15 against 1.51, t = 1.95 against 3.18). All readings, seeds and checks give this outcome.""")
res(45,"""**Result: reproduced.** ON medication the novel ERP at FCz is larger than in controls from 130 to 296 ms and from 1048 to 1500 ms (p = 0.014 for the larger cluster). OFF medication no cluster is significant (largest mass 111 against 219), and the difference over the time of the ON clusters has the same sign (1.34, ON 2.11). All readings, seeds and checks agree.""")
res(48,"""**Result: partially reproduced.** The PD minus control difference is positive at Fz and FCz in all six contrasts. It is significant at FCz in all three conditions ON medication (t = 3.18, 2.36 and 3.03) and at neither site OFF medication (smallest p 0.057, standards at FCz).

The OFF part is close to the threshold. The template rule for blinks brings the OFF difference to targets at Fz to p = 0.045, and the check with the VEOG at 1 to 20 Hz to 0.043. Either would be reproduced. The other readings and both ICA restarts agree with the main one. The outcome rests on an assumption, as readings give different outcomes.""")
res(51,"""**Result: reproduced.** The P3a is larger in both medication states and in neither significantly: ON t = 1.62, p = 0.11, OFF t = 0.99, p = 0.32 (the paper has 1.90 and 1.56). The code's measure, the mean from 324 to 376 ms, gives 1.51 and 0.81. All readings and checks agree.""")
res(54,"""**Result: partially reproduced.** Both t values fall when the high-pass filter is raised to 1 Hz (ON 0.37, OFF 0.65), and the group difference is nearly gone, but it stays positive where the paper reports -.25 and -.75. All readings and checks give this. With the code's measure and the cut recording left out, the ON value is zero to two decimals.""")
res(57,"""**Result: reproduced.** None of the five contrasts has a significant cluster. The largest is in the novel ERP (mass 22 against 199, p = 0.41). All readings, seeds and checks agree, and so does flipping signs within pairs.""")
res(62,"""**Result: not reproduced.** The controls' ERP at Fz does not get smaller. From 400 to 700 ms it is 0.86 higher in the last third than in the first (t = 1.50, p = 0.146), and no cluster in the whole epoch is significant (largest mass 42 against 123). Under the template rule for blinks the increase is larger (1.31, p = 0.021) and still no cluster survives (p = 0.056). All seeds and checks agree. The direction is opposite to the paper's words, and fits its curves only if they show first minus last third, as the paper's Methods and Step3 have it. Simulated groups without a change get a significant cluster in 6.8% of cases with the code's permutation and 6.0% with sign flips, so the way of permuting does not explain the result.""")
sub(65,("(mass 282 against 135, p = 0.009)","(mass 282 against 134, p = 0.009)"),("One person falls by 11.05","One person falls by 11.04"))
res(68,"""**Result: not reproduced.** PD and controls differ in the direction opposite to the paper's words. The change of the ERP at Fz over the task is lower in PD than in controls, by 2.08 ON (t = -2.55, p = 0.014) and 1.63 OFF (t = -2.47, p = 0.017) over 400 to 700 ms. In controls the ERP tends to rise, which is not significant by itself (+0.86, p = 0.146, see `fig2a-controls-habituate`), and ON medication it falls. This is not less habituation in PD. ON the cluster from 578 to 732 ms is significant (mass 197 against 144, p = 0.031); OFF none is (83 against 122, p = 0.10). At FCz neither contrast differs (p = 0.51 and 0.86).

Two clusters of opposite sign would count as partial. The template rule for blinks gives both, and so does the first of the two ICA restarts. With the second restart only ON has one, and with the VEOG at 1 to 20 Hz neither has. A group difference in the mean change at Fz is in the data under all of them (p from 0.001 to 0.030). Its direction is what fails, and whether its clusters survive correction depends on how blinks are removed. The outcome rests on an assumption, as readings give different outcomes.""")
sub(71,("(t = -2.35, p = 0.023)","(t = -2.31, p = 0.025)"),("with a cluster from 370 to 860 ms and t = -3.36","with a cluster from 374 to 712 ms and t = -3.29"))
res(74,"""**Result: not reproduced.** OFF medication, rho is 0.39 (p = 0.054) with the change as first minus last third, and 0.32 (p = 0.13) without the patient diagnosed 20 years ago. The paper has .50 and .43. The correlation has the paper's sign only for first minus last. More years since diagnosis would then go with a larger drop of the ERP in the last third, which is more habituation and not less.

The criterion asks for p < 0.05 over all patients for a partial outcome, and the main reading misses it narrowly. The template rule for blinks (p = 0.044), the code's medication labels (0.049), the VEOG at 1 to 20 Hz (0.048) and the first ICA restart (0.045) are below it and would be partial. The cut recording kept (0.054) and the second restart (0.059) are not. Under no reading is the first value within 0.05 of .50 or the test without the outlier significant, so the claim is not fully reproduced under any. The outcome rests on an assumption, as readings give different outcomes.

A change to partially reproduced was proposed after the second verification round, because one run had p = 0.048 for the main reading. The verifier of the third round did not agree, since the main reading printed here does not give it, and the outcome is kept. What can be said is that the p value sits on the threshold and that the outcome can change with the machine.""")
res(77,"""**Result: reproduced.** ON medication the correlation is not significant: rho = 0.29 for first minus last third, p = 0.17 (n = 24). The paper has .10. All readings and checks agree. The value is not far below the OFF one (0.39), so the data do not show that the two states differ.""")
res(80,"""**Result: not reproduced.** The correlation is not specific to frontal midline sites. It is highest at C5 (0.46), and the sites with a significant positive correlation are C5 and PO7. Fz has 0.39 (p = 0.054) and FCz 0.06 (p = 0.77), so neither reading of the criterion holds and its partial case, one of the two significant, does not either.

Fz is on the threshold. It is significant with the template rule for blinks (p = 0.044), the code's medication labels (0.049), the VEOG at 1 to 20 Hz (0.048) and the first ICA restart (0.045), which would be partial. C5 is significant under each of them too, so none gives a correlation specific to the frontal midline. With 60 electrodes and no correction, about three are expected below 0.05 by chance. The outcome rests on an assumption, as readings give different outcomes.

A change to partially reproduced was proposed on a run with p = 0.048 at Fz. The verifier of the third round did not agree, for the same reason as for the claim on Fz, and the outcome is kept.""")
res(83,"""**Result: reproduced, and fragile.** Under reading (a), Fz for both conditions, none of the ten tests has a significant cluster. The nearest is the controls' change to standards (mass 72 against 126, p = 0.11; 0.097 to 0.116 over the four further seeds, 0.126 with sign flips). Under reading (b), FCz for standards and POz for targets, there is none either (nearest, ON targets at POz, p = 0.099). The two readings of the electrode agree.

The absence of a change is not firmly shown. With the template rule for blinks the controls' ERP to standards at Fz is higher in the last third from 1060 to 1374 ms (p = 0.015), and ON patients change to targets at POz from 1412 to 1500 ms (p = 0.041). Both ICA restarts give the change of controls as well (p = 0.016 each), and with the VEOG at 1 to 20 Hz it has p = 0.051. Under these the outcome would be not reproduced, except with the last, which just misses. No group differs from another under any. The outcome rests on an assumption, as the two blink rules give different outcomes.

A change to not reproduced was proposed on a run in which the main reading also had the change of controls (p = 0.017). The verifier of the third round did not agree, since the main reading printed here is not significant, and the outcome is kept.""")
res(87,"""**Result: reproduced.** The controls' phase consistency at FCz is highest at 2.41 Hz, 348 ms after the sound (0.483). Over all sessions the maximum is at the same frequency (0.444). All readings, the checks and the code's wavelet width put it between 2.2 and 2.7 Hz.""")
sub(92,("0 to 1068 ms (mass 10486 against 4157, p = 0.003)","0 to 1072 ms (mass 10363 against 4115, p = 0.003)"),("(p = 0.081)","(p = 0.083)"))
sub(95,("935 against 3852 (p = 0.54), OFF 496 against 3769 (p = 0.85)","922 against 3850 (p = 0.55), OFF 482 against 3737 (p = 0.86)"))
res(98,"""**Result: reproduced.** The decline is larger in controls than OFF medication over a cluster from 1.5 to 3.3 Hz and 12 to 750 ms (mass 4215 against 3381, p = 0.029). The five seeds, the three checks and the code's own test and wavelet width agree. The result is not far from the threshold. The template rule for blinks gives p = 0.056 and the code's medication labels p = 0.069, and both would be partial. The outcome rests on an assumption, as readings give different outcomes.""")
res(102,"""**Result: reproduced.** In the 2 to 4 Hz band 315 of 6759 points have p <= 0.05 with the larger decline in controls, and no cluster survives correction (largest mass 400 against 3612, p = 0.91). All readings, seeds, checks and variants agree.

The uncorrected part is weak evidence. The criterion asks for one point only, and that is easy to meet by chance: when the labels of controls and ON patients are shuffled, 72% of shuffles have such a point, and 18% have as large a share of points as the 4.7% found here.""")
sub(105,("one at 678 ms and Pz","one at 680 ms and Pz"))
sub(108,("t = -2.79 ON and -2.95 OFF, and the P3b-like factor -3.05 ON and -1.97 OFF (p = 0.055)","t = -2.68 ON and -2.82 OFF, and the P3b-like factor -3.02 ON and -1.92 OFF (p = 0.061)"),("(t = 0.24 and 0.25)","(t = 0.29 and 0.23)"))
res(114,"""**Result: reproduced.** OFF medication against controls in the novelty condition is classified with 84% accuracy (sensitivity 80, specificity 88), where the paper has 82%. Every reading gives 80 to 86%, the checks 80 to 84%, and the four further seeds 82%. It is the highest of the six contrasts under the claim's own seed, where OFF standards have 80%. Under one further seed OFF standards equal it (82%). The criterion is on the accuracy of this contrast and not on its rank.""")
res(117,"""**Result: partially reproduced.** Novel sounds give the highest accuracy in both states: ON 68% (standards 58, targets 54) and OFF 82% (standards 76, targets 76). The two states are not alike, as OFF is 14 points higher and the criterion allows 8.2. All readings, seeds and checks agree, with differences of 12 to 18 points. With the code's medication labels ON novel sounds only equal ON targets (66%).""")
res(121,"""**Result: reproduced.** ON medication, confidence in the novelty condition correlates with years since diagnosis (Spearman 0.43, p = 0.033), and OFF medication no condition does (0.23 to 0.34, p from 0.092). This meets the criterion, and it is weak evidence for the claim.

- It holds for Spearman only. Pearson gives 0.30 (p = 0.15) for ON, which would be not reproduced.
- It depends on the draw of the trials. Two of the five seeds meet the criterion. The three others have p from 0.051 to 0.058 for ON and would be not reproduced. Of 100 further draws, 75% give reproduced, 3% partially and 22% not reproduced.
- The data do not show that ON and OFF differ. A paired bootstrap of ON minus OFF gives a 95% interval from -0.33 to 0.70 for novel sounds.
- With the VEOG at 1 to 20 Hz the ON correlation is 0.39 (p = 0.057), which would be not reproduced. Squared amplitude and the code's medication labels meet the criterion in another condition than novel sounds (ON standards, p = 0.008, and ON targets, p = 0.028). Squared amplitude with the template rule gives a significant correlation for OFF standards too, which would be partial.
- Confidence is the absolute distance from the boundary, so patients classified wrongly with confidence count as well. The signed distance shows no relation (ON 0.10, OFF 0.22).

Without the patient with most years the values are 0.44 (p = 0.032) ON and 0.30 (p = 0.15) OFF. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
sub(126,("all novel trials give 73%, the thirds 61, 68 and 67%, and the difference between last and first 45%","all novel trials give 74%, the thirds 64, 71 and 67%, and the difference between last and first 40%"),("the averaged difference 67%","the averaged difference 66%"))
res(129,"""**Result: reproduced.** The mean over ON and OFF rises from 63 to 69 and 71%, so the claim holds under reading (b). It comes from OFF medication alone, 64, 72 and 84%. ON medication accuracy is 62, 67 and 58%, lower in the last third than in the first, so reading (a) fails.

The step from the middle to the last third is about one person of 50, and the steady rise is not stable. One of the five seeds (65, 68 and 68%), squared amplitude (64, 66 and 65%) and the VEOG at 1 to 20 Hz (66, 69 and 68%) do not have it and would be partial, and only 48% of 100 further draws of the trials give a mean that rises steadily. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
res(132,"""**Result: reproduced.** OFF medication, the Spearman correlation rises from 0.20 to 0.35 and 0.52 (p = 0.008 in the last third), and is weakly positive for the difference (0.14, p = 0.50). Pearson gives the same pattern (0.02, 0.36, 0.70 and 0.13). All five seeds and all checks agree, and so do 93% of 100 further draws of the trials; the others are partial.

Three things limit this. The correlation for the difference is small and not significant, and a negative value would be partial. It was -0.02 in the copy of the first verification round, and its bootstrap interval runs from -0.28 to 0.54. With 25 patients the rise itself is uncertain: the bootstrap interval of last minus first third runs from -0.26 to 0.86. The rise also depends on choices. Squared amplitude has no steady rise, and with the trial order the paper's code leaves, the pattern is gone (0.44, 0.19, 0.33). The outcome rests on an assumption, as readings give different outcomes.""")
res(136,"""**Result: partially reproduced.** ON medication, the Spearman correlation is 0.33, 0.34 and 0.16 over the thirds. The last third is lower than the first without a steady fall, which the criterion calls partial.

Most of the evidence agrees. Three of the four further seeds give partial, and so do 87% of 100 further draws of the trials; 12% give a steady fall. The template rule for blinks, that rule with squared amplitude, and the VEOG at 1 to 20 Hz also give partial. One seed, the code's medication labels, the matched set cut to the short recording and both ICA restarts give a steady fall, which would be reproduced. Squared amplitude (0.16, 0.42, 0.27) and the code's trial order (0.20, 0.06, 0.49) have the last third above the first, which would be not reproduced. The last third is below the first in nearly all draws (above it in 1%). The bootstrap interval of last minus first third runs from -0.70 to 0.44, so the fall is not shown to be more than chance.

One result counts against the claim. The difference between the last and first thirds correlates positively with years since diagnosis ON medication (0.43, p = 0.036; bootstrap interval 0.02 to 0.71). The legend of Figure 6 gives ON the opposite pattern to OFF, so a positive value is not what the paper describes. The criterion does not use this measure for ON.

Pearson falls steadily (0.37, 0.20, 0.01) under the claim's seed and in 34% of the draws. Spearman decides here, as explained at the start of this part. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.

A change to reproduced was proposed on a run in which the claim's own seed gave a steady fall (0.45, 0.25, 0.19). The verifier of the third round did not agree, since the claim's own seed gives the partial case here, and the outcome is kept.""")
res(143,"""**Result: reproduced.** The median over all 200 repeats is 29.5 features, 1.0% of 3000. The contrasts differ, with medians of 23 and 28.5 OFF (all novel trials, last third) and 34.5 and 33 ON, so reading (a) fails for one of four and (b) holds.

The number is not stable.

- The five seeds give 29.5, 24, 21.5, 27 and 29. Two fall below the tolerance of 25 to 35 and would be not reproduced, as none of their four contrasts is within it either. The medians of single contrasts run from 8 to 52.5 over the seeds.
- The removal amplifies the last digits. When the features are changed by about 1 part in 10 million, with the same removal orders, 7 to 15 of 20 repeats per contrast keep another set, and the number kept changes by up to 43 in a repeat. The median over the 20 repeats hardly moves (30, and 29.5 and 30 in the two draws). Each decision depends on the ones before it, so one borderline case changes the rest. This is why copies of this notebook made on different machines give different numbers for Figure 7.
- Of the variants, the code's medication labels (21.5), the template rule with squared amplitude (24) and the code's trial order (24) fall below the tolerance. Taking the 5% as percentage points gives 27, and the check with the VEOG at 1 to 20 Hz 25.5.

What holds in all of them is that about 1% of the features is enough (0.7 to 1.0%).

The accuracies after removal, 71 to 84% here, are optimistic. They are measured on the same held-out pairs that decided which features to keep, as in the paper's procedure. No claim uses them. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
res(146,"""**Result: reproduced.** Delta has the highest share of kept features in all four contrasts: 1.50 against 0.82% for the next band, 1.84 against 1.68%, 1.70 against 1.38%, and 1.53 against 1.42% (ON, last third). All five seeds give four of four.

The lead in the last contrast is small, and it decides whether the outcome is reproduced or partial. Squared amplitude, alone and with the template rule, the code's medication labels, the matched set cut to the short recording, bands by true frequency and the VEOG at 1 to 20 Hz put another band first there and give three of four. In the other three contrasts delta leads under every seed, reading and check. The outcome rests on an assumption, as readings give different outcomes.""")
res(149,"""**Result: partially reproduced.** Midline sites keep more delta features than the others in two of the four contrasts: OFF with all novel trials (2.08 against 1.44%) and ON with the last third (2.83 against 1.39%). They keep slightly fewer for ON with all novel trials (1.75 against 1.85%) and OFF with the last third (1.67 against 1.70%). The criterion calls two or three of four partial.

The count moves between two and four. The four further seeds give 4, 3, 2 and 2. Squared amplitude, the template rule and the matched set cut to the short recording give 4, which would be reproduced, and so does one of the two draws with the last digits of the features changed. The other draw, the template rule with squared amplitude, the cut recording left out and the VEOG at 1 to 20 Hz give 3. The code's medication labels, the code's trial order and the 5 percentage points give 2.

Not all midline areas share in it. FCz is above the mean of the other sites in all four contrasts, Cz in two, and Fz and Pz in one each. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.

A change to reproduced was proposed on a run in which the claim's own seed gave four of four. The verifier of the third round did not agree, since it gives two here, and the outcome is kept.""")

t=src(150)
def s(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
for cl,old in [('fig2c-off-habituation-years-dx','partially reproduced'),('fig2c-off-correlation-frontal-midline','partially reproduced')]:
    pass
s("(`fig1-topography-frontal-midline`) | partially reproduced |  |  |","(`fig1-topography-frontal-midline`) | partially reproduced | yes |  |")
s("(`fig5c-confidence-years-dx-on-only`) | reproduced | yes |  |","(`fig5c-confidence-years-dx-on-only`) | reproduced | yes | yes |")
s("(`fig6b-accuracy-increases-over-tertiles`) | reproduced |  |  |","(`fig6b-accuracy-increases-over-tertiles`) | reproduced | yes | yes |")
s("(`fig7-delta-most-discriminating`) | reproduced | yes | yes |","(`fig7-delta-most-discriminating`) | reproduced | yes |  |")
for a in ["not reproduced (proposed: partially reproduced)","reproduced (proposed: not reproduced)","partially reproduced (proposed: reproduced)"]:
    o,p=a.split(' (proposed: '); t=t.replace(a,f"{o} (proposed and not agreed: {p}")
i=t.index("Outcomes are those agreed in the second"); j=t.index("A failure to reproduce here")
t=t[:i]+"""Outcomes are those agreed in verification, and the criteria give the same ones in this copy. For five claims another outcome was proposed after the second round, from a run on another machine in which the ICA of some recordings ended in another solution. The verifier of the third round read this copy, where that run's numbers do not appear, and agreed with none of the five. The outcomes are kept, and the proposals stay in the record with the verifier's view.

These five outcomes can change between runs on different machines. The two claims on Figure 2C turn on a p value of 0.054 here and 0.048 in that run. For `habituation-novel-only` the main reading has p = 0.11 here and had 0.017 there, and the template rule and both ICA restarts give not reproduced here too, so the absence of a change is not firmly shown. For `fig6c-on-correlation-falls` and `fig7-midline-features` most seeds give partial in both runs.

"""+t[j:]
s("(78%, the paper has 82%, within tolerance)","(84%, the paper has 82%, within tolerance)")
s("(p = 0.164)","(p = 0.146)")
s("OFF medication, more years since diagnosis go with a larger drop of the ERP and not a smaller one. That correlation sits on the threshold of significance (rho = 0.40, p = 0.048 here, 0.054 in the verified copy).",
  "OFF medication, the correlation of the change with years since diagnosis is just short of significance (rho = 0.39, p = 0.054). Its sign would mean that more years go with a larger drop of the ERP and not a smaller one.")
s("between 22 and 30,","between 21.5 and 29.5,")
put(150,t)
new=json.dumps(nb,indent=1,ensure_ascii=False)+("\n" if raw.endswith("\n") else "")
open(P,'w').write(new)
E
cp entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/nb_edit.py && git diff --stat && grep -n "rather\|—" entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb | head; grep -no "in this copy\|this copy\|verified copy\|final run\|second verification[^.]*" entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb; date -u
```

```
.../cavanagh-2018/reproduce_cavanagh_2018.ipynb    | 164 +++++++++++----------
 1 file changed, 88 insertions(+), 76 deletions(-)
1438:second verification round, because one run had p = 0
2929:in this copy
2929:this copy
Fri Jan  1 08:04:10 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rest.py <<'E'
import yaml,re,json
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'
t=open(P).read()
for a,b in [("and a later run on another day repeated them digit for digit","and a later run repeated them digit for digit"),
 ("Under these the outcome would be not reproduced, except with the last, which just misses. No group","The template rule and the restarts would give not reproduced, and the VEOG at 1 to 20 Hz just misses it. No group")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
json.loads(t); open(P,'w').write(t)

# README
R='entries/cavanagh-2018/README.md'; t=open(R).read()
def s(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
s("| PD larger at frontal midline sites in every condition | Partially reproduced |","| PD larger at frontal midline sites in every condition | Partially reproduced (assumption) |")
s("| Classifier confidence follows years since diagnosis, ON only | Reproduced (assumption) |","| Classifier confidence follows years since diagnosis, ON only | Reproduced (assumption) (seed) |")
s("| Accuracy rises from the first to the last third | Reproduced |","| Accuracy rises from the first to the last third | Reproduced (assumption) (seed) |")
s("| Delta band holds the most discriminating features | Reproduced (assumption) (seed) |","| Delta band holds the most discriminating features | Reproduced (assumption) |")
assert t.count("; proposed: ")==5; t=re.sub(r"; proposed: ([a-z ]+) \|",r"; proposed, not agreed: \1 |",t)
i=t.index('"Assumption" marks'); j=t.index('"Reproduced" for the two claims')
t=t[:i]+'''"Assumption" marks an outcome that rests on a choice the paper leaves open and that other readings
would change; "seed" marks one that is not the same under all five seeds. "Proposed, not agreed" is an
outcome the author proposed after the second verification round and the verifier of the third round did
not agree with. The verified outcome is kept.

The numbers depend on the machine. With the instruction set fixed, runs on one machine repeat digit for
digit, but on another machine the ICA of some recordings can end in another solution, and outcomes close
to a threshold can change. The five proposals came from one such run. The numbers in the notebook and the
record are those of the copy the verifier read in the third round, in which the criteria give the
verified outcomes. The five outcomes remain fragile. Above all, "No change over trials for standards and
targets" is not firmly shown, because the other rule for removing blinks and two restarts of the ICA give
a change in controls.

'''+t[j:]
s("(p = 0.164)","(p = 0.146)")
open(R,'w').write(t)

# record
A='attempts/cavanagh-2018-01.yaml'; d=yaml.safe_load(open(A))
O={o['claim']:o for o in d['outcomes']}
before={k:v['outcome'] for k,v in O.items()}
Qc="Question for the authors: which components were removed from each recording, and what did they look like (Step1 lists them by number only)?"
Qs="Question for the authors: is Figure 2A first minus last third, as the Methods and Step3 have it, or last minus first, as its legend says?"
Qm="Question for the authors: in which session was patient 820 ON medication, and which label did the published analysis use?"
KEEP="A change was proposed from an earlier run on another machine; see proposed."
N={
'fig1-standard-enhanced-in-pd':"ON against CTL, a cluster from 262 to 1500 ms with PD larger (mass 1928, threshold 287, p = 0.002). OFF against CTL, no significant cluster (largest mass 32, threshold 245, p = 0.195), although the mean from 400 to 700 ms is larger by 1.15 (t = 1.95; ON 1.51, t = 3.18). Under the five seeds the thresholds are 228 to 287 (ON) and 195 to 298 (OFF), p 0.001 to 0.002 and 0.187 to 0.197, and the outcome is the same. The three checks (VEOG at 1 to 20 Hz, two ICA restarts) agree.",
'fig1-novel-enhanced-on':"ON against CTL, clusters from 1048 to 1500 ms (mass 542, threshold 211, p = 0.014) and 130 to 296 ms, PD larger. OFF against CTL, none (largest mass 111, threshold 219, p = 0.095); over the time of the ON clusters the mean difference is 2.11 ON and 1.34 OFF. Over the five seeds p is 0.014 to 0.017 (ON) and 0.084 to 0.104 (OFF), same outcome. The three checks agree.",
'fig1-topography-frontal-midline':"Positive at both sites in 6 of 6 contrasts. ON significant at FCz for standards (t = 3.18, p = 0.003), targets (2.36, 0.022) and novels (3.03, 0.004). OFF not significant at either site (FCz standards p = 0.057, Fz targets p = 0.076). The OFF part is close to the threshold. Fz targets OFF have p = 0.045 with the template rule for blinks and 0.043 in the check with the VEOG at 1 to 20 Hz, and both give reproduced. The code's medication labels (p = 0.053), the cut recording left out and both ICA restarts give the main outcome. PD is larger at central sites near the midline (CP1, C1, CPz, C3, CP3, Cz) as well. "+Qc,
'p3a-trend-larger-in-pd':"ON t(48) = 1.62, p = 0.11, difference 0.93; OFF t(48) = 0.99, p = 0.32, difference 0.68. The paper has 1.90 and 1.56. With the mean from 324 to 376 ms (Step3) 1.51 and 0.81. The three checks agree.",
'p3a-highpass-1hz-reverses-trend':"ON t = 0.37, p = 0.71, OFF t = 0.65, p = 0.52, against 1.62 and 0.99 at 0.1 Hz; the paper has -.25 and -.75. The trend goes away and does not reverse. With the mean from 324 to 376 ms 0.22 and 0.29. The three checks agree.",
'no-on-off-eeg-differences':"Largest cluster mass and threshold: standard FCz 0 and 195, novel FCz 22 and 199, target POz 0 and 188, change at Fz 18 and 123, change at Fz with the Laplacian 0 and 309. The nearest to significance under any reading is the change at Fz with the code's medication labels (94 against 126, p = 0.092). Over the five seeds the p values move by at most 0.018. The three checks agree.",
'fig2a-controls-habituate':"Mean from 400 to 700 ms, last minus first third, +0.86 (t(24) = 1.50, p = 0.146). No significant cluster (largest mass 42, threshold 123, p = 0.245; over five seeds thresholds 120 to 135, p 0.241 to 0.259, same outcome). Template rule for blinks +1.31, t = 2.48, p = 0.021, largest mass 132 against 140. The three checks agree. The sign is opposite to the claim's; Step3 computes first minus last, so the paper's words and its computation may disagree. "+Qs,
'fig2a-on-sensitization':"A cluster from 650 to 826 ms with the last third lower (mass 282, threshold 134, p = 0.009; over five seeds thresholds 125 to 134, p 0.009 to 0.011). Mean from 700 to 900 ms -1.93, t(23) = -2.96, p = 0.007 (lower in 17 of 24 people, Wilcoxon p = 0.011; without the lowest value p = 0.010). The timing is the paper's and the direction is opposite to its words, which is the partial outcome the criterion names. The three checks agree. OFF has no cluster (mass 47 against 106; mean -0.73, p = 0.164). "+Qs,
'fig2a-pd-ctl-change-differs':"ON against CTL, a cluster from 578 to 732 ms with PD lower (mass 197, threshold 144, p = 0.031); OFF against CTL none (mass 83, threshold 122, p = 0.100). Mean from 400 to 700 ms at Fz -2.08 (t = -2.55, p = 0.014) and -1.63 (t = -2.47, p = 0.017); FCz t = -0.66 and 0.17. In controls the voltage tends to rise over the task, which is not significant by itself (p = 0.146), and ON medication it falls, so this is not less habituation in PD. Over five seeds p is 0.029 to 0.034 and 0.099 to 0.114, same outcome. With the template rule both have clusters of opposite sign (454 to 738 and 410 to 666 ms) and the outcome is partially reproduced. Checks: ICA restart 1 gives partially reproduced (OFF p = 0.021), restart 2 (ON p = 0.029, OFF 0.098) and the VEOG at 1 to 20 Hz (0.102, 0.111) not reproduced. "+Qc+" "+Qs,
'fig2b-laplacian-frontal-midline':"The sign in voltage is negative (PD lower) for both. ON, no significant cluster at Fz, map at Fz t = -2.31, p = 0.025; significant sites Fz and, with opposite sign, P3. OFF, a cluster from 374 to 712 ms at Fz, map t = -3.29, p = 0.002; significant sites Fz and, with opposite sign, PO3 and AF4. FCz is not significant (p = 0.73 and 0.74). The five seeds give the same clusters and outcome, and the three checks agree. Reproduced here means that the difference found in this attempt is local to Fz. Its direction is opposite to the paper's words, so it does not support less habituation in PD.",
'fig2c-off-habituation-years-dx':"First minus last third, rho = 0.39, p = 0.054 (n = 25); without the outlier (20 years) 0.32, p = 0.132. Last minus first gives the same values with a negative sign. A positive correlation (first minus last) would mean that more years go with a larger drop of the voltage at Fz in the last third, not with less habituation. Partially reproduced with the template rule (0.41, p = 0.044) and the code's medication labels (0.40, p = 0.049), and in the checks with the VEOG at 1 to 20 Hz (0.40, p = 0.048) and ICA restart 1 (0.40, p = 0.045). Not reproduced with the cut recording kept (p = 0.054) and ICA restart 2 (0.38, p = 0.059). The result sits on the threshold, and none is within 0.05 of .50. "+KEEP+" "+Qc+" "+Qs+" "+Qm,
'fig2c-on-no-correlation':"rho = 0.29 (first minus last), p = 0.171, n = 24; with the cut recording 0.29, p = 0.154, n = 25. The paper has .10. The three checks agree (0.32 to 0.38, smallest p = 0.067). The OFF value is 0.39, and the difference between the states is not tested.",
'fig2c-off-correlation-frontal-midline':"Sign first minus last. Highest rho at C5 (0.46); significant positive C5 and PO7, negative P4 and C2; Fz 0.39 (p = 0.054), FCz 0.06 (p = 0.771). Neither reading of the criterion holds, nor its partial case. Fz is significant, which gives partially reproduced, with the template rule (p = 0.044), the code's medication labels (0.049), the VEOG at 1 to 20 Hz (0.048) and ICA restart 1 (0.045), always with C5. It is not with the cut recording kept (0.054) and ICA restart 2 (0.059). "+KEEP+" "+Qc+" "+Qm,
'habituation-novel-only':"Reading (a), Fz for both, no significant cluster in ten tests. The nearest is CTL standards (mass 72, threshold 126, p = 0.111; 0.097 to 0.116 over the four further seeds; sign flips 0.126). Reading (b), FCz and POz, none in ten (nearest ON targets at POz, p = 0.099). The result is fragile. With the template rule CTL standards at Fz change, with the last third higher from 1060 to 1374 ms (mass 394, threshold 177, p = 0.015), and so do ON targets at POz (1412 to 1500 ms, p = 0.041), which gives not reproduced. Both ICA restarts give not reproduced too (CTL standards p = 0.016 each), and with the VEOG at 1 to 20 Hz p is 0.051, reproduced. The absence of a change for standards is not firmly shown. "+KEEP+" "+Qc,
'fig3a-novel-low-frequency-itpc':"Controls, maximum 0.483 at 2.41 Hz and 348 ms; all sessions 0.444 at 2.41 Hz and 302 ms; code's wavelet width 0.487 at 2.45 Hz and 0.448 at 2.26 Hz. The three checks agree (2.41 to 2.61 Hz).",
'fig3b-controls-itpc-declines':"Cluster from 1.4 to 4.6 Hz, 0 to 1072 ms, first third higher, mass 10363, threshold 4115, p = 0.003; over five seeds thresholds 3879 to 4167, p 0.002 to 0.005. A cluster of opposite sign, 2.1 to 4.9 Hz and 934 to 1484 ms, has p = 0.083. The three checks agree. Each third holds 9 or 10 trials in every person.",
'fig3b-pd-itpc-no-change':"ON largest mass 922, threshold 3850, p = 0.549 (five seeds 0.543 to 0.566); OFF 482, 3737, p = 0.864 (0.860 to 0.864). The three checks agree.",
'fig3c-ctl-off-itpc-change':"Cluster from 1.5 to 3.3 Hz, 12 to 750 ms, controls higher, mass 4215, threshold 3381, p = 0.029 (five seeds 0.026 to 0.031). Code's width p = 0.018, code's paired test p = 0.019. Template rule for blinks p = 0.056 and code's medication labels p = 0.069, both partially reproduced. The three checks agree with the main result (p 0.031 to 0.038). "+Qc+" "+Qm,
'fig3d-ctl-on-itpc-uncorrected':"315 of 6759 points in the 2 to 4 Hz band with p <= 0.05 and controls higher (highest t 2.49); largest cluster 4.6 to 5.3 Hz, mass 400, threshold 3612, p = 0.913 (five seeds 0.909 to 0.916). The three checks agree. The uncorrected part is weak evidence. With the labels of controls and ON patients shuffled 2000 times, 72% of shuffles have at least one such point, which is all the criterion asks, and 18% have as large a share as the 4.7% found.",
'fig4ab-pca-factors':"Of seven factors (24.2, 21.8, 7.0, 6.3, 4.0, 3.1 and 2.3% of variance), factor 2 peaks at 364 ms with its map largest at FCz, factor 3 at 510 ms with Fz, factor 1 at 680 ms with Pz. With ten factors, as in Step7, the peaks are 352, 510 and 678 ms with the same sites. The three checks agree. Without the limit of 1000 ms on the late factors the same factors are matched under every reading.",
'fig4c-habituation-not-one-component':"PD minus CTL at Fz: novelty-P3-like factor ON t = -2.68, p = 0.010, OFF t = -2.82, p = 0.007; P3b-like factor ON t = -3.02, p = 0.004, OFF t = -1.92, p = 0.061; P3a-like factor ON t = 0.29, OFF t = 0.23. The signs are those of the voltage, opposite to the paper's words, so reproduced means only that a difference exists in both factors and not that PD habituates less. With the template rule the P3b-like factor (peak 784 ms) does not hold and the outcome is partially reproduced. The three checks and ten factors give the main outcome. "+Qc,
'fig5b-max-accuracy':"Total accuracy 84% (sensitivity 80, specificity 88; binomial p against 50% below 0.0001). Five seeds 84, 82, 82, 82 and 82%. Others under the claim's seed: ON standard 56, ON target 56, ON novel 66, OFF standard 80, OFF target 74. OFF novelty is the highest of the six under the claim's own seed and three further ones; under seed + 4000 OFF standard equals it. Squared amplitude 82%, template rule 86%, both together 80%; checks 80 to 84%. Matched trials per condition are 27 to 29 (paper 23 to 29), so epoch rejection is lighter here than the authors' was.",
'fig5a-novelty-best-condition':"ON standard 58, target 54, novelty 68%; OFF 76, 76 and 82%. Novelty is highest in both and the states differ by 14 points (criterion 8.2). Over five seeds the difference is 12 to 18 points, over the readings 14 to 18, in the checks 12 to 14. With the code's medication labels ON novelty only equals ON targets (66%).",
'fig5c-confidence-years-dx-on-only':"Spearman, ON novel 0.43 (p = 0.033), standard 0.39 (0.054), target 0.25 (0.220); OFF novel 0.23 (0.271), standard 0.31 (0.127), target 0.34 (0.092). Reproduced under Spearman with readings (a) and (b); not under Pearson (ON novel 0.30, p = 0.149). Without the patient with most years ON novel is 0.44 (p = 0.032) and OFF novel 0.30 (0.153). ON novel over the five seeds 0.43, 0.39, 0.39, 0.38 and 0.41 (p 0.033, 0.057, 0.051, 0.058, 0.043); the claim's own seed and seed + 4000 give reproduced, the three others not reproduced. Of 100 further draws of the trials 75% give reproduced, 3% partially and 22% not. A paired bootstrap of ON minus OFF gives a 95% interval of -0.33 to 0.70, so the states are not shown to differ. Squared amplitude gives reproduced through ON standards (0.52, p = 0.008), and partially reproduced with the template rule (OFF standard 0.41, p = 0.042). The code's medication labels give reproduced through ON targets (0.44, p = 0.028), with ON novel 0.24. Checks: VEOG at 1 to 20 Hz not reproduced (ON novel 0.39, p = 0.057), both ICA restarts reproduced. The signed score gives nothing (ON novel 0.10). The evidence for the claim is weak. Question for the authors: which correlation was used, and is the feature the amplitude or its square?",
'fig6b-tertiles-lower-difference-lowest':"ON all 68, first 65, middle 67, last 54, difference 38; OFF all 80, first 64, middle 76, last 80, difference 42; means 74, 64, 71, 67 and 40%. Over five seeds the mean for the difference is 39 to 45% and the outcome is the same; the three checks agree. O7(b), spectrum of trial differences, gives 72% and O7(c), spectrum of the averaged difference, 66% for the difference; both partially reproduced. Question for the authors: how was the difference between thirds formed for classification?",
'fig6b-accuracy-increases-over-tertiles':"Mean 63, 69 and 71% (reading b). OFF 64, 72 and 84; ON 62, 67 and 58 (reading a fails). Mean of the last third over the five seeds 71, 71, 70, 68 and 69%; seed + 3000 (65, 68, 68) is partially reproduced, the others reproduced. Of 100 further draws of the trials 48% give a mean that rises steadily. Squared amplitude 64, 66 and 65 (partially reproduced), with the template rule 63, 65 and 69 (reproduced). Checks: VEOG at 1 to 20 Hz 66, 69 and 68 (partially reproduced), both ICA restarts reproduced. With the code's trial order both states rise (ON 58, 60, 65; OFF 64, 72, 80). Question for the authors: is the feature the amplitude or its square?",
'fig6c-off-correlation-grows':"Spearman 0.20, 0.35 and 0.52 (p = 0.346, 0.083, 0.008), difference 0.14 (p = 0.502); Pearson 0.02, 0.36 and 0.70, difference 0.13. Over the five seeds the last third is 0.48 to 0.53 and the difference 0.14 to 0.44, all reproduced. Of 100 further draws of the trials 93% give reproduced and 7% partially (Pearson 96 and 4%). The bootstrap 95% interval of last minus first third is -0.26 to 0.86, and of the difference measure -0.28 to 0.54. The three checks agree; their difference measure is 0.02 to 0.11. It was -0.02 in the copy read in verification round 1, and below zero the outcome would be partial. Squared amplitude 0.20, -0.01 and 0.52 (partially reproduced), also with the template rule. Difference measure under O7(b) 0.53, under O7(c) 0.17. Code's trial order 0.44, 0.19, 0.33 and -0.15 (not reproduced). Questions for the authors: were the thirds of Figure 6 in order of time (Step4 leaves cut sets shuffled), which correlation was used, and is the feature the amplitude or its square?",
'fig6c-on-correlation-falls':"Spearman 0.33, 0.34 and 0.16 (p = 0.118, 0.103, 0.448), difference 0.43 (p = 0.036); Pearson 0.37, 0.20 and 0.01, difference 0.41. The last third is below the first without a steady fall, the partial case. Last third over the five seeds 0.10 to 0.24; seed + 1000 falls steadily (0.47, 0.42, 0.10) and is reproduced, the three others are partially reproduced. Of 100 further draws of the trials 12% give reproduced, 87% partially and 1% not (Pearson 34, 66 and 0%). The bootstrap 95% interval of last minus first third is -0.70 to 0.44. The difference measure is positive (bootstrap 0.02 to 0.71), where Figure 6 gives ON the opposite pattern to OFF, so it counts against the claim; the criterion does not use it. The code's medication labels (0.42, 0.31, 0.07) and the strict matching (0.40, 0.22, 0.22) give reproduced; the template rule (0.46, 0.47, 0.03), alone and with squared amplitude, partially; squared amplitude (0.16, 0.42, 0.27) and the code's trial order (0.20, 0.06, 0.49) not reproduced. Checks: both ICA restarts reproduced, VEOG at 1 to 20 Hz partially. "+KEEP+" Questions for the authors: as for fig6c-off-correlation-grows. "+Qm,
'fig7-about-thirty-features':"Median over 200 repeats 29.5 (reading b); by contrast 23.0 (OFF, all novel), 34.5 (ON, all novel), 28.5 (OFF, last third) and 33.0 (ON, last third). Five seeds 29.5, 24.0, 21.5, 27.0 and 29.0; seeds + 1000 and + 2000 are not reproduced, as no single contrast is within tolerance either, the others reproduced. Single contrasts run from 8.0 to 52.5 over the seeds. With the features changed by about 1 part in 10 million and the same removal orders, 7 to 15 of 20 repeats per contrast keep another set, and the median of the 20 repeats goes from 30.0 to 29.5 and 30.0, so the numbers differ between machines. Median accuracy after removal is 71 to 84%, not below that with all features; it is optimistic, because the pairs that measure it also guided the removal. Variants 21.5 to 30.0; code's medication labels 21.5 (not reproduced), template rule with squared amplitude 24.0 and code's trial order 24.0 (both partially reproduced). Check, VEOG at 1 to 20 Hz 25.5 (reproduced). "+Qm,
'fig7-delta-most-discriminating':"Delta against the next band: OFF all novel 1.50 and 0.82%, ON all novel 1.84 and 1.68%, OFF last third 1.70 and 1.38%, ON last third 1.53 and 1.42%. Delta is highest in 4 of 4 contrasts under each of the five seeds. In 3 of 4 (partially reproduced) with squared amplitude, alone and with the template rule, the code's medication labels and the strict matching (20 repeats each), with bands by true frequency, and in the check with the VEOG at 1 to 20 Hz. The template rule alone and both checks with the last digits of the features changed give 4 of 4. The contrast that fails is always ON, last third. Question for the authors: is the feature the amplitude or its square? "+Qm,
'fig7-midline-features':"Midline against other sites: OFF all novel 2.08 and 1.44%, ON all novel 1.75 and 1.85%, OFF last third 1.67 and 1.70%, ON last third 2.83 and 1.39%, so 2 of 4, the partial case. In the order of the contrasts above Fz 1.00, 1.00, 0.50 and 2.50; Cz 1.00, 2.00, 1.50 and 5.50; Pz 2.00, 0.50, 0.50 and 0.50. Contrasts with midline higher over the five seeds 2, 4, 3, 2 and 2 (reproduced under seed + 1000, partially under the others). Squared amplitude, the template rule and the strict matching give 4 of 4 (reproduced); both rules together and the cut recording left out 3; the code's medication labels, the code's trial order and the 5 percentage points 2 (20 repeats each). Checks: VEOG at 1 to 20 Hz 3 of 4, last digits of the features changed 4 and 3 of 4. "+KEEP+" "+Qc+" Question for the authors: is the feature the amplitude or its square?",
}
for k,v in N.items(): O[k]['notes']=v
O['fig2c-off-habituation-years-dx']['measured']=[0.39,0.32]
O['fig5b-max-accuracy']['measured']=84.0
O['fig7-about-thirty-features']['measured']=29.5

# deviations
def dev(c,start,new):
    L=O[c]['deviations']; h=[i for i,x in enumerate(L) if x.startswith(start)]
    assert len(h)==1,(c,start,h); L[h[0]]=new
O1A=[x for x in O['fig2a-pd-ctl-change-differs']['deviations'] if x.startswith('Open detail O1')][0]
assert 'Assumed is the rule' in O1A
for c in ['fig1-topography-frontal-midline','fig2c-off-habituation-years-dx','fig2c-off-correlation-frontal-midline','habituation-novel-only','fig3c-ctl-off-itpc-change']: dev(c,'Open detail O1',O1A)
O1same=[x for x in O['p3a-trend-larger-in-pd']['deviations'] if x.startswith('Open detail O1')][0]
amp=[x for x in O['fig5c-confidence-years-dx-on-only']['deviations'] if x.startswith('Open detail O1')][0]
for c in ['fig6c-on-correlation-falls','fig7-delta-most-discriminating']: dev(c,'Open detail O1',amp)
MED=[x for x in O['fig3c-ctl-off-itpc-change']['deviations'] if x.startswith('The dataset disagrees')][0]
MSAME=[x for x in O['p3a-trend-larger-in-pd']['deviations'] if x.startswith('The dataset disagrees')][0]
for c in ['fig2c-off-habituation-years-dx','fig2c-off-correlation-frontal-midline','fig6c-on-correlation-falls']: dev(c,'The dataset disagrees',MED)
dev('fig5c-confidence-years-dx-on-only','The dataset disagrees',MSAME[:-1]+', through another condition (ON targets).')
def O3(r): return "Open detail O3. The Methods say power, the code takes twice the absolute value of the FFT coefficient. Assumed is the amplitude, because the paper's code computes it; its square "+r
dev('fig5c-confidence-years-dx-on-only','Open detail O3',O3('gives the same outcome, and with the template rule for blinks partially reproduced.'))
dev('fig6b-accuracy-increases-over-tertiles','Open detail O3',O3('gives partially reproduced.'))
dev('fig6c-on-correlation-falls','Open detail O3',O3('gives not reproduced.'))
dev('fig7-delta-most-discriminating','Open detail O3',O3('gives partially reproduced.'))
dev('fig7-midline-features','Open detail O3',O3('gives reproduced.'))
L=O['fig6c-on-correlation-falls']['deviations']
for c,a,b in [('fig6c-on-correlation-falls','It gives the same result as the main reading.','It gives reproduced.'),
 ('fig7-delta-most-discriminating','It gives the same outcome.','It gives partially reproduced.'),
 ('fig7-midline-features','It gives partially reproduced.','It gives reproduced.'),
 ('fig7-about-thirty-features',"(O8); the code's order gives the same outcome.","(O8); the code's order gives partially reproduced, and the order of time is assumed because the Methods describe it."),
 ('fig7-about-thirty-features','fails for three of the four contrasts.','fails for one of the four contrasts.'),
 ('fig7-about-thirty-features','and the same outcome for this claim and fig7-delta-most-discriminating, and partially reproduced for fig7-midline-features.','and the same outcome for the three claims on Figure 7.'),
 ('habituation-novel-only','The criterion names two readings and lets (a), Fz for both conditions, decide when they differ, which is the assumption here. Reading (b), FCz and POz, gives reproduced in the final run.','The criterion names two readings, (a) Fz for both conditions and (b) FCz and POz, and they give the same outcome.')]:
    L=O[c]['deviations']; h=[i for i,x in enumerate(L) if a in x]; assert len(h)==1,(c,a,h); L[h[0]]=L[h[0]].replace(a,b)

def flag(c,**kw):
    o=O[c]; p=o.pop('proposed',None)
    for k in ('assumed','seed_sensitive'):
        v=kw.get(k,o.pop(k,None)); o.pop(k,None)
        if v: o[k]=True
    if p: o['proposed']=p
flag('fig1-topography-frontal-midline',assumed=True)
flag('fig5c-confidence-years-dx-on-only',seed_sensitive=True)
flag('fig6b-accuracy-increases-over-tertiles',assumed=True,seed_sensitive=True)
flag('fig7-delta-most-discriminating',seed_sensitive=False)

# verifier, round 3: text as in its report
V={
'fig2c-off-habituation-years-dx':('not_reproduced',"Cell 73 prints rho = 0.39, p = 0.054, and 0.32, p = 0.132 without the outlier. Partial needs p < 0.05 over all patients. The proposal cites 0.40 and p = 0.048, which the main reading does not print. Its statement that every reading and check has p from 0.039 to 0.049 is also not borne out: the main reading, the kept cut recording (both 0.054) and ICA restart 2 (0.059) are above 0.05."),
'fig2c-off-correlation-frontal-midline':('not_reproduced',"Cell 79 prints Fz p = 0.054 and FCz p = 0.771. Partial needs one of them significant. The highest rho is at C5 (0.46), and the significant positive sites are C5 and PO7, so readings (a) and (b) fail too."),
'habituation-novel-only':('reproduced',"Cell 82 prints no significant cluster in the main reading at Fz. Controls' standards have mass 72 against a threshold of 126, p = 0.111, and p is 0.097 to 0.116 over the four further seeds. Sign flips give p = 0.126. Reading (b) shows none either, so (a) and (b) agree and the tie-break is not needed. The cited cluster (1104 to 1374 ms, mass 323, p = 0.017) is not printed."),
'fig6c-on-correlation-falls':('partially_reproduced',"Cell 134 prints Spearman 0.33, 0.34 and 0.16 under the claim's own seed. The last third is below the first without a steady fall, which is the partial case. The cited 0.45, 0.25 and 0.19 are not printed. Three of four further seeds are partial, and so are 87% of 100 further draws (cell 135)."),
'fig7-midline-features':('partially_reproduced',"Cell 148 prints midline higher in 2 of 4 contrasts under the claim's own seed, not 4. It is lower for ON, all novel trials (1.75 against 1.85%) and OFF, last third (1.67 against 1.70%). The further seeds give 4, 3, 2 and 2."),
}
rep=' '.join(open('transcripts/cavanagh-2018/verifier-3-report.md').read().split())
for k,(o,r) in V.items():
    assert r in rep,k; assert O[k]['outcome']==o
    p=O[k]['proposed']; txt=p['reason']
    txt=txt.replace('In the final run','In the run of the second revision, made on another machine,',1).replace('the final run','that run').replace('In the final run','In that run')
    p['reason']=txt+" In verification round 3 the verifier did not agree and would keep "+o.replace('_',' ')+". The copy it read does not print the numbers above. In its words, \""+r+"\" The verified outcome is kept, and a later run on the author's side printed the same numbers as the verifier's copy."
V3={
'fig2c-off-habituation-years-dx':"Outcome kept, as the verifier asks. The proposal stays in the record with the verifier's view. The conclusion, the notes and the measured values now give 0.39 (p = 0.054) and 0.32, name the readings and checks that fall on each side of 0.05, and say that the outcome can change with the machine.",
'fig2c-off-correlation-frontal-midline':"Outcome kept, as the verifier asks. The proposal stays in the record with the verifier's view. The conclusion and the notes now give the significant sites of this copy (C5 and PO7) and p = 0.054 at Fz.",
'habituation-novel-only':"Outcome kept, as the verifier asks. The proposal stays in the record with the verifier's view. The conclusion now calls the result fragile, gives the p values printed here, and says that the absence of a change is not firmly shown, because the template rule and both ICA restarts give a change in controls.",
'fig6c-on-correlation-falls':"Outcome kept, as the verifier asks. The proposal stays in the record with the verifier's view. The conclusion and the notes now give 0.33, 0.34 and 0.16, squared amplitude as not reproduced, and 12, 87 and 1% for the further draws.",
'fig7-midline-features':"Outcome kept, as the verifier asks. The proposal stays in the record with the verifier's view. The conclusion and the notes now give 2 of 4 contrasts, 3 of 4 for the VEOG at 1 to 20 Hz, and 4 of 4 for squared amplitude, the template rule and the strict matching.",
}
d['verifications'].append({'date':'2027-01-01','kind':'agent','by':d['verifications'][1]['by'],
'reviewed':"Round 3. The five changes proposed after round 2, with the executed notebook, the helper modules, the claims file, the README and the record, without a new run or a download. The verifier agreed with none of the five and would keep the verified outcome for each, because the numbers the proposals rest on are not in the executed copy it was given. That copy and the text came from different runs, and it saw the same mismatch in two places beyond the five claims. It asked to withdraw the proposals, to write the text and the record from one executed copy, and to say that the five outcomes change between runs on different machines. In reply the unchanged entry was run again and gave every number of the verifier's copy. All conclusions, the summary, the README, the notes, measured values and deviations of every claim, and two findings, were then checked against that copy and rewritten where they held numbers of the other run. The marks for assumptions and seeds were set to what this copy prints, which restores the assumption for fig1-topography-frontal-midline and both marks for fig6b-accuracy-increases-over-tertiles, adds the seed for fig5c-confidence-years-dx-on-only and removes it for fig7-delta-most-discriminating. No outcome changed. The proposals are kept in the record, as the protocol asks, and marked as not agreed. What the responses of round 2 call the final run is the run of the second revision, whose numbers the text no longer gives. Its report is transcripts/cavanagh-2018/verifier-3-report.md.",
'results':[{'claim':k,'agrees':False,'outcome':o,'reason':r,'response':V3[k]} for k,(o,r) in V.items()]})

# findings
def fsub(a,b):
    h=[f for f in d['findings'] if a in f['statement']]; assert len(h)==1,a; h[0]['statement']=h[0]['statement'].replace(a,b)
fsub("Four claims change outcome with the label (fig3c-ctl-off-itpc-change, fig5c-confidence-years-dx-on-only, fig7-about-thirty-features, fig7-delta-most-discriminating).",
 "Six claims change outcome with the label (fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, fig3c-ctl-off-itpc-change, fig6c-on-correlation-falls, fig7-about-thirty-features, fig7-delta-most-discriminating).")
fsub("give different outcomes for five claims (fig2a-pd-ctl-change-differs, fig4c-habituation-not-one-component, fig6c-on-correlation-falls, fig7-delta-most-discriminating, fig7-midline-features). In the copy read in verification round 2, made on another machine, they did so for eight, not all the same ones.",
 "give different outcomes for eight claims (fig1-topography-frontal-midline, fig2a-pd-ctl-change-differs, fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, habituation-novel-only, fig3c-ctl-off-itpc-change, fig4c-habituation-not-one-component, fig7-midline-features). Which claims they change can differ between machines.")
assert {k:v['outcome'] for k,v in O.items()}==before
s_=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True); open(A,'w').write(s_)
E
cp attempts/cavanagh-2018-01.yaml $TMPDIR/orig.yaml; cp entries/cavanagh-2018/README.md $TMPDIR/README.orig
python3 $TMPDIR/rest.py && python tools/entry.py check entries/cavanagh-2018; git diff | grep '^+' | grep -n "—\|[Rr]ather"; grep -n "final run\|second verification\|verification round 2\|that run\|another machine" attempts/cavanagh-2018-01.yaml | head -40; python3 - <<'X'
import yaml
d=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'))
for o in d['outcomes']:
    if 'proposed' in o: print(o['claim'],o['outcome'],o['proposed'],'\n')
X
date -u
```

```
0 error(s)
97:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
116:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
139:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
163:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
181:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
202:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
226:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
248:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
278:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
307:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
330:    was proposed from an earlier run on another machine; see proposed. Question for the authors: which
338:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
353:    reason: 'In the run of the second revision, made on another machine, rho is 0.40 with p = 0.048 over
355:      calls this partial. The verified outcome rests on p = 0.054 in a copy made on another machine, where
356:      the ICA of some recordings ended in another solution. Every reading and check of that run has p
377:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
395:    from an earlier run on another machine; see proposed. Question for the authors: which components were
402:    libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The
419:    reason: In the run of the second revision, made 
[... 32 more lines not kept]
```

**Agent**

Before the 47-minute run, I'll mechanically check that the numbers in each conclusion and note appear in the cell outputs, so a typo doesn't cost a second run.

**Agent calls Bash**

```bash
cat > $TMPDIR/num.py <<'E'
import json,re,yaml,sys
ex=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
out=lambda c:'\n'.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c.get('outputs',[]))
num=re.compile(r'\d+\.\d+|(?<![\w.])\d+(?![\w.]*\w)')
def have(s): 
    fl=[float(x) for x in re.findall(r'\d+\.?\d*',s)]
    return fl
def miss(t,vals):
    m=[]
    for x in re.findall(r'\d+\.\d+|\d+',re.sub(r'`[^`]*`','',t)):
        dec=len(x.split('.')[1]) if '.' in x else 0
        v=float(x)
        if not any(abs(v-a)<=0.5*10**-dec+1e-9 for a in vals): m.append(x)
    return m
bytag={}
for i,c in enumerate(nb):
    for t in c['metadata'].get('tags',[]): bytag[t]=i
    s=''.join(c['source'])
    if s.startswith('**Result:'):
        j=i-1; o=''
        while nb[j]['cell_type']=='code': o+=out(ex[j]); j-=1
        print(i,miss(s,have(o)))
d=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'))
for o in d['outcomes']:
    i=bytag[o['output']]; s=out(ex[i])+(out(ex[i+1]) if nb[i+1]['cell_type']=='code' else '')
    if 'fig6c-off' in o['claim'] or 'fig6b-acc' in o['claim']: s+=out(ex[135])
    print(o['claim'],miss(o['notes'].split('Question')[0],have(s)))
E
python3 $TMPDIR/num.py
python3 - <<'X'
import yaml,re
A='attempts/cavanagh-2018-01.yaml'; d=yaml.safe_load(open(A))
for o in d['outcomes']:
    if 'proposed' in o:
        r=o['proposed']['reason']; n=re.sub(r' Notebook, cell claim:[\w-]+( and the one after it)?\.','',r); assert n!=r; o['proposed']['reason']=n
open(A,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
X
```

```
30 []
33 ['11', '23']
36 []
39 ['60']
42 []
45 []
48 []
51 ['1.90', '1.56']
54 ['25', '75']
57 []
62 []
65 []
68 ['0.146']
71 ['400']
74 ['50', '43', '50']
77 ['10', '0.39']
80 ['60']
83 ['0.017']
87 ['2.2', '2.7']
92 []
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cp executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/today1.ipynb; python tools/entry.py all entries/cavanagh-2018 2>&1 | tail -15; date -u; python3 $TMPDIR/cmp.py $TMPDIR/v3copy.ipynb executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb | cut -c1-160; python3 $TMPDIR/show.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 151-151 | tail -4; git status --short | grep -v '^??'
```

```
Fri Jan  1 08:06:27 UTC 2027
Installed kernelspec registry-cavanagh-2018 in executed/cavanagh-2018/.venv/share/jupyter/kernels/registry-cavanagh-2018
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (2810 s)
Fri Jan  1 08:53:38 UTC 2027
cell 4 [('75 recordings read and preprocessed in 26.1 min', '75 recordings read and preprocessed in 26.6 min')]
cell 15 [("    40: EEG = pop_epoch( EEG, All_STIM, [-2 2], 'newname', 'Epochs', 'epochinfo', 'yes');", ''), ('    43: EEG.VEOG=squeeze(EEG.data(64,:,:));', "   
cell 18 [('code/Step1_PreProcess_ODDBALL.m -> [\'% Load BrainVision data\', \'if subj==810 && session==1\', "A = pop_loadbv(datalocation,[num2str(subj),\'_\',nu
cell 22 [('', 'sub-001/ses-02/eeg/sub-001_ses-02_task-Rest_events.json | mentions 450: False | delay: False'), ('sub-001/ses-02/eeg/sub-001_ses-02_task-Rest_eve
cell 26 [("trial types in one recording: {'Standard Tone': 135, 'Eyes Closed: Every 1000 ms': 60, 'Eyes Open: Every 1000 ms': 60, 'Novel Tone': 30, 'Target Tone
cell 53 [('', "variant, mean 324-376 ms (Step3), main: VEOG rule -> ('P', 'ON-CTL t = 0.22, p = 0.82, difference 0.10; OFF-CTL t = 0.29, p = 0.77, difference 0.
cell 151 [('notebook run time 46 min', 'notebook run time 47 min')]
cells differing 7

 {'reproduced': 23, 'partially_reproduced': 8, 'not_reproduced': 4} of 35
notebook run time 47 min

 M attempts/cavanagh-2018-01.yaml
 M entries/cavanagh-2018/README.md
 M entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/cavanagh-2018; python3 - <<'X'
import yaml
a=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'));import os
b=yaml.safe_load(open(os.environ['TMPDIR']+'/orig.yaml'))
for x,y in zip(a['outcomes'],b['outcomes']):
    assert x['outcome']==y['outcome'] and x['claim']==y['claim'] and x.get('proposed',{}).get('outcome')==y.get('proposed',{}).get('outcome')
    f=[(k,y.get(k),x.get(k)) for k in('assumed','seed_sensitive','measured') if x.get(k)!=y.get(k)]
    if f: print(x['claim'],f)
assert a['verifications'][:2]==b['verifications']
print([(r['claim'],r['agrees'],r['outcome']) for r in a['verifications'][2]['results']])
X
sed -n 20,75p entries/cavanagh-2018/README.md; grep -c "[Rr]ather\|—" entries/cavanagh-2018/README.md attempts/cavanagh-2018-01.yaml
```

```
0 error(s)
fig1-topography-frontal-midline [('assumed', None, True)]
fig2c-off-habituation-years-dx [('measured', [0.4, 0.33], [0.39, 0.32])]
fig5b-max-accuracy [('measured', 78.0, 84.0)]
fig5c-confidence-years-dx-on-only [('seed_sensitive', None, True)]
fig6b-accuracy-increases-over-tertiles [('assumed', None, True), ('seed_sensitive', None, True)]
fig7-about-thirty-features [('measured', 27.0, 29.5)]
fig7-delta-most-discriminating [('seed_sensitive', True, None)]
[('fig2c-off-habituation-years-dx', False, 'not_reproduced'), ('fig2c-off-correlation-frontal-midline', False, 'not_reproduced'), ('habituation-novel-only', False, 'reproduced'), ('fig6c-on-correlation-falls', False, 'partially_reproduced'), ('fig7-midline-features', False, 'partially_reproduced')]
| Controls' novel ERP gets smaller, 400 to 700 ms | Not reproduced |
| ON, the novel ERP gets larger, 700 to 900 ms | Partially reproduced |
| PD change over trials larger than controls' | Not reproduced (assumption) |
| Group difference over frontal midline after a Laplacian | Reproduced |
| OFF, change correlates with years since diagnosis | Not reproduced (assumption); proposed, not agreed: partially reproduced |
| ON, no correlation with years since diagnosis | Reproduced |
| OFF correlation specific to frontal midline | Not reproduced (assumption); proposed, not agreed: partially reproduced |
| No change over trials for standards and targets | Reproduced (assumption); proposed, not agreed: not reproduced |
| Phase consistency to novels at 2 to 4 Hz | Reproduced |
| Controls' phase consistency declines | Reproduced |
| PD phase consistency does not change | Reproduced |
[... 47 more lines not kept]
```

**Agent**

No outcomes changed in round 3. The verifier agreed with none of the five proposed changes, so the count stays at 23 reproduced, 8 partially reproduced and 4 not reproduced. `python tools/entry.py all entries/cavanagh-2018` passed with 0 errors in 47 minutes. Nothing is committed or pushed.

## Proposals that stand, not agreed

Each keeps its verified outcome and its `proposed` entry, with the verifier's view added to the reason.

| Claim | Outcome kept | Proposed |
|---|---|---|
| `fig2c-off-habituation-years-dx` | not reproduced | partially reproduced |
| `fig2c-off-correlation-frontal-midline` | not reproduced | partially reproduced |
| `habituation-novel-only` | reproduced | not reproduced |
| `fig6c-on-correlation-falls` | partially reproduced | reproduced |
| `fig7-midline-features` | partially reproduced | reproduced |

The verifier suggested withdrawing the proposals. I kept them because your instructions say to.

## What I corrected

- **The verifier was right about the mismatch.** My text and record described a different run from the executed copy. I ran the unchanged entry again, and it gave the same results as the verifier's copy. The final run did too.
- **The mismatch went well beyond the five claims.** I checked every conclusion, the summary, the README and the record against that copy, and rewrote whatever held the other run's numbers. This includes two findings and the measured values of three claims.
- **The five outcomes are now described as fragile.** The text says they can change between machines. For `habituation-novel-only`, it also says the absence of a change is not firmly shown.
- **Round 3 is recorded** under `verifications`, with the verifier's reasons in its own words and my responses.

## Please check

I also changed the assumption and seed marks on four claims, because the old marks came from the other run. "Change nothing else in the outcomes" could be read as ruling this out.

| Claim | Change of marks |
|---|---|
| `fig1-topography-frontal-midline` | assumption added |
| `fig5c-confidence-years-dx-on-only` | seed added |
| `fig6b-accuracy-increases-over-tertiles` | assumption and seed added |
| `fig7-delta-most-discriminating` | seed removed |

## End of run

37 turns, 100 minutes, $3.91 at API prices, result: success.
