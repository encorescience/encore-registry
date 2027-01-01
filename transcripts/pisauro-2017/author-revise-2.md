# pisauro-2017 · author-revise-2 · run 53042319736

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/pisauro-2017/verifier-2-report.md; ls -R entries/pisauro-2017 | head -80; ls transcripts/pisauro-2017 questions paper | head -60; ls attempts 2>/dev/null | head
```

```
Thu Dec 31 21:51:58 UTC 2026
# Verifier report, round 2

Counts come from the claims file and the attempt record. There are 34 claims: 14 reproduced, 7 partially reproduced, 9 not reproduced and 4 blocked. Cell numbers are 0-based and refer to this round's notebook. The outcomes in the record, the Summary and the README agree with each other.

## 1. Outcomes and assumptions

**I agree with all 34 outcomes.** Four of these are changes from my round-1 view:

| Claim | Round 1 | Now | Why |
|---|---|---|---|
| fig2ab-rt-modulation-larger-than-vd | partially | agree, reproduced | It rests on adopting W2, which is stated and marked. The Peer Review File supports W2. With one common window the direction holds (6.99 against 0.52; 2.06 against 0.49, P = 0.11; cell 59). |
| fig2ab-common-boundary | partially | agree, reproduced, very fragile | Under the claim's seed both readings hold for both splits. Easy against hard at the response fails with M2 and for three of four other seeds (cell 62). The outcome depends on the "claim's own seed" rule. I do not have `docs/protocol.md` and cannot confirm that rule. |
| suppfig3a-slopes-weakly-predict-rt | reproduced | agree, partially | The criterion's own readings all miss under the main fit and all five seeds (cells 70, 83). |
| suppfig3b-no-serial-autocorrelation | partially | agree, not reproduced | 0.0226 is above 0.0209, and the criterion has no partial outcome (cell 76). |

**Agreements that need a qualification:**
- **supptable2-model-parameters:** "partially" holds only under M2. The declared main reading, M1, has 1 of 4 means within tolerance, which is not reproduced. The criterion allows M2, but neither the conclusion nor the record says the outcome depends on it.
- **fig1c-centroparietal-cluster:** reproduced under L2 only. The main reading, L1, gives ten electrodes. The record says so.
- **supptable1-other-eeg-clusters:** partial is right (G2 V1: 118 voxels, Z = 3.25, no negative cluster; cell 99). It rests on leaving noi
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae549026-a4f7-4fa4-82dd-3e5b8bbc6e1c/tool-results/bdwru04zw.txt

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

**Agent calls Bash**

```bash
wc attempts/pisauro-2017-01.yaml entries/pisauro-2017/*; ls claims questions transcripts | grep -i pisauro; ls transcripts/pisauro-2017; cat questions/pisauro-2017.yaml; cat entries/pisauro-2017/entry.yaml entries/pisauro-2017/README.md; git status --short
```

```
1216  13181  82310 attempts/pisauro-2017-01.yaml
    62    671   3921 entries/pisauro-2017/README.md
    22    122    941 entries/pisauro-2017/entry.yaml
  2192  16031 119792 entries/pisauro-2017/reproduce_pisauro_2017.ipynb
     8      8     60 entries/pisauro-2017/requirements.in
  1433   2879 113648 entries/pisauro-2017/requirements.lock.txt
  1161   7798  56160 entries/pisauro-2017/vbd.py
  6094  40690 376832 total
pisauro-2017.yaml
pisauro-2017
author-report.md
author-revise-1-report.md
author-revise-1.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
[... 98 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/pisauro-2017-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: pisauro-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds002734
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds002734.v1.0.2
8	  relation: primary
9	paper: doi:10.1038/ncomms15808
10	date: 2026-12-31
11	entry: pisauro-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1197 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la executed/pisauro-2017 executed/pisauro-2017/* 2>/dev/null | head -30; python tools/entry.py --help | head -30; nproc; free -g | head -2; ls -la entries/pisauro-2017 scripts
python3 - <<'E'
import json,os
nb=json.load(open('entries/pisauro-2017/reproduce_pisauro_2017.ipynb'))
d=os.environ['TMPDIR']
s=''
for i,c in enumerate(nb['cells']):
    s+=f"\n##### {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')} id={c.get('id')}\n"+''.join(c['source'])+'\n'
n=len(s)//2
open(d+'/nb.txt','w').write(s);print(d,len(s))
E
```

```
Thu Dec 31 21:52:07 UTC 2026
-rw-r--r-- 1 runner runner 1119915 Dec 31 21:15 executed/pisauro-2017/reproduce_pisauro_2017.ipynb
-rw-r--r-- 1 runner runner     173 Dec 31 21:15 executed/pisauro-2017/result.json

executed/pisauro-2017:
total 1116
drwxr-xr-x 3 runner runner    4096 Dec 31 21:15 .
drwxr-xr-x 3 runner runner    4096 Dec 31 21:51 ..
-rw-r--r-- 1 runner runner     319 Dec 31 21:15 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 20:13 .venv
-rw-r--r-- 1 runner runner 1119915 Dec 31 21:15 reproduce_pisauro_2017.ipynb
-rw-r--r-- 1 runner runner     173 Dec 31 21:15 result.json
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
nb=json.load(open('executed/pisauro-2017/reproduce_pisauro_2017.ipynb'))
d=os.environ['TMPDIR']
S=[];s=''
for i,c in enumerate(nb['cells']):
    s+=f"\n##### {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')} id={c.get('id')}"
    e=c.get('metadata',{}).get('execution',{})
    if 'iopub.execute_input' in e:
        from datetime import datetime as D
        f=lambda x:D.fromisoformat(x.replace('Z','+00:00'))
        s+=" SEC=%.0f"%(f(e['shell.execute_reply'])-f(e['iopub.execute_input'])).total_seconds()
    s+='\n'+''.join(c['source'])+'\n'
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',o.get('data',{}).get('text/plain','')))
        s+='--- OUT\n'+t+'\n'
    if len(s)>60000: S.append(s);s=''
S.append(s)
for k,x in enumerate(S): open(d+f'/ex{k}.txt','w').write(x)
print(d,len(S))
E
cat executed/pisauro-2017/result.json executed/pisauro-2017/.clean-run.json
```

```
/tmp/claude-1001 4
{
 "entry": "pisauro-2017",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_pisauro_2017.ipynb",
   "ok": true,
   "seconds": 3738,
   "error": null
  }
 ]
}
{
 "entry": "pisauro-2017",
 "hash": "0d78856b31736cb7e3952e38a4525778aea6481a18d327f9c6b6adf909b03d8c",
 "finished": 1798751752,
 "results": [
  {
   "notebook": "reproduce_pisauro_2017.ipynb",
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/pisauro-2017/vbd.py"
}
```

```
1	"""Loading and measures for OPENNEURO:ds002734 (Pisauro et al. 2017), snapshot 1.0.2.
2	
3	Everything is streamed from the pinned snapshot into memory; no data file is written to disk (ANTs
4	keeps its transforms in a temporary folder). "Methods", "Results"
5	and "Supplementary ..." below are those of doi:10.1038/ncomms15808. "Claims file" is
6	claims/pisauro-2017.yaml, whose opening comment names the readings M1, M2, P1, P2, L1, L2, W1, W2,
7	G1, G2, V1 and V2 used here.
8	"""
9	import gzip
10	import hashlib
11	import io
12	import json
13	import time
14	import urllib.request
15	import zlib
16	
17	import numba as nb
18	import nibabel as nib
19	import numpy as np
20	import pandas as pd
[... 1142 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex0.txt",
 "allow_large": true
}
```

```
1	
2	##### 0 markdown  id=b80fc154
3	# Evidence accumulation in value-based decisions (Pisauro et al. 2017)
4	
5	Paper. Pisauro, Fouragnan, Retzler and Philiastides (2017), Nat. Commun. 8, 15808, doi:10.1038/ncomms15808.
6	
7	Dataset. OPENNEURO:ds002734, snapshot 1.0.2 (doi:10.18112/openneuro.ds002734.v1.0.2). The paper cites no dataset. The snapshots are 1.0.0, 1.0.1 and 1.0.2; the last is the newest, and its change log names only edits of the README after 1.0.0. The next cell prints the `id` (checksum) of each file read. Files are read from the versioned address the snapshot gives and held in memory.
8	
9	Claims. `claims/pisauro-2017.yaml`, written from the version of record (PubMed Central), the Supplementary Information and the Peer Review File. No code is public. The readings named M1, M2, P1, P2, L1, L2, W1, W2, G1, G2, V1 and V2 are those of its opening comment.
10	
11	Main reading. Where a later analysis needs one model fit and one electrode per participant, the main reading is M1 (slow simulated trials kept, as the Methods name no limit), P1 (error trials flipped) and L1 (model decision 100 ms before the response, the motor time the Methods fix). M2 and L2 are shown beside it. M2 matches Supplementary Table 2 better, but it is not made the main reading, since the Methods name no limit and the choice would then rest on the result.
12	
13	| Claim | Tested |
14	|---|---|
15	| `fig1b-accuracy-increases-with-vd`: Accuracy rises with value difference (t = 15.7) | yes |
16	| `fig1b-rt-decreases-with-vd`: RT falls with value difference (t = -3.95) | yes |
17	| `suppfig2d-mean-rt-value-task`: Mean RT 772 ms | yes |
18	| `methods-lost-trials-rare`: Lost trials under 1% | yes |
19	| `suppfig1-model-fits-behaviour`: Leaky model fits accuracy and RT (r = 0.96, 0.91) | yes |
20	| `supptable2-model-parameters`: Mean model parameters | yes |
[... 827 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex1.txt",
 "allow_large": true
}
```

```
1	
2	##### 37 markdown  id=24ef6595
3	**Result: partially reproduced.** The leaky model has the lowest summed BIC under both readings and all five seeds (697.6 under M2, printed 696.5). The joint model is within tolerance too, but the boundary and core models fit worse here (855 and 1319 under M2) than printed (709 and 836).
4	
5	##### 38 markdown  id=cee0fcdb
6	## EEG
7	
8	##### 39 code ['sanity'] id=1920e174 SEC=2
9	bad = {s: vbd.noisy_trials(eeg[s]["E"]) for s in ALL}
10	print("Trials excluded as noisy:", f"{np.mean([bad[s].mean() for s in SUBS]):.1%} on average (paper: <5%), per subject",
11	      {s: int(bad[s].sum()) for s in SUBS})
12	avg = np.array([np.nanmean(eeg[s]["E"][~bad[s]], 0) for s in SUBS])
13	def electrodes(fit, P, L):
14	    """Cluster, correlations and best electrodes for one reading and one fitted set."""
15	    b, r = vbd.fit_electrodes(avg, fit[3][:, P], L)
16	    cl, T, sig = vbd.electrode_clusters(b)
17	    big = max(cl[1], key=len) if cl[1] else []
18	    return dict(b=b, r=r, cl=cl, T=T, sig=sig, big=big, best=[big[j] for j in r[:, big].argmax(1)] if big else None)
19	name = lambda g: " ".join(vbd.LAYOUT[i] for i in g)
20	READ = {(m, P, L): electrodes(FITS[0, m], P, L) for m in (0, 1) for P in (0, 1) for L in (1, 2)}
[... 762 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex2.txt",
 "allow_large": true
}
```

