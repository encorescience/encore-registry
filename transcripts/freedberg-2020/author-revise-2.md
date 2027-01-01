# freedberg-2020 · author-revise-2 · run 53073730491

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/freedberg-2020 transcripts/freedberg-2020 questions | head -80; cat transcripts/freedberg-2020/verifier-2-report.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

```
Fri Jan  1 02:29:53 UTC 2027
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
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
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/freedberg-2020-01.yaml; cat entries/freedberg-2020/README.md entries/freedberg-2020/entry.yaml; ls -la executed/freedberg-2020 questions/freedberg-2020.yaml
```

```
<persisted-output>
Output too large (81.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bcfygws7q.txt

Preview (first 2KB):
schema_version: 3
id: freedberg-2020-01
datasets:
- archive: openneuro
  id: ds001849
  version: 1.0.2
  doi: 10.18112/openneuro.ds001849.v1.0.2
  relation: primary
paper: doi:10.1371/journal.pone.0216185
date: 2026-12-31
entry: freedberg-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/freedberg-2020/tep.py entries/freedberg-2020/judge.py; wc -c executed/freedberg-2020/*; nproc
```

```
<persisted-output>
Output too large (42.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bpr11t0as.txt

Preview (first 2KB):
"""TMS-evoked EEG potentials from OpenNeuro ds001849, and the cosine similarity of Freedberg et al. (2020).

Everything is streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from. M1 to M6 and O1 to O6 are the labels of the opening comment of
claims/freedberg-2020.yaml, which cites the paper's Methods.

From the claims file (the paper's Methods)
  EPOCH, CUT, 1000 Hz, kurtosis 5, FastICA (symmetric, tanh), 1-100 Hz and 58-62 Hz filters,
  baseline -100 to -10 ms, average reference (M1); 50 trials, 1000 draws (M3); BASE and RESP (M4);
  p < 0.05, 1000 permutations, 95% (M5); response above baseline (M6).
From the software the paper names (TESA for EEGLAB, reference 12), read at commit d9d088ee0c6a of
github.com/nigelrogasch/TESA, the newest one before the dataset's files were written (9 April 2019)
  the cubic fitted to 20 ms on each side of the gap (tesa_interpdata); the rules and default
  thresholds of tesa_compselect. TESA changed its muscle rule on 11 April 2019, after the files were
  written, so the earlier rule is used.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- OUT:',t)
E
f=$(ls executed/freedberg-2020/*.ipynb|head -1); echo $f; python3 $TMPDIR/show.py $f 0 19
```

```
<persisted-output>
Output too large (59.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/b20x1m3b6.txt

Preview (first 2KB):
executed/freedberg-2020/reproduce_freedberg_2020.ipynb

##### 0 markdown 
# Reproducing Freedberg et al. (2020) from OpenNeuro ds001849

**Paper.** Freedberg M, Reeves JA, Hussain SJ, Zaghloul KA, Wassermann EM (2020). Identifying site- and
stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. *PLoS ONE* 15(1): e0216185.
[doi:10.1371/journal.pone.0216185](https://doi.org/10.1371/journal.pone.0216185). The claims file was written from the
version of record in PubMed Central (PMC6957143). The paper links no code.

**Dataset.** [OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds001849.v1.0.2. The paper names the accession number and no version. 1.0.2 is the most recent
snapshot, and its CHANGES file says that 1.0.1 and 1.0.2 only added the citation. Files are read at the addresses pinned
to the snapshot, into memory.

**What it holds.** Continuous 30-channel EEG at 5000 Hz of 20 participants in six recordings each: active and sham TMS over
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls executed/freedberg-2020/*.ipynb|head -1); python3 $TMPDIR/show.py $f 19 48
```

**Agent calls Bash**

```bash
f=$(ls executed/freedberg-2020/*.ipynb|head -1); python3 $TMPDIR/show.py $f 48 90
```

```
<persisted-output>
Output too large (45.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bup04zlk9.txt

Preview (first 2KB):
##### 19 markdown 
## Amplitude of the active responses

`fig1-active-amplitude`

> Active TMS evokes group-level potentials at all three sites, with maximum peak-to-peak amplitudes across the scalp of 13.9 uV (M1), 12.9 uV (PPC) and 23.0 uV (DLPFC).

##### 20 code ['claim:fig1-active-amplitude']
GROUP = {(ch, r): {c: np.nanmean([p["evoked"][c, ch, r] for p in people], 0) for c in tep.CONDS}
         for ch in tep.CHANNELS for r in tep.READINGS}
amp = {(ch, r, m): v for (ch, r), g in GROUP.items() for m, v in J.amplitudes(g).items()}
print("Peak-to-peak (uV) of the group average, 15 to 500 ms. (a) across channels at one time, (b) within one channel")
print("Paper: active 13.9, 12.9, 23.0 (tolerance 10%)")
for k, v in amp.items():
    print(f"  O4 {k[0]:9s} O5 {k[1]:6s} ({k[2]})  M1 {v[0]:.1f}  PPC {v[1]:.1f}  DLPFC {v[2]:.1f}   {J.active_amplitude(v)}"
          + ("   (outside the claims file)" if k[1] == "pulse" else ""))
[... 18 more lines not kept]
```

```
<persisted-output>
Output too large (52.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bxlt8ajpy.txt

Preview (first 2KB):
##### 48 markdown 
**Result: partially reproduced.** No time point before 80 ms is significant in all six comparisons in any combination of the test as
written. The overlap is smaller than the paper's in the main combination: at most two comparisons at a time, against four, with a mean of
0.77 over all time points and 1.31 over those with any, against two. Three combinations give both the mean of two and the maximum of four, and
so does the main one under one of the other four seeds, so the outcome depends on the seed. With the summed statistic the main one gives a mean
of 2.08 where any is significant, and a maximum of five.

##### 49 markdown 
## First onset by type of comparison

`fig6-first-onset-by-comparison-type`

> The onset of the first significant epoch differs between active-to-active and active-to-sham comparisons, about 30 ms for one type and about 89 ms for the other. The text gives 30 ms to active-to-active; Figure 6 shows it for active-to-sham.

##### 50 code ['claim:fig6-first-onset-by-comparison-type']
show(lambda k, c, s: J.onsets(k), "any")
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bpr11t0as.txt"
}
```

```
1	"""TMS-evoked EEG potentials from OpenNeuro ds001849, and the cosine similarity of Freedberg et al. (2020).
2	
3	Everything is streamed from the pinned snapshot into memory; nothing is written to disk.
4	
5	Where the parameters come from. M1 to M6 and O1 to O6 are the labels of the opening comment of
6	claims/freedberg-2020.yaml, which cites the paper's Methods.
7	
8	From the claims file (the paper's Methods)
9	  EPOCH, CUT, 1000 Hz, kurtosis 5, FastICA (symmetric, tanh), 1-100 Hz and 58-62 Hz filters,
10	  baseline -100 to -10 ms, average reference (M1); 50 trials, 1000 draws (M3); BASE and RESP (M4);
11	  p < 0.05, 1000 permutations, 95% (M5); response above baseline (M6).
12	From the software the paper names (TESA for EEGLAB, reference 12), read at commit d9d088ee0c6a of
13	github.com/nigelrogasch/TESA, the newest one before the dataset's files were written (9 April 2019)
14	  the cubic fitted to 20 ms on each side of the gap (tesa_interpdata); the rules and default
15	  thresholds of tesa_compselect. TESA changed its muscle rule on 11 April 2019, after the files were
16	  written, so the earlier rule is used.
17	From EEGLAB (pop_rejchan, the function that removes channels by kurtosis)
18	  the kurtosis of a channel is expressed as a z score over channels, with the 10% most extreme
19	  values at each end left out of the mean and standard deviation. This is an ASSUMPTION: the paper
20	  says only "a full-epoch kurtosis measurement of 5". The notebook shows the count under both.
[... 961 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/b20x1m3b6.txt"
}
```

