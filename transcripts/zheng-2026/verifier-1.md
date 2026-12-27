# zheng-2026 · verifier-1 · run 51954243554

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -50; wc -c $(find . -maxdepth 2 -type f \( -name '*.ipynb' -o -name '*.py' -o -name '*.y*ml' -o -name '*.json' -o -name '*.md' \))
```

```
Exit code 1
./zheng-2026.yaml
./paper/10.1038-s41467-026-75826-8.txt
./paper/10.1038-s41467-026-75826-8.supp-41467_2026_75826_MOESM1_ESM.pdf
./reproduce_zheng_2026.ipynb
./vpl_fus.py
      0 ./package.json
      0 ./.yarnrc.yml
  55680 ./zheng-2026.yaml
      0 ./package-lock.json
wc: ./.mcp.json: Permission denied
 526240 ./reproduce_zheng_2026.ipynb
  15327 ./vpl_fus.py
      0 ./pnpm-lock.yaml
 597247 total
```

**Agent calls Bash**

```bash
head -c 29000 zheng-2026.yaml
```

```
# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
# of the main figures were not available to the reader: anything shown only as a mark in a main
# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
# 6c and 6e to 6i) is named as unseen where it matters.
#
# Code: the paper links none and has no code availability statement. It says "custom-written
# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
# Figures 1 to 6, S4 and S6 and no code. The spreadsheets were not opened.
#
# What the reader knew of the dataset: its title and the description (README) shown on its
# archive page, and, from the registry's target list, its counts of files by type. No data,
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 zheng-2026.yaml
```

```
nse and the post window of Figure S4. The
    increases after tactile onset and offset are judged in fig2c-tactile-lfp-onset-offset.
- id: fig4-channels-increase-rate
  statement: In a representative run, ultrasound raises the firing rate at nearly all of the 32
    channels.
  source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure 4b
  quote: robust increases in spiking rates, as indicated by peri-stimulus time histogram (PSTH) plots,
    were detected at nearly all electrode channels (Fig. 4b ).
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: One run at a targeted pressure of 0.70 MPa, PSTHs over 30 trials, a channel counted when
    its rate during the 500 ms exceeds the 95% confidence limit (Figure 4 legend), with the unit and
    confidence-limit readings of fig5-responsive-unit-fractions. The run is not identified, and the
    text gives no count for "nearly all". Every run at 0.70 MPa is shown with its count of channels.
    Reproduced when one of them has an increase at 29 or more of 32 channels (90%, the registry's
    10% tolerance applied to all 32); partially reproduced at 17 to 28. This cut-off is an
    assumption.
  data: elsewhere
  where: Figshare doi:10.6084/m9.figshare.32329938.v1
- id: fig5-responsive-unit-fractions
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cat vpl_fus.py
```

```
"""Loading and measures for OPENNEURO:ds008610 (snapshot 1.0.0) and the paper's source data
(FIGSHARE:32329938, version 1). Zheng et al. (2026), doi:10.1038/s41467-026-75826-8.

Where the parameters come from.
- Notch at 60 and 120 Hz, band-pass 1 to 150 Hz, trials averaged within a run, one value per run,
  Hann window of 0.25 s, bands, baseline of 500 ms: the criteria of fig2e-tactile-lfp-larger and
  fig3-low-frequency-power-increase, which cite the paper's Methods (Analysis, paragraph 1).
- Trial window -1 to 3 s: the Methods say -1 to 1.5 s. The deposited traces hold 4000 samples and the
  deposited spectra 81 steps of 50 ms, which fit -1 to 3 s. The extra time only adds steps after
  1.5 s, which no claim uses, except as the "all steps" total of one normalisation.
- Two-pass Butterworth filters of order 4 (notch 1 Hz to each side): FieldTrip's default type, a
  standard choice for a detail the paper leaves open.
- 1 Hz frequency grid: reading (b) of the criterion; the deposited spectra have 80 rows (1 to 80 Hz).
- Assumption: the tactile valley and peak are searched in 0 to 50 ms, the peak after the valley. The
  Results put the tactile peak at about 24 ms, right after the valley, and Figure 2 shows that part
  in an expanded view. The FUS search covers the 500 ms of stimulation (Methods).
- Assumption: power is that of the run-averaged trace (`evoked_power`), as the Methods average the
  trials first and the deposited powers follow it. `spectra` gives the trial-averaged power instead.
- Everything named "reading" is one of the readings the criteria list.
"""
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_zheng_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) or '\n'.join(o.get('traceback',[]))
        print('--- out',o['output_type'],list(d)); print(t)
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1636  15991 121370 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Zheng et al. (2026) from OpenNeuro ds008610