```
1	
2	##### 88 code ['sanity', 'finding-sub14-clock'] id=4bb1862a SEC=0
3	# sub-14: both runs lock to the events at 12 dropped volumes, not the 10 that its files imply.
4	for r in (1, 2):
5	    print(f"sub-14 run {r}: R2 by dropped volumes", dict(zip(drops[14:21].tolist(), lock["14", r][14:21].round(3).tolist())))
6	fine = np.arange(15, 40.1, 0.5)
7	for r in (1, 2):
8	    v = vbd.lock_scan(FM["14"]["series"][r][0], tables["14"][tables["14"].run == r], fine); print(f"  finer grid, run {r}: best at {fine[v.argmax()]} s (files imply 25 s)")
9	--- OUT
10	sub-14 run 1: R2 by dropped volumes {8: 0.003, 9: 0.003, 10: 0.008, 11: 0.015, 12: 0.074, 13: 0.049, 14: 0.004}
11	sub-14 run 2: R2 by dropped volumes {8: 0.004, 9: 0.006, 10: 0.005, 11: 0.024, 12: 0.045, 13: 0.029, 14: 0.016}
12	  finer grid, run 1: best at 30.5 s (files imply 25 s)
13	
14	--- OUT
15	  finer grid, run 2: best at 30.0 s (files imply 25 s)
16	
17	
18	##### 89 code ['sanity', 'finding-sub05-run1-copy'] id=09bce5fc SEC=7
19	# sub-05 run 1 holds sub-04 run 1.
20	a, ma, qa, _ = vbd.load_bold(files, "05", 1); b, mb, qb, _ = vbd.load_bold(files, "04", 1)
[... 955 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex3.txt",
 "allow_large": true
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/pisauro-2017.yaml'))
for c in d['claims']:
    if c['id'] in ('supptable2-model-parameters','suppmethods-leaky-model-lowest-bic','fig1c-centroparietal-cluster','fig3c-pmfc-tracks-eeg-accumulation','fig2ab-common-boundary','results-vmpfc-striatum-modulated-by-vd','fig3d-ppi-vmpfc-striatum','supptable1-other-eeg-clusters','supptable1-vd-map'):
        print('##',c['id']);print(c.get('criterion'));print(c.get('expected'))
E
sed -n 1,140p claims/pisauro-2017.yaml | cut -c1-400
grep -n "juxtapositional\|supplementary motor" paper/*.txt | cut -c1-600
grep -ln "round-2\|Round 2" attempts/*.yaml | head -3; grep -n "round\|findings" -A25 tools/../schema/attempt*.json 2>/dev/null | head -5; ls schema* | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(grep -l "Round 2" attempts/*.yaml | grep -v pisauro | tail -1); echo $f; grep -n "Round 2" -B4 -A22 $f | head -60; grep -n "^  findings:" -A14 $f | head -30; which uv python3; ls executed/pisauro-2017/.venv/bin | head -5; executed/pisauro-2017/.venv/bin/python -c "import numba;print(numba.__version__)"; git status --short executed | head -3; git check-ignore executed
```

```
attempts/zhu-2022-01.yaml
587-      finding.
588-- date: '2026-11-02'
589-  kind: agent
590-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
591:  reviewed: Round 2. The full executed notebook of the first revision, the helper modules ifg_hga.py and keyword_frequency.py,
592-    the claims file and the attempt record, with the paper. The verifier agreed with all 25 outcomes and found every
593-    round-1 point resolved. Of the sentences against the outputs, it found cell 10's standard deviation 1 to within
594-    3e-5 unsupported (cell 9 prints 0.9999 to 0.99999, about 1e-4), cell 10's list of the files with a start transient
595-    short of the 17 counted (TC17_block4 was missing), and the README's about a minute too short (cell 1 prints
596-    76 s for reading alone). Cell 10 now says 1e-4 (0.9999 to 0.99999) and names the 17 files, all 16 of TC5, TC6,
597-    TC7 and TC9 and TC17_block4, and the README says about two minutes (93 s in this run).
598-  results:
599-  - claim: participants
600-    agrees: true
601-    outcome: partially_reproduced
602-    reason: Cell 16 shows 10 subjects, each with 256 electrodes in two groups of 128. Sex is U for 10 of 10 subjects,
603-      so the male and female counts cannot be determined, and no file has task labels, so the COM and NL counts
604-      cannot be determined either. The criterion defines a partial outcome as a subset of the participants with
605-      matching metadata; here all participants are present but most of the metadata is missing, so the criterion
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cp entries/pisauro-2017/vbd.py $TMPDIR/vbd_old.py
python3 - <<'E'
p='entries/pisauro-2017/vbd.py'; s=open(p).read()
a=s.index('@nb.njit(cache=False)\ndef _ks_logp'); b=s.index('def pack_behaviour')
new='''@nb.njit(cache=False)
def _ks_logp(x, cc, ce, ndt, limit):
    """log P of the two-sample KS test (MATLAB kstest2's asymptotic formula) between the signed RTs
    x (sorted, errors negative) and the model's: cc[t], ce[t] count the correct and the error trials decided
    within t steps of DT. `limit`: model trials slower than this are dropped (M2); inf keeps all (M1).
    Returns (log P, model accuracy)."""
    last = len(cc) - 1
    nc, ne = cc[last], ce[last]
    if limit < np.inf:
        t = min(int(np.floor((limit - ndt + 1e-9) / DT)), last)
        nc, ne = (cc[t], ce[t]) if t >= 0 else (0, 0)
    m = nc + ne
    if m == 0:
        return -np.inf, 0.0
    n = len(x)
    D = 0.0
    for i in range(n):
        v = abs(x[i]) - ndt
        up = min(int(np.floor((v + 1e-9) / DT)), last)        # decisions at or before this RT
        dn = min(int(np.floor((v - 1e-9) / DT)), last)        # decisions before it
        if x[i] < 0:
            hi = max(ne - (ce[dn] if dn >= 0 else 0), 0)
            lo = max(ne - (ce[up] if up >= 0 else 0), 0)
        else:
            hi = ne + min(cc[up] if up >= 0 else 0, nc)
            lo = ne + min(cc[dn] if dn >= 0 else 0, nc)
        D = max(D, abs(hi / m - (i + 1) / n), abs(lo / m - i / n))
    ne_ = n * m / (n + m)
    lam = max((np.sqrt(ne_) + 0.12 + 0.11 / np.sqrt(ne_)) * D, 0.0)
    p = 0.0
    for j in range(1, 102):
        term = np.exp(-2 * lam * lam * j * j)
        p += 2 * (-1) ** (j - 1) * term
        if term < 1e-18 * abs(p):                              # too small to change the sum
            break
    p = min(max(p, 0.0), 1.0)
    return (np.log(p) if p > 0 else -np.inf), nc / m


@nb.njit(parallel=True, cache=False)
def _fit_grid(pars, seeds, theta, ndt, X, start, acc, nsim, tmax, limits):
    """LL (equation 2) for every parameter set, threshold, non-decision time and participant."""
    P, Q, R = len(pars), len(theta), len(ndt)
    S = acc.shape[0]
    out = np.zeros((P, Q, R, S, len(limits)), np.float32)
    for p in nb.prange(P):
        st = np.array([seeds[p]], np.uint64)
        lam, k, sig = pars[p]
        for v in range(4):
            cc, ce = np.zeros((Q, tmax + 1), np.int64), np.zeros((Q, tmax + 1), np.int64)
            dr = k * (v + 1) * DT
            for i in range(nsim):
                e, q, t = 0.0, 0, 0
                while t < tmax and q < Q:
                    e += lam * e * DT + dr + sig * _normal(st)
                    t += 1
                    while q < Q and abs(e) > theta[q]:
                        (cc if e > 0 else ce)[q, t] += 1
                        q += 1
                while q < Q:
                    (cc if e > 0 else ce)[q, tmax] += 1
                    q += 1
            for q in range(Q):
                for t in range(1, tmax + 1):
                    cc[q, t] += cc[q, t - 1]
                    ce[q, t] += ce[q, t - 1]
                for r in range(R):
                    for s in range(S):
                        x = X[start[s, v]:start[s, v + 1]]
                        for li in range(len(limits)):
                            lp, am = _ks_logp(x, cc[q], ce[q], ndt[r], limits[li])
                            out[p, q, r, s, li] += lp - ((acc[s, v] - am) / 0.1) ** 2
    return out


'''
open(p,'w').write(s[:a]+new+s[b:])
E
cat > $TMPDIR/cmp.py <<'E'
import sys,time,os
sys.path[:0]=[os.environ['TMPDIR'],'entries/pisauro-2017']
import numpy as np, pandas as pd, vbd, vbd_old
f=vbd.list_files(); A=vbd.subjects(f)
D=pd.concat([vbd.load_events(f,s)[0] for s in A],ignore_index=True)
D.to_pickle(os.environ['TMPDIR']+'/D.pkl')
for th,lam in (([1.0],vbd.LAM[::5]),(vbd.THETA[::2],vbd.LAM[3:5]),(vbd.THETA[::2],[0.0])):
    r=[]
    for m in (vbd_old,vbd):
        m.fit_models(D,A,1,theta=th,lam=lam[:1],nsim=10)
        t=time.time(); r.append(m.fit_models(D,A,5,theta=th,lam=lam)[1]); print(m.__name__,len(th),len(lam),round(time.time()-t,1),flush=True)
    print('identical',np.array_equal(r[0],r[1],equal_nan=True), np.isinf(r[0]).mean(), np.nanmax(np.abs(np.where(np.isfinite(r[0]),r[0]-r[1],0))))
E
executed/pisauro-2017/.venv/bin/python $TMPDIR/cmp.py; date -u
```

```
Thu Dec 31 21:53:16 UTC 2026
vbd_old 1 3 10.8
vbd 1 3 8.8
/tmp/claude-1001/cmp.py:12: RuntimeWarning: invalid value encountered in subtract
  print('identical',np.array_equal(r[0],r[1],equal_nan=True), np.isinf(r[0]).mean(), np.nanmax(np.abs(np.where(np.isfinite(r[0]),r[0]-r[1],0))))
identical True 0.0010416666666666667 0.0
vbd_old 11 2 23.3
vbd 11 2 8.0
identical True 0.0 0.0
vbd_old 11 1 23.3
vbd 11 1 18.8
/tmp/claude-1001/cmp.py:12: RuntimeWarning: invalid value encountered in subtract
  print('identical',np.array_equal(r[0],r[1],equal_nan=True), np.isinf(r[0]).mean(), np.nanmax(np.abs(np.where(np.isfinite(r[0]),r[0]-r[1],0))))
identical True 0.1215392561983471 0.0
Thu Dec 31 21:55:12 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import os,sys,time
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/pisauro-2017')
import numpy as np, pandas as pd, vbd, cProfile, pstats, resource
f=vbd.list_files(); D=pd.read_pickle(os.environ['TMPDIR']+'/D.pkl')
s='07'; d=D[D['sub']==s].reset_index(drop=True); d['slow']=d.rt>d.rt.median()
rng=np.random.default_rng(0); tr={k:rng.normal(size=(len(d),len(vbd.EPOCH))).cumsum(1).astype('float32') for k in ('main','M2','L2')}
# time the registration apart: replace it by a stub
def reg(means,aff,t1,seed): raise SystemExit
t=time.time(); Y,M,Q,hd=vbd.load_bold(f,s,1); print('load',time.time()-t, Y.shape)
y=Y-Y.mean(0); t=time.time(); FY=vbd.film_fft(y); print('fft',time.time()-t)
T=len(y);H=vbd.highpass_matrix(T); ns=vbd.neural_series(d[d.run==1].reset_index(drop=True),tr['main'][(d.run==1).values],.3,T)
X,h=vbd.design(ns,vbd.MODELS['G1'],T,H)
for i in range(2):
    t=time.time(); r=vbd.film(y,X,M,hd.get_zooms()[:3],FY); print('film',time.time()-t)
P=cProfile.Profile();P.enable(); vbd.film(y,X,M,hd.get_zooms()[:3],FY);P.disable(); pstats.Stats(P).sort_stats('tottime').print_stats(8)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
date -u; timeout 200 executed/pisauro-2017/.venv/bin/python $TMPDIR/prof.py; date -u
```