```
1	executed/freedberg-2020/reproduce_freedberg_2020.ipynb
2	
3	##### 0 markdown 
4	# Reproducing Freedberg et al. (2020) from OpenNeuro ds001849
5	
6	**Paper.** Freedberg M, Reeves JA, Hussain SJ, Zaghloul KA, Wassermann EM (2020). Identifying site- and
7	stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. *PLoS ONE* 15(1): e0216185.
8	[doi:10.1371/journal.pone.0216185](https://doi.org/10.1371/journal.pone.0216185). The claims file was written from the
9	version of record in PubMed Central (PMC6957143). The paper links no code.
10	
11	**Dataset.** [OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2,
12	doi:10.18112/openneuro.ds001849.v1.0.2. The paper names the accession number and no version. 1.0.2 is the most recent
13	snapshot, and its CHANGES file says that 1.0.1 and 1.0.2 only added the citation. Files are read at the addresses pinned
14	to the snapshot, into memory.
15	
16	**What it holds.** Continuous 30-channel EEG at 5000 Hz of 20 participants in six recordings each: active and sham TMS over
17	left M1, left posterior parietal cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC). This is all the paper's EEG,
18	so all 16 claims are tested and none is blocked.
19	
20	**Method.** The labels M1 to M6 (methods) and O1 to O6 (details the paper leaves open, with the readings it allows) are those
[... 791 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bup04zlk9.txt"
}
```

```
1	
2	##### 19 markdown 
3	## Amplitude of the active responses
4	
5	`fig1-active-amplitude`
6	
7	> Active TMS evokes group-level potentials at all three sites, with maximum peak-to-peak amplitudes across the scalp of 13.9 uV (M1), 12.9 uV (PPC) and 23.0 uV (DLPFC).
8	
9	##### 20 code ['claim:fig1-active-amplitude']
10	GROUP = {(ch, r): {c: np.nanmean([p["evoked"][c, ch, r] for p in people], 0) for c in tep.CONDS}
11	         for ch in tep.CHANNELS for r in tep.READINGS}
12	amp = {(ch, r, m): v for (ch, r), g in GROUP.items() for m, v in J.amplitudes(g).items()}
13	print("Peak-to-peak (uV) of the group average, 15 to 500 ms. (a) across channels at one time, (b) within one channel")
14	print("Paper: active 13.9, 12.9, 23.0 (tolerance 10%)")
15	for k, v in amp.items():
16	    print(f"  O4 {k[0]:9s} O5 {k[1]:6s} ({k[2]})  M1 {v[0]:.1f}  PPC {v[1]:.1f}  DLPFC {v[2]:.1f}   {J.active_amplitude(v)}"
17	          + ("   (outside the claims file)" if k[1] == "pulse" else ""))
18	w = (tep.EVT >= 15) & (tep.EVT <= 500)
19	G = GROUP["interp", "rules"]
20	print("Latency of the largest scalp range (main, a):", {c: int(tep.EVT[w][np.ptp(G[c][:, w], 0).argmax()]) for c in tep.CONDS}, "ms")
[... 578 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bxlt8ajpy.txt"
}
```

```
1	
2	##### 48 markdown 
3	**Result: partially reproduced.** No time point before 80 ms is significant in all six comparisons in any combination of the test as
4	written. The overlap is smaller than the paper's in the main combination: at most two comparisons at a time, against four, with a mean of
5	0.77 over all time points and 1.31 over those with any, against two. Three combinations give both the mean of two and the maximum of four, and
6	so does the main one under one of the other four seeds, so the outcome depends on the seed. With the summed statistic the main one gives a mean
7	of 2.08 where any is significant, and a maximum of five.
8	
9	##### 49 markdown 
10	## First onset by type of comparison
11	
12	`fig6-first-onset-by-comparison-type`
13	
14	> The onset of the first significant epoch differs between active-to-active and active-to-sham comparisons, about 30 ms for one type and about 89 ms for the other. The text gives 30 ms to active-to-active; Figure 6 shows it for active-to-sham.
15	
16	##### 50 code ['claim:fig6-first-onset-by-comparison-type']
17	show(lambda k, c, s: J.onsets(k), "any")
18	--- OUT: M5 AS WRITTEN, sum of p
19	  main combination: not_reproduced {'first': [69, 60, 181, 110, 38, 178], 'active_active': 103.33, 'active_sham': 108.67, 'reading': ''}
20	  64 combinations: {'not_reproduced': 49, 'partially_reproduced': 15}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 21, 'partially_reproduced': 11}
[... 671 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/632f2003-a814-436b-9026-6d3fadcdfeea/tool-results/bcfygws7q.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: freedberg-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds001849
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds001849.v1.0.2
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0216185
10	date: 2026-12-31
11	entry: freedberg-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1029 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; lscpu | egrep "Model name|Flags" | tr ' ' '\n' | egrep -i "avx|xeon|epyc|amd|intel|[0-9]{4}" | tr '\n' ' '; free -g|head -2; cat executed/freedberg-2020/.clean-run.json executed/freedberg-2020/result.json; cat questions/freedberg-2020.yaml; ls executed/freedberg-2020/.venv/bin | head -30; git log --oneline | head; ls transcripts/freedberg-2020; grep -n "OPENBLAS\|NPY_\|CORETYPE" -r docs tools entries/*/*.py | head -20
executed/freedberg-2020/.venv/bin/python -c "
import numpy,scipy;numpy.show_config();numpy.show_runtime()"
```

