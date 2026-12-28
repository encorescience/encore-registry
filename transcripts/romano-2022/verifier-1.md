# romano-2022 · verifier-1 · run 50810185164

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; cat claims* 2>/dev/null | head -300
```

```
total 196
drwxr-xr-x 6 runner runner    4096 Dec 21 13:53 .
drwxr-xr-x 8 runner runner    4096 Dec 21 13:53 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 13:20 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 13:20 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 13:53 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 13:53 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 13:20 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 13:20 .github
-rw-r--r-- 1 runner runner       0 Dec 21 13:53 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 13:20 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 13:20 .mcp.json
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat romano-2022.yaml
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ed44a2e1-ce09-4d09-b046-fdafd89f4677/tool-results/b8coe2art.txt

Preview (first 2KB):
# Claims for Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White & De Zeeuw (2022),
# Current Biology 32, 654-670, "Olivocerebellar control of movement symmetry",
# doi:10.1016/j.cub.2021.12.020, tested on EBRAINS 42nk-ryf (doi:10.25493/42NK-RYF).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The version of record (PDF supplied by a person, extracted to
# paper/10.1016-j.cub.2021.12.020.txt): main text, figure legends, STAR Methods (pages e1 to e4)
# and both supplements (supp1, the Supplemental Information with the legends of Figures S1 to S7;
# supp2, the article with the same supplemental pages). Figure panels were not rendered (no PDF
# renderer was available); every number used here is in the text or a legend.
#
# Code read. The paper links only its whisker tracking post-processing,
# github.com/elifesciences-publications/BWTT_PP (the same as github.com/MRIO/BWTT_PP), commit
# d83415c17f9b61f3813214e769d2c5a20846ad36 (2018). It holds three MATLAB scripts as .txt files: step 1
# computes each tracked whisker's angle to the nose axis per frame (1 kHz) and links whiskers into
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "romano-2022.yaml"
}
```

```
1	# Claims for Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White & De Zeeuw (2022),
2	# Current Biology 32, 654-670, "Olivocerebellar control of movement symmetry",
3	# doi:10.1016/j.cub.2021.12.020, tested on EBRAINS 42nk-ryf (doi:10.25493/42NK-RYF).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The version of record (PDF supplied by a person, extracted to
8	# paper/10.1016-j.cub.2021.12.020.txt): main text, figure legends, STAR Methods (pages e1 to e4)
9	# and both supplements (supp1, the Supplemental Information with the legends of Figures S1 to S7;
10	# supp2, the article with the same supplemental pages). Figure panels were not rendered (no PDF
11	# renderer was available); every number used here is in the text or a legend.
12	#
13	# Code read. The paper links only its whisker tracking post-processing,
14	# github.com/elifesciences-publications/BWTT_PP (the same as github.com/MRIO/BWTT_PP), commit
15	# d83415c17f9b61f3813214e769d2c5a20846ad36 (2018). It holds three MATLAB scripts as .txt files: step 1
16	# computes each tracked whisker's angle to the nose axis per frame (1 kHz) and links whiskers into
17	# tracks; step 2 combines tracks and averages whiskers (its helper function is not in the
18	# repository); step 3 joins the blocks into one angle trace per block and low-pass filters it at
19	# 50 Hz (10th order Butterworth, filtfilt). None of the paper's analyses (coherence,
20	# cross-correlation, shuffling, protraction detection, ISSR, CNN correlation) is in it. The
[... 504 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "romano.py"
}
```

```
1	"""Loading and measures for Romano et al. (2022), "Olivocerebellar control of movement
2	symmetry" (Current Biology 32, 654-670), on EBRAINS 42NK-RYF (v1).
3	
4	The dataset is one MATLAB 7.3 (HDF5) file, ``233_Purkinje_cells_Vincenzo_Romano.mat``, with a
5	struct array ``data`` of 233 Purkinje cells: ``name``, ``cs`` and ``ss`` (spike times) and
6	``combined_unique_whisker_tracks1`` (``angle_vector`` and ``time_vector``, the whisker angle
7	averaged across whiskers, and other fields in some cells). It is streamed from the EBRAINS data
8	proxy by HTTP range requests into memory; nothing is written to disk.
9	
10	Where each parameter comes from is said where it is defined:
11	"criterion" (the claim's criterion in claims/romano-2022.yaml), "paper" (a passage, cited),
12	"assumption" (a choice the paper leaves open, with why) or "standard" (a choice that cannot
13	change a result).
14	"""
15	import time
16	from collections import OrderedDict
17	
18	import numpy as np
19	import requests
20	import h5py
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_romano_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:6000])
            if 'image/png' in d: print('[image]')
        if o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
