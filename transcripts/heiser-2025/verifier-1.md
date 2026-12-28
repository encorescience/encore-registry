# heiser-2025 · verifier-1 · run 48958026921

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 288
drwxr-xr-x 6 runner runner    4096 Dec 12 10:13 .
drwxr-xr-x 8 runner runner    4096 Dec 12 10:13 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 09:23 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 09:23 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 10:13 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 10:13 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 09:23 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 09:23 .github
-rw-r--r-- 1 runner runner       0 Dec 12 10:13 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 09:23 .idea
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "heiser-2025.yaml"
}
```

```
1	# Claims for Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl
2	# (2025), "Brain-wide microstrokes affect the stability of memory circuits in the hippocampus",
3	# Nature Communications, doi:10.1038/s41467-025-58688-4, on DANDI:001184.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
6	# Actions"), 2026-12-09, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
7	#
8	# Text read: the version of record (paper/10.1038-s41467-025-58688-4.txt, Europe PMC
9	# PMC11992252, open access JATS): main text, figure legends, Methods, Data and Code
10	# availability. The Supplementary Information (41467_2025_58688_MOESM1_ESM.pdf: Table S1 with
11	# the test and exact p-value of every significant comparison, Table S2 with each mouse's ID,
12	# strain, sex, group and neurons imaged per session, Figures S1 to S8 with legends) is in the
13	# same text file and was read there; the PDF was not opened, as the text was legible. The
14	# Source Data workbook and the Peer Review file are not under paper/ and were not read.
15	# Figure panels were read from their legends and the Results; no claim needs a value read off
16	# a plot.
17	#
18	# Code read (Code availability, Zenodo doi:10.5281/zenodo.14906653): the GitHub repository
19	# Wahl-lab/Heiser_BrainwideMicrostrokes, tag v1, commit
20	# 2bc9f982a7805f62087403634660c4a9a51cc74b (2025-01-28). It holds the DataJoint table code of
[... 922 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "heiser-2025.yaml",
 "offset": 943,
 "limit": 700
}
```

```
943	  expected:
944	  - quantity: accuracy, Sham, early
945	    value: 23.8
946	    tolerance: 2.6
947	    unit: percent
948	  - quantity: accuracy, Recovery, early
949	    value: 11.8
950	    tolerance: 0.7
951	    unit: percent
952	  - quantity: accuracy, No-Recovery, early
953	    value: 9.3
954	    tolerance: 1.1
955	    unit: percent
956	  - quantity: sensitivity, Sham, early
957	    value: 85.2
958	    tolerance: 2.4
959	    unit: percent
960	  - quantity: sensitivity, Recovery, early
961	    value: 72.5
962	    tolerance: 3.9
[... 667 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_heiser_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain']))
            else: print('--OUT-- (non-text)', list(d))
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1750 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Heiser et al. (2025) on DANDI:001184
3	
4	Paper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl (2025),
5	"Brain-wide microstrokes affect the stability of memory circuits in the hippocampus", Nature
6	Communications, [doi:10.1038/s41467-025-58688-4](https://doi.org/10.1038/s41467-025-58688-4).
7	
8	Dataset: [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version
9	0.240829.1458. The paper's Data availability cites this version
10	(10.48324/dandi.001184/0.240829.1458), and it is the only published version, so it is pinned.
11	
12	Claims: `claims/heiser-2025.yaml`, written from the version of record (Europe PMC full text) with
13	its Supplementary Information. Method details the claims file lacks are taken from the paper and
14	from its code (github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit 2bc9f98), cited in
15	`heiser2025.py`.
16	
17	The files hold, per imaging session, dF/F of all accepted ROIs, the ROI masks, VR position, speed,
18	licks, reward-zone epochs, trials and the session's SI task performance. They hold no matches of
19	cells across sessions, no CASCADE spike probabilities, no histology and no sensorimotor tests, so
20	the claims that need these are blocked.
[... 875 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 896,
 "limit": 860
}
```

```
896	   late       stab_pc 0.334 0.150 -0.127 0.677 20
897	   late pc_ratio_code 0.476 0.034  0.042 0.759 20
898	early, reading a: metrics with r > 0 and interval above 0: 2 of 2 testable
899	early, reading b: metrics with r > 0 and interval above 0: 2 of 2 testable
900	late, reading a: metrics with r > 0 and interval above 0: 1 of 2 testable
901	late, reading b: metrics with r > 0 and interval above 0: 1 of 2 testable
902	
903	==================== 34 markdown
904	## Decoder
905	
906	The within-session Bayesian decoder (Methods; code hheise_decoder.py): top 100 cells by
907	within-session stability, dF/F, running frames, leave one trial out. Chance from decoding with
908	the bins of the training maps permuted (10 per held-out trial).
909	==================== 35 code
910	dm = h.per_mouse_phase(df, ["dec_acc", "dec_sens", "dec_chance_acc", "dec_chance_sens"])
911	for c in ["dec_acc", "dec_sens", "dec_chance_acc", "dec_chance_sens"]:
912	    dm[c] = 100 * dm[c]
913	print("empirical chance, mean over all sessions: accuracy %.2f%% (paper 1.25%%), sensitivity %.2f%% (paper 43.75%%)" % (
914	    100 * df.dec_chance_acc.mean(), 100 * df.dec_chance_sens.mean()))
915	print("expected sensitivity of a uniform random guess with the widened zones: %.2f%%" % (100 * h.rz_bins_widened().mean()))
[... 836 more lines not kept]
```

**Agent**

I've read the notebook and the claims file; now reviewing the helper module.

**Agent calls Read**

```json
{
 "file_path": "heiser2025.py"
}
```

```
1	"""Loading and measures for Heiser et al. (2025) on DANDI:001184.
2	
3	Paper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl (2025),
4	"Brain-wide microstrokes affect the stability of memory circuits in the hippocampus", Nature
5	Communications, doi:10.1038/s41467-025-58688-4. Claims: claims/heiser-2025.yaml.
6	
7	Each NWB file is one imaging session of one mouse. It holds dF/F of all accepted ROIs, the ROI
8	masks, the VR position and speed (125 Hz), lick, reward-zone and running epochs, the trials and
9	the session's SI task performance (`si_perf`). It holds no cross-session cell matches, no
10	CASCADE spike probabilities, no histology and no sensorimotor tests.
11	
12	Where each parameter comes from:
13	- "Methods" means the paper's Methods section named after it; "code" means the paper's repository
14	  github.com/Wahl-lab/Heiser_BrainwideMicrostrokes at commit 2bc9f982a7805f62087403634660c4a9a51cc74b
15	  (Code availability), file named after it; "claims" means claims/heiser-2025.yaml.
16	- A detail neither fixes is marked "standard choice" when it cannot change a result, and
17	  "assumption" otherwise.
18	"""
19	
20	import ast
[... 849 more lines not kept]
```

**Agent**

The notebook review is done; now checking the archive for the blocked claims (asset list and metadata only).

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/0.240829.1458/assets/?page_size=1000" -o assets.json; python3 -c "
import json,collections,re
a=json.load(open('assets.json'))
print(a['count'])
paths=[x['path'] for x in a['results']]
print(collections.Counter(p.split('.')[-1] for p in paths))
print(collections.Counter(p.split('/')[0] for p in paths))
print(paths[:3])
print([p for p in paths if not p.endswith('.nwb')])
for aid in ['28c3c0d3-ede2-44aa-b37f-29bc149ad3f0','aaf5b47e-ee7a-4bfd-a333-40ea8499356c']:
  print([ (x['path'],x['size']) for x in a['results'] if x['asset_id']==aid])
"
curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/0.240829.1458/" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d.get('description')); print(d.get('assetsSummary')); print([k for k in d])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
import json,urllib.request,collections
a=json.load(open('assets.json'))['results']
seen={}
for x in a:
    s=x['path'].split('/')[0]
    if s in seen: continue
    m=json.load(urllib.request.urlopen(f'https://api.dandiarchive.org/api/dandisets/001184/versions/0.240829.1458/assets/{x[\"asset_id\"]}/'))
    w=m.get('wasAttributedTo',[{}])[0]
    seen[s]=(w.get('sex',{}).get('name'), w.get('genotype'))
for k in sorted(seen,key=lambda s:int(s[4:])): print(k,seen[k])
"; curl -s "https://api.dandiarchive.org/api/dandisets/001184/versions/0.240829.1458/" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d.get('relatedResource')); print(d.get('keywords'))"
```

Result: the fetched text is not kept.

**Agent**

Sex is in the archive metadata and matches Table S2, so part of figs8 was testable. Now checking a few paper passages.

**Agent calls Grep**

```json
{
 "pattern": "place cell ratio|43\\.75|1\\.25%|differ(ed)? most|95th percentile|of all tracked|Recovery mouse|was not above chance|excluded",
 "path": "paper/10.1038-s41467-025-58688-4.txt",
 "output_mode": "content",
 "-i": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -oiE ".{250}(43\.75|1\.25 ?%|differ(ed)? most|not above chance|place cell ratio|reward zones? (were|was) (defined|widened)|sensitivity).{250}" 10.1038-s41467-025-58688-4.txt | head -20
```

```
individual animals in each stroke phase. “Healthy” represent data points from mice before microsphere injection serving as controls. G Left: Like F , but task performance plotted against the percentage of all imaged cells identified as place cells (place cell ratio). Right: Pearson’s correlation coefficients of task performance with metrics of neural activity such as the place cell ratio, the stability of neural spatial activity maps across trials (within-session stability) and the mean firing rate for the thr
 individual animals in each stroke phase. “Healthy” represent data points from mice before microsphere injection serving as controls. G Left: Like F , but task performance plotted against the percentage of all imaged cells identified as place cells (place cell ratio). Right: Pearson’s correlation coefficients of task performance with metrics of neural activity such as the place cell ratio, the stability of neural spatial activity maps across trials (within-session stability) and the mean firing rate for the thr
 individual animals in each stroke phase. “Healthy” represent data points from mice before microsphere injection serving as controls. G Left: Like F , but task performance plotted against the percentage of all imaged cells identified as place cells (place cell ratio). Right: Pearson’s correlation coefficients of task performance with metrics of neural activity such as the place cell ratio, the stability of neural spatial activity maps across trials (within-session stability) and the mean firing rate for the thr
R corridor, particularly early (within 7 days) after stroke (r = -0.53, p = 0.01; Pearson correlation, Fig. 1F ). Similarly, after induction of microstrokes animals with poor task performance displayed lower mean firing rates of CA1 neurons, a lower place cell ratio (percentage of all imaged cells that were classified as place cells, see methods), and a reduced stability of place cells to remain place cells across trials in individual sessions (“
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -oiE "Chance levels of decoder error metrics.{600}" 10.1038-s41467-025-58688-4.txt | head -2; grep -oiE ".{100}E The sensitivity of the within-session decoder.{400}" 10.1038-s41467-025-58688-4.txt | head -1; grep -oiE ".{200}(cumulative distribution|Fig. 5C|C Cumulative).{400}" 10.1038-s41467-025-58688-4.txt | head -3; grep -oiE ".{300}stable place cells.{0,40}(of all tracked|out of all imaged).{200}" 10.1038-s41467-025-58688-4.txt | head -2
```

```
with a decoder accuracy not significantly different from the chance level in the healthy condition. E The sensitivity of the within-session decoder to detect reward zones (percentage of frames within reward zones correctly predicted as being in a reward zone) in the three outcome groups (Sham, n = 11; Recovery, n = 4; No-Recovery, n = 4) across experimental phases. Dashed line indicates chance level (43.75%). F Accuracy of the cross-session decoder (decoder trained on the last healthy session and applied to all other sessions) in the three o
 after stroke (Fig. 5B ). However, we identified a different composition of functional cell classes, when comparing activity of neuronal pairs with high and low correlated activity. When plotting the cumulative distribution of correlated firing activity of place cell and non-coding cell pairs, we examined a clear difference for the 95 th percentile of neuronal pairs (with highest pairwise firing) between place cells and non-coding cells in the healthy condition (Fig. 5C ). Most cell pairs with high synchronous activity (the 95 th percentile at the dashed red line) were place cells, justifying a subsequent quantifica
, green: PC – PC pairs). B Mean correlation of pairwise activity between all imaged neurons in the three outcome groups (Sham, n = 11; Recovery, n = 5; No-Recovery, n = 4) across experimental phases. C Cumulative distribution function (CDF) of pairwise ΔF/F activity between place cell and non-coding cell pairs in the healthy condition. Red dashed line indicates the 95 th percentile, at which the difference between place cells and non-coding cells is largest. D Percentage of place cell pairs in the 95 th pool of cells with highly correlated activity shows a loss of place cells pairs in the No-Recovery grou
, green: PC – PC pairs). B Mean correlation of pairwise activity between all imaged neurons in the three outcome groups (Sham, n = 11; Recovery, n = 5; No-Recovery, n = 4) across experimental phases. C Cumulative di
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -oiE "Chance levels of decoder error.{500}" 10.1038-s41467-025-58688-4.txt | head -1; grep -oiE "Sensitivity measures.{300}" 10.1038-s41467-025-58688-4.txt|head -1; grep -oiE ".{200}place cell ratio.{0,20}[0-9.]+ ?%.{100}" 10.1038-s41467-025-58688-4.txt | head; grep -oiE ".{150}[0-9.]+ ?% of (all )?(imaged )?(neurons|cells) (were|was) (classified|identified).{100}" 10.1038-s41467-025-58688-4.txt | head
```

```
Sensitivity measures the fraction of time points t out of all time points where the animal was inside a RZ and the decoder correctly predicted to be in a RZ. Chance levels of decoder error metrics were empirically determined by randomly shuffling the position bins in the training dataset 500 times, using the shuffled t
```

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, heiser2025 as h
m=h.rz_bins_widened(); print('widened bins',m.sum(), m.mean())
c=(np.arange(80)+0.5)*5; print('unwidened bins (centre in zone)', h.in_rz(c).sum(), h.in_rz(c).mean())
# phase cut
print([ (d,h.phase_methods(d)) for d in [0,1,7,8,float('nan')]])
# align_day
print(h.align_day([-8,-7,-6,-5,-4,-3,0,2,5,8,11,14,17,20,23,26]))
# rz_category
print([ (x,h.rz_category(x,20)) for x in [5,55,75,100,190,400]])
print([ (x,h.rz_category_half(x)) for x in [55,65,75,85,100]])
# within-session stability synthetic: identical tuning across trials
rng=np.random.default_rng(0); n_tr=20
base=np.exp(-0.5*((np.arange(80)-40)/3)**2)
tm=np.stack([base+0.05*rng.standard_normal(80) for _ in range(n_tr)],axis=-1)[None]
tm=np.concatenate([tm, rng.standard_normal((1,80,n_tr))])
print('stability tuned vs noise', h.within_session_stability(tm.astype(np.float32)))
# transient mask
F=np.zeros((100,1)); F[10:30,0]=5; F[50:55,0]=5
print('transient frames', h.transient_mask(F,np.array([1.0]),3,30).sum(), 'expected 20')
" 2>&1 | tail -20
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, heiser2025 as h
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.local/bin 2>/dev/null; which uv pip pip3 python3; python3 --version; (uv --version || true)
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
uv 0.13.14 (x86_64-unknown-linux-gnu)
```

**Agent**

Installing numpy/scipy/pandas into a temporary venv to test the helpers on synthetic inputs.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q -p v/bin/python numpy scipy pandas h5py remfile requests 2>&1 | tail -2; echo done
```

```
done
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, heiser2025 as h
m=h.rz_bins_widened(); print('widened bins',m.sum(), m.mean())
c=(np.arange(80)+0.5)*5; print('unwidened bins (centre in zone)', h.in_rz(c).sum(), h.in_rz(c).mean())
print([ (d,h.phase_methods(d)) for d in [0,1,7,8,float('nan')]])
print(h.align_day([-8,-7,-6,-5,-4,-3,0,2,5,8,11,14,17,20,23,26]))
print([ (x,h.rz_category(x,20)) for x in [5,55,75,100,190,400]])
print([ (x,h.rz_category_half(x)) for x in [55,65,75,85,100]])
rng=np.random.default_rng(0); n_tr=20
base=np.exp(-0.5*((np.arange(80)-40)/3)**2)
tm=np.stack([base+0.05*rng.standard_normal(80) for _ in range(n_tr)],axis=-1)[None]
tm=np.concatenate([tm, rng.standard_normal((1,80,n_tr))])
print('stability tuned vs noise', h.within_session_stability(tm.astype(np.float32)))
F=np.zeros((100,1)); F[10:30,0]=5; F[50:55,0]=5
print('transient frames', h.transient_mask(F,np.array([1.0]),3,30).sum(), 'expected 20')
x=rng.normal(0,2,(20000,1)); print('noise sigma (true 2):', h.noise_sigma(x))
# detect_fields: one gaussian field
S=np.r_[np.zeros(30),np.exp(-0.5*((np.arange(20)-10)/3)**2)*2,np.zeros(30)][None]+0.01
p,f=h.detect_fields(S, np.ones((1,80))*10, np.ones(80)*40, 6.0); print('field pass',p,f)
"
```

```
widened bins 42 0.525
unwidened bins (centre in zone) 32 0.4
[(0, 'healthy'), (1, 'early'), (7, 'early'), (8, 'late'), (nan, 'late')]
[-99 -99  -4  -3  -2  -1   0   3   6   9  12  15  18  21  24  27]
[(5, 'close'), (55, 'close'), (75, 'far'), (100, 'close'), (190, 'far'), (400, 'far')]
[(55, 'close'), (65, 'close'), (75, 'far'), (85, 'far'), (100, 'far')]
stability tuned vs noise [ 3.8642921  -0.22508018]
transient frames 20 expected 20
noise sigma (true 2): [2.04289538]
field pass [ True] [[ 0 36 45]]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" heiser-2025.yaml; grep "^- id:" heiser-2025.yaml | tr '\n' ' '
```

```
45
- id: figs1-spheres-under-window - id: figs1e-lesion-sphere-correlation - id: figs1f-region-distribution - id: fig1e-expert-licking - id: fig1f-spheres-performance - id: fig1g-performance-neural-correlations - id: figs1h-no-region-effect - id: figs1g-visual-areas - id: figs2-transient-motor-deficit - id: figs2-no-licking-speed-change - id: figs2c-open-field - id: fig1j-fewer-stable-place-cells - id: fig1l-more-noncoding-cells - id: fig1k-unstable-unchanged - id: fig2b-healthy-transitions - id: fig2c-early-turnover - id: fig2c-late-reconsolidation - id: fig2d-sham-class-maintenance - id: fig2d-stroke-class-loss - id: figs3-late-partial-recovery - id: fig3a-outcome-groups - id: fig3a-performance-time-course - id: figs1d-lesion-size-outcome - id: figs1c-sphere-counts - id: fig3b-stable-place-cells-outcome - id: fig3d-decoder-healthy-above-chance - id: fig3de-decoder-early-loss - id: fig3de-decoder-recovery-late - id: fig3f-cross-session-decoder - id: fig4a-periodicity - id: figs4c-periodicity-not-licking - id: fig4b-yintercept-consolidation - id: fig4c-precision-loss - id: fig4g-similarity-loss - id: fig4g-sham-drift - id: fig5b-mean-correlation-unchanged - id: fig5c-synchronous-pairs-place-cells - id: fig5d-synchronous-place-cell-pairs - id: figs5b-noncoding-synchronous-pairs - id: fig5e-spatial-synchrony-decline - id: fig5g-sham-reward-zones - id: fig5g-recovery-close-fields - id: figs6-reward-distance-stability - id: figs5a-distance-synchrony - id: figs8-no-sex-difference
```

**Agent**

**Verifier report, round 1: Heiser et al. 2025 on DANDI:001184 (0.240829.1458)**

The claims file has 45 claims. The notebook tests 16, one of them only in part (fig1g, firing-rate part blocked), and marks 29 as blocked.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-expert-licking | reproduced | Cell 25: the mean over 20 mice is 88.8% of licks in zones, and 20 of 20 mice are above 60%. Anticipatory lickers average 84.3%. |
| fig1g-performance-neural-correlations | partially_reproduced | Cell 33, early phase: place cell ratio r = 0.75 [0.47, 0.90]; within-session stability r = 0.86 (all cells) and 0.51 [0.09, 0.78] (place cells). Two of three metrics hold. Firing rate was not computed. |
| figs2-no-licking-speed-change | reproduced | Cell 27: no between-group comparison reaches p < 0.05 under Tukey (either reading) or Bonferroni, for speed or licks. The closest is healthy speed, Tukey p = 0.052. |
| fig3a-outcome-groups | partially_reproduced | Cell 21: both readings give 4 No Recovery and 5 Recovery, matching Table S2. Mouse 108 (early 0.775, late 0.697) falls outside the rule's classes; the paper's own animal_groups.csv gives the same late value of 0.697. One mouse differs. |
| fig3a-performance-time-course | reproduced | Cell 23: interaction F(22, 181) = 5.87, p = 2e-12. On day 3, No Recovery vs Sham p = 0.0001 and Recovery vs Sham p = 0.0006. |
| fig3d-decoder-healthy-above-chance | partially_reproduced | Cell 37: sensitivity is above chance in all three groups. Accuracy is above chance in Sham and No Recovery, but not in Recovery (Bonferroni p = 0.089; 0.090 without mouse 89). The per-mouse test excludes no mouse, while the paper excluded one. |
| fig3de-decoder-early-loss | partially_reproduced | Cell 39: all three required comparisons hold under the within-phase Tukey reading (p = 0.004, 0.004, 0.004) but not under the all-cells reading (accuracy p = 0.062, 0.067). Only 1 of 6 values is within tolerance (Recovery accuracy 12.40); sensitivities are 3 to 6 points high (problem 2). |
| fig3de-decoder-recovery-late | partially_reproduced | Cell 39: late accuracy 22.19 is within tolerance; late sensitivity 88.10 is outside 83.5 ± 1.9. Late vs early holds for accuracy only, and only under paired Bonferroni (p = 0.018; Tukey all-cells 0.64). Sensitivity p = 0.075. |
| fig5b-mean-correlation-unchanged | reproduced | Cell 42: no early or late between-group comparison reaches p < 0.05 under either Tukey reading. |
| fig5c-synchronous-pairs-place-cells | partially_reproduced | Cell 44: part 2 holds under reading (b) (21.3% of place cell pairs above the percentile vs 4.36% of noncoding pairs) and fails under (a) (3.5% share). Part 1 fails: the largest CDF gap is at the 87.6th percentile, not near the 95th. |
| fig5d-synchronous-place-cell-pairs | partially_reproduced (weak) | Cell 46: with the Methods place cells, no comparison holds under any cut or measure. Only the code-parameter place cells give Sham vs No Recovery early p = 0.038 (within-phase Tukey), with values 17.34 and 8.81 in tolerance. Recovery early vs late fails everywhere. This is one pass among about 18 tries. |
| figs5b-noncoding-synchronous-pairs | partially_reproduced | Cell 48: all four values are within tolerance (4.35, 4.95, 4.22, 4.86). Early Sham vs No Recovery p = 0.040 (within-phase Tukey); late p = 0.054. Without mouse 63, neither holds. |
| fig5e-spatial-synchrony-decline | partially_reproduced | Cell 50: No Recovery early is below Sham early (p = 0.0003). No Recovery early vs its own healthy value fails (paired p = 0.071; Tukey 0.27). |
| fig5g-sham-reward-zones | reproduced | Cell 52, reading (c): far 22.85 and in 48.59 are both within tolerance, and in > far at p < 1e-4. Under reading (a), far = 15.9 is outside tolerance. |
| fig5g-recovery-close-fields | partially_reproduced | Cell 54, reading (a): close > in (p = 0.019), close > far (p = 0.005) and Recovery > Sham for close fields (p = 0.0045) all hold, and close is not the largest bin in Sham or No Recovery. Far = 20.41 is outside 16.1 ± 2.9. Under reading (c), which is the one that reproduces fig5g-sham, nothing holds. |
| figs5a-distance-synchrony | reproduced | Cell 56: pooled r = -0.032, within -0.04 ± 0.1 (reading b; reading a needs tracked cells). |
| figs1-spheres-under-window, figs1e, figs1f, fig1f, figs1h, figs1g, figs1d, figs1c | blocked (data_missing) | The archive's API lists 309 assets, all session NWB files with ophys and behaviour. There is no histology and no red channel; TwoPhotonSeries is empty (cell 16). |
| figs2-transient-motor-deficit, figs2c-open-field | blocked (data_missing) | No sensorimotor or open-field data in any asset. |
| fig1j, fig1l, fig1k, fig2b, fig2c-early, fig2c-late, fig2d-sham, fig2d-stroke, figs3, fig3b, fig3f, fig4a, figs4c, fig4b, fig4c, fig4g-similarity, fig4g-drift, figs6 | blocked (data_missing) | No cross-session cell matches: none in the one file walked (cell 16), none in the asset metadata. ROI masks and reference images are present, so new matching could be built, but that would replace the paper's hand-confirmed tracking with a different method. |
| figs8-no-sex-difference | blocked in the notebook; partly testable | Sex is in the DANDI asset metadata and matches Table S2 (males 33, 69, 91, 93, 116). The VR performance part (mixed model of sex and time on si_perf) could have been run. Sphere counts, stable place cells, PVC slope and similarity are blocked. |

### B. Problems

1. [affects a conclusion] Cells 3, 4 and 13: two sessions failed on network errors and were dropped without a retry (mouse 83 on 2021-07-24, mouse 90 on 2021-07-30). Cell 13 then reports them as Table S2 counts "not in the dataset" (661, 573), which reads as a data problem when the files exist in the archive. Mouse 83's lost session is early-phase: its day-3 value is NaN, its early mean is 0.865 against the code's 1.135, and Sham has n = 10 on day 3. Several Recovery comparisons are marginal (p = 0.056, 0.075), so the missing Recovery session may matter.
2. [affects a conclusion] `rz_bins_widened` and `within_session_decoder` mark 42 bins as reward zone, so chance is 52.5% (empirical 53.0%, cell 35) against the paper's 43.75%, which corresponds to 35 bins. The notebook prints the mismatch but runs no zone definition that matches the paper's chance; without widening it would be 32 to 34 bins. This inflates every sensitivity value and is why fig3de values fall outside tolerance. The claims file itself is inconsistent here: its header gives both widened zones and a 43.75% chance, which cannot both hold for the Methods zones. I am reporting this, not correcting it.
3. [affects a conclusion] `posthoc`: reading (b) of the Tukey family uses paired t-tests with Bonferroni for phases within a group, not Tukey-Kramer as the claims header's reading (b) says. The docstring states this. fig3de-recovery-late accuracy holds only under this test.
4. [affects a conclusion, possibly] Cell 18 finds ROIs with dF/F in the hundreds of thousands (mouse 85 on days -8, -6 and 26; mouse 41 on day 17). They stay in place-cell detection (`noise_sigma` bins over min to max), the decoder and correlations, and no run without them is shown. Mouse 85's low healthy accuracy (11.1%) contributes to Recovery failing fig3d.
5. [does not affect a conclusion] `within_session_decoder` picks the top-100 cells by stability computed on all trials, including the held-out trial. This is mild leakage between training and test data.
6. [does not affect a conclusion] Cell 6 prints `False` for both session_description checks and never explains it. The likely cause is the two failed rows: `phase_methods(NaN)` returns "late", so those rows are also counted as late in that table. The analysis set `df` excludes them.
7. [does not affect a conclusion] `posthoc`, `loc_tests` and cell 23 run Tukey tests one-way and treat cells as independent. `loc_tests` also ignores that in, close and far sum to 100% per mouse. `rm_anova` drops mice missing a phase, and a random-intercept mixed model stands in for Prism's GG model. All of these are stated as assumptions, and the decisive p-values are far from 0.05.
8. [affects a conclusion] figs8 is blocked although its VR-performance part is testable: sex is in the archive, and the helper defines `MALE` but never uses it.
9. [affects a conclusion] fig1g's firing-rate part is blocked as data missing. CASCADE is a public tool and could be run on the files' dF/F at 30 Hz, so this caps the claim at partial without need.
10. [does not affect a conclusion] fig5d and fig5g: the passing results come from picking among several readings and variants, and no single fig5g reading supports both the Sham and the Recovery claim.
11. [does not affect a conclusion] Rescaling the 18 short-position sessions (`rescale_position`) is an assumption, but cell 14 supports it: the zone entries match after scaling. The file's si_perf cannot be recomputed from the licks (cell 17), but it matches the code's per-mouse values (r = 0.989 and 0.999), so using it is sound.
12. Synthetic tests of `transient_mask`, `noise_sigma`, `detect_fields`, `within_session_stability`, `align_day` and `rz_category` gave the expected results.

### C. Not checked, and the output that would settle it

- The phase of mouse 90's lost session, and whether the decoder and Fig 5 Recovery results change with both lost sessions restored: a retry of the two assets.
- Which rows fail the cell 6 description checks: print the mismatching rows.
- Sensitivity values and fig3de comparisons with unwidened zones: print the chance level and the per-group values.
- The effect of the artefact ROIs: rerun mouse 85's and mouse 41's sessions without ROIs where |dF/F| > 50.
- Whether mouse 89's low healthy accuracy (5.0%) is tied to its five rescaled sessions: print accuracy split by rescaled vs not.
- Recovery early vs late under true Tukey-Kramer (RM error term): add that test.
- Absence of matching tables in all files, not one: list the `processing/` and `analysis/` groups of every file.
- Whether `reference_images` include a red channel showing microspheres (figs1-spheres): print their names and shapes.
- Whether the place-cell ratio (about 5 to 8% of imaged cells) fits the paper's Fig 1G: the text gives no value, so plot values would be needed.

## End of run

19 turns, 4 minutes, $2.03 at API prices, result: success.