```
Thu Dec 31 21:55:23 UTC 2026
load 2.4241132736206055 (307, 65725)
fft 0.19097065925598145
film 0.6439924240112305
film 0.6300532817840576
         2323 function calls in 0.622 seconds

   Ordered by: internal time
   List reduced from 117 to 8 due to restriction <8>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.457    0.457    0.621    0.621 entries/pisauro-2017/vbd.py:630(film)
       57    0.069    0.001    0.069    0.001 {built-in method scipy.ndimage._nd_image.correlate1d}
       16    0.042    0.003    0.042    0.003 {method 'astype' of 'numpy.ndarray' objects}
        4    0.030    0.007    0.030    0.007 {built-in method numpy._core._multiarray_umath.c_einsum}
        1    0.018    0.018    0.018    0.018 executed/pisauro-2017/.venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py:557(inv)
       59    0.001    0.000    0.001    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       21    0.001    0.000    0.001    0.000 {built-in method numpy.zeros}
       57    0.001    0.000    0.001    0.000 executed/pisauro-2017/.venv/lib/python3.13/site-packages/scipy/ndimage/_filters.py:226(_gaussian_kernel1d)

[... 4 more lines not kept]
```

**Agent**

Registration takes most of that step, so the extra models cost little. Now the helper changes: late-response variants for every fMRI model and the coupling, and wider atlas labels.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/pisauro-2017/vbd.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
R('''    trace enters every model of MODELS. The others do too, except G2, as "<name>:<model>". Noisy trials are
    left out of the EEG and boundary regressors (Methods, EEG data analysis: "We excluded noisy trials"; their
    onsets stay in the other regressors). Two variants of G1 with the main trace: "noisy kept", and "no late"
    (responses after RT_LIMIT left out of all regressors). Returns''','''    trace enters every model of MODELS. The others do too, except G2, as "<name>:<model>". For the name "no late"
    the trials with a response after RT_LIMIT are left out of all regressors. Noisy trials are
    left out of the EEG and boundary regressors (Methods, EEG data analysis: "We excluded noisy trials"; their
    onsets stay in the other regressors), but for the variant "noisy kept" of G1 with the main trace. Returns''')
R('''            ns = neural_series(dr, tr[k], ndt[name], T, drop, nr)
''','''            q = early if name == "no late" else np.ones(len(dr), bool)
            ns = neural_series(dr[q].reset_index(drop=True), tr[k][q], ndt[name], T, drop, nr[q])
''')
R('''        dl, tl = dr[early].reset_index(drop=True), traces["main"][k][early]
        todo += [("noisy kept", MODELS["G1"], neural_series(dr, traces["main"][k], ndt["main"], T, drop)),
                 ("no late", MODELS["G1"], neural_series(dl, tl, ndt["main"], T, drop, nr[early]))]
''','''        todo.append(("noisy kept", MODELS["G1"], neural_series(dr, traces["main"][k], ndt["main"], T, drop)))
''')
R('[0] if m in ("noisy kept", "no late") else slice(None)','[0] if m == "noisy kept" else slice(None)')
R('jobs: {name: (trace, ndt, sampler of each run, roi)}, roi being the seed\n','jobs: {name: (trace, ndt, sampler of each run, roi, no_late)}, roi being the seed\n')
R('''voxels within the MNI brain mask, taken back to each run's space through the sampler. PSY:''','''voxels within the MNI brain mask, taken back to each run's space through the sampler, and no_late whether
    trials with a response after RT_LIMIT are left out. PSY:''')
R('''        k = (d.run == r).values
        for name, (trace, ndt, S, roi) in jobs.items():
''','''        for name, (trace, ndt, S, roi, no_late) in jobs.items():
            k = (d.run == r).values & ~(no_late & (d.rt.values / 1000 > RT_LIMIT))
''')
R('is another template; the two differ by a few mm."""','is another template. How far the two differ is\n    not measured here."""')
R('''coordinate. The atlas is in FSL's space and the maps in the ICBM 2009a one, which differ by a few mm."""''','''coordinate. The atlas is in FSL's space and the maps in the ICBM 2009a one, a small mismatch that is not
    corrected or measured. `labels`: {name: (file, label numbers)}."""''')
R('def atlas_labels(brain, affine):','def atlas_labels(brain, affine, labels=LABELS):')
R('for n, (k, ids) in LABELS.items()}','for n, (k, ids) in labels.items()}')
R('''          "putamen": ("deep", (6, 17)), "accumbens": ("deep", (11, 21))}
''','''          "putamen": ("deep", (6, 17)), "accumbens": ("deep", (11, 21))}
# More labels of the same two files, used only to say where a cluster lies.
PLACES = {"superior frontal gyrus": ("cortex", (3,)), "precentral gyrus": ("cortex", (7,)),
          "juxtapositional lobule": ("cortex", (26,)), "paracingulate gyrus": ("cortex", (28,)),
          "anterior cingulate gyrus": ("cortex", (29,)), "posterior cingulate gyrus": ("cortex", (30,))}
TISSUE = {"white matter": ("deep", (1, 12)), "cerebral cortex": ("deep", (2, 13)), "lateral ventricle": ("deep", (3, 14))}
''')
open(p,'w').write(s)
E
grep -n "a few mm" entries/pisauro-2017/vbd.py
cat > $TMPDIR/t2.py <<'E'
import os,sys,time
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
new=sys.argv[1]=='new'
sys.path.insert(0,'entries/pisauro-2017' if new else os.environ['TMPDIR'])
import numpy as np, pandas as pd, pickle, ants, nibabel as nib
if new: import vbd
else: import vbd_old as vbd
# test only: a quick rigid registration in place of the real one
def reg(means,aff,t1,seed):
    ants.config.set_ants_deterministic(True,seed); T=vbd.to_ants(vbd.template()[0]); fi=[vbd.to_ants(nib.Nifti1Image(m,q)) for m,q in zip(means,aff)]
    out=[]
    for f in fi:
        r=ants.registration(ants.resample_image(T,(4,4,4),False,0),f,'Rigid',aff_iterations=(50,),aff_shrink_factors=(4,),aff_smoothing_sigmas=(2,)); out.append((r['fwdtransforms'],[False]*len(r['fwdtransforms'])))
    return out,0.
vbd.register=reg
f=vbd.list_files(); D=pd.read_pickle(os.environ['TMPDIR']+'/D.pkl')
s='07'; d=D[D['sub']==s].reset_index(drop=True); d['slow']=d.rt>d.rt.median()
rng=np.random.default_rng(0); x=rng.normal(size=(len(d),len(vbd.EPOCH))).cumsum(1).astype('float32'); noisy=rng.random(len(d))<.05
tr={'main':x}
if new: tr['no late']=x
t=time.time(); o=vbd.subject_glm(f,s,d,tr,{k:.3 for k in tr},noisy); print(sys.argv[1],'glm',time.time()-t,list(o['maps']),flush=True)
pickle.dump({k:o['maps'][k] for k in ('G1','no late:G1' if new else 'no late')},open(os.environ['TMPDIR']+f'/{sys.argv[1]}.pkl','wb'))
if new:
    tim,tmk=vbd.template(); b=np.asarray(tmk.dataobj)>0; roi=vbd.sphere(vbd.PMFC,8,b,tim.affine)
    t=time.time(); p=vbd.subject_ppi(f,s,d,{'a':(x,.3,o['samplers'][0],roi[b],False),'nl':(x,.3,o['samplers'][0],roi[b],True)},noisy)
    print('ppi',time.time()-t,{k:np.nanmean(v['bc'][0]) for k,v in p.items()})
    for L in (vbd.LABELS,vbd.PLACES,vbd.TISSUE): print({k:(int(v.sum()),(np.argwhere(v)@tim.affine[:3,:3].T+tim.affine[:3,3]).mean(0).round().tolist()) for k,v in vbd.atlas_labels(b,tim.affine,L).items()})
