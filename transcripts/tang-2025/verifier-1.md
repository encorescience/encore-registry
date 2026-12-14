# tang-2025 · verifier-1 · run 49008971495

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; cat *.md 2>/dev/null | head -300
```

```
total 284
drwxr-xr-x 6 runner runner    4096 Dec 12 18:29 .
drwxr-xr-x 8 runner runner    4096 Dec 12 18:29 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:17 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:17 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 18:29 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 18:29 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:17 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:17 .github
-rw-r--r-- 1 runner runner       0 Dec 12 18:29 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:17 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:17 .mcp.json
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tang-2025.yaml
```

```
<persisted-output>
Output too large (53.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7b4cbe5e-b3bd-4315-a237-844d22437cdf/tool-results/bptgeq339.txt

Preview (first 2KB):
# Claims for Tang, Kelley, Kureli et al. (2025), "Capillaries susceptible to frequent stall
# dynamics revealed by comparing OCT and bessel-2PM measurements", J Cereb Blood Flow Metab,
# doi:10.1177/0271678x251353141, tested on DANDI:001537.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as served by Europe PMC (PMC12202391, JATS
# flattened): main text, Materials and methods, figure legends. Supplement 2 (equations and
# Tables S1 to S4) is in the same text file. Supplement 1 (Supplementary Figures S1 to S8) has no
# extracted text; its eight pages were read from the PDF (paper/...supp-sj-pdf-1...pdf), and claims
# on those figures quote the main-text sentence that cites them. The main figures have no PDF here;
# what they show is taken from the text and legends only.
#
# Code read: github.com/BUNPC/OCTBesselStalls, commit 17dfa0461761fbbb435702885c007367780399c4,
# the only content being OCT-Bessel-github.zip. It holds MATLAB scripts Figure2.m to Figure7.m and
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/7b4cbe5e-b3bd-4315-a237-844d22437cdf/tool-results/bptgeq339.txt"
}
```

```
1	# Claims for Tang, Kelley, Kureli et al. (2025), "Capillaries susceptible to frequent stall
2	# dynamics revealed by comparing OCT and bessel-2PM measurements", J Cereb Blood Flow Metab,
3	# doi:10.1177/0271678x251353141, tested on DANDI:001537.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-09, protocol pilot-20 (docs/protocol.md, Reader).
7	#
8	# Text read: the version of record, open access, as served by Europe PMC (PMC12202391, JATS
9	# flattened): main text, Materials and methods, figure legends. Supplement 2 (equations and
10	# Tables S1 to S4) is in the same text file. Supplement 1 (Supplementary Figures S1 to S8) has no
11	# extracted text; its eight pages were read from the PDF (paper/...supp-sj-pdf-1...pdf), and claims
12	# on those figures quote the main-text sentence that cites them. The main figures have no PDF here;
13	# what they show is taken from the text and legends only.
14	#
15	# Code read: github.com/BUNPC/OCTBesselStalls, commit 17dfa0461761fbbb435702885c007367780399c4,
16	# the only content being OCT-Bessel-github.zip. It holds MATLAB scripts Figure2.m to Figure7.m and
17	# FigureSupp.m, README files, and derived data (stall-o-grams and per-dataset statistics); only the
18	# scripts and READMEs were read, no data file was opened. What the scripts settle, used below:
19	#   - frame period 7.5 s for OCT (8 frames per min) and 1.75 s for Bessel-2PM (35 frames per min);
20	#     the Methods give ~0.125 Hz and ~0.57 Hz, the Results 1.8 s for Bessel.
[... 795 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_tang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n======== CELL {i} [{c['cell_type']}]")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--\n'+''.join(d['text/plain'])[:5000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
EOF
```

```
<persisted-output>
Output too large (77.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7b4cbe5e-b3bd-4315-a237-844d22437cdf/tool-results/b4hzawos9.txt

Preview (first 2KB):
======== CELL 0 [markdown]
# Reproducing Tang, Kelley, Kureli et al. (2025) from DANDI:001537

**Paper.** Tang R, Kelley JC, Kureli G, et al. Capillaries susceptible to frequent stall dynamics
revealed by comparing OCT and bessel-2PM measurements. J Cereb Blood Flow Metab (2025),
doi:10.1177/0271678x251353141.

**Dataset.** DANDI:001537, version 0.260921.1805, streamed. It is the only published version (the
draft holds the same 12 assets); the paper cites no version, so the most recent published one is
pinned (docs/protocol.md, author step 1.3).

**Outside data.** The paper's GitHub repository BUNPC/OCTBesselStalls at commit
17dfa0461761fbbb435702885c007367780399c4, read into memory. The claims file names it as the data of
every stall claim (`data: elsewhere`): the NWB files hold the angiograms only, while the stall-o-grams,
the stroke data and the 1-hour OCT recording are in the repository. Only the link claim tests the
match between the two.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/7b4cbe5e-b3bd-4315-a237-844d22437cdf/tool-results/b4hzawos9.txt"
}
```

```
1	
2	======== CELL 0 [markdown]
3	# Reproducing Tang, Kelley, Kureli et al. (2025) from DANDI:001537
4	
5	**Paper.** Tang R, Kelley JC, Kureli G, et al. Capillaries susceptible to frequent stall dynamics
6	revealed by comparing OCT and bessel-2PM measurements. J Cereb Blood Flow Metab (2025),
7	doi:10.1177/0271678x251353141.
8	
9	**Dataset.** DANDI:001537, version 0.260921.1805, streamed. It is the only published version (the
10	draft holds the same 12 assets); the paper cites no version, so the most recent published one is
11	pinned (docs/protocol.md, author step 1.3).
12	
13	**Outside data.** The paper's GitHub repository BUNPC/OCTBesselStalls at commit
14	17dfa0461761fbbb435702885c007367780399c4, read into memory. The claims file names it as the data of
15	every stall claim (`data: elsewhere`): the NWB files hold the angiograms only, while the stall-o-grams,
16	the stroke data and the 1-hour OCT recording are in the repository. Only the link claim tests the
17	match between the two.
18	
19	**Text the claims were written from.** The version of record (Europe PMC, PMC12202391), with
20	Supplement 2 (equations, Tables S1 to S4) and Supplement 1 (Figures S1 to S8, read from the PDF).
[... 629 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/7b4cbe5e-b3bd-4315-a237-844d22437cdf/tool-results/b4hzawos9.txt",
 "offset": 650,
 "limit": 650
}
```

```
650	frac_slow = sum(a for a, _ in slow) / (p[0] + p[2])
651	c = components(p)
652	print(f"by the shorter time constant: A slow / (A fast + A slow) = {c['A_slow'] / (c['A_fast'] + c['A_slow']):.3f}, tau slow {c['tau_slow']:.1f} min")
653	print(f"components with tau above 20 min (Results: tau slow > 20 min): {len(slow)}; their share of the amplitude {frac_slow:.3f}")
654	print(f"20-min OCT fit slow share {CO['A_slow'] / (CO['A_fast'] + CO['A_slow']):.3f}; recording length {t1h[-1] + 1 / 8:.0f} min")
655	print(f"straight line R2 {np.corrcoef(t1h, inc1h)[0, 1] ** 2:.4f}; curve {inc1h[0]:.2f} to {inc1h[-1]:.2f} %")
656	# Other start points: is the fit's split between components determined?
657	rng_free = [[5, 1, 20, 100, 1], [1, 5, 10, 60, 2], [10, 2, 30, 300, 1]]
658	print("code start: SSE", round(float(np.sum((f1h["fit"] - inc1h) ** 2)), 3))
659	for p0 in rng_free:
660	    from scipy.optimize import curve_fit
661	    q, _ = curve_fit(S.double_exp, t1h, inc1h, p0=p0, bounds=S.DOUBLE_BOUNDS, maxfev=200000)
662	    cq = components(q)
663	    print("start", p0, "->", np.round(q, 2), "SSE", round(float(np.sum((S.double_exp(t1h, *q) - inc1h) ** 2)), 3),
664	          f"; slow share {cq['A_slow'] / (cq['A_fast'] + cq['A_slow']):.3f}, tau slow {cq['tau_slow']:.0f} min")
665	--OUT--
666	1-hour fit A1, tau1, A2, tau2, prevalence: [100.    850.203 100.    850.476   3.386] ; R2 0.9707
667	by the shorter time constant: A slow / (A fast + A slow) = 0.500, tau slow 850.5 min
668	components with tau above 20 min (Results: tau slow > 20 min): 2; their share of the amplitude 1.000
669	20-min OCT fit slow share 0.914; recording length 60 min
[... 601 more lines not kept]
```

**Agent**

Now the helper module.

**Agent calls Read**

```json
{
 "file_path": "stalls.py"
}
```

```
1	"""Loading and measures for the capillary stall data of Tang, Kelley, Kureli et al. (2025).
2	
3	Tang et al. (2025), J Cereb Blood Flow Metab, doi:10.1177/0271678x251353141, on DANDI:001537.
4	
5	Two sources are read, both streamed into memory and never written to disk:
6	
7	- DANDI:001537 at the pinned version: one NWB file per healthy dataset (12), each holding the
8	  OCT angiogram time series (x, y, depth, 160 volumes), the Bessel-2PM angiogram time series
9	  (x, y, 700 frames) and, in 10 of 12, a Gaussian-focus 2PM z-stack. The files hold no stall
10	  annotations.
11	- The paper's GitHub repository BUNPC/OCTBesselStalls at commit `REPO_COMMIT`, whose only
12	  content is OCT-Bessel-github.zip: MATLAB scripts Figure2.m to Figure7.m and FigureSupp.m, the
13	  stall-o-grams of the 12 healthy datasets (OCT: stalling capillaries x 160 frames; Bessel-2PM:
14	  all capillaries x 700 frames, 0 not stalled, 1 stall, 2 plasma-only stall), per-dataset
15	  statistics, the stroke stall-o-grams (8 mice x 5 timepoints, 80 frames) and a 1-hour OCT
16	  stall-o-gram. The claims file names it as the data of every stall claim (`data: elsewhere`).
17	
18	Where the parameters come from:
19	
20	- Frame periods 7.5 s (OCT) and 1.75 s (Bessel-2PM): Figure2.m and Figure4.m (`tPerFrame`), as
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import numpy as np, stalls as S
# rates: counts/20 on 0.05 centres, counts/10 on 0.1 centres; expected: edge values go to the lower bin
for k in range(0,41):
    r=k/20
    b=int(np.argmax(S.mhist([r],S.RATE_CENTRES)))
    exp=max(k-1,0) if k>0 else 0
    if b!=min(exp,len(S.RATE_CENTRES)-1): print("rate20 misbin",k,r,b,exp)
for k in range(0,21):
    r=k/10
    b=int(np.argmax(S.mhist([r],S.STROKE_RATE_CENTRES)))
    exp=max(k-1,0)
    if b!=min(exp,len(S.STROKE_RATE_CENTRES)-1): print("rate10 misbin",k,r,b,exp)
for n in range(1,200):
    d=n*1.75; b=int(np.argmax(S.mhist([d],S.BESSEL_DUR_CENTRES))); 
    if b!=min(n-1,len(S.BESSEL_DUR_CENTRES)-1): print("bes misbin",n,b)
    d=n*7.5; b=int(np.argmax(S.mhist([d],S.OCT_DUR_CENTRES)))
    if b!=min(n-1,len(S.OCT_DUR_CENTRES)-1): print("oct misbin",n,b)
print("done mhist")
# runs / drop_short / cum_incidence
m=np.array([[0,1,1,0,1,0,0,1,1,1,1],[0]*11,[1]*11],bool)
print(S.runs(m[0]), S.stall_counts(m), S.durations(m,2.0), S.mean_durations(m,1.0))
print(S.drop_short(m,4).astype(int))
print(S.cum_incidence(m,10))
# logrank vs lifelines / manual
try:
    from lifelines.statistics import logrank_test
    rng=np.random.default_rng(0)
    t1=rng.integers(1,81,200).astype(float); e1=rng.random(200)<0.3; t1[~e1]=80
    t2=rng.integers(1,81,150).astype(float); e2=rng.random(150)<0.4; t2[~e2]=80
    for w,lw in [("logrank",None),("gehan","wilcoxon"),("tarone","tarone-ware"),("fh10","fleming-harrington")]:
        kw={} if lw is None else {"weightings":lw}
        if lw=="fleming-harrington": kw.update(p=1,q=0)
        r=logrank_test(t1,t2,e1,e2,**kw)
        print(w, S.weighted_logrank(t1,e1,t2,e2,w), r.test_statistic, r.p_value)
except ImportError as ex: print("no lifelines", ex)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null; which -a python3 python; pip --version 2>&1; uv --version 2>&1
```

```
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipelinesagent-cache
pipx
pipx_bin
post-generation
primer
runner-cache
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv venv -q $TMPDIR/v && uv pip install -q -p $TMPDIR/v numpy scipy h5py remfile requests lifelines 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import numpy, lifelines; print('ok')"
```

```
ok
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF'
import numpy as np, stalls as S
for k in range(0,41):
    r=k/20; b=int(np.argmax(S.mhist([r],S.RATE_CENTRES))); exp=max(k-1,0)
    if b!=min(exp,len(S.RATE_CENTRES)-1): print("rate20 misbin",k,r,b,exp)
for k in range(0,21):
    r=k/10; b=int(np.argmax(S.mhist([r],S.STROKE_RATE_CENTRES))); exp=max(k-1,0)
    if b!=min(exp,len(S.STROKE_RATE_CENTRES)-1): print("rate10 misbin",k,r,b,exp)
for n in range(1,200):
    d=n*1.75; b=int(np.argmax(S.mhist([d],S.BESSEL_DUR_CENTRES)))
    if b!=min(n-1,len(S.BESSEL_DUR_CENTRES)-1): print("bes misbin",n,b)
    d=n*7.5; b=int(np.argmax(S.mhist([d],S.OCT_DUR_CENTRES)))
    if b!=min(n-1,len(S.OCT_DUR_CENTRES)-1): print("oct misbin",n,b)
print("done mhist")
m=np.array([[0,1,1,0,1,0,0,1,1,1,1],[0]*11,[1]*11],bool)
print(S.runs(m[0]), S.stall_counts(m), S.durations(m,2.0), S.mean_durations(m,1.0))
print(S.drop_short(m,4).astype(int)); print(S.cum_incidence(m,10))
from lifelines.statistics import logrank_test
rng=np.random.default_rng(0)
t1=rng.integers(1,81,200).astype(float); e1=rng.random(200)<0.3; t1[~e1]=80
t2=rng.integers(1,81,150).astype(float); e2=rng.random(150)<0.4; t2[~e2]=80
for w,lw in [("logrank",None),("gehan","wilcoxon"),("tarone","tarone-ware"),("fh10","fleming-harrington")]:
    kw={} if lw is None else {"weightings":lw}
    if lw=="fleming-harrington": kw.update(p=1,q=0)
    r=logrank_test(t1,t2,e1,e2,**kw)
    print(w, np.round(S.weighted_logrank(t1,e1,t2,e2,w),5), round(r.test_statistic,5), round(r.p_value,5))
# fit_curve recovery
t=np.arange(160)/8; true=[2,1.5,18,25,0.8]
rng=np.random.default_rng(1); curves=S.double_exp(t,*true)+rng.normal(0,0.3,(12,160))
print(np.round(S.fit_curve("double",t,curves)["params"],2))
EOF
```

```
done mhist
[(np.int64(1), np.int64(2)), (np.int64(4), np.int64(1)), (np.int64(7), np.int64(4))] [3 0 1] [ 4.  2.  8. 22.] [ 2.33333333 11.        ]
[[0 0 0 0 0 0 0 1 1 1 1]
 [0 0 0 0 0 0 0 0 0 0 0]
 [1 1 1 1 1 1 1 1 1 1 1]]
[10. 20. 20. 20. 20. 20. 20. 20. 20. 20. 20.]
logrank [4.1323  0.04207] 4.1323 0.04207
gehan [4.19676 0.0405 ] 4.19676 0.0405
tarone [4.17412 0.04105] 4.17412 0.04105
fh10 [4.19676 0.0405 ] 4.19676 0.0405
[ 2.01  1.48 17.85 24.68  0.77]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001537/versions/0.260921.1805/assets/?page_size=100" | $TMPDIR/v/bin/python -c "import json,sys; d=json.load(sys.stdin); print(d['count']); [print(a['path'], a['size']) for a in d['results']]"; curl -s "https://api.dandiarchive.org/api/dandisets/001537/versions/0.260921.1805/info/" | $TMPDIR/v/bin/python -c "
import json,sys; d=json.load(sys.stdin); m=d['metadata']; print(d['version'], d['status']); print(json.dumps(m.get('assetsSummary'),indent=0)[:1500]); print(m.get('relatedResource')); print(m.get('description','')[:300])"; curl -s "https://api.dandiarchive.org/api/dandisets/001537/versions/" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "repeatab|manually identified|equation \(4\)|pairwise|log-rank|branch order" 10.1177-0271678x251353141.txt | cut -c1-600 | head -40
```

```
9:Transient stoppages of red blood cell (RBC) flow through capillaries—termed capillary stalls—occur persistently in neurological disorders such as Alzheimer’s disease and ischemic stroke and can interrupt oxygen delivery and exacerbate neurological damage. Effective imaging tools and analyses are necessary to understand the nature, role, and prevention of stalls. In this study, we dissect differences in stalls measured by two-photon Bessel beam microscopy (Bessel-2PM) and optical coherence tomography (OCT) to gain insight into the temporal dynamics of stalls. Twenty-minute series of volumetri
33:For two-photon imaging, a custom-built Bessel-2PM microscope with a 100 µm axial PSF was used. 14 Animals were anesthetized with isoflurane (3% induction, 1% maintenance) before being retro-orbitally injected with 50 µL of Texas Red dextran (5% in PBS; 150 kDa). 15 The dye was excited at 920 nm using a tunable Ti: Sapphire laser (Insight X3, Spectra Physics) to acquire fluorescence images of vasculature at ∼0.57 Hz for 20 minutes (700 total frames). Each dataset had an ROI of 713 × 713 µm (512 × 512 pixels). Stalls were annotated using a semi-automated approach developed previously. 15 This
61:The rate of stalls for each capillary was computed by dividing the number of stalls by the 20-minute recording time. The normalized cumulative sum was calculated for each dataset before performing a pairwise t-test between the Bessel-2PM and OCT datasets at each stall rate bin. The bins of the Bessel-2PM duration histogram were grouped to form new bins equivalent to OCT duration histogram bins based on whether the mean of each Bessel-2PM bin was within the OCT bin boundaries. (4) Repeatability = # of common stalling capillaries total # of capillaries ( adjusted )
63:Repeatability between datasets was quantified using equation (4) . The adjusted total number of capillaries is the number of capillaries visible in both recordings, excluding segments that were not captured in both volumes
[... 18 more lines not kept]
```

**Agent**

**Verification report, round 1: Tang et al. 2025 (doi:10.1177/0271678x251353141) on DANDI:001537 0.260921.1805**

The claims file lists 27 claims. My outcomes: 18 reproduced, 1 partially reproduced, 3 not reproduced, 5 blocked.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| github-stallogram-link | reproduced | Cell 16: all 12 repository datasets match one NWB file each by name, subject, sex, and OCT and Bessel frame counts (160 and 700). The clock check in cells 17 and 19 is weak, but the criterion does not use it to decide. |
| fig2ab-double-exponential-fits-better | reproduced | Cell 21: the double exponential has the higher R² for both methods (Bessel 0.99928 against 0.98919; OCT 0.99811 against 0.99413). The Bessel gain (0.0101) is larger than OCT's under reading (a) (0.0040) and reading (b) (0.0047). |
| tables2-single-exponential-coefficients | reproduced | Cell 24: all 6 coefficients are within tolerance, most to 3 decimals (for example Bessel A 17.604 against 17.61, OCT tau 12.338 against 12.34). |
| tables3-double-exponential-populations | reproduced | Cell 26: 8 of 8 values are within tolerance and all five relations hold. Bessel A slow is at its bound of 100 with tau slow 184, as the criterion expects. |
| fig2c-downsampled-bessel-matches-oct | reproduced | Cell 28: 160 of 160 points lie inside the OCT mean ± SD. At 20 min the down-sampled curve is 8.0% from OCT, against 39.7% for the full Bessel curve. |
| fig2c-long-stalls-similar | reproduced | Cell 30: 160 of 160 points lie inside the band, and the 20-min values differ by 3.1%. |
| figs1-one-hour-shifts-to-slow | reproduced (fragile) | Cell 32: the fit is degenerate. Both components are at A = 100 with tau of about 850 min, so all amplitude sits in a population with tau far above 60 min. The notebook's own sort by shorter tau gives a slow share of 0.500, which would make this partial (problem 1). A straight line fits as well (R² 0.972 against 0.971). |
| figs7-10min-fits-equal | reproduced | Cell 34: R² is 0.99903 (double) and 0.99862 (single); both are within 0.999 ± 0.001. |
| fig3a-rates-exponential-minority-frequent | reproduced | Cell 36: the counts are exactly 247 and 320. High-rate share is 0.247 (OCT) and 0.138 (Bessel). Low rate holds under reading (b) for both methods. Under reading (a) OCT is at 0.486, as the claims file anticipated. The histograms fall from bin 1 to bin 3. |
| fig3b-oct-fewer-low-rate | reproduced | Cell 38: Bessel is higher at p < 0.05 in 9 bins (paired) and 11 bins (two-sample). OCT is never significantly higher. |
| figs3-duration-not-related-to-rate | not_reproduced | Cell 40: rank-sum (a) and Spearman (d) are significant in both methods (p ≤ 3e-6), and (c) is significant for Bessel (p 0.0007). Only the t-test (b) is not significant (0.055 and 0.68). The criterion requires no significant reading, so it fails; but the readings disagree, and (a) and (d) are partly an artifact (problem 2). |
| figs4-imaging-sequence-no-effect | blocked (data_missing) | Confirmed in the archive: the API lists 12 assets and 7 subjects (001 to 007), all main-experiment sessions. The repository has no control data either (cell 66). |
| fig4-most-stalls-short | reproduced | Cell 42, reading (ii)(a): the counts are exactly 809 and 662; OCT has 0.790 of stalls under 10 s and Bessel 0.822. |
| fig4-duration-distributions-comparable | not_reproduced | Cell 44: 12 of 32 bins (paired) and 14 of 32 (two-sample) differ at p < 0.05, all at 33.75 s or longer. The largest mean difference is only 0.043. |
| fig5a-repeatability-10min | blocked (metadata_insufficient) | No capillary identity across weeks: the OCT stall-o-grams hold only stalling rows, and the Bessel row counts differ by week (cell 46). The consecutive half is computable: under reading (b), OCT 72.7 and Bessel 43.7 are both within tolerance, with Bessel below OCT. |
| fig5b-repeatability-20min | blocked (metadata_insufficient) | Needs capillaries matched across weeks and across modalities. Neither the NWB files nor the stall-o-grams give capillary positions. |
| fig5-bessel-repeatability-rises-with-duration | blocked (metadata_insufficient) | Depends on the 1-week values, which cannot be computed (same reason as fig5a). |
| fig6c-frequent-stallers-repeat | reproduced | Cell 48: both readings rise monotonically for both methods (README reading: OCT 0.52 to 0.91, Bessel 0.34 to 0.86). |
| fig6d-oct-more-frequent-stallers | reproduced | Cell 50: OCT is above Bessel at x = 2, 3 and 4 (0.64, 0.41, 0.28 against 0.48, 0.25, 0.15). |
| fig7a-stroke-incidence-differs | reproduced | Cell 52: under every weighting, day 2 has p ≈ 1e-5 and week 1 p ≈ 0.0056 (the paper gives 0.0001 and 0.005), both with higher incidence. |
| tables4-stroke-prevalence | not_reproduced | Cell 54: only 2 of 5 prevalences are within tolerance (day 2 3.32 against 2.90 ± 0.31; week 1 1.48 against 2.02 ± 0.2; week 2 0.97 against 1.08 ± 0.06). Partial needs at least 3. |
| fig7bc-stroke-shift-to-frequent | reproduced | Cell 56: the counts are exact (140, 181, 179, 170, 180). Under reading (b), day 2 has p 0.049 (paired) and 0.039 (two-sample), and week 1 has 0.025 and 0.036, both lower than baseline. Day 2 is borderline. |
| fig7d-stroke-more-stalls | partially_reproduced | Cell 58: the totals exceed baseline under both readings. Under neither reading do all baseline-occupied bins rise at both day 2 and week 1 (week 1 fails at 26.25 s and 236.25 s, or at 63.75 s and 236.25 s). |
| fig7e-stroke-short-stalls-fraction | reproduced (fragile) | Cell 60: only reading (ii) with the paired test passes (week 2 at 11.25 s, p 0.016; week 4 first bin, p 0.015). Reading (i) and the two-sample test fail at week 2. |
| discussion-more-stalling-in-bessel | reproduced | Cell 62: Bessel has more stalling capillaries in 7 of 12 pairs, exactly at the threshold, and 320 against 247 in total. |
| discussion-plasma-only-stalls | reproduced | Cell 64: reading (a) gives +2.81 points of incidence, and stalling capillaries rise 16.4% (per-dataset mean) or 15.0% (pooled). Both are within tolerance. |
| figs8-branch-order-venous | blocked (data_missing) | No branch-order field is in either source. In principle branch order could be traced by hand on the NWB Bessel images, but stall-o-gram rows have no positions, so stalls cannot be linked to segments. |

### B. Problems

1. **[affects a conclusion] Cell 32, `components`, figs1.** The default-start fit returns two identical components (tau 850.2 and 850.5 min). Sorting by the shorter tau labels one of them "fast" and gives a slow share of 0.500, which fails the 0.91 criterion. Counting components with tau above 20 min gives 1.000. The outcome turns on how a degenerate fit is labelled, and the notebook prints both without resolving it. The other start points reach a higher SSE (229.8 against 224.9), so the default-start fit stands.
2. **[affects a conclusion] Cell 40, figs3.**
   - The criterion has no verdict when its readings disagree, which is the case here.
   - Readings (a) and (d) are confounded by the number of stalls per capillary. Most stalls are one frame long, so low-rate capillaries (1 or 2 stalls) mostly have a mean duration equal to the minimum (OCT median 7.50 s). Averages over 6 or more stalls almost always sit above it. That alone produces a rank difference.
   - `stats.ranksums` has no tie correction (it is conservative here, so the direction holds).
   - The flaw is in the claims file's readings; the notebook followed them as written.
3. **[affects a conclusion, possibly] Cell 54, tables4.** The time axis `np.arange(80)*7.5/60` (starting at 0) is carried over from Figure2.m and not checked against Figure7.m. The prevalence term is sensitive to the time origin, and no alternative origin was tried. The healthy fits match Tables S2 and S3 to 3 decimals, so the convention is probably right, but this is unverified for the stroke data.
4. **[does not affect a conclusion] Cells 45 and 46, fig5a.** The whole claim is marked blocked, but the consecutive half was computed and not judged. Reading (b) puts both consecutive values within tolerance with Bessel below OCT. That should be recorded as partial evidence. The criterion's ordering condition at 1 week still cannot be met.
5. **[does not affect a conclusion] Cell 28, `T_DOWN`.** Each down-sampled subset `s::4` is timed from 0, ignoring its offset of s × 1.75 s. The effect is at most 5.25 s on the curves, against 160 of 160 points inside the band.
6. **[does not affect a conclusion] `healthy_datasets`.** The Bessel total is taken as the row count, 210 for Mouse002_1, where the statistics file uses 209 (cell 5 shows a difference of at most 0.10 points). Code 3 is treated as not stalled; this is a stated assumption, and the 321 variant is reported.
7. **[does not affect a conclusion] Cell 48, fig6c.** The recomputed counts differ from the repository's precomputed `OCTRepeatRate.mat` (for example 247 against 241 at x = 1, and 128 against 115 repeating). The difference is not explained, though both are monotone.
8. **[does not affect a conclusion] Cells 17 and 19, clock check.** The evidence that the annotations share the images' clock is weak:
   - Only 4 of 12 files have a lag-0 mean above every far lag.
   - For OCT, the lag-0 value (0.488) is below several shifted lags (up to 0.555).

   The link therefore rests on names and frame counts only. The claims file does not use the clock check to decide the outcome.
9. **[does not affect a conclusion] Claims file, fig3a low-rate reading (b).** "Below 0.3" is the exact complement of the high-rate group, so "more than half low" follows automatically whenever "fewer than half high" holds. Under that reading the condition tests nothing new.
10. **[does not affect a conclusion] Cell 60, fig7e.** The pass comes from 1 of 4 reading combinations over several bins, with no correction for multiple comparisons. The criterion allows this, but the result is fragile.

**Helper checks.** I ran these on synthetic inputs and found no errors:
- `mhist` assigns every edge value (rates k/20 and k/10, durations n × 1.75 and n × 7.5) to the lower bin.
- `runs`, `drop_short`, `cum_incidence` and `mean_durations` give the right values.
- `weighted_logrank` matches lifelines exactly for log-rank, Wilcoxon, Tarone-Ware and Fleming-Harrington(1,0).
- `fit_curve` recovers known double-exponential parameters.

### C. What I could not check, and the output that would have let me

- **Figure7.m's time axis and how it calls the stroke fit** (problem 3). A tables4 fit with t = (1:80) × 7.5/60, printed next to the current one, would settle it.
- **The repository's full file list and the fields of the statistics `.mat` files.** Only the directory names are printed (cell 66), so I cannot confirm that nothing in the repository matches capillaries across weeks or modalities (fig5a, fig5b, fig5-bessel). Printing `list(repo)` and the keys of one `_Stats.mat` and one `_w_Plasma.mat` would settle it.
- **Whether MATLAB's `0.025:0.05:2` edges match numpy's at rate values on a bin edge.** This could move borderline bins, such as fig7bc day 2 at p 0.049. The per-bin counts of capillaries whose rate falls exactly on an edge would show how much is at stake.
- **figs1:** the fit with the fast component's tau bounded at or below 20 min (or the SSE over a grid of that tau) would show whether the degenerate solution is the only optimum.
- **figs3:** a tie-corrected Mann-Whitney test, and the same comparison among capillaries with equal stall counts, would separate a real difference from the averaging artifact.
- **fig5a:** a printed within-tolerance check of the consecutive values under each denominator reading.

The DANDI API confirms 12 assets, 7 subjects and the version status Valid. Nothing beyond the API was downloaded.

## End of run

14 turns, 4 minutes, $1.51 at API prices, result: success.
