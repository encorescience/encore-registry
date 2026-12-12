# mayama-2025 · verifier-1 · run 49009450386

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; wc -c *
```

```
Exit code 1
total 228
drwxr-xr-x 6 runner runner    4096 Dec 12 18:52 .
drwxr-xr-x 8 runner runner    4096 Dec 12 18:52 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:20 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:20 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 18:52 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 18:52 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:20 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:20 .github
-rw-r--r-- 1 runner runner       0 Dec 12 18:52 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 18:20 .idea
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "mayama-2025.yaml"
}
```

```
1	# Claims for Mayama, Akita, Shimizu, Takano & Takahashi, "Bridging integrated information theory
2	# and the free-energy principle in living neuronal networks", arXiv preprint,
3	# doi:10.48550/arxiv.2510.04084, on dandiset 001611.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-12,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The arXiv preprint, from its PDF as extracted text (paper/10.48550-arxiv.2510.04084.txt).
8	# The file header says "arXiv v1", but the page stamp of the text reads "arXiv:2510.04084v2
9	# [q-bio.NC] 29 Jul 2026", so the text is version 2. It holds the main text, the Methods (sections
10	# 5.1 to 5.12), the Data and Code availability statements and the Supporting Information (Table S1,
11	# Figures S1 to S4 with their legends, and the Supplementary Note on the Ising neural Bayesian
12	# model). No figure page was opened; no number below is read from a figure.
13	#
14	# Code read. (1) The paper's analysis code, github.com/yunipoke/Bridging_integrated_information_
15	# theory_and_the_free_energy_principle_in_living_neuronal_networks, commit 17fdaeeb (2026-06-10;
16	# archived as Zenodo doi:10.5281/zenodo.20625936, v1.3). Python scripts Fig2b.py (PSTH plot),
17	# Fig2c-d.py (response KLD, preferring electrodes, s(1)-on/off responses), Fig3.py (reverse
18	# engineering of VFE, Bayesian surprise and accuracy; response IQR; Fig. 3 statistics), Fig4.py
19	# (pairwise PhiR, normalisation of the min-cut values, main-complex size, coreness, IQR inside and
20	# outside the main complex), Fig5.py (correlations, contrasts, regressions of Table S1 and Figs.
[... 834 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "mayama.py"
}
```

```
1	"""Loading and measures for Mayama et al. (arXiv 2510.04084) on dandiset 001611.
2	
3	Each NWB file holds one session (256 trials) of one experiment: the detected
4	spikes of every recorded electrode (a `units` row per electrode), the trial
5	table with the hidden source states `s` (256 x 2) and observations `o`
6	(256 x 32), and the electrode table. The experiment and session are named in
7	the file's `identifier` (`EXP27_SESSION001`).
8	
9	Where each parameter comes from:
10	
11	- Times. The trial table and the spike times are in milliseconds, although
12	  the files label them as seconds (checked in the notebook's data-check
13	  section); this module works in milliseconds.
14	- Evoked response: spike count from 10 to 300 ms after the trial's start time
15	  (claims file, M1; Methods 5.3). The window is taken as 10 <= t < 300 ms, a
16	  standard choice for a half-open bin that can move at most a spike that falls
17	  exactly on a bound (spike times are on a 0.05 ms grid).
18	- The stimulation time is taken to be the trial `start_time`; the notebook
19	  checks this against the evoked response.
20	- PSTH: 1 ms bins from 0 to 1000 ms after the trial start, per state, averaged
[... 525 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_mayama_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== CELL {i} [{c[\"cell_type\"]}] ===')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:6000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
"
```

```
<persisted-output>
Output too large (64.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bc2692b4-1259-41ae-9281-062b1c279923/tool-results/bcij0sq5s.txt

Preview (first 2KB):
=== CELL 0 [markdown] ===
# Reproducing Mayama et al. (2025) from dandiset 001611

**Paper.** Mayama T, Akita D, Shimizu S, Takano S, Takahashi H. Bridging integrated information
theory and the free-energy principle in living neuronal networks. arXiv preprint,
[doi:10.48550/arxiv.2510.04084](https://doi.org/10.48550/arxiv.2510.04084). The claims file was
written from the text of arXiv version 2 (page stamp 29 Jul 2026), with its Methods and
Supporting Information, and from the paper's analysis code at commit 17fdaeeb.

**Dandiset.** [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634), version
0.260611.0634. The paper cites the dandiset without a version. This is the only published version
(the draft has the same 2,700 assets and size), so it is pinned as the most recent published one.

**What the dandiset holds.** One NWB file per session: 27 experiments on 12 cultures, 100 sessions
each, 256 trials per session. Each file has the detected spikes of each recorded electrode (one
`units` row per electrode), the trial table with the hidden source states `s` and the 32
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/bc2692b4-1259-41ae-9281-062b1c279923/tool-results/bcij0sq5s.txt"
}
```

```
1	=== CELL 0 [markdown] ===
2	# Reproducing Mayama et al. (2025) from dandiset 001611
3	
4	**Paper.** Mayama T, Akita D, Shimizu S, Takano S, Takahashi H. Bridging integrated information
5	theory and the free-energy principle in living neuronal networks. arXiv preprint,
6	[doi:10.48550/arxiv.2510.04084](https://doi.org/10.48550/arxiv.2510.04084). The claims file was
7	written from the text of arXiv version 2 (page stamp 29 Jul 2026), with its Methods and
8	Supporting Information, and from the paper's analysis code at commit 17fdaeeb.
9	
10	**Dandiset.** [DANDI:001611](https://dandiarchive.org/dandiset/001611/0.260611.0634), version
11	0.260611.0634. The paper cites the dandiset without a version. This is the only published version
12	(the draft has the same 2,700 assets and size), so it is pinned as the most recent published one.
13	
14	**What the dandiset holds.** One NWB file per session: 27 experiments on 12 cultures, 100 sessions
15	each, 256 trials per session. Each file has the detected spikes of each recorded electrode (one
16	`units` row per electrode), the trial table with the hidden source states `s` and the 32
17	observations `o`, and the electrode table (recorded and stimulation electrodes).
18	
19	**Outside input.** The paper's Source Data (`SourceData.xlsx` in its code repository at commit
20	17fdaeeb) is read for the link claim and as the reference for the PSTH peaks. No other claim uses
[... 656 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/bc2692b4-1259-41ae-9281-062b1c279923/tool-results/bcij0sq5s.txt",
 "offset": 677
}
```

```
677	=== CELL 32 [code] ===
678	for rd in "ab":
679	    out = []
680	    for q, paper in [("VFE", 1.4e-3), ("BS", 6.0e-4), ("ACC", 1.5e-8)]:
681	        X = res[rd][q]
682	        d = X[:, -1] - X[:, 0]
683	        p = st.wilcoxon(X[:, 0], X[:, -1]).pvalue
684	        out.append(f"{q}: mean change {d.mean():.2f} (median {np.median(d):.2f}, up in {(d > 0).sum()}/27), p = {p:.2g} [paper {paper:g}]")
685	    print(f"reading ({rd}):\n  " + "\n  ".join(out))
686	sd_means = {q: sd[s][f"{c}_mean"].values for q, s, c in [("VFE", "Fig3b", "vfe"), ("BS", "Fig3c", "bs"), ("ACC", "Fig3d", "acc")]}
687	for q in sd_means:
688	    mine = (res["b"][q] - res["b"][q][:, :1]).mean(0)
689	    print(f"{q} mean change curve, reading (b) against Source Data: max abs difference {np.abs(mine - sd_means[q]).max():.2e}")
690	--OUT--
691	reading (a):
692	  VFE: mean change -64.38 (median -24.74, up in 5/27), p = 0.0017 [paper 0.0014]
693	  BS: mean change 28.90 (median 17.60, up in 20/27), p = 0.00067 [paper 0.0006]
694	  ACC: mean change 93.28 (median 49.83, up in 27/27), p = 1.5e-08 [paper 1.5e-08]
695	reading (b):
696	  VFE: mean change -64.24 (median -26.31, up in 6/27), p = 0.0014 [paper 0.0014]
[... 243 more lines not kept]
```

**Agent**

Notebook and claims are read. Next I'm running quick synthetic checks of the helpers, querying the archive, and checking the Supplementary Note formulas.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, mayama as M, scipy.stats as st
rng=np.random.default_rng(0)
ser=(rng.random((12,40,290))<rng.uniform(0.005,0.2,(12,1,1))).astype(np.int16)
ser[3]=0  # silent electrode
err=0
for tau in M.TAUS:
    P=M.phi_r_matrix(ser,tau)
    for i in range(12):
        for j in range(12):
            if i!=j: err=max(err,abs(P[i,j]-M.phi_r_pair_loop(ser,tau,i,j)))
    print(tau, 'min phi', P[np.triu_indices(12,1)].min().round(5), 'sym', np.abs(P-P.T).max())
print('max err',err)
# meta
rho=rng.uniform(-0.2,0.95,27); m=M.meta_rho(rho)
z=np.arctanh(rho); v=(1+rho**2/2)/97; w=1/v; zf=(w*z).sum()/w.sum(); Q=(w*(z-zf)**2).sum()
t2=max(0,(Q-26)/(w.sum()-(w**2).sum()/w.sum())); wr=1/(v+t2); zr=(wr*z).sum()/wr.sum()
print(m['est'], np.tanh(zr), m['Q'],Q)
# preferring / kld
c=rng.poisson(1,(3,20,5)).astype(np.uint16); s=np.tile(np.arange(4).repeat(5),(3,1)); c[:,:,4]=0; c[1,:,2]=0
print(M.preferring(c,s,'a'), M.preferring(c,s,'b'))
K,vv=M.kld(c,s); print(vv)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, mayama as M, scipy.stats as st
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null; which -a python3 python; for p in $(which -a python3 python); do $p -c "import numpy;print('$p ok')" 2>/dev/null; done; pip --version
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
pipx
pipx_bin
post-generation
primer
runner-cache
volume-initializer
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy h5py remfile 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import numpy, scipy; print(numpy.__version__, scipy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
2.5.5 1.18.1
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, mayama as M, scipy.stats as st
rng=np.random.default_rng(0)
ser=(rng.random((12,40,290))<rng.uniform(0.005,0.2,(12,1,1))).astype(np.int16)
ser[3]=0
err=0
for tau in M.TAUS:
    P=M.phi_r_matrix(ser,tau)
    for i in range(12):
        for j in range(12):
            if i!=j: err=max(err,abs(P[i,j]-M.phi_r_pair_loop(ser,tau,i,j)))
    print(tau, 'min phi', P[np.triu_indices(12,1)].min().round(6), 'sym', np.abs(P-P.T).max())
print('max err',err)
rho=rng.uniform(-0.2,0.95,27); m=M.meta_rho(rho)
z=np.arctanh(rho); v=(1+rho**2/2)/97; w=1/v; zf=(w*z).sum()/w.sum(); Q=(w*(z-zf)**2).sum()
t2=max(0,(Q-26)/(w.sum()-(w**2).sum()/w.sum())); wr=1/(v+t2); zr=(wr*z).sum()/wr.sum()
print(m['est'], np.tanh(zr), m['Q'],Q)
c=rng.poisson(1,(3,20,5)).astype(np.uint16); s=np.tile(np.arange(4).repeat(5),(3,1)); c[:,:,4]=0; c[1,:,2]=0
print(M.preferring(c,s,'a'), M.preferring(c,s,'b'))
K,vv=M.kld(c,s); print(vv)
# negative phi possible? correlated pair
x=(rng.random((2,200,290))<0.1).astype(np.int16); x[1]=x[0]
print([M.phi_r_matrix(x,t)[0,1].round(5) for t in M.TAUS])
"
```

```
1 min phi -0.0 sym 5.515878552520004e-16
2 min phi -0.0 sym 3.1170812458958252e-16
4 min phi 0.0 sym 5.184654788825682e-16
8 min phi -0.0 sym 4.0831053815804097e-16
16 min phi -0.0 sym 3.7556763254897874e-16
32 min phi -0.0 sym 3.625572064791527e-16
64 min phi -0.0 sym 2.7929047963226594e-16
max err 3.469446951953614e-18
0.4360020190329864 0.4360020190329864 578.1493142982335 578.1493142982334
(array([1, 2, 3]), array([], dtype=int64)) (array([1, 3]), array([], dtype=int64))
[0 1 3]
[np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0), np.float64(0.0)]
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import mayama as M, collections, re
a=M.list_assets(); print(len(a), sum(x['size'] for x in a)/1e9)
print(collections.Counter(re.sub(r'sub-\d+','sub-X',re.sub(r'\d{8}T\d{6}','T',x['path'])) for x in a))
i=M.version_info(); print(i.get('status'), i['metadata'].get('description','')[:1500])
print([ (r.get('identifier'), r.get('relation')) for r in i['metadata'].get('relatedResource',[])])
"; ls docs 2>&1 | head
```

```
2700 39.929261136
Counter({'sub-X/sub-X_ses-T_ecephys.nwb': 2700})
Valid Detected spikes in each session of each experiment. It has 100 sessions / 1 experiment × 27 experiment = 2,700 files. Each of them contains information about stimulation time, stimulation electrodes, recorded electrodes and detected spikes. See arXiv:2510.04084 (2025) for details on data collection.
[('arXiv preprint arXiv:2510.04084 (2025)', 'dcite:IsSupplementedBy'), ('https://doi.org/10.5281/zenodo.20625936', 'dcite:Requires')]
ls: cannot access 'docs': No such file or directory
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "lyapunov|1 ?− ?λ|atomic|Φatom|plateau|A\*|chi =|susceptib" 10.48550-arxiv.2510.04084.txt | head -60
```

```
558:and M(o) = D(o)KD(o), the local mean-field susceptibility ∂m∗/∂h⊤is expressed by
569:1 −λk
581:1 −λ2
586:Here we adopt the atomic partition πatom = {{1}, {2}, . . . , {N}} to give
587:Φatom(o) = 1
592:1 −λk(o)2 .
593:Near a positive critical mode λk →1, 1 −λ2
594:k ≃2(1 −λk). Thus the expressions
595:obtained above show that B(o) and Φatom(o) can both be amplified by shared effective
778:spatial and metabolic cost of maintaining it, the absence of recurrence, reduced susceptibility and stereotyped responses—conceptually, a low-entropy “solid-like” network.
920:+ λ0,1 −λ1,0.
1748:In this case, I −R(o)K = I −L(o) is regular. The local mean-field susceptibility at the posterior
1765:1 −λk
1772:1 −λk
1776:(1 −λk(o))−1 in Eq. (3) becomes large. Thus the symmetric matrix M(o) = R(o)1/2KR(o)1/2
1777:defines the effective modes that control the local susceptibility.
1905:1 −λk(o)
1927:t ] satisfies the Lyapunov equation
1929:Since M(o) = M(o)⊤and ρ(M(o)) < 1, the Lyapunov equation has the unique solution:
1935:1 −λk(o)2 qk(o)qk(o)⊤.
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.48550-arxiv.2510.04084.txt",
 "offset": 1880,
 "limit": 140
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n -E "992|1,024|1024|nonpreferring" 10.48550-arxiv.2510.04084.txt | head
```

```
181:We conducted 27 experiments across 12 independently prepared cultures using an HDMEA (26,400 electrodes; up to 1,024 recorded simultaneously at a sampling rate of 20
182:kHz; 32 stimulation channels and ≤992 recording channels). Spike rasters and PSTHs
878:26,400 electrodes arranged within an area of 3.85 mm × 2.10 mm, with 17.5-μm spacing between electrodes, of which up to 1,024 could be recorded simultaneously at
881:period, up to 1,024 electrodes with the highest amplitudes were selected for subsequent
887:up to 992 electrodes, excluding these 32 stimulation electrodes. Electrical stimulation
904:as non-preferring/inactive. The numbers of s(1)-preferring, s(2)-preferring, and nonpreferring/inactive electrodes were 352.0 ± 359.3, 353.1 ± 347.5, and 287.7 ± 311.0,
1411:[47] Ballini, M. et al. A 1024-channel cmos microelectrode array with 26,400 electrodes
```

**Agent**

**A. Outcomes** (25 claims in the claims file)

| Claim | My outcome | Reason |
|---|---|---|
| sourcedata-link | reproduced | Under reading (b) of M2, all 27 pairs are one to one, with experiment number equal to Source Data number. IQR and Bayesian surprise (BS) agree within 1% in 100/100 sessions for all 27; the largest relative error is 3e-5 (cell 22). Under reading (a) only 4/27 agree, so the paper's numbers used the code's rule (b). |
| fig2b-psth-peak | reproduced | The late maxima of (1,0) and (0,1) are at 96 and 112 ms, inside 90–220 ms, under every reading, and each is above the 10–100 ms minimum. The all-electrode curve matches the Source Data curve (r = 1.0, cell 24). |
| preferring-electrode-counts | reproduced | Reading (b), with the electrode-table denominator: 352.0 / 353.1 / 287.7, the same as the paper. That denominator gives the sum of about 993 that the criterion names (cell 26). With units alone, non-preferring is 255.7, outside tolerance. Under reading (a) all three counts fail (470.7 / 489.9 / 0.3). |
| fig2c-kld-increase | reproduced | n = 7,613 electrodes, the same as the paper. Median change +0.0605; Wilcoxon p = 2.66e-144 (paper 2.7e-144). The mean-change curve equals Source Data Fig2c (cell 28). |
| fig2d-s1-selective-growth | reproduced | The s(1) = 1 change is larger in 22 of 27 experiments. p = 0.00125 under (a) and 0.00247 under (b) (paper 2.5e-3). The session-100 means under (b) equal Source Data (cell 30). |
| fig3bcd-vfe-down-bs-acc-up | reproduced | Under both readings, variational free energy (VFE) falls (p = 0.0014 under b), BS rises (p = 6.0e-4) and accuracy rises (p = 1.5e-8). These are the paper's p-values, and accuracy rises more than BS (93.7 against 29.5) (cell 32). |
| fig3e-source-specific-surprise | reproduced (reading b) | Reading (b): k = 1,712 (p = 1.6e-44) and k = 1,487 (p = 1.5e-7), exactly the paper's values, against a chance level of 0.5 as the paper states. Reading (a), which the claims file names as main: the (0,1) test gives p = 0.63, so the result depends on the unpublished filter (cell 34). |
| fig3fg-iqr-tracks-surprise | reproduced | Reading (b): pooled ρ 0.777 [0.679, 0.848], p = 4.4e-22, Q = 626.8, I² = 95.9, τ² = 0.298, all the paper's values. Reading (a): 0.766, also inside the CI (cell 36). |
| fig4b-phi-final-increase | blocked (too_large) | Needs the pairwise PhiR matrices and the HPC.m hierarchical min-cut search, the complexes step, for 18,900 graphs of up to 972 vertices. Timed at about 14 h for PhiR alone, and about 3.6 h per graph for HPC by extrapolation (cell 38). The archive holds only the raw spikes, so the data is present; only the compute blocks it. |
| figs4-phi-hill-shaped | blocked (too_large) | Same as fig4b. |
| fig4c-hill-at-each-tau | blocked (too_large) | Same as fig4b. |
| fig4d-main-complex-size-hill | blocked (too_large) | Same as fig4b. |
| fig4ef-phi-scales-with-size | blocked (too_large) | Same as fig4b. |
| fig4gh-iqr-tracks-coreness | blocked (too_large) | Same as fig4b. |
| fig4i-iqr-inside-main-complex | blocked (too_large) | Same as fig4b. |
| fig5ab-phi-vfe-weak-positive | blocked (too_large) | Same as fig4b. |
| fig5cd-phi-bayesian-surprise | blocked (too_large) | Same as fig4b. |
| fig5ef-phi-accuracy-weak-positive | blocked (too_large) | Same as fig4b. |
| fig5-surprise-strongest | blocked (too_large) | Depends on fig5ab, fig5cd and fig5ef. |
| tables1-regressions | blocked (too_large) | Same as fig4b. |
| figs2-surprise-coefficients-positive | blocked (too_large) | Same as fig4b. |
| figs3-accuracy-coefficients-weaker | blocked (too_large) | Same as fig4b. |
| fig5gh-coreness-contrast-tracks-surprise-contrast | blocked (too_large) | Same as fig4b. |
| theory-shared-critical-mode | reproduced (numerical check of the derivation, no data) | Cell 41: the mode sums for χ, B, C and Φ_atom match the direct forms to about 1e-12. As λ* → 0.998, (1−λ*)B → A*/2 (5.80e-5 against 5.72e-5), (1−λ*)Φ → 0.255 (limit 0.25), and B/(2A*Φ) → 0.993. This agrees with Supplementary Note pp. 40–41. |
| theory-hill-shaped-eigenvalue | reproduced (numerical check, no data) | Cell 43: λ rises up to J = 1 (λ max 0.9992) and falls at every step on the ordered branch. The analytic dλ/dJ agrees with finite differences to 2e-4. |

**B. Problems**

1. [does not affect a conclusion] The claims file M2 calls reading (a), the Methods 5.3 rule, the "main" reading. Under (a), preferring-electrode-counts fails and fig3e's (0,1) test is not significant (p = 0.63). The link claim shows the paper's numbers come from the code's unreported filter (b), so this is a place where Methods 5.3 misdescribes the analysis. Cells 26 and 34 print both readings, but the notebook should say this outright.
2. [does not affect a conclusion] The claims file (preferring-electrode-counts) calls about 993 "the number recorded". The paper says at most 992 recording channels, excluding the 32 stimulation electrodes (lines 182 and 887 of the text). The dandiset's recorded units average 960.9. The paper's 287.7 is matched only by counting the 32 stimulation electrodes as non-preferring or inactive (cell 26). This is a misreading in the claims file; I report it rather than correct it. The outcome holds under the denominator the criterion names.
3. [does not affect a conclusion] The cell 38 timing of the blocked claims rests on extrapolation:
   - one igraph min cut on one graph (EXP4, session 1, τ = 64);
   - the assumption that each HPC cut splits off one vertex;
   - an unsupported "one hour per notebook" limit (cell 39).

   HPC itself is not implemented anywhere. Even a 100× faster min cut leaves hundreds of hours, so the blocked outcome stands.
4. [does not affect a conclusion] Open detail C (negative PhiR) was checked on one graph only (cell 38: 0 negative PhiR at all 7 scales). My synthetic tests also gave PhiR ≥ 0 to rounding. Reading (b) of C was not run, but this matters only if the blocked claims are run.
5. [does not affect a conclusion] The paper's SDs are population SDs (ddof = 0): 366.1/359.3 ≈ √(27/26), and the same for DIV 7.09/6.96. The notebook uses ddof = 1 and does not say so. No criterion uses the SDs.
6. [does not affect a conclusion] The theory-shared-critical-mode check (cell 41) takes B = ½ δhᵀχδh as given. It does not test the second-order KL expansion that the criterion lists, so it checks the mode algebra and the limits, not the full derivation.
7. [does not affect a conclusion] Smaller points:
   - Cell 9 checks the age (P0D) of only 3 experiments.
   - `read_session` has a dangling comment ("spikes 0 to 10 ms…") with no field behind it.
   - Cell 24's `late_max` does not print the "late maximum above minimum" condition as a boolean; the printed values satisfy it.

Helper checks I ran on synthetic data, all passing:
- `phi_r_matrix` against `phi_r_pair_loop`: largest difference 3e-18 over 132 pairs × 7 scales, including a silent electrode.
- `meta_rho` against an independent DerSimonian–Laird implementation: identical.
- `preferring` (a) and (b) and `kld` exclusions: behave as M2 and the fig2c criterion say.

I queried the archive myself: 2,700 assets, all `sub-*/sub-*_ses-*_ecephys.nwb`, 39.9 GB, with no derivative files. The 15 blocked claims are therefore computable in principle from the deposited spikes; only the compute stands in the way.

**C. What I could not check**

- Whether HPC's cost really scales as the cell 38 extrapolation assumes. Running HPC (or an equivalent) end to end on the smallest experiments (EXP26, n = 30; EXP9, n = 81; EXP16, n = 108) for all 100 sessions would have settled this. Comparing their per-experiment values with Source Data sheets Fig5d, Fig4f and FigS4 would also have let part of the Φ pipeline be verified.
- The real runtime limit behind "one hour per notebook". The notebook should state its source.
- The share of negative PhiR across experiments and τ. A per-experiment table of negative-PhiR fractions over a sample of sessions would answer it.
- The exact Ising KL divergence against its second-order form near λ = 1. This would need a small-N enumeration in cell 41.

## End of run

15 turns, 3 minutes, $1.33 at API prices, result: success.