E
date -u; P=executed/pisauro-2017/.venv/bin/python; (timeout 300 $P $TMPDIR/t2.py old & timeout 300 $P $TMPDIR/t2.py new & wait); $P -c "
import pickle,numpy as np
a,b=(pickle.load(open('$TMPDIR/'+k+'.pkl','rb')) for k in ('old','new'))
print(np.nanmax(abs(a['G1'][0]-b['G1'][0])), np.nanmax(abs(a['no late'][0][0]-b['no late:G1'][0][0])))"; date -u
```

```
Thu Dec 31 21:56:14 UTC 2026
old glm 22.84092140197754 ['G1', 'G2', 'noVDRT', 'split', 'short', 'long', 'Bstim', 'Bresp', 'Bbox', 'noisy kept', 'no late']
new glm 31.149131774902344 ['G1', 'G2', 'noVDRT', 'split', 'short', 'long', 'Bstim', 'Bresp', 'Bbox', 'no late:G1', 'no late:noVDRT', 'no late:split', 'no late:short', 'no late:long', 'noisy kept']
ppi 15.966352224349976 {'a': np.float32(-0.11158381), 'nl': np.float32(-0.07991339)}
{'frontal medial cortex': (976, [0.0, 43.0, -19.0]), 'juxtapositional lobule': (1484, [1.0, -3.0, 57.0]), 'subcallosal cortex': (1142, [-0.0, 21.0, -15.0]), 'paracingulate gyrus': (2944, [0.0, 37.0, 22.0]), 'anterior cingulate gyrus': (2592, [1.0, 18.0, 24.0]), 'caudate': (998, [1.0, 10.0, 10.0]), 'putamen': (1595, [0.0, 1.0, 0.0]), 'accumbens': (173, [-0.0, 12.0, -7.0])}
{'superior frontal gyrus': (5051, [-0.0, 19.0, 57.0]), 'precentral gyrus': (8533, [-0.0, -11.0, 50.0]), 'juxtapositional lobule': (1484, [1.0, -3.0, 57.0]), 'paracingulate gyrus': (2944, [0.0, 37.0, 22.0]), 'anterior cingulate gyrus': (2592, [1.0, 18.0, 24.0]), 'posterior cingulate gyrus': (2412, [1.0, -37.0, 30.0])}
{'white matter': (62732, [1.0, -15.0, 18.0]), 'cerebral cortex': (126492, [-0.0, -18.0, 17.0]), 'lateral ventricle': (2164, [-0.0, -12.0, 14.0])}
0.0 0.0
Thu Dec 31 21:57:05 UTC 2026
```

**Agent**

The helper works: the main and late-response maps match the old code exactly, and the label positions make anatomical sense. Now the notebook's code cells.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_code.py <<'E'
import json
p='entries/pisauro-2017/reproduce_pisauro_2017.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def R(i,a,b,n=1):
    s=''.join(C[i]['source']); assert s.count(a)==n,(i,s.count(a),a); C[i]['source']=s.replace(a,b).splitlines(True)
def A(i,t): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+t.strip('\n')).splitlines(True)
# lost trials: other samples
A('caf3c732','''
for lab, ss in (("all 22 subjects", ALL), ("sub-13 left out in place of sub-14", [s for s in ALL if s != "13"])):
    d = D[D["sub"].isin(ss)]; none = sum(sum(excluded[s]) for s in ss); n_ = none + int((d.rt > 1250).sum()); print(f"{lab}: {n_} of {len(d) + none} ({n_ / (len(d) + none):.2%})")
''')
R('c4d292c8','clock("five seeds")','''OTHER = {"all 22 subjects": ALL, "sub-13 left out in place of sub-14": [s for s in ALL if s != "13"]}      # the sample, claim's seed
OTHER_B = {}
for lab, ss in OTHER.items():
    for m in (0, 1):
        q = judge(LL, D[D["sub"].isin(ss)], seed_of(FIT), [ALL.index(s) for s in ss], m); OTHER_B[lab, m] = q[0]
        print(f"variant, {lab}, M{m + 1}: accuracy r = {q[4].statistic:.3f}, RT r = {q[5].statistic:.3f}, n = {4 * len(ss)}")
clock("five seeds")''')
A('04a5ca2c','''
for (lab, m), b in OTHER_B.items():
    mm = b[list(exp)].mean(); print(f"variant, {lab}, M{m + 1}:", mm.round(4).to_dict(), "within tolerance:", sum(abs(mm[c] - v) <= t for c, (v, t) in exp.items()), "of 4")
# How sharply does the likelihood fix each parameter? Range of the values among the sets within 2 log units of a participant's best.
for m in (0, 1):
    w = {c: [] for c in ("lam", "k", "sigma", "ndt")}; count = []
    for i in I21:
        L = LL[:, 0, :, i, m]; a, b = np.where(L >= np.nanmax(L) - 2); count.append(len(a))
        for j, c in enumerate(("lam", "k", "sigma")): w[c].append(np.ptp(pars[a, j]))
        w["ndt"].append(np.ptp(vbd.NDT[b]))
    print(f"M{m + 1}, sets within 2 log units of the best: median {np.median(count):.0f} of {LL[:, 0, :, 0, 0].size} per participant; median width of their range:", {c: round(float(np.median(v)), 3) for c, v in w.items()})
''')
# BIC: fit all 22 once under the claim's seed, use 21 for the claim
R('554f6829','''nt = D21.groupby("sub").size().loc[SUBS].values
''','''trials = D.groupby("sub").size()
''')
R('554f6829','''    P1, L1 = vbd.fit_models(D21, SUBS, seed_of(BIC) + k, theta=th)
    P0, L0 = vbd.fit_models(D21, SUBS, seed_of(BIC) + k + 1, theta=th, lam=[0.0])
''','''    who = ALL if k == 0 else SUBS                          # all 22 are fitted under the claim's seed, for the variants of the sample
    P1, L1 = vbd.fit_models(D[D["sub"].isin(who)], who, seed_of(BIC) + k, theta=th)
    P0, L0 = vbd.fit_models(D[D["sub"].isin(who)], who, seed_of(BIC) + k + 1, theta=th, lam=[0.0])
''')
s=''.join(C['554f6829']['source']); a=s.index('    for m in (0, 1):'); b=s.index('print("paper:"')
C['554f6829']['source']=(s[:a]+'''    for lab, ss in ({"": SUBS, **{" " + a: b for a, b in OTHER.items()}} if k == 0 else {"": SUBS}).items():
        ii, nt = [who.index(s) for s in ss], trials.loc[ss].values
        for m in (0, 1):
            for step in ((0.1, 0.05) if k == 0 and not lab else (0.1,)):
                q = (coarse if step == 0.1 else list(range(len(th)))) if k == 0 else list(range(len(th)))
                top = lambda L, qs: L[..., m][:, qs][:, :, :, ii].max((0, 1, 2)).astype(float)
                b = {"leaky": (4 * np.log(nt) - 2 * top(L1, [one])).sum(), "boundary": (4 * np.log(nt) - 2 * top(L0, q)).sum(),
                     "joint": (5 * np.log(nt) - 2 * top(L1, q)).sum(), "core": (3 * np.log(nt) - 2 * top(L0, [one])).sum()}
                print(f"seed +{k}{lab} M{m + 1} theta step {step}:", {n: round(float(v), 1) for n, v in b.items()}, "lowest:", min(b, key=b.get),
                      "within tolerance:", [n for n, v in b.items() if abs(v - ref[n][0]) <= ref[n][1]])
'''+s[b:]).splitlines(True)
# electrodes without late responses
R('1920e174','def electrodes(fit, P, L):','def electrodes(fit, P, L, avg=avg):')
A('1920e174','''
avg_nl = np.array([np.nanmean(eeg[s]["E"][~bad[s] & (tables[s].rt <= 1250).values], 0) for s in SUBS])      # variant: responses after 1.25 s left out
READ_NL = {(m, 0, L): electrodes(FITS[0, m], 0, L, avg_nl) for m in (0, 1) for L in (1, 2)}
''')
R('b93e60f7','S13 = [s for','''print("Averages without responses after 1.25 s:")
for (m, P, L), q in READ_NL.items():
    print(f"  M{m + 1} P{P + 1} L{L}: positive clusters {[f'{len(g)}: ' + name(g) for g in q['cl'][1]]}; negative {[len(g) for g in q['cl'][-1]]}")
S13 = [s for''')
R('739d9592','def corr_report(pick):\n    for key, e in READ.items():','def corr_report(pick, READ=READ):\n    for key, e in READ.items():')
A('739d9592','print("averages without responses after 1.25 s:"); corr_report(lambda e: e["r"][:, e["big"]].ravel(), READ_NL)')
A('9d38d045','print("averages without responses after 1.25 s:"); corr_report(lambda e: e["r"][:, e["big"]].max(1), READ_NL)')
# fMRI
s=''.join(C['b5f062d9']['source']); a=s.index('    if s in SUBS:'); b=s.index('    # sub-14, for the 22')
C['b5f062d9']['source']=(s[:a]+'''    if s in SUBS:
        v = {"main": "main (M1 P1 L1)", "M2": "M2", "L2": "L2", "no late": "no late"}      # "no late" has the main trace; vbd drops the trials
        return d, {n: VAR[q][0][s] for n, q in v.items()}, {n: VAR[q][1][s] for n, q in v.items()}
'''+s[b:]).splitlines(True)
A('4bb1862a','''
rest = lt[~lt.run.str.startswith("sub-14")]; print(f"the other {len(rest)} runs: best at 9 to 11 volumes in {int(rest.best_drop.between(9, 11).sum())} (visual and left motor voxels; whole table above)")
''')
A('3d565aa1','''
# The qform: does it hold a geometry that agrees with the voxel sizes, and does it bring the EPI onto the T1 image and the template?
raw = urllib.request.urlopen(urllib.request.Request(files["sub-07/func/sub-07_task-main_run-01_bold.nii.gz"]["urls"][0], headers={"Range": "bytes=0-4095"})).read()
h = nib.Nifti1Header(_z.decompressobj(31).decompress(raw, 348)); print("sub-07 run 1, qform code", int(h["qform_code"]), "; qform:", h.get_qform().round(2).tolist(), "; sform:", h.get_sform().round(2).tolist())
print("lengths of the qform's columns equal the voxel sizes in", sum(q[-1] for q in bad_s), "of", len(bad_s), "files; qform code above 0 in", sum(q[-2] > 0 for q in bad_s))
''')
R('3d565aa1','h.get_data_shape()[:2]))','h.get_data_shape()[:2], int(h["qform_code"]), np.allclose(np.sqrt((h.get_qform()[:3, :3] ** 2).sum(0)), h.get_zooms()[:3], atol=1e-3)))')
R('3d565aa1','"zooms", "matrix"]','"zooms", "matrix", "qform_code", "qform_fits"]')
R('58074243','zmap("no late", 0)','zmap("no late:G1", 0)')
A('58074243','LAB, PLACES, TISSUE = (vbd.atlas_labels(brain, AF, q) for q in (vbd.LABELS, vbd.PLACES, vbd.TISSUE))      # Harvard-Oxford labels, to say where clusters lie')
R('fa1bee0c','fig, ax = plt.subplots(1, 4','''# The medial frontal cluster beyond 8 mm: distance from the printed peak, labels, and whether it is there in the other maps.
MED = (-2, -6, 48); where = lambda w: {k: int((w & v).sum()) for q in (PLACES, TISSUE) for k, v in q.items() if (w & v).any()}
print(f"\\nmedial frontal cluster with its peak at {MED}: {np.linalg.norm(np.subtract(MED, PMFC)):.1f} mm from the printed peak (8, 2, 40)")
for n_, z in EEGZ.items():
    tt, m = vbd.clusters(z, AF, 10); k = [k for k in m if tt.sign[k] == 1 and vbd.near(m[k], AF, MED) <= 8]
    print(f"  {n_}: clusters above 2.57 within 8 mm of it: " + ("; ".join(f"{int(tt.voxels[j])} voxels, Z = {tt.peakZ[j]:.2f} at ({tt.x[j]}, {tt.y[j]}, {tt.z[j]}), nearest voxel {vbd.near(m[j], AF, PMFC):.1f} mm from the printed peak, survives {[v for v, mv in vbd.MIN_VOX.items() if tt.voxels[j] >= mv]}" for j in k) or "none of 10 or more voxels"))
    if n_ == "G1": print("    voxels by label:", where(m[k[0]]))
tt, m = vbd.clusters(EEGZ["G1"], AF, 10, 1.96); j = [j for j in m if tt.sign[j] == 1 and vbd.near(m[j], AF, PMFC) <= 8]
print("at Z > 1.96, the cluster within 8 mm of the printed peak: peak at", [(int(tt.x[q]), int(tt.y[q]), int(tt.z[q])) for q in j], "; voxels by label:", [where(m[q]) for q in j])
fig, ax = plt.subplots(1, 4''')
R('8cf45978','("L2:G1_sc", "(b) same height, L2")','("L2:G1_sc", "(b) same height, L2"), ("no late:G1", "(a) as built, no late responses"), ("no late:G1_sc", "(b) same height, no late responses")')
R('441a25ea','for v_ in ("M2", "L2"):','for v_ in ("M2", "L2", "no late"):')
R('b617000f','(", L2", "L2:"))','(", L2", "L2:"), (", no late responses", "no late:"))')
R('0edf9e99','for q_ in ("M2", "L2"):','for q_ in ("M2", "L2", "no late"):')
s=''.join(C['009c011c']['source'])
s=s.replace('''for s in SUBS], [bad[s]''','''for s in SUBS], [bad[s]''')
C['009c011c']['source']=s.splitlines(True)
R('009c011c','brain, AF, ROI))}\nfor n_','''brain, AF, ROI)),
               "own seeds, no late responses": ("no late", S0, vbd.seed_voxels(MAPS[s]["no late:G1"], brain, AF, ROI))}
for n_''')
R('009c011c','S_, seed[0]) for n_','S_, seed[0], x == "no late") for n_')
R('a64a52fd','LAB = vbd.atlas_labels(brain, AF); REG','REG')
R('a64a52fd','list(LAB.values()))).sum())}")','list(LAB.values()))).sum())}, tissue {({q: int((ms[k] & v).sum()) for q, v in TISSUE.items() if (ms[k] & v).any()})}")')
A('948fcf9e','''
print("\\nOther fits, trials and registration (G1):")
for lab, m, ppi in (("M2", "M2:G1", "own seeds, M2"), ("L2", "L2:G1", "own seeds, L2"), ("no late responses", "no late:G1", "own seeds, no late responses"), ("registration +1000", "G1, registration +1000", "own seeds, registration +1000")):
    z = zmap(m, 2); t, ms = vbd.clusters(z, AF, 76)
    print(f"{lab}: max Z within 8 mm, left striatum {at(z, (-30, -10, 0))[0]:.2f}, right {at(z, (30, -2, 2))[0]:.2f}; surviving positive clusters there {surviving(z, (-30, -10, 0), 76) + surviving(z, (30, -2, 2), 76)}; (a) surviving clusters with voxels in vmPFC {[(int(t.sign[k]), int(t.voxels[k]), int((ms[k] & REG['vmPFC']).sum())) for k in ms if (ms[k] & REG['vmPFC']).any()]}")
    t, ms = vbd.clusters(ZP[ppi, "bc"], AF, 76)
    for k in ms:
        w = ms[k] & REG["vmPFC"]
        if t.sign[k] < 0 and w.sum() > 10:
            q = np.array([np.nanmean(MAPS[s][m][0][2][w[brain]]) for s in SUBS]); r_ = stats.ttest_1samp(q, 0)
            print(f"   (b) mean VD coefficient in the vmPFC part ({w.sum()} voxels) of its own coupling cluster, model bc: {q.mean():.2f}, t(20) = {r_.statistic:.2f}, p = {r_.pvalue:.3f}")
''')
R('5b85882d','("registration +1000", "G1, registration +1000"))','("registration +1000", "G1, registration +1000"), ("no late responses", "no late:G1"))')
R('5b85882d','other fits and registration, G1 V1:','other fits, trials and registration, G1 V1:')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
import ast
for i,c in C.items():
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
git show HEAD:entries/pisauro-2017/reproduce_pisauro_2017.ipynb | head -c 300; python3 $TMPDIR/edit_code.py && git diff --stat; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "b80fc154",
   "metadata": {},
   "source": [
    "# Evidence accumulation in value-based decisions (Pisauro et al. 2017)\n",
    "\n",
    "Paper. Pisauro, Fouragnan, Retzler and Philiastides (2017), Nat. Commun. 8, 15808, doi:10.1038/ncomms158 entries/pisauro-2017/reproduce_pisauro_2017.ipynb | 125 ++++++++++++++++------
 entries/pisauro-2017/vbd.py                       |  89 ++++++++-------
 2 files changed, 140 insertions(+), 74 deletions(-)
Thu Dec 31 21:57:45 UTC 2026
```