```
Fri Jan  1 02:30:26 UTC 2027
AMD EPYC 7763 avx avx2                total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
{
 "entry": "freedberg-2020",
 "hash": "670ee4a50ab968b0dd39604b0ab007e4d2a68a78671fab895a85e27fd51575c5",
 "finished": 1798756632,
 "results": [
  {
   "notebook": "reproduce_freedberg_2020.ipynb",
   "ok": true,
   "seconds": 1487,
   "sha256": "7b77d13affb498752dfc7184b1a27457e889abf2717fd8a21bbd25e18bd0aea2"
  }
 ]
}
{
 "entry": "freedberg-2020",
 "python": "3.13",
 "results": [
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
python3 tools/entry.py --help; sed -n 1,60p tools/entry.py; grep -n "verifications" -A60 schemas/*attempt* | head -150; grep -n "330\|AVX\|EPYC\|Xeon\|9 to 17\|processor" transcripts/freedberg-2020/author-revise-1*.md | head -40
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
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 30,60p entries/bai-2025/sleepms.py; mkdir -p $TMPDIR/t; cat > $TMPDIR/t/one.py <<'E'
import sys,os,time,pickle,resource
sys.path.insert(0,"entries/freedberg-2020")
import tep,zlib,hashlib,numpy as np
if __name__=="__main__":
    sub,cfg,out=int(sys.argv[1]),sys.argv[2],sys.argv[3]
    t=time.time()
    f=tep.list_files()
    W=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");B=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
    r=tep.participant(f,sub,[(W,B)])
    pickle.dump(r,open(out,"wb"))
    c=r["curves"][0]
    print(sub,cfg,"zeros",r["zeros"],hashlib.md5(b"".join(c[v].tobytes() for v in c)).hexdigest(),round(time.time()-t),"s",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,"MB",flush=True)
E
P=executed/freedberg-2020/.venv/bin/python
(OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" $P -W ignore $TMPDIR/t/one.py 2 haswell $TMPDIR/t/2h.pkl &
$P -W ignore $TMPDIR/t/one.py 2 default $TMPDIR/t/2d.pkl &
OPENBLAS_CORETYPE=Sandybridge NPY_DISABLE_CPU_FEATURES="X86_V3" $P -W ignore $TMPDIR/t/one.py 2 sandy $TMPDIR/t/2s.pkl & wait)
$P - <<'E'
import pickle,os,numpy as np
d=os.environ["TMPDIR"]+"/t/2"
r={k:pickle.load(open(d+k+".pkl","rb")) for k in "hds"}
for k in "ds":
    for v in list(r["h"]["curves"][0])[:4]:
        x=r["h"]["curves"][0][v]-r[k]["curves"][0][v]
        print(k,v,np.abs(x).max(),np.abs(x).mean())
E
date -u
```

```
Fri Jan  1 02:30:46 UTC 2027
  Hamming, half overlapping) is given nowhere and is a standard choice.
- The electrode order of each recording: see `orders`.
"""

from __future__ import annotations

import io
import itertools
import json
import os
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor
from functools import partial

os.environ.setdefault("OPENBLAS_CORETYPE", "Haswell")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("NPY_DISABLE_CPU_FEATURES", "X86_V4 AVX512_ICL AVX512_SPR")
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit1.py <<'E'
import nbformat,re
R="entries/freedberg-2020/"
s=open(R+"tep.py").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")     # one thread per worker process
''','''os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")     # one thread per worker process
# The same arithmetic on every processor. OpenBLAS and NumPy otherwise choose their routines by processor, single
# precision rounds differently in each, and counts of combinations near a threshold then change between machines.
os.environ["OPENBLAS_CORETYPE"] = "Haswell"
os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"
''')
rep('''many there are (a few in a billion); the''','''many there are; the''')
rep("def clean(X, raw=False):","def clean(X, raw=False, pulse=True):")
rep('''    other reading of "a full-epoch kurtosis measurement of 5", and a variant that decides nothing.
''','''    other reading of "a full-epoch kurtosis measurement of 5", and a variant that decides nothing.
    pulse: whether to run the 'pulse' way too.
''')
rep('''for way in ("rules",) if raw else ("rules", "pulse"):''','''for way in ("rules", "pulse") if pulse and not raw else ("rules",):''')
rep('''    rcomps, rgood, rreject = {}, {}, {}
''','''    rcomps, rgood, rreject = {}, {}, {}
    scomps, sgood, sreject = {}, {}, {}
''')
rep('''        del X
        d = comps[c]["rules"]
''','''        # the same data in units of a third of a microvolt: nothing changes but the rounding
        sgood[c], scomps[c], slog = clean(X * np.float32(SCALE), pulse=False)
        sreject[c, "rules"] = np.array([l != "" for l in scomps[c]["rules"]["labels"]])
        sreject[c, "eye"], lost, _ = by_eye(sub, c, scomps[c]["rules"], sgood[c])
        logs[c]["scaled"] = dict(bad=slog["bad"], labels=scomps[c]["rules"]["labels"], eye_lost=lost)
        del X
        d = comps[c]["rules"]
''')
rep('''    return dict(sub=sub, zeros=count, curves=curves, raw=raw,''','''    scaled = similarity(scomps, sgood, sreject, sub, *seeds[0], IN_FILE, pos, None)
    return dict(sub=sub, zeros=count, curves=curves, raw=raw, scaled=scaled,''')
rep('''RAW = [v for v''','''SCALE = 3                                   # for the check of the rounding, see participant
RAW = [v for v''')
open(R+"tep.py","w").write(s)

p=R+"reproduce_freedberg_2020.ipynb"
nb=nbformat.read(p,4)
c=nb.cells
def cr(i,a,b):
    assert c[i].source.count(a)==1,(i,a); c[i].source=c[i].source.replace(a,b)
# tep sets the arithmetic, so it is imported before numpy
cr(1,"import time\nimport zlib\n\nimport fsspec","import os\nimport time\nimport zlib\n\nimport tep                                  # first: it fixes the arithmetic NumPy uses\nimport fsspec")
cr(1,"import judge as J\nimport tep\n","import judge as J\n")
cr(1,'''    files = tep.list_files()
''','''    files = tep.list_files()
    print("Arithmetic: OpenBLAS kernel", os.environ["OPENBLAS_CORETYPE"], "; NumPy features off:", os.environ["NPY_DISABLE_CPU_FEATURES"])
''')
cr(7,'[(5, "ppcsham", "TP10"), (5, "ppcactive", "TP10"), (18, "dlpfcsham", "FP1")]','''[(5, "ppcsham", "TP10"), (5, "ppcactive", "TP10"), (10, "ppcactive", "TP10"),
                      (18, "dlpfcsham", "FP1"), (18, "dlpfcsham", "P3"), (19, "ppcactive", "FC1")]''')
md=nbformat.v4.new_markdown_cell('''## How far rounding moves the results

TEXT''')
code=nbformat.v4.new_code_cell('''SC = {v: np.stack([p["scaled"][v] for p in people]) for v in people[0]["scaled"]}
RES_SC = J.all_tests(SC, J.COMBOS + J.PLAIN, SEED_W, SEED_B)
logs = [p["logs"][c] for p in people for c in tep.CONDS]
print(f"Data multiplied by {tep.SCALE} before the cleaning; first seed. Recordings where it changes the channels removed:",
      sum(g["scaled"]["bad"] != g["bad"] for g in logs), "; the rules' labels in round 2:",
      sum(g["scaled"]["labels"] != g["round2 rules"]["labels"] for g in logs), "; entries of the review not found:", sum(len(g["scaled"]["eye_lost"]) for g in logs))
dif = np.concatenate([(SC[v] - CU[0][v]).ravel() for v in tep.IN_FILE])
grp = max(float(np.abs(SC[v].mean(0) - CU[0][v].mean(0)).max()) for v in tep.IN_FILE)
print(f"Single participants' similarity: changed by more than 0.001 at {np.mean(np.abs(dif) > 1e-3) * 100:.3f}% of points, at most {np.abs(dif).max():.3f}; group means: at most {grp:.4f}")
ANY = {**decide_any, "fig6-rise-onsets": None}
for z in J.SIZES:
    print("\\nM5 AS WRITTEN, sum of p" if z == "by_p" else "\\nVARIANT, sum of the statistic (does not decide)")
    A, B = ({c: J.kept(r[c], z) for c in J.COMBOS + J.PLAIN} for r in (RES[0], RES_SC))
    for n, f in {**ANY, **on_main}.items():
        if f is None:
            a, b = ([J.rises(K_[c], X_[c[2:]][:, :, 1000:].mean(0))[0] for c in J.COMBOS] for K_, X_ in ((A, CU[0]), (B, SC)))
        else:
            a, b = ([f(K_[c])[0] for c in J.COMBOS] for K_ in (A, B))
        moved = sum(x != y for x, y in zip(a, b))
        if n in ANY:
            print(f"   {n:38s} best of 64: {best(a)} ({a.count(best(a))}), rescaled {best(b)} ({b.count(best(b))}); combinations whose outcome changes: {moved}")
        else:
            print(f"   {n:38s} main: {a[0]}, rescaled {b[0]}; combinations whose outcome changes: {moved}")
    g = [J.grade(s == 4, s in (2, 3)) for s in (sum(f(K_[J.MAIN])[0] == f(K_[J.PLAIN[0]])[0] for f in FOUR.values()) for K_ in (A, B))]
    print(f"   {'hjorth-does-not-change-results':38s} nearest four: {g[0]}, rescaled {g[1]}")
m = SC[tep.MAIN][:, :3, 1000:].mean(0)
print("\\nfig5-repeatability-peaks-early, main, rescaled:", *J.peak(m))
print("fig5-repeatability-drop, main, rescaled (paper's ends):", {r: (x[1], rnd(x[2]), x[0]) for r, x in J.drop(m, [381, 318, 339]).items()})
print(f"\\nnotebook time {(time.time() - started) / 60:.0f} min")''')
code.metadata["tags"]=["rounding"]
md.id="rounding-intro"; code.id="rounding-code"
res=nbformat.v4.new_markdown_cell("**Result: TEXT**"); res.id="rounding-result"
cr(71,'''\nprint(f"\\nnotebook time {(time.time() - started) / 60:.0f} min")''','')
c[73:73]=[md,code,res]
nbformat.write(nb,p)
E
cp -r entries/freedberg-2020 $TMPDIR/t/orig; cp executed/freedberg-2020/reproduce_freedberg_2020.ipynb $TMPDIR/t/exec_r2.ipynb
V=executed/freedberg-2020/.venv/bin/python
python3 -c "import nbformat" && python3 $TMPDIR/t/edit1.py && git diff --stat; git status --short
(for s in 2 7; do $V -W ignore $TMPDIR/t/one.py $s new $TMPDIR/t/${s}n.pkl & done; wait)
$V - <<'E'
import pickle,os,numpy as np
d=os.environ["TMPDIR"]+"/t/"
for s in "27":
    r=pickle.load(open(d+s+"n.pkl","rb"))
    for v in r["scaled"]:
        x=r["scaled"][v]-r["curves"][0][v]; print(s,v,np.abs(x).max(),np.abs(x).mean())
    for c in r["logs"]: g=r["logs"][c]; print(c,g["scaled"]["bad"]==g["bad"],g["scaled"]["labels"]==g["round2 rules"]["labels"],g["scaled"]["eye_lost"])
E
date -u
```

