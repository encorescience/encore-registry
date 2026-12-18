# moscato-2019 · verifier-1 · run 50185695715

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; find . -maxdepth 3 -type f | head -50
```

```
total 300
drwxr-xr-x 6 runner runner    4096 Dec 17 23:55 .
drwxr-xr-x 8 runner runner    4096 Dec 17 23:55 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 23:43 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 23:43 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 17 23:55 .claude
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.development
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.local
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.production
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.test
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .env.test.local
drwx------ 2 runner runner    4096 Dec 17 23:55 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 23:43 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 23:43 .github
-rw-r--r-- 1 runner runner       0 Dec 17 23:55 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 23:43 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 23:43 .mcp.json
[... 54 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "moscato-2019.yaml"
}
```

```
1	# Claims for Moscato, Montagna, De Propris, Tritto, Mapelli & D'Angelo (2019), Frontiers in
2	# Cellular Neuroscience 13:84, "Long-Lasting Response Changes in Deep Cerebellar Nuclei in vivo
3	# Correlate With Low-Frequency Oscillations", doi:10.3389/fncel.2019.00084, on EBRAINS dataset
4	# yfq9-mcp (doi:10.25493/YFQ9-MCP).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
6	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
7	#
8	# Text read: the version of record as served by Europe PMC (PMC6414422, open access JATS XML
9	# flattened to text), in paper/10.3389-fncel.2019.00084.txt, with its Methods, Results, the
10	# legends of Figures 1 to 7 and the legend of Supplementary Figure S1 (the only supplementary
11	# item; its image was not supplied, and no result rests on it beyond the ChR2 expression check).
12	# No PDF was supplied. The equation of the Lorentzian function (Methods, Data Analysis and
13	# Statistics, paragraph 3) is lost in the extracted text; only its parameter names remain (y0, A,
14	# w, fc). The paper links no code: its analysis used custom MATLAB and Excel routines, SpikeTrain
15	# (Neurasmus) for spike sorting, MATLAB xcorr for autocorrelation and OriginPro8 for fits. Its data
16	# are stated as "available on request to the corresponding author".
17	#
18	# Data the paper used, as it reports them: single units recorded extracellularly from the
19	# fastigial nucleus of urethane-anesthetized C57BL/6 mice of either sex (40.2 +/- 1.8 days old,
20	# n = 51 units), with a 4 x 4 quartz-coated Pt/W electrode array (Eckhorn matrix, 100 um spacing,
[... 781 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat dcn.py
```

```
"""Loading and measures for EBRAINS dataset YFQ9-MCP (v1), fastigial single units with air puffs.

Moscato, Montagna, De Propris, Tritto, Mapelli & D'Angelo (2019), Frontiers in Cellular
Neuroscience 13:84, doi:10.3389/fncel.2019.00084.

The dataset holds four mice. Each has one TDT tank block of about 605 s (300 air puffs at 0.5 Hz)
and one SpikeTrain file (`.spd`, a MATLAB classdef object) that holds the first third of the
block for channel 14: its raw trace, the `Rate` stimulus events and the spike times SpikeTrain
sorted (event channel `m`), with the threshold used. Files are read through the EBRAINS data
proxy into memory; nothing is written to disk (the `.spd` file is opened from an in-memory file,
`os.memfd_create`, because the MATLAB object reader needs a path).

What is read from the tank: channel 14 of the raw store `SPK1` (24414.0625 Hz, float32 volts),
the stimulus store `Stm1` (381.47 Hz, 0 or 5) and the epoc stores. `Stm1` carries one pulse of 24
to 29 ms per trial, preceded by a 2.6 ms pulse in most trials; the long pulse is taken as the puff
(its onset is 0.5025 s after the `Rate` event of the same trial, and units respond 10 to 40 ms
after it). No store carries the laser.

Where the parameters come from:

[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_moscato_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n======== CELL {i} [{c['cell_type']}] ========")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- out:\n'+''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--- out:\n'+''.join(d['text/plain']))
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('ERROR', o['ename'], o['evalue'])
EOF
```

```
<persisted-output>
Output too large (85.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f1a32d93-b2d2-4468-a2ec-c0eb1aaa8ec5/tool-results/bwiffo0bk.txt

Preview (first 2KB):
======== CELL 0 [markdown] ========
# Reproducing Moscato et al. (2019) from EBRAINS dataset YFQ9-MCP

**Paper.** Moscato L, Montagna I, De Propris L, Tritto S, Mapelli L, D'Angelo E (2019).
Long-Lasting Response Changes in Deep Cerebellar Nuclei in vivo Correlate With Low-Frequency
Oscillations. *Frontiers in Cellular Neuroscience* 13:84.
[doi:10.3389/fncel.2019.00084](https://doi.org/10.3389/fncel.2019.00084). The claims file
(`claims/moscato-2019.yaml`) was written from the version of record (Europe PMC, PMC6414422),
with its Methods, Results, figure legends and the legend of Supplementary Figure S1.

**Dataset.** EBRAINS "Optogenetic stimulation of the cerebellar cortex in in vivo anesthetized
mice", [doi:10.25493/YFQ9-MCP](https://doi.org/10.25493/YFQ9-MCP), version v1 (Knowledge Graph id
53f3023c-4299-41b9-898b-821ed8e65545), read anonymously through the EBRAINS data proxy. The paper
cites no version of the dataset (its data statement says the data are available on request), and
v1 is the only published version: the DataCite record lists no other, and the registry's target
list gives one. So v1 is pinned, the most recent published version and the only one.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/f1a32d93-b2d2-4468-a2ec-c0eb1aaa8ec5/tool-results/bwiffo0bk.txt"
}
```

```
1	
2	======== CELL 0 [markdown] ========
3	# Reproducing Moscato et al. (2019) from EBRAINS dataset YFQ9-MCP
4	
5	**Paper.** Moscato L, Montagna I, De Propris L, Tritto S, Mapelli L, D'Angelo E (2019).
6	Long-Lasting Response Changes in Deep Cerebellar Nuclei in vivo Correlate With Low-Frequency
7	Oscillations. *Frontiers in Cellular Neuroscience* 13:84.
8	[doi:10.3389/fncel.2019.00084](https://doi.org/10.3389/fncel.2019.00084). The claims file
9	(`claims/moscato-2019.yaml`) was written from the version of record (Europe PMC, PMC6414422),
10	with its Methods, Results, figure legends and the legend of Supplementary Figure S1.
11	
12	**Dataset.** EBRAINS "Optogenetic stimulation of the cerebellar cortex in in vivo anesthetized
13	mice", [doi:10.25493/YFQ9-MCP](https://doi.org/10.25493/YFQ9-MCP), version v1 (Knowledge Graph id
14	53f3023c-4299-41b9-898b-821ed8e65545), read anonymously through the EBRAINS data proxy. The paper
15	cites no version of the dataset (its data statement says the data are available on request), and
16	v1 is the only published version: the DataCite record lists no other, and the registry's target
17	list gives one. So v1 is pinned, the most recent published version and the only one.
18	
19	**What the dataset holds.** Four mice, each with one TDT tank block of about 605 s (300 air puffs
20	at 0.5 Hz, one unit on channel 14) and one SpikeTrain file holding the first third of that block
[... 622 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/f1a32d93-b2d2-4468-a2ec-c0eb1aaa8ec5/tool-results/bwiffo0bk.txt",
 "offset": 643,
 "limit": 500
}
```

```
643	print(pf_tab.to_string(index=False))
644	--- out:
645	pre  search ms latency read as pause-first units latencies ms  mean latency ms  mean duration ms  latency within 28.8 +/- 5.2  latency centre (+7.5) within  duration within 25.0 +/- 3.8
646	  a        100       first bin               [3]       [50.0]             50.0              15.0                        False                         False                         False
647	  a        100      lowest bin               [3]       [50.0]             50.0              15.0                        False                         False                         False
648	  a        200       first bin               [3]       [50.0]             50.0              15.0                        False                         False                         False
649	  a        200      lowest bin               [3]       [50.0]             50.0              15.0                        False                         False                         False
650	  b        100       first bin            [3, 4] [55.0, 10.0]             32.5              15.0                         True                         False                         False
651	  b        100      lowest bin            [3, 4] [55.0, 10.0]             32.5              15.0                         True                         False                         False
652	  b        200       first bin            [3, 4] [55.0, 10.0]             32.5              15.0                         True                         False                         False
653	  b        200      lowest bin            [3, 4] [55.0, 10.0]             32.5              15.0                         True                         False                         False
654	
655	
656	======== CELL 27 [markdown] ========
657	## Blocked claims that rest on the unit categories
658	
659	Under the claims' own rules these claims need more units than the dataset holds. Their values on
660	the units held are s
[... 474 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "optogenet|light|473|laser|figure 4F|\(F\)" paper/*.txt | head -60; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "light|optogenetic stimulation|Figure 4|Figure 3" paper/*.txt | cut -c1-600 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '67p;75p;111p;125p' paper/*.txt; grep -n -i "Figure 4" paper/*.txt | grep -i "legend\|(F)\|same units" | cut -c1-300; grep -n -o -i ".\{300\}(F).\{300\}" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '83p;79p' paper/*.txt | cut -c1-3000; sed -n '75,76p' paper/*.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the materials. Now checking the archive file list and testing the PSTH bin grid.

**Agent calls Bash**

```bash
cd  curl -s --max-time 60 "https://data-proxy.ebrains.eu/api/v1/public/datasets/53f3023c-4299-41b9-898b-821ed8e65545?limit=500" | python3 -c "
import json,sys
d=json.load(sys.stdin)
for o in d['objects']: print(o['bytes'], o['name'])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, dcn
for p,w in [(1.0,0.015),(2.0,0.015),(1.0,0.005),(2.0,0.005)]:
    e,_=dcn.psth(np.array([]),np.array([10.0]),-p,0.25,w)
    L=e[:-1]; pre=L[L<-1e-9]; post=L[L>=-1e-9]
    print(p,w,'last pre bin',round(pre[-1],4),'->',round(pre[-1]+w,4),'first post left',round(post[0],4))
# synthetic: pause 30-60 ms in every trial, basal 10 Hz Poisson
rng=np.random.default_rng(0)
ev=np.arange(100)*2.0+3
sp=np.sort(rng.uniform(0,205,2050))
sp=sp[~np.any([(sp>=e+0.030)&(sp<e+0.060) for e in ev],axis=0)]
for pre in 'ab':
    r=dcn.profile(sp,ev,pre); print(pre,r['category'],r.get('initial') and (round(r['initial']['latency']*1000,1),r['initial']['duration']*1000))
print(dcn.xcorr_coeff([1,2,3,2,1])[:3])
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, dcn
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  (python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy fsspec 2>&1 | tail -2); $TMPDIR/v/bin/python -c "import numpy; print(numpy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
2.5.5
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, dcn
for p,w in [(1.0,0.015),(2.0,0.015),(1.0,0.005),(2.0,0.005)]:
    e,_=dcn.psth(np.array([]),np.array([10.0]),-p,0.25,w)
    L=e[:-1]; pre=L[L<-1e-9]; post=L[L>=-1e-9]
    print(p,w,'last pre bin',round(pre[-1],4),'->',round(pre[-1]+w,4),'first post left',round(post[0],4))
rng=np.random.default_rng(0)
ev=np.arange(100)*2.0+3
sp=np.sort(rng.uniform(0,205,2050*3))
sp=sp[~np.any([(sp>=e+0.030)&(sp<e+0.060) for e in ev],axis=0)]
for pre in 'ab':
    r=dcn.profile(sp,ev,pre); print('true pause 30-60 ms:',pre,r['category'],round(r['initial']['latency']*1000,1),r['initial']['duration']*1000)
# oscillation: 12.5 Hz modulated rate
t=np.arange(0,205,1e-4); rate=10*(1+0.8*np.cos(2*np.pi*12.5*((t-3)%2.0)))
sp2=t[rng.uniform(size=t.size)<rate*1e-4]
for w in (0.005,0.015):
    for seg in ('post','whole'):
        f,m,_=dcn.oscillation(sp2,ev,w,seg,0.1); print('12.5 Hz true',w,seg,round(f,2),round(m,3))
"
```

```
1.0 0.015 last pre bin -0.01 -> 0.005 first post left 0.005
2.0 0.015 last pre bin -0.005 -> 0.01 first post left 0.01
1.0 0.005 last pre bin -0.005 -> -0.0 first post left 0.0
2.0 0.005 last pre bin -0.005 -> 0.0 first post left 0.0
true pause 30-60 ms: a pause-first 20.0 45.0
true pause 30-60 ms: b pause-first 25.0 30.0
12.5 Hz true 0.005 post 66.67 0.306
12.5 Hz true 0.005 whole 12.5 0.574
12.5 Hz true 0.015 post 13.33 0.697
12.5 Hz true 0.015 whole 13.33 0.702
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/pip -q install pypdf requests 2>&1 | grep -v notice; $TMPDIR/v/bin/python -c "
import io,requests
from pypdf import PdfReader
b=requests.get('https://data-proxy.ebrains.eu/api/v1/public/datasets/53f3023c-4299-41b9-898b-821ed8e65545/HBP_DataDescriptor_MEA-Optogenetics.pdf',timeout=60).content
print('\n'.join(p.extract_text() for p in PdfReader(io.BytesIO(b)).pages))
"
```

```
Data descriptor 
 
 
 
1. TITLE:  
 
 
Optogenetic stimulation of the cerebellar cortex in in vivo anesthetized mice 
 
 
2. SUMMARY: 
 
This project investigates the effect of optogenetic activation of the cerebellar cortex on deep cerebellar nuclei 
activity. It is known the Purkinje cells provide the sole output of the cerebellar cortex, inhibiting the deep 
cerebellar nuclei neurons. In this project, we recorded the responses of the fastigial nucleus to sensory tactile 
stimulation (air puffs on the whisker pad, upper lip, or lower lip). 
In this project, extracellular recordings of the spiking activity of single-units in the fastigial nucleus (FN) are 
performed using quartz-coated electrodes. The air puff stimulation is paired with optogenetic activation of the 
cerebellar molecular and Purkinje cell layers.  
 
[... 88 more lines not kept]
```

**Agent**

**A. Outcomes**

The claims file holds 22 claims. The notebook's own table marks 4 as tested and 18 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| spontaneous-rate | reproduced (4-unit subset) | Cell 22: mean 8.49 Hz with the 1 s window and 8.40 Hz with the 2 s window, both within 8.19 ± 0.99. All 4 units fire, range 3.6–13.1 Hz. The rate comes from the pre-stimulus parts of the puff trials, a deviation the criterion allows. |
| fig2a-response-categories | blocked, data_missing | Only 4 of 51 units. Cell 17 reports the counts the criterion asks for: 3 burst-first and 1 pause-first with the 1 s window, 2 and 2 with the 2 s window. Mouse 4's category flips with the window, and mice 3 and 4 do not respond above chance (cells 9, 19). |
| fig2b-burst-latencies | partially_reproduced | Cell 24: with the 2 s window the one single-peak unit (mouse 1, 15 ms, 10 ms) is within tolerance. The double-peak unit (mouse 2: 15/25 ms, 5/10 ms) fails every quantity under every reading. With the 1 s window, mouse 4's chance-level 95 ms "burst" pushes the single-peak mean to 55 ms. The 18/8 counts cannot be tested. |
| fig3a-blockers-abolish-burst | blocked, data_missing | Confirmed from the archive file list: each subject has one tank block plus one `.spd` file, with no drug recording. |
| pause-first-latency | not_reproduced | Cell 26: duration is 15 ms under every reading, against 25.0 ± 3.8. The latency is "within" only with the 2 s window, and only as the mean of 55 ms and 10 ms from two units whose responses are at chance level. Problems 1–3 make even this weak. |
| fig3b-opto-modifies-pause | blocked, metadata_insufficient | Nothing in the files marks the laser. Treating the second third of each block as the light epoch has no support (problem 1), the stability controls are absent, and 4 units cannot give 6 of 8. Under the notebook's own readings, at most 2 units pass 3 SD, those passes come from failed pause detection (problem 4), and the shuffle p is ≥ 0.165 (cell 32). No peak change passes 3 SD under any reading. |
| burst-pause-delayed-pause | blocked, data_missing | There is one burst-pause unit, so no t-test is possible. The mean is testable on that unit: 50 ms (1 s window) and 70 ms (2 s window), both outside 58.17 ± 5.52. Both values sit on a misaligned bin grid (problem 2). |
| fig2c-pause-burst-rebound | blocked, data_missing | At most 1 pause-burst unit (mouse 4, 2 s window only, a chance-level unit), so no regression is possible. |
| fig4c-two-oscillation-clusters | blocked, data_missing | 4 units cannot form the clusters. Part of the claim is testable: the lowest control frequency under any reading is 16.67 Hz (cell 34), and no side-peak magnitude exceeds the shuffle null (cell 35). So no low-frequency oscillation unit is present, and the 12.7 ± 1.0 Hz cluster mean is out of reach. |
| fig4de-oscillation-not-spontaneous | blocked, data_missing | No unit falls in a low-frequency cluster. |
| fig4ce-burst-first-pause-first-classes | blocked, data_missing | Same reason as fig4de. |
| blockers-no-oscillation-change | blocked, data_missing | No drug or stability-control recordings (archive checked). |
| fig4f-opto-changes-oscillation | blocked, metadata_insufficient | The criterion applies per optogenetics unit. The real blockers are the unknown light epoch and the missing low-frequency units, more than the notebook's "k-means on 4 units". The cell 35 counts measure noise (problem 5). |
| fig5a, fig5b, stability-controls, fig5c, linear-change-frequency, fig6a, fig6b, fig7 | blocked, data_missing | Cell 13: the shortest puff interval in every block is 2.00 s, so no TSS was given. Each subject has one ~605 s block of 300 puffs, too short for the minutes 5–35 that the stability-control windows need. Archive listing confirmed. |
| figs1-chr2-expression | blocked, data_missing | The archive holds no slice recordings: only 4 subject folders, each with one TDT tank block and one `.spd` file. |

**B. Problems**

1. [affects a conclusion] Light epoch (cells 29–31, 34–35) and the "control third" (cell 16). The notebook assumes light was on in the second third, citing SpikeTrain's "Epoc1of3" file name. That split is how SpikeTrain chunked the `.spd` file. The data descriptor says only that "the air puff stimulation is paired with optogenetic activation". The paper says the laser was gated by an RZ5D TTL. So it is equally consistent that every puff in each block was light-paired. In that case the "control" third behind fig2a, fig2b and pause-first-latency would itself be under light, which falls at 30–80 ms, right on the pauses. The `Cycl` epoc store (3 channels, about 6 records per trial) is loaded in `load_unit` and never printed. It is the one unchecked candidate for a laser or trial marker.
2. [affects a conclusion] `dcn.psth` / `dcn.response`: the 15 ms bins are not aligned to the puff. With the 1 s window the last "pre" bin is −10 to +5 ms and the first post bin starts at 5 ms; with the 2 s window it is −5 to +10 ms and 10 ms. I ran a synthetic pause at 30–60 ms through `profile`. It came out as latency 20 ms and duration 45 ms with the 1 s window, and 25 ms and 30 ms with the 2 s window. This biases pause latencies and durations, puts post-stimulus spikes into the baseline, and makes the two windows differ by bin grid alone (mouse 3 at 50 vs 55 ms, mouse 1's pause at 50 vs 70 ms). It affects pause-first-latency, burst-pause-delayed-pause and fig3b. The 5 ms bins are aligned.
3. [affects a conclusion] Units at chance level are included (cells 19–20, 24, 26). The same rule finds a "response" at stimulus-free times in 7 of 24 cases, and mice 3 and 4 are indistinguishable from chance. Yet these two units are the whole pause-first group, and mouse 4's 95 ms burst sets the fig2b mean with the 1 s window. The paper identified responding units with online PSTHs and says all units responded. The notebook states this problem but does not let it change any outcome.
4. [affects a conclusion] fig3b, `pause_in` and cell 31. When no pause passes threshold, duration is set to 0 and area to −100%. Every "beyond 3 SD" count comes from such a detection failure. For example, mouse 1 with the 1 s window in the second third shows depth −0.7% but area −100%. Treating fig3b as "tested" on 4 of 8 units is also inconsistent with blocking fig2a for holding a subset.
5. [does not affect a conclusion] `dcn.oscillation` takes the first local maximum, which is fragile. On synthetic spikes with a strong 12.5 Hz modulation, the 5 ms post-response reading returns 66.7 Hz (the 15 ms readings give 13.3 Hz). The 3 SD threshold of 4.7% is also smaller than one lag step (≥25% at these frequencies), so every nonzero change counts in cell 35.
6. [does not affect a conclusion] `profile`, second peak: a run separated from the first by a single sub-threshold 5 ms bin counts as a second peak (mouse 2). With the 200 ms search window every burst-first unit becomes double-peak, because the second peak is then searched out to 200 ms.
7. [does not affect a conclusion] Cell 4 calls `pNeu` a 20-channel store; cell 3 shows 32 channels.

**C. What I could not check**

- I could not see the spike data, so I could not recompute the PSTHs on a puff-aligned grid or confirm problem 2's effect on the real units. Adding per-unit PSTHs with bins starting at 0, and the pause latency and duration on that grid, would settle it.
- I could not tell whether any store marks the laser. Printing the `Cycl` epoc values per trial across the whole block, and the `Stm1` short-pulse timing relative to the puff in each third, would show whether a light epoch exists at all.
- I could not check whether units 3 and 4 respond. A per-unit response test against shifted-time or shuffled trials, used as the inclusion criterion, would decide it.
- I did not view the figure images; I read only the printed outputs.
- An autocorrelogram plot for each unit would show whether any real side peak exists below 16 Hz.

## End of run

16 turns, 3 minutes, $1.43 at API prices, result: success.