**Agent calls Bash**

```bash
sed -n '/def run/,/^def /p' tools/entry.py | head -150; grep -n "sys.path\|PYTHONPATH\|kernel" tools/entry.py | head -20
```

```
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
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 47 more lines not kept]
```

**Agent**

Before the long run, I'll smoke-test every code cell on synthetic EEG and fMRI with tiny simulations, so a typo in a late cell doesn't cost an hour.

**Agent calls Bash**

```bash
cat > $TMPDIR/smoke.py <<'E'
# Synthetic data only: checks that the cells run, no number here is used.
import os,sys,json,time,traceback,contextlib,io
sys.path.insert(0,'entries/pisauro-2017')
import matplotlib; matplotlib.use('Agg')
import numpy as np, vbd
from scipy import ndimage, sparse
rng=np.random.default_rng(0)
fm=vbd.fit_models
vbd.fit_models=lambda *a,**k: fm(*a,**{**k,'nsim':40})
sb=vbd.simulate_best; vbd.simulate_best=lambda B,s,m,nsim=50: sb(B,s,m,nsim)
good=[i for i,n in enumerate(vbd.LAYOUT) if n in 'P4 Pz PO1 PO2 P1 P2 CP4 PO4 CPz'.split()]
def eeg(files,sub,d):
    n=len(d); E=rng.normal(size=(n,64,len(vbd.EPOCH))).astype('float32')*3
    ramp=np.clip((vbd.EPOCH+700)/600,0,1)**2*4
    E[:,good]+=ramp
    A=rng.random((n,64,9)).astype('float32'); C=np.corrcoef(rng.normal(size=(64,500)))
    return E,A,A,C,[dict(sub=sub,run=r,nan=0) for r in (1,2)]
tim,tmk=vbd.template(); brain=np.asarray(tmk.dataobj)>0; N=int(brain.sum())
base=ndimage.gaussian_filter(rng.normal(size=brain.shape),4); base=(base/base.std())[brain].astype('float32')
ball=vbd.sphere(vbd.PMFC,8,brain,tim.affine)[brain]
def glm(files,sub,d,traces,ndt,noisy,reg_seeds=(0,)):
    maps,roi={},{}
    def put(m,c): maps[m]=(np.stack([base*(1+i)*.6+rng.normal(size=N).astype('float32') for i in range(c)]),np.ones((c,N),'float32'))
    for n in traces:
        for m,cols in vbd.MODELS.items():
            if n!='main' and m=='G2': continue
            key=m if n=='main' else n+':'+m
            if m in('G1','G2') or m[0]=='B': roi[key]=rng.normal(size=len(cols)); roi[key+'_sc']=rng.normal(size=len(cols))
            if n!='main' and m[0]=='B': continue
            put(key,len(vbd.KEEP[m]) if m in vbd.KEEP else len(cols))
    put('noisy kept',1); put('G1, registration +1000',4)
    runs=[r for r in (1,2) if (sub,r) not in vbd.WRONG_BOLD]
    return dict(maps=maps,roi=roi,samplers={k:{r:(sparse.identity(3),np.ones(N,bool)) for r in runs} for k in reg_seeds},r_t1={k:.9 for k in reg_seeds},design_corr=np.eye(4),
      series={r:(rng.normal(size=(307,5)),rng.normal(size=307)) for r in runs},epi=rng.random(N),roi_vol={r:np.ones((80,80,40),bool) for r in runs},spread={r:1. for r in runs},volumes={r:307 for r in runs})
def ppi(files,sub,d,jobs,noisy):
    for v in jobs.values(): assert len(v)==5
    return {n:{m:(-(base[None]*1.2+rng.normal(size=(1,N))).astype('float32'),np.ones((1,N),'float32')) for m in vbd.PPI_MODELS} for n in jobs}
vbd.load_subject_eeg,vbd.subject_glm,vbd.subject_ppi=eeg,glm,ppi
class P:
    def __init__(s,n):pass
    def __enter__(s):return s
    def __exit__(s,*a):pass
    def map(s,f,*a):return list(map(f,*a))
nb=json.load(open('entries/pisauro-2017/reproduce_pisauro_2017.ipynb')); g={'__name__':'smoke'}
g['display']=print; bad=0; out=open(os.environ['TMPDIR']+'/smoke.txt','w')
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code':continue
    t=time.time(); b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),g)
    except Exception as e:
        bad+=1; print('FAIL',i,c['id'],repr(e)[:300]); traceback.print_exc(limit=-2)
    if i==1: g['pool']=P
    out.write(f'##### {i}\n'+b.getvalue()[-6000:]); out.flush()
    if time.time()-t>8: print(i,round(time.time()-t),'s',flush=True)
print('failures',bad)
E
date -u; timeout 600 executed/pisauro-2017/.venv/bin/python $TMPDIR/smoke.py 2>&1 | grep -v Warning | tail -60; date -u
```

```
Thu Dec 31 21:58:05 UTC 2026
3 8 s
36 74 s
90 9 s
94 47 s
106 13 s
109 52 s
112 9 s
117 75 s
120 14 s
125 21 s
128 28 s
131 25 s
failures 0
Thu Dec 31 22:05:30 UTC 2026
```

**Agent**

All 57 code cells run cleanly. Now the full run on the real data. I need its numbers to write the conclusions, so it can't be shortened further; I expect about 50 minutes.

**Agent calls Bash**

```bash
date -u; python tools/entry.py check entries/pisauro-2017 | tail -15; cp -r executed/pisauro-2017/reproduce_pisauro_2017.ipynb $TMPDIR/prev.ipynb; python tools/entry.py run entries/pisauro-2017 2>&1 | tail -40; date -u
```

```
Thu Dec 31 22:05:37 UTC 2026
0 error(s)
Installed kernelspec registry-pisauro-2017 in executed/pisauro-2017/.venv/share/jupyter/kernels/registry-pisauro-2017
pass  reproduce_pisauro_2017.ipynb  (2455 s)
Thu Dec 31 22:46:54 UTC 2026
```

**Agent**

The full run passed in 41 minutes, down from 62. Next I'll compare its outputs with the previous run to see what's new and check that nothing else moved.

**Agent calls Bash**

```bash
cat > $TMPDIR/diff.py <<'E'
import json,os,difflib,re
d=os.environ['TMPDIR']
def L(p):
    nb=json.load(open(p)); o={}
    for i,c in enumerate(nb['cells']):
        t=''
        for x in c.get('outputs',[]): t+=''.join(x.get('text',x.get('data',{}).get('text/plain','')))
        o[c['id']]=(i,re.sub(r'\[[\d.]+ min\]','[min]',t).replace('np.float64(','').splitlines())
    return o
a,b=L(d+'/prev.ipynb'),L('executed/pisauro-2017/reproduce_pisauro_2017.ipynb')
for k,(i,n) in b.items():
    o=[l for l in a[k][1] if l.strip()]; n=[l for l in n if l.strip()]
    so,sn=set(o),set(n)
    r=[l for l in o if l not in sn]; w=[l for l in n if l not in so]
    if r or w:
        print(f'\n#### {i} {k}'); [print('-',l[:330]) for l in r]; [print('+',l[:1500]) for l in w]
E
python3 $TMPDIR/diff.py
```

```
#### 26 caf3c732
+ all 22 subjects: 204 of 8799 (2.32%)
+ sub-13 left out in place of sub-14: 203 of 8399 (2.42%)

#### 29 c4d292c8
+ variant, all 22 subjects, M1: accuracy r = 0.912, RT r = 0.952, n = 88
+ variant, all 22 subjects, M2: accuracy r = 0.909, RT r = 0.965, n = 88
+ variant, sub-13 left out in place of sub-14, M1: accuracy r = 0.920, RT r = 0.948, n = 84
+ variant, sub-13 left out in place of sub-14, M2: accuracy r = 0.916, RT r = 0.965, n = 84

#### 33 04a5ca2c
+ variant, all 22 subjects, M1: {'lam': 4.7955, 'k': 0.2618, 'sigma': 0.0187, 'ndt': 0.3477} within tolerance: 1 of 4
+ variant, all 22 subjects, M2: {'lam': 4.4091, 'k': 0.2255, 'sigma': 0.0172, 'ndt': 0.2955} within tolerance: 2 of 4
+ variant, sub-13 left out in place of sub-14, M1: {'lam': 4.7381, 'k': 0.2619, 'sigma': 0.0187, 'ndt': 0.35} within tolerance: 1 of 4
+ variant, sub-13 left out in place of sub-14, M2: {'lam': 4.3333, 'k': 0.2238, 'sigma': 0.0171, 'ndt': 0.2952} within tolerance: 2 of 4
+ M1, sets within 2 log units of the best: median 34 of 19360 per participant; median width of their range: {'lam': 1.5, 'k': 0.22, 'sigma': 0.015, 'ndt': 0.2}
+ M2, sets within 2 log units of the best: median 33 of 19360 per participant; median width of their range: {'lam': 1.5, 'k': 0.22, 'sigma': 0.015, 'ndt': 0.25}

#### 36 554f6829
- seed +0 M1 theta step 0.1: {'leaky': 711.0), 'boundary': 1048.5), 'joint': 802.6), 'core': 4927.5)} lowest: leaky within tolerance: ['leaky', 'joint']
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
t=open('attempts/pisauro-2017-01.yaml').read(); d=yaml.safe_load(t)
for w in (98,100,102,104,105,106,108,110,120):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
E
grep -n "supptable1-other-eeg" transcripts/pisauro-2017/verifier-1-report.md; grep -n "agrees\|verifications" tools/entry.py tools/*.py | head -30
python3 - <<'E'
import json
s=json.load(open('schema/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=0)[:3500])
E
cat .github/workflows/attempt.yml | grep -n "revise-2" | head; tail -5 .gitignore
```

```
Thu Dec 31 22:47:30 UTC 2026
98 False
100 True
102 False
104 False
105 False
106 False
108 False
110 False
120 False
29:| supptable1-other-eeg-clusters | partially_reproduced (weak) | Precentral survives only under L2 V1 (91 voxels, Z = 3.30) and M2 V1 (Z = 3.83, outside tolerance). Lingual never survives. The main G1 and G2 maps have neither (cell 76). |
tools/entry.py:417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
tools/entry.py:425:        for rnd in (attempt.get("verifications") or [])[1:]:
tools/entry.py:427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
tools/build_site.py:46:The trust tier of an attempt is derived from its verifications: the latest
tools/build_site.py:47:verification decides, and it counts only if it agrees with every outcome.
tools/build_site.py:172:    "code_mismatch": "Published code disagrees",
tools/build_site.py:194:        said = [x for v in record.get("verifications") or [] for x in v.get("findings") or [] if x["finding"] == n]
tools/build_site.py:195:        agreed, note = (said[-1]["agrees"], said[-1].get("reason")) if said else (False, None)
tools/build_site.py:220:    verifications = attempt.get("verifications") or []
[... 30 more lines not kept]
```