```
.../freedberg-2020/reproduce_freedberg_2020.ipynb  | 70 ++++++++++++++++++++--
 entries/freedberg-2020/tep.py                      | 21 +++++--
 2 files changed, 83 insertions(+), 8 deletions(-)
 M entries/freedberg-2020/reproduce_freedberg_2020.ipynb
 M entries/freedberg-2020/tep.py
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
2 new zeros [15, 9536220000] 06fbfb313fcfe714561bb275489ce8a0 191 s 1305 MB
7 new zeros [21, 9589860000] b1b29cb609e39da90e39e33445951ff6 198 s 1321 MB
2 ('hjorth4', 'interp', 'rules') 0.06666666 6.520744e-05
2 ('laplacian', 'interp', 'rules') 0.065866664 5.7837075e-05
[... 29 more lines not kept]
```

**Agent**

Pinning leaves these curves byte-identical, so it only removes the machine dependence. I'll smoke-test the new cells on two participants before the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/t/smoke.py <<'E'
import sys,os,pickle,json
sys.path.insert(0,"entries/freedberg-2020")
import tep,judge as J,numpy as np,pandas as pd,zlib,time,fsspec
import matplotlib; matplotlib.use("Agg")
if __name__=="__main__":
    d=os.environ["TMPDIR"]+"/t/"
    nb=json.load(open("entries/freedberg-2020/reproduce_freedberg_2020.ipynb"))["cells"]
    src=lambda i:"".join(nb[i]["source"])
    files=tep.list_files(); started=time.time()
    a=[pickle.load(open(d+s+"n.pkl","rb")) for s in "27"]
    rng=np.random.default_rng(0); people=[]
    for i in range(20):
        p=dict(a[i%2])
        n={v:rng.normal(0,.05,x.shape).astype("f4") for v,x in p["curves"][0].items()}
        p["curves"]=[{v:x+n[v] for v,x in p["curves"][0].items()}]
        p["raw"]={v:x+n[v] for v,x in p["raw"].items()}; p["scaled"]={v:x+n[v] for v,x in p["scaled"].items()}
        people.append(p)
    SEED_W,SEED_B=1,2; STEPS=[0]; SITES=["M1","PPC","DLPFC"]; NAMES=SITES+tep.BNAMES
    exec(src(7))
    exec(src(16).replace("range(5)","range(1)")); exec(src(18))
    from pandas import Series
    exec("def decay(k, c, s):"+src(53).split("def decay(k, c, s):")[1].split("show(")[0])
    exec("FOUR = "+src(62).split("FOUR = ")[1].split("LAP =")[0])
    best=lambda o: max(o,key=J.RANK.get)
    exec(src(71)); exec(src(74))
E
V=executed/freedberg-2020/.venv/bin/python
time $V -W ignore $TMPDIR/t/smoke.py 2>&1 | grep -v "sum of p .*sum of" | tail -60; date -u; ls -la scripts .idea .vscode | head; uv --version; python3 tools/entry.py check entries/freedberg-2020 | tail
```

```
M5 AS WRITTEN, sum of p
   fig5-repeatability-duration            best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-common-epochs                     best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-first-onset-by-comparison-type    best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-similarity-decay                  best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-m1-ppc-early-similarity           best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-m1-dlpfc-dissimilar-until-112     best of 32: raw partially_reproduced (5), z score reproduced (1)
   fig6-rise-onsets                       best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-early-similarity-by-comparison    main: raw not_reproduced {'ms': [0, 0, 0, 0, 0, 0]} | z score not_reproduced {'ms': [0, 0, 0, 0, 0, 0]}
   fig6-no-common-early-epoch             main: raw partially_reproduced {'mean_all': 0.0, 'mean_active': nan, 'maximum': 0} | z score partially_reproduced {'mean_all': 0.0, 'mean_active': nan, 'maximum': 0}
   early-components-site-specific         main: raw not_reproduced {'common_early': 0, 'common_late': 0} | z score not_reproduced {'common_early': 0, 'common_late': 0}

VARIANT, sum of the statistic
   fig5-repeatability-duration            best of 32: raw partially_reproduced (15), z score partially_reproduced (12)
   fig6-common-epochs                     best of 32: raw partially_reproduced (32), z score partially_reproduced (32)
   fig6-first-onset-by-comparison-type    best of 32: raw partially_reproduced (21), z score partially_reproduced (4)
   fig6-similarity-decay                  best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6-m1-ppc-early-similarity           best of 32: raw reproduced (1), z score reproduced (1)
   fig6-m1-dlpfc-dissimilar-until-112     best of 32: raw not_reproduced (32), z score not_reproduced (32)
   fig6
