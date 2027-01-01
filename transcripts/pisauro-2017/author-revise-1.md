# pisauro-2017 · author-revise-1 · run 52995751057

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/pisauro-2017/verifier-1-report.md; ls -la . entries/pisauro-2017 transcripts/pisauro-2017 questions paper entries/pisauro-2017/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/42bed8df-aeec-43cc-b210-d25f8be9aaab/tool-results/bqn7hhncd.txt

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
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/42bed8df-aeec-43cc-b210-d25f8be9aaab/tool-results/bc9bxi0je.txt

Preview (first 2KB):
Thu Dec 31 16:24:15 UTC 2026
## A. Outcomes

The claims file has 34 claims: 30 tested and 4 blocked. My outcomes are 13 reproduced, 9 partially reproduced, 8 not reproduced and 4 blocked. Cell numbers are 0-based.

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-accuracy-increases-with-vd | reproduced | t(20) = 15.66, 21 of 21 positive. With RT up to 1.25 s it is 16.72. Both are within 15.7 ± 1.57 (cell 17). |
| fig1b-rt-decreases-with-vd | reproduced | t(20) = -4.29 on all trials, or -3.75 with late responses removed. Both are within ± 0.395 (cell 19). |
| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms, s.e.m. 20.2; 760.8 ms with late responses removed (cell 21). |
| methods-lost-trials-rare | not_reproduced | 203 of 8399 trials (2.42%) have no response within 1.25 s, against a bound of 1% (cell 23). Only the narrower count of onsets with no kept response (0.38%) is below 1%. |
| suppfig1-model-fits-behaviour | reproduced | M1: accuracy r = 0.916, RT r = 0.951. All seeds and M2 are within tolerance (cell 25). |
| supptable2-model-parameters | partially_reproduced | M2 has 2 or 3 of 4 means within tolerance, depending on seed. M1 has 1 of 4. Sigma is always too high (cell 28). |
| suppmethods-leaky-model-lowest-bic | partially_reproduced | The leaky model is lowest in every run (694 to 717). Boundary (848 to 1049) and core (1153 to 4928) are far outside tolerance (cell 30). |
| fig1c-centroparietal-cluster | reproduced | One positive cluster of nine under M1 L2 (P1 and P2) and M2 P2 L2. L1 gives 10. This depends on an inferred montage (B1) and an unplaced significant channel (B2). |
| fig1c-cluster-correlation | reproduced | r = 0.653 to 0.670 in all readings, p < 1e-60 (cell 37). The spread is 0.32, against the paper's 0.15. 
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/pisauro-2017/verifier-1-report.md"
}
```

```
1	## A. Outcomes
2	
3	The claims file has 34 claims: 30 tested and 4 blocked. My outcomes are 13 reproduced, 9 partially reproduced, 8 not reproduced and 4 blocked. Cell numbers are 0-based.
4	
5	| Claim | My outcome | Reason |
6	|---|---|---|
7	| fig1b-accuracy-increases-with-vd | reproduced | t(20) = 15.66, 21 of 21 positive. With RT up to 1.25 s it is 16.72. Both are within 15.7 ± 1.57 (cell 17). |
8	| fig1b-rt-decreases-with-vd | reproduced | t(20) = -4.29 on all trials, or -3.75 with late responses removed. Both are within ± 0.395 (cell 19). |
9	| suppfig2d-mean-rt-value-task | reproduced | 771.9 ms, s.e.m. 20.2; 760.8 ms with late responses removed (cell 21). |
10	| methods-lost-trials-rare | not_reproduced | 203 of 8399 trials (2.42%) have no response within 1.25 s, against a bound of 1% (cell 23). Only the narrower count of onsets with no kept response (0.38%) is below 1%. |
11	| suppfig1-model-fits-behaviour | reproduced | M1: accuracy r = 0.916, RT r = 0.951. All seeds and M2 are within tolerance (cell 25). |
12	| supptable2-model-parameters | partially_reproduced | M2 has 2 or 3 of 4 means within tolerance, depending on seed. M1 has 1 of 4. Sigma is always too high (cell 28). |
13	| suppmethods-leaky-model-lowest-bic | partially_reproduced | The leaky model is lowest in every run (694 to 717). Boundary (848 to 1049) and core (1153 to 4928) are far outside tolerance (cell 30). |
14	| fig1c-centroparietal-cluster | reproduced | One positive cluster of nine under M1 L2 (P1 and P2) and M2 P2 L2. L1 gives 10. This depends on an inferred montage (B1) and an unplaced significant channel (B2). |
15	| fig1c-cluster-correlation | reproduced | r = 0.653 to 0.670 in all readings, p < 1e-60 (cell 37). The spread is 0.32, against the paper's 0.15. |
16	| suppfig1e-best-electrode-correlation | reproduced | r = 0.899 to 0.912 (cell 39). Taking the best of 10 random electrodes already gives 0.828, so the value is weak evidence. |
17	| fig2a-slower-accumulation-slow-trials
[... 77 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
git status --short | head; ls -la entries/pisauro-2017 entries/pisauro-2017/* transcripts/pisauro-2017 questions paper | head -120; wc -c entries/pisauro-2017/*; nproc; free -g; df -h .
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
-rw-r--r-- 1 runner runner   3706 Dec 31 16:03 entries/pisauro-2017/README.md
-rw-r--r-- 1 runner runner    941 Dec 31 16:03 entries/pisauro-2017/entry.yaml
-rw-r--r-- 1 runner runner  99436 Dec 31 16:03 entries/pisauro-2017/reproduce_pisauro_2017.ipynb
-rw-r--r-- 1 runner runner     60 Dec 31 16:03 entries/pisauro-2017/requirements.in
-rw-r--r-- 1 runner runner 113648 Dec 31 16:03 entries/pisauro-2017/requirements.lock.txt
-rw-r--r-- 1 runner runner  48792 Dec 31 16:03 entries/pisauro-2017/vbd.py

entries/pisauro-2017:
total 308
drwxr-xr-x   2 runner runner   4096 Dec 31 16:03 .
[... 123 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/pisauro-2017/vbd.py",
 "allow_large": true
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
10	import io
11	import json
12	import time
13	import urllib.request
14	import zlib
15	
16	import numba as nb
17	import nibabel as nib
18	import numpy as np
19	import pandas as pd
20	import scipy.io
[... 1024 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/pisauro-2017 transcripts/pisauro-2017 questions/pisauro-2017.yaml attempts/pisauro* claims/pisauro* papers/*/pisauro* ; cat entries/pisauro-2017/entry.yaml entries/pisauro-2017/requirements.in entries/pisauro-2017/README.md; wc attempts/pisauro* claims/pisauro*; python3 -c "import nbformat; print(nbformat)"; ls ~/.cache $TMPDIR; which python uv
```

```
ls: cannot access 'questions/pisauro-2017.yaml': No such file or directory
-rw-r--r-- 1 runner runner 52508 Dec 31 16:03 attempts/pisauro-2017-01.yaml
-rw-r--r-- 1 runner runner 59274 Dec 31 16:02 claims/pisauro-2017.yaml
-rw-r--r-- 1 runner runner   293 Dec 31 16:02 papers/datasets/pisauro-2017.yaml

executed/pisauro-2017:
total 680
drwxr-xr-x 3 runner runner   4096 Dec 31 15:42 .
drwxr-xr-x 3 runner runner   4096 Dec 31 16:24 ..
-rw-r--r-- 1 runner runner    319 Dec 31 15:42 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 15:11 .venv
-rw-r--r-- 1 runner runner 671831 Dec 31 15:42 reproduce_pisauro_2017.ipynb
-rw-r--r-- 1 runner runner    173 Dec 31 15:42 result.json

transcripts/pisauro-2017:
total 560
drwxr-xr-x   2 runner runner   4096 Dec 31 16:03 .
drwxr-xr-x 728 runner runner  24576 Dec 31 16:03 ..
-rw-r--r--   1 runner runner   7383 Dec 31 16:03 author-report.md
-rw-r--r--   1 runner runner 347386 Dec 31 16:03 author.md
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; echo $TMPDIR; cat executed/pisauro-2017/result.json executed/pisauro-2017/.clean-run.json; python3 - <<'E'
import nbformat,os
nb=nbformat.read('executed/pisauro-2017/reproduce_pisauro_2017.ipynb',4)
o=[]
for i,c in enumerate(nb.cells):
    t=c.metadata.get('tags',[]); ex=c.metadata.get('execution',{})
    dur=''
    if ex.get('iopub.execute_input') and ex.get('shell.execute_reply'):
        import datetime as D
        f=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
        dur=(f(ex['shell.execute_reply'])-f(ex['iopub.execute_input'])).total_seconds()
    o.append(f"\n===== [{i}] {c.cell_type} {t} {dur} id={c.get('id')}\n{c.source}")
    for x in c.get('outputs',[]):
        if x.output_type=='stream': o.append('--- out\n'+x.text)
        elif 'data' in x: o.append('--- data '+','.join(x.data)+'\n'+(x.data.get('text/plain','') if 'image/png' not in x.data else ''))
s='\n'.join(o); open(os.environ['TMPDIR']+'/w/nb.txt','w').write(s); print(len(s), s.count('\n'))
E
grep -n "=====" $TMPDIR/w/nb.txt
```

**Agent calls Bash**

```bash
cat attempts/pisauro-2017-01.yaml | head -c 30000
```

```
/tmp/claude-1001
{
 "entry": "pisauro-2017",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_pisauro_2017.ipynb",
   "ok": true,
   "seconds": 1867,
   "error": null
  }
 ]
}
{
 "entry": "pisauro-2017",
 "hash": "a0329a3ead21d2f5dc291269745c2f48ee593f18fabf2493746af1827ef5a6a8",
 "finished": 1798731769,
 "results": [
  {
   "notebook": "reproduce_pisauro_2017.ipynb",
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 attempts/pisauro-2017-01.yaml; cat transcripts/pisauro-2017/author-report.md
```

```
schema_version: 3
id: pisauro-2017-01
datasets:
- archive: openneuro
  id: ds002734
  version: 1.0.2
  doi: 10.18112/openneuro.ds002734.v1.0.2
  relation: primary
paper: doi:10.1038/ncomms15808
date: 2026-12-31
entry: pisauro-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 451 more lines not kept]
```

```
usual channel order of a
    64 channel MR cap is used, which the correlations between channels support (39 of 42 within 22 degrees).
  - ANTs SyN stands in for FNIRT, and the prewhitened run model, fixed effects and mixed effects model
    are written in vbd.py after FILM and FLAME 1. No B0 unwarping, as the field maps are not in the dataset.
  - sub-05 enters with run 2 only, as its first BOLD file is a copy of sub-04 run 1.
  - The fMRI analyses use one seed for the model fit and the registration, not five, as each repeat takes
    about 20 minutes on 4 CPUs; the M2 and L2 variants change nDT and electrodes instead. Development
    runs with other registration seeds are not part of the notebook.
  assumed: true
- claim: methods-pmfc-without-vd-rt-regressors
  outcome: not_reproduced
  notebook: reproduce_pisauro_2017.ipynb
  output: claim:methods-pmfc-without-vd-rt-regressors
  notes: With two regressors the largest Z within 8 mm of the peak is 1.04 (1.20 in the full model). In
    V1 three positive clusters and one negative survive elsewhere; in V2 none does.
  deviations:
  - Assumption, sub-14 is taken as the participant of the 22 that the paper left out (rows of Supplementary
    Table 2, printed mean RT and s.e.m., largest residual variation of the BOLD signal, clock offset).
  - Assumption, the main reading for the model fit and electrode that feed this claim is M1 (no limit
    on simulated RTs is mentioned in Methods, Sequential sampling modelling), P1 and L1 (100 ms motor
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,50p $TMPDIR/w/nb.txt; sed -n 205,840p $TMPDIR/w/nb.txt | cut -c1-900 | head -c 29500
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/42bed8df-aeec-43cc-b210-d25f8be9aaab/tool-results/byieomc4m.txt

Preview (first 2KB):
===== [0] markdown []  id=b80fc154
# Evidence accumulation in value-based decisions (Pisauro et al. 2017)

Paper. Pisauro, Fouragnan, Retzler and Philiastides (2017), Nat. Commun. 8, 15808, doi:10.1038/ncomms15808.

Dataset. OPENNEURO:ds002734, snapshot 1.0.2 (doi:10.18112/openneuro.ds002734.v1.0.2). The paper cites no dataset. The snapshots are 1.0.0, 1.0.1 and 1.0.2; the last is the newest, and its change log names only edits of the README after 1.0.0. The next cell prints the `id` (checksum) of each file read. Files are read from the versioned address the snapshot gives and held in memory.

Claims. `claims/pisauro-2017.yaml`, written from the version of record (PubMed Central), the Supplementary Information and the Peer Review File. No code is public. The readings named M1, M2, P1, P2, L1, L2, W1, W2, G1, G2, V1 and V2 are those of its opening comment.

Main reading. Where a later analysis needs one model fit and one electrode per participant, the main reading is M1 (slow simulated trials kept, as the Methods name no limit), P1 (error trials flipped) and L1 (model decision 100 ms before the response, the motor time the Methods fix). M2 and L2 are shown beside it.

| Claim | Tested |
|---|---|
| `fig1b-accuracy-increases-with-vd`: Accuracy rises with value difference (t = 15.7) | yes |
| `fig1b-rt-decreases-with-vd`: RT falls with value difference (t = -3.95) | yes |
| `suppfig2d-mean-rt-value-task`: Mean RT 772 ms | yes |
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,1080p $TMPDIR/w/nb.txt | cut -c1-1200 | head -c 29800
```

```
clock("five seeds")
B, rt_m, ac_m, prof, _, _ = FITS[0, 0]
print("M1, claim's seed, mean by value difference: RT data", (emp(D21, "rt").mean(0) / 1000).round(3), "model", rt_m.mean(0).round(3), "s; accuracy data", emp(D21, "corr").mean(0).round(3), "model", ac_m.mean(0).round(3))
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
for a, y, mod, sc, lab in ((ax[0], "rt", rt_m, 1000, "RT (s)"), (ax[1], "corr", ac_m, 1, "accuracy")):
    e = emp(D21, y) / sc
    a.errorbar([1, 2, 3, 4], e.mean(0), e.std(0, ddof=1) / np.sqrt(21), fmt="o", color="tab:red", label="data"); a.plot([1, 2, 3, 4], mod.mean(0), "kx", label="model M1")
    a.set(xlabel="value difference", ylabel=lab); a.legend()
ax[2].plot(np.arange(-1250, 1), prof[:, 0].T, color="0.7", lw=0.6); ax[2].plot(np.arange(-1250, 1), prof[:, 0].mean(0), "k"); ax[2].set(xlabel="ms from the model's decision", ylabel="model EA (P1)")
plt.tight_layout(); plt.show()
--- out
seed +0 M1: accuracy r = 0.916 (p = 3e-34), RT r = 0.951 (p = 1e-43), n = 84

--- out
seed +0 M2: accuracy r = 0.912 (p = 2e-33), RT r = 0.968 (p = 6e-51), n = 84

--- out
seed +1000 M1: accuracy r = 0.907 (p = 2e-32), RT r = 0.949 (p = 6e-43), n = 84

--- out
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1066,1390p $TMPDIR/w/nb.txt | cut -c1-1500 | head -c 29800
```

```
===== [60] markdown []  id=7d958ed2
**Result: reproduced under W2, the window adopted.** The fast minus slow difference exceeds the easy minus hard one by 4.6 in the decision window (P < 0.001, all seeds). In the fixed window the two are the same (difference -0.04, P = 0.97). W2 is adopted because the Peer Review File says the fixed window is now used only for the comparison with the model (assumption).

===== [61] markdown []  id=54125693
### fig2ab-common-boundary

> Accumulation activity approaches a common level at the time of decision for fast and slow trials and for easy and hard trials.

Results, Model-based EEG reveals process of EA, paragraph 3; Figure 2a and 2b. Quote: "slower accumulation in more difficult trials) while approaching a common boundary at time of decision"

===== [62] code ['claim:fig2ab-common-boundary'] 0.00267 id=4e4adfcb
for v in VAR:
    for a, b in (("fast", "slow"), ("easy", "hard")):
        df = CO[v][a][0].mean(0) - CO[v][b][0].mean(0); w = np.abs(df[vbd.WIN])
        print(f"{v}, {a} against {b}: |difference| at the response {abs(df[vbd.EPOCH == 0][0]):.3f}, 50 ms around -100 ms {abs(df[np.abs(vbd.EPOCH + 100) <= 25].mean()):.3f}; "
              f"largest between -600 and -100 ms {w.max():.3f} at {vbd.EPOCH[vbd.WIN][w.argmax()]} ms")
--- out
main (M1 P1 L1), fast against slow: |difference| at the response 0.581, 50 ms around -100 ms 0.217; largest between -600 and -100 ms 1.626 at -328 ms
main (M1 P1 L1), easy against hard: |difference| at the response 0.289, 50 ms around -100 ms 0.091; largest between -600 and -100 ms 0.325 at -312 ms
M2, fast against slow: |difference| at the response 0.608, 50 ms around -100 ms 0.177; largest between -600 and -100 ms 1.629 at -324 ms
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1387,1765p $TMPDIR/w/nb.txt | cut -c1-1500 | head -c 29900
```

```
===== [85] code ['sanity'] 2.441624 id=5ddd30bd
# Do BOLD and events share a clock? Variance of visual and left motor voxels explained by the onsets, for each number of
# dropped volumes. The files say 10 (events.tsv onsets are tstim - t0 - 25 s).
drops = np.arange(-6, 23); lock = {}
for (s, r) in vols:
    lock[s, r] = vbd.lock_scan(FM[s]["series"][r][0], tables[s][tables[s].run == r], drops * vbd.TR)
rows = [(f"sub-{s} run {r}", int(drops[v.argmax()]), round(v.max(), 3), round(v[drops == 10][0], 3), round(np.median(v), 3)) for (s, r), v in lock.items()]
lt = pd.DataFrame(rows, columns=["run", "best_drop", "R2_best", "R2_at_10", "R2_median"])
print(lt.to_string(index=False)); print("\nbest at 9 to 11 volumes:", int(lt.best_drop.between(9, 11).sum()), "of", len(lt), "; elsewhere:", lt[~lt.best_drop.between(9, 11)].run.tolist())
--- out
         run  best_drop  R2_best  R2_at_10  R2_median
sub-02 run 1         10    0.112     0.112      0.008
sub-02 run 2         10    0.096     0.096      0.008
sub-03 run 1         10    0.138     0.138      0.010
sub-03 run 2          9    0.056     0.046      0.007
sub-04 run 1         10    0.137     0.137      0.009
sub-04 run 2         10    0.181     0.181      0.005
sub-05 run 2         10    0.053     0.053      0.007
sub-06 run 1          9    0.026     0.023      0.008
sub-06 run 2          9    0.077     0.035      0.008
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1720,2160p $TMPDIR/w/nb.txt | cut -c1-1800 | head -c 29900
```

```
for sc, l2 in (("", "(d) as built"), ("_sc", "(e) same height")):
        q = roi_betas(m + sc); t = stats.ttest_rel(q[:, 0], q[:, 4]); print(f"{lab}, {l2}: EEG {q[:, 0].mean():.2f}, boundary {q[:, 4].mean():.2f}, t(20) = {t.statistic:.2f}, p = {t.pvalue:.2f}")
    print("   max Z of the boundary regressor within 8 mm of the pMFC peak:", round(at(zmap(m, 4), PMFC)[0], 2))
--- out
(a) at stimulus onset, (d) as built: EEG 1.32, boundary 0.72, t(20) = 0.13, p = 0.89
(a) at stimulus onset, (e) same height: EEG 3.21, boundary 6.77, t(20) = -0.37, p = 0.72

--- out
   max Z of the boundary regressor within 8 mm of the pMFC peak: 1.97
(b) at the response, (d) as built: EEG 1.28, boundary 0.75, t(20) = 0.12, p = 0.91
(b) at the response, (e) same height: EEG 3.02, boundary 6.22, t(20) = -0.36, p = 0.73

--- out
   max Z of the boundary regressor within 8 mm of the pMFC peak: 2.1
(c) over the window, (d) as built: EEG 0.88, boundary 1.72, t(20) = -0.17, p = 0.87
(c) over the window, (e) same height: EEG 2.59, boundary 7.74, t(20) = -0.51, p = 0.61

--- out
   max Z of the boundary regressor within 8 mm of the pMFC peak: 2.12

[... 414 more lines not kept]
```

**Agent**

Read the report, the notebook and the record. Next I'm checking the criteria of the disputed claims.

**Agent calls Bash**

```bash
date -u; sed -n 1,150p claims/pisauro-2017.yaml
```

```
Thu Dec 31 16:24:40 UTC 2026
# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
# Nat. Commun. 8, 15808.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
# File, used only where it settles a method the paper leaves unclear, and cited there. The
# flattened text drops the equations and the main figures. Equation 1 was read from the
# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
# from the images of the open-access article (PMC and nature.com).
#
# Code: none is linked. The paper says that data and code are available from the corresponding
# author upon request. No code was read, so no choice below is settled by code.
#
# Not seen: the dataset's data and files. Its archive title is "Evidence Accumulation in
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/pisauro-2017.yaml'))
want="methods-lost-trials-rare supptable2-model-parameters fig1c-centroparietal-cluster fig2a-slower-accumulation-slow-trials fig2ab-rt-modulation-larger-than-vd fig2ab-common-boundary fig2c-slope-predicts-accuracy suppfig3a-slopes-weakly-predict-rt suppfig3a-short-long-rt-slopes suppfig3b-no-serial-autocorrelation suppfig3b-slopes-independent-of-alpha fig3c-pmfc-tracks-eeg-accumulation supptable1-other-eeg-clusters fig3d-ppi-vmpfc-striatum results-vmpfc-striatum-modulated-by-vd supptable1-rt-map supptable1-vstim-map".split()
for c in d['claims']:
    if c['id'] in want: print('##',c['id'],'\nEXP',c.get('expected'),'\nCRIT',c.get('criterion'),'\n')
E
```

```
## methods-lost-trials-rare 
EXP None 
CRIT The number of trials without a response within 1.25 s of stimulus onset divided by all trials presented, pooled over the 21 participants ("of all trials"). Reproduced when it is below 1%; the bound is the paper's. 

## supptable2-model-parameters 
EXP [{'quantity': 'mean lambda over participants', 'value': 4.69, 'tolerance': 0.469}, {'quantity': 'mean k over participants', 'value': 0.2, 'tolerance': 0.02}, {'quantity': "mean sigma over participants (0.0146 from the table's 21 rows, printed as 0.01)", 'value': 0.0146, 'tolerance': 0.00146}, {'quantity': 'mean non-decision time over participants', 'value': 0.29, 'tolerance': 0.029, 'unit': 's'}] 
CRIT MODEL as in the opening comment, with readings M1 and M2. The mean over the 21 participants of each best-fitting parameter. The printed mean of sigma (0.01) is rounded to one digit, so the mean of the 21 printed rows is used. Reproduced when all four means are within tolerance under one reading; partially reproduced when two or three are. 

## fig1c-centroparietal-cluster 
EXP [{'quantity': 'electrodes in the cluster', 'value': 9, 'tolerance': 0.9}] 
CRIT Methods, EEG data analysis. EEG PRE-PROCESSING and MODEL EA PROFILE as in the opening comment (readings P1, P2, L1, L2). Each participant's average response-locked trace at each electrode is regressed on that participant's model EA profile from 600 to 100 ms before the response; the coefficients are tested over participants with a one-sample two-sided t-test at 0.05 Bonferroni corrected for the number of EEG electrodes; clusters need at least three significant neighbouring electrodes. Open: how neighbours are defined (adjacent positions of the 10-20 cap layout are used, a standard choice). Reproduced when, under one reading, there is one positive cluster, it lies over the midline centroparietal scalp (Figure 1c, inset) and it has nine electrodes. Partially reproduced when there is such a cluster of another size, or other posit
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "channel\|electrode\|brain products\|EasyCap\|montage\|noisy\|excluded\|juxtaposi\|striat\|600\|harvard\|atlas" paper/10.1038-ncomms15808.txt | cut -c1-900; for f in paper/*.pdf; do pdftotext -layout $f $TMPDIR/w/$(basename $f .pdf).txt; done; wc $TMPDIR/w/*.txt; grep -n -i "electrode\|600\|striat\|atlas\|noisy" $TMPDIR/w/*s1.txt $TMPDIR/w/*s2.txt | cut -c40-420
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 268,330p $TMPDIR/w/nb.txt | cut -c1-1500; sed -n 339,620p $TMPDIR/w/nb.txt | cut -c1-1800; grep -n -i "cap order\|usual order\|easycap\|brainamp\|BrainCap" transcripts/pisauro-2017/author.md | cut -c1-500 | head -40
```

```
What the snapshot holds, and each check of the description against the values.

===== [3] code ['sanity'] 8.277717 id=8a5c043a
import re
kinds = pd.Series({n: re.sub(r"sub-?[0-9]+", "sub-XX", n) for n in files}).value_counts()
print("Files by kind:"); print(kinds.to_string())
print("\nSubjects in the snapshot:", len(ALL), "(paper: 21 analysed of 24)")
g = D.groupby("sub")
print("\nPer subject: trials, mean RT (ms), accuracy, listed excluded onsets (tstimexcl), responses after 1250 ms")
print(pd.DataFrame({"trials": g.size(), "rt": g.rt.mean().round(1), "accuracy": g["corr"].mean().round(3),
                    "tstimexcl": {s: sum(excluded[s]) for s in ALL}, "late": g.rt.apply(lambda x: (x > 1250).sum())}).T.to_string())
print("\nTrials per VD level, range over subjects:", D.groupby(["sub", "diffV"]).size().groupby("diffV").agg(["min", "max"]).T.to_dict())
print("RT range (ms):", D.rt.min(), D.rt.max(), "; rt equals respt - tstim within", float((D.respt - D.tstim - D.rt).abs().max()), "ms")
print("diffV equals |ratL - ratR| in all trials:", bool((D.diffV == (D.ratL - D.ratR).abs()).all()),
      "; corr is a choice of the higher rated item in all trials:",
      bool((((D.ratL > D.ratR) == (D.chooseL == 1)) == (D["corr"] == 1)).all()))
gap = []
for s in ALL:
    for r in (1, 2):
        ev = vbd.load_bids_events(files, s, r)
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 955,1030p transcripts/pisauro-2017/author.md | cut -c1-2500; sed -n 2740,2760p transcripts/pisauro-2017/author.md; sed -n 2890,2915p transcripts/pisauro-2017/author.md; grep -n "layout\|LAYOUT\|EasyCap\|M1.*montage" transcripts/pisauro-2017/author.md | cut -c1-300 | head -60
```

```
Thu Dec 31 16:24:49 UTC 2026
                flip[pre - j] += sg * tr[t - j]
                nf[pre - j] += 1
                if e > 0:
                    corr[pre - j] += tr[t - j]
                    nc[pre - j] += 1
    return T, C, flip / np.maximum(nf, 1), corr / np.maximum(nc, 1)


def simulate_best(B, seed, m, nsim=5000):
    """Mean RT (s) and accuracy per participant and VD for the best sets, and the decision-locked EA
    profiles, -1250 to 0 ms: [participant, P1 or P2, ms]. P1 flips the sign of error trials, P2 uses
    correct trials only (claims file). Reading m = 1 drops trials slower than 1.25 s from RT and accuracy."""
    sd = np.random.default_rng(seed).integers(0, 2**31 - 1, len(B))
    rt, ac, prof = [], [], []
    for (_, b), s in zip(B.iterrows(), sd):
        T, C, a, c = _profiles(b.lam, b.k, b.sigma, s, nsim, TMAX, PRE)
        R = T + b.ndt
        w = R <= RT_LIMIT if m else np.ones_like(R, bool)
        rt.append([R[v][w[v]].mean() for v in range(4)])
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
ls questions/README.md && cat questions/README.md; grep -ln "^verifications" attempts/*-0*.yaml | head -400 | tail -3; f=$(grep -l "protocol: pilot-20" attempts/*.yaml | xargs grep -l "^verifications" | head -1); echo $f; grep -n -A60 "^verifications" $f | head -90; ls tools; python3 -c "
import json;d=json.load(open('schema/attempt.schema.json'));print(json.dumps(d,indent=0)[:200])" 2>/dev/null; ls schema* | head
```

```
questions/README.md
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
attempts/lee-2025-01.yaml
attempts/lee-2026-01.yaml
attempts/lefebvre-2008-01.yaml
xargs: grep: terminated by signal 13
attempts/abramson-2023-01.yaml
321:verifications:
322-- date: '2026-12-27'
323-  kind: agent
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "harvard\|juxtapos\|desikan\|^52\|probabilistic atlas" paper/*.txt | cut -c1-600; grep -n "^5[0-9]\b\|Desikan" paper/*.txt | cut -c1-300 | head; ls executed/pisauro-2017/.venv/bin | head -30; executed/pisauro-2017/.venv/bin/python -c "
import ants,nilearn,numba,scipy,numpy;print(nilearn.__version__,ants.__version__,numpy.__version__)
import os,nilearn;p=os.path.dirname(nilearn.__file__);print(os.listdir(p+'/datasets/data'))"
grep -n "FINDING\|order" transcripts/pisauro-2017/author.md | grep -i "cap\|channel\|BrainCap" | cut -c1-400 | head -20; ls ~/.cache $TMPDIR/w
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

**Agent calls Bash**

```bash
cd  for u in "https://openneuro.org/crn/graphql" "https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz" "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOSPA_desc-th25_dseg.nii.gz" "https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/master/template_description.json"; do echo "$u $(curl -s -o /dev/null -m 30 -L -w '%{http_code} %{size_download}' -r 0-1000 "$u")"; done; sed -n 2700,2740p transcripts/pisauro-2017/author.md | cut -c1-1500; grep -n -i "braincap\|usual order\|does not fit\|channel order" transcripts/pisauro-2017/author.md | cut -c1-600
```

Result: not kept, because it reads the paper's text.

Result: no output.

````
https://openneuro.org/crn/graphql 400 1854
https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz 200 7050
https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOSPA_desc-th25_dseg.nii.gz 206 1001
https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/master/template_description.json 206 1001

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; tail -42 g2.txt | cut -c1-140; cat > ppi.py <<'E'
import sys,os
from fm2 import *
import pickle
def one(s):
  t0=time.time();o=pickle.load(open(f"cache/f2_{s}.pkl","rb"));d,tr,nd=prep(s)
  tim,tmk=vbd.template();br=np.asarray(tmk.dataobj)>0;af=tim.affine;xyz=np.argwhere(br)@af[:3,:3].T+af[:3,3];roi=((xyz-np.array((8,2,40)))**2).sum(1)<=64
  b,v=o["maps"]["G1"];z=np.nan_to_num(b[0]/np.sqrt(v[0]));m=roi&(z>1.645)
  from scipy import ndimage
  V=np.zeros(br.shape,bool);V[br]=m;lab,n=ndimage.label(V,np.ones((3,3,3)));sz=np.bincount(lab.ravel());keep=np.isin(lab,[k for k in range(1,n+1) if sz[k]>10])[br]
  use=keep if keep.any() else roi
  r=vbd.subject_ppi(FL,s,d,tr["main"],nd["main"],o["samplers"],use);pickle.dump(r,open(f"cache/ppi_{s}.pkl","wb"));return s,int(keep.sum()),int(use.sum()),round(time.time()-t0)
[... 33 more lines not kept]
````

**Agent**

Tools are loaded. I'll look for a citable channel order.

**Agent calls WebSearch**

```json
{
 "query": "BrainCap MR 64 channel order list \"Fp1, Fp2, F3, F4, C3, C4, P3, P4, O1, O2, F7, F8, T7, T8, P7, P8, Fz, Cz, Pz, Oz\" \"AF1\" OR \"PO1\" OR \"FCz, CPz\" EASYCAP simultaneous EEG-fMRI Philiastides"
}
```

**Agent calls WebSearch**

```json
{
 "query": "EASYCAP 64 channel MR cap custom montage channel numbers 61 FPz 62 FCz 63 CPz 64 \"PO1\" \"PO2\" \"FC5\" \"FC6\" 10-20 electrode order simultaneous EEG-fMRI Fouragnan Philiastides dataset chanlocs"
}
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/cache.py <<'E'
import sys; sys.path.insert(0,"entries/pisauro-2017")
import vbd,pickle,time,os
from concurrent.futures import ProcessPoolExecutor
W=os.environ["TMPDIR"]+"/w/"
def one(a):
    fl,s=a; D,ex=vbd.load_events(fl,s); r=vbd.load_subject_eeg(fl,s,D)
    pickle.dump((D,ex,r),open(W+f"eeg_{s}.pkl","wb"),4); return s
if __name__=="__main__":
    t=time.time(); fl=vbd.list_files(); pickle.dump(fl,open(W+"files.pkl","wb"))
    with ProcessPoolExecutor(3) as p:
        for s in p.map(one,[(fl,s) for s in vbd.subjects(fl)]): print(s,round(time.time()-t),flush=True)
E
executed/pisauro-2017/.venv/bin/python $TMPDIR/w/cache.py; du -sh $TMPDIR/w; date -u
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

```
02 27
03 27
04 27
05 52
06 52
07 53
08 78
10 78
11 78
12 102
13 104
14 104
15 127
16 128
18 129
19 151
20 153
21 154
22 174
23 178
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/mont.py <<'E'
import sys; sys.path.insert(0,"entries/pisauro-2017")
import vbd,pickle,os,numpy as np
from scipy import stats
W=os.environ["TMPDIR"]+"/w/"; fl=pickle.load(open(W+"files.pkl","rb")); ALL=vbd.subjects(fl)
Cs=np.array([pickle.load(open(W+f"eeg_{s}.pkl","rb"))[2][3] for s in ALL]); np.save(W+"C.npy",Cs); C=np.median(Cs,0)
for c in (60,63):
    o=np.argsort(-C[c]); print(c+1,[(vbd.LAYOUT[i],round(C[c,i],2)) for i in o if i!=c][:10],"lowest",[(vbd.LAYOUT[i],round(C[c,i],2)) for i in o[::-1]][:4])
    per=[vbd.LAYOUT[max((i for i in range(64) if i!=c),key=lambda i:X[c,i])] for X in Cs]; print("  best neighbour per subject",per)
def ang(a,b):
    u=lambda n:vbd._unit(np.array([vbd.POS[n]],float))[0]; return np.degrees(np.arccos(np.clip(u(a)@u(b),-1,1)))
for w in (.3,.4,.6):
    f=vbd.infer_layout(C,w); print(w,"within 22:",sum(ang(a,b)<=22 for (a,_),b in zip(f,vbd.LAYOUT[20:]) if b in vbd.POS),"X61",f[40],"X64",f[43])
for h in (0,1):
    f=vbd.infer_layout(np.median(Cs[h::2],0)); print("half",h,sum(ang(a,b)<=22 for (a,_),b in zip(f,vbd.LAYOUT[20:]) if b in vbd.POS),f[40],f[43])
# first 20: place each from the other 63 names / from the other 19 only
kn=[i for i in range(64) if vbd.LAYOUT[i] in vbd.POS]
allpos=list(vbd.POS)
U=vbd._unit(np.array([vbd.POS[n] for n in allpos],float))
for c in list(range(20))+[60,63]:
    for lab,ref in (("19",[i for i in range(20) if i!=c]),("all",[i for i in kn if i!=c])):
        G=np.exp(-np.arccos(np.clip(U@vbd._unit(np.array([vbd.POS[vbd.LAYOUT[i]] for i in ref],float)).T,-1,1))**2/2/.16)
        r=[np.corrcoef(C[c,ref],g)[0,1] for g in G]; o=np.argsort(r)[::-1]
        n=vbd.LAYOUT[c]; print(c+1,n,lab,[(allpos[k],round(r[k],2)) for k in o[:4]],"deg",round(ang(allpos[o[0]],n)) if n in vbd.POS else "",end=" | ")
    print()
E
P=executed/pisauro-2017/.venv/bin/python; time $P $TMPDIR/w/mont.py
```

**Agent calls Bash**

```bash
cd  sed -n '/^===== \[1\] code/,/^===== \[2\]/p' $TMPDIR/w/nb.txt | head -40; sed -n '/^===== \[29\]/,/^--- out/p' $TMPDIR/w/nb.txt
```

```
61 [('X64', np.float64(0.26)), ('AF1', np.float64(0.17)), ('Fz', np.float64(0.17)), ('CPz', np.float64(0.12)), ('CP1', np.float64(0.11)), ('CP5', np.float64(0.11)), ('C1', np.float64(0.11)), ('P4', np.float64(0.11)), ('C4', np.float64(0.1)), ('TP7', np.float64(0.09))] lowest [('AF7', np.float64(-0.32)), ('P8', np.float64(-0.18)), ('AF8', np.float64(-0.18)), ('Fp2', np.float64(-0.18))]
  best neighbour per subject ['X64', 'P4', 'X64', 'CP1', 'PO7', 'PO4', 'O1', 'F8', 'CP1', 'X64', 'F1', 'FCz', 'CPz', 'Fz', 'AF8', 'X64', 'X64', 'CPz', 'CP1', 'C6', 'X64', 'FC2']
64 [('X61', np.float64(0.26)), ('CP2', np.float64(0.24)), ('CPz', np.float64(0.22)), ('Pz', np.float64(0.21)), ('F8', np.float64(0.2)), ('CP1', np.float64(0.19)), ('P2', np.float64(0.19)), ('P1', np.float64(0.18)), ('CP4', np.float64(0.18)), ('C2', np.float64(0.14))] lowest [('AF7', np.float64(-0.32)), ('Oz', np.float64(-0.25)), ('P8', np.float64(-0.24)), ('O2', np.float64(-0.23))]
  best neighbour per subject ['F8', 'P4', 'X61', 'P2', 'FC6', 'P5', 'PO3', 'AF1', 'X61', 'X61', 'PO2', 'CPz', 'P1', 'FT7', 'X61', 'X61', 'X61', 'CPz', 'CP1', 'O1', 'X61', 'CPz']
0.3 within 22: 37 X61 ('F10', np.float64(0.2726119784348153)) X64 ('TP7', np.float64(0.29528598757660024))
0.4 within 22: 37 X61 ('P9', np.float64(0.3685856481030124)) X64 ('TP9', np.float64(0.2509719976918653))
0.6 within 22: 28 X61 ('PO1', np.float64(0.203321513925611)) X64 ('P5', np.float64(0.24333340683674362))
half 0 31 ('F10', np.float64(0.2783818716056877)) ('P5', np.float64(0.4090846795933343))
half 1 37 ('P9', np.float64(0.2137651113048731)) ('TP9', np.float64(0.1825271519071652))
1 Fp1 19 [('CP4', np.float64(0.63)), ('PO4', np.float64(0.58)), ('P4', np.float64(0.58)), ('PO2', np.float64(0.54))] deg 122 | 1 Fp1 all [('P4', np.float64(0.6)), ('CP4', np.float64(0.59)), ('P6', np.float64(0.54)), ('PO4', np.float64(0.53))] deg 141 | 
2 Fp2 19 [('CP1', np.float64(0.79)), ('CP3', np.float64(0.7)), ('C1', np.float64(0.65)), ('CPz', np.float64(0.59))] deg 11
[... 24 more lines not kept]
```

```
===== [1] code [] 7.05313 id=235055c4
import os
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[k] = "1"                       # one thread per process; the work is spread over processes
import multiprocessing as mp
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numba
import numpy as np
import pandas as pd
from scipy import stats

import vbd

numba.set_num_threads(min(4, os.cpu_count()))
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp entries/pisauro-2017/vbd.py $TMPDIR/w/vbd_orig.py
python3 - <<'E'
p="entries/pisauro-2017/vbd.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('def neural_series(d, traces, ndt, T, drop=DROPPED):','def neural_series(d, traces, ndt, T, drop=DROPPED, skip=None):')
r('''    analyses, paragraph 2). The EEG is averaged in bins of the fine grid (standard choice)."""''','''    analyses, paragraph 2). The EEG is averaged in bins of the fine grid (standard choice). `skip` marks
    trials that are left out of the EEG and boundary regressors only (the variant without noisy trials)."""''')
r('''        out["Bstim"][a] += bnd[i] / FINE
''','''        eeg = skip is None or not skip[i]
        if eeg:
            out["Bstim"][a] += bnd[i] / FINE
''')
r('''            out["Bresp"][b] += bnd[i] / FINE
''','''            if eeg:
                out["Bresp"][b] += bnd[i] / FINE
''')
r('''        if w.sum() < 2:
            continue
        j =''','''        if w.sum() < 2 or not eeg:
            continue
        j =''')
r('''def design(series, names, T, H):''','''# Regressors whose maps are kept, by position, where not all are needed (saves memory).
KEEP = {"noVDRT": [0], "split": [0, 1], "short": [0], "long": [0], "Bstim": [0, 4], "Bresp": [0, 4], "Bbox": [0, 4]}


def design(series, names, T, H):''')
a=s.index("def subject_glm("); b=s.index("def lock_roi():")
new='''def subject_glm(files, sub, d, traces, ndt, noisy, reg_seeds=(0,)):
    """All first- and second-level models of one participant.

    d: trials with a `slow` column; traces: {name: (trial, EPOCH)} with "main" (best electrode) and others
    that replace it under their own name; ndt: {name: s}; noisy: trials flagged by noisy_trials. The main
    trace enters every model of MODELS. The others do too, except G2, as "<name>:<model>". Three variants of
    G1 with the main trace leave trials out: "no noisy" (noisy trials, from the EEG regressor), "no late"
    (responses after RT_LIMIT, from all regressors) and "no noisy, no late". Returns a dict with `maps`
    {model: (beta, variance)} in the MNI brain mask, `maps` of "<model>_sc" where every regressor is scaled
    to height 1, the samplers, the mean EPI in MNI space, the registration quality, and series for the
    timing check. With more than one of reg_seeds, G1 is also given as "G1, registration +<seed>"."""
    runs = [r for r in (1, 2) if (sub, r) not in WRONG_BOLD]
    Y, M, Q, means = {}, {}, {}, []
    for r in runs:
        Y[r], M[r], Q[r], hd = load_bold(files, sub, r)
        v = np.zeros(M[r].shape, np.float32)
        v[M[r]] = Y[r].mean(0)
        means.append(v)
    zooms = hd.get_zooms()[:3]
    t1 = load_t1(files, sub)
    base = zlib.crc32(b"pisauro-2017/fig3c-pmfc-tracks-eeg-accumulation")
    alls, quality = {}, {}
    for k in reg_seeds:
        trs, quality[k] = register(means, [Q[r] for r in runs], t1, (base + k) % 2**31)
        alls[k] = {r: sampler(M[r], Q[r], t) for r, t in zip(runs, trs)}
    S = alls[0]
    acc, corrs, series, roi_vol, spread, epi = {}, {}, {}, {}, {}, []
    vis = lock_roi()
    for r in runs:
        w = np.asarray(S[r][0].T @ vis.astype(np.float32)).ravel()
        use = w > 0.5 * np.maximum(np.asarray(S[r][0].sum(0)).ravel(), 1e-6)
        series[r] = (Y[r][:, use].astype(float), Y[r].mean(1).astype(float))
        roi_vol[r] = np.zeros(M[r].shape, bool)
        roi_vol[r][M[r]] = use
        spread[r] = float(Y[r].std(0).mean() / Y[r].mean() * 100)
        epi.append(to_mni(*S[r], Y[r].mean(0)[None])[0] / Y[r].mean())
        y = Y[r] - Y[r].mean(0)
        T = len(y)
        H = highpass_matrix(T)
        k = (d.run == r).values
        dr, nr = d[k].reset_index(drop=True), noisy[k]
        early = (dr.rt / 1000 <= RT_LIMIT).values
        drop = OFFSET.get(sub, DROPPED)
        todo = []                                                  # (name, regressors, series)
        for name, tr in traces.items():
            ns = neural_series(dr, tr[k], ndt[name], T, drop)
            for m, cols in MODELS.items():
                if name == "main":
                    todo.append((m, cols, ns))
                elif m != "G2":
                    todo.append((name + ":" + m, cols, ns))
        dl, tl = dr[early].reset_index(drop=True), traces["main"][k][early]
        todo += [("no noisy", MODELS["G1"], neural_series(dr, traces["main"][k], ndt["main"], T, drop, nr)),
                 ("no late", MODELS["G1"], neural_series(dl, tl, ndt["main"], T, drop)),
                 ("no noisy, no late", MODELS["G1"], neural_series(dl, tl, ndt["main"], T, drop, nr[early]))]
        for m, cols, ns in todo:
            X, h = design(ns, cols, T, H)
            if m == "G1":
                corrs[r] = np.corrcoef(X.T)
            b, v = film(y, X, M[r], zooms)
            if m == "G1":
                for q in reg_seeds[1:]:
                    acc.setdefault(f"G1, registration +{q}", []).append((to_mni(*alls[q][r], b), to_mni(*alls[q][r], v), h[:, None]))
            i = KEEP.get(m.split(":")[-1], [0] if m[:2] == "no" else slice(None))
            acc.setdefault(m, []).append((to_mni(*S[r], b[i]), to_mni(*S[r], v[i]), h[i][:, None]))
    maps = {}
    for m, x in acc.items():
        b, v, h = (np.stack([a[i] for a in x]) for i in range(3))
        maps[m] = tuple(a.astype(np.float32) for a in fixed_effects(b, v))
        if m.split(":")[-1] in ("G1", "Bstim", "Bresp", "Bbox"):
            maps[m + "_sc"] = tuple(a.astype(np.float32) for a in fixed_effects(b * h, v * h * h))
    return dict(maps=maps, samplers=alls, r_t1=quality, design_corr=np.mean(list(corrs.values()), 0), series=series,
                epi=np.nanmean(epi, 0), roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})


'''
s=s[:a]+new+s[b:]
open(p,"w").write(s)
E
sed -i 's/"noVDRT": \[0\]/"noVDRT": [0]/' entries/pisauro-2017/vbd.py
cat > $TMPDIR/w/fit.py <<'E'
import os; os.environ["NUMBA_NUM_THREADS"]="3"
import sys; sys.path.insert(0,"entries/pisauro-2017")
import vbd,pickle,zlib,numpy as np,pandas as pd,time
W=os.environ["TMPDIR"]+"/w/"; fl=pickle.load(open(W+"files.pkl","rb")); ALL=vbd.subjects(fl)
D=pd.concat([pickle.load(open(W+f"eeg_{s}.pkl","rb"))[0] for s in ALL],ignore_index=True)
seed=zlib.crc32(b"pisauro-2017/suppfig1-model-fits-behaviour"); t=time.time()
pars,LL=vbd.fit_models(D,ALL,seed,theta=[1.0])
S=[s for s in ALL if s!="14"]; F={}
for tag,sub in (("no14",S),("no13",[s for s in ALL if s!="13"])):
    I=[ALL.index(s) for s in sub]
    for m in (0,1):
        B=vbd.best_sets(pars,LL[:,:,:,I],[0],m); F[tag,m]=(B,*vbd.simulate_best(B,seed+1,m))
pickle.dump((pars,LL,F),open(W+"fit.pkl","wb")); print(time.time()-t); print(F["no14",0][0].mean(numeric_only=True))
E
cat > $TMPDIR/w/regt.py <<'E'
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
import sys; sys.path.insert(0,"entries/pisauro-2017")
import vbd,pickle,time,numpy as np,resource
W=os.environ["TMPDIR"]+"/w/"; fl=pickle.load(open(W+"files.pkl","rb")); s="06"
D,ex,r=pickle.load(open(W+f"eeg_{s}.pkl","rb")); D["slow"]=D.rt>D.rt.median(); E=r[0]; n=vbd.noisy_trials(E)
t0=time.time(); o0=vbd.register; 
def rr(*a):
    t=time.time(); x=o0(*a); print("register",round(time.time()-t,1),flush=True); return x
vbd.register=rr; f0=vbd.film
def ff(*a):
    t=time.time(); x=f0(*a); T.append(time.time()-t); return x
T=[]; vbd.film=ff
o=vbd.subject_glm(fl,s,D,{k:E[:,18] for k in ("main","M2","L2")},{k:.35 for k in ("main","M2","L2")},n,(0,1000))
print("total",time.time()-t0,"films",len(T),np.mean(T),"rss GB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"out MB",len(pickle.dumps(o,4))/1e6)
E
P=executed/pisauro-2017/.venv/bin/python
($P $TMPDIR/w/fit.py > $TMPDIR/w/fit.log 2>&1 & $P $TMPDIR/w/regt.py > $TMPDIR/w/regt.log 2>&1 & wait); cat $TMPDIR/w/fit.log $TMPDIR/w/regt.log; date -u
```

**Agent calls Bash**

```bash
cd  B=https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym; for f in HOSPA HOCPA; do curl -sI -m 30 $B/tpl-MNI152NLin6Asym_res-02_atlas-${f}_desc-th25_dseg.nii.gz | grep -i "HTTP\|etag\|version\|length"; curl -s -m 30 https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/contents/tpl-MNI152NLin6Asym_res-02_atlas-${f}_desc-th25_dseg.nii.gz | head -c 700; done; curl -s -m 30 https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/commits/master | head -4; curl -s -m 30 https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/contents/ | grep '"name"' | grep -i "HO"; grep -n -A12 '"inputs"' schema/attempt.schema.json schema/record.schema.json | head -60; grep -l "^inputs" attempts/*.yaml | head -3 | while read f; do grep -A14 "^inputs" $f; done
```

```
81.5936689376831
lam      4.761905
k        0.258095
sigma    0.018429
theta    1.000000
ndt      0.347619
LL      -4.988765
dtype: float64
register 57.5
register 45.9
entries/pisauro-2017/vbd.py:904: RuntimeWarning: Mean of empty slice
  epi=np.nanmean(epi, 0), roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})
total 200.3758614063263 films 56 1.4881119983536857 rss GB 2.071172 out MB 228.642728
Thu Dec 31 16:33:55 UTC 2026
[This command modified 1 file you've previously read: entries/pisauro-2017/vbd.py. Call Read before editing.]
```

Result: the fetched text is not kept.

**Agent**

Cost is known: about 200 s per subject with the extra variants and a second registration, which fits. I'll cut memory and repeated loads, then check the anatomical atlas and the EEG windows.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p="entries/pisauro-2017/vbd.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# film cache
r('def film(Y, X, mask, zooms):','def film(Y, X, mask, zooms, FY=None):')
r('domain. Y, X are demeaned. Returns (betas, their variances)."""','domain. Y, X are demeaned. FY: transform of Y from film_fft, to save repeating it. Returns (betas, their\n    variances)."""')
r('FX, FY = sfft.rfft(X, nf, axis=0), sfft.rfft(Y, nf, axis=0)','FX = sfft.rfft(X, nf, axis=0)\n    FY = film_fft(Y) if FY is None else FY')
r('def film(Y, X,','def film_fft(Y):\n    return sfft.rfft(Y, sfft.next_fast_len(2 * len(Y), real=True), axis=0)\n\n\ndef film(Y, X,')
# subject_glm memory
r('''# Regressors whose maps are kept, by position, where not all are needed (saves memory).
KEEP = {"noVDRT": [0], "split": [0, 1], "short": [0], "long": [0], "Bstim": [0, 4], "Bresp": [0, 4], "Bbox": [0, 4]}
''','''# Regressors whose maps are kept, by position, where not all are needed (saves memory).
KEEP = {"noVDRT": [0], "split": [0, 1], "short": [0], "long": [0], "Bstim": [4], "Bresp": [4], "Bbox": [4]}
PMFC = (8, 2, 40)  # MNI peak of the pMFC cluster (Supplementary Table 1)
''')
a=s.index('    {model: (beta, variance)} in the MNI brain mask'); b=s.index('    timing check. With more')
s=s[:a]+'''    {model: (beta, variance)} in the MNI brain mask, `roi` {model: mean coefficients in the 8 mm sphere at
    PMFC} (and "<model>_sc", every regressor scaled to height 1), the samplers, the mean EPI in MNI space, the
    registration quality, and series for the
'''+s[b:]
r('''        y = Y[r] - Y[r].mean(0)
        T = len(y)
        H = highpass_matrix(T)
        k = (d.run == r).values
        dr, nr''','''        y = Y[r] - Y[r].mean(0)
        FY = film_fft(y)
        T = len(y)
        H = highpass_matrix(T)
        k = (d.run == r).values
        dr, nr''')
r('b, v = film(y, X, M[r], zooms)','b, v = film(y, X, M[r], zooms, FY)')
r('''            i = KEEP.get(m.split(":")[-1], [0] if m[:2] == "no" else slice(None))
            acc.setdefault(m, []).append((to_mni(*S[r], b[i]), to_mni(*S[r], v[i]), h[i][:, None]))
    maps = {}
    for m, x in acc.items():
        b, v, h = (np.stack([a[i] for a in x]) for i in range(3))
        maps[m] = tuple(a.astype(np.float32) for a in fixed_effects(b, v))
        if m.split(":")[-1] in ("G1", "Bstim", "Bresp", "Bbox"):
            maps[m + "_sc"] = tuple(a.astype(np.float32) for a in fixed_effects(b * h, v * h * h))
''','''            b, v, kind = to_mni(*S[r], b), to_mni(*S[r], v), m.split(":")[-1]
            if kind in ("G1", "G2", "Bstim", "Bresp", "Bbox"):
                inroi.setdefault(m, []).append((b[:, ball], v[:, ball], h[:, None]))
            if m[-5:-1] == ":B" or (":" in m and kind[0] == "B"):
                continue                                           # coefficients in the sphere are enough
            i = KEEP.get(kind, [0] if m[:3] == "no " else slice(None))
            acc.setdefault(m, []).append((b[i], v[i], h[i][:, None]))
    maps, roi = {}, {}
    for m, x in acc.items():
        b, v = (np.stack([a[i] for a in x]) for i in range(2))
        maps[m] = tuple(a.astype(np.float32) for a in fixed_effects(b, v))
    for m, x in inroi.items():
        b, v, h = (np.stack([a[i] for a in x]) for i in range(3))
        roi[m] = np.nanmean(fixed_effects(b, v)[0], 1)
        roi[m + "_sc"] = np.nanmean(fixed_effects(b * h, v * h * h)[0], 1)
''')
r('if m[-5:-1] == ":B" or (":" in m and kind[0] == "B"):','if ":" in m and kind[0] == "B":')
r('''    acc, corrs, series, roi_vol, spread, epi = {}, {}, {}, {}, {}, []
    vis = lock_roi()''','''    acc, inroi, corrs, series, roi_vol, spread, epi = {}, {}, {}, {}, {}, {}, []
    vis = lock_roi()
    tim, tmk = template()
    brain = np.asarray(tmk.dataobj) > 0
    ball = sphere(PMFC, 8, brain, tim.affine)[brain]''')
r('return dict(maps=maps, samplers=alls','return dict(maps=maps, roi=roi, samplers=alls')
# PPI
a=s.index("def subject_ppi("); b=s.index("def group_z(")
s=s[:a]+'''def subject_ppi(files, sub, d, jobs):
    """PPI (Methods, PPI analysis). jobs: {name: (trace, ndt, sampler of each run, roi)}, roi being the seed
    voxels within the MNI brain mask, taken back to each run's space through the sampler. PSY: boxcar from
    onset to response, height VD. Readings (claims file): a, PSY, PHY and their product only; b, with the four
    regressors of the main model; c, product of the convolved PSY and the measured seed; d, product formed
    after deconvolving the seed. Returns {name: {model: (beta, variance) of the product}}."""
    acc = {}
    for r in next(iter(jobs.values()))[2]:
        Y, mask, _, hd = load_bold(files, sub, r)
        y = Y - Y.mean(0)
        FY = film_fft(y)
        T = len(y)
        H = highpass_matrix(T)
        f = lambda v: (lambda q: q - q.mean())(H @ (v - v.mean()))
        k = (d.run == r).values
        for name, (trace, ndt, S, roi) in jobs.items():
            w = np.asarray(S[r][0].T @ roi.astype(np.float32)).ravel()
            tot = np.asarray(S[r][0].sum(0)).ravel()
            share = w / np.maximum(tot, 1e-6)           # part of a native voxel's weight that is in the seed
            use = share > 0.5
            if not use.any():                           # a thin seed: the voxels nearest to it
                use = share >= 0.5 * share.max()
            phy = y[:, use].mean(1).astype(float)
            ns = neural_series(d[k].reset_index(drop=True), trace[k], ndt, T, OFFSET.get(sub, DROPPED))
            psy = sample(ns["PSY"], T)
            main, _ = design(ns, MODELS["G1"], T, H)
            inter = {"c": (psy - (psy.max() + psy.min()) / 2) * phy}
            x, C = deconvolve(phy, T)
            up = len(x) // T
            p = ns["PSY"][np.minimum((np.arange(T * up) * TR / up / FINE).astype(int), len(ns["PSY"]) - 1)]
            inter["d"] = C @ ((p - p.mean()) * x)
            for m in PPI_MODELS:
                X = np.stack([f(inter[m[1]]), f(psy), f(phy)], 1)
                if m[0] == "b":
                    X = np.c_[X, main]
                b, v = film(y, X, mask, hd.get_zooms()[:3], FY)
                acc.setdefault((name, m), []).append((to_mni(*S[r], b[:1]), to_mni(*S[r], v[:1])))
    out = {name: {} for name in jobs}
    for (name, m), x in acc.items():
        out[name][m] = tuple(a.astype(np.float32) for a in fixed_effects(np.stack([q[0] for q in x]), np.stack([q[1] for q in x])))
    return out


'''+s[b:]
r('def seed_voxels(maps, brain, affine, roi, zthr=1.645, minvox=10):','def seed_voxels(bv, brain, affine, roi, zthr=1.645, minvox=10):')
r('    b, v = maps["G1"]\n','    b, v = bv                                  # coefficient and variance maps, EEG regressor first\n')
open(p,"w").write(s)
E
B=https://templateflow.s3.amazonaws.com
for q in "HOSPA Be4MAF6.SzINzGTZaaw9Me8xnbpdH.VP" "HOCPA QMTYOEaKE.R4m0B3eW2M0DS7QmnEX9DQ"; do set -- $q; curl -s -m 30 -o $TMPDIR/w/$1.nii.gz "$B/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-$1_desc-th25_dseg.nii.gz?versionId=$2"; md5sum $TMPDIR/w/$1.nii.gz; curl -s -m 30 https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/318c81a96ed68654e4f07f369866060b538daedd/tpl-MNI152NLin6Asym_atlas-$1_dseg.tsv | grep -i "caud\|putam\|accum\|frontal medial\|subcall\|juxta\|paracing\|index\|cingulate"; curl -s -m 30 https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/318c81a96ed68654e4f07f369866060b538daedd/atlas-${1}_description.json | head -c 900; done; ls schemas
cat > $TMPDIR/w/win.py <<'E'
import sys; sys.path.insert(0,"entries/pisauro-2017")
import vbd,pickle,os,numpy as np
from scipy import stats
W=os.environ["TMPDIR"]+"/w/"; fl=pickle.load(open(W+"files.pkl","rb")); ALL=vbd.subjects(fl); pars,LL,F=pickle.load(open(W+"fit.pkl","rb"))
dat={s:pickle.load(open(W+f"eeg_{s}.pkl","rb")) for s in ALL}; bad={s:vbd.noisy_trials(dat[s][2][0]) for s in ALL}
avg={s:np.nanmean(dat[s][2][0][~bad[s]],0) for s in ALL}; N=lambda g:" ".join(vbd.LAYOUT[i] for i in g)
for tag,x in (("no14","14"),("no13","13")):
  S=[s for s in ALL if s!=x]; A=np.array([avg[s] for s in S])
  for m in (0,1):
    for P in (0,1):
      for L in (1,2):
        b,r=vbd.fit_electrodes(A,F[tag,m][3][:,P],L); cl,T,sig=vbd.electrode_clusters(b)
        g=max(cl[1],key=len); print(tag,f"M{m+1}P{P+1}L{L}",[f"{len(q)} {N(q)}" for q in cl[1]],"neg",[N(q) for q in cl[-1]],"x64",round(T.statistic[63],1),"r",r[:,g].mean().round(3),r[:,g].max(1).mean().round(3))
S=[s for s in ALL if s!="14"]; B,_,_,prof=F["no14",0]; A=np.array([avg[s] for s in S])
b,r=vbd.fit_electrodes(A,prof[:,0],1); g=max(vbd.electrode_clusters(b)[0][1],key=len); best=[g[j] for j in r[:,g].argmax(1)]
def go(pos,neg,drop_late=False):
  o={}
  for i,s in enumerate(S):
    d=dat[s][0].reset_index(drop=True); E=dat[s][2][0][:,best[i]]; base=~bad[s]&((d.rt<=1250) if drop_late else True); nd=B.ndt[i]*1000-100
    k=[np.asarray(base&f(d)) for f in (pos,neg)]; y=[np.nanmean(E[q],0) for q in k]; rt=[d.rt[q].mean() for q in k]; al=d.rt[base].mean()
    wins={"W1":[-600]*2,"W2":[-(t-nd) for t in rt],"shorter":[-(min(rt)-nd)]*2,"all-trial":[-(al-nd)]*2}
    for n,w in wins.items(): o.setdefault(n,[]).append([vbd.slope(yy,ww,-100) for yy,ww in zip(y,w)]+[-w[0],-w[1]])
  return {n:np.array(v) for n,v in o.items()}
for late in (False,True):
  R=go(lambda d:d.rt<=d.rt.median(),lambda d:d.rt>d.rt.median(),late); V=go(lambda d:d.diffV>=3,lambda d:d.diffV<=2,late)
  for n in R:
    a=R[n][:,0]-R[n][:,1]; v=V[n][:,0]-V[n][:,1]; q=stats.ttest_1samp(a,0); w=stats.ttest_1samp(v,0); u=stats.ttest_1samp(a-v,0)
    print("nolate" if late else "all",n,"RT %.2f p%.2g  VD %.2f p%.2g  diff %.2f p%.2g"%(a.mean(),q.pvalue,v.mean(),w.pvalue,(a-v).mean(),u.pvalue),"win",R[n][:,2:].mean(0).round())
E
time executed/pisauro-2017/.venv/bin/python $TMPDIR/w/win.py; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  for i in 59 83 91 100 109 111 114 117; do python3 - $i <<'E'
import nbformat,sys
nb=nbformat.read('entries/pisauro-2017/reproduce_pisauro_2017.ipynb',4); i=int(sys.argv[1]); 
if i in(59,): print(nb.cells[i].source)
E
done
cat > $TMPDIR/w/atl.py <<'E'
import sys; sys.path.insert(0,"entries/pisauro-2017")
import vbd,os,nibabel as nib,numpy as np
from scipy import ndimage
W=os.environ["TMPDIR"]+"/w/"; tim,tmk=vbd.template(); br=np.asarray(tmk.dataobj)>0; print(tim.shape,tim.affine.tolist())
A={}
for f in("HOCPA","HOSPA"):
    im=nib.load(W+f+".nii.gz"); a=np.asarray(im.dataobj).astype(int); inv=np.linalg.inv(im.affine); print(f,im.shape,im.affine.tolist(),a.max())
    for n,p in dict(vm=(-2,46,0),ls=(-30,-10,0),rs=(30,-2,2),pmfc=(8,2,40),ppi1=(6,24,-6),ppi2=(8,26,-8)).items():
        d=lambda p:a[tuple(np.round(inv[:3,:3]@np.array(p)+inv[:3,3]).astype(int))]
        g=[(x,y,z) for x in range(-4,5,2) for y in range(-4,5,2) for z in range(-4,5,2)]; u,c=np.unique([d(np.add(p,q)) for q in g],return_counts=True); print("  ",n,p,d(p),"near:",dict(zip(u.tolist(),c.tolist())))
E
executed/pisauro-2017/.venv/bin/python $TMPDIR/w/atl.py
curl -s https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/318c81a96ed68654e4f07f369866060b538daedd/tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv | cut -f1,2 | tr '\n' ';'
python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json')); p=d.get('properties',{}); print(json.dumps(p.get('inputs'))[:1200]); print(json.dumps(p.get('verifications'))[:3500])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
C=318c81a96ed68654e4f07f369866060b538daedd; for f in HOSPA HOCPA; do n=tpl-MNI152NLin6Asym_atlas-${f}_seg-th25_res-2_dseg.nii.gz; curl -s -m 30 https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/$C/$n | head -c 300; echo; curl -sI -m 30 https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/$n | grep -i "HTTP\|etag\|version-id\|length"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  ls $TMPDIR; git status --short | grep -v "^??"; python3 - <<'E'
import nbformat
nb=nbformat.read('entries/pisauro-2017/reproduce_pisauro_2017.ipynb',4)
print(nb.metadata); print(len(nb.cells)); print([c.id for c in nb.cells][:3])
E
python tools/entry.py -h | head -30
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
plugin-tool-staging
tmp1btm5vxr0GenericAffine.mat
tmp5avlly9i0GenericAffine.mat
tmpd6xo2peh0GenericAffine.mat
tmpmikhn0na0GenericAffine.mat
tmpqrw0ljwo0GenericAffine.mat
tmprven0bkj0GenericAffine.mat
tmps3zafs900GenericAffine.mat
tmpt3tzbbta0GenericAffine.mat
tmpt3tzbbta1InverseWarp.nii.gz
tmpt3tzbbta1Warp.nii.gz
tmpy7gq1vzg0GenericAffine.mat
tmpy7gq1vzg1InverseWarp.nii.gz
tmpy7gq1vzg1Warp.nii.gz
tmpyzfqemwl0GenericAffine.mat
w
 M entries/pisauro-2017/vbd.py
[... 32 more lines not kept]
```

**Agent**

The atlas files are pinned by checksum at a commit. Now I'm rewriting the helper and the notebook cells.

**Agent calls Bash**

```bash
cd  rm -rf $TMPDIR/tmp*Warp.nii.gz $TMPDIR/tmp*GenericAffine.mat
python3 - <<'E'
p="entries/pisauro-2017/vbd.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
a=s.index("# The files give no electrode names"); b=s.index("CHANNELS = (")
s=s[:a]+'''# The files give no electrode names (a finding), and no published channel order was found that fits. LAYOUT
# is an assumption read from the data. Channels 1 to 20 are taken to be the 10-20 sites in the order with which
# BrainCap orders start. The published 64 channel BrainCap MR order (FC1, FC2, CP1, CP2, FC5 ... from channel
# 21) was tried first and does not fit the correlations between channels. Channels 21 to 63 were then named from
# those correlations (infer_layout), keeping to left and right pairs, so their agreement with infer_layout is not
# independent support. Pairs that fall between named sites have the nearest 10-5 name. 61 and 64 have none.
'''+s[b:]
r('''    from scipy.optimize import linear_sum_assignment
''','''    from scipy.optimize import linear_sum_assignment
    if fixed is None:
        fixed = CHANNELS[:20]
''')
r("def infer_layout(C, w=0.4, iters=6):","def infer_layout(C, w=0.4, iters=6, fixed=None):")
a=s.index("def infer_layout("); b=s.index("def _unit(")
s=s[:a]+s[a:b].replace("names = [n for n in POS if n not in CHANNELS[:20]]\n    lab, S = list(CHANNELS[:20]), None","names = [n for n in POS if n not in fixed]\n    lab, S = list(fixed), None").replace("lab = list(CHANNELS[:20]) +","lab = list(fixed) +").replace("order starts with. Each channel","order starts with (or `fixed`). Each channel")+'''def site_fit(C, i, refs, sites, w=0.4):
    """Correlation between channel i's correlations with the channels `refs` ({channel: site}) and the
    Gaussian fall-off (as in infer_layout) from each of `sites`. Sites may be taken by another channel."""
    k = list(refs)
    G = np.exp(-np.arccos(np.clip(_unit(np.array([POS[n] for n in sites], float))
                                  @ _unit(np.array([POS[refs[j]] for j in k], float)).T, -1, 1)) ** 2 / 2 / w**2)
    return np.array([np.corrcoef(C[i, k], g)[0, 1] for g in G])


'''+s[b:]
r("def electrode_clusters(b, alpha=0.05, minsize=3, maxdeg=33.0):","def electrode_clusters(b, alpha=0.05, minsize=3, maxdeg=33.0, layout=LAYOUT):")
a=s.index("def electrode_clusters("); b=s.index("def slope(y")
s=s[:a]+s[a:b].replace("enumerate(LAYOUT)","enumerate(layout)").replace("POS[LAYOUT[i]]","POS[layout[i]]")+s[b:]
a=s.index("def regions("); b=s.index("def sphere(xyz")
s=s[:a]+'''# Harvard-Oxford atlas (maximum probability labels at 25%, 2 mm) as TemplateFlow distributes it for FSL's MNI152:
# github.com/templateflow/tpl-MNI152NLin6Asym at commit 318c81a96ed68654e4f07f369866060b538daedd, which names
# each file by the MD5 checked here. The paper names no atlas for Figure 3d; its Discussion places the pMFC
# cluster in the "juxtapositional lobule cortex", a label of this atlas.
ATLAS = {"cortex": ("tpl-MNI152NLin6Asym_atlas-HOCPA_seg-th25_res-2_dseg.nii.gz", "f13bd470dfa89fe9a0fff451edad2d08"),
         "deep": ("tpl-MNI152NLin6Asym_atlas-HOSPA_seg-th25_res-2_dseg.nii.gz", "548ff520a41f3350a53932a03910cf13")}
LABELS = {"frontal medial cortex": ("cortex", (25,)), "juxtapositional lobule": ("cortex", (26,)),
          "subcallosal cortex": ("cortex", (27,)), "paracingulate gyrus": ("cortex", (28,)),
          "anterior cingulate gyrus": ("cortex", (29,)), "caudate": ("deep", (5, 16)),
          "putamen": ("deep", (6, 17)), "accumbens": ("deep", (11, 21))}


def atlas_labels(brain, affine):
    """{label: mask} on the analysis grid. Both grids are 2 mm MNI152 grids and voxels are matched by
    coordinate. The atlas is in FSL's space and the maps in the ICBM 2009a one, which differ by a few mm."""
    vol = {}
    ijk = np.argwhere(brain)
    for k, (name, md5) in ATLAS.items():
        raw = _open("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/" + name)
        assert hashlib.md5(raw).hexdigest() == md5, name
        im = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
        q = np.round((ijk @ affine[:3, :3].T + affine[:3, 3] - im.affine[:3, 3]) @ np.linalg.inv(im.affine[:3, :3]).T).astype(int)
        ok = ((q >= 0) & (q < im.shape)).all(1)
        vol[k] = np.zeros(brain.shape, int)
        vol[k][tuple(ijk[ok].T)] = np.asarray(im.dataobj).astype(int)[tuple(q[ok].T)]
    return {n: np.isin(vol[k], ids) for n, (k, ids) in LABELS.items()}


def regions(labels, affine):
    """Striatum: caudate, putamen and accumbens. vmPFC: frontal medial and subcallosal cortex, with the
    paracingulate and anterior cingulate gyri in front of y = 24 and up to z = 2, since the paper's own
    "ventromedial prefrontal" peak, (-2, 46, 0) in Supplementary Table 1, has the paracingulate label. The paper
    gives no definition, so both are an assumption."""
    xyz = np.stack([affine[i, 3] + affine[i, i] * g for i, g in enumerate(np.indices(labels["caudate"].shape))])
    low = (xyz[1] >= 24) & (xyz[2] <= 2)
    return {"striatum": labels["caudate"] | labels["putamen"] | labels["accumbens"],
            "vmPFC": labels["frontal medial cortex"] | labels["subcallosal cortex"]
            | (low & (labels["paracingulate gyrus"] | labels["anterior cingulate gyrus"]))}


'''+s[b:]
r("import gzip\nimport io","import gzip\nimport hashlib\nimport io")
r('''largest |Z| of that sign within 8 mm (PEAK MATCH, claims file)."""''','''largest |Z| of that sign within 8 mm (PEAK MATCH, claims file), and how many voxels of that sphere have no
    value, as a participant's images do not reach them."""''')
r("peak[j] if ds else np.nan, float((sg * z[s]).max() * sg)))","peak[j] if ds else np.nan, float(np.nanmax(sg * z[s]) * sg), int(np.isnan(z[s]).sum())))")
r('"clusterZ", "localZ"])','"clusterZ", "localZ", "no_data"])')
s=s.rstrip("\n")+'''


def match_by_chance(z, affine, brain, minvox):
    """Share of the brain's voxels that would count as matched, for a positive and a negative peak: those with a
    surviving cluster of that sign within 8 mm."""
    t, m = clusters(z, affine, minvox)
    out = []
    for sg in (1, -1):
        any_ = np.zeros(z.shape, bool)
        for k in m:
            if t.sign[k] == sg:
                any_ |= m[k]
        d = ndimage.distance_transform_edt(~any_, sampling=np.abs(np.diag(affine)[:3])) if any_.any() else np.full(z.shape, np.inf)
        out.append(float((d[brain] <= 8).mean()))
    return out
'''
r('''registered''','''registered''',s.count("registered"))
r('''    """MNI152 brain (ICBM 2009a symmetric, shipped with nilearn) at 2 mm, and its brain mask."""''','''    """MNI152 brain (ICBM 2009a symmetric, shipped with nilearn) at 2 mm, and its brain mask. FSL's own MNI152
    (6th generation, asymmetric), which the paper used, is another template; the two differ by a few mm."""''')
open(p,"w").write(s)
E
cat > $TMPDIR/w/edit.py <<'E'
import nbformat,subprocess
src=subprocess.run(["git","show","HEAD:entries/pisauro-2017/reproduce_pisauro_2017.ipynb"],capture_output=True,text=True).stdout
nb=nbformat.reads(src,4); C={c.id:c for c in nb.cells}
def rep(i,*prs):
    s=C[i].source
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    C[i].source=s
new=[]
def after(i,cid,kind,src,tags=()):
    c=(nbformat.v4.new_code_cell if kind=="code" else nbformat.v4.new_markdown_cell)(src); c.id=cid
    if tags: c.metadata["tags"]=list(tags)
    nb.cells.insert([x.id for x in nb.cells].index(i)+1,c); C[cid]=c
# ---- montage
s=C["782a8175"].source
s=s.replace("# Electrode names: none in the files. The order is inferred from the correlations between channels.","# Electrode names: none in the files. The names used for channels 21 to 63 were read from the correlations between channels.")
s=s.replace('print("\\nPlaced within 22 degrees of the name used:"','print("\\nPlaced within 22 degrees of the name used (the names came from this fit, so this is not independent):"')
s+='''
# What the fit does not impose: left and right partners in neighbouring channels, and the same answer in two halves of the subjects.
site = lambda n: vbd._unit(np.array([vbd.POS[n]], float))[0]
deg = lambda a, b: np.degrees(np.arccos(np.clip(np.dot(a, b), -1, 1)))
mirror = lambda n: site(n) * np.array([-1, 1, 1])
pairs = lambda nm: sum(deg(mirror(nm[k]), site(nm[k + 1])) <= 22 for k in range(0, 40, 2))        # channels 21-22 to 59-60
nm = [a for a, _ in fitp]
null = [pairs([nm[j] for j in rng.permutation(44)]) for _ in range(2000)]
print(f"\\nChannel pairs 21-22 to 59-60 whose fitted sites mirror each other within 22 degrees: {pairs(nm)} of 20; the same sites in random order give at most {max(null)}")
half = [[a for a, _ in vbd.infer_layout(np.median([eeg[s]["C"] for s in ALL[h::2]], 0))] for h in (0, 1)]
print("Channels 21 to 64 placed within 22 degrees of each other in two halves of the subjects:", sum(deg(site(a), site(b)) <= 22 for a, b in zip(*half)), "of 44")
bc = "Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 TP9 TP10 POz ECG F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 AF8 FT7 FT8 TP7 TP8 PO7 PO8 FT9 FT10 Fpz CPz".split()
def order_r(names):
    w = [i for i, n in enumerate(names) if n in vbd.POS]; V = np.array([site(names[i]) for i in w]); a, b = np.triu_indices(len(w), 1)
    return stats.spearmanr(C[np.ix_(w, w)][a, b], np.arccos(np.clip(V @ V.T, -1, 1))[a, b])[0]
print(f"Spearman r of channel correlation with distance: order used {order_r(vbd.LAYOUT):.2f}, BrainCap MR order {order_r(bc):.2f}, channels 1 to 20 alone {order_r(list(vbd.LAYOUT[:20])):.2f}")
named = {i: n for i, n in enumerate(vbd.LAYOUT) if n in vbd.POS}; sites = list(vbd.POS); far = []
for i in range(20):
    f = vbd.site_fit(C, i, {j: n for j, n in named.items() if j != i}, sites); b = sites[f.argmax()]; far.append((vbd.LAYOUT[i], b, int(round(deg(site(vbd.LAYOUT[i]), site(b))))))
print("Channels 1 to 20, best site from all other named channels, over 30 degrees from the name taken:", [x for x in far if x[2] > 30])
for i in (60, 63):
    f = vbd.site_fit(C, i, named, sites); o = np.argsort(-f)[:5]; w = np.argsort(-C[i])
    print(f"channel {i + 1}: highest correlations {[(vbd.LAYOUT[j], round(float(C[i, j]), 2)) for j in w if j != i][:6]}, lowest {[(vbd.LAYOUT[j], round(float(C[i, j]), 2)) for j in w[::-1][:3]]}; best sites {[(sites[k], round(float(f[k]), 2)) for k in o]}")
print("highest correlation with any other channel, median over the 62 named channels:", round(float(np.median([np.sort(C[i])[-2] for i in named])), 2))'''
C["782a8175"].source=s
# ---- cluster
rep("b93e60f7",('print("\\nM1 P1 L2, electrodes by t:"','''def variant(lab, b, layout):
    cl = vbd.electrode_clusters(b, layout=layout)[0]
    return f"{lab}: positive {[f'{len(g)}: ' + ' '.join(layout[i] for i in g) for g in cl[1]]}, negative {[len(g) for g in cl[-1]]}"
x64 = list(vbd.LAYOUT); x64[63] = "CPz"                   # its best site, though channel 63 has that name
own = list(vbd.LAYOUT[:20]) + [a for a, _ in fitp]        # names 21 to 64 straight from the fit
print("\\nOther electrode positions:")
for L in (1, 2):
    for m in (0, 1):
        print(variant(f"  channel 64 put at its best site, M{m + 1} P1 L{L}", READ[m, 0, L]["b"], x64))
    print(variant(f"  channels 21 to 64 named by the fit alone, M1 P1 L{L}", READ[0, 0, L]["b"], own))
S13 = [s for s in ALL if s != "13"]                       # the other candidate for the subject left out
a13 = np.array([np.nanmean(eeg[s]["E"][~bad[s]], 0) for s in S13])
print("sub-13 left out in place of sub-14:")
for m in (0, 1):
    p13 = vbd.simulate_best(vbd.best_sets(pars, LL[:, :, :, [ALL.index(s) for s in S13]], [0], m), seed_of(FIT) + 1, m)[2]
    for P in (0, 1):
        for L in (1, 2):
            b_, r_ = vbd.fit_electrodes(a13, p13[:, P], L); g_ = max(vbd.electrode_clusters(b_)[0][1], key=len)
            print(variant(f"  M{m + 1} P{P + 1} L{L}", b_, vbd.LAYOUT) + f"; r = {r_[:, g_].mean():.3f}, best electrode {r_[:, g_].max(1).mean():.3f}")
print("\\nM1 P1 L2, electrodes by t:"'''))
# ---- EEG variants
rep("cbc1a7f6",('**{f"seed +{k}": setup(MAIN, k) for k in SEEDS[1:]}}','**{f"seed +{k}": setup(MAIN, k) for k in SEEDS[1:]}, "no late": (TR, NDT)}\nLATE = {s: (T_[s].rt > 1250).values for s in SUBS}\nout_of = lambda v, s: bad[s] | LATE[s] if v == "no late" else bad[s]          # "no late" leaves out responses after 1.25 s'),
 ("return {s: eeg[s][\"E\"][:, best[i]] for","return {s: eeg[s][\"E\"][:, best[i]].copy() for"),
 ("k = np.asarray(sel(d)) & ~bad[s]","k = np.asarray(sel(d)) & ~out_of(var, s)"))
rep("a454ca81",("for v in VAR:","print('Mean length of the window (ms), main:', {k: int(np.mean([T_[s].rt[np.asarray(SPLIT[k](T_[s])) & ~bad[s]].mean() - NDT[s] * 1000 for s in SUBS])) for k in ('fast', 'slow', 'easy', 'hard')}, '(W2), 500 (W1)')\nfor v in VAR:"))
C["a454ca81"].source+='''
# W2 is shorter for fast than for slow trials. One window for both trial groups, as a check: that of the faster group, and that of all trials.
def same_window(a, b, how, late):
    q = []
    for s in SUBS:
        d = T_[s]; ok_ = ~bad[s] & ~(LATE[s] & late); k = [np.asarray(SPLIT[c](d)) & ok_ for c in (a, b)]
        rt = min(d.rt[w].mean() for w in k) if how == "faster" else d.rt[ok_].mean()
        q.append(np.subtract(*[vbd.slope(np.nanmean(TR[s][w], 0), -(rt - (NDT[s] * 1000 - 100)), -100) for w in k]))
    return np.array(q)
for late in (False, True):
    for how in ("faster", "all"):
        r_, d_ = same_window("fast", "slow", how, late), same_window("easy", "hard", how, late); t = stats.ttest_rel(r_, d_)
        print(f"one window, that of {how} trials{', no late' if late else ''}: fast - slow {r_.mean():.2f} (p = {stats.ttest_1samp(r_, 0).pvalue:.2g}), easy - hard {d_.mean():.2f} (p = {stats.ttest_1samp(d_, 0).pvalue:.2g}); "
              f"difference {(r_ - d_).mean():.2f}, p = {t.pvalue:.2g}; {(r_ > d_).sum()} of 21")'''
rep("7e0ed766",("for v in VAR:","R2C = {}\nfor v in VAR:"),("        print(f\"{v}, W{w + 1}: r_pb","        R2C[v, w] = (vbd.pbcor(x, acc), *out[0])\n        print(f\"{v}, W{w + 1}: r_pb"))
rep("9d1b3a44",("q[bad[s]] = np.nan","q[out_of(var, s)] = np.nan"))
rep("685e9843",("for v in VAR:","AR = {}\nfor v in VAR:"),("        print(f\"{v}, {p_} past","        AR[v, p_] = q[:, 0].mean()\n        print(f\"{v}, {p_} past"))
rep("4aca6874",("for v in VAR:","AL = {}\nfor v in VAR:"),("        print(f\"{v}, {nm}: mean","        AL[v, key] = np.mean(q)\n        print(f\"{v}, {nm}: mean"))
after("305962a0","9e1f0c21","markdown","""### How far the EEG claims depend on the model fit and the electrode

Each criterion is applied under every fit and electrode choice. Outcomes in the record follow the main reading and the claim's own seed. A result that is better only under M2, L2 or another seed is not adopted, for any claim, since these are not readings that the slope claims' criteria list. (`fig1c-centroparietal-cluster` does list L1 and L2.)""")
after("9e1f0c21","9e1f0c22","code",'''def both(a, b, w=("W1", "W2")):
    return "both" if a and b else w[0] + " only" if a else w[1] + " only" if b else "neither"
rows = {}
for v in VAR:
    gap = lambda a, b: CO[v][a][1].mean(0) - CO[v][b][1].mean(0)
    rt_, vd_ = gap("fast", "slow"), gap("easy", "hard"); at_ = []
    for a, b in (("fast", "slow"), ("easy", "hard")):
        df = CO[v][a][0].mean(0) - CO[v][b][0].mean(0); w = np.abs(df[vbd.WIN]).max(); at_.append((abs(df[vbd.EPOCH == 0][0]) < w, abs(df[np.abs(vbd.EPOCH + 100) <= 25].mean()) < w))
    q = slope_rt(SL[v], "all")[0]; sh_, lo_ = (slope_rt(SL[v], k)[0]["ac"] for k in ("short", "long"))
    tests = sh_[1] >= 0.05 and lo_[1] < 0.05 and lo_[0] < 0
    c2 = [(abs(R2C[v, w][0] - 0.53) <= 0.053, R2C[v, w][1] > 0) for w in (0, 1)]
    rows[v] = {"fast > slow": both(*(rt_ > 0)), "easy > hard": both(*(vd_ > 0)), "RT > VD": both(*(rt_ > vd_)),
               "convergence": both(at_[0][0] and at_[1][0], at_[0][1] and at_[1][1], ("(a)", "(b)")),
               "slope-accuracy": "reproduced" if any(a and b for a, b in c2) else "partial" if any(b for _, b in c2) else "not",
               "slope-RT": "reproduced" if any(abs(x[0] + 0.13) <= 0.013 and x[1] < 0.05 for x in q.values()) else "partial" if any(-0.3 < x[0] < 0 and x[1] < 0.05 for x in q.values()) else "not",
               "short/long": "reproduced" if tests and abs(sh_[0] + 0.06) <= 0.006 and abs(lo_[0] + 0.21) <= 0.021 else "partial" if tests else "not",
               "serial": f"{AR[v, 4]:.4f} {'within' if AR[v, 4] <= 0.0209 else 'above'}", "alpha": f"{AL[v, 'A7']:.4f} {'within' if AL[v, 'A7'] <= 0.0088 else 'above'}"}
print(pd.DataFrame(rows).T.to_string())
print("\\nW1, W2: the readings of the slope window under which the direction holds. (a), (b): the readings of the time of decision under which both splits converge. serial, alpha: mean R2 and its bound (0.0209, 0.0088).")''')
# ---- fMRI
rep("b5f062d9",('''p.map(vbd.subject_glm, [files] * 22, ALL, *zip(*[ARGS[s] for s in ALL]))''','''p.map(vbd.subject_glm, [files] * 22, ALL, *zip(*[ARGS[s] for s in ALL]), [bad[s] for s in ALL], [REG_SEEDS] * 22)'''),
 ('ARGS = {s: fmri_args(s) for s in ALL}','ARGS = {s: fmri_args(s) for s in ALL}\nREG_SEEDS = (0, 1000)                                     # the registration samples its metric at random\nfor s in ALL:\n    eeg[s] = None                                         # the epochs are not needed below'),
 ('round(FM[s]["r_t1"], 3) for s in ALL})','round(FM[s]["r_t1"][0], 3) for s in ALL}); print("  with registration seed +1000:", {s: round(FM[s]["r_t1"][1000], 3) for s in ALL})'),
 ('{"main": eeg[s]["E"][:, max(READ[MAIN]["big"], key=lambda i: r[i])]}','{"main": eeg[s]["E"][:, max(READ[MAIN]["big"], key=lambda i: r[i])].copy()}'))
rep("105995be",('FM["25"]["samplers"][r]','FM["25"]["samplers"][0][r]'))
after("105995be","9e1f0c23","code",'''# Registration at the pMFC: mean EPI of each subject in MNI space against that of the others, and the group mean on the template.
EPI = np.stack([FM[s]["epi"] for s in SUBS]); vox = np.argwhere(brain) @ AF[:3, :3].T + AF[:3, 3]
near_ = ((vox - np.array(vbd.PMFC)) ** 2).sum(1) <= 20**2; okv = np.isfinite(EPI).all(0)
loo = lambda k: [np.corrcoef(EPI[i, k], np.delete(EPI, i, 0)[:, k].mean(0))[0, 1] for i in range(len(SUBS))]
a, b = loo(okv), loo(okv & near_)
print(f"mean EPI of a subject against the mean of the others, r over the brain: median {np.median(a):.3f}, lowest {min(a):.3f} (sub-{SUBS[int(np.argmin(a))]}); within 20 mm of (8, 2, 40): median {np.median(b):.3f}, lowest {min(b):.3f} (sub-{SUBS[int(np.argmin(b))]})")
print("subjects with data in every voxel of the 8 mm sphere at (8, 2, 40):", int(np.isfinite(EPI[:, vbd.sphere(vbd.PMFC, 8, brain, AF)[brain]]).all(1).sum()), "of", len(SUBS))
vol = np.zeros(brain.shape); vol[brain] = np.nan_to_num(np.nanmean(EPI, 0)); tv = np.asarray(tim.dataobj)
fig, ax = plt.subplots(2, 3, figsize=(11, 7))
for j, (d_, mm) in enumerate(zip((0, 1, 2), vbd.PMFC)):
    k = int(round((mm - AF[d_, 3]) / AF[d_, d_])); u, w = np.take(tv, k, d_).T, np.take(vol, k, d_).T; c_ = [q for q in range(3) if q != d_]
    for i, im_ in enumerate((u, w)):
        ax[i, j].imshow(im_, cmap="gray", origin="lower"); ax[i, j].contour(u, levels=[0.45 * tv.max(), 0.75 * tv.max()], colors=["c", "y"], linewidths=0.5)
        ax[i, j].plot(*[(vbd.PMFC[q] - AF[q, 3]) / AF[q, q] for q in c_], "r+", ms=10); ax[i, j].axis("off"); ax[i, j].set_title(f"{('template', 'group mean EPI')[i]}, {'xyz'[d_]} = {mm}", fontsize=9)
plt.tight_layout(); plt.show()''',["sanity"])
rep("58074243",('"G1, M2": zmap("M2", 0), "G1, L2": zmap("L2", 0), "G1, 22 subjects": zmap("G1", 0, ALL)}','''"G1, M2": zmap("M2:G1", 0), "G1, L2": zmap("L2:G1", 0),
        "G1, no noisy trials": zmap("no noisy", 0), "G1, no late responses": zmap("no late", 0), "G1, neither": zmap("no noisy, no late", 0),
        "G1, registration seed +1000": zmap("G1, registration +1000", 0), "G1, 22 subjects": zmap("G1", 0, ALL), "G1, sub-13 left out for sub-14": zmap("G1", 0, S13)}'''),
 ("PMFC, LING, PREC = (8, 2, 40),","PMFC, LING, PREC = vbd.PMFC,"))
rep("8cf45978",('''    return np.array([np.nanmean(MAPS[s][m][0][:, ROI[brain]], 1) for s in SUBS])''','''    return np.array([FM[s]["roi"][m] for s in SUBS])'''),
 ('("G2", "(a) as built, demeaned VD and RT")):','("G2", "(a) as built, demeaned VD and RT"), ("M2:G1", "(a) as built, M2"), ("M2:G1_sc", "(b) same height, M2"), ("L2:G1", "(a) as built, L2"), ("L2:G1_sc", "(b) same height, L2")):'))
C["441a25ea"].source+='''
for v_ in ("M2", "L2"):
    z = zmap(v_ + ":noVDRT", 0); print(f"{v_}: max Z within 8 mm of the pMFC peak {at(z, PMFC)[0]:.2f}; surviving there {surviving(z, PMFC, 76)}; surviving clusters elsewhere (V1) {len(table(z, 76))}")'''
rep("b617000f",('for lab, zs, zl in (("(a) one GLM", zmap("split", 0), zmap("split", 1)), ("(b) separate GLMs", zmap("short", 0), zmap("long", 0))):','for lab, zs, zl in ((f"{a}{q}", zmap(p_ + x, i), zmap(p_ + y, j)) for q, p_ in (("", ""), (", M2", "M2:"), (", L2", "L2:")) for a, x, i, y, j in (("(a) one GLM", "split", 0, "split", 1), ("(b) separate GLMs", "short", 0, "long", 0))):'))
rep("0edf9e99",('''    for sc, l2 in''','''    for q_ in ("M2", "L2"):
        print(f"{lab}, {q_}: " + "; ".join(f"{l2} t(20) = {t.statistic:.2f}, p = {t.pvalue:.2f}" for sc, l2 in (("", "(d)"), ("_sc", "(e)")) for r_ in [roi_betas(f"{q_}:{m}{sc}")] for t in [stats.ttest_rel(r_[:, 0], r_[:, 4])]))
    for sc, l2 in'''),('at(zmap(m, 4), PMFC)','at(zmap(m, 0), PMFC)'))
C["009c011c"].source='''JOBS = {}
for s in SUBS:
    d, tr_s, nd_s = ARGS[s]; S0, S1 = FM[s]["samplers"][0], FM[s]["samplers"][1000]
    JOBS[s] = {"own seeds": ("main", S0, vbd.seed_voxels(MAPS[s]["G1"], brain, AF, ROI)), "whole sphere": ("main", S0, (ROI[brain], 0)),
               "own seeds, M2": ("M2", S0, vbd.seed_voxels(MAPS[s]["M2:G1"], brain, AF, ROI)), "own seeds, L2": ("L2", S0, vbd.seed_voxels(MAPS[s]["L2:G1"], brain, AF, ROI)),
               "own seeds, registration +1000": ("main", S1, vbd.seed_voxels(MAPS[s]["G1, registration +1000"], brain, AF, ROI))}
for n_ in JOBS[SUBS[0]]:
    if n_ != "whole sphere":
        k = {s: JOBS[s][n_][2][1] for s in SUBS}; print(f"{n_}: voxels of the subject's EEG map in the sphere (P < 0.05, more than 10) {({s: v for s, v in k.items() if v})}; whole sphere used for {sum(v == 0 for v in k.values())} of 21")
with pool(4) as p:
    PPI = dict(zip(SUBS, p.map(vbd.subject_ppi, [files] * 21, SUBS, [ARGS[s][0] for s in SUBS],
                               [{n_: (ARGS[s][1][x], ARGS[s][2][x], S_, seed[0]) for n_, (x, S_, seed) in JOBS[s].items()} for s in SUBS])))
PP = {n_: {s: PPI[s][n_] for s in SUBS} for n_ in JOBS[SUBS[0]]}
clock("PPI")'''
C["a64a52fd"].source='''LAB = vbd.atlas_labels(brain, AF); REG = vbd.regions(LAB, AF); ZP = {}
print("volume of the regions (cm3):", {k: round(float(v.sum() * 0.008), 1) for k, v in REG.items()})
for lab, src in PP.items():
    for m in vbd.PPI_MODELS:
        z = zmap(m, 0, src=src); ZP[lab, m] = z; t, ms = vbd.clusters(z, AF, 76); has = {k: [] for k in REG}
        for k in ms:
            n_ = {q: int((ms[k] & REG[q]).sum()) for q in REG}
            if t.sign[k] < 0 and sum(n_.values()):
                has[max(n_, key=n_.get)].append(int(t.voxels[k]))           # a cluster counts once, for the region that holds more of it
        print(f"\\n({m[0]})({m[1]}), {lab}: " + "; ".join(f"min Z in {k} {np.nanmin(z[v]):.2f}" for k, v in REG.items()) + f"; surviving clusters {len(t)}, positive {int((t.sign > 0).sum())}; negative clusters by region {has}")
        for k in ms:
            n_ = {q: int((ms[k] & REG[q]).sum()) for q in REG}
            if t.sign[k] < 0 and sum(n_.values()):
                xyz = np.argwhere(ms[k]) @ AF[:3, :3].T + AF[:3, 3]; c_ = xyz.mean(0)
                print(f"   {t.voxels[k]} voxels, peak Z {t.peakZ[k]:.2f} at ({t.x[k]}, {t.y[k]}, {t.z[k]}), centre ({c_[0]:.0f}, {c_[1]:.0f}, {c_[2]:.0f}), " + ", ".join(f"{c} {int(lo)} to {int(hi)}" for c, lo, hi in zip("xyz", xyz.min(0), xyz.max(0)))
                      + f"; survives V2: {bool(t.voxels[k] >= vbd.MIN_VOX['V2'])}; voxels in {n_}; by atlas label {({q: int((ms[k] & v).sum()) for q, v in LAB.items() if (ms[k] & v).any()})}, no label {int((ms[k] & ~np.logical_or.reduce(list(LAB.values()))).sum())}")
print("\\nall clusters of (b)(c), own seeds:"); print(table(ZP["own seeds", "bc"], 76).to_string(index=False))'''
rep("948fcf9e",('vbd.clusters(ZP["sub", m], AF, 76)','vbd.clusters(ZP["own seeds", m], AF, 76)'),("in the vmPFC box:","in vmPFC:"))
rep("5b85882d",('''    f = np.mean(np.abs''','''    i = ("EEG", "VSTIM", "VD", "RT").index(c)
    print("other fits and registration, G1 V1:", {k: int(vbd.match_table(zmap(m, i), AF, PEAKS[c], 76).matched.sum()) for k, m in (("M2", "M2:G1"), ("L2", "L2:G1"), ("registration +1000", "G1, registration +1000"))})
    for g in ("G1", "G2"):
        q = vbd.match_by_chance(ZM[g, c], AF, brain, 76); n_ = [sum(p_[3] == s_ for p_ in PEAKS[c]) for s_ in (1, -1)]; t_ = table(ZM[g, c], 76)
        print(f"{g} V1: a random brain voxel would match a positive peak with probability {q[0]:.2f} and a negative one with {q[1]:.2f}, so {q[0] * n_[0] + q[1] * n_[1]:.1f} of {sum(n_)} by chance; largest cluster {int(t_.voxels.iloc[0])} voxels, {t_.voxels.iloc[0] / brain.sum():.0%} of the brain")
    f = np.mean(np.abs'''))
exec(open(__file__.replace("edit.py","texts.py")).read()) if __import__("os").path.exists(__file__.replace("edit.py","texts.py")) else None
nbformat.validate(nb); nbformat.write(nb,"entries/pisauro-2017/reproduce_pisauro_2017.ipynb"); print(len(nb.cells))
E
python3 $TMPDIR/w/edit.py
# dev export
cat > $TMPDIR/w/export.py <<'E'
import nbformat,sys,os
nb=nbformat.read("entries/pisauro-2017/reproduce_pisauro_2017.ipynb",4); W=os.environ["TMPDIR"]+"/w/"
ids=[c.id for c in nb.cells]; a,b=sys.argv[1],sys.argv[2]
for c in nb.cells[ids.index(a):ids.index(b)+1]:
    if c.cell_type=="code": print(f'# ==== {c.id}\nprint("#### {c.id} {c.metadata.get("tags","")}",flush=True)\n'+c.source+"\n")
E
date -u
```

```
134
Thu Dec 31 16:37:33 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/dev.py <<'E'
# usage: dev.py lastcell  ; runs a shortened copy of the notebook, using caches in TMPDIR
import nbformat,sys,os,time
from nbclient import NotebookClient
W=os.environ["TMPDIR"]+"/w/"; R=os.getcwd(); nb=nbformat.read("entries/pisauro-2017/reproduce_pisauro_2017.ipynb",4)
ids=[c.id for c in nb.cells]; last=ids.index(sys.argv[1]); skip={"554f6829"}|set(sys.argv[2:])
out=[]
for c in nb.cells[:last+1]:
    if c.cell_type!="code" or c.id in skip: continue
    s=c.source
    if c.id=="235055c4": s=s.replace("SEEDS = [0, 1000, 2000, 3000, 4000]","SEEDS = [0, 1000]").replace("os.environ[k] = \"1\"","os.environ[k] = \"1\"")
    if c.id=="59004362": s=s.replace("pars, LL = vbd.fit_models(D, ALL, seed_of(FIT), theta=[1.0])",f"import pickle; pars, LL, _ = pickle.load(open('{W}fit.pkl','rb'))")
    if c.id=="a1882a83": s=s.replace("for s, (E, A7, A5, C, i) in zip(ALL, p.map(vbd.load_subject_eeg, [files] * len(ALL), ALL, [tables[s] for s in ALL])):",f"import pickle\n    for s, (E, A7, A5, C, i) in ((s, pickle.load(open(f'{W}eeg_{{s}}.pkl','rb'))[2]) for s in ALL):")
    if c.id=="b5f062d9":
        f=W+"FM.pkl"
        a=s.index("with pool(4)"); b=s.index('clock("first and')
        blk=s[a:b]
        if os.path.exists(f): s=s[:a]+f"import pickle; FM = pickle.load(open('{f}','rb'))\n"+s[b:]
        else: s=s[:b]+f"import pickle; pickle.dump(FM, open('{f}','wb'), 4)\n"+s[b:]
    if c.id=="009c011c":
        f=W+"PPI.pkl"; a=s.index("with pool(4)"); b=s.index("PP = {")
        s=s[:a]+f"import pickle; PPI = pickle.load(open('{f}','rb'))\n"+s[b:] if os.path.exists(f) else s[:b]+f"import pickle; pickle.dump(PPI, open('{f}','wb'), 4)\n"+s[b:]
    n=nbformat.v4.new_code_cell(s); n.id=c.id; out.append(n)
d=nbformat.v4.new_notebook(cells=out,metadata=nb.metadata)
t=time.time()
try: NotebookClient(d,timeout=7000,resources={"metadata":{"path":R+"/entries/pisauro-2017"}}).execute()
except Exception as e: print("FAILED",str(e)[-2500:])
nbformat.write(d,W+"dev.ipynb")
o=[]
for c in d.cells:
    o.append(f"\n===== {c.id}")
    for x in c.outputs:
        if x.output_type=="stream": o.append(x.text)
        elif "image/png" in x.get("data",{}):
            import base64; open(W+f"fig_{c.id}.png","wb").write(base64.b64decode(x.data["image/png"])); o.append("[png]")
open(W+"dev.txt","w").write("\n".join(o)); print("time",round(time.time()-t))
E
time executed/pisauro-2017/.venv/bin/python $TMPDIR/w/dev.py 9e1f0c22; f=$TMPDIR/w/dev.txt; for i in 782a8175 b93e60f7 a454ca81 9e1f0c22; do sed -n "/^===== $i/,/^===== /p" $f | cut -c1-700; done | grep -v "^ *[2-6][0-9]  "
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
time 166

real	2m46.327s
user	6m11.331s
sys	0m2.645s
===== 782a8175
Variables in an EEG file: Y (64 x samples), fd, fs, fsr, crr_channels, chnan, nanidx; no electrode names, no montage file
 channel used best_fit  fit_r  deg_apart

Placed within 22 degrees of the name used (the names came from this fit, so this is not independent): 39 of 42
Spearman r of channel correlation with distance: -0.25; 200 random orders give -0.08 to 0.05


Channel pairs 21-22 to 59-60 whose fitted sites mirror each other within 22 degrees: 16 of 20; the same sites in random order give at most 5

Channels 21 to 64 placed within 22 degrees of each other in two halves of the subjects: 33 of 44
Spearman r of channel correlation with distance: order used -0.25, BrainCap MR order -0.11, channels 1 to 20 alone -0.01
Channels 1 to 20, best site from all other named channels, over 30 degrees from the name taken: [('Fp1', 'P4', 141), ('Fp2', 'CP1', 116), ('F8', 'C5', 137)]
channel 61: highest correlations [('X64', 0.26), ('AF1', 0.17), ('Fz', 0.17), ('CPz', 0.12), ('CP1', 0.11), ('CP5', 0.11)], lowest [('AF7', -0.32), ('P8', -0.18), ('AF8', -0.18)]; best sites [('CPz', 0.36), ('Cz', 0.36), ('C2', 0.35), ('CP2', 0.34), ('FCz', 0.32)]
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd  (while true; do echo "$(date -u +%H:%M) $(free -m | awk 'NR==2{print $7}')"; sleep 60; done > $TMPDIR/w/mem.log) & M=$!; executed/pisauro-2017/.venv/bin/python $TMPDIR/w/dev.py 009c011c 7e0ed766 2>&1 | grep -v WARN; kill $M; sort -k2 -n $TMPDIR/w/mem.log | head -3; grep "min\]" $TMPDIR/w/dev.txt; sed -n "/^===== b5f062d9/,\$p" $TMPDIR/w/dev.txt | cut -c1-900 | grep -v "^sub-" | head -120; date -u
```

```
FAILED 209 else 'above'}", "alpha": f"{AL[v, 'A7']:.4f} {'within' if AL[v, 'A7'] <= 0.0088 else 'above'}"}
print(pd.DataFrame(rows).T.to_string())
print("\nW1, W2: the readings of the slope window under which the direction holds. (a), (b): the readings of the time of decision under which both splits converge. serial, alpha: mean R2 and its bound (0.0209, 0.0088).")
------------------


[31m---------------------------------------------------------------------------[39m
[31mNameError[39m                                 Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[29][39m[32m, line 11[39m
[32m      7[39m     [38;5;28;01mfor[39;00m a, b [38;5;28;01min[39;00m (([33m"fast"[39m, [33m"slow"[39m), ([33m"easy"[39m, [33m"hard"[39m)):
[32m      8[39m         df = CO[v][a][[32m0[39m].mean([32m0[39m) - CO[v][b][[32m0[39m].mean([32m0[39m); w = np.abs(df[vbd.WIN]).max(); at_.append((abs(df[vbd.EPOCH == [32m0[39m][[32m0[39m]) < w, abs(df[np.abs(vbd.EPOCH + [32m100[39m) <= [32m25[39m].mean()) < w))
[32m      9[39m     q = slope_rt(SL[v], [33m"all"[39m)[[32m0[39m]; sh_, lo_ = (slope_rt(SL[v], k)[[32m0[39m][[33m"ac"[39m] [38;5;28;01mfor[39;00m k [38;5;28;01min[39;00m ([33m"short"[39m, [33m"long"[39m))
[32m     10[39m     tests = sh_[[32m1[39m] >= [32m0.05[39m [38;5;28;01mand[39;00m lo_[[32m1[39m] < [32m0.05[39m [38;5;28;01mand[39;00m lo_[[32m0[39m] < [32m0[39m
[32m---> [39m[32m11[39m     c2 = [(abs(R2C[v, w][[32m0[39m] - [32m0.53[39m) <= [32m0.053[39m, R2C[v, w][[32m1[39m] > [32m0[39m) [38;5;28;01mfor[39;00m w [38;5;28;01min[39;00m ([32m0[39m, [32m1[39m)]
[32m     12[39m     rows[v] = {"fast > slow": both(*(rt_ > 0)), "easy > hard": both(*(vd_ > 0)), "RT > VD": both(*(rt_ > vd_)),
[32m     13[39m                [33m"convergence"[39m: both(at_[[32m0[39m][[32m0[39m] [38;5;28;01mand[39;00m at_[[32m1[39m][[32m0[39m], at_[[32m0[39m][[32m1[39m] [38;5;28;
[... 44 more lines not kept]
```

**Agent**

I skipped a cell that a later one needs. I'll drop the seed repeats in the dev copy too, which saves two minutes per pass.

**Agent calls Bash**

```bash
cd  sed -i 's/"SEEDS = \[0, 1000\]"/"SEEDS = [0]"/' $TMPDIR/w/dev.py; (while true; do echo "$(date -u +%H:%M) $(free -m | awk 'NR==2{print $7}')"; sleep 30; done > $TMPDIR/w/mem.log) & M=$!; executed/pisauro-2017/.venv/bin/python $TMPDIR/w/dev.py 009c011c 7e0ed766 9e1f0c22 2>&1 | grep -v WARN; kill $M; sort -k2 -n $TMPDIR/w/mem.log | head -3; grep "min\]" $TMPDIR/w/dev.txt; sed -n "/^===== b5f062d9/,\$p" $TMPDIR/w/dev.txt | cut -c1-900 | grep -v "^sub-" | head -190; date -u
```

```
entries/pisauro-2017/vbd.py:938: RuntimeWarning: Mean of empty slice
  epi=np.nanmean(epi, 0), roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})
entries/pisauro-2017/vbd.py:938: RuntimeWarning: Mean of empty slice
  epi=np.nanmean(epi, 0), roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})
entries/pisauro-2017/vbd.py:938: RuntimeWarning: Mean of empty slice
  epi=np.nanmean(epi, 0), roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})
entries/pisauro-2017/vbd.py:938: RuntimeWarning: Mean of empty slice
  epi=np.nanmean(epi, 0), roi_vol=roi_vol, spread=spread, volumes={r: len(Y[r]) for r in runs})
time 2577
17:25 4593
17:23 4756
17:23 5090
[0.1 min] 184 files in ds002734 1.0.2; trial tables of 22 subjects read
[0.2 min] EEG read
[0.3 min] model grid fitted for 22 subjects
[1.4 min] five seeds
[27.2 min] first and second levels
[42.9 min] PPI
===== b5f062d9
entries/pisauro-2017/vbd.py:938: RuntimeWarning: Mean of empty slice
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp entries/pisauro-2017/vbd.py $TMPDIR/w/vbd_old.py; python3 - <<'E'
p="entries/pisauro-2017/vbd.py"; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
a=s.index("    T, P = X.shape\n    M = int(round(np.sqrt(T)))"); b=s.index("def to_ants(")
s=s[:a]+'''    T, P = X.shape
    M = int(round(np.sqrt(T)))
    nf = sfft.next_fast_len(2 * T, real=True)
    FX = sfft.rfft(X, nf, axis=0)
    FY = film_fft(Y) if FY is None else FY
    mult = np.full(len(FX), 2.0)                                   # each frequency stands for itself and its mirror
    mult[0] = 1
    if nf % 2 == 0:
        mult[-1] = 1
    cos = np.cos(2 * np.pi * np.outer(np.arange(len(FX)), np.arange(M + 1)) / nf)
    b0 = np.linalg.pinv(X) @ Y
    Rr = FY.real - (FX.real @ b0).astype(np.float32)               # transform of the OLS residuals
    Ri = FY.imag - (FX.imag @ b0).astype(np.float32)
    ac = (cos.T * mult / nf).astype(np.float32) @ (Rr * Rr + Ri * Ri)
    ac = ac / np.maximum(ac[0], 1e-20)
    sg = 5.0 / np.asarray(zooms[:3])
    vol = np.zeros(mask.shape, np.float32)
    vol[mask] = 1
    den = ndimage.gaussian_filter(vol, sg)[mask]
    A = np.empty((M + 1, Y.shape[1]), np.float32)
    A[0] = 1
    for l in range(1, M + 1):
        vol[:] = 0
        vol[mask] = ac[l]
        A[l] = ndimage.gaussian_filter(vol, sg)[mask] / den * 0.5 * (1 + np.cos(np.pi * l / M))
    W = 1 / np.maximum((cos * np.r_[1, np.full(M, 2.0)]).astype(np.float32) @ A, 0.02)      # (freq, voxel): inverse spectrum
    XX = np.stack([(FX[:, i].conj() * FX[:, j]).real * mult for i in range(P) for j in range(P)]) / nf
    XtX = (XX.astype(np.float32) @ W).reshape(P, P, -1).transpose(2, 0, 1).astype(float)
    W *= (mult / nf).astype(np.float32)[:, None]
    Yr, Yi = FY.real * W, FY.imag * W
    XtY = (FX.real.T.astype(np.float32) @ Yr + FX.imag.T.astype(np.float32) @ Yi).T.astype(float)
    YtY = np.einsum("fv,fv->v", FY.real, Yr) + np.einsum("fv,fv->v", FY.imag, Yi)
    inv = np.linalg.inv(XtX)
    b = np.einsum("vij,vj->vi", inv, XtY)
    s2 = np.maximum(YtY - (b * XtY).sum(1), 1e-12) / (T - P - 1)
    return b.T.astype(np.float32), (np.einsum("vii->vi", inv) * s2[:, None]).T.astype(np.float32)


'''+s[b:]
a=s.index("    for _ in range(iters):                                        # Fisher"); b=s.index("    w = 1 / (v + t2)\n    m = (w * b).sum(0) / w.sum(0)\n    t = m")
s=s[:a]+'''    for _ in range(iters):                                        # Fisher scoring for REML
        w = 1 / (v + t2)
        w2 = w * w
        s1, s2, s3 = w.sum(0), w2.sum(0), np.einsum("sv,sv->v", w2, w)
        e = b - np.einsum("sv,sv->v", w, b) / s1
        q = np.einsum("sv,sv->v", w2, e * e) - (s1 - s2 / s1)
        t2 = np.maximum(t2 + q / (s2 - 2 * s3 / s1 + (s2 / s1) ** 2), 0)
'''+s[b:]
# noisy trials out of the main EEG regressor
r('trace enters every model of MODELS. The others do too, except G2, as "<name>:<model>". Three variants of\n    G1 with the main trace leave trials out: "no noisy" (noisy trials, from the EEG regressor), "no late"\n    (responses after RT_LIMIT, from all regressors) and "no noisy, no late". Returns a dict with `maps`',
  'trace enters every model of MODELS. The others do too, except G2, as "<name>:<model>". Noisy trials are\n    left out of the EEG and boundary regressors (Methods, EEG data analysis: "We excluded noisy trials"; their\n    onsets stay in the other regressors). Two variants of G1 with the main trace: "noisy kept", and "no late"\n    (responses after RT_LIMIT left out of all regressors). Returns a dict with `maps`')
r("ns = neural_series(dr, tr[k], ndt[name], T, drop)","ns = neural_series(dr, tr[k], ndt[name], T, drop, nr)")
a=s.index('        todo += [("no noisy"'); b=s.index("        for m, cols, ns in todo:")
s=s[:a]+'''        todo += [("noisy kept", MODELS["G1"], neural_series(dr, traces["main"][k], ndt["main"], T, drop)),
                 ("no late", MODELS["G1"], neural_series(dl, tl, ndt["main"], T, drop, nr[early]))]
'''+s[b:]
r('[0] if m[:3] == "no " else slice(None)','[0] if m in ("noisy kept", "no late") else slice(None)')
r("that are left out of the EEG and boundary regressors only (the variant without noisy trials)","that are left out of the EEG and boundary regressors only (noisy trials)")
r("def subject_ppi(files, sub, d, jobs):","def subject_ppi(files, sub, d, jobs, noisy):")
r("trace[k], ndt, T, OFFSET.get(sub, DROPPED))","trace[k], ndt, T, OFFSET.get(sub, DROPPED), noisy[k])")
r("regressors of the main model; c,","regressors of the main model (noisy trials left out of its EEG regressor); c,")
r('''    maps, roi = {}, {}
''','''    maps, roi = {}, {}
    epi, seen = np.nan_to_num(np.stack(epi)), np.isfinite(epi)
    epi = np.where(seen.any(0), epi.sum(0) / np.maximum(seen.sum(0), 1), np.nan)
''')
r("epi=np.nanmean(epi, 0)","epi=epi")
open(p,"w").write(s)
p="%s/w/edit.py"%__import__("os").environ["TMPDIR"]; s=open(p).read()
r('''"G1, no noisy trials": zmap("no noisy", 0), "G1, no late responses": zmap("no late", 0), "G1, neither": zmap("no noisy, no late", 0),''','''"G1, noisy trials kept": zmap("noisy kept", 0), "G1, no late responses": zmap("no late", 0),''')
r("for n_, (x, S_, seed) in JOBS[s].items()} for s in SUBS])))","for n_, (x, S_, seed) in JOBS[s].items()} for s in SUBS], [bad[s] for s in SUBS])))")
open(p,"w").write(s)
E
cat > $TMPDIR/w/cmp.py <<'E'
import os,sys,time,pickle,importlib.util as iu
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[k]="1"
import numpy as np
W=os.environ["TMPDIR"]+"/w/"
def L(n,p):
    q=iu.spec_from_file_location(n,p); m=iu.module_from_spec(q); q.loader.exec_module(m); return m
o=L("o",W+"vbd_old.py"); n=L("n","entries/pisauro-2017/vbd.py"); fl=pickle.load(open(W+"files.pkl","rb"))
Y,mask,Q,hd=n.load_bold(fl,"06",1); y=Y-Y.mean(0); FY=n.film_fft(y); rng=np.random.default_rng(0)
X=np.stack([np.convolve(rng.normal(size=len(y)),np.ones(4),"same") for _ in range(4)],1)*np.array([1,9,.1,30]); X-=X.mean(0); z=hd.get_zooms()[:3]
t=time.time(); a=o.film(y,X,mask,z,FY); t1=time.time(); b=n.film(y,X,mask,z,FY); t2=time.time()
za,zb=(q[0]/np.sqrt(q[1]) for q in (a,b)); print("film s",t1-t,t2-t1,"max |dZ|",np.abs(za-zb).max())
B=rng.normal(size=(21,200000)); V=rng.gamma(2,.4,size=B.shape); t=time.time(); a=o.flame1(B,V)[0]; t1=time.time(); b=n.flame1(B,V)[0]; print("flame s",t1-t,time.time()-t1,"max |dZ|",np.abs(a-b).max())
E
executed/pisauro-2017/.venv/bin/python $TMPDIR/w/cmp.py; sed -n "/^===== b617000f/,\$p" $TMPDIR/w/dev.txt | cut -c1-600; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig_9e1f0c23.png"
}
```

```
film s 1.282315969467163 0.5329034328460693 max |dZ| 5.841255e-06
flame s 4.71403431892395 1.4747319221496582 max |dZ| 1.2612133559741778e-13
===== b617000f
(a) one GLM, short RT: max Z within 8 mm of the pMFC peak 1.96; surviving there V1 [], V2 []
(a) one GLM, long RT: max Z within 8 mm of the pMFC peak 0.91; surviving there V1 [], V2 []
   voxels above 2.57 in both maps, whole brain: 7 ; in the 8 mm sphere: 0

(b) separate GLMs, short RT: max Z within 8 mm of the pMFC peak 2.06; surviving there V1 [], V2 []
(b) separate GLMs, long RT: max Z within 8 mm of the pMFC peak 0.93; surviving there V1 [], V2 []
   voxels above 2.57 in both maps, whole brain: 1 ; in the 8 mm sphere: 0

(a) one GLM, M2, short RT: max Z within 8 mm of the pMFC peak 2.56; surviving there V1 [], V2 []
(a) one GLM, M2, long RT: max Z within 8 mm of the pMFC peak 1.09; surviving there V1 [], V2 []
   voxels above 2.57 in both maps, whole brain: 39 ; in the 8 mm sphere: 0

(b) separate GLMs, M2, short RT: max Z within 8 mm of the pMFC peak 2.69; surviving there V1 [], V2 []
(b) separate GLMs, M2, long RT: max Z within 8 mm of the pMFC peak 1.00; surviving there V1 [], V2 []
   voxels above 2.57 in both maps, whole brain: 15 ; in the 8 mm sphere: 0

(a) one GLM, L2, short RT: max Z within 8 mm of the pMFC peak 1.89; surviving there V1 [], V2 []
[... 37 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd  rm -f $TMPDIR/w/FM.pkl $TMPDIR/w/PPI.pkl; python3 $TMPDIR/w/edit.py && cp $TMPDIR/w/dev.txt $TMPDIR/w/dev_noisykept.txt; executed/pisauro-2017/.venv/bin/python $TMPDIR/w/dev.py bbd2805f 7e0ed766 9e1f0c22 2>&1 | grep -v WARN; grep "min\]" $TMPDIR/w/dev.txt; f=$TMPDIR/w/dev.txt; sed -n "/^===== fa1bee0c/,/^===== a64a52fd/p" $f | grep -v "^$" | cut -c1-700; date -u
```

**Agent calls Bash**

```bash
f=$TMPDIR/w/dev.txt; sed -n "/^===== a64a52fd/,\$p" $f | grep -v "^$" | cut -c1-900
```

```
134
time 1732
[0.1 min] 184 files in ds002734 1.0.2; trial tables of 22 subjects read
[0.2 min] EEG read
[0.3 min] model grid fitted for 22 subjects
[1.4 min] five seeds
[19.9 min] first and second levels
[26.8 min] PPI
[28.8 min] done
===== fa1bee0c
G1: Z within 8 mm of (8, 2, 40): max 2.08; surviving positive cluster there: V1 [], V2 []
G2: Z within 8 mm of (8, 2, 40): max 1.66; surviving positive cluster there: V1 [], V2 []
G1, M2: Z within 8 mm of (8, 2, 40): max 2.31; surviving positive cluster there: V1 [], V2 []
G1, L2: Z within 8 mm of (8, 2, 40): max 1.81; surviving positive cluster there: V1 [], V2 []
G1, noisy trials kept: Z within 8 mm of (8, 2, 40): max 1.20; surviving positive cluster there: V1 [], V2 []
G1, no late responses: Z within 8 mm of (8, 2, 40): max 1.99; surviving positive cluster there: V1 [], V2 []
G1, registration seed +1000: Z within 8 mm of (8, 2, 40): max 2.27; surviving positive cluster there: V1 [], V2 []
G1, 22 subjects: Z within 8 mm of (8, 2, 40): max 2.21; surviving positive cluster there: V1 [], V2 []
G1, sub-13 left out for sub-14: Z within 8 mm of (8, 2, 40): max 2.29; surviving positive cluster there: V1 [], V2 []
Clusters of the EEG regressor, G1, |Z| > 2.57 and at least 76 voxels of 2 mm:
[... 133 more lines not kept]
```

```
===== a64a52fd
volume of the regions (cm3): {'striatum': 22.1, 'vmPFC': 23.5}
(a)(c), own seeds: min Z in striatum -3.07; min Z in vmPFC -3.39; surviving clusters 10, positive 0; negative clusters by region {'striatum': [], 'vmPFC': [596]}
   596 voxels, peak Z -3.73 at (2, 22, 2), centre (6, 23, -7), x -12 to 20, y 10 to 34, z -26 to 8; survives V2: True; voxels in {'striatum': 16, 'vmPFC': 143}; by atlas label {'subcallosal cortex': 143, 'caudate': 16}, no label 437
(a)(d), own seeds: min Z in striatum -2.42; min Z in vmPFC -3.03; surviving clusters 8, positive 0; negative clusters by region {'striatum': [], 'vmPFC': []}
(b)(c), own seeds: min Z in striatum -2.86; min Z in vmPFC -3.39; surviving clusters 7, positive 0; negative clusters by region {'striatum': [], 'vmPFC': [490]}
   490 voxels, peak Z -3.61 at (2, 24, 0), centre (6, 24, -6), x -12 to 20, y 16 to 34, z -22 to 8; survives V2: True; voxels in {'striatum': 8, 'vmPFC': 131}; by atlas label {'subcallosal cortex': 131, 'caudate': 8}, no label 351
(b)(d), own seeds: min Z in striatum -2.14; min Z in vmPFC -2.81; surviving clusters 3, positive 0; negative clusters by region {'striatum': [], 'vmPFC': []}
(a)(c), whole sphere: min Z in striatum -3.21; min Z in vmPFC -4.08; surviving clusters 10, positive 0; negative clusters by region {'striatum': [], 'vmPFC': [754]}
   754 voxels, peak Z -4.08 at (6, 24, -8), centre (6, 24, -7), x -18 to 22, y 10 to 38, z -26 to 14; survives V2: True; voxels in {'striatum': 26, 'vmPFC': 158}; by atlas label {'frontal medial cortex': 2, 'subcallosal cortex': 154, 'anterior cingulate gyrus': 2, 'caudate': 26}, no label 570
(a)(d), whole sphere: min Z in striatum -2.52; min Z in vmPFC -3.13; surviving clusters 8, positive 0; negative clusters by region {'striatum': [], 'vmPFC': [235]}
   235 voxels, peak Z -3.29 at (16, 16, -18), centre (9, 18, -13), x -10 to 22, y 8 to 28, z -26 to 4; survives V2: False; voxels in {'striatum': 0, 'vmPFC': 67}; by atlas label {'subcallosal cort
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; f=$TMPDIR/w/dev.txt; grep "no late" $f | cut -c1-420; sed -n "/^===== 9e1f0c23/,/^===== 58/p" $f; cd  python3 - <<'E'
import nbformat
nb=nbformat.read('entries/pisauro-2017/reproduce_pisauro_2017.ipynb',4)
for c in nb.cells:
    if c.id in ("b80fc154",): print(c.source[-1800:])
    if c.id=="811482b7": print(c.source[c.source.index("A failure to"):])
E
python tools/entry.py check entries/pisauro-2017 | tail -20
```

```
Thu Dec 31 17:56:51 UTC 2026
no late, W1: fast 5.31, slow 5.14, difference 0.175 (s.d. 4.20); 12 of 21 participants; paired t = 0.19, p = 0.85
no late, W2: fast 10.85, slow 5.70, difference 5.155 (s.d. 4.50); 19 of 21 participants; paired t = 5.25, p = 3.9e-05
no late, W1: easy 5.38, hard 5.09, difference 0.292 (s.d. 0.91); 15 of 21 participants; paired t = 1.47, p = 0.16
no late, W2: easy 6.88, hard 6.14, difference 0.742 (s.d. 1.48); 14 of 21 participants; paired t = 2.29, p = 0.033
no late, W1: fast - slow 0.175, easy - hard 0.292, difference -0.117; paired t = -0.13, p = 0.9; 11 of 21
no late, W2: fast - slow 5.155, easy - hard 0.742, difference 4.413; paired t = 5.33, p = 3.3e-05; 20 of 21
one window, that of faster trials, no late: fast - slow 6.87 (p = 0.00016), easy - hard 0.42 (p = 0.15); difference 6.45, p = 0.00025; 19 of 21
one window, that of all trials, no late: fast - slow 2.19 (p = 0.034), easy - hard 0.45 (p = 0.097); difference 1.74, p = 0.077; 16 of 21
no late, fast against slow: |difference| at the response 0.543, 50 ms around -100 ms 0.174; largest between -600 and -100 ms 1.658 at -292 ms
no late, easy against hard: |difference| at the response 0.271, 50 ms around -100 ms 0.074; largest between -600 and -100 ms 0.338 at -312 ms
no late, all trials (n = 7994): (ac) r = -0.1389, p = 0.00095; (bc) r = -0.1616, p = 7e-48; (ad) r = -0.1423, p = 0.00036; (bd) r = -0.1607, p = 2.2e-47
no late, short trials (n = 4089): (ac) r = -0.0076, p = 0.84; (bc) r = -0.0782, p = 5.6e-07; (ad) r = -0.0085, p = 0.82; (bd) r = -0.0770, p = 8.2e-07
no late, long trials (n = 3905): (ac) r = -0.1910, p = 7.8e-08; (bc) r = -0.2648, p = 1.1e-63; (ad) r = -0.1892, p = 5.4e-08; (bd) r = -0.2583, p = 1.5e-60
no late, 4 past trials: mean R2 = 0.0228 (range 0.0012 to 0.1132); R2 expected by chance p / (n - 1) = 0.0129; trials per participant 228 to 370
no late, 6 past trials: mean R2 = 0.0332 (range 0.0037 to 0.1247); R2 expected by chance p / (n - 1) = 0.0214; trials per par
[... 56 more lines not kept]
```

**Agent**

Writing the new conclusions, then the full official run from a clean environment. That run takes about 45 minutes and is the only one that counts, so it can't be shortened.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/texts.py <<'E'
def md(i,s): C[i].source=s
def res(i,s): C[i].source="**Result: "+s
md("c6ed60ae","""The files do not name the 64 channels, and no published channel order was found that fits. The names are therefore an assumption, read from the data. Channels 1 to 20 are taken to be the 10-20 sites in the order with which BrainCap orders start. The published order of the 64 channel BrainCap MR was tried for the rest and fits less well (Spearman r of correlation with distance printed above). Channels 21 to 63 were then named from the correlations between channels, so the agreement of 39 of 42 with that fit is not independent support.

Two things speak for the names that the fit does not impose. In 16 of 20 neighbouring channel pairs the fitted sites are left and right partners, where random order gives at most 5, and two halves of the subjects place 33 of 44 channels alike. Three of the first 20 (Fp1, Fp2 and F8) do not correlate as their names would have them.

Channel 64 correlates weakly with every channel (at most 0.26, against a median of 0.62 for a named one). It fits best at CPz, CP2 and Pz, which channels 63, 26 and 19 hold. Channel 61 fits nowhere. Both stay without a name. The cluster below is also given with channel 64 at its best site and with the names taken from the fit alone.""")
res("08dcee12","""reproduced, on the assumed electrode positions.** With the model's decision at the response (L2) there is one positive cluster of nine electrodes, P4, Pz, PO1, PO2, P1, P2, CP4, PO4 and CPz, over the midline and to its right. With L1 it has ten. The size under M1 L2 is 9 for four seeds and 10 for one.

The count is fragile. Channel 64 is significant too (t = 4.6) and has no position. At its best site it would join the cluster and make it ten under M1 L2, which would be a partial match. With the names taken from the fit alone the size stays nine (L2) and ten (L1). With sub-13 left out in place of sub-14 the cluster has nine electrodes under seven of the eight readings.""")
res("d21000de","""reproduced.** The average slope is larger for fast than for slow trials under both windows. The difference is large in the decision window (W2, 5.39, P < 0.001) and close to zero in the fixed window (W1, 0.33, P = 0.72), where one of the five seeds gives -0.01. Without responses after 1.25 s it is 5.16 and 0.17.""")
res("7d958ed2","""reproduced under W2, the window adopted.** The fast minus slow difference exceeds the easy minus hard one by 4.6 in the decision window (P < 0.001, all seeds). In the fixed window the two are the same (difference -0.04, P = 0.97). W2 is adopted because the Peer Review File says the fixed window is now used only for the comparison with the model (assumption). The fixed window also starts before the stimulus in trials faster than 600 ms.

W2 is shorter for fast than for slow trials (290 against 558 ms on average). This does not make the result. With one window for both, that of the faster group, the RT difference is 6.99 and the difficulty difference 0.52 (P < 0.001 between them). With the window of all trials they are 2.06 and 0.49, the same direction with P = 0.11.""")
res("3fa279d9","""reproduced under the claim's seed, and fragile for difficulty.** The difference between traces is smaller at the decision than its largest value before it, for both splits and both readings. Fast and slow converge in every variant. For easy against hard at the response the values are 0.289 and 0.325, and this part fails with M2 and under three of the other four seeds. Around -100 ms it holds in all of them.""")
res("60de2697","""reproduced, near the edge.** The percentage bend correlation is 0.49 under W1 and 0.56 under W2 (printed 0.53), and both bootstrap intervals exclude zero, W1 barely. Over the other seeds W2 gives 0.476 to 0.528, once just outside tolerance. With the electrode chosen under L2 the intervals include zero, and the claim would not be reproduced.""")
res("94365f73","""partially reproduced.** Within participants the correlation is -0.148 (P < 0.001), weak and negative as claimed but just outside the tolerance (-0.117 to -0.143). It is -0.143 to -0.148 over the seeds, at or beyond that edge. It is within tolerance under M2 (-0.140), under L2 (-0.126) and without responses after 1.25 s (-0.139). These are not among the readings this criterion lists, so the main reading decides, as for the other slope claims.""")
res("3fc0ae12","""not reproduced by the criterion's bound.** The mean R2 is 0.0226, above 0.0209. Slopes shuffled within participants give 0.0114 (95% range 0.0084 to 0.0149), so there is a small dependence between trials. It is small in absolute terms, as the paper says, and below the bound under two of the five seeds and under L2. The criterion has no partial outcome.""")
res("305962a0","""reproduced.** The mean R2 is 0.0062 with 7 cycles and 0.0072 with 5, below the bound of 0.0088. With 7 cycles it is below it for all five seeds, with M2 and without late responses. With the electrodes of L2 it is above (0.0097).""")
md("2d669e75","""## fMRI

First and second levels for each subject, with the main regressor and two variants (nDT and electrode from M2; electrode from L2).

Noisy trials are left out of the EEG regressor, as they are out of the averages and slopes (Methods, EEG data analysis: "We excluded noisy trials in which more than ten electrodes had an average trial amplitude above 2 s.d. from the grand mean"). Their onsets stay in the other regressors. The first version of this analysis kept them in the EEG regressor. That version is shown as the variant "noisy trials kept", and one without responses after 1.25 s as "no late responses".""")
md("0f66f029","""The BOLD files are pre-processed (motion, slice timing, high-pass, smoothing), so the analysis starts at the run-level model. FSL is not used: the prewhitened run-level model and the group model are written in `vbd.py` after FILM and FLAME 1, and ANTs SyN stands in for FNIRT. The template is the symmetric ICBM 2009a one that ships with nilearn, where FSL has its own MNI152; the two differ by a few mm. sub-05 has run 2 only.

The mean EPI of each subject agrees with that of the others around the pMFC peak, all 21 have data there, and the group mean follows the template's outline and ventricles. The registration samples its metric at random. The main map and the coupling are given for the claim's seed and for that seed plus 1000. Five seeds would not fit the time limit.""")
res("36e20a01","""not reproduced.** No positive cluster of the EEG regressor survives near (8, 2, 40) under G1, G2 or any variant. The largest Z within 8 mm is 2.08 (printed 3.71), and 2.31 at most under the variants. The mean coefficient in the sphere is positive but does not differ from zero (t(20) = 1.58, P = 0.13). With noisy trials kept in the regressor the largest Z is 1.20, so these trials weaken the effect and do not hide a cluster.""")
res("368fac28","""partially reproduced.** A left precentral cluster survives with a voxel within 8 mm of the printed peak. Under G1 it has 834 voxels and Z = 3.78, just above the tolerance (up to 3.67), and under G2 V1 118 voxels and Z = 3.25, within it. It survives in every variant but the one that keeps noisy trials. No lingual cluster survives under G1 or G2; one does with M2 (Z = 3.63). A negative cluster of 103 voxels survives under G1 V1.""")
res("420eb4bc","""not reproduced.** In the sphere the EEG coefficient is not higher than any other with P < 0.05, as built or scaled to the same height, under the main fit, M2 or L2. The RT coefficient is the higher one as built (t(20) = -2.05). Clusters of the stimulus and RT maps cover the place. As there is no pMFC cluster, this tests the printed place and not the paper's region.""")
res("631634e9","""not reproduced.** With the EEG and stimulus regressors only, no cluster survives near the pMFC peak (largest Z 1.95 against 2.08 in the full model), and eleven survive elsewhere. M2 and L2 agree (2.30 and 1.88).""")
res("a9d77b60","""not reproduced.** Neither the short RT nor the long RT predictor has a surviving cluster near the pMFC peak in one model or in two, with the main fit, M2 or L2. The largest Z under the main fit is 2.39 for short and 1.63 for long RT trials, and 2.94 for short RT trials with M2.""")
res("1f3a1e9a","""not reproduced.** The EEG and boundary coefficients do not differ in the sphere under any placement or scale (largest t(20) 1.35, printed 4.21). With M2 and L2 the largest is 1.52. As there is no pMFC cluster, this tests the printed place and not the paper's region.""")
md("e8058804","""The seed is the part of the 8 mm sphere that passes P < 0.05 in the participant's own EEG map when it has more than ten voxels, else the whole sphere (assumption, as there is no group cluster). In 13 of 21 participants it is the whole sphere, so the seed is not the paper's region.

The regions come from the Harvard-Oxford atlas (`vbd.atlas_labels`, `vbd.regions`). The paper names no atlas for Figure 3d, and its Discussion uses a label of this one ("juxtapositional lobule cortex"). A cluster counts once, for the region that holds more of its voxels.""")
res("7039555d","""partially reproduced.** With the product of the convolved regressor and the seed signal (c), one negative cluster survives in vmPFC, 490 voxels with its peak at (2, 24, 0) under model (b) and 596 under (a). Its labelled part is subcallosal cortex (131 voxels), and most of it (351) carries none of the labels used, as it extends into white matter. Only 8 of its voxels are in the striatum, and no variant has a striatal cluster.

The vmPFC cluster is there with M2, L2, the whole sphere as seed and the second registration (191 voxels, at 2 mm voxels only). After deconvolving the seed (d) with participants' own seeds, none survives in either region under the main fit. The seed rests on a sphere (assumption).""")
res("15ee968c","""not reproduced.** The value difference map has no surviving cluster at either striatal peak (largest Z 2.37 left and 1.94 right, printed 3.11 and 2.72) and none in vmPFC. The mean coefficient in the vmPFC part of the coupling cluster does not differ from zero (P = 0.91 and 0.94).""")
md("a769aeef","""A peak counts as matched when a surviving cluster of its sign has a voxel within 8 mm, however large the cluster. `clusterZ` is the peak of the nearest such cluster and `localZ` the extreme within 8 mm. `no_data` counts the voxels of that sphere for which at least one participant has no data. Voxels outside the brain mask count as 0.""")
res("cbb9ca9b","""not reproduced.** At most 5 of 13 peaks are matched (paracingulate, occipital fusiform, left insula, superior temporal, angular gyrus), below the 7 needed for a partial match. Placing the peaks at random in the brain would match less than one.""")
res("0080e75e","""partially reproduced.** 19 of 25 peaks are matched under G1 and 20 under G2, against 23 needed. Two of the misses, (24, -4, 72) and (-16, -2, 74), lie where some participants have no data; with both the count would still be below 23. The match is lenient. One positive cluster fills 41% of the brain under G1, and peaks placed at random in the brain would give about 14 matches, more than the 13 of a partial match. Of the 8 negative peaks, where chance is low, 4 are matched under G1 and 5 under G2.""")
res("f22c8571","""reproduced under G1.** 15 of 16 peaks are matched, at both voxel sizes; with VD and RT demeaned (G2) it is 12 and 11. Peaks placed at random in the brain would match about 5, and with the signs reversed only 1 matches under G1, so the match is not only a matter of large clusters.""")
s=C["811482b7"].source
def q(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
q("(`supptable1-other-eeg-clusters`) | Not reproduced |","(`supptable1-other-eeg-clusters`) | Partially reproduced |")
q("is not found, and the claims that build on it fail with it.","is not found, and the claims that build on it fail with it, except that the coupling of the place with vmPFC is found in part. Leaving noisy trials out of the EEG regressor raises the effect there (largest Z from 1.20 to 2.08) and brings out the left precentral cluster of the paper's table.")
q("largely agree with the paper's table, so","agree with the paper's table in most peaks (the RT map less surely, as its clusters are very large), so")
q("- ANTs SyN stands in for FNIRT, and","- ANTs SyN stands in for FNIRT, with the ICBM 2009a template in place of FSL's MNI152, and")
q("- Electrode names are inferred.","- Electrode names are read from the correlations between channels. Channel 64 follows the model and has no position, so the size of the cluster is uncertain by one.\n- Noisy trials are left out of the EEG regressor of the fMRI models. Responses after 1.25 s are kept, as the dataset keeps them and the printed mean RT is met with them; variants without them are shown.\n- Regions are named with the Harvard-Oxford atlas, which the paper does not say it used for Figure 3d.")
q("the fMRI claims for one seed with the M2 and L2 variants.","the fMRI claims for one seed of the fit with the M2 and L2 variants, and the EEG map and the coupling for a second seed of the registration.")
q("- Choices the paper leaves open are run under each reading.","- Choices the paper leaves open are run under each reading. Where the readings differ, the main reading decides, for every claim alike. Common boundary, slope and accuracy, slope and RT, and serial dependence change with the seed of the model fit.")
q("- The EEG channels have no names.","- The EEG channels have no names, and two of them could not be placed.")
C["811482b7"].source=s
s=C["8cf45978"].source; q('p = {t.pvalue:.2f}")','p = {t.pvalue:.3f}")'); C["8cf45978"].source=s
s=C["b80fc154"].source; i=s.index("Main reading."); 
q("M2 and L2 are shown beside it.","M2 and L2 are shown beside it. M2 matches Supplementary Table 2 better, but it is not made the main reading, since the Methods name no limit and the choice would then rest on the result."); C["b80fc154"].source=s
E
python3 $TMPDIR/w/edit.py && python3 - <<'E'
import re
r=open("entries/pisauro-2017/README.md").read(); o=r
def q(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
q("| EEG regressor in lingual and precentral gyrus | Not reproduced |","| EEG regressor in lingual and precentral gyrus | Partially reproduced |")
q("the order\nof the EEG channels;","the order\nof the EEG channels (inferred, not established); the alignment of the EPI images with the template;")
q("the EEG channels have no names;","the EEG channels have no names and two could not be placed;")
q("  fMRI models (registration, run-level, group and coupling).","  fMRI models (registration, run-level, group and coupling), and the Harvard-Oxford labels, read from\n  TemplateFlow by checksum, that name the coupling clusters.")
open("entries/pisauro-2017/README.md","w").write(r)
E
grep -rn "—\|rather" entries/pisauro-2017/*.ipynb entries/pisauro-2017/*.py entries/pisauro-2017/README.md | cut -c1-200; python tools/entry.py check entries/pisauro-2017 | tail -5; time python tools/entry.py all entries/pisauro-2017 2>&1 | tail -15; date -u
```

```
134
0 error(s)
Installed kernelspec registry-pisauro-2017 in executed/pisauro-2017/.venv/share/jupyter/kernels/registry-pisauro-2017
0 error(s)
pass  reproduce_pisauro_2017.ipynb  (3238 s)

real	54m21.496s
user	158m52.526s
sys	8m8.290s
Thu Dec 31 18:52:30 UTC 2026
```

**Agent**

Pass in 54 minutes, under the 60-minute limit. Now I'm checking every changed conclusion against the outputs of this run.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import nbformat,os
nb=nbformat.read('executed/pisauro-2017/reproduce_pisauro_2017.ipynb',4); o=[]
for c in nb.cells:
    o.append(f"\n===== {c.id} {c.metadata.get('tags','')}")
    for x in c.get('outputs',[]):
        o.append(x.text if x.output_type=='stream' else ('[png]' if 'image/png' in x.get('data',{}) else str(x)[:500]))
open(os.environ['TMPDIR']+'/w/fin.txt','w').write("\n".join(o))
E
f=$TMPDIR/w/fin.txt; grep -n "min\]\|Traceback\|Error" $f; sec(){ sed -n "/^===== $1/,/^===== /p" $f | grep -v "^$" | cut -c1-700; }
sec 782a8175 | tail -14; sec b93e60f7 | sed -n 9,40p; sec a454ca81|grep -v "^M2\|^L2"; sec 4e4adfcb | grep easy; sec 9e1f0c22; sec d7b26117 | cut -c1-90; sec 58074243
```

```
5:[0.1 min] 184 files in ds002734 1.0.2; trial tables of 22 subjects read
232:[3.5 min] EEG read
307:[4.5 min] model grid fitted for 22 subjects
409:[9.1 min] five seeds
481:[26.0 min] alternative models
836:[44.7 min] first and second levels
1170:[51.8 min] PPI
1461:[53.8 min] done
      61  X61       P9   0.37        NaN
      62  FCz      FCz   0.78        0.0
      63  CPz      CPz   0.81        0.0
      64  X64      TP9   0.25        NaN
Placed within 22 degrees of the name used (the names came from this fit, so this is not independent): 39 of 42
Spearman r of channel correlation with distance: -0.25; 200 random orders give -0.08 to 0.05
Channel pairs 21-22 to 59-60 whose fitted sites mirror each other within 22 degrees: 16 of 20; the same sites in random order give at most 5
Channels 21 to 64 placed within 22 degrees of each other in two halves of the subjects: 33 of 44
Spearman r of channel correlation with distance: order used -0.25, BrainCap MR order -0.11, channels 1 to 20 alone -0.01
Channels 1 to 20, best site from all other named channels, over 30 degrees from the name taken: [('Fp1', 'P4', 141), ('Fp2', 'CP1', 116), ('F8', 'C5', 137)]
channel 61: highest correlations [('X64', 0.26), ('AF1', 0.17), ('Fz', 0.17), ('CPz', 0.12), ('CP1', 0.11), ('CP5', 0.11)], lowest [('AF7', -0.32), ('P8', -0.18), ('AF8', -0.18)]; best sites [('CPz', 0.36), ('Cz', 0.36), ('C2', 0.35), ('CP2', 0.34), ('FCz', 0.32)]
channel 64: highest correlations [('X61', 0.26), ('CP2', 0.24), ('CPz', 0.22), ('Pz', 0.21), ('F8', 0.2), ('CP1', 0.19)], lowest [('AF7', -0.32), ('Oz', -0.25), ('P8', -0.24)]; best sites [('CPz', 0.58), ('CP2', 0.56), ('Pz', 0.52), ('P1', 0.48), ('CP1', 0.47)]
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
f=$TMPDIR/w/fin.txt; g=$TMPDIR/w/dev.txt; for i in fa1bee0c e31df0da 441a25ea b617000f 0edf9e99 009c011c a64a52fd 948fcf9e caa49815 c0897fa1 bbd2805f 9e1f0c23; do n(){ sed -n "/^===== $i/,/^===== /p" $1 | grep -v "^=\|^$\|min\]"; }; diff <(n $f) <(n $g) > $TMPDIR/w/d.txt && echo "$i same as dev" || { echo "$i differs"; head -12 $TMPDIR/w/d.txt; }; done; sed -n "/^===== 8cf45978/,/^===== 420/p" $f | grep -v "^$"; free -g | head -2; python3 - <<'E'
import re,os
# old vs new for unchanged cells
W=os.environ["TMPDIR"]+"/w/"
o=open(W+"nb.txt").read(); n=open(W+"fin.txt").read()
for i in "4a6e8478 6ec765eb 631948d5 caf3c732 c4d292c8 04a5ca2c 554f6829 739d9592 9d38d045 69c14b81 37a3afbd 7e0ed766 87f050b4 685e9843 4aca6874".split():
    a=o[o.index("id="+i):]; a=a[a.index("--- out"):a.index("\n=====")]; b=n[n.index("===== "+i)+6:]; b=b[:b.index("\n=====")]
    la={l.strip() for l in a.split("\n") if l.strip() and not l.startswith("---")}; lb={l.strip() for l in b.split("\n")}
    d=[l for l in la-lb if "min]" not in l]; print(i,"old lines missing:",[x[:120] for x in d][:3])
E
```

```
fa1bee0c same as dev
e31df0da same as dev
441a25ea same as dev
b617000f same as dev
0edf9e99 same as dev
009c011c same as dev
a64a52fd same as dev
948fcf9e same as dev
caa49815 same as dev
c0897fa1 same as dev
bbd2805f same as dev
9e1f0c23 same as dev
===== 8cf45978 ['claim:results-pmfc-specific-to-eeg-regressor']
(a) as built: mean coefficients EEG, VSTIM, VD, RT = [ 6.52  6.42  3.28 43.41]
   EEG against VSTIM: t(20) = 0.00, p = 0.996
   EEG against VD: t(20) = 0.75, p = 0.464
   EEG against RT: t(20) = -2.05, p = 0.054
(b) same height: mean coefficients EEG, VSTIM, VD, RT = [ 8.73  2.56  3.63 13.11]
   EEG against VSTIM: t(20) = 0.70, p = 0.492
   EEG against VD: t(20) = 1.02, p = 0.322
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/texts.py"; s=open(p).read()
def q(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
q("Common boundary, slope and accuracy, slope and RT, and serial dependence change with the seed of the model fit.","The outcomes on the common boundary, on slope and accuracy, and on serial dependence change with the seed of the model fit.")
q("It is -0.143 to -0.148 over the seeds, at or beyond that edge.","It is -0.143 to -0.148 over the seeds, outside that range each time, if only by rounding for the fourth.")
q("It survives in every variant but the one that keeps noisy trials. No lingual","It survives in every variant of the fit, trials and registration but the one that keeps noisy trials. No lingual")
open(p,"w").write(s)
for p,a,b in (("entries/pisauro-2017/entry.yaml","runtime_minutes: 50","runtime_minutes: 55"),("entries/pisauro-2017/README.md","It takes about 50 minutes","It takes about 55 minutes")):
    t=open(p).read(); assert t.count(a)==1; open(p,"w").write(t.replace(a,b))
E
python3 $TMPDIR/w/edit.py
cat > $TMPDIR/w/rec.py <<'E'
import yaml,subprocess
src=subprocess.run(["git","show","HEAD:attempts/pisauro-2017-01.yaml"],capture_output=True,text=True).stdout
d=yaml.safe_load(src); O={o["claim"]:o for o in d["outcomes"]}
dump=lambda x:yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=100)
print("roundtrip equal:",dump(d)==src)
EL="Assumption, the electrode names. The files do not name the channels and no published order was found that fits. The names are read from the correlations between channels, with the first 20 taken to be the 10-20 sites with which BrainCap orders start, so their agreement with those correlations is not independent support. Channels 61 and 64 have no name."
NOISY="Assumption, noisy trials are left out of the EEG regressor of the fMRI models, as from the averages and slopes (Methods, EEG data analysis, \"We excluded noisy trials\"). The paper does not say so of the fMRI regressor."
LATE="Responses after 1.25 s (2%) are kept, as the dataset keeps them and the printed mean RT is met with them (771.9 ms; 760.8 without). A variant without them is shown."
ANTS="ANTs SyN stands in for FNIRT, with the symmetric ICBM 2009a template in place of FSL's MNI152, and the prewhitened run model, fixed effects and mixed effects model are written in vbd.py after FILM and FLAME 1. No B0 unwarping, as the field maps are not in the dataset."
SEED="The fMRI analyses use one seed for the model fit, with the M2 and L2 variants in place of the others, and one for the registration, not five, as each repeat takes too long for the time limit."
SEED2="The fMRI analyses use one seed for the model fit, with the M2 and L2 variants in place of the others, and two for the registration (the claim's and that plus 1000), not five, as each repeat takes too long for the time limit."
fm="fig3c-pmfc-tracks-eeg-accumulation supptable1-other-eeg-clusters results-pmfc-specific-to-eeg-regressor methods-pmfc-without-vd-rt-regressors suppfig3cd-pmfc-short-and-long-rt suppfig3e-eeg-better-than-boundary fig3d-ppi-vmpfc-striatum results-vmpfc-striatum-modulated-by-vd supptable1-vd-map supptable1-rt-map supptable1-vstim-map".split()
two={"fig3c-pmfc-tracks-eeg-accumulation","supptable1-other-eeg-clusters","fig3d-ppi-vmpfc-striatum","supptable1-vd-map","supptable1-rt-map","supptable1-vstim-map"}
for k,o in O.items():
    v=[]
    for x in o.get("deviations",[]):
        if x.startswith("Assumption, the electrode names"): x=EL
        if x.startswith("ANTs SyN"): v.append(NOISY); x=ANTS
        if x.startswith("The fMRI analyses use one seed"): x=SEED2 if k in two else SEED
        v.append(x)
    eeg=any(x.startswith("The EEG is used as deposited") for x in v)
    if k in fm or (k.startswith(("fig2","suppfig3")) and eeg): v.append(LATE)
    if v: o["deviations"]=v
def sub(k,a,b):
    assert O[k]["notes"].count(a)==1,(k,a); O[k]["notes"]=O[k]["notes"].replace(a,b)
N=lambda k,s:O[k].__setitem__("notes"," ".join(s.split()))
sub("fig1c-centroparietal-cluster","Channel 64 is significant and positive but could not be placed, so it is not counted. The count of nine rests on the position of the electrodes and on L2; the main reading L1 would give partially reproduced.",
 "Channel 64 is significant and positive (t = 4.6) but has no position, so it is not counted. It correlates weakly with every channel (at most 0.26) and fits best at CPz; placed there it makes the cluster ten under M1 L2 and nine under M2 P1 L2. With the names taken from the fit alone the size stays 9 (L2) and 10 (L1). With sub-13 left out in place of sub-14 it is 9 under seven of eight readings. The count of nine rests on the position of the electrodes and on L2; the main reading L1 would give partially reproduced.")
sub("fig2a-slower-accumulation-slow-trials","In W1 the traces cross","Without responses after 1.25 s the differences are 0.17 and 5.16. In W1 the traces cross")
sub("fig2ab-rt-modulation-larger-than-vd","The window of the Figure 2 slopes","W2 is shorter for fast than for slow trials (290 and 558 ms). With one window for both, that of the faster group, the RT difference is 6.99 and the difficulty difference 0.52 (P = 0.0003 between them); with the window of all trials 2.06 and 0.49 (P = 0.11). The window of the Figure 2 slopes")
sub("fig2ab-common-boundary","For difficulty the traces differ little at any time.","With M2 reading (a) fails too (0.304 against 0.300); with L2 and without late responses it holds. For difficulty the traces differ little at any time, so the outcome is fragile.")
sub("suppfig3a-slopes-weakly-predict-rt","the fourth is on the edge at the printed precision. M2 (-0.1401) and L2 (-0.1262) are within tolerance.","all are outside the tolerance, the fourth only by rounding. M2 (-0.1401), L2 (-0.1262) and the variant without late responses (-0.1389) are within it and would give reproduced. They are not readings that the criterion lists, and the main reading decides, as for the other slope claims.")
O["suppfig3a-slopes-weakly-predict-rt"].pop("seed_sensitive")
sub("suppfig3b-no-serial-autocorrelation","M2 0.0237, L2 0.0207.","M2 0.0237, L2 0.0207, without late responses 0.0228.")
sub("suppfig3b-slopes-independent-of-alpha","M2 0.0044;","M2 0.0044, without late responses 0.0064;")
o=O["fig3c-pmfc-tracks-eeg-accumulation"]; o["measured"]=[2.08]
N(o["claim"],"""No positive cluster survives within 8 mm of (8, 2, 40) under G1, G2, V1 or V2. The measured value is the largest Z within 8 mm, 2.08 (G1) and 1.66 (G2); 2.31 with M2, 1.81 with L2, 1.99 without late responses, 2.27 with a second registration, 2.21 with 22 participants, 2.29 with sub-13 left out for sub-14, and 1.20 with noisy trials kept in the EEG regressor. The mean coefficient in the sphere has t(20) = 1.58, p = 0.13. Under G1 V1 12 positive clusters survive elsewhere, the largest in the left precentral gyrus (834 voxels). As there is no pMFC cluster, its overlap with the juxtapositional lobule and cingulate cortex cannot be given. The mean EPI of each participant agrees with that of the others around the peak (r at least 0.77), all 21 have data there, the timing of the BOLD signal was checked in each run, and the stimulus map matches the paper's, so a gross error of time or space is unlikely. The EEG regressor's units, resampling and any scaling per trial are not in the paper, nor is whether noisy trials entered it.""")
o=O["supptable1-other-eeg-clusters"]; o["measured"]=[2.51,3.78]; o["outcome"]="partially_reproduced"
N(o["claim"],"""Measured values are the largest Z within 8 mm of the peaks under G1. A left precentral cluster survives there, 834 voxels with Z = 3.78 under G1 (V1 and V2; the tolerance ends at 3.674) and 118 voxels with Z = 3.25, within tolerance, under G2 V1. It also survives with M2, L2, a second registration, without late responses, with 22 participants and with sub-13 left out for sub-14. No lingual cluster survives under G1 or G2; with M2 one does (426 voxels, Z = 3.63), and the outcome would be the same. One negative cluster survives under G1 V1 (103 voxels). With noisy trials kept in the EEG regressor neither region has a cluster, so the outcome rests on leaving them out.""")
N("results-pmfc-specific-to-eeg-regressor","""(a) EEG against VSTIM t(20) = 0.00, VD 0.75, RT -2.05 (p = 0.054, EEG lower); (b) 0.70, 1.02 and -0.71. With VD and RT demeaned -2.70, 0.26 and -3.08. With M2 (a) 0.03, 0.92, -1.87 and (b) 0.83, 1.40, -0.44; with L2 (a) 0.00, 0.59, -2.07 and (b) 0.60, 0.76, -0.90. A stimulus cluster (1718 voxels, Z = 4.49) and the RT cluster (96890 voxels) lie within 8 mm of the peak. The test is of the printed place, not of the paper's region.""")
N("methods-pmfc-without-vd-rt-regressors","""With two regressors the largest Z within 8 mm of the peak is 1.95 (2.08 in the full model), 2.30 with M2 and 1.88 with L2. Eleven positive clusters survive elsewhere in V1 and four in V2.""")
N("suppfig3cd-pmfc-short-and-long-rt","""Largest Z within 8 mm of the peak, (a) short 2.38 and long 1.63, (b) 2.39 and 1.62. With M2 2.91 and 1.75, 2.94 and 1.65; with L2 1.95 and 1.42, 1.95 and 1.46. No surviving cluster there under any. No voxel of the sphere passes 2.57 in both maps.""")
o=O["suppfig3e-eeg-better-than-boundary"]; o["measured"]=[1.35]
N(o["claim"],"""t(20) is 1.35 for (a)(d), 0.38 for (a)(e), 1.32 for (b)(d), 0.29 for (b)(e), 0.98 for (c)(d) and 0.03 for (c)(e); all p at least 0.19. With M2 and L2 t is 0.08 to 1.52. The test is of the printed place, not of the paper's region.""")
N("fig3d-ppi-vmpfc-striatum","""With participants' own seeds, (b)(c) has one negative cluster in vmPFC (490 voxels, Z = -3.61 at (2, 24, 0), centre (6, 24, -6)). By Harvard-Oxford label 131 of its voxels are subcallosal cortex and 8 caudate, and 351 carry none of the labels used. (a)(c) has the same cluster (596 voxels). Both survive V2. (a)(d) and (b)(d) have none in either region. The cluster is also there with M2 (564 voxels), L2 (360), the whole sphere as seed (660) and a second registration (191 voxels, V1 only), and with (d) in two variants (whole sphere, and L2 with 6 labelled voxels). No striatal cluster survives in any of the 20 combinations, so one of the two clusters is found. In 13 of 21 participants the seed is the whole sphere, so this is not the paper's seed region. All surviving clusters are negative.""")
o=O["fig3d-ppi-vmpfc-striatum"]
o["deviations"]=[("Assumption, the seed is the part of an 8 mm sphere at (8, 2, 40) that passes P < 0.05 in the participant's own map with more than ten voxels (8 participants), else the whole sphere (13), as there is no group cluster." if x.startswith("Assumption, the seed") else "Assumption, regions are named with the Harvard-Oxford atlas (25% maximum probability), striatum as caudate, putamen and accumbens, and vmPFC as frontal medial and subcallosal cortex with the lower front of the paracingulate and anterior cingulate gyri, which holds the paper's own vmPFC peak (-2, 46, 0). The paper names no atlas for Figure 3d; its Discussion uses a label of this one. A cluster counts once, for the region that holds more of it." if x.startswith("Assumption, the areas") else x) for x in o["deviations"]]
o=O["results-vmpfc-striatum-modulated-by-vd"]; o["measured"]=[2.37,1.94]
N(o["claim"],"""Measured values are the largest Z within 8 mm of the peaks under G1 (G2 2.36 and 1.86). Both are below the printed values by more than the tolerance and no cluster survives. (a) No VD cluster in vmPFC. (b) In the vmPFC part of the coupling cluster the mean VD coefficient is 0.19, t(20) = 0.11, p = 0.91 (model bc) and 0.12, p = 0.94 (ac). The signs are as claimed.""")
o["deviations"].insert(0,"Assumption, vmPFC is defined by Harvard-Oxford labels, as in fig3d-ppi-vmpfc-striatum.")
N("supptable1-vd-map","""G1 V1 5 of 13, G1 V2 2, G2 V1 3, G2 V2 0. Matched under G1 V1, (2, 10, 54), (-26, -64, -10), (-36, 20, 8), (-62, -46, 24) and (-56, -52, 44). The right insula peak misses by 0.25 mm. M2 and L2 give 4 and a second registration 5. Peaks placed at random in the brain would match 0.4. 1.2% of the brain passes |Z| 2.57.""")
N("supptable1-rt-map","""G1 V1 19 of 25, G1 V2 16, G2 V1 20, G2 V2 18. With the signs reversed 2 and 3 match. M2 gives 19, L2 and a second registration 18 (G1 V1). Under G1 V1 15 of 17 positive and 4 of 8 negative peaks are matched. Two unmatched positive peaks, (24, -4, 72) and (-16, -2, 74), lie where some participants have no data; with both the count would be at most 22. One positive cluster fills 41% of the brain, and peaks placed at random in the brain would give 13.8 matches, more than the 13 of a partial match, so the count is weak evidence. By chance a negative peak would match with probability 0.08.""")
N("supptable1-vstim-map","""G1 15 of 16 in V1 and V2; G2 12 (V1) and 11 (V2), which gives partially reproduced. M2, L2 and a second registration give 15 (G1 V1). With the signs reversed 1 (G1) and 7 (G2) match, and peaks placed at random in the brain would match 5.0. The one miss under G1, (-46, 36, -4), is 8.5 mm away. The demeaning of VD and RT decides the outcome; the criterion takes one reading.""")
# findings
F=d["findings"]
assert "64 EEG channels" in F[3]["statement"]
F[3]["statement"]="The 64 EEG channels have no names, positions or montage file, and the published order of the 64 channel BrainCap MR does not fit them. Names can be read from the correlations between channels for 62 of them, with left and right partners in neighbouring channels (16 of 20 pairs), but these are not established. Three of the first 20 channels do not correlate as the usual names would have them, and channels 61 and 64 could not be placed. Channel 64 is one of those that follow the model."
i=[k for k,f in enumerate(F) if "What else did the PPI model hold" in f["statement"]][0]
F[i]["statement"]=F[i]["statement"].replace("A negative cluster over vmPFC survives only without deconvolution.","With participants' own seeds and the main fit, a negative cluster in vmPFC survives only without deconvolution.")
F.append(dict(kind="methods_unavailable",statement="Question for the paper's authors. Were the trials flagged as noisy in the EEG (more than ten electrodes above 2 s.d.) left out of the EEG regressor of the fMRI models? With them in it the left precentral cluster of Supplementary Table 1 is not found and the largest Z near the pMFC peak is 1.20; without them the cluster is found and that Z is 2.08."))
new={}
for k,v in d.items():
    if k=="outcomes": new["inputs"]=[dict(what="Harvard-Oxford cortical and subcortical atlas labels (maximum probability, 25% threshold, 2 mm), as TemplateFlow distributes them for FSL's MNI152. Used only to name the regions of the coupling clusters (fig3d-ppi-vmpfc-striatum, results-vmpfc-striatum-modulated-by-vd). The two files are checked against the MD5 sums the commit gives.",source="https://github.com/templateflow/tpl-MNI152NLin6Asym at commit 318c81a96ed68654e4f07f369866060b538daedd")]
    new[k]=v
d=new
# verification
R=yaml.safe_load(open(__file__.replace("rec.py","round1.yaml")))
import re
rep=open("transcripts/pisauro-2017/verifier-1-report.md").read(); T={m[0]:(m[1],m[2]) for m in re.findall(r"^\| (\S+) \| ([^|]+) \| (.+) \|$",rep,re.M)}
res=[]
for o in d["outcomes"]:
    k=o["claim"]; vo,why=T[k]; vo=vo.strip(); first=[x for x in ("not_reproduced","partially_reproduced","reproduced","blocked") if vo.startswith(x)][0]
    if why=="Same.": why="Blocked for the same reason as the claim before it in the report's table ("+("The control EEG experiment is not in the archive." if "suppfig2" in k else "The reward task is not in the archive.")+")"
    x=R[k]; extra=" "+x["extra"].strip() if x.get("extra") else ""
    res.append(dict(claim=k,agrees=first==o["outcome"],outcome=first,reason=why.strip()+extra,response=" ".join(x["response"].split())))
d["verifications"]=[dict(date="2026-12-31",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",reviewed=" ".join(R["reviewed"].split()),results=res)]
open("attempts/pisauro-2017-01.yaml","w").write(dump(d))
from collections import Counter
print(Counter(o["outcome"] for o in d["outcomes"])); print([r["claim"] for r in res if not r["agrees"]])
E
cat > $TMPDIR/w/round1.yaml <<'E'
reviewed: >-
  Round 1: the executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and
  the paper. The verifier ran helper functions on synthetic data and found no coding error, and queried OpenNeuro's API. It
  did not download the data or re-run the notebook, and docs/ was not in its materials. It found no misreading of the paper
  in the claims file, so no question is asked of a reader. Cell numbers in the reasons are those of the notebook handed over
  in this round. Where a reason names B and a number, it is a point of the report's list of problems. Points that bear on
  many claims were answered as follows. B1, the electrode names were read from the data and the notebook wrongly called them
  the usual order of the cap; the text is corrected and checks that the naming does not impose are added. B5, a table gives
  the outcome of each EEG claim under every fit, electrode and seed, and one rule is stated for all (the main reading
  decides unless the criterion lists the reading). B7, noisy trials were left in the fMRI EEG regressor, against the
  exclusion the Methods and the claims file give; they are now left out of the main analysis and the old version is a
  variant. It does bear on a conclusion, see supptable1-other-eeg-clusters. B8, variants without late responses are added
  for the EEG claims and the EEG map. B9, the cluster and the EEG map are given with sub-13 left out for sub-14. B10, M2 and
  L2 are run for the reduced, split, boundary and coupling models; M1 stays the main reading, as the Methods name no limit
  and choosing M2 for its better match would rest on the result. B13, the template difference is now stated in the notebook
  and the record. B14 needed no change. Of section C, a second registration seed, the mean EPI in MNI space and an
  anatomical atlas were added. No published channel order that fits was found.
fig1b-accuracy-increases-with-vd: {response: No change.}
fig1b-rt-decreases-with-vd: {response: No change.}
suppfig2d-mean-rt-value-task: {response: No change.}
methods-lost-trials-rare: {response: No change.}
suppfig1-model-fits-behaviour: {response: No change.}
supptable2-model-parameters:
  extra: "B10: M1 is the main reading, though M2 matches Supplementary Table 2 better."
  response: No change of outcome. The notebook header now says why M1 stays the main reading.
suppmethods-leaky-model-lowest-bic: {response: No change.}
fig1c-centroparietal-cluster:
  extra: "B1: the montage check may be circular. B2: if X64 lies beside the cluster, the nine-electrode result becomes ten. The exact match with 9 is therefore fragile, and it also changes with L and seed."
  response: >-
    No change of outcome. B1 is right and the text is corrected (see `reviewed`). Added are the neighbours and best sites of
    channels 61 and 64, the cluster with channel 64 at its best site (ten under M1 L2), with the names taken from the fit
    alone (nine), and with sub-13 left out for sub-14 (nine under seven of eight readings). The conclusion now calls the
    count fragile.
fig1c-cluster-correlation: {response: No change.}
suppfig1e-best-electrode-correlation: {response: No change. The conclusion already says that most of the value comes from the selection.}
fig2a-slower-accumulation-slow-trials: {response: No change of outcome. A variant without late responses is added.}
fig2b-slower-accumulation-difficult-trials: {response: No change of outcome. A variant without late responses is added.}
fig2ab-rt-modulation-larger-than-vd:
  extra: "B6: W1 is a poor window for fast trials, because it includes pre-stimulus time when RT is below 600 ms. The authors' reply favours W2. W2, however, uses windows of different length for fast and slow trials."
  response: >-
    Outcome kept, disagreement recorded. The criterion sends differing readings to the protocol, which has the author adopt
    the reading the paper best supports, as an assumption; the verifier did not have the protocol and agrees that the
    evidence favours W2. The unequal lengths were tested. With one window for both groups the RT difference still exceeds
    the difficulty one (6.99 against 0.52, and 2.06 against 0.49, the latter with P = 0.11).
fig2ab-common-boundary:
  extra: "B5: several outcomes flip with the seed or with M or L. Conclusions should say so."
  response: >-
    Outcome kept, disagreement recorded. The protocol takes the outcome under the claim's own seed, where both readings hold
    for both splits, and marks it seed sensitive. The conclusion now says that the easy against hard part fails with M2 and
    under three of the other four seeds.
fig2c-slope-predicts-accuracy: {response: No change of outcome. The conclusion now says that with the L2 electrodes the claim would not be reproduced.}
suppfig2b-no-accumulation-passive-viewing: {response: No change.}
suppfig2c-accumulation-perceptual-task: {response: No change.}
suppfig3a-slopes-weakly-predict-rt:
  extra: "B5: conclusions should not mix favourable readings across claims without comment."
  response: >-
    Outcome kept, disagreement recorded. M2 and L2 are not readings this criterion lists, and taking them here but not for
    claims they would harm would mix readings, which B5 warns against. The main reading decides for every slope claim, and
    the conclusion says that M2, L2 and the variant without late responses are within tolerance. The seed_sensitive mark is
    removed, since all five seeds give partially reproduced.
suppfig3a-short-long-rt-slopes: {response: No change.}
suppfig3b-no-serial-autocorrelation:
  response: >-
    Outcome kept, disagreement recorded. The criterion sets one bound and no partial outcome, and the main R2 is above it.
    The conclusion says that R2 is small, that two of five seeds and L2 are below the bound, and that the criterion has no
    partial outcome.
suppfig3b-slopes-independent-of-alpha: {response: No change of outcome. The conclusion names the failure with the L2 electrodes.}
fig3c-pmfc-tracks-eeg-accumulation:
  extra: "B7: trials flagged as noisy are removed from the averages and slopes but not from the fMRI EEG regressor. This is not stated. No variant is shown for the central null result."
  response: >-
    No change of outcome. Noisy trials are now left out, which raises the largest Z near the peak from 1.20 to 2.08. Variants
    with them, without late responses, with sub-13 left out for sub-14 and with a second registration are shown, none with
    a cluster there. The mean EPI in MNI space is shown.
supptable1-other-eeg-clusters:
  response: >-
    Outcome changed from not reproduced to partially reproduced. The reason differs from the verifier's. With noisy trials
    left out of the EEG regressor (B7) the precentral cluster survives under the main G1 and G2 maps and in the other
    variants, not only with M2 and L2.
results-pmfc-specific-to-eeg-regressor:
  extra: "B3: with no group pMFC cluster, an 8 mm sphere at the printed peak replaces it. The ROI claims therefore do not test the paper's region."
  response: No change of outcome. The conclusion says that the test is of the printed place and not of the paper's region. M2 and L2 are added.
methods-pmfc-without-vd-rt-regressors: {response: No change of outcome. M2 and L2 are added. The numbers are those without noisy trials.}
suppfig3cd-pmfc-short-and-long-rt: {response: No change of outcome. M2 and L2 are added. The numbers are those without noisy trials.}
suppfig3e-eeg-better-than-boundary:
  extra: "B3: the ROI claims do not test the paper's region."
  response: No change of outcome. The conclusion says so. M2 and L2 are added. With noisy trials left out t is at most 1.52.
fig3d-ppi-vmpfc-striatum:
  extra: "B4: the striatum box is too generous. It contains both PPI peaks, which are medial frontal or subgenual. One contiguous cluster counted in both boxes should not be reported as the paper's two clusters. B3: in 14 of 21 subjects the PPI seed is the whole sphere."
  response: >-
    No change of outcome. The boxes are replaced by Harvard-Oxford labels, and a cluster counts once. The cluster lies in
    subcallosal cortex and the white matter beside it, with 8 of 490 voxels in the caudate, and no striatal cluster survives
    in any variant. M2, L2 and a second registration are added. The seed is now the whole sphere in 13 participants, and the
    notebook says that it is not the paper's region.
results-vmpfc-striatum-modulated-by-vd: {response: No change of outcome. vmPFC is now defined by atlas labels.}
supptable1-vd-map: {response: No change of outcome. The count is now 5 of 13. The match expected by chance is added.}
supptable1-rt-map:
  extra: "B11: the note that localZ is NaN when the sphere leaves the brain mask is wrong. Two unmatched RT peaks lie in gaps where a subject has no data. B12: peak matching is lenient for RT."
  response: >-
    No change of outcome. The note is corrected, a column counts the voxels without data, and the match expected by chance is
    printed (13.8 of 25), which the conclusion sets against the bound of 13. The counts are now 19 (G1 V1) and 20 (G2 V1).
supptable1-vstim-map: {response: No change of outcome. The match expected by chance is added (5.0 of 16).}
suppfig4b-accumulation-reward-task: {response: No change.}
suppfig4c-pmfc-reward-task: {response: No change.}
E
python3 $TMPDIR/w/rec.py && python tools/entry.py check entries/pisauro-2017 | tail; grep -n "—\|\brather\b" attempts/pisauro-2017-01.yaml; git diff --stat; date -u
```

```
134
roundtrip equal: True
Counter({'reproduced': 14, 'not_reproduced': 9, 'partially_reproduced': 7, 'blocked': 4})
['fig2ab-rt-modulation-larger-than-vd', 'fig2ab-common-boundary', 'suppfig3a-slopes-weakly-predict-rt', 'suppfig3b-no-serial-autocorrelation']
0 error(s)
 attempts/pisauro-2017-01.yaml                     | 773 +++++++++++++++++-----
 entries/pisauro-2017/README.md                    |  11 +-
 entries/pisauro-2017/entry.yaml                   |   2 +-
 entries/pisauro-2017/reproduce_pisauro_2017.ipynb | 309 +++++++--
 entries/pisauro-2017/vbd.py                       | 334 +++++++---
 5 files changed, 1076 insertions(+), 353 deletions(-)
Thu Dec 31 18:54:39 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
W=os.environ["TMPDIR"]+"/w/"
def ed(p,*prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a); s=s.replace(a,b)
    open(p,"w").write(s)
ed(W+"texts.py",("The published order of the 64 channel BrainCap MR was tried for the rest and fits less well","The order commonly given for the 64 channel BrainCap MR (from memory, no source cited) was tried for the rest and fits less well"))
ed("entries/pisauro-2017/vbd.py",("The published 64 channel BrainCap MR order (FC1, FC2, CP1, CP2, FC5 ... from channel\n# 21) was tried first and does not fit the correlations between channels.","The order commonly given for the 64 channel BrainCap MR (FC1, FC2, CP1,\n# CP2, FC5 ... from channel 21; no source cited) was tried first and fits the correlations less well."))
ed(W+"rec.py",("and the published order of the 64 channel BrainCap MR does not fit them.","and the order commonly given for the 64 channel BrainCap MR fits their correlations less well than one read from them."),
 ('''why="Blocked for the same reason as the claim before it in the report's table ("+("The control EEG experiment is not in the archive." if "suppfig2" in k else "The reward task is not in the archive.")+")"''','''why="Same ("+("the control EEG experiment is not in the archive" if "suppfig2" in k else "the reward task is not in the archive")+")."'''))
E
python3 $TMPDIR/w/edit.py && python3 $TMPDIR/w/rec.py && sed -n 324,334p entries/pisauro-2017/vbd.py; python tools/entry.py all entries/pisauro-2017 2>&1 | tail -4; date -u; cat executed/pisauro-2017/result.json
```

```
134
roundtrip equal: True
Counter({'reproduced': 14, 'not_reproduced': 9, 'partially_reproduced': 7, 'blocked': 4})
['fig2ab-rt-modulation-larger-than-vd', 'fig2ab-common-boundary', 'suppfig3a-slopes-weakly-predict-rt', 'suppfig3b-no-serial-autocorrelation']
CHANNELS = ("Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz Oz AF1 AF2 FC1 FC2 CP1 CP2 PO1 PO2 "
            "FC5 FC6 CP5 CP6 F1 F2 C1 C2 P1 P2 AF3 AF4 FC3 FC4 CP3 CP4 PO3 PO4 F5 F6 C5 C6 P5 P6 AF7 AF8 "
            "FT7 FT8 TP7 TP8 PO7 PO8 X61 FCz CPz X64").split()
LAYOUT = CHANNELS
# Electrode sites: (angle from the vertex, azimuth from the right ear, anticlockwise), degrees, rounded,
# from the 10-05 template positions distributed with MNE-Python.
POS = {
    "Fp1": (89, 107), "Fpz": (86, 90), "Fp2": (90, 74), "AF7": (92, 123), "AF3": (74, 110), "AF1": (67,
    101), "AFz": (65, 90), "AF2": (67, 78), "AF4": (73, 69), "AF8": (92, 57), "F9": (115, 139), "F7": (94,
    140), "F5": (76, 136), "F3": (60, 127), "F1": (48, 112), "Fz": (44, 90), "F2": (49, 67), "F4": (61, 53),
    "F6": (77, 44), "F8": (94, 40), "F10": (116, 41), "FT9": (117, 158), "FT7": (95, 159), "FC5": (72, 157),
Installed kernelspec registry-pisauro-2017 in executed/pisauro-2017/.venv/share/jupyter/kernels/registry-pisauro-2017
0 error(s)
pass  reproduce_pisauro_2017.ipynb  (3211 s)
Thu Dec 31 19:48:47 UTC 2026
{
[... 11 more lines not kept]
```

**Agent**

Final checks: compare this run's outputs with the previous one, build the round-2 handover, and tidy up my temporary files.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import nbformat,os
W=os.environ['TMPDIR']+'/w/'
nb=nbformat.read('executed/pisauro-2017/reproduce_pisauro_2017.ipynb',4); o=[]
for c in nb.cells:
    o.append(f"\n===== {c.id} {c.metadata.get('tags','')}")
    for x in c.get('outputs',[]): o.append(x.text if x.output_type=='stream' else ('[png]' if 'image/png' in x.get('data',{}) else str(x)[:500]))
n={l for l in "\n".join(o).split("\n") if "min]" not in l}; p={l for l in open(W+'fin.txt').read().split("\n") if "min]" not in l}
print("lines changed since the checked run:",list(n-p)[:5],list(p-n)[:5])
E
python tools/entry.py check entries/pisauro-2017 | tail -2; python tools/entry.py handover entries/pisauro-2017 | tail -3; rm -f $TMPDIR/tmp*Warp.nii.gz $TMPDIR/tmp*GenericAffine.mat; rm -rf $TMPDIR/w; git status --short | grep -v "^?? \.[a-zA-Z_]*"; date -u
```

```
lines changed since the checked run: [] []
0 error(s)
wrote executed/pisauro-2017/handover
 M attempts/pisauro-2017-01.yaml
 M entries/pisauro-2017/README.md
 M entries/pisauro-2017/entry.yaml
 M entries/pisauro-2017/reproduce_pisauro_2017.ipynb
 M entries/pisauro-2017/vbd.py
?? scripts
Thu Dec 31 19:50:21 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls -laR scripts | head; git log --oneline -1 -- scripts
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 16:01 scripts
```

**Agent**

I answered every point in the round-1 report, and one outcome changed. The final clean run passes in 54 minutes, with 0 errors from `check`. Nothing is committed.

## Outcomes
The record now has 14 reproduced, 7 partially reproduced, 9 not reproduced and 4 blocked.

**Changed:** `supptable1-other-eeg-clusters` goes from not reproduced to partially reproduced, which matches the verifier. My fMRI model had kept noisy EEG trials that the paper's EEG methods exclude. The verifier listed this (B7) as not affecting a conclusion, but it does:
- With those trials left out, the left precentral cluster appears (834 voxels, Z = 3.78).
- The largest Z near the pMFC peak rises from 1.20 to 2.08, still with no cluster, so the main fMRI result stays not reproduced.

**Kept against the verifier, with the disagreement recorded:**

| Claim | Mine | Verifier | Why I kept it |
|---|---|---|---|
| `fig2ab-rt-modulation-larger-than-vd` | reproduced | partial | The verifier agrees the evidence favours the window I adopted. The direction also holds with one window for fast and slow trials, though one of the two such checks is not significant (P = 0.11). |
| `fig2ab-common-boundary` | reproduced | partial | The protocol uses the claim's own seed. The conclusion now says it fails with the M2 fit and under three of the other four seeds. |
| `suppfig3a-slopes-weakly-predict-rt` | partial | reproduced | Only variants outside the criterion's listed readings fall within tolerance. |
| `suppfig3b-no-serial-autocorrelation` | not reproduced | partial | The criterion has one bound and no partial outcome. |

## Corrected
- **Electrode names (B1):** the verifier was right. I had read the names from the data but called them the cap's usual order. They are now stated as an assumption.
- **Size of the nine-electrode cluster (B2):** I now call it fragile, because channel 64 would make it ten if placed at its best-fitting site.
- **Striatum and vmPFC (B4):** Harvard-Oxford atlas labels replace the coordinate boxes. The coupling cluster is in vmPFC, and no variant shows a striatal one.
- **Smaller fixes:** I corrected the note on missing voxels (B11) and stated the template difference (B13). I also removed a wrong seed-sensitivity mark from `suppfig3a-slopes-weakly-predict-rt`.

## Added
- A table of each EEG claim's outcome under every fit, electrode choice and seed.
- Variants without late responses, and with sub-13 left out instead of sub-14.
- The M2 and L2 variants for all the fMRI models and the coupling analysis.
- A second registration seed and a check of image alignment at the pMFC.
- The number of table peaks expected to match by chance. For the RT map this is about 14 of 25, so its partial match is weak evidence.
- A new question for the paper's authors: were noisy trials left out of the fMRI regressor?

## Not done
- **Cap order:** I found no published channel order that fits, so none is cited.
- **Seeds:** the fMRI analyses use one model-fit seed and at most two registration seeds, not five, because of the time limit.
- **Wavelet source (B14):** I still have not read the cited paper. Seven cycles remains a default, and five gives the same result in the main reading.
- **Questions for a reader:** none, since the verifier found no misreading in the claims file.

## End of run

52 turns, 206 minutes, $5.70 at API prices, result: success.