**Agent**

The YAML round-trips exactly at width 100, so I can edit it as data. Now the notebook text, README and helper comments.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_text.py <<'E'
import json
p='entries/pisauro-2017/reproduce_pisauro_2017.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def R(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b).splitlines(True)
def S(i,t): C[i]['source']=t.strip('\n').splitlines(True)
R('b80fc154','M2 and L2 are shown beside it.','M2 and L2 are shown beside it. A criterion that itself lists several readings is met when the result matches under any of them, so an outcome can rest on M2 or L2; where one does, its conclusion says so.')
R('c6ed60ae','so the agreement of 39 of 42 with that fit is not independent support.','so the agreement of 39 of 42 with that fit is not independent support. The first 20 names were assumed and not read: among those 20 channels alone the correlations do not fall with distance at all (r = -0.01), so they give these names no support by themselves.')
R('f97109a0','sub-14 is therefore taken to be the one not in the sample (assumption). The behavioural tests and the EEG-informed map are also given with all 22.','''The evidence is not all on one side. The t statistic of RT on value difference is nearer the printed -3.95 without sub-13 (-3.99) than without sub-14 (-4.29), and the fit of the table's rows does not separate the two.

sub-14 is taken to be the one not in the sample (assumption). The behavioural tests, the lost trials, the model fit, its parameters and BICs are also given with all 22 and with sub-13 left out, and so is the EEG-informed map; the electrode cluster is given with sub-13 left out.''')
R('4afb242c','against the bound of 1%.','against the bound of 1% (2.32% with all 22 participants, 2.42% with sub-13 left out for sub-14).')
R('3c3927b5','under all five seeds.','under all five seeds, with all 22 participants and with sub-13 left out for sub-14.')
S('d05cdbef','''
**Result: partially reproduced, and only under M2.** Under M2 the mean lambda, k and nDT are within tolerance (4.36, 0.220 and 0.293 s) and sigma is not (0.0169 against 0.0146). The criterion lists M1 and M2, so M2 decides here. Under M1, the main reading elsewhere, only lambda is within tolerance, which alone would be not reproduced. Under the other four seeds, with all 22 participants and with sub-13 left out for sub-14, M2 keeps lambda and nDT within tolerance, two of four, and M1 only lambda.

The likelihood does not fix the parameters sharply. A median of 33 (M2) or 34 (M1) of the 19,360 sets lie within 2 log units of a participant's best, and they span 0.22 in k and 0.015 in sigma.
''')
R('24ef6595','than printed (709 and 836).','than printed (709 and 836). The leaky model is also lowest, and the boundary and core models outside tolerance, with all 22 participants and with sub-13 left out for sub-14.')
S('08dcee12',''.join(C['08dcee12']['source']).replace('**Result: reproduced, on the assumed electrode positions.**','**Result: reproduced under L2 only, on the assumed electrode positions.**').replace('With L1 it has ten.','With L1, the main reading elsewhere, it has ten, which would be a partial match. The criterion lists both.').replace('under seven of the eight readings.','under seven of the eight readings. Without responses after 1.25 s it has nine under L2 and ten under L1. Over all of these the size is 8 to 11.'))
R('9190a58e','and 0.65 for all five seeds.','and 0.65 for all five seeds. Without responses after 1.25 s it is 0.66 to 0.67.')
R('71a11703','for all readings and seeds.','for all readings and seeds and without responses after 1.25 s.')
S('9e1f0c21','''
### How far the EEG claims depend on the model fit and the electrode

Each criterion is applied under every fit and electrode choice. Outcomes in the record are those under the claim's own seed, as the protocol says. The readings are used as follows.

- Where a criterion lists readings, a match under any of them counts. `fig1c-centroparietal-cluster` lists L1 and L2 and is reproduced under L2 only. `supptable2-model-parameters` lists M1 and M2 and is partially reproduced under M2 only.
- Where the readings of the slope window differ, the one the paper best supports is adopted as an assumption (W2, for `fig2ab-rt-modulation-larger-than-vd`).
- The criteria of the claims in this table do not list M or L. For them the main fit and electrode (M1, L1) decide, and a result that is better only under M2, L2 or another seed is not adopted.
''')
R('0f66f029','where FSL has its own MNI152; the two differ by a few mm.','where FSL has its own MNI152; how far the two differ is not measured here.')
S('36e20a01','''
**Result: not reproduced.** No positive cluster of the EEG regressor survives within 8 mm of (8, 2, 40) under G1, G2 or any variant. The largest Z within 8 mm is 2.08 (printed 3.71), and 2.31 at most under the variants. The mean coefficient in the sphere is positive but does not differ from zero (t(20) = 1.58, P = 0.13). With noisy trials kept in the regressor the largest Z is 1.20.

A medial frontal cluster does survive nearby. It has 210 voxels with a peak of Z = 3.18 at (-2, -6, 48), 15.1 mm from the printed peak, and its nearest voxel is 10.4 mm away. By the Harvard-Oxford labels 173 of its voxels are in the juxtapositional lobule and 35 in the anterior cingulate gyrus, the two regions in which the paper's Discussion places its cluster. It is weaker than the printed one and less stable. Under G1 it survives at 2 mm voxels only (V1). It also survives with M2, without late responses, with the second registration, with 22 participants and with sub-13 left out for sub-14, never with a voxel closer than 8.7 mm to the printed peak. It does not survive under G2, with L2 or with noisy trials kept. At Z > 1.96 the cluster around the same peak (1198 voxels) reaches within 8 mm of the printed one. The position rule of the criterion is not met, so the outcome stands, but the EEG regressor is not without effect in the medial frontal cortex.
''')
R('420eb4bc','The RT coefficient is the higher one as built (t(20) = -2.05).','The RT coefficient is the higher one as built, but not significantly (t(20) = -2.05, P = 0.054).')
R('420eb4bc','under the main fit, M2 or L2.','under the main fit, M2, L2 or without late responses.')
R('631634e9','M2 and L2 agree (2.30 and 1.88).','M2, L2 and the variant without late responses agree (2.30, 1.88 and 1.95).')
R('a9d77b60','with the main fit, M2 or L2.','with the main fit, M2, L2 or without late responses.')
R('1f3a1e9a','With M2 and L2 the largest is 1.52.','With M2, L2 and without late responses the largest is 1.52.')
S('7039555d','''
**Result: partially reproduced.** With the product of the convolved regressor and the seed signal (c), one negative cluster survives in vmPFC, 490 voxels with its peak at (2, 24, 0) under model (b) and 596 under (a). The label rests on a part of it. Under (b), 131 of its voxels are subcallosal cortex and 351 carry none of the region labels used; by the atlas's tissue labels 303 are white matter and 52 lateral ventricle. Only 8 of its voxels are in the striatum, and no variant has a striatal cluster.

The coupling is not specific to this region. Under (b)(c) it is one of seven surviving clusters, all negative, and five of the other six have their peaks in the back of the brain (y from -52 to -102).

The vmPFC cluster is there with M2, L2, the whole sphere as seed, without late responses (624 voxels) and with the second registration (191 voxels, at 2 mm voxels only). After deconvolving the seed (d) with participants' own seeds, none survives in either region under the main fit. The seed rests on a sphere (assumption).
''')
R('15ee968c','(P = 0.91 and 0.94).','(P = 0.91 and 0.94). With M2, L2, without late responses and with the second registration no cluster survives there either (largest Z 2.45 left and 2.12 right), and the coefficient in the vmPFC part does not differ from zero (P at least 0.77).')
R('cbb9ca9b','would match less than one.','would match less than one. M2 and L2 give 4, and the second registration and the variant without late responses 5.')
R('0080e75e','The match is lenient.','Without late responses 16 are matched. The match is lenient.')
R('f22c8571','with VD and RT demeaned (G2) it is 12 and 11.','with VD and RT demeaned (G2) it is 12 and 11. M2, L2 and the second registration give 15 and the variant without late responses 16.')
i='811482b7'
R(i,'that the pMFC follows the accumulating EEG signal, is not found, and the claims that build on it fail with it, except that the coupling of the place with vmPFC is found in part.','that the pMFC follows the accumulating EEG signal, is not found at the printed place. A weaker medial frontal cluster survives 10 mm from it, mostly in the juxtapositional lobule, where the paper\'s Discussion places its own. The claims that build on the pMFC cluster fail too, except that a negative coupling of the printed place with vmPFC is found, as one of several negative clusters.')
R(i,"as its first BOLD file is a copy of sub-04's.","as its first BOLD file holds sub-04's recording.")
R(i,"- Electrode names are read from the correlations between channels. Channel 64 follows the model and has no position, so the size of the cluster is uncertain by one.","- Electrode names are an assumption: the first 20 are taken from the usual order of the 10-20 sites and most of the rest are read from the correlations between channels. Channel 64 follows the model and has no position. The size of the cluster is 8 to 11 over the readings and placements tried.")
R(i,'variants without them are shown.','a variant without them is shown for each claim that uses the EEG or fMRI data.')
R(i,'The behavioural, model and EEG claims are shown for five seeds,','The behavioural tests use no random draws. The model and EEG claims are shown for five seeds,')
R(i,'and the EEG map and the coupling for a second seed of the registration.','and the EEG map, the coupling and the maps of value difference, RT and stimulus for a second seed of the registration.')
R(i,'Where the readings differ, the main reading decides, for every claim alike.','Where a criterion lists the readings, a match under any of them counts: the cluster of nine electrodes rests on L2, the model parameters on M2, and the stimulus map on G1. Where the slope windows differ, W2 is adopted as an assumption. Where a criterion does not list M or L, the main fit and electrode (M1, L1) decide.')
R(i,'- The first BOLD run of sub-05 is that of sub-04.','- The first BOLD file of sub-05 holds the first run of sub-04, processed or saved differently: the voxel time series correlate at 0.998, but no value is bitwise equal.')
R(i,'at about 30 s, not at the 25 s the files imply.','at about 30 s, not at the 25 s the files imply (tested in visual and motor voxels).')
R(i,'- Most BOLD headers carry an identity matrix as their sform, and','- 39 of 44 BOLD headers carry an identity matrix as their sform, while the qform fits the voxel sizes in all 44, and')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

def F(p,rs):
    s=open(p).read()
    for a,b in rs: assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
F('entries/pisauro-2017/README.md',[
 ('Problems found: the first BOLD run of sub-05 is a copy of sub-04\'s; both runs of\nsub-14 are about 5 s off their events; the EEG channels have no names and two could not be placed; run 2 of sub-20 is cut short.',
  'Problems found: the first BOLD file of sub-05 holds sub-04\'s\nrecording, processed or saved differently; both runs of sub-14 are about 5 s off their events; 39 of 44 BOLD headers carry\nan identity matrix as their sform, so software that reads the sform first gets a wrong geometry; the EEG channels have no\nnames and two could not be placed; run 2 of sub-20 is cut short; the reward task, the control EEG experiment and the field\nmaps are missing; the dataset has one participant more than the paper analyses and does not say which; 172 responses after\nthe 1.25 s limit are kept unmarked.'),
 ('It takes about 55 minutes on 4 CPUs','It takes about 41 minutes on 4 CPUs'),
 ('A failure to reproduce here may','Three outcomes rest on one of the readings the criterion allows: the cluster of nine electrodes (ten under the other alignment),\nthe model parameters (only the leak is within tolerance when slow simulated trials are kept) and the stimulus map (partial with\ndemeaned regressors). The pMFC claim fails on position: a weaker medial frontal cluster survives, 10 mm from the printed peak.\n\nA failure to reproduce here may')])