[... 50 more lines not kept]
```

**Agent**

The new cells work. Next is the full run. It already uses all four CPUs, so there's nothing to split; the last one took 25 minutes and this adds a few.

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py all entries/freedberg-2020 2>&1 | tail -15; date -u; python3 $TMPDIR/show.py executed/freedberg-2020/reproduce_freedberg_2020.ipynb 0 90 > $TMPDIR/t/new.txt; python3 $TMPDIR/show.py $TMPDIR/t/exec_r2.ipynb 0 90 > $TMPDIR/t/old.txt; diff $TMPDIR/t/old.txt $TMPDIR/t/new.txt | cut -c1-420
```

```
Fri Jan  1 02:42:14 UTC 2027
Installed kernelspec registry-freedberg-2020 in executed/freedberg-2020/.venv/share/jupyter/kernels/registry-freedberg-2020
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (2338 s)
Fri Jan  1 03:21:32 UTC 2027
40a41
> import os
43a45
> import tep                                  # first: it fixes the arithmetic NumPy uses
50d51
< import tep
63a65
>     print("Arithmetic: OpenBLAS kernel", os.environ["OPENBLAS_CORETYPE"], "; NumPy features off:", os.environ["NPY_DISABLE_CPU_FEATURES"])
71c73,74
< --- OUT: OpenNeuro ds001849, snapshot 1.0.2: 366 files, 47.8 GB
---
> --- OUT: Arithmetic: OpenBLAS kernel Haswell ; NumPy features off: X86_V4 AVX512_ICL AVX512_SPR
> OpenNeuro ds001849, snapshot 1.0.2: 366 files, 47.8 GB
73c76
< --- OUT: 20 participants read, cleaned and compared in 19.5 min
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "0\.03\b\|0\.01 uV\|under 0.03" transcripts/freedberg-2020/author-revise-1.md | cut -c1-260 | head -12; python3 - <<'E'
import json,glob
s=json.load(open(glob.glob("schemas/*attempt*")[0]))
it=s["properties"]["verifications"]["items"]
print(json.dumps({k:v for k,v in it["properties"].items() if k!="results"},indent=0)[:2500])
import yaml
p="attempts/freedberg-2020-01.yaml";t=open(p).read();d=yaml.safe_load(t)
for w in (105,108,110,112,115,120):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
E
grep -n "safe_dump\|yaml.dump" transcripts/freedberg-2020/author-revise-1.md | head
```