Paper. Zheng N, Yang PF, Phipps MA, et al. (2026). Transcranial focused ultrasound modulates spiking,
LFP, and BOLD activity in the primate thalamus. *Nature Communications*.
[doi:10.1038/s41467-026-75826-8](https://doi.org/10.1038/s41467-026-75826-8). The claims file was written
from the version of record (PMC13500481) and its Supplementary Information.

Dataset. [OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds008610.v1.0.0 (openneuro:ds008610/1.0.0). The paper cites no version of it, and 1.0.0 is the only published
snapshot. It holds the 1-kHz local field potential (LFP) of two macaques, recorded with 32 channels in the
thalamic nucleus VPL during focused ultrasound (FUS) on the VPL, FUS on the insula, and tactile stimulation. It has no
spikes, no control without FUS, and no fMRI. The identifier of every NWB file and events table read is printed in the data check.

Second source. The paper's Data availability statement names a Figshare record of source data,
[doi:10.6084/m9.figshare.32329938.v1](https://doi.org/10.6084/m9.figshare.32329938.v1) (figshare:32329938/1, the only version). It
holds run-averaged LFP traces, band powers per run, and the firing rates of the responsive units, processed by the authors.
Claims the OpenNeuro dataset cannot test alone use it: "with inputs" takes only the 15 runs without FUS (or, for one claim, the spikes)
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 30000
```

```
al', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time'] 
 acquisition: ['lfp'] 
 units table present: False
files whose only data object is the 1-kHz LFP: 65 of 65
files in ses-ieeg01, which the README calls 'Spikes dataset': 24
event types in the whole dataset: ['FUS_pulse', 'Tactile'] (no control without ultrasound)


##### [10] markdown
Species, sessions, empty channels and the duration of tactile events.

##### [11] code
people = v.read_table(files, "participants.tsv")
print("species, participants.tsv:", dict(zip(people.participant_id, people.species)))
print("species, NWB files:      ", {k: sorted(set(g)) for k, g in info.groupby("sub").species_nwb})
print("days of recording under one session label:", info.assign(day=info.start.str[:10]).groupby(["sub", "ses"]).day.nunique().to_dict())
wide = info[info.channels == 96].file.iloc[0]
with v.open_nwb(files, wide) as f:
    x = f["acquisition/lfp/data"][:20000]
status = v.read_table(files, wide.replace("_ieeg.nwb", "_channels.tsv")).status
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; head -c 29500 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +29501 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +59001 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +88501 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/nb.txt | head -c 29000
```

```
.0000         yyyy
   A         5                 50    any order         21.2857       13.1714    151.0903  248.2258    0.0000  0.0014         nnyy
   A         5                500 after valley         22.1714      284.5143    148.9161  364.5226    0.0000  0.1152         nnyy
   A         5                500    any order         21.6286      196.1714    151.0903  248.2258    0.0000  0.4979         nnyy
   B         1                 50 after valley         22.2000       27.4000    152.4545  347.0909    0.0007  0.0007         nyyy
   B         1                 50    any order         22.2000       12.6000    152.4545  231.0909    0.0007  0.0073         nnyn
   B         1                500 after valley         23.6000      330.0000    152.4545  347.0909    0.0007  0.8799         nnyy
   B         1                500    any order         23.6000      256.0000    152.4545  231.0909    0.0007  0.5742         nnyn

Adopted reading (first row), tactile runs, valley and peak in ms:
   sub-01 2022-10-05T22:40:36 channel 30 valley 13.0 peak 18.0
   sub-01 2022-10-05T22:47:50 channel 30 valley 13.0 peak 18.0
   sub-01 2022-10-05T22:53:09 channel 30 valley 13.0 peak 18.0
   sub-02 2023-04-19T22:49:52 channel 8 valley 18.0 peak 23.0
   sub-02 2023-04-19T22:53:20 channel 8 valley 18.0 peak 24.0
   sub-01 2024-01-05T02:27:06 channel 31 valley 13.0 peak 19.0
   sub-01 2024-01-05T02:32:26 channel 11 valley 13.0 peak 17.0
   sub-01 {'tactile': [13.0, 18.0], 'FUS': [152.0, 426.1]}
   sub-02 {'tactile': [18.0, 23.5], 'FUS': [128.4, 289.1]}
Deposited run values: p = ['0.00032', '0.00032'] (valley, peak), 5 tactile and 41 FUS runs
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/5618b03b-6e46-496d-ac53-0ce9a0f64afb/tool-results/bqdyw89w0.txt

Preview (first 2KB):
 5 and 5

--- out stream []
  evoked set A, percent change (c)      {'delta': (2, 4), 'theta': (3, 3), 'alpha': (4, 5), 'beta': (5, 11), 'gamma': (11, 21)} bands with one: 5 and 5

--- out stream []
  evoked set A, share of all steps (b)  {'delta': (4, 6), 'theta': (6, 9), 'alpha': (3, 5), 'beta': (3, 5), 'gamma': (4, 10)} bands with one: 5 and 5
  trial  set B, percent change (c)      {'delta': (3, 5), 'theta': (2, 3), 'alpha': (1, 2), 'beta': (0, 0), 'gamma': (6, 14)} bands with one: 4 and 4

--- out stream []
  trial  set B, share of all steps (b)  {'delta': (2, 7), 'theta': (3, 5), 'alpha': (2, 4), 'beta': (0, 0), 'gamma': (8, 16)} bands with one: 4 and 4

--- out stream []
  trial  set A, percent change (c)      {'delta': (0, 3), 'theta': (2, 3), 'alpha': (2, 3), 'beta': (0, 0), 'gamma': (10, 20)} bands with one: 3 and 4
  trial  set A, share of all steps (b)  {'delta': (2, 7), 'theta': (5, 10), 'alpha': (2, 3), 'beta': (0, 0), 'gamma': (2, 2)} bands with one: 4 and 4

[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | tail -c +1900 | head -c 16000
```

```
al", "A")):
    for name, fn in list(READ.items())[1:]:
        d = {}
        for b in ("delta", "theta", "alpha", "beta", "gamma"):
            x = [v.window_mean(fn(pw[key]["insula"], b), *w) for w in v.WINDOWS.values()]
            d[b] = " ".join(f"{mw(q, x[0]):.4f} ({np.median(q) / np.median(x[0]):.2f})" for q in x[1:])
        print(f"  {key[0]:6s} set {key[1]}, {name:23s}", {b: d[b] for b in ("delta", "theta")})
        if key == ("evoked", "B"):
            print("        other bands:", {b: d[b] for b in ("alpha", "beta", "gamma")})
--- out stream []
Insula FUS runs, each window against the baseline window: p (ratio of medians). Paper: delta 2 and 3 and theta 2, p = 0.0286

--- out stream []
  evoked set B, share of all steps (b)  {'delta': '0.0286 (13.86) 0.0286 (4.77) 0.8857 (1.01)', 'theta': '0.0286 (11.30) 0.2000 (1.46) 1.0000 (0.82)'}
        other bands: {'alpha': '0.0571 (3.27) 0.6857 (1.76) 0.4857 (0.67)', 'beta': '0.6857 (1.04) 0.8857 (1.30) 0.8857 (1.06)', 'gamma': '1.0000 (1.19) 0.4857 (0.80) 0.8857 (1.13)'}
  evoked set B, share of step (a)       {'delta': '0.0286 (1.53) 0.0286 (1.54) 0.4857 (1.12)', 'theta': '0.3429 (1.29) 0.1143 (0.67) 0.8857 (1.15)'}
        other bands: {'alpha': '0.0286 (0.25) 0.3429 (0.58) 0.1143 (0.70)', 'beta': '0.0286 (0.10) 0.1143 (0.37) 1.0000 (0.87)', 'gamma': '0.0286 (0.13) 0.0286 (0.35) 0.8857 (0.90)'}
  evoked set A, share of all steps (b)  {'delta': '0.0286 (15.12) 0.0286 (5.24) 0.8857 (1.01)', 'theta': '0.0286 (11.60) 0.0571 (1.46) 1.0000 (0.82)'}
  evoked set A, share of step (a)       {'delta': '0.0286 (1.46) 0.0286 (1.55) 0.6857 (1.06)', 'theta': '0.4857 (1.31) 0.1143 (0.70) 1.0000 (1.19)'}
  evoked set D, share of all steps (b)  {'delta': '0.0286 (19.68) 0.0286 (4.97) 0.1143 (2.54)', 'theta': '0.0286 (11.52) 0.1143 (1.81) 0.8857 (1.41)'}
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | tail -c +17900
```

```
- out stream []
52 units on 32 channels; bins of 25 ms from -1.0 s; one spike = 1.60 spikes/s, so 25 trials
  mean + 1.96 SD                mean over 500 ms : 36 of 52 units, 31 of 32 channels
  mean + 1.96 SD                any bin          : 41 of 52 units, 32 of 32 channels
  mean + 1.96 SE                mean over 500 ms : 39 of 52 units, 32 of 32 channels
  mean + 1.96 SE                any bin          : 41 of 52 units, 32 of 32 channels
  Poisson 97.5% limit of a bin  mean over 500 ms : 36 of 52 units, 31 of 32 channels
  Poisson 97.5% limit of a bin  any bin          : 39 of 52 units, 31 of 32 channels
  median rate, baseline and during FUS: 0.0 3.2 spikes/s


##### [53] code
fig, ax = plt.subplots(1, 2, figsize=(12, 3.4), sharex=True)
for a, k in zip(ax, ("FUS", "tactile")):
    m, s = P20[k].mean(0), P20[k].std(0, ddof=1) / len(P20[k]) ** .5
    a.plot((v.BT + .01) * 1000, m, color=COLOR[k], lw=1.6)
    a.fill_between((v.BT + .01) * 1000, m - s, m + s, color=COLOR[k], alpha=.2, lw=0)
    a.axvspan(0, 500, color="0.93", zorder=0)
    a.set(title=f"{len(P20[k])} {k}-responsive units", xlabel="Time from onset (ms)", ylabel="Rate (spikes/s, mean and SEM)", xlim=(-500, 1000), ylim=(0, None))
    print(k, f"mean PSTH {m[25:].min():.2f} to {m[25:].max():.2f} spikes/s; first bin (0 to 20 ms) {m[50]:.1f}, first bin after offset {m[75]:.1f}")
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, vpl_fus as v, warnings; warnings.filterwarnings('ignore')
from scipy import stats
rng=np.random.default_rng(0)
# valley/peak
x=np.zeros(4000); T=v.T; x-=10*np.exp(-((T-.1)/.02)**2); x+=5*np.exp(-((T-.3)/.03)**2)
print('valley_peak',v.valley_peak(x))
# spectra
P=v.evoked_power(np.array([np.sin(2*np.pi*20*T)]));print('20Hz peak',P[0,:,30].argmax())
f=v.filter_lfp(np.c_[np.sin(2*np.pi*60*np.arange(20000)/1000),np.sin(2*np.pi*20*np.arange(20000)/1000)]);print('filter sd',f[5000:15000].std(0))
print('window steps baseline',v.STEPS[(v.STEPS>=-.5)&(v.STEPS<=0)][-2:],'late/early share .25')
# fig6j null: constant rates, unit totals as printed
tot=np.array([8,13,37,18,197,41,65,36,68,124,26,30]);
def run(lam,n,base_lo=-.25):
    ups=[];downs=[];rankdown=[];pool=[];ge2=0;ge2p=0
    for _ in range(n):
        p=rng.poisson(lam[:,None],(len(lam),125)).astype(float)
        bb=(v.BT>=base_lo-1e-9)&(v.BT<-1e-9); b=p[:,bb].mean(1)
        u,d,_n=v.bin_tests(p,b,0,.5); ups.append(len(u));downs.append(len(d))
        for t in u:
            j=np.argmin(abs(v.BT-t)); rankdown.append(stats.mannwhitneyu(p[:,j],b).statistic<len(lam)**2/2)
        q=sum(v.mw(p[:,k],p[:,bb].ravel())<.05 and p[:,k].mean()>b.mean() for k in range(50,75)); pool.append(q)
        ge2+=len(u)>1; ge2p+=q>1
    print(f'null: up {np.mean(ups):.2f} down {np.mean(downs):.2f} of 25; P(up>1)={ge2/n:.2f}; "up" bins with LOWER ranks {np.mean(rankdown):.2f}; pooled up {np.mean(pool):.2f} P(>1)={ge2p/n:.2f}')
run(tot/125,300); run(tot/125,300,-.5)
# tactile-like: 227 units, 50 trials, 20ms bins, lognormal rates median .6 mean 1.7
r=rng.lognormal(np.log(.6),1.4,227); lam=r*50*.02
run(lam,20)
E
python3 $TMPDIR/t.py
cat > $TMPDIR/q.py <<'E'
import requests,collections,os
u='https://openneuro.org/crn/graphql'
q='{dataset(id:"ds008610"){snapshots{tag created} latestSnapshot{readme description{Name DatasetDOI License ReferencesAndLinks}}} snapshot(datasetId:"ds008610",tag:"1.0.0"){files(recursive:true){filename size directory}}}'
d=requests.post(u,json={'query':q},timeout=120).json(); print(d.get('errors')); d=d['data']
print(d['dataset'])
f=[x for x in d['snapshot']['files'] if not x['directory']]
print(len(f),collections.Counter('_'.join(os.path.basename(x['filename']).split('_')[-1:]) for x in f))
print([x['filename'] for x in f if '/' not in x['filename'] or not x['filename'].startswith('sub')])
print(sum(x['size'] for x in f)/1e9)
E
python3 -I $TMPDIR/q.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, vpl_fus as v, warnings; warnings.filterwarnings('ignore')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/q.py", line 1, in <module>
    import requests,collections,os
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
which -a python3 uv pip; python3 -m venv $TMPDIR/ve && $TMPDIR/ve/bin/pip -q install numpy scipy pandas h5py fsspec aiohttp openpyxl requests 2>&1 | tail -3
$TMPDIR/ve/bin/python $TMPDIR/t.py; $TMPDIR/ve/bin/python -I $TMPDIR/q.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/ve/bin/python3 -m pip install --upgrade pip
valley_peak [[ 15. 100. 300.]]
20Hz peak 20
filter sd [3.30301355e-07 7.07106778e-01]
window steps baseline [-0.05  0.  ] late/early share .25
null: up 0.83 down 8.22 of 25; P(up>1)=0.21; "up" bins with LOWER ranks 1.00; pooled up 0.44 P(>1)=0.09
null: up 1.43 down 9.57 of 25; P(up>1)=0.39; "up" bins with LOWER ranks 1.00; pooled up 0.40 P(>1)=0.08
null: up 11.00 down 13.30 of 25; P(up>1)=1.00; "up" bins with LOWER ranks 1.00; pooled up 0.00 P(>1)=0.00
None
{'snapshots': [{'tag': '1.0.0', 'created': '2026-08-06T16:31:10.000Z'}], 'latestSnapshot': {'readme': '# Raw Macaque Electrophysiology Dataset\n\n## Overview\nThis dataset contains intracranial electrophysiology recordings from macaque VPL thalamus, acquired with a NeuroNexus V1x32-Edge (Vector Array) single-shank probe (32 sites, 100 µm pitch, 177 µm² iridium sites) on a Blackrock Cerebus system, during two conditions:\n\n- Focused ultrasound (FUS) neuromodulation, with sonication targeted at either:\n  - VPL thalamus (co-located with the recording array), or\n  - insular cortex (recording remains in VPL)\n- Tactile stimulation of the hand contralateral to the recording hemisphere (right-hemisphere VPL array → left-hand stimulation, unless a session notes otherwise)\n\nFUS target (VPL vs insular cortex) and tactile stimulation side are recorded in each run’s `events.tsv` `stim_site` column—treat that as the authoritative per-trial record.\n\nThe data support the following publication:\nZheng, N., Yang, P.F., Phipps, M.A. et al. Transcranial focused ultrasound modulates spiking, LFP, and BOLD activity in the primate thalamus. *Nat Commun* (2026). https://doi.org/10.1038/s4
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, vpl_fus as v
from scipy import stats
rng=np.random.default_rng(1)
b=(v.BT>=-.25-1e-9)&(v.BT<-1e-9)
for gain in (1,1.5,2,3,5):
    lo=n=0
    for _ in range(10):
        r=rng.lognormal(np.log(.6),1.4,227); lam=np.repeat(r[:,None],125,1); lam[:,50:55]*=gain
        p=rng.poisson(lam).astype(float); base=p[:,b].mean(1); up,_,_=v.bin_tests(p,base,0,.1)
        for t in up:
            n+=1; lo+=stats.mannwhitneyu(p[:,np.argmin(abs(v.BT-t))],base).statistic<227**2/2
    print('onset gain',gain,'bins called raised',n,'of 50; of these lower in rank',lo)
E
$TMPDIR/ve/bin/python $TMPDIR/t2.py
```

```
onset gain 1 bins called raised 25 of 50; of these lower in rank 25
onset gain 1.5 bins called raised 1 of 50; of these lower in rank 1
onset gain 2 bins called raised 24 of 50; of these lower in rank 0
onset gain 3 bins called raised 50 of 50; of these lower in rank 0
onset gain 5 bins called raised 50 of 50; of these lower in rank 0
```

**Agent**

**Report: verifier, round 1, Zheng et al. 2026 on OPENNEURO:ds008610 1.0.0**

I read the notebook outputs, `vpl_fus.py`, the claims file and the paper. I queried the archive's file list and README, and ran the helpers on synthetic input. I did not download data, open the Figshare workbooks or re-run the notebook.

## A. Outcomes

"Set A" is all 31 distinct FUS runs. "Set B" is the 22 runs matched to deposited traces. "Set D" is the deposited traces.

| Claim | My outcome | Reason |
|---|---|---|
| source-data-trace-link | partially_reproduced | 22 of 41 FUS, 5 of 5 tactile and 3 of 4 insula rows match (r ≥ 0.925, next-best run ≤ 0.754), all to the right condition. 19 FUS rows do not match (cell 14). |
| fig2c-tactile-lfp-onset-offset | reproduced | Onset and offset maxima exceed the 250–500 ms mean in sets A, B and D, for power and for the trace (cell 27). In set A, 5 of 7 single runs show both. |
| fig2d-fus-lfp-deflection | reproduced | Both rules hold in A, B and D. Set B: valley −20.9 µV, peak +8.9 µV, amplitude p = 5e-6 (cell 29). The no-FUS side is deposited traces only. |
| fig2e-tactile-lfp-larger | not_reproduced, depends on reading | The adopted row gives 13.10 against 9.81, p = 0.09, with the tactile mean out of tolerance. All set B rows give p ≥ 0.165. Set A with the criterion's own 0–500 ms window and one channel does meet the criterion (p = 0.036 and 0.011, both means in tolerance; cell 22). |
| fig2f-tactile-lfp-faster | partially_reproduced | Time to valley is shorter for tactile in every reading. Time to peak is shorter only with the author's 0–50 ms tactile window. With 0–500 ms, p = 0.12–0.88 (cell 24). The adopted row has one mean out of tolerance (14.4 against 17 ± 2 ms). |
| fig3-low-frequency-power-increase | reproduced | Set B, percent change: 10, 9, 9 and 7 significant steps, spectral peak at 5 Hz. Shares of all steps also give at least one step in each of the four signals. Set A peaks at 25 Hz because of one artefact run, and at 5 Hz without it (cell 31). |
| fig3i-beta-gamma-limited | not_reproduced | Set B, percent change: beta is higher at 0, 50, 450 and 500 ms, and gamma at 0 ms (cell 34). Shares of all steps (b) and set D would give partial, because gamma is then never higher. |
| fig3-early-phase-stronger | reproduced | Early exceeds late for delta, theta and alpha in every set and measure (cell 36). |
| figs4-window-comparison | partially_reproduced | Set B, share of all steps: 4 of 5 marked comparisons hold. Alpha early fails (p = 0.12), and 4 of the other 15 are significant (cell 38). |
| fig3-tactile-fus-temporal-patterns | reproduced | All five bands differ under evoked power in A, B and D. Trial power gives 3–4 bands and never beta (cell 40). The criterion is lenient (B8). |
| fig6b-insula-fus-lfp-power | reproduced | Evoked power, share of all steps: all three comparisons p = 0.0286 with power above baseline, in A, B and D (cell 42). Theta fails under share of step, and trial power gives at most one of the three. |
| fig6c-time-to-valley-differs | not_reproduced | p = 0.11 (B) and 0.20 (A). The thalamus is later, but on the insula recording day the two are equal, about 96–99 ms (cell 44). |
| fig6-remote-similar-to-direct | reproduced, weakly | Set B: amplitude p = 0.17, time to peak p = 0.076. Set A gives p = 0.031 for time to peak, which would be partial (cell 46). There are only 4 insula runs. |
| discussion-response-latency | partially_reproduced | LFP median is 137 ms (A) and 149 ms (B). The spike median is the first bin, 0 ms (cell 63). |
| fig4-channels-increase-rate | reproduced | 31 or 32 of 32 channels under every bound (cell 52). One deposited run only, and its pressure is not shown. |
| fig5ab-sustained-vs-phasic-spiking | reproduced | All FUS fifths are raised (p ≤ 4e-27). Tactile bins are raised at onset and offset, and 12 of 20 bins between are not (cell 55). See B1. |
| fig5d-baseline-rate-lower | reproduced, at the edge | p = 1e-8. The median difference of −0.480 sits exactly on the interval limit, against −0.3733 printed (cell 57). |
| fig5e-maximum-rate-higher | partially_reproduced | p = 3e-6, but the median difference is 2.0, outside 12.64–30. Without the 5-trial units, p = 0.86 (cell 59). |
| figs6-no-lasting-effect | reproduced | Mann-Whitney p = 0.77 (FUS) and 0.28 (tactile). The paired variant for tactile gives p = 5.8e-10, lower afterwards (cell 61). |
| fig6j-insula-fus-spiking | partially_reproduced | The printed "3 of 25 bins raised" is not valid evidence (B1). The mean rate is higher in 11 of 12 units, paired p = 0.0034, but unpaired p = 0.125 (cell 65). |
| fig1d-vpl-stronger-faster-than-insula | partially_reproduced | Both peak amplitudes are within tolerance, and the order holds on the mean course (8 against 10 s). Neither time to peak is within tolerance, and the double-gamma fit reverses the order (11.24 against 10.14 s; cell 67). |
| fig5-responsive-unit-fractions | blocked: data_missing | No spikes, and no non-responsive units. |
| figs5-no-pulse-locking | blocked: data_missing | The finest spike data are 2-ms bins, and the pulse cycle is 1 ms. |
| fig1-tactile-bold-vpl-insula, fig1c-arfi-targeting, fig1d-vpl-fus-bold-increase, fig1e-insula-fus-bold-increase, figs1-off-target-activation | blocked: data_missing | No MR images. Only mean BOLD courses are deposited. |
| correspondence-spike-lfp-bold | blocked: data_missing | It depends on the blocked fMRI claims. |
| simulated-pressure-transmission, figs7-limited-heating | blocked: data_missing | No CT, MR or simulation files. |

**Archive check of the blocked claims.**
- 1.0.0 is the only snapshot, with 353 files.
- They are 65 `ieeg.nwb` files with their sidecars and tables, plus top-level metadata. There is no `anat`, `func`, CT or spike file.
- The README announces 30 kHz spikes and "Spikes dataset" sessions. The notebook finds only `acquisition/lfp/data` in all 65 NWB files (cells 3 and 9), so the README and the contents disagree.
- For fig1d-vpl-fus-bold-increase and fig1e-insula-fus-bold-increase, only the direction can be seen. All four regional means rise, by 0.19 to 0.35% (cell 67). The paired tests cannot be run.

## B. Problems

1. **[affects a conclusion] `bin_tests` gives the wrong direction (cells 55 and 65).**
   - It takes significance from a rank test but direction from the mean, and it compares a single 20-ms bin with a 250- or 500-ms average.
   - I simulated constant rates using the 12 insula unit totals. On average it called 0.8 bins "raised" and 8.2 "lower" (1.4 and 9.6 with the 500-ms baseline). Every "raised" bin was lower in rank.
   - The notebook's 3 raised and 6 lower therefore look like the null. More than one "raised" bin occurs in 21–39% of null runs, not 5%.
   - The pooled variant (3 bins) treats bins as independent observations, and exceeded one bin in 8–9% of null runs.
   - In fig5ab the "raised" tactile bins at 100–500 ms are probably the same artefact, which does not hurt the claim. The onset bins are probably genuine: simulated threefold gains were labelled correctly.

2. **[affects a conclusion] The tactile search window is 0–50 ms (cells 16–24, `strongest`, `valley_peak`).**
   - The criterion says 0–500 ms. The narrower window is stated as an assumption and is supported by the deposited latencies (within 1 ms).
   - It forces tactile time to peak below 50 ms, so that half of fig2f is close to built in.
   - For fig2e it turns a pass (p = 0.036) into a failure (p = 0.09) in set A. The deposited amplitudes do not support it: r = −0.33, median ratio 0.48, against 0.68 with 0–500 ms.
   - The conclusion should give both windows equal prominence.

3. **[affects a conclusion] The run-set rule is applied inconsistently.** Cell 0 says set B is adopted where A and B differ. Cells 22 and 24 label a set A row "Adopted". The choice of B decides fig3-low-frequency-power-increase and fig6-remote-similar-to-direct. It also makes fig2e a clear failure.

4. **[affects a conclusion] The normalisation is never declared for each claim.** Evoked power is justified in cell 17, but the choice among percent change, share of all steps and share of step is not stated. fig3i moves between not and partially reproduced on it. Percent change is defensible for Figure 3, since it follows the deposited delta, theta and alpha values (r 0.92–0.97).

5. **[affects a conclusion] Evoked rather than trial power (cell 17).** This is well supported for the low bands but not for beta (0.61) or gamma (0.29). fig6b holds only with evoked power, and fig3-tactile-fus-temporal-patterns drops to 3–4 bands with trial power. The conclusions should say so.

6. **[does not affect a conclusion, as far as I can tell] Window edges overlap (`window_mean`, `WINDOWS`).** Both ends are included, so the 0-ms step counts as baseline and early, and the 250-ms step as early and late. The 0-ms spectral window covers −125 to +125 ms, so response enters the baseline. This works against finding an effect in fig6b. Its effect on alpha early in figs4 (p = 0.12) is untested.

7. **[does not affect a conclusion] 34 of 102 FUS units come from 5-trial runs, where the paper states 20–50.** One spike there equals 100 spikes/s in a 2-ms bin. These units average 52 spikes/s against 0.7–4.2 for the rest, and they carry the fig5e effect. The notebook reports this well, and it should go into the conclusion. The shared timing across units (69 of 102 in one bin) also deserves mention as a possible artefact.

8. **[does not affect a conclusion] Uncorrected tests.** "At least one of 11 steps" per band is easy to meet by chance in fig3-low-frequency-power-increase and fig3-tactile-fus-temporal-patterns. This follows the claims file, but no chance level is given.

9. **[does not affect a conclusion] Confounds.** Set A tactile has 5 runs from sub-01 and 2 from sub-02, and sub-02 alone shows no amplitude difference (p = 0.82). The fig6c difference is confounded with recording day. Both are shown in the notebook.

10. **[does not affect a conclusion] fig2d and the Figure 3 comparisons mix channel selections.** The no-FUS channels were chosen by the authors in an unknown way. "Strongest channel" agrees with the paper's channel in only 11 of 22 runs.

11. **[does not affect a conclusion] The order check in the link claim covers FUS only.** Deposited tactile rows list the sub-02 runs (April 2023) before the sub-01 runs (October 2022), so order holds only within subject. The criterion requires agreement in order, and it was written by the attempt's author.

12. **[does not affect a conclusion] Fig4.** The sheet implies 25 trials and 25-ms bins, against 30 trials and 20 ms in the paper. The pressure is not identified. The median baseline is 0, so one spike exceeds the bound for many units.

13. **Claims file.** I found no misreading that changes a test.
    - Its recomputed inconsistencies that I checked are right: U = 0 fits 5 against 41 runs, and the printed U values for 5d and 5e do not fit the superiority probabilities.
    - It omits that the Results call Figure 1b group-level while the legend says one subject.
    - It says the Figshare sheets were not opened, yet the link criterion and the `data:` fields rely on them, so those parts were added later.

**Checks that passed.** Duplicates were removed (65 files, 42 recordings). Onset alignment was tested against shifted onsets. On synthetic input, `valley_peak` recovered planted latencies exactly, `evoked_power` put a 20-Hz sine at 20 Hz, and `filter_lfp` removed 60 Hz and kept 20 Hz. I found no hard-coded results.

## C. What I could not check

- **True direction of the "raised" bins in fig5ab and fig6j.** Print the superiority probability or U per bin. For fig6j, add a paired test per bin and a label-shuffled null count.
- **Effect of the window edges on figs4 and fig6b.** Print both with half-open windows, and with a baseline that ends before the spectral window reaches onset.
- **Whether the double-gamma fit in fig1d is a poor local solution.** Print the fitted parameters, their bounds and several starting points, and plot the fit over the data. The VPL residual SD of 0.033 is large against a peak of 0.34.
- **Whether the 19 unmatched FUS rows are other recordings or other filtering or channels.** Print the best match per row against single-trial subsets and the unfiltered data.
- **Full identity of the duplicate files.** Only 2 s were compared. Print a hash of the whole LFP array.
- **Pressure per run, and so the 0.70 MPa run of Figure 4.** The notebook reports no pressure in the sidecars or events tables, so no added output could settle this.

## End of run

18 turns, 3 minutes, $1.64 at API prices, result: success.