F('entries/pisauro-2017/entry.yaml',[('runtime_minutes: 55','runtime_minutes: 41')])
F('entries/pisauro-2017/vbd.py',[('# is an assumption read from the data.','# is an assumption, in part read from the data.')])
E
python3 $TMPDIR/edit_text.py; grep -n $'\u2014\|\\brather\\b' entries/pisauro-2017/*.{py,md,ipynb}; date -u
```

```
Thu Dec 31 22:48:08 UTC 2026
```

**Agent**

Text edits applied cleanly. I'm starting the final full run now and writing the attempt record while it executes; the record isn't among the files the run reads.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/pisauro-2017 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_rec.py <<'E'
import yaml,subprocess
p='attempts/pisauro-2017-01.yaml'; d=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+p],text=True))
O={o['claim']:o for o in d['outcomes']}
def N(c,a,b,key='notes'):
    s=O[c][key]; assert s.count(a)==1,(c,s.count(a),a); O[c][key]=s.replace(a,b)
def AN(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
LATE=next(x for x in O['fig2a-slower-accumulation-slow-trials']['deviations'] if x.startswith('Responses after 1.25'))
for c,o in O.items():
    for i,x in enumerate(o.get('deviations',[])):
        if x.startswith('Assumption, sub-14'):
            if o.get('assumed'):
                o['deviations'][i]=x.replace('largest residual variation of the BOLD signal, clock offset).','largest residual variation of the BOLD signal, clock offset). One statistic points the other way, as the t of RT on value difference is nearer the printed -3.95 without sub-13 (-3.99) than without sub-14 (-4.29).')
                assert 'points the other way' in o['deviations'][i]
            else:
                o['deviations'][i]='The paper does not say which participant of the 22 in the dataset it left out; sub-14 is left out here. The outcome is the same with all 22 and with sub-13 left out in its place, so it does not rest on this choice.'
for c in ('fig1c-centroparietal-cluster','fig1c-cluster-correlation','suppfig1e-best-electrode-correlation'): O[c]['deviations'].append(LATE)
AN('fig1b-accuracy-increases-with-vd','With sub-13 left out for sub-14 15.30.')
AN('fig1b-rt-decreases-with-vd','With sub-13 left out for sub-14 -3.99.')
AN('suppfig2d-mean-rt-value-task','With sub-13 left out for sub-14 773.3 ms.')
AN('methods-lost-trials-rare','With all 22 participants 2.32%, and with sub-13 left out for sub-14 2.42%.')
AN('suppfig1-model-fits-behaviour','With all 22 participants or sub-13 left out for sub-14, accuracy 0.909 to 0.920 and RT 0.948 to 0.965.')
N('supptable2-model-parameters','Partially reproduced under every seed. The likelihood is noisy and flat along k and sigma.','Partially reproduced under every seed, but only by M2, which the criterion lists; M1 alone would give not reproduced. With all 22 participants and with sub-13 left out for sub-14 M2 has 2 of 4 and M1 1 of 4. A median of 33 (M2) or 34 (M1) of the 19,360 parameter sets lie within 2 log units of a participant\'s best, spanning 0.22 in k and 0.015 in sigma.')
AN('suppmethods-leaky-model-lowest-bic','With all 22 participants (leaky 743.9 under M1 and 730.3 under M2, joint outside tolerance) and with sub-13 left out for sub-14 (703.6 and 690.5) the leaky model is lowest too and boundary and core are outside tolerance.')
N('fig1c-centroparietal-cluster','The count of nine rests','Without late responses it is 9 under L2 and 10 under L1, with M1 and M2. The count of nine rests')
AN('fig1c-cluster-correlation','Without late responses 0.657 to 0.668.')
AN('suppfig1e-best-electrode-correlation','Without late responses 0.901 to 0.913.')
c='fig3c-pmfc-tracks-eeg-accumulation'
N(c,'As there is no pMFC cluster, its overlap with the juxtapositional lobule and cingulate cortex cannot be given.','One of the 12 is medial frontal, 210 voxels with a peak of Z = 3.18 at (-2, -6, 48), 15.1 mm from the printed peak and 10.4 mm at its nearest voxel. By Harvard-Oxford label 173 of its voxels are in the juxtapositional lobule and 35 in the anterior cingulate gyrus, the regions in which the paper\'s Discussion places its cluster. It survives V1 only under G1. It is also there with M2 (390 voxels, Z = 3.29), a second registration (231), without late responses (194), with 22 participants (294) and with sub-13 left out for sub-14 (326), at least 8.7 mm from the printed peak each time, and not under G2, with L2 or with noisy trials kept. At Z above 1.96 the cluster around the same peak (1198 voxels) comes within 8 mm of the printed one. The 8 mm rule of the criterion is not met.')
AN('results-pmfc-specific-to-eeg-regressor','Without late responses (a) 0.46, 0.22, -1.73 and (b) 0.92, 0.50, -0.79.')
AN('methods-pmfc-without-vd-rt-regressors','Without late responses the largest Z there is 1.95, with eleven clusters elsewhere.')
AN('suppfig3cd-pmfc-short-and-long-rt','Without late responses (a) 2.35 and 1.50, (b) 2.36 and 1.50.')
AN('suppfig3e-eeg-better-than-boundary','Without late responses t is -0.47 to 0.95.')
c='fig3d-ppi-vmpfc-striatum'
N(c,'and 351 carry none of the labels used.','and 351 carry none of the labels used; by tissue label 303 of the 490 are white matter and 52 lateral ventricle, so the region label rests on a part of the cluster. It is one of seven surviving clusters in (b)(c), and five of the other six have their peaks in the back of the brain.')
N(c,'the whole sphere as seed (660) and','the whole sphere as seed (660), without late responses (624) and')
N(c,'any of the 20 combinations','any of the 24 combinations')
c='results-vmpfc-striatum-modulated-by-vd'
AN(c,'With M2, L2, a second registration and without late responses the largest Z is 2.33 to 2.45 (left) and 1.87 to 2.12 (right), no cluster survives in the striatum or vmPFC, and the coefficient in the vmPFC part of the coupling cluster has p of 0.77 or more.')
O[c]['deviations']=[x.replace('and one for the registration, not five','and two for the registration (the claim\'s and that plus 1000), not five') for x in O[c]['deviations']]
assert any('two for the registration' in x for x in O[c]['deviations'])
AN('supptable1-vd-map','Without late responses 5 match.')
AN('supptable1-rt-map','Without late responses 16 match (G1 V1).')
AN('supptable1-vstim-map','Without late responses 16 match (G1 V1).')
f=d['findings']
def Fi(i,a,b): assert f[i-1]['statement'].count(a)==1,(i,a,f[i-1]['statement']); f[i-1]['statement']=f[i-1]['statement'].replace(a,b)
Fi(1,'over 72,579 voxels, the affines','over 72,579 voxels, but none of their values is bitwise equal, so it is the same recording processed or saved differently and a comparison of checksums will not reveal it. The affines')
Fi(2,'In 40 of the other 41 runs tested','In 40 of the other 41 runs, whose table is in the cell before (tagged sanity),')
Fi(2,'Taking the events as given gives no response in this participant.','With the events taken as given, these voxels show almost no response in this participant; other regions were not tested.')
Fi(4,'Names can be read from the correlations between channels for 62 of them, with left and right partners in neighbouring channels (16 of 20 pairs), but these are not established.','Names for 62 of them were put together here, by assuming the usual 10-20 sites for channels 1 to 20 and reading the rest from the correlations between channels. The fitted sites are left and right partners in 16 of 20 neighbouring pairs, but the names are not established. Among channels 1 to 20 alone the correlations do not fall with distance (r = -0.01).')
Fi(7,'only the qform is right. Software','the qform is set in all 44, its columns have the lengths of the voxel sizes, and the registration to the T1 images and the template worked with it. Software')
Fi(9,'(3 of 4 means within 10% against 1).','(3 of 4 means within 10% against 1 under the claim\'s seed, 2 against 1 under four others).')

r1=d['verifications'][0]
for r in r1['results']:
    if r['claim']=='supptable1-other-eeg-clusters':
        r['reason']='Partially reproduced (weak). '+r['reason']
        r['response']+=' The agreement recorded is with the outcome as changed.'

GEN='No reason specific to this claim is given; the report says "I agree with all 34 outcomes".'
NOMARK='"Seven outcomes list \'Assumption, sub-14…\' but lack `assumed: true`: the three behavioural tests, lost trials, model fit, parameters and BIC."'
SPH='The pMFC region claims and the coupling test a sphere, not the paper\'s region. This is disclosed and cannot be fixed without a cluster.'
V9='The record says that a variant without late responses is shown, but it exists only for the EEG map.'
MARK='No change of outcome. The outcome is shown with all 22 participants and with sub-13 left out for sub-14 and is the same, so it does not rest on the choice. The deviation now says this in place of calling it an assumption, and the outcome is not marked as assumed.'
SLOPE='No change.'
res={
'fig1b-accuracy-increases-with-vd':(NOMARK+' The three behavioural tests are shown to be unaffected.',MARK),
'fig1b-rt-decreases-with-vd':(NOMARK+' The three behavioural tests are shown to be unaffected. The RT t statistic fits better without sub-13 (-3.99) than without sub-14 (-4.29), against -3.95 printed, which the notebook omits.',MARK+' The notebook and the deviations on sub-14 now give the RT statistic that points to sub-13.'),
'suppfig2d-mean-rt-value-task':(NOMARK+' The three behavioural tests are shown to be unaffected.',MARK),
'methods-lost-trials-rare':(NOMARK+' Lost trials cannot plausibly change, as sub-14 has one late response.',MARK+' The share is 2.32% with all 22 and 2.42% without sub-13.'),
'suppfig1-model-fits-behaviour':(NOMARK+' For model fit, parameters and BIC no variant is shown.',MARK),
'supptable2-model-parameters':('"Partially" holds only under M2. The declared main reading, M1, has 1 of 4 means within tolerance, which is not reproduced. The criterion allows M2, but neither the conclusion nor the record says the outcome depends on it. No output shows the likelihood surface. '+NOMARK+' For model fit, parameters and BIC no variant is shown.','No change of outcome. The conclusion, the summary, the README and the record now say that it rests on M2. The sentence on the likelihood is replaced by a measure of how many parameter sets fit about as well and how far they spread. '+MARK.replace('No change of outcome. ','')),
'suppmethods-leaky-model-lowest-bic':(NOMARK+' For model fit, parameters and BIC no variant is shown.',MARK),
'fig1c-centroparietal-cluster':('Reproduced under L2 only. The main reading, L1, gives ten electrodes. The record says so. Cell 42 gives 8 to 11 across readings and placements, where the summary says that the size is uncertain by one. There is no late-response variant for the cluster.','No change of outcome. The summary gives 8 to 11, and the conclusion says at its start that the outcome holds under L2 only. A variant without late responses is added (nine under L2, ten under L1).'),
'fig1c-cluster-correlation':(GEN+' On round-1 point B8, there are no late-response variants for the cluster and electrode correlation claims.','No change of outcome. The variant is added (0.657 to 0.668).'),
'suppfig1e-best-electrode-correlation':(GEN+' On round-1 point B8, there are no late-response variants for the cluster and electrode correlation claims.','No change of outcome. The variant is added (0.901 to 0.913).'),
'fig2ab-rt-modulation-larger-than-vd':('It rests on adopting W2, which is stated and marked. The Peer Review File supports W2. With one common window the direction holds (6.99 against 0.52; 2.06 against 0.49, P = 0.11; cell 59).','No change. This settles the disagreement of round 1. The sentence of the summary that the main reading decides for every claim alike is corrected and names W2.'),
'fig2ab-common-boundary':('Reproduced, very fragile. Under the claim\'s seed both readings hold for both splits. Easy against hard at the response fails with M2 and for three of four other seeds (cell 62). The outcome depends on the "claim\'s own seed" rule. "I do not have `docs/protocol.md` and cannot confirm that rule."','No change. The rule is in docs/protocol.md, Author, step 3, "The outcome is the one under the claim\'s own seed". The outcome stays marked as seed sensitive.'),
'suppfig3a-slopes-weakly-predict-rt':('Agree, partially. The criterion\'s own readings all miss under the main fit and all five seeds (cells 70, 83).','No change. This settles the disagreement of round 1.'),
'suppfig3b-no-serial-autocorrelation':('Agree, not reproduced. 0.0226 is above 0.0209, and the criterion has no partial outcome (cell 76).','No change. This settles the disagreement of round 1.'),
'fig3c-pmfc-tracks-eeg-accumulation':('"Not reproduced" stands under the 8 mm rule. One of the 12 clusters elsewhere is a medial frontal cluster at (-2, -6, 48), with 210 voxels and Z = 3.18 (cell 96). It survives V1 only. Its peak is about 15 mm from the printed peak, in or near the supplementary motor area, where the paper\'s Discussion places its cluster. At Z > 1.96 a cluster of 1198 voxels with the same peak Z comes within 8 mm of the printed peak. The conclusion, and the Summary\'s "is not found", should mention this cluster. The overlap could be answered for it, since the atlas is loaded.','No change of outcome. The conclusion, the summary, the README and the notes now describe the cluster, with its distance from the printed peak, its overlap with the juxtapositional lobule (173 voxels) and the anterior cingulate gyrus (35), and whether it survives in each variant.'),
'supptable1-other-eeg-clusters':('Partial is right (G2 V1: 118 voxels, Z = 3.25, no negative cluster; cell 99). It rests on leaving noisy trials out, which is stated. In the record of round 1 "(weak)" is dropped, and `agrees: true` refers to the present outcome, though in round 1 the author had "not reproduced".','No change of outcome. "(weak)" is put back in the reason of round 1, and its response says to which outcome the agreement refers.'),
'results-pmfc-specific-to-eeg-regressor':('In "The RT coefficient is the higher one as built (t(20) = -2.05)" P = 0.054 is omitted, so the difference is not significant (cell 103). '+V9+' '+SPH,'No change of outcome. The P value is added and the sentence says that the difference is not significant. The variant is added.'),
'methods-pmfc-without-vd-rt-regressors':(V9,'No change of outcome. The variant is added.'),
'suppfig3cd-pmfc-short-and-long-rt':(V9+' '+SPH,'No change of outcome. The variant is added.'),
'suppfig3e-eeg-better-than-boundary':(V9+' '+SPH,'No change of outcome. The variant is added.'),
'fig3d-ppi-vmpfc-striatum':('Partial is right. The region label rests on 131 of 490 voxels (cell 117). The vmPFC cluster is one of seven surviving negative clusters in model (b)(c), several of them posterior; the conclusion does not say so. "As it extends into white matter" is not shown, as no tissue map was used. In 13 of 21 participants the coupling seed is the whole sphere. '+V9,'No change of outcome. The conclusion says that the cluster is one of seven and that its label rests on a part of it. The atlas\'s tissue labels are added (303 of the 490 voxels are white matter). The variant without late responses is added and has the same cluster (624 voxels).'),
'results-vmpfc-striatum-modulated-by-vd':('The deviations say "M2 and L2 are shown". Cell 120 shows neither. '+V9,'No change of outcome. M2, L2, the variant without late responses and the second registration are added to the cell.'),
'supptable1-vd-map':(V9,'No change of outcome. The variant is added (5 of 13).'),
'supptable1-rt-map':('Partial by the count, but weak. Chance alone gives 13.8 matches, against 13 needed (cell 128). '+V9,'No change of outcome. The conclusion already sets the count against chance. The variant is added (16 of 25).'),
'supptable1-vstim-map':(V9,'No change of outcome. The variant is added (16 of 16).'),
}
r2=dict(date='2026-12-31',kind='agent',by=r1['by'],reviewed='''Round 2: the full executed notebook of the first revision, the helper module, the claims file, the attempt record, the README and the paper, without docs/protocol.md. The verifier agreed with all 34 outcomes and rechecked passages of the claims file without finding a misreading, so no question is asked of a reader. No outcome is changed or proposed for a change. Cell numbers are those of that notebook and still hold, as no cell was added. Of the sentences the outputs did not support, these bear on several claims. The notebook said that the main reading decides for every claim alike, which is false for the cluster of nine electrodes (L2), the model parameters (M2) and the RT against difficulty claim (W2); the text now says how readings are used. The record said for nine fMRI claims that a variant without late responses is shown, which was not so; it is now run for every model, map and the coupling. The choice of sub-14 was not marked as an assumption on seven outcomes; variants of the sample are added and the outcomes do not depend on it. Also corrected are the run time and the missing sform fault in the README, the statement that the behavioural tests are shown for five seeds, the unmeasured difference between the templates, and findings 4, 7 and 9, whose wording went beyond the outputs. To keep the run under an hour the model fit counts simulated decisions in a table in place of searching sorted lists; the likelihoods were compared with those of the old code on part of the grid while preparing, not in the notebook, and were identical, and every number printed before is unchanged.''',results=[],findings=[])
for o in d['outcomes']:
    c=o['claim']; a,b=res.get(c,(GEN,'No change.'))
    r2['results'].append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=a,response=b))
r2['findings']=[
 dict(finding=1,agrees=True,reason='`critical` is right. One recording is deposited under two subjects and nothing in the files shows it. Bitwise equal values are 0.0%, so this is the same recording processed or saved differently, not an identical file. The finding should say so, because a checksum comparison will not reveal it.',response='The finding says so.'),
 dict(finding=2,agrees=True,reason='`critical` is right. The signals are on different clocks and nothing in the files shows it. "40 of the other 41 runs" comes from cell 87, which the finding does not name. "Gives no response in this participant" is slightly too broad, as it was tested only in visual and motor voxels.',response='The statement is limited to the voxels tested. It says where the table of the other runs is, and its own cell now prints the count.')]
d['verifications'].append(r2)
assert set(res)<=set(O)
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/edit_rec.py; git diff --stat; grep -n $'\u2014\|\\brather\\b' attempts/pisauro-2017-01.yaml; grep -n '"finding"' -B3 -A25 schemas/attempt.schema.json | head -50; date -u
```

```
Thu Dec 31 22:48:18 UTC 2026
Installed kernelspec registry-pisauro-2017 in executed/pisauro-2017/.venv/share/jupyter/kernels/registry-pisauro-2017
0 error(s)
pass  reproduce_pisauro_2017.ipynb  (2428 s)
Thu Dec 31 23:29:06 UTC 2026
```

```
attempts/pisauro-2017-01.yaml                     | 515 +++++++++++++++++++---
 entries/pisauro-2017/README.md                    |  14 +-
 entries/pisauro-2017/entry.yaml                   |   2 +-
 entries/pisauro-2017/reproduce_pisauro_2017.ipynb | 203 ++++++---
 entries/pisauro-2017/vbd.py                       |  91 ++--
 5 files changed, 646 insertions(+), 179 deletions(-)
470-              "type": "object",
471-              "additionalProperties": false,
472-              "required": [
473:                "finding",
474-                "agrees"
475-              ],
476-              "properties": {
477:                "finding": {
478-                  "description": "The finding's number in this record's `findings`, from 1.",
479-                  "type": "integer",
480-                  "minimum": 1
481-                },
482-                "agrees": {
483-                  "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
[... 37 more lines not kept]
```

**Agent**

The final run passed in 40 minutes. Last checks: the entry check against the new record, the final outputs against the earlier run, and every new number I quoted.

**Agent calls Bash**

```bash
date -u; (python tools/entry.py check entries/pisauro-2017 | tail -5; python tools/entry.py all entries/pisauro-2017 | tail -4) &
python3 $TMPDIR/diff.py > $TMPDIR/d2.txt; grep -v "^+\|^####" $TMPDIR/d2.txt | grep -v "seed +\|voxels, peak\|other fits" 
for k in "173, 'anterior cingulate gyrus': 35" "nearest voxel 8.7 mm" "390 voxels, Z = 3.29" "'white matter': 303" "624 voxels" "2.32%" "median 33 of 19360" "'leaky': 730.3" "whole brain|'no late responses': 16" "right 2.12" "p = 0.769" "in 40 (visual" "44 of 44 files" "r = 0.668" "r = 0.913" "t(20) = -1.73"; do printf '%s: ' "$k"; grep -cF -- "$k" $TMPDIR/d2.txt; done
python3 - <<'E'
import yaml,json,re
d=yaml.safe_load(open('attempts/pisauro-2017-01.yaml')); h=yaml.safe_load(__import__('subprocess').check_output(['git','show','HEAD:attempts/pisauro-2017-01.yaml'],text=True))
print('outcomes unchanged',[(o['claim'],o['outcome']) for o in d['outcomes']]==[(o['claim'],o['outcome']) for o in h['outcomes']],'findings',len(d['findings'])==len(h['findings']))
print([ (len(v['results']),len(v.get('findings',[]))) for v in d['verifications']], [c for c in ('kind','severity') if [f.get(c) for f in d['findings']]!=[f.get(c) for f in h['findings']]])
nb=json.load(open('executed/pisauro-2017/reproduce_pisauro_2017.ipynb')); print('errors',sum(o['output_type']=='error' for c in nb['cells'] for o in c.get('outputs',[])))
print([''.join(o.get('text','')) [-40:] for o in nb['cells'][131]['outputs']][-1])
E
wait; git status --short | grep -v "^??"; date -u
```

```
Thu Dec 31 23:29:21 UTC 2026



















[... 34 more lines not kept]
```

**Agent**

The round-2 revision of `pisauro-2017-01` is finished. **No outcome changed and none is proposed for change**, so there is nothing for a third round to review. The final run passes in 40 minutes with 0 check errors. Nothing is committed.

## Outcomes
The verifier agreed with all 34 outcomes: 14 reproduced, 7 partially reproduced, 9 not reproduced and 4 blocked. Every number in the earlier run is unchanged.

## Added
- **Medial frontal cluster (pMFC claim):**
  - It has 210 voxels, Z = 3.18, and 173 of them are in the juxtapositional lobule, where the paper places its cluster.
  - Its nearest voxel is 10.4 mm from the printed peak, and 8.7 mm at best in any variant. The 8 mm rule is still not met, so the claim stays not reproduced.
- **Late responses:** a variant without them now exists for the nine fMRI claims that lacked it, and for the electrode cluster and its two correlation claims.
- **Participant left out:** lost trials, model fit, parameters and BIC are now also shown with all 22 participants and with sub-13 left out instead of sub-14. The outcomes are the same.
- **vmPFC and striatum by value difference:** M2, L2, no late responses and a second registration are now shown.
- **Smaller outputs:** white matter counts for the coupling cluster, a measure of how loosely the likelihood fixes the parameters, and a check of the image headers' qform.

## Corrected
- **How readings decide:** the text no longer says the main reading decides every claim. The model parameters rest on M2, the nine-electrode cluster on L2, and the RT against difficulty claim on W2.
- **Coupling:** the conclusion now says the vmPFC cluster is one of seven negative clusters.
- **Other wording:** the remaining unsupported sentences, the README and five findings are fixed. Both `critical` ratings stand, as the verifier agreed.
- **Run time:** the last run took 62 minutes, over the limit of 60. I sped up the model fit; on the parts of the grid I compared, the likelihoods were identical to the old code's.

## Not done, and why
- **Seven outcomes not marked `assumed`:** the verifier noted the mark was missing. The new variants show these outcomes do not depend on leaving out sub-14, so I reworded the deviation instead.
- **Sphere in place of the pMFC cluster:** this limit remains, because no cluster survives at the printed place.
- **Five seeds for the fMRI claims:** still not run; the record gives the time limit as the reason.
- **Question for a reader:** none added, as the verifier found no misreading in the claims file.

## End of run

28 turns, 98 minutes, $3.77 at API prices, result: success.