```
Fri Jan  1 03:21:59 UTC 2027
1296:# noise (maps under 0.03 uV) and are gone. One real component (sub-20 M1 sham, +13) has no single
2301:  noise described in the header, about 0.01 uV in size, whose rejection had no effect. They are gone. One other entry (sub-20 M1 sham) has no
2314:res(E_(26),'''**Result: reproduced.** The mean correlation of the maps over pairs of conditions is 0.11, 0.03 and 0.05 at 20, 40 and 60 ms,
2564:put("fig4-topographies-converge","Mean correlation of the maps over the 15 pairs of conditions is 0.11, 0.03 and 0.05 at 20, 40 and 60 ms, 0.88 at 80 ms, 0.93, 0.92 and 0.93 at 100, 150 and 200 ms, and 0.70 at 300 ms. The cosine of signs gives the same or
2600:("fig4-topographies-converge","reproduced","Mean map correlation is 0.06, 0.00 and 0.04 at 20, 40 and 60 ms, 0.87 at 80 ms, and 0.92 to 0.93 at 100 to 200 ms. All readings agree (cell 18). The measure is the claims file's assumption.","No change of outcom
2604:("fig6-common-epochs","partially_reproduced","Very weak. The main combination has no common epoch. One of 64 has one, at 97 to 138 ms, overlapping 126 to 152 (cell 26). (Problem 1) 44 of the 185 entries of the review by eye (24%) were \"not found again\",
{
"date": {
"type": "string",
"format": "date"
},
"kind": {
"enum": [
"agent",
"person",
"paper_author"
]
},
"by": {
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit2.py <<'E'
import nbformat,yaml
R="entries/freedberg-2020/"
p=R+"reproduce_freedberg_2020.ipynb"
nb=nbformat.read(p,4); c=nb.cells
def cr(i,a,b):
    assert c[i].source.count(a)==1,(i,c[i].source.count(a),a); c[i].source=c[i].source.replace(a,b)
cr(0,'''

| Claim | Status |''','''

**Revised after verification round 2.** OpenBLAS and NumPy choose their routines by processor, and single precision rounds differently in
each. The copy the verifier read had other rounding than the run its text was written from, so some counts of combinations did not
match. The arithmetic is now fixed in `tep.py`, and the numbers of this run are those of the text. A section near the end shows how far rounding
alone moves the results. No outcome changed. Statements about the summed p-values that went further than the output were toned down.

| Claim | Status |''')
cr(4,"cannot matter at this number.","can hardly matter at this number.\n  The count itself depends on the rounding.")
cr(14,"noise described in the header, about 0.01 uV in size, whose rejection had no effect. They are gone.","noise described in the header, with maps under 0.03 uV. They are gone.")
cr(14,"The matching was done while preparing and is not run here.","The order of the\n  work, the matching and the size of the noise components come from the preparation (`transcripts/freedberg-2020/author-revise-1.md`\n  for the last two). They are not run here, so the outputs of this notebook cannot confirm them. No outcome needs the review.")
c[17].source='''The two sizes can disagree where the effect is strong. A p-value near 0 adds almost nothing to a sum of p-values, so a long and strong
cluster can fall below the threshold. In the main combination M1 repeatability from 15 to 277 ms has a sum of 0.110 where 0.34 is needed, and DLPFC
from 15 to 399 ms just misses, with 0.360 against 0.38. PPC from 15 to 288 ms is kept (0.521 against 0.25). So the test as written can
mark an effect like those of the paper's Figure 5, but does not do so reliably. The section on the duration of repeatability shows
that M1 is lost under all five seeds and DLPFC under the first only. Each section below gives both sizes.'''
cr(32,"Why the sum of p drops the strongest clusters: the first","The sum of p of the strongest clusters: the first")
cr(33,'''the threshold for M1 (0.110 against 0.34) and DLPFC (0.360 against 0.38). With
the summed''','''the threshold for M1 (0.110 against 0.34) and, narrowly, DLPFC (0.360 against 0.38). PPC is kept from 15 ms. The loss of M1 holds under
all five seeds, and that of DLPFC only under the first. With the summed''')
cr(36,"The steepest fall, reading (b), is later in the main combination (155 ms).","The steepest fall, reading (b), is at 151 to 156 ms and\nonly partially reproduced in the four combinations without the review by eye, the main one included, and at 143 ms and in tolerance in\nthe four with it. The criterion accepts either reading.")
cr(48,"so does the main one under one of the other four seeds, so the outcome depends on the seed.","so does the main one under the second of the five seeds (means 1.53 and 2.35, maximum 4), so the outcome depends on the seed. The\nmargin is small. In the copy read in verification round 2, which had other rounding, that seed gave a maximum of 3 and partially reproduced.")
cr(66,'''This reflects the summed p-values, which drop the strongest clusters, and
not an absent effect.''','''This reflects the summed p-values and
not an absent effect. They drop the strongest cluster, near 90 to 165 ms, of M1-DLPFC, PPC-DLPFC and DLPFC active against sham.''')
c[73].source='''## How far rounding moves the results

Much of the cleaning and averaging is in single precision, and the similarity keeps only the sign of each difference, so a
difference near 0 can change sign with the last digit. The arithmetic is fixed in `tep.py`, so that a re-run on another processor gives the
same numbers. To see how much rests on the rounding, the first seed is run again on the same data multiplied by 3. Every step is
unchanged by such a factor, except for its rounding. It decides nothing.'''
c[75].source='''**Result: no outcome changes with the rounding, and the thinly supported ones move.** Rescaling changes the rules' label of a component
in 3 of 120 recordings, and single participants' similarity by more than 0.001 at 2.6% of points. With the test as written all eleven outcomes compared stay
the same, but up to 5 of the 64 combinations change theirs. fig6-common-epochs has 3 combinations in place of 2, fig6-m1-dlpfc-dissimilar-until-112 has 1
in place of 2, and fig6-similarity-decay has 1 in both, though two combinations change outcome, so it is not the same one. fig6-rise-onsets has 4 in
both, with two changed. An outcome that rests on 1 to 4 combinations is therefore exposed to the last digit of the arithmetic as well as
to the seed. The latencies of the peak and the drop do not move. With the summed statistic the outcomes stay the same too, and the
largest change is in fig6-rise-onsets (14 in place of 20). The amplitudes and maps were not run again.'''
i=76
cr(i,"fig6-similarity-decay and fig6-m1-dlpfc-dissimilar-until-112. Which combinations pass changes with the seed.","fig6-similarity-decay and fig6-m1-dlpfc-dissimilar-until-112. Which combinations pass changes with the seed, and for a few with the rounding\nof the arithmetic. No outcome changed when the rounding did.")
cr(i,'''**What decides most outcomes.** The Methods size a cluster by the sum of its p-values. Applied as written, this discards the
strongest effects, repeatability just after the pulse included, which the paper's Figure 5 marks as significant. The authors
may have summed the statistic.''','''**How a cluster is sized.** The Methods size a cluster by the sum of its p-values. Applied as written, this can discard a strong
effect. In the main combination it drops M1 repeatability just after the pulse, which the paper's Figure 5 marks as significant, and DLPFC narrowly,
and keeps PPC. Summing the statistic would change 3 of the 16 outcomes (fig5-repeatability-duration, fig6-rise-onsets and
early-components-site-specific). For others it changes how many combinations give the outcome. The authors
may have summed the statistic.''')
nbformat.write(nb,p)

def fsub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(f,"w").write(s)
fsub(R+"README.md",[("137 ms; every reading","137 ms; largest fall in every combination, steepest fall in 4 of 8"),
('''Most outcomes turn on one detail. The Methods size a cluster by the sum of its p-values, and as
written that discards the strongest effects, whose p-values sum to almost nothing. The notebook also
shows every result with the usual sum of the test statistic, which is much closer to the paper's
figures. The authors would have to say which one they used.''','''Three outcomes turn on how a cluster is sized. The Methods use the sum of its p-values, which can
discard a strong effect, as its p-values sum to little. The notebook also shows every result of the cluster test with the
usual sum of the test statistic. With it the duration of repeatability would be partially reproduced, and the
rises and the conclusion on components before 80 ms reproduced. For other claims it changes how many combinations give the outcome.
The authors would have to say which one they used.'''),
('''Checks made on the data:''','''Counts of combinations also depend a little on rounding. The entry fixes the arithmetic, so that every
processor gives the same numbers, and the notebook shows one run with other rounding. No outcome changes, but some of
those that rest on 1 to 4 combinations then rest on others.

Checks made on the data:''')])
E
cat > $TMPDIR/t/rec.py <<'E'
import yaml
F="attempts/freedberg-2020-01.yaml"; d=yaml.safe_load(open(F)); O={o["claim"]:o for o in d["outcomes"]}
def n(k,a,b):
    assert O[k]["notes"].count(a)==1,(k,a); O[k]["notes"]=O[k]["notes"].replace(a,b)
Q=" The question for the authors"
def add(k,s):
    t=O[k]["notes"]; O[k]["notes"]=t.replace(Q," "+s+Q,1) if Q in t else t+" "+s
def after(o,k,key,val):
    x=dict(o); o.clear()
    for a,b in x.items():
        o[a]=b
        if a==k: o[key]=val
after(O["fig5-repeatability-peaks-early"],"output","assumed",True)
after(O["fig5-repeatability-duration"],"output","assumed",True)
n("fig5-repeatability-duration","is under the threshold (0.34 and 0.38).","is under the threshold (0.34 and 0.38), for DLPFC narrowly. PPC is kept (0.521 against 0.25). M1 is lost under all five seeds and DLPFC under the first only.")
n("fig5-repeatability-drop","gives a mean of 155 ms in the main combination.","gives a mean of 155 ms in the main combination. It is partially reproduced in the four combinations without the review by eye and in tolerance in the four with it.")
n("fig5-repeatability-drop","while leaving removed channels out gives 157 ms and would be partially reproduced.","while leaving removed channels out gives 157 ms with the nearest four neighbours, which would be partially reproduced, and 135 ms with the Laplacian.")
n("fig6-no-common-early-epoch","so the outcome is reproduced under the second seed and partially reproduced under the others.","so the outcome is reproduced under the second seed and partially reproduced under the others. The margin is small. In the copy the verifier read in round 2, whose arithmetic rounded differently, the second seed gave a maximum of 3 and partially reproduced.")
n("early-components-site-specific","whose summed p-values drop the strongest clusters.","whose summed p-values drop the strongest cluster of three of the six comparisons in the main combination (M1-DLPFC, PPC-DLPFC and DLPFC active-sham).")
for k,s in {"fig6-common-epochs":"With other rounding (the data multiplied by 3, first seed) 3 of 64 have it.",
 "fig6-rise-onsets":"With other rounding (the data multiplied by 3, first seed) 4 of 64 have it, not all the same ones.",
 "fig6-first-onset-by-comparison-type":"With other rounding (the data multiplied by 3, first seed) it is again 14 of 64, not all the same ones.",
 "fig6-similarity-decay":"With other rounding (the data multiplied by 3, first seed) it is again 1 of 64, but another one.",
 "fig6-m1-ppc-early-similarity":"With other rounding (the data multiplied by 3, first seed) it is 16 of 64.",
 "fig6-m1-dlpfc-dissimilar-until-112":"With other rounding (the data multiplied by 3, first seed) it is 1 of 64."}.items(): add(k,s)
f=d["findings"]
assert "drops the clusters" in f[8]["statement"]
f[8]["statement"]=("The Methods size clusters by summed p-values and keep the largest, but a strong effect adds little to that size. On the paper's data, in the main combination, it drops the M1 cluster that starts at 15 ms under all five seeds and the DLPFC one narrowly and under the first seed only (0.360 against 0.38), and keeps the PPC one. Figure 5 shows all three as significant. None of 64 combinations keeps all three under the first seed, and one does under the fourth. The described test does not reliably give the figure.")
A="partially_reproduced"
G="The copy the verifier read and the text came from runs whose arithmetic rounded differently. The arithmetic is now fixed, and this run gives the numbers of the text. "
res=[
("fig1-active-amplitude","13.0, 12.5 and 25.8 uV; no reading puts all three in tolerance (cell 20).","No change."),
("fig1-sham-lower-amplitude","9.5, 10.9 and 15.9 uV; below active in every reading (cell 23). My round-1 point about O5 stands: the paper supports a pulse-rule-only first round that O5 does not list.","No change. The question on O5 was already put to a reader, who left the claims file as it is (questions/freedberg-2020.yaml), so it was not asked again. The authors are asked in the findings."),
("fig4-topographies-converge","All readings (cell 26).","No change."),
("fig5-repeatability-peaks-early","22, 19 and 19 ms (cell 29). It carries no assumed flag, although its deviations say \"It is assumed that channels are removed on a kurtosis z score\". The outcome holds under raw kurtosis (cell 71), so this is a labelling inconsistency only.","The outcome is now marked as resting on an assumption."),
("fig5-repeatability-duration","0 of 64; one of five seeds gives partial (cell 32). The seed flag is supported. It carries no assumed flag, a labelling inconsistency only. (Items 8 and 9) \"The test as written therefore cannot mark an effect like the one the paper draws in Figure 5\" is stronger than the output: in the main combination it keeps PPC from 15 to 288 ms, and DLPFC from 15 ms under the other four seeds. Only the M1 loss is stable in the main combination. DLPFC misses narrowly, 0.361 against 0.38, under the first seed alone. By cell 73's own table the summed statistic changes 3 of 16 outcomes, not most.","The outcome is now marked as resting on an assumption. The text after the cluster test, this claim's conclusion and notes, the summary, the README and finding 9 now say what is kept and lost under which seeds, and that the summed statistic would change 3 of 16 outcomes. DLPFC's summed p is 0.360 in this run, as the text had it."),
("fig5-repeatability-drop","Mean 137.0 ms, reading (a) (cell 35). (Item 10) The README's \"137 ms; every reading\" is too strong. Reading (a) holds throughout. Reading (b) is only partially reproduced in all four combinations without the review by eye, the main one included. (Item 11) \"leaving removed channels out gives 157 ms\" is true only with the nearest four neighbours; the Laplacian gives 135 ms (cell 68).","The README, the conclusion and the notes now give the result of reading (b), and the notes give both values with channels left out."),
("fig6-common-epochs","Weak, 2 of 64 (cell 38). (Item 4) Cell 38 prints 2, 3, 3, 3, 4 by seed, where the text has 2 to 5. Results still appear to differ between runs. Later steps still use single precision, a possible cause that I have not established. Outcomes resting on 1 to 4 combinations are exposed, and the write-up should say so.",G+"The five seeds give 2, 3, 3, 3 and 5. The cause was the choice of routines by processor in OpenBLAS and NumPy. One participant re-run with another OpenBLAS kernel gave other curves. A new section repeats the first seed on the data multiplied by 3, which changes only the rounding. No outcome compared there changes, and up to 5 of 64 combinations do. Here it gives 3 of 64. The summary and the README say that the weak outcomes are exposed to this."),
("fig6-rise-onsets","Weak, 4 of 64, first rise only (cell 41). (Item 3) Cell 41 prints 19 of 64 with the summed statistic, and seed counts 4, 3, 5, 5, 4. The text has 20 of 64 and 4, 3, 5, 5 and 5.",G+"It prints 20 of 64 and 4, 3, 5, 5 and 5. With other rounding the summed statistic gives 14 of 64, which the new section shows."),
("fig6-early-similarity-by-comparison","12, 21, 0, 0, 18, 0 (cell 44).","No change."),
("fig6-no-common-early-epoch","Maximum 2, means 0.77 and 1.31 (cell 47). (Item 1) The seed flag is not supported. Cell 47 prints partially reproduced under all five seeds, with maxima 2, 3, 3, 2, 2. Either remove the flag or show the run that supports it.",G+"Under the second seed it prints means of 1.53 and 2.35 and a maximum of 4, which is reproduced, so the flag stays. The conclusion and the notes give these values and say that the margin is small and that the copy the verifier read gave partially reproduced for that seed."),
("fig6-first-onset-by-comparison-type","15 of 64, not 14 (cell 50). (Item 2) Seed counts are 15, 13, 16, 7, 17, where the text has 9 to 17, and cell 68 prints 10 of 32 without the review, where the record has 9.",G+"It prints 14 of 64, seed counts of 14, 13, 16, 9 and 17, and 9 of 32 without the review."),
("fig6-similarity-decay","Very weak, 1 of 64 (cell 53). (Item 5) Cell 53 finds a mean end in 26 of 64, which leaves 38. The text says 39.",G+"It finds a mean end in 25 of 64, which leaves 39. With other rounding it is again 1 of 64, but another one, and the notes say so."),
("fig6-m1-ppc-early-similarity","15 of 64 (cell 56).","No change. With other rounding it is 16 of 64."),
("fig6-m1-dlpfc-dissimilar-until-112","Weak, 2 of 64 (cell 59).","No change. With other rounding it is 1 of 64, and the notes say so."),
("hjorth-does-not-change-results","3 of 4 (cell 62). The seed flag is supported.","No change."),
("early-components-site-specific","No common point, early or late (cell 65).","No change of outcome. The conclusion and the notes now name the three comparisons whose strongest cluster the summed p-values drop, in place of saying that they drop the strongest clusters. (Item 6) The count of differences of exactly 0 is 330 in this run, as the text had it, and the docstring of tep.py no longer gives a rate."),
]
assert [r[0] for r in res]==[o["claim"] for o in d["outcomes"]]
d["verifications"]=d["verifications"][:1]+[dict(date="2026-12-31",kind="agent",by=d["verifications"][0]["by"],
 reviewed="The full executed notebook of round 2, with the conclusions and the summary, the README, the helper modules, the attempt record and the claims file. The verifier did not download the data or re-run the notebook, and judged figures from printed values only. Its cell numbers are those of the round-2 notebook. It agreed with all 16 outcomes and found no finding rated critical, and would not raise any to critical. It noted that the cell of the saturated-electrode finding showed three of the five recordings; that cell now shows all six electrodes in the five recordings. Its report is transcripts/freedberg-2020/verifier-2-report.md.",
 results=[dict(claim=a,agrees=True,outcome=O[a]["outcome"],reason=b,response=e) for a,b,e in res])]
yaml.safe_dump(d,open(F,"w"),sort_keys=False,allow_unicode=True,width=105)
E
python3 $TMPDIR/t/edit2.py && python3 $TMPDIR/t/rec.py
git log -1 --format=%ad --date=iso; grep -n "^# \|date" transcripts/freedberg-2020/verifier-2.md | head -5
python3 tools/entry.py check entries/freedberg-2020 | tail
grep -n "rather\|—" entries/freedberg-2020/README.md attempts/freedberg-2020-01.yaml entries/freedberg-2020/*.ipynb | head
git diff attempts | grep "^-" | head -60; git diff entries/freedberg-2020/README.md
```