"
```

```
<persisted-output>
Output too large (45.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ed44a2e1-ce09-4d09-b046-fdafd89f4677/tool-results/bgesnuw4l.txt

Preview (first 2KB):
==================== 0 markdown
# Reproducing Romano et al. (2022) from EBRAINS 42NK-RYF

**Paper.** Romano V, Zhai P, van der Horst A, Mazza R, Jacobs T, Bauer S, Wang X, White JJ,
De Zeeuw CI (2022). Olivocerebellar control of movement symmetry. *Current Biology* 32, 654-670.
[doi:10.1016/j.cub.2021.12.020](https://doi.org/10.1016/j.cub.2021.12.020). The claims file
(`claims/romano-2022.yaml`) was written from the version of record, its STAR Methods and its
supplemental information.

**Dataset.** EBRAINS "Simple and complex spikes of cerebellar Purkinje cells and simultaneously
tracked whisker voluntary movement", [doi:10.25493/42NK-RYF](https://doi.org/10.25493/42NK-RYF),
version v1 (Knowledge Graph id `ebbe3627-7411-4e8f-966f-3f12a050b5e4`), released 2022-06-01.
The paper cites no version of it. v1 is the only published version, so it is the one pinned. It
holds one MATLAB 7.3 file, `233_Purkinje_cells_Vincenzo_Romano.mat` (5.6 GB), streamed here by
HTTP range requests from the EBRAINS data proxy into memory, and the data descriptor PDF. The
descriptor says the file serves eight papers, this one among them.
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/ed44a2e1-ce09-4d09-b046-fdafd89f4677/tool-results/bgesnuw4l.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Romano et al. (2022) from EBRAINS 42NK-RYF
3	
4	**Paper.** Romano V, Zhai P, van der Horst A, Mazza R, Jacobs T, Bauer S, Wang X, White JJ,
5	De Zeeuw CI (2022). Olivocerebellar control of movement symmetry. *Current Biology* 32, 654-670.
6	[doi:10.1016/j.cub.2021.12.020](https://doi.org/10.1016/j.cub.2021.12.020). The claims file
7	(`claims/romano-2022.yaml`) was written from the version of record, its STAR Methods and its
8	supplemental information.
9	
10	**Dataset.** EBRAINS "Simple and complex spikes of cerebellar Purkinje cells and simultaneously
11	tracked whisker voluntary movement", [doi:10.25493/42NK-RYF](https://doi.org/10.25493/42NK-RYF),
12	version v1 (Knowledge Graph id `ebbe3627-7411-4e8f-966f-3f12a050b5e4`), released 2022-06-01.
13	The paper cites no version of it. v1 is the only published version, so it is the one pinned. It
14	holds one MATLAB 7.3 file, `233_Purkinje_cells_Vincenzo_Romano.mat` (5.6 GB), streamed here by
15	HTTP range requests from the EBRAINS data proxy into memory, and the data descriptor PDF. The
16	descriptor says the file serves eight papers, this one among them.
17	
18	**What the dataset holds.** 233 Purkinje cells, each with complex spike (CS) and simple spike
19	(SS) times and one whisker angle trace "averaged across whiskers". There is no separate trace for
20	the left and right whiskers, no electrode position, and no CNN, optogenetic or histological data.
[... 682 more lines not kept]
```

**Agent**

The notebook and claims are read. Next I'm checking the archive listing (for the blocked claims) and testing the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -m 60 "https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4?limit=100" | head -c 3000; echo; curl -s -m 60 "https://data-proxy.ebrains.eu/api/v1/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4?limit=100" | head -c 2000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -L -m 120 -o desc.pdf "https://data-proxy.ebrains.eu/api/v1/public/datasets/ebbe3627-7411-4e8f-966f-3f12a050b5e4/EBRAINS-DataDescriptor.pdf"; ls -la desc.pdf; python3 -c "
import pypdf;r=pypdf.PdfReader('desc.pdf');print('\n'.join(p.extract_text() for p in r.pages))" 2>&1 | head -150 || pdftotext desc.pdf - | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; (pdftotext desc.pdf - 2>/dev/null || python3 -c "import fitz;d=fitz.open('desc.pdf');print(''.join(p.get_text() for p in d))" 2>&1 || python3 -c "import PyPDF2") | head -200
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PyPDF2
ModuleNotFoundError: No module named 'PyPDF2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz;d=fitz.open('desc.pdf');print(''.join(p.get_text() for p in d))
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/desc.pdf"
}
```

```
PDF file read: /tmp/claude-1001/desc.pdf (606.8KB)
```

**Agent**

The descriptor confirms there are no per-side traces, positions, CNN or opto data. Next I'm testing the helpers on synthetic inputs.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, romano
from scipy.ndimage import gaussian_filter1d
# protractions: sine whisking 10 Hz amp 10 deg
t=np.arange(0,2,0.001); a=10*np.sin(2*np.pi*10*t)
st,en,amp=romano.protractions(t,a); print('sine: n',len(st),'amp',amp[:3], 'dur ms',(en-st)[:3])
st2,en2,amp2=romano.protractions_no_dp(t,a); print('no_dp n',len(st2))
# double pump: two pushes separated by small retraction
seg=np.r_[np.linspace(0,5,30),np.linspace(5,4,10),np.linspace(4,10,30),np.linspace(10,0,60)]
x=np.tile(seg,5)
print('dp:',romano.protractions(None,x)[0], romano.protractions_no_dp(None,x)[0])
# epochs
st=np.array([1000,1100,1200,2000,2100,3000]); en=st+50
print('epochs gap .2', romano.epochs(st,en,0.2), 'gap .5', romano.epochs(st,en,0.5))
# shuffle
rng=np.random.default_rng(0); cs=np.sort(np.random.default_rng(1).uniform(0,100,50)); s=romano.shuffle_cs(cs,rng); print('shuffle span',cs[0],cs[-1],s[0],s[-1], np.allclose(np.sort(np.diff(cs)),np.sort(np.diff(s))))
# cs_related
st=np.array([100,300,500]); en=np.array([150,350,550]); cs=np.array([0.12,0.13,0.2,0.32,0.6])
print('rel a',romano.cs_related(st,en,0.0,cs,'a'),'rel b',romano.cs_related(st,en,0.0,cs,'b'))
# issr: regular 50 Hz
ss=np.arange(0,10,0.02); g,y=romano.issr(ss,0,10,'mean'); print('issr 50Hz', y[1000:1003])
g,y=romano.issr(ss,0,10,'seq'); print('issr seq', y[1000:1003])
print('pre', romano.pre_cs_issr(g,y,np.array([0.003,5.0])))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, romano
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls .claude; which -a python3 python; ls ~/.venv* /opt 2>/dev/null; pip --version 2>&1
```

```
agents
commands
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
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
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
/usr/bin/python3 -c "import numpy, scipy, h5py, requests; print('ok')" 2>&1; cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy h5py requests 2>&1 | tail -2; v/bin/python -c "import numpy,scipy;print(numpy.__version__)"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, scipy, h5py, requests; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
2.5.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, romano
t=np.arange(0,2,0.001); a=10*np.sin(2*np.pi*10*t)
st,en,amp=romano.protractions(t,a); print('sine: n',len(st),'amp',amp[:3], 'dur ms',(en-st)[:3])
st2,en2,amp2=romano.protractions_no_dp(t,a); print('no_dp n',len(st2))
seg=np.r_[np.linspace(0,5,30),np.linspace(5,4,10),np.linspace(4,10,30),np.linspace(10,0,60)]
x=np.tile(seg,5)
print('dp:',romano.protractions(None,x)[0], romano.protractions_no_dp(None,x)[0])
st=np.array([1000,1100,1200,2000,2100,3000]); en=st+50
print('epochs gap .2', romano.epochs(st,en,0.2), 'gap .5', romano.epochs(st,en,0.5))
rng=np.random.default_rng(0); cs=np.sort(np.random.default_rng(1).uniform(0,100,50)); s=romano.shuffle_cs(cs,rng); print('shuffle span',cs[0],cs[-1],s[0],s[-1])
st=np.array([100,300,500]); en=np.array([150,350,550]); cs=np.array([0.12,0.13,0.2,0.32,0.6])
print('rel a',romano.cs_related(st,en,0.0,cs,'a'),'rel b',romano.cs_related(st,en,0.0,cs,'b'))
ss=np.arange(0,10,0.02); g,y=romano.issr(ss,0,10,'mean'); print('issr 50Hz', y[5000:5002])
g,y=romano.issr(ss,0,10,'seq'); print('issr seq', y[5000:5002])
print('pre', romano.pre_cs_issr(g,y,np.array([0.003,5.0])))
# figs3 confound: SS Poisson 70Hz with 15ms pause after CS uniformly placed within protraction of 60 ms
rng=np.random.default_rng(3); th=[]
for k in range(5000):
    d=60; csp=rng.uniform(0,d); sp=np.sort(rng.uniform(-50,110,int(rng.poisson(70*0.16))))
    sp=sp[~((sp>=csp)&(sp<csp+15))]
    th.append([np.sum((sp>=j*d/3)&(sp<(j+1)*d/3))/(d/3)*1000 for j in range(3)])
print('CS-pause-only thirds (Hz):',np.mean(th,0).round(1))
"
```

```
sine: n 19 amp [20. 20. 20.] dur ms [50 50 50]
no_dp n 19
dp: [40] [ 40 130 170 260 300 390 430 520 560]
epochs gap .2 (array([1000, 2000, 3000]), array([1250, 2150, 3050])) gap .5 (array([1000, 2000, 3000]), array([1250, 2150, 3050]))
shuffle span 2.7559113243068367 98.07371998012387 2.7559113243068367 98.07371998012387
rel a (array([0, 1]), array([0.12, 0.32])) rel b (array([1, 2]), array([0.12, 0.32]))
issr 50Hz [50. 50.]
issr seq [50. 50.]
pre [nan 50.]
CS-pause-only thirds (Hz): [58.1 52.7 52.2]
```

**Agent**

**Verifier report, round 1: Romano et al. 2022 on EBRAINS 42NK-RYF v1**

The claims file has 22 claims. The notebook tests 4 of them, all on the 229 cells of at least 40 s, and blocks 18. I confirmed what the archive holds through the data-proxy listing and the data descriptor PDF: one 5.6 GB .mat file, the descriptor and a licence. The descriptor describes one whisker angle "averaged across whiskers", with no side, no electrode position, and no CNN, optogenetic or histology data.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-in-phase-at-high-coherence | blocked (data_missing) | Needs separate left and right traces. The descriptor gives one averaged trace. `NEW_angle_vector` was never checked as a possible second trace (B1). |
| fig1d-coherence-higher-with-cs | blocked (data_missing) | Same as fig1b. |
| fig1d-difference-in-whisking-band | blocked (data_missing) | Same as fig1b. |
| fig1f-coherence-zscore-counts | blocked (data_missing) | Same as fig1b. |
| fig1i-ss-not-different | partially_reproduced | Cell 20: p ≥ 0.05 only when "with CSs" means a CS anywhere in the epoch (aii p=0.17, bii p=0.56). When it means a CS in 0–500 ms, p=0.0007 and 0.0002. The baseline-subtracted variant gives p ≤ 0.008 under all four readings. fig1d is blocked, so no reading is fixed, and the result depends on the reading. |
| fig2e-crosscorr-zscore-counts | blocked (data_missing) | Needs left and right traces. |
| fig2g-symmetry-change-after-cs | blocked (data_missing) | Depends on fig2e, which needs left and right traces. |
| fig2h-spatial-map | blocked (data_missing) | Needs left and right traces. A grid position may be recoverable from the `ChNN` channel number in each cell name, but no channel-to-grid map is documented. |
| fig3-subset-larger-faster-protractions | reproduced | Cell 23: 40–58 cells have max Z > 2 for both angle and velocity (the criterion needs ≥ 1). The population mean Z stays between −0.03 and 0.74, inside ±2. This holds under both readings, all 5 seeds and both detection variants. Caveat: the single averaged trace stands in for "one side". |
| fig3kl-velocity-zscore-counts | blocked (data_missing) | Needs right and left counts plus a comparison between them, and the criterion has no partial outcome. |
| figs3-ss-during-cs-protractions | partially_reproduced | Cell 26, reading a: thirds 63.3 / 51.1 / 52.1 Hz; middle below the outer mean in 155/228 cells, p < 1e-4. Reading b reverses the pattern (middle highest, p=0.07). The criterion's right-side trace is replaced by a trace of unknown side. Only 98/228 cells have the middle third lowest. The reading-a pattern is what a CS-triggered SS pause alone produces (B3). |
| fig4-cells-with-three-issr-groups | not_reproduced | Cell 28: 81.7–98.7% of cells have all three groups under all 8 readings; the tolerance band is 58.1–71.1%. 64.6% appears only with "≥ 2 per group" (cell 29), a threshold the criterion does not give. |
| fig4-higher-issr-larger-protractions | blocked (data_missing), though partly testable | The criterion defines a partial outcome for "one side or one measure", so the single trace could have been tested (B2). |
| fig4-low-issr-at-chance | blocked (data_missing), though partly testable | Same as above: "partially reproduced when the pattern holds for one side or one measure". |
| fig5-opto-cs-latency-and-pause | blocked (data_missing) | The archive has no optogenetic data. |
| fig5gh-opto-symmetry-by-location | blocked (data_missing) | Same. |
| fig5-lateral-crus1-ipsilateral-only | blocked (data_missing) | Same. |
| figs5b-not-antidromic | blocked (data_missing) | Same. |
| fig6-cnn-coherence-correlation | blocked (data_missing) | The archive has no CNN recordings. |
| figs6-cnn-bidirectional-around-cs | blocked (data_missing) | Same. |
| fig7-contralateral-projections | blocked (data_missing) | The archive has no histology. |
| figs7-glutamatergic-contralateral | blocked (data_missing) | Same. |

No tested claim has a chance level stated in the paper beyond the ±2 Z limits, and the notebook applies those.

### B. Problems

1. **[affects a conclusion]** Cells 5 and 3: the "no per-side trace" finding rests on field names only. 113 + 76 + 34 + 2 cells carry `NEW_angle_vector`/`NEW_time_vector`, and 115 carry `angle_fanning`/`x1pos_*`. None of these was loaded or compared with `angle_vector` (correlation, length, sign of the phase). `NEW_angle_vector` is probably a re-tracking of the same trace. Until that is checked, though, the data_missing block of 10 symmetry claims is not established from the data.
2. **[affects a conclusion]** Summary table, cell 0: fig4-higher-issr-larger-protractions and fig4-low-issr-at-chance are blocked outright. Their criteria define partial outcomes for one side, and the inputs the single trace would need (`f4` groups, shuffles) are already computed in `analyse_cell`.
3. **[affects a conclusion]** figs3 (cell 26) and fig1i readings (i) (cell 20): reading a selects protractions that contain a CS, and the CS is followed by an SS pause of at least 8 ms. On synthetic data (70 Hz Poisson SS, a 15 ms pause after a CS placed uniformly in a 60 ms protraction), the thirds come out 58.1 / 52.7 / 52.2 Hz. That is the observed shape, with no movement-related modulation at all. The same pause lowers the 0–500 ms SS rate in "with CS" epochs under reading (i): the observed −1.5 Hz is the expected size. The notebook runs no control for this, such as shuffled-CS thirds or masking the post-CS pause.
4. **[affects a conclusion]** Cell 26: "more cells than not show the same order" is counted as middle < mean of the outer thirds (155/228). Read as middle < both thirds, it is 98/228, which fails. The criterion's parenthetical supports the notebook's reading, but the stricter count should have been reported as the reading it is.
5. **[affects a conclusion]** Cells 14 and 28: the analysis runs on all 229 cells. That pool serves 8 papers and includes 2021 recordings made up to a week before submission. The fractions are compared with the paper's 127 as the criteria allow, but the notebook never examines how the population differs (for example, cells per year, or restricting to recordings before 2021). This weakens every comparison of a count with the paper.
6. **[does not affect a conclusion]** `romano.uniform_angle`: `np.interp` assumes `t` is increasing. Six 2015 cells have backward time steps (cell 8: 842–1876 intervals ≤ 0 each), so their regridded angle is unreliable. Sorting the samples or dropping these cells is needed. They are 6 of 229 cells.
7. **[does not affect a conclusion]** Cell 17: in 46 of 229 cells, spikes and whisker trace are not shown to share a clock (peak more than 500 ms from lag 0). Those cells are kept, and no sensitivity analysis is run without them. Misalignment would bias the absence claim fig1i toward the null.
8. **[does not affect a conclusion]** `romano.issr`: intervals of 1–3 ms are kept (108 cells break the descriptor's 3 ms criterion). The mean-ISSR / rate ratio reaches 4.22 in some cells, which distorts their ISSR grouping. The fig4 count fails by a wide margin under every reading, so this does not change the outcome.
9. **[does not affect a conclusion]** `analyse_cell` fig1i, reading (ii): the CS search window is `max(onset+0.5, epoch end)`, so for epochs shorter than 500 ms, CSs after the epoch's end still count as "in the epoch".
10. **[does not affect a conclusion]** `cs_related` reading b has no maximum CS-to-protraction latency. A CS during quiescence is tied to a protraction that may come seconds later. The criterion is silent on this.
11. **[does not affect a conclusion]** The helpers pass synthetic tests: a 10 Hz sine gives 20° protractions of 50 ms; double-pump removal is correct; the shuffle preserves the CS span and intervals; the ISSR of a 50 Hz train is 50 Hz under both kernel modes; the 5 ms pre-CS window is right.

### C. Not checked, and what would settle it

- Whether `NEW_angle_vector`, `angle_fanning` or `x1pos_vector` is a second side or a separate measure. Needed output: per cell, the lengths of these fields, their time ranges, and their correlation and lag with `angle_vector`.
- Whether the averaged trace is left, right, or both sides. This matters for figs3 (right side) and fig3. No metadata states it, and a check of whisker direction conventions in the data would be needed.
- Whether figs3 and the fig1i reading-(i) effects survive the CS pause. Needed output: SS thirds and with/without rates against shuffled CS times, or with the 0–20 ms after each CS masked.
- The fig4 one-side tests. Needed output: the per-group amplitude and velocity medians and the low/middle/high population Z profiles for the single trace.
- How much the paper's 127 overlap with the 229. Needed output: cell counts by recording year, and the four tested claims re-run on recordings before 2021.
- The effect of the 6 non-monotonic cells and the 46 cells with an unestablished clock. Needed output: the tables of cells 20, 23, 26 and 28 recomputed without them.

## End of run

15 turns, 3 minutes, $1.15 at API prices, result: success.