```
2026-12-31 23:15:05 +0000
1:# freedberg-2020 · verifier-2 · run 53046259201
3:Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.
46:# Freedberg et al. (2020) from OpenNeuro ds001849
76:# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
77:# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
0 error(s)
--- a/attempts/freedberg-2020-01.yaml
-    and 0.38). With the summed statistic repeatability is significant from 15 ms at every site in 59 of 64,
-    to 334, 346 and 425 ms in the main one (mean 368, 366 to 369 over the seeds), which would be partially
-    reproduced, as DLPFC lasts longer than the paper's 339 ms in every combination. No values are given as
-    measured because two sites have no kept cluster in the main combination. With the pulse rule only in round
-    1 of ICA, or with raw kurtosis, none of 32 combinations gives it either. The question for the authors (pointwise
-    test, baseline value, Hjorth neighbours, removed channels, cluster size) is in the findings.
-    (b), the steepest fall, gives a mean of 155 ms in the main combination. Mean repeatability before the drop
-    is about twice that after it at each site. With the pulse rule only in round 1 of ICA the main combination
-    gives 132 ms and is reproduced too, while leaving removed channels out gives 157 ms and would be partially
-    reproduced.
-    have the first epoch, also partially reproduced. The question for the authors (pointwise test, baseline
-    value, Hjorth neighbours, removed channels, cluster size) is in the findings.
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit3.py <<'E'
import nbformat
def fsub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(f,"w").write(s)
fsub("entries/freedberg-2020/README.md",[("The entry fixes the arithmetic, so that every\nprocessor gives the same numbers,","The entry fixes the arithmetic, so that x86\nprocessors with AVX2 should all give the same numbers,")])
fsub("entries/freedberg-2020/tep.py",[("# The same arithmetic on every processor.","# The same arithmetic on every x86 processor with AVX2.")])
p="entries/freedberg-2020/reproduce_freedberg_2020.ipynb"; nb=nbformat.read(p,4)
def cr(i,a,b):
    assert nb.cells[i].source.count(a)==1,(i,a); nb.cells[i].source=nb.cells[i].source.replace(a,b)
cr(73,"so that a re-run on another processor gives the\nsame numbers.","so that a re-run on another x86 processor with\nAVX2 should give the same numbers.")
cr(66,"strongest cluster, near 90 to 165 ms, of","strongest cluster, within 90 to 165 ms, of")
nbformat.write(nb,p)
f="attempts/freedberg-2020-01.yaml"
import yaml; d=yaml.safe_load(open(f))
r=next(x for x in d["verifications"][1]["results"] if x["claim"]=="fig6-common-epochs")
a="The cause was the choice of routines by processor in OpenBLAS and NumPy. One participant re-run with another OpenBLAS kernel gave other curves."
assert a in r["response"]
r["response"]=r["response"].replace(a,"The cause found is that OpenBLAS and NumPy choose their routines by processor. One participant re-run (not in the notebook) with the routines for an older processor gave other curves.")
yaml.safe_dump(d,open(f,"w"),sort_keys=False,allow_unicode=True,width=105)
E
python3 $TMPDIR/t/edit3.py && date -u && python3 tools/entry.py all entries/freedberg-2020 2>&1 | tail -5; date -u
python3 $TMPDIR/show.py executed/freedberg-2020/reproduce_freedberg_2020.ipynb 0 90 > $TMPDIR/t/final.txt
python3 - <<'E'
import json,os
T=os.environ["TMPDIR"]
ex=open(T+"/t/new.txt").read(); fi=open(T+"/t/final.txt").read()
def outs(t):
    L=[];on=False
    for l in t.replace("--- OUT: ","\n@@").split("\n"):
        if l.startswith("@@"): on=True; l=l[2:]
        if l.startswith("##### "): on=False
        if on and l.strip(): L.append(l)
    return L
import difflib
print("\n".join(x for x in difflib.unified_diff(outs(ex),outs(fi),lineterm="",n=0)))
E
python3 tools/entry.py check entries/freedberg-2020 | tail -3; git status --short
```

```
Fri Jan  1 03:23:26 UTC 2027
Installed kernelspec registry-freedberg-2020 in executed/freedberg-2020/.venv/share/jupyter/kernels/registry-freedberg-2020
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (2335 s)
Fri Jan  1 04:02:40 UTC 2027
--- 
+++ 
@@ -3 +3 @@
-20 participants read, cleaned and compared in 30.4 min
+20 participants read, cleaned and compared in 30.3 min
@@ -328 +328 @@
-cluster tests in 6.3 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')
+cluster tests in 6.5 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')
@@ -484 +484 @@
-Why the sum of p drops the strongest clusters: the first cluster of each site, main combination
+The sum of p of the strongest clusters: the first cluster of each site, main combination
0 error(s)
 M attempts/freedberg-2020-01.yaml
 M entries/freedberg-2020/README.md
 M entries/freedberg-2020/reproduce_freedberg_2020.ipynb
[... 12 more lines not kept]
```

**Agent**

The round-2 revision is finished: no outcome changed, and I proposed no changes. The verifier agreed with all 16 outcomes, so there is nothing for a third round to review. The entry ran cleanly (39 minutes) and its checks give 0 errors.

**Why the text and the numbers disagreed**
- **Cause:** the numerical libraries (OpenBLAS and NumPy) pick different routines on different processors, and single precision rounds differently in each. The copy the verifier read almost certainly came from a different type of processor than the run the text was written from.
- **Fix:** I fixed the arithmetic in `tep.py`. Two full runs then gave the same results, and they match the counts already in the text, such as 14 of 64, 20 of 64 and 330 exact zeros. Those counts therefore stay. This should hold on any x86 processor with AVX2, but I only ran it on one machine.
- **Seed flag on `fig6-no-common-early-epoch`:** I kept it. The run now shows the second seed giving "reproduced", and the text says how narrow that is.

**Added**
- **Rounding check:** a new notebook section repeats the first seed on the data multiplied by 3, which changes only the rounding. None of the 11 outcomes compared changes, but up to 5 of the 64 combinations do. The text now says that outcomes resting on 1 to 4 combinations are exposed to this.
- **Saturated electrodes:** the cell now shows all six electrodes in the five recordings.

**Corrected**
- **Summed p-values:** the text and finding 9 no longer say the test drops the strongest effects in general. They say which clusters are lost and under which seeds, and that the summed statistic would change 3 of 16 outcomes.
- **Drop near 136 ms:** the README, notebook and record now give the result of the second reading and both values with channels left out.
- **Assumption flags:** `fig5-repeatability-peaks-early` and `fig5-repeatability-duration` are now marked as resting on an assumption.
- **Record:** round 2 is entered for all 16 claims. No finding is rated critical, so there are no finding reviews to record.

**Not done**
- **Question on the first ICA round (O5):** not asked again, because a reader has already answered it and left the claims file unchanged.
- **Matching of the review by eye:** still not run in the notebook. The text says its outputs cannot confirm it, and no outcome needs it.
- **Rounding check on amplitudes and maps:** not run.
- **Questions for the paper's authors:** these stay open in the findings.

Nothing is committed. `git status` also lists files such as `.bashrc`, `.vscode` and `scripts`; these are sandbox placeholders and should not be committed.

## End of run

22 turns, 93 minutes, $2.71 at API prices, result: success.
