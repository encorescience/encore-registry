# lu-2023 · author-revise-1 · run 53055458398

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/lu-2023/verifier-1-report.md; ls -R entries/lu-2023 | head -60; ls paper questions transcripts/lu-2023; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/baxvzv3x3.txt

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
Thu Dec 31 23:49:45 UTC 2026
## A. Outcomes

My outcomes use the adopted readings. The claims file has 23 claims. I get 7 reproduced, 13 partially reproduced, 3 not reproduced and 0 blocked. Cells in the reasons are fig2 notebook cells down to `suppression-diminishes-with-delay`, and fig4 notebook cells from `layer2-pca-307` on.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-new-immediate-faces | partially_reproduced | UN-UI runs 200–1500 ms, as reported. FN-FI starts at 260 ms (allowed 200 ± 20), and the weaker outcome counts (cell 24). With the authors' epochs it is reproduced. |
| fig2a-new-immediate-scrambled | partially_reproduced | Measured 280–1060 ms. The offset matches the figure (1060), but the onset is outside 360 ± 36 under every reading (cell 26). |
| fig2a-new-immediate-familiar-over-unfamiliar | partially_reproduced | 680–800 and 900–1000 ms. The onset is within tolerance, but the offset of 1000 is outside 1220 ± 122 (cell 28). |
| fig2a-new-immediate-faces-over-scrambled | partially_reproduced | F>S starts at 420 ms (reported 240). U>S starts at 280 ms and its last interval ends at 1500 ms (reported 960) (cell 30). |
| fig2a-new-delayed-familiar | partially_reproduced (fragile) | 680–740 and 840–900 ms; the offset misses 1160 ± 116. There is no cluster in seed 4, the EOG rule, no ICA, ten iterations or the usual cluster test (cell 32). |
| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | No cluster under any reading. Peak means are 0.511 and 0.495 (cell 34). |
| fig2a-new-delayed-familiar-over-scrambled | partially_reproduced | Measured 460–1160 ms against 580–800; overlaps, both edges out (cell 36). |
| fig2a-immediate-delayed-above-chance | partially_reproduced | FI-FD (280–1160) matches. UI-UD has an extra interval ending at 1500 ms. SI-SD is only 520–600 ms (reported 560–900) (cell 38). |
| fig2a-immediate-delayed-faces-over-scrambled | partially_reproduced | Onsets of 440 and 400 ms are within tolerance. Last offsets of 1160 and 1
[... 502 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 460
}
```

```
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lu-2023/entry.yaml entries/lu-2023/README.md; ls attempts* | head; grep -rl lu-2023 --include=*.yaml --include=*.md --include=*.yml . | head -20; cat entries/lu-2023/requirements.in; nproc; free -g; df -h .
```

```
schema_version: 1
name: lu-2023
type: reproduction
title: Facial repetition suppression in EEG and deep networks (Lu and Ku 2023)
description: Tests the findings of Lu and Ku (2023) on OpenNeuro ds002718, the EEG of 18 participants who saw
  familiar, unfamiliar and scrambled faces, each new and repeated. It decodes new from repeated presentations over
  time, and compares the EEG with VGG-Face and untrained VGG-16 modified by a fatigue and a sharpening model.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_lu_2023_fig2.ipynb
  title: Lu and Ku (2023), Figure 2, decoding of repetition from the EEG
  runtime_minutes: 15
- path: reproduce_lu_2023_fig4.ipynb
  title: Lu and Ku (2023), Figure 4, similarity between the EEG and modified networks
  runtime_minutes: 55
helpers:
- facerep_eeg.py
- facerep_net.py
related:
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/lu-2023-01.yaml
```

```
<persisted-output>
Output too large (64.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/bi0mhg8dk.txt

Preview (first 2KB):
schema_version: 3
id: lu-2023-01
datasets:
  - archive: openneuro
    id: ds002718
    version: 1.1.0
    doi: 10.18112/openneuro.ds002718.v1.1.0
    relation: primary
paper: doi:10.1016/j.isci.2023.108501
date: '2026-12-31'
entry: lu-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed executed/lu-2023 -R | head -30; cat entries/lu-2023/facerep_eeg.py
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/bfdwdyab1.txt

Preview (first 2KB):
executed:
lu-2023

executed/lu-2023:
reproduce_lu_2023_fig2.ipynb
reproduce_lu_2023_fig4.ipynb
result.json

executed/lu-2023:
reproduce_lu_2023_fig2.ipynb
reproduce_lu_2023_fig4.ipynb
result.json
"""EEG side of the Lu & Ku (2023) attempt on OpenNeuro ds002718, snapshot 1.1.0.

Streams the EEGLAB recordings, preprocesses them, decodes pairs of conditions and runs the cluster test.
Where each parameter comes from (M, O and V numbers are those of the header of claims/lu-2023.yaml):
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lu-2023/facerep_net.py
```

```
"""Network side of the Lu & Ku (2023) attempt: VGG-Face and untrained VGG-16 activations, the Fatigue and
Sharpening models, and the similarity with the EEG.

Where each parameter comes from (M and O numbers are those of the header of claims/lu-2023.yaml):

- layers: the even layers 2 to 16 with the pooling of Figure S1A; layers 6, 8, 12 and 14 after the ReLU (O8,
  Equation 1 orders activations down to zero), layer 16 has none.
- weights: VGG-Face of Parkhi et al. (2015), the paper's reference 50, in Albanie's PyTorch port vgg_face_dag, read
  from a Hugging Face repository at a commit. The notebook prints its SHA-256. ASSUMPTION (O9): the paper names no port.
- images: the 450 bitmaps of the dataset (stimuli/), stretched to 224 x 224 (bilinear), grey repeated in three
  channels, the port's channel means subtracted. ASSUMPTION (O9), checked by the claim layer2-pca-307.
- untrained network: VGG-16 with torchvision's initialisation (He normal by fan out, linear layers normal with sd
  0.01, zero biases) and dropout left on, applied once per image. ASSUMPTION (O9): the paper says "left untrained and
  initialized with random weights". Its Figure S2B is grainy at layers 14 and 16 and not before, which this gives and
  the same network in evaluation mode does not. Variants: evaluation mode; PyTorch's plain layer initialisation.
- Fatigue and Sharpening: Methods, "Repetition suppression simulations in DCNN" (Equations 1 and 2) and "Modified
  DCNN RDMs" (0.9; 0.5 and 0.05), with the readings O5 to O8. ASSUMPTION (O8): layer 16, which has negative values,
  is ranked by absolute value, because ranking by signed value gives a Sharpening RDM unlike Figure S3B.
- PCA to over 95% of the variance, 1 - Pearson r, average within conditions, Spearman over 36 cells, trained minus
  untrained: Methods, "DCNN RDMs", "Modified DCNN RDMs", "RSA between EEG and DCNNs" (M6, M7).
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/lu-2023.yaml
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/b9nrixal1.txt

Preview (first 2KB):
# Claims for Lu & Ku (2023), "Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of
# facial repetition suppression", iScience 26, doi:10.1016/j.isci.2023.108501, tested on
# OPENNEURO:ds002718.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The full text as served by PubMed Central (PMC10711494, JATS, flattened): main text,
# STAR Methods, figure legends. The supplement (Document S1, Figures S1 to S3) was read as a PDF.
# Figures 1, 2 and 4 were read as images from the same PMC article. Of the dataset, only the title
# on the archive was seen ("Face processing EEG dataset for EEGLAB", snapshot 1.1.0).
#
# Code read. OSF project unhzm (https://osf.io/unhzm), files dated 2022-12-26, no version tag. Read:
# analysis_info.md and the Python scripts in eeg.zip, eeg-dcnn.zip, eeg-model.zip, dcnn-model.zip,
# plot.zip and pre.zip. The archives also hold derived results (.h5, .txt, images); the reader opened
# none. The checker listed models.zip (model RDMs, not used in the paper) and figures.zip as well, and
# looked at the authors' result images in plot.zip and figures.zip, but at no .h5 or .txt result.
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/lu-2023.yaml",
 "offset": 24
}
```

```
24	# preprocessing script. The scripts call NeuroRA, whose version is not given; its defaults below
25	# were read in NeuroRA 1.1.6.4 (PyPI, 2022-06-19), the release before the decoding outputs in
26	# eeg.zip (dated 2022-06-25).
27	#
28	# The data, as the paper reports them. EEG of 18 participants (19 recruited, sub-01 left out by the
29	# dataset), from Wakeman & Henson. 70 valid channels, already partly preprocessed and resampled to
30	# 250 Hz. 450 grayscale stimuli (150 familiar, 150 unfamiliar, 150 scrambled faces), each shown
31	# twice, 900 trials; the repeat comes immediately or after 5 to 15 trials. Nine conditions: familiar
32	# (F), unfamiliar (U) or scrambled (S) by new (N, 150 trials each), immediate repeat (I, 75 each)
33	# or delayed repeat (D, 75 each). The task was a symmetry judgement.
34	#
35	# METHODS COMMON TO THE CRITERIA
36	#   M1 Preprocessing (Methods, Data and experimental information). Band-pass 0.1 to 30 Hz; ICA in
37	#      EEGLAB to remove blinks and eye movements; epochs -500 to 1500 ms from stimulus onset; no
38	#      baseline correction. The 70 channels are those left after dropping channels 61 to 64 of the
39	#      recording's 74 (eeg/decoding.py).
40	#   M2 Decoding (Methods, Time-by-time EEG decoding). Per participant and pair of conditions: average
41	#      every five time points (500 to 100 bins of 20 ms); shuffle trials; under-sample to equal
42	#      trials per condition; average every five trials; linear SVM, C = 1, tolerance 1e-3, trained
43	#      on 2/3 and tested on 1/3, separately per bin; 100 iterations, accuracies averaged. The code
[... 703 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lu-2023-01.yaml",
 "offset": 38
}
```

```
38	    output: claim:fig2a-new-immediate-faces
39	    measured:
40	      - 260
41	      - 1500
42	      - 200
43	      - 1500
44	    assumed: true
45	    notes: Familiar faces are decoded from 260 to 1500 ms and unfamiliar faces from 200 to 1500 ms. The familiar
46	      onset is 60 ms later than reported, outside the tolerance of 20 ms; the other three edges match. All five
47	      seeds give the same intervals. Mean accuracy over 200 to 1500 ms is 0.617 for familiar and 0.594 for unfamiliar
48	      faces, above 0.5 in 18 of 18 participants for both. With the authors' epochs the familiar onset is 220 ms
49	      and the claim is reproduced. Question for the paper's authors, were eye components removed from the data behind
50	      Figure 2, and if so how were they chosen? The deposited epochs match the dataset's recordings with no component
51	      removed.
52	    deviations:
53	      - ASSUMPTION (O1). The Methods (Data and experimental information) say only that ICA in EEGLAB removed blinks
54	        and eye movements. Assumed here are extended Infomax (fitted by Picard on every fourth sample) and removal
55	        of the components that ICLabel calls eye with a probability of at least 0.9, one or two per participant,
56	        a standard automatic choice. The authors' own epochs (OSF unhzm, EEGdata.zip), another rule based on the
57	        EOG channels, and no ICA are shown as other readings.
[... 799 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/lu-2023/facerep_eeg.py",
 "offset": 24
}
```

```
24	import urllib.request
25	import zipfile
26	import zlib
27	from concurrent.futures import ProcessPoolExecutor
28	from types import SimpleNamespace
29	
30	import numba as nb
31	import numpy as np
32	import pandas as pd
33	import scipy.io as sio
34	from scipy import ndimage, stats
35	from scipy.signal import firwin, oaconvolve
36	
37	DATASET = "ds002718"
38	VERSION = "1.1.0"
39	SUBJECTS = [f"sub-{i:03d}" for i in range(2, 20)]
40	FS = 250
41	CONDITIONS = ["FN", "FI", "FD", "UN", "UI", "UD", "SN", "SI", "SD"]
42	TRIAL_TYPE = dict(zip(CONDITIONS, [
43	    "famous_new", "famous_second_early", "famous_second_late",
[... 708 more lines not kept]
```

**Agent**

Now the notebooks with their outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); lo=int(sys.argv[2]); hi=int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if not lo<=i<hi: continue
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- out\n'+''.join(o['text']))
        elif 'data' in o:
            print('--- data',list(o['data'])); 
            if 'image/png' not in o['data']: print(''.join(o['data'].get('text/plain','')))
E
python3 $TMPDIR/show.py executed/lu-2023/reproduce_lu_2023_fig2.ipynb 0 23 > $TMPDIR/a.txt
python3 $TMPDIR/show.py executed/lu-2023/reproduce_lu_2023_fig2.ipynb 23 99 > $TMPDIR/b.txt
python3 $TMPDIR/show.py executed/lu-2023/reproduce_lu_2023_fig4.ipynb 0 17 > $TMPDIR/c.txt
python3 $TMPDIR/show.py executed/lu-2023/reproduce_lu_2023_fig4.ipynb 17 99 > $TMPDIR/d.txt
wc -c $TMPDIR/*.txt; echo $TMPDIR; cat executed/lu-2023/result.json | head -40; git check-ignore executed
```

```
42761 /tmp/claude-1001/a.txt
 51896 /tmp/claude-1001/b.txt
 27389 /tmp/claude-1001/c.txt
 46180 /tmp/claude-1001/d.txt
168226 total
/tmp/claude-1001
{
 "entry": "lu-2023",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_lu_2023_fig2.ipynb",
   "ok": true,
   "seconds": 436,
   "error": null
  },
  {
   "notebook": "reproduce_lu_2023_fig4.ipynb",
   "ok": true,
   "seconds": 1257,
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt"
}
```

```
1	
2	=== [0] markdown 
3	# Lu and Ku (2023), Figure 2: decoding repetition from the EEG (ds002718)
4	
5	**Paper.** Lu Z, Ku Y (2023). Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
6	suppression. *iScience* 26, 108501. [doi:10.1016/j.isci.2023.108501](https://doi.org/10.1016/j.isci.2023.108501).
7	The claims file was written from the full text in PubMed Central (PMC10711494), the supplement and the authors' code
8	(OSF unhzm).
9	
10	**Dataset.** [OPENNEURO:ds002718](https://openneuro.org/datasets/ds002718/versions/1.1.0), snapshot 1.1.0,
11	doi:10.18112/openneuro.ds002718.v1.1.0. The paper cites the dataset without a version. 1.1.0 is the most recent
12	snapshot. It was made in 2025, after the paper, so its files are compared below with 1.0.5 and 1.0.4, the snapshots of
13	the time of the authors' code: the recordings and the images are the same files. The `id` (checksum) of each file read
14	is printed below.
15	
16	**Outside input.** The authors' own epochs (`EEGdata.zip`, OSF unhzm, file u6xwv version 1), used only as a second
17	reading of the preprocessing (O1 of the claims file) and to check the recordings against what the authors analysed.
18	
19	**Adopted readings.** ICA with automatic selection of eye components (O1 a), decoding accuracies smoothed as in the
20	authors' code (O3 a), 0.01 per time point and 0.05 per cluster as in their code (O4 a). The result under every other
[... 591 more lines not kept]
```

```
1	
2	=== [23] markdown 
3	## fig2a-new-immediate-faces
4	
5	> New and immediately repeated presentations can be decoded from the EEG above chance from 200 to 1500 ms after onset,
6	> for familiar and for unfamiliar faces.
7	
8	=== [24] code ['claim:fig2a-new-immediate-faces']
9	report("fig2a-new-immediate-faces")
10	--- out
11	             reading              outcome         overlap only         FN-FI                                    UN-UI
12	             adopted partially_reproduced partially_reproduced [(260, 1500)]                            [(200, 1500)]
13	              seed 2 partially_reproduced partially_reproduced [(260, 1500)]                            [(200, 1500)]
14	              seed 3 partially_reproduced partially_reproduced [(260, 1500)]                            [(200, 1500)]
15	              seed 4 partially_reproduced partially_reproduced [(260, 1500)]                            [(200, 1500)]
16	              seed 5 partially_reproduced partially_reproduced [(260, 1500)]                            [(200, 1500)]
17	 O1b authors' epochs           reproduced           reproduced [(220, 1500)]                            [(200, 1500)]
18	    O3b not smoothed partially_reproduced partially_reproduced [(260, 1500)] [(200, 980), (1000, 1260), (1320, 1400)]
19	    O4b cluster 0.01 partially_reproduced partially_reproduced [(260, 1500)]                            [(200, 1500)]
20	         O1b and O3b partially_reproduced partially_reproduced [(200, 1500)]                            [(200, 1300)]
[... 625 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.txt"
}
```

```
1	
2	=== [0] markdown 
3	# Lu and Ku (2023), Figure 4: the EEG against modified networks (ds002718)
4	
5	**Paper.** Lu Z, Ku Y (2023). Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
6	suppression. *iScience* 26, 108501. [doi:10.1016/j.isci.2023.108501](https://doi.org/10.1016/j.isci.2023.108501).
7	The claims file was written from the full text in PubMed Central (PMC10711494), the supplement and the authors' code
8	(OSF unhzm).
9	
10	**Dataset.** [OPENNEURO:ds002718](https://openneuro.org/datasets/ds002718/versions/1.1.0), snapshot 1.1.0,
11	doi:10.18112/openneuro.ds002718.v1.1.0, the most recent one; the paper cites no version. The recordings and the 450
12	images are the same files as in the snapshots of the time of the authors' code (shown in
13	`reproduce_lu_2023_fig2.ipynb`, which also holds the checks of the EEG and of the trial tables).
14	
15	**Outside inputs.** The weights of VGG-Face, the paper's reference 50 (Parkhi et al. 2015), in the PyTorch port
16	`vgg_face_dag`, from the Hugging Face repository `KenjieDec/Time-Travel-Rephotography_vgg_face_dag` at commit ce9845a.
17	The authors' own epochs (`EEGdata.zip`, OSF unhzm, file u6xwv version 1), as a second reading of the preprocessing. The
18	claims file places the images in OSF unhzm (`stimuli.zip`); the dataset holds them too, and they are read from it.
19	
20	**Adopted readings, and why.** The scripts that extracted and modified the network's activations are not in the
[... 439 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d.txt"
}
```

```
1	
2	=== [17] code 
3	def table(claim, layers, model, judge):
4	    rows = [[rd, judge(rd), *[IV[rd, model, l] for l in layers]] for rd in READ]
5	    print(pd.DataFrame(rows, columns=["reading", "outcome", *[f"layer {l}" for l in layers]]).to_string(index=False))
6	    o = {rd: judge(rd) for rd in READ}
7	    print("\nadopted:", o["adopted"], "; five seeds:", list(o.values())[:5], "; outcomes over the formal readings:",
8	          {k: [r for r in FORMAL if o[r] == k] for k in fe.ORDER if k in [o[r] for r in FORMAL]})
9	    for l in layers:
10	        v = valid(l, model)[0]
11	        for (a, b) in WINDOWS.get((model, l), []):
12	            ins = (fe.BIN_START >= a) & (fe.BIN_START < b)
13	            i = v[:, ins].mean(1)
14	            print(f"layer {l}, reported {a} to {b} ms: mean valid similarity {i.mean():.3f}, above zero in {(i > 0).sum()} of 18 participants, d = {i.mean() / i.std(ddof=1):.2f}")
15	
16	
17	WINDOWS = {("fatigue", 16): [(200, 1320)], ("fatigue", 14): [(160, 1000)], ("fatigue", 2): [(120, 1420)], ("fatigue", 4): [(120, 1220)],
18	           ("fatigue", 10): [(480, 560), (1380, 1500)], ("fatigue", 12): [(260, 560), (1380, 1500)], ("sharpening", 8): [(640, 680)]}
19	rule = lambda rd, m, l, k=0, only=False: fe.rule_w(IV[rd, m, l], *WINDOWS[m, l][k], only)
20	
[... 534 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i -E "PCA|preprocess|filter|dropout|ReLU|permut|ICA\b|pre-?trained|parkhi" paper/*.txt | cut -c1-1500 | head -40; python3 -c "import fitz" 2>&1; which pdftoppm pdftotext; ls entries/lu-2023 -la; ls ~/.cache 2>/dev/null; cat transcripts/lu-2023/author-report.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^verifications" attempts/*.yaml | tail -3; f=$(grep -l "^verifications" attempts/*.yaml | tail -1); awk '/^verifications/{p=1} p' $f | head -90; ls tools schemas 2>/dev/null; grep -n -A90 -i "verification" schemas/attempt*.json 2>/dev/null | head -150; grep -n -i "seed_sens\|def \|NaN" tools/entry.py | head -80
```

```
attempts/zhu-2026-01.yaml
attempts/zhuang-2025-01.yaml
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
    response: No change.
  - claim: supp-table-s2-depth
[... 319 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.108501.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; sed -n 505,735p tools/entry.py; which uv python3; find / -name "vgg_face_dag*" -not -path "/proc/*" 2>/dev/null | head; grep -n "lu-2023" -r docs/agents 2>/dev/null; sed -n 1,30p questions/fayat-2024.yaml; sed -n 300,475p tools/entry.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1))
print(json.dumps(s['properties']['findings'],indent=1)[:5000])
E
```

```
Thu Dec 31 23:50:45 UTC 2026


def python_of(entry_dir: Path) -> str:
    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text()) or {}
    if entry.get("python"):
        return str(entry["python"])
    lock_file = entry_dir / "requirements.lock.txt"
    if lock_file.is_file():
        m = LOCK_VERSION.search(lock_file.read_text()[:2000])
        if m:
            return m.group(1)
    return PYTHON_VERSION


def set_python(entry_dir: Path, version: str) -> None:
    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
    path = entry_dir / "entry.yaml"
[... 420 more lines not kept]
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p dev && R= && time (uv venv --quiet --python 3.13 dev/venv && uv pip install --quiet --python dev/venv/bin/python -r $R/entries/lu-2023/requirements.lock.txt) ; cat > dev/idx.py <<'E'
import sys; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe
ix=fe.authors_index()
import collections
print(len(ix)); print(collections.Counter('/'.join(k.split('/')[:-1]) for k in ix)); print(list(ix)[:6])
i=ix['EEGdata/030hz/sub1_fe.mat'] if 'EEGdata/030hz/sub1_fe.mat' in ix else None; print(i)
E
dev/venv/bin/python dev/idx.py; ls -la $TMPDIR/dev
```

```
real	0m5.120s
user	0m3.223s
sys	0m4.869s
165
Counter({'EEGdata/030hz': 163, 'EEGdata': 2})
['EEGdata/', 'EEGdata/030hz/', 'EEGdata/030hz/sub10_fe.mat', 'EEGdata/030hz/sub10_fl.mat', 'EEGdata/030hz/sub10_fn.mat', 'EEGdata/030hz/sub10_se.mat']
(<ZipInfo filename='EEGdata/030hz/sub1_fe.mat' external_attr=0x20 file_size=10667847>, 1084489639, 1095157541)
total 16
drwxr-xr-x 3 runner runner 4096 Dec 31 23:52 .
drwx------ 7 runner runner 4096 Dec 31 23:52 ..
-rw-r--r-- 1 runner runner  361 Dec 31 23:52 idx.py
drwxr-xr-x 5 runner runner 4096 Dec 31 23:52 venv
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && cat > lf.py <<'E'
import sys; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, numpy as np, pickle, time
from scipy.signal import butter, sosfiltfilt, sosfilt
from concurrent.futures import ProcessPoolExecutor
k=int(sys.argv[1]); s=fe.SUBJECTS[k]
files=fe.snapshot(); ix=fe.authors_index()
_,lab,full=fe.authors_epochs(k,ix,True)
data,ev,_,_,_=fe.load_set(files,s)
b=ev.type.astype(str)=="boundary"; bounds=np.round(ev.latency[b].astype(float)-.5).astype(int).tolist()
o=fe.onset_samples(ev)[(ev.type==fe.TRIAL_TYPE["FI"]).values]
x=data[fe.EEG70].astype(np.float64); del data
ep=lambda y: np.stack([y[:,q-125:q+375] for q in o])
def rep(n,e):
    A,B=full.astype(float),e.astype(float)
    ma,mb=A.mean(2).ravel(),B.mean(2).ravel()
    f=np.fft.rfft(A-A.mean(2,keepdims=True),axis=2)[...,1],np.fft.rfft(B-B.mean(2,keepdims=True),axis=2)[...,1]
    g=np.abs((f[0]*f[1].conj()).sum())/(np.abs(f[1])**2).sum()
    print(f"{s} {n:34s} epoch mean: r {np.corrcoef(ma,mb)[0,1]:.4f} gain {ma@mb/(mb@mb):.3f} sd auth {ma.std():.1f} mine {mb.std():.1f} mean {ma.mean():.2f}/{mb.mean():.2f}| 0.5Hz gain {g:.3f} | resid sd {(A-B).std():.3f} of {A.std():.2f}",flush=True)
rep("bandpass (entry, per run)",ep(fe.bandpass(x.astype(np.float32),bounds)))
rep("bandpass, runs ignored",ep(fe.bandpass(x.astype(np.float32),[])))
for lo in (0.05,0.5,1.0): rep(f"bandpass lo {lo}",ep(fe.bandpass(x.astype(np.float32),[],lo)))
lp=sosfiltfilt(butter(4,30,'low',fs=250,output='sos'),x)
rep("lowpass only",ep(lp)); rep("lowpass, channel mean removed",ep(lp-lp.mean(1,keepdims=True)))
e=ep(lp); rep("lowpass, epoch mean removed",e-e.mean(2,keepdims=True)); rep("lowpass, baseline removed",e-e[:,:,:125].mean(2,keepdims=True))
for od in (1,2,4): rep(f"butter {od} filtfilt",ep(sosfiltfilt(butter(od,[.1,30],'band',fs=250,output='sos'),x)))
rep("butter 2 causal",ep(sosfilt(butter(2,[.1,30],'band',fs=250,output='sos'),x)))
E
for k in 0 9; do OMP_NUM_THREADS=2 venv/bin/python lf.py $k & done; wait; date -u
```

```
sub-011 bandpass (entry, per run)          epoch mean: r 0.9657 gain 0.779 sd auth 38.5 mine 47.8 mean -3.52/-4.08| 0.5Hz gain 0.927 | resid sd 15.613 of 52.04
sub-011 bandpass, runs ignored             epoch mean: r 0.9654 gain 0.779 sd auth 38.5 mine 47.7 mean -3.52/-4.20| 0.5Hz gain 0.927 | resid sd 15.619 of 52.04
sub-011 bandpass lo 0.05                   epoch mean: r 0.9528 gain 0.728 sd auth 38.5 mine 50.5 mean -3.52/-3.39| 0.5Hz gain 0.907 | resid sd 19.369 of 52.04
sub-002 bandpass (entry, per run)          epoch mean: r 0.8163 gain 0.710 sd auth 11.8 mine 13.6 mean -1.30/-0.66| 0.5Hz gain 0.987 | resid sd 8.410 of 24.86
sub-011 bandpass lo 0.5                    epoch mean: r 0.9334 gain 2.769 sd auth 38.5 mine 13.0 mean -3.52/-0.79| 0.5Hz gain 1.265 | resid sd 31.634 of 52.04
sub-002 bandpass, runs ignored             epoch mean: r 0.8162 gain 0.710 sd auth 11.8 mine 13.6 mean -1.30/-0.66| 0.5Hz gain 0.987 | resid sd 8.410 of 24.86
sub-011 bandpass lo 1.0                    epoch mean: r 0.8845 gain 7.690 sd auth 38.5 mine 4.4 mean -3.52/-0.24| 0.5Hz gain 2.344 | resid sd 43.156 of 52.04
sub-002 bandpass lo 0.05                   epoch mean: r 0.7225 gain 0.569 sd auth 11.8 mine 15.0 mean -1.30/-0.29| 0.5Hz gain 0.983 | resid sd 10.929 of 24.86
sub-011 lowpass only                       epoch mean: r 0.9021 gain 0.425 sd auth 38.5 mine 54.0 mean -3.52/34.74| 0.5Hz gain 0.905 | resid sd 26.468 of 52.04
sub-002 bandpass lo 0.5                    epoch mean: r 0.8291 gain 1.586 sd auth 11.8 mine 6.1 mean -1.30/-1.07| 0.5Hz gain 1.185 | resid sd 9.636 of 24.86
sub-011 lowpass, channel mean removed      epoch mean: r 0.9342 gain 0.692 sd auth 38.5 mine 52.1 mean -3.52/-2.88| 0.5Hz gain 0.905 | resid sd 22.398 of 52.04
sub-011 lowpass, epoch mean removed        epoch mean: r -0.0477 gain -292730060684956.562 sd auth 38.5 mine 0.0 mean -3.52/0.00| 0.5Hz gain 0.905 | resid sd 39.169 of 52.04
sub-011 lowpass, baseline removed          epoch mean: r -0.3896 gain -
[... 15 more lines not kept]
```

**Agent**

The authors' epochs turn out to match a sharper high-pass filter than the one I used, so problem 1 is a real one. I'm narrowing down which filter it was.

**Agent calls Bash**

```bash
cd $TMPDIR/dev && cat > lf2.py <<'E'
exec(open('lf.py').read().split('rep("bandpass (entry')[0])
from scipy.signal import firls, firwin, oaconvolve
def zp(y,h,twice=False,edges=()):
    out=np.empty_like(y); E=[0,*edges,y.shape[1]]
    for a,b2 in zip(E[:-1],E[1:]):
        n=len(h)//2; z=y[:,a:b2]
        for _ in range(2 if twice else 1):
            p=min(n,z.shape[1]-1)
            q=np.pad(z,((0,0),(n,n)),mode='reflect',reflect_type='odd') if twice else np.pad(z,((0,0),(n,n)),mode='edge')
            z=oaconvolve(q,h[None],mode='valid',axes=1)
        out[:,a:b2]=z
    return out
def eegfilt(lo,hi,trans=.15):
    N=3*int(250/lo)
    return firls(N+1,[0,lo*(1-trans),lo,hi,hi*(1+trans),125],[0,0,1,1,0,0],fs=250)
h=eegfilt(.1,30); rep("eegfilt firls 7500 filtfilt",ep(zp(x,h,True)))
rep("  per run",ep(zp(x,h,True,bounds)))
hp=firls(7501,[0,.085,.1,125],[0,0,1,1],fs=250); rep("eegfilt highpass filtfilt",ep(zp(lp,hp,True)))
for order,cut in ((8250,.1),(8250,.075),(16500,.1),(4126,.1),(2500,.1)):
    h=firwin(order+1,[cut,33.75],window='hamming',pass_zero=False,fs=250,scale=False); rep(f"firwin {order} cut {cut}",ep(zp(x,h)))
for od in (3,4,5,6,8):
    s1=butter(od,.1,'high',fs=250,output='sos'); 
    rep(f"butter HP {od} filtfilt",ep(sosfiltfilt(s1,lp)))
rep("butter HP 4 per run",ep(np.concatenate([sosfiltfilt(butter(4,.1,'high',fs=250,output='sos'),lp[:,a:c]) for a,c in zip([0,*bounds],[*bounds,lp.shape[1]])],1)))
rep("butter band 2(4) per run",ep(np.concatenate([sosfiltfilt(butter(2,[.1,30],'band',fs=250,output='sos'),x[:,a:c]) for a,c in zip([0,*bounds],[*bounds,lp.shape[1]])],1)))
E
for k in 0 9; do OMP_NUM_THREADS=2 venv/bin/python lf2.py $k > o$k & done; wait; cat o0 o9; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lf2.py", line 18, in <module>
    hp=firls(7501,[0,.085,.1,125],[0,0,1,1],fs=250); rep("eegfilt highpass filtfilt",ep(zp(lp,hp,True)))
                                                                                           ^^
NameError: name 'lp' is not defined. Did you mean: 'np'?
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lf2.py", line 18, in <module>
    hp=firls(7501,[0,.085,.1,125],[0,0,1,1],fs=250); rep("eegfilt highpass filtfilt",ep(zp(lp,hp,True)))
                                                                                           ^^
NameError: name 'lp' is not defined. Did you mean: 'np'?
sub-002 eegfilt firls 7500 filtfilt        epoch mean: r -0.0003 gain 0.000 sd auth 11.8 mine 6131300.2 mean -1.30/-510133.54| 0.5Hz gain 0.000 | resid sd 1625402882.498 of 24.86
sub-002   per run                          epoch mean: r 0.0048 gain 0.000 sd auth 11.8 mine 6031141.5 mean -1.30/-518446.04| 0.5Hz gain 0.000 | resid sd 1614548195.738 of 24.86
sub-011 eegfilt firls 7500 filtfilt        epoch mean: r -0.2385 gain -0.000 sd auth 38.5 mine 14219190.4 mean -3.52/-318627.49| 0.5Hz gain 0.000 | resid sd 4059532037.629 of 52.04
sub-011   per run                          epoch mean: r -0.2414 gain -0.000 sd auth 38.5 mine 14190525.4 mean -3.52/-404076.77| 0.5Hz gain 0.000 | resid sd 4068584218.254 of 52.04
Thu Dec 31 23:53:37 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && python3 - <<'E'
s=open('lf2.py').read()
a=s.index('h=eegfilt(.1,30)'); b=s.index('for order,cut in')
s=s[:a]+"lp=sosfiltfilt(butter(4,30,'low',fs=250,output='sos'),x)\n"+s[b:]
s=s.replace('for order,cut in ((8250,.1),(8250,.075),(16500,.1),(4126,.1),(2500,.1)):','for order,cut in ((8250,.1),(8250,.09),(8250,.11),(16500,.1),(16500,.11),(33000,.1)):')
open('lf2.py','w').write(s)
E
for k in 0 9; do OMP_NUM_THREADS=2 venv/bin/python lf2.py $k > o$k & done; wait; cat o0 o9 | cut -c1-200; date -u
```

```
sub-002 firwin 8250 cut 0.1                epoch mean: r 0.9740 gain 1.015 sd auth 11.8 mine 11.3 mean -1.30/-1.47| 0.5Hz gain 1.000 | resid sd 3.110 of 24.86
sub-002 firwin 8250 cut 0.09               epoch mean: r 0.9620 gain 0.972 sd auth 11.8 mine 11.7 mean -1.30/-1.38| 0.5Hz gain 0.999 | resid sd 3.668 of 24.86
sub-002 firwin 8250 cut 0.11               epoch mean: r 0.9690 gain 1.037 sd auth 11.8 mine 11.0 mean -1.30/-1.50| 0.5Hz gain 1.001 | resid sd 3.402 of 24.86
sub-002 firwin 16500 cut 0.1               epoch mean: r 0.9868 gain 1.005 sd auth 11.8 mine 11.6 mean -1.30/-1.39| 0.5Hz gain 1.000 | resid sd 2.277 of 24.86
sub-002 firwin 16500 cut 0.11              epoch mean: r 0.9711 gain 1.011 sd auth 11.8 mine 11.3 mean -1.30/-1.67| 0.5Hz gain 0.999 | resid sd 3.202 of 24.86
sub-002 firwin 33000 cut 0.1               epoch mean: r 0.9923 gain 0.998 sd auth 11.8 mine 11.7 mean -1.30/-1.37| 0.5Hz gain 1.000 | resid sd 1.840 of 24.86
sub-002 butter HP 3 filtfilt               epoch mean: r 0.9695 gain 1.035 sd auth 11.8 mine 11.0 mean -1.30/-1.42| 0.5Hz gain 1.004 | resid sd 3.317 of 24.86
sub-002 butter HP 4 filtfilt               epoch mean: r 0.9766 gain 1.026 sd auth 11.8 mine 11.2 mean -1.30/-1.40| 0.5Hz gain 1.002 | resid sd 2.905 of 24.86
sub-002 butter HP 5 filtfilt               epoch mean: r 0.9807 gain 1.020 sd auth 11.8 mine 11.3 mean -1.30/-1.40| 0.5Hz gain 1.001 | resid sd 2.630 of 24.86
sub-002 butter HP 6 filtfilt               epoch mean: r 0.9830 gain 1.014 sd auth 11.8 mine 11.4 mean -1.30/-1.39| 0.5Hz gain 1.000 | resid sd 2.458 of 24.86
sub-002 butter HP 8 filtfilt               epoch mean: r 0.9859 gain 1.007 sd auth 11.8 mine 11.6 mean -1.30/-1.38| 0.5Hz gain 1.000 | resid sd 2.232 of 24.86
sub-002 butter HP 4 per run                epoch mean: r 0.9757 gain 1.025 sd auth 11.8 mine 11.2 mean -1.30/-1.36| 0.5Hz gain 1.001 | resid sd 2.947 of 24.86
sub-002 butter band 2(4) per run           epoch mean: r 0.9563 gain 1.053 sd auth 11.8 mine
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && cat > lf3.py <<'E'
exec(open('lf.py').read().split('rep("bandpass (entry')[0])
def brick(y,lo,hi):
    n=y.shape[1]; X=np.fft.rfft(y,axis=1); fr=np.fft.rfftfreq(n,1/250); X[:,(fr<lo)|(fr>hi)]=0; return np.fft.irfft(X,n,axis=1)
E0=[0,*bounds,x.shape[1]]
per=lambda f:np.concatenate([f(x[:,a:c]) for a,c in zip(E0[:-1],E0[1:])],1)
for lo,hi in ((.1,30),(.09,30),(.11,30)): rep(f"brick {lo} {hi} whole",ep(brick(x,lo,hi)))
rep("brick .1 30 per run",ep(per(lambda y:brick(y,.1,30))))
rep("brick .1 30 whole twice",ep(brick(brick(x,.1,125),0,30)))
E
for k in 0 9 5; do OMP_NUM_THREADS=2 venv/bin/python lf3.py $k > o$k & done; wait; cat o0 o9 o5 | cut -c1-200; date -u
```

```
sub-002 brick 0.1 30 whole                 epoch mean: r 0.9941 gain 0.996 sd auth 11.8 mine 11.8 mean -1.30/-1.32| 0.5Hz gain 1.001 | resid sd 1.443 of 24.86
sub-002 brick 0.09 30 whole                epoch mean: r 0.9389 gain 0.899 sd auth 11.8 mine 12.4 mean -1.30/-1.10| 0.5Hz gain 0.996 | resid sd 4.504 of 24.86
sub-002 brick 0.11 30 whole                epoch mean: r 0.9568 gain 0.962 sd auth 11.8 mine 11.7 mean -1.30/-1.63| 0.5Hz gain 0.994 | resid sd 3.746 of 24.86
sub-002 brick .1 30 per run                epoch mean: r 0.9960 gain 0.998 sd auth 11.8 mine 11.8 mean -1.30/-1.27| 0.5Hz gain 1.000 | resid sd 1.130 of 24.86
sub-002 brick .1 30 whole twice            epoch mean: r 0.9941 gain 0.996 sd auth 11.8 mine 11.8 mean -1.30/-1.32| 0.5Hz gain 1.001 | resid sd 1.443 of 24.86
sub-011 brick 0.1 30 whole                 epoch mean: r 0.9971 gain 0.997 sd auth 38.5 mine 38.5 mean -3.52/-3.41| 0.5Hz gain 0.991 | resid sd 3.174 of 52.04
sub-011 brick 0.09 30 whole                epoch mean: r 0.9775 gain 0.912 sd auth 38.5 mine 41.2 mean -3.52/-4.49| 0.5Hz gain 0.973 | resid sd 9.431 of 52.04
sub-011 brick 0.11 30 whole                epoch mean: r 0.9833 gain 1.049 sd auth 38.5 mine 36.0 mean -3.52/-3.72| 0.5Hz gain 1.010 | resid sd 7.827 of 52.04
sub-011 brick .1 30 per run                epoch mean: r 0.9955 gain 0.993 sd auth 38.5 mine 38.6 mean -3.52/-3.34| 0.5Hz gain 0.991 | resid sd 3.996 of 52.04
sub-011 brick .1 30 whole twice            epoch mean: r 0.9971 gain 0.997 sd auth 38.5 mine 38.5 mean -3.52/-3.41| 0.5Hz gain 0.991 | resid sd 3.174 of 52.04
sub-007 brick 0.1 30 whole                 epoch mean: r 0.9901 gain 0.977 sd auth 8.0 mine 8.1 mean 1.45/1.47| 0.5Hz gain 0.996 | resid sd 1.251 of 16.50
sub-007 brick 0.09 30 whole                epoch mean: r 0.9043 gain 0.800 sd auth 8.0 mine 8.9 mean 1.45/2.19| 0.5Hz gain 1.008 | resid sd 4.165 of 16.50
sub-007 brick 0.11 30 whole                epoch mean: r 0.9187 gain 0.982 sd auth 8.0 mine 7.4 mean
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lu-2023 && python3 - <<'E'
p='facerep_eeg.py'; s=open(p).read()
s=s.replace('''def fit_ica(x, step=4):''','''def bandpass_sharp(x, boundaries, lo=0.1, hi=30.0):
    """The second reading of the filter (O2): nothing outside lo to hi is kept, run by run (Fourier coefficients set to
    zero). The authors' own epochs match this below 1 Hz and not the default filter, whose gain is one half at 0.05 Hz
    (compared in the notebook)."""
    out = np.empty_like(x, dtype=np.float32)
    edges = [0, *boundaries, x.shape[1]]
    for a, b in zip(edges[:-1], edges[1:]):
        f = np.fft.rfftfreq(b - a, 1 / FS)
        for c in range(0, x.shape[0], 10):
            coef = np.fft.rfft(x[c:c + 10, a:b], axis=1)
            coef[:, (f < lo) | (f > hi)] = 0
            out[c:c + 10, a:b] = np.fft.irfft(coef, b - a, axis=1)
    return out


def fit_ica(x, step=4):''')
a=s.index('def preprocess(files, sub):'); b=s.index('# ---------------------------------------------------------------- the authors\' own epochs')
s=s[:a]+'''def clean_eyes(filt, onsets, xyz):
    """ICA on one filtered recording (74 channels). Returns the binned trials under each treatment of eye artefacts: 'ica'
    (ICLabel "eye" of 0.9 or more removed), 'eog' (|r| with an EOG channel of 0.5 or more), 'either' (both rules
    together) and 'none', with what was removed and what is left of the vertical EOG at the first four channels."""
    eog, x = filt[60:62], filt[EEG70]
    unmix, mix, n_iter = fit_ica(x)
    prob = iclabel(x, unmix, mix, xyz)
    act = unmix @ (x[:, ::3] - x[:, ::3].mean(1, keepdims=True))
    r_eog = np.abs(np.corrcoef(np.vstack([act, eog[:, ::3]]))[:-2, -2:])
    eye = {"ica": np.where(prob[:, 2] >= 0.9)[0], "eog": np.where(r_eog.max(1) >= 0.5)[0], "none": np.array([], int)}
    eye["either"] = np.union1d(eye["ica"], eye["eog"])
    full = binned(x, onsets)
    out, left = {}, {}
    v = eog[1] - eog[1].mean()
    for k, bad in eye.items():
        p = (mix[:, bad] @ unmix[bad]).astype(np.float32)
        out[k] = full - np.einsum("cd,tdb->tcb", p, full - x.mean(1)[None, :, None]) if len(bad) else full
        y = x[:4] - p[:4] @ (x - x.mean(1, keepdims=True))
        y = y - y.mean(1, keepdims=True)
        # largest |r| with the vertical EOG, and largest slope on it (microvolts at the channel per microvolt of EOG)
        left[k] = (np.abs(np.corrcoef(np.vstack([y, v]))[:-1, -1]).max(), np.abs(y @ v / (v @ v)).max())
    return out, dict(prob=prob, r_eog=r_eog, eye=eye, left=left, n_iter=n_iter)


def preprocess(files, sub):
    """One participant, from the recording to binned trials, under both filters (O2) and each treatment of eye artefacts
    (O1). Keys of `sets`: 'ica', 'eog', 'either', 'none', and 'sharp ica', 'sharp none' with the sharp filter."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        t0 = time.time()
        data, ev, locs, labels, srate = load_set(files, sub)
        tsv = read_tsv(files, eeg_name(sub, "events.tsv"))
        elec = read_tsv(files, eeg_name(sub, "electrodes.tsv"))
        raw_sd = data.std(1)
        is_b = ev.type.astype(str) == "boundary"
        bounds = np.round(ev.latency[is_b].astype(float) - 0.5).astype(int).tolist()
        faces = ev.type.isin(TRIAL_TYPE.values()).values
        ons = onset_samples(ev)[faces]
        code = {v: i for i, v in enumerate(CONDITIONS)}
        inv = {v: code[k] for k, v in TRIAL_TYPE.items()}
        lab = ev.type[faces].map(inv).values.astype(int)
        xyz = elec[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").values.astype(float)
        n_samples = data.shape[1]
        sets, info, examples = {}, {}, {}
        for name, fn in (("", bandpass), ("sharp ", bandpass_sharp)):
            filt = fn(data, bounds)
            out, info[name] = clean_eyes(filt, ons, xyz[EEG70])
            for k in ("ica", "eog", "either", "none") if not name else ("ica", "none"):
                sets[name + k] = out[k]
            examples[name] = np.stack([filt[EEG70, s - 125:s + 375] for s in ons[lab == 1]])
            del filt, out
        return dict(sub=sub, labels=lab, sets=sets, info=info, filt_examples=examples,
                    stim=ev.stim_file[faces].values, trial_dist=ev.trial_dist[faces].values,
                    onsets=ons, latency=ev.latency[faces].values.astype(float), bounds=bounds,
                    tsv=tsv, set_locs=locs, elec=xyz, chan=labels, srate=srate, n_samples=n_samples,
                    raw_sd=raw_sd, seconds=time.time() - t0)


'''+s[b:]
open(p,'w').write(s)
E
cat > $TMPDIR/dev/prep.py <<'E'
import sys; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, pickle, time, os
if __name__=="__main__":
    t=time.time(); f=fe.snapshot()
    if len(sys.argv)>1:
        r=fe.preprocess(f,"sub-006"); print(r["seconds"]); print({k:v["left"] for k,v in r["info"].items()})
        import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    else:
        s=fe.preprocess_all(f); a=fe.authors_all(True); pickle.dump((s,a),open(os.environ["TMPDIR"]+"/dev/eeg.pkl","wb")); print(time.time()-t)
E
$TMPDIR/dev/venv/bin/python $TMPDIR/dev/prep.py one 2>&1 | grep -v onnx; date -u
```

```
121.73456120491028
{'': {'ica': (np.float64(0.8029478911056439), np.float32(0.88538927)), 'eog': (np.float64(0.09230132613238949), np.float32(0.052969694)), 'none': (np.float64(0.4601394209202397), np.float32(0.8234387)), 'either': (np.float64(0.09230132613238949), np.float32(0.052969694))}, 'sharp ': {'ica': (np.float64(0.8486495268679161), np.float32(0.92772925)), 'eog': (np.float64(0.0985957166735062), np.float32(0.049404252)), 'none': (np.float64(0.47846447532791014), np.float32(0.86437446)), 'either': (np.float64(0.0985957166735062), np.float32(0.049404252))}}
2.272148
Thu Dec 31 23:58:33 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/tm.py <<'E'
import sys,time; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, numpy as np
from threadpoolctl import threadpool_limits
T=[time.time()]
def t(n): T.append(time.time()); print(n,round(T[-1]-T[-2],1),flush=True)
with threadpool_limits(1):
    f=fe.snapshot(); d,ev,*_=fe.load_set(f,"sub-006"); t("load")
    b=np.round(ev.latency[ev.type.astype(str)=="boundary"].astype(float)-.5).astype(int).tolist()
    a=fe.bandpass(d,b); t("bp"); s=fe.bandpass_sharp(d,b); t("sharp")
    print(d.dtype)
    for x in (a,s):
        *_,n=fe.fit_ica(x[fe.EEG70]); t(f"ica {n}")
E
$TMPDIR/dev/venv/bin/python $TMPDIR/dev/tm.py
```

```
load 5.3
bp 1.2
sharp 2.2
float32
ica 48 43.8
ica 46 41.3
```

**Agent calls Bash**

```bash
$TMPDIR/dev/venv/bin/python $TMPDIR/dev/prep.py 2>&1 | grep -v -i onnx; ls -la $TMPDIR/dev; date -u
```

```
801.1127624511719
total 3567096
drwxr-xr-x 3 runner runner       4096 Jan  1 00:13 .
drwx------ 7 runner runner       4096 Jan  1 00:00 ..
-rw-r--r-- 1 runner runner 3652652124 Jan  1 00:13 eeg.pkl
-rw-r--r-- 1 runner runner        361 Dec 31 23:52 idx.py
-rw-r--r-- 1 runner runner       1941 Dec 31 23:52 lf.py
-rw-r--r-- 1 runner runner       1432 Dec 31 23:53 lf2.py
-rw-r--r-- 1 runner runner        524 Dec 31 23:54 lf3.py
-rw-r--r-- 1 runner runner        795 Dec 31 23:55 o0
-rw-r--r-- 1 runner runner        775 Dec 31 23:55 o5
-rw-r--r-- 1 runner runner        795 Dec 31 23:55 o9
-rw-r--r-- 1 runner runner        576 Dec 31 23:56 prep.py
-rw-r--r-- 1 runner runner        627 Dec 31 23:58 tm.py
drwxr-xr-x 5 runner runner       4096 Dec 31 23:52 venv
Fri Jan  1 00:13:46 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ex.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, numpy as np
D=os.environ["TMPDIR"]+"/dev/"
S,A=pickle.load(open(D+"eeg.pkl","rb"))
for r in S: print(r["sub"],{k+q:(len(v["eye"][q]),*np.round(v["left"][q],2)) for k,v in r["info"].items() for q in ("none","ica","eog","either")},v["n_iter"] if 0 else [v["n_iter"] for v in r["info"].values()])
pairs=fe.WITHIN; ix=[(fe.CONDITIONS.index(a),fe.CONDITIONS.index(b)) for a,b in pairs]
acc={}
t=time.time()
for k in ("ica","sharp ica","sharp none","none","either","authors"):
    sets=[(a[0],a[1]) for a in A] if k=="authors" else [(r["sets"][k],r["labels"]) for r in S]
    acc[k]=fe.decode(sets,ix,[fe.decoding_seed(p) for p in pairs])[0]
pickle.dump(acc,open(D+"acc.pkl","wb")); print(time.time()-t)
P={f"{a}-{b}":i for i,(a,b) in enumerate(pairs)}
T=[("FN-FI",0),("UN-UI",0),("SN-SI",0),("FN-FI","UN-UI"),("FN-FI","SN-SI"),("UN-UI","SN-SI"),("FN-FD",0),("UN-UD",0),("SN-SD",0),("FN-FD","SN-SD"),("FI-FD",0),("UI-UD",0),("SI-SD",0),("FI-FD","SI-SD"),("UI-UD","SI-SD")]
for sm in (1,0):
  for a,b in T:
    print("\n",a,b,"smooth" if sm else "raw")
    for k,v in acc.items():
        d=np.einsum("sptt->spt",fe.smooth2d(v) if sm else v)
        x=d[:,P[a]]-(d[:,P[b]] if b else .5)
        print(f"   {k:11s}",fe.intervals(fe.cluster_test(x,0,.01,1)[0]),"  usual",fe.intervals(fe.standard_cluster_test(x,0,.01,1)))
for k,v in acc.items():
    s=fe.smooth2d(v)[:,:,25:,25:]
    print(k,[int(fe.cluster_test(s[:,P[p]],.5,.01,1)[0].sum()) for p in P], s.mean((0,2,3)).round(3), list(P) if k=="ica" else "")
E
time $TMPDIR/dev/venv/bin/python $TMPDIR/dev/ex.py
```

```
sub-002 {'none': (0, np.float64(0.99), np.float64(0.66)), 'ica': (2, np.float64(0.49), np.float64(0.16)), 'eog': (1, np.float64(0.54), np.float64(0.2)), 'either': (2, np.float64(0.49), np.float64(0.16)), 'sharp none': (0, np.float64(0.99), np.float64(0.66)), 'sharp ica': (2, np.float64(0.49), np.float64(0.16)), 'sharp eog': (1, np.float64(0.53), np.float64(0.18)), 'sharp either': (2, np.float64(0.49), np.float64(0.16))} [53, 81]
sub-003 {'none': (0, np.float64(0.9), np.float64(0.71)), 'ica': (2, np.float64(0.13), np.float64(0.09)), 'eog': (1, np.float64(0.14), np.float64(0.1)), 'either': (2, np.float64(0.13), np.float64(0.09)), 'sharp none': (0, np.float64(0.92), np.float64(0.69)), 'sharp ica': (2, np.float64(0.12), np.float64(0.06)), 'sharp eog': (1, np.float64(0.15), np.float64(0.07)), 'sharp either': (2, np.float64(0.12), np.float64(0.06))} [51, 45]
sub-004 {'none': (0, np.float64(0.98), np.float64(0.71)), 'ica': (1, np.float64(0.59), np.float64(0.28)), 'eog': (2, np.float64(0.36), np.float64(0.09)), 'either': (2, np.float64(0.36), np.float64(0.09)), 'sharp none': (0, np.float64(0.98), np.float64(0.72)), 'sharp ica': (1, np.float64(0.41), np.float64(0.15)), 'sharp eog': (2, np.float64(0.25), np.float64(0.05)), 'sharp either': (2, np.float64(0.25), np.float64(0.05))} [26, 39]
sub-005 {'none': (0, np.float64(0.99), np.float64(0.74)), 'ica': (2, np.float64(0.16), np.float64(0.02)), 'eog': (1, np.float64(0.16), np.float64(0.03)), 'either': (2, np.float64(0.16), np.float64(0.02)), 'sharp none': (0, np.float64(0.99), np.float64(0.74)), 'sharp ica': (2, np.float64(0.19), np.float64(0.03)), 'sharp eog': (1, np.float64(0.19), np.float64(0.03)), 'sharp either': (2, np.float64(0.19), np.float64(0.03))} [23, 72]
sub-006 {'none': (0, np.float64(0.46), np.float64(0.82)), 'ica': (1, np.float64(0.8), np.float64(0.89)), 'eog': (2, np.float64(0.09), np.float64(0.05)), 'either': (2, np.float64(0.09), np.float64(0.05)), 'sharp none': (0, np.float64(0.48), np.float64(0.86)), 'sharp i
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/dev/warm.py <<'E'
import sys,time; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, numpy as np
from picard import picard
from threadpoolctl import threadpool_limits
sub=sys.argv[1]
def fit(x,start=None,step=4,tol=1e-3):
    y=x[:,::step].astype(float); y-=y.mean(1,keepdims=True)
    val,vec=np.linalg.eigh(y@y.T/y.shape[1]); sph=(vec/np.sqrt(val))@vec.T
    w0=np.eye(len(y)) if start is None else start@np.linalg.inv(sph)
    t=time.time(); _,w,_,n=picard(sph@y,ortho=False,extended=True,whiten=False,centering=False,w_init=w0,max_iter=300,tol=tol,return_n_iter=True)
    return w@sph,n,time.time()-t
with threadpool_limits(1):
    f=fe.snapshot(); d,ev,*_=fe.load_set(f,sub)
    b=np.round(ev.latency[ev.type.astype(str)=="boundary"].astype(float)-.5).astype(int).tolist()
    s=fe.bandpass_sharp(d,b)[fe.EEG70]; a=fe.bandpass(d,b)[fe.EEG70]
    u,n,t=fit(s); print(sub,"sharp cold",n,round(t,1))
    v,n,t=fit(a,u); c,n2,t2=fit(a); print(sub,"default warm",n,round(t,1),"cold",n2,round(t2,1))
    act=lambda w:w@(a[:,::3]-a[:,::3].mean(1,keepdims=True))
    C=np.abs(np.corrcoef(np.vstack([act(v),act(c)]))[:70,70:]); print(sub,"best match warm/cold", np.sort(C.max(1)).round(3)[[0,5,10,35,69]])
E
for s in sub-006 sub-002 sub-013; do $TMPDIR/dev/venv/bin/python $TMPDIR/dev/warm.py $s & done; wait
```

```
Fri Jan  1 00:18:02 UTC 2027
sub-013 sharp cold 36 54.2
sub-013 default warm 12 15.0 cold 45 64.9
sub-013 best match warm/cold [0.995 0.998 0.999 1.    1.   ]
sub-006 sharp cold 46 62.4
sub-006 default warm 27 24.3 cold 48 53.8
sub-006 best match warm/cold [0.382 0.528 0.711 0.979 1.   ]
sub-002 sharp cold 81 69.4
sub-002 default warm 67 66.2 cold 53 41.2
sub-002 best match warm/cold [0.312 0.471 0.56  0.786 1.   ]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/l2.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, facerep_net as fn, numpy as np
from PIL import Image
f=fe.snapshot(); names,ims=fn.stimuli(f); W,_=fn.trained_weights()
pickle.dump((names,ims,W),open(os.environ["TMPDIR"]+"/dev/net.pkl","wb"))
m=fn.MEAN[:,None,None]; x=fn.to_input(ims)
def cnt(a,std=False):
    a=a-a.mean(0)
    if std:
        s=a.std(0); a=a[:,s>0]/s[s>0]
    g=np.zeros((450,450))
    for c in range(0,a.shape[1],100000): g+=a[:,c:c+100000]@a[:,c:c+100000].T
    return fn.n_components(np.linalg.eigvalsh(g)[::-1])
raw=x+m
def rs(how): return np.stack([np.repeat(np.asarray(Image.fromarray(i).resize((224,224),how),np.float32)[None],3,0) for i in ims])
def pad(im):
    h,w=im.shape; n=max(h,w); o=np.zeros((n,n),np.uint8); o[(n-h)//2:(n-h)//2+h,(n-w)//2:(n-w)//2+w]=im; return o
inp={"adopted":x,"BGR order":raw-m[::-1],"0-1":raw/255,"0-1 minus .5 /.5":raw/127.5-1,"mean/255":x/255,"pixel/channel standardised per image":(raw-raw.mean((1,2,3),keepdims=True))/raw.std((1,2,3),keepdims=True),
 "bicubic":rs(Image.BICUBIC)-m,"lanczos":rs(Image.LANCZOS)-m,"padded square":np.stack([np.repeat(np.asarray(Image.fromarray(pad(i)).resize((224,224),Image.BILINEAR),np.float32)[None],3,0) for i in ims])-m}
for k,v in inp.items():
    l,a,_=next(fn.layers(W,v)); print(f"{k:40s} {cnt(a)}  standardised features {cnt(a,True)}",flush=True)
U=fn.random_weights(1,"vgg"); l,a,_=next(fn.layers(U,x)); print("untrained",cnt(a),cnt(a,True)); print("images themselves",cnt(raw.reshape(450,-1)),cnt(raw.reshape(450,-1),True))
E
time $TMPDIR/dev/venv/bin/python $TMPDIR/dev/l2.py 2>&1 | grep -v -i pci
```

```
adopted                                  214  standardised features 286
BGR order                                214  standardised features 283
0-1                                      152  standardised features 311
0-1 minus .5 /.5                         213  standardised features 278
mean/255                                 214  standardised features 286
pixel/channel standardised per image     223  standardised features 286
bicubic                                  222  standardised features 291
lanczos                                  224  standardised features 293
padded square                            209  standardised features 277
untrained 249 345
images themselves 180 185

real	3m1.739s
user	9m13.850s
sys	0m14.147s
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
p='facerep_eeg.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
rep('''- the filter is EEGLAB's default (pop_eegfiltnew, Hamming windowed sinc, transition 0.1 Hz here because of the
  low edge, applied within each run): standard choice (O2).
''','''- the filter keeps what lies between 0.1 and 30 Hz and nothing else, run by run. ASSUMPTION (O2): the Methods give no
  design, only "to retain data within the 0.1 to 30 Hz range", and the authors' own epochs match this filter at every
  frequency. Variant: EEGLAB's default (pop_eegfiltnew, Hamming windowed sinc, transition 0.1 Hz here because of the
  low edge), which passes half the amplitude at 0.05 Hz; the authors' epochs do not match it below 1 Hz.
''')
rep('''  removed. ASSUMPTION (O1): the paper gives neither the algorithm nor the rule. Variants: components picked by
  their correlation with the EOG channels, no removal at all, and the authors' own epochs (OSF unhzm).''','''  removed. ASSUMPTION (O1): the paper gives neither the algorithm nor the rule. Variants: components picked by
  their correlation with the EOG channels, by either rule, no removal at all, and the authors' own epochs (OSF unhzm).''')
rep('''- cluster test: Methods, "Quantification and statistical analysis", and NeuroRA 1.1.6.4 stuff.py (M4).
''','''- cluster test: Methods, "Quantification and statistical analysis", and NeuroRA 1.1.6.4 stuff.py (M4). The Methods do
  not say whether clusters are formed anew in each permutation; the code keeps them fixed. Variant: the usual test,
  standard_cluster_test, which forms them anew and keeps each participant's time course whole.
''')
rep('''    """EEGLAB's pop_eegfiltnew(EEG, lo, hi), run by run (boundary events), with edge padding."""''','''    """EEGLAB's default, pop_eegfiltnew(EEG, lo, hi), run by run (boundary events), with edge padding. A variant (O2)."""''')
rep('''    """The second reading of the filter (O2): nothing outside lo to hi is kept, run by run (Fourier coefficients set to
    zero). The authors' own epochs match this below 1 Hz and not the default filter, whose gain is one half at 0.05 Hz
    (compared in the notebook)."""''','''    """The adopted filter (O2): nothing outside lo to hi is kept, run by run (Fourier coefficients set to zero, as
    EEGLAB's eegfiltfft does). The notebook compares it and the default filter with the authors' own epochs."""''')
rep('''def preprocess(files, sub):
    """One participant, from the recording to binned trials, under both filters (O2) and each treatment of eye artefacts
    (O1). Keys of `sets`: 'ica', 'eog', 'either', 'none', and 'sharp ica', 'sharp none' with the sharp filter."""''','''FILTERS = {"": ("ica", "eog", "either", "none"), "default ": ("ica", "none")}


def preprocess(files, sub, keep=FILTERS):
    """One participant, from the recording to binned trials, under both filters (O2) and each treatment of eye artefacts
    (O1). Keys of `sets`: 'ica', 'eog', 'either', 'none', and 'default ica', 'default none' with the default filter.
    keep: the treatments to return for each filter."""''')
rep('''for name, fn in (("", bandpass), ("sharp ", bandpass_sharp)):
            filt = fn(data, bounds)''','''for name, kept in keep.items():
            filt = (bandpass if name else bandpass_sharp)(data, bounds)''')
rep('''for k in ("ica", "eog", "either", "none") if not name else ("ica", "none"):''','''for k in kept:''')
rep('''def preprocess_all(files, workers=4):''','''def preprocess_all(files, keep=FILTERS, workers=4):''')
rep('''[(files, s) for s in SUBJECTS]''','''[(files, s, keep) for s in SUBJECTS]''')
a=s.index('def standard_cluster_test'); b=s.index('def intervals(mask)')
s=s[:a]+'''@nb.njit(parallel=True)
def _null_clusters(maps, crit):
    """Largest sum of values over a cluster of neighbouring cells above crit, for each map (maps x rows x columns)."""
    out = np.zeros(len(maps))
    for q in nb.prange(len(maps)):
        m = maps[q]
        nr, nc = m.shape
        todo = m > crit
        stack = np.empty((nr * nc, 2), np.int32)
        best = 0.0
        for r in range(nr):
            for c in range(nc):
                if todo[r, c]:
                    todo[r, c] = False
                    stack[0, 0], stack[0, 1] = r, c
                    k, total = 1, 0.0
                    while k:
                        k -= 1
                        i, j = stack[k, 0], stack[k, 1]
                        total += m[i, j]
                        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            a, b = i + di, j + dj
                            if 0 <= a < nr and 0 <= b < nc and todo[a, b]:
                                todo[a, b] = False
                                stack[k, 0], stack[k, 1] = a, b
                                k += 1
                    best = max(best, total)
        out[q] = best
    return out


def standard_cluster_test(x, level, p, seed, n_perm=5000, cluster_p=0.05, min_size=None):
    """The usual cluster test, a variant of M4: a participant's whole time course (or matrix) changes sign, and clusters
    are formed anew in each permutation. One-sided, with the same thresholds and smallest sizes as cluster_test."""
    shape = x.shape[1:]
    if min_size is None:
        min_size = 2 if len(shape) == 1 else 4
    d = x.reshape(len(x), -1).astype(float) - level
    n = len(d)
    crit = stats.t.isf(p, n - 1)

    def tval(m, s2):
        return m / np.sqrt(np.maximum(s2 - m * m, 1e-30) / (n - 1))

    s2 = (d ** 2).mean(0)
    signs = np.random.default_rng(seed).choice([-1.0, 1.0], size=(n_perm, n))
    grid = (1, shape[0]) if len(shape) == 1 else shape
    null = np.concatenate([_null_clusters(tval(signs[b:b + 500] @ d / n, s2).reshape(-1, *grid), crit)
                           for b in range(0, n_perm, 500)])
    t = tval(d.mean(0), s2).reshape(shape)
    lab, k = ndimage.label(t > crit)
    mask = np.zeros(shape, bool)
    for c in range(1, k + 1):
        on = lab == c
        if on.sum() >= min_size and (null >= t[on].sum()).mean() <= cluster_p:
            mask |= on
    return mask


'''+s[b:]
rep('''    Returns the significant mask and a list of (cells, sum of t, cluster p)."""
''','''    Returns the significant mask and a list of (cells, sum of t, cluster p). Values that are not numbers are refused: a
    comparison with them would be false everywhere and read as no cluster."""
    assert np.isfinite(x).all(), "undefined values"
''')
open(p,'w').write(s)

p='facerep_net.py'; s=open(p).read()
rep('''- PCA to over 95% of the variance''','''- PCA to over 95% of the variance''')
rep('''"RSA between EEG and DCNNs" (M6, M7).
"""''','''"RSA between EEG and DCNNs" (M6, M7).
  The Methods mention no scaling of the nodes before the PCA, and none is adopted. Variant "O7d": each node divided by
  its standard deviation over the vectors, a common step before scikit-learn's PCA, with which layer 2 keeps a number
  of components within tolerance of the paper's 307.
"""''')
rep('''    scores = g[:, fit] @ (vec[:, :k] / np.sqrt(val[:k]))
    return 1 - np.corrcoef(scores), k''','''    if k < 2:           # vectors of one number have no correlation: the RDM is undefined
        return np.full((n, n), np.nan), k
    scores = g[:, fit] @ (vec[:, :k] / np.sqrt(val[:k]))
    return 1 - np.corrcoef(scores), k''')
rep('''def model_grams(x, r, active, wanted, chunk=25000):
    """Inner products of the 1350 vectors (450 new, 450 immediate, 450 delayed), about the mean of the new ones, for
    each (model, options) in wanted. The nodes are taken in chunks, which are summed."""''','''def model_grams(x, r, active, wanted, chunk=25000):
    """Inner products of the 1350 vectors (450 new, 450 immediate, 450 delayed), about the mean of the new ones, for
    each (model, options) in wanted. The nodes are taken in chunks, which are summed. Option `scaled` (O7d): each node
    is first centred and divided by its standard deviation over the 1350 vectors; constant nodes are left out."""''')
rep('''        for model, kw in wanted:
            p = np.concatenate([xc] + [modify(xs, rs, active, n_all, model, s, **kw) - mean[a:b] for s in (0.5, 0.05)])
''','''        for model, kw in wanted:
            kw = dict(kw)
            scaled = kw.pop("scaled", False)
            p = np.concatenate([xc] + [modify(xs, rs, active, n_all, model, s, **kw) - mean[a:b] for s in (0.5, 0.05)])
            if scaled:
                p -= p.mean(0)
                sd = p.std(0)
                p = p[:, sd > 0] / sd[sd > 0]
''')
rep('''    ("O7b PCA on new", {}),
''','''    ("O7b PCA on new", {}),
    ("O7d nodes standardised", dict(scaled=True)),
''')
rep('''for n in ("main", "O7b PCA on new", "O5b''','''for n in ("main", "O7b PCA on new", "O7d nodes standardised", "O5b''')
rep('''    """{(model, reading): 9 x 9 RDM} for one layer of one network, with the 450 x 450 RDM and component counts."""
    out, comps = {}, {}''','''    """{(model, reading): 9 x 9 RDM} for one layer of one network, component counts, the 450 x 450 RDM, and every fifth
    row and column of each 1350 x 1350 RDM named in SHOWN, sorted as in Figure S3 (face type, then presentation)."""
    out, comps, shown = {}, {}, {}''')
rep('''            comps[m, name] = k
        rdm450''','''            comps[m, name] = k
            if name in SHOWN:
                shown[m, name] = d[np.ix_(SORTED, SORTED)].astype(np.float32)
        rdm450''')
rep('''    return out, comps, first


''','''    return out, comps, first, shown


''')
rep('''MODELS = ["fatigue", "sharpening"]
''','''MODELS = ["fatigue", "sharpening"]
SHOWN = ("main", "O5b coefficient 0.9", "O8 other rank, layer 16")
SORTED = np.concatenate([np.arange(0, 150, 5) + 150 * f + 450 * p for f in range(3) for p in range(3)])
''')
rep('''    """All even layers of one network. Returns {(layer, mode, model, reading): 9 x 9}, component counts and the kept
    450 x 450 RDMs.''','''    """All even layers of one network. Returns {(layer, mode, model, reading): 9 x 9}, component counts, the kept
    450 x 450 RDMs and, for the same layers as the first, the thinned 1350 x 1350 ones.''')
rep('''    rdms, comps, big = {}, {}, {}''','''    rdms, comps, big, thin = {}, {}, {}, {}''')
rep('''        o, c, r = layer_rdms(l, a, readings, pre)''','''        o, c, r, t = layer_rdms(l, a, readings, pre)
        thin.update({(l, mode, *k): v for k, v in t.items()})''')
rep('''    return rdms, comps, big
''','''    return rdms, comps, big, thin
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/prep2.py <<'E'
# rename cached keys: sharp -> adopted, old default -> 'default '
import pickle,os
D=os.environ["TMPDIR"]+"/dev/"; S,A=pickle.load(open(D+"eeg.pkl","rb"))
for r in S:
    s=r["sets"]; r["sets"]={"ica":s["sharp ica"],"none":s["sharp none"],"default ica":s["ica"],"default none":s["none"]}
    r["info"]={"":r["info"]["sharp "],"default ":r["info"][""]}; r["filt_examples"]={"":r["filt_examples"]["sharp "],"default ":r["filt_examples"][""]}
pickle.dump((S,A),open(D+"eeg2.pkl","wb"))
E
$TMPDIR/dev/venv/bin/python $TMPDIR/dev/prep2.py; rm $TMPDIR/dev/eeg.pkl; ls -la $TMPDIR/dev/*.pkl; date -u
```

```
Fri Jan  1 00:25:20 UTC 2027
-rw-r--r-- 1 runner runner   38880473 Jan  1 00:15 /tmp/claude-1001/dev/acc.pkl
-rw-r--r-- 1 runner runner 2785405660 Jan  1 00:25 /tmp/claude-1001/dev/eeg2.pkl
-rw-r--r-- 1 runner runner  589375783 Jan  1 00:21 /tmp/claude-1001/dev/net.pkl
Fri Jan  1 00:25:31 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && cat > ed2.py <<'E'
import nbformat
P='entries/lu-2023/reproduce_lu_2023_fig2.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
C[12].source='''rows = []
for r in subjects:
    i = r["info"][""]
    e = i["eye"]
    rows.append([r["sub"], len(e["ica"]), i["prob"][e["ica"], 2].round(2), np.sort(i["prob"][:, 2])[::-1][len(e["ica"])].round(2),
                 len(e["eog"]), i["r_eog"].max(1)[e["eog"]].round(2), len(e["either"]), i["n_iter"],
                 *[f"{i['left'][k][0]:.2f} ({i['left'][k][1]:.2f})" for k in ("none", "ica", "eog", "either")]])
print(pd.DataFrame(rows, columns=["sub", "eye comps", "ICLabel p", "next p", "by EOG", "|r| with EOG", "either", "ICA steps",
                                  "VEOG left: none", "ICLabel", "EOG rule", "either rule"]).to_string(index=False))
print("VEOG left: largest |r| of the first four channels with the vertical EOG, and in brackets the largest slope on it (microvolts per microvolt).")
over = {k: [r["sub"] for r in subjects if r["info"][""]["left"][k][0] >= 0.4] for k in ("none", "ica", "eog", "either")}
print("participants with |r| of 0.4 or more:", {k: len(v) for k, v in over.items()}, "; with the adopted rule:", over["ica"])'''
C[13].source='''authors = fe.authors_all()
f_ax = np.fft.rfftfreq(500, 1 / 250)
band = (f_ax >= 1) & (f_ax <= 28)
window = np.hanning(500)
rank = lambda y: int((np.linalg.eigvalsh(np.cov(y.transpose(1, 0, 2).reshape(70, -1).astype(float))) > 1e-3).sum())
frontal = lambda y: ((y[:, :4] - y[:, :4].mean(2, keepdims=True)) ** 2).mean()
rows, slow = [], []
for r, (x, lab, full) in zip(subjects, authors):
    full = full.astype(float)
    A = np.fft.rfft(full * window)[..., band]
    for name in ("", "default "):
        mine = r["filt_examples"][name].astype(float)
        B = np.fft.rfft(mine * window)[..., band]
        gain = lambda ch: np.abs((A[:, ch] * B[:, ch].conj()).sum()) / (np.abs(B[:, ch]) ** 2).sum()
        a, b = full.mean(2).ravel(), mine.mean(2).ravel()
        slow.append([r["sub"], name or "sharp", np.corrcoef(a, b)[0, 1], (a @ b) / (b @ b), (full - mine).std() / full.std()])
        if not name:
            rows.append([r["sub"], np.array_equal(np.bincount(lab), np.bincount(r["labels"])), gain(slice(0, 4)), gain(slice(4, 70)),
                         np.corrcoef(np.r_[A.real.ravel(), A.imag.ravel()], np.r_[B.real.ravel(), B.imag.ravel()])[0, 1],
                         frontal(x) / frontal(r["sets"]["none"]), frontal(r["sets"]["ica"]) / frontal(r["sets"]["none"]),
                         rank(x), rank(r["sets"]["ica"]), 70 - len(r["info"][""]["eye"]["ica"])])
check = pd.DataFrame(rows, columns=["sub", "same trial counts", "gain frontal", "gain other", "r, 1-28 Hz",
                                    "frontal power, authors/no ICA", "frontal power, ICA/no ICA", "rank, authors", "rank, ICA", "expected with ICA"])
print("The authors' epochs (immediate repeats of familiar faces) against this dataset, sharp filter, no component removed:")
print(check.round(4).to_string(index=False))
slow = pd.DataFrame(slow, columns=["sub", "filter", "r of epoch means", "gain of epoch means", "sd of the difference / sd"]).set_index(["sub", "filter"]).unstack()
print("\\nBelow 1 Hz: the mean of each epoch and channel, and the whole signal, under the two filters (O2):")
print(slow.round(3).to_string())
print(slow.agg(["min", "median", "max"]).round(3).to_string())
for r in subjects:
    r.pop("filt_examples")
authors = [(x, lab) for x, lab, _ in authors]'''
rep(16,'for k in ("ica", "eog", "none")}','for k in ("ica", "eog", "either", "none", "default ica", "default none")}').__class__
rep(16,'r[k], r["labels"]','r["sets"][k], r["labels"]')
rep(16,'for k in ("eog", "none", "authors"):','for k in ("eog", "either", "none", "authors", "default ica", "default none"):')
a=C[19].source.index('READ = {'); b=C[19].source.index('FORMAL = [')
C[19].source=C[19].source[:a]+'''READ = {  # name: (accuracies, run, smoothed, cluster level, permutations, cluster test)
    "adopted": ("ica", 0, True, 0.05, 5000, "code"), **{f"seed {r + 1}": ("ica", r, True, 0.05, 5000, "code") for r in range(1, 5)},
    "O1b authors' epochs": ("authors", 0, True, 0.05, 5000, "code"), "O2b default filter": ("default ica", 0, True, 0.05, 5000, "code"),
    "O3b not smoothed": ("ica", 0, False, 0.05, 5000, "code"), "O4b cluster 0.01": ("ica", 0, True, 0.01, 5000, "code"),
    "O1b and O3b": ("authors", 0, False, 0.05, 5000, "code"), "usual cluster test": ("ica", 0, True, 0.05, 5000, "usual"),
    "O2b, usual test": ("default ica", 0, True, 0.05, 5000, "usual"),
    "EOG rule": ("eog", 0, True, 0.05, 5000, "code"), "either rule": ("either", 0, True, 0.05, 5000, "code"),
    "no ICA": ("none", 0, True, 0.05, 5000, "code"), "no ICA, default filter": ("default none", 0, True, 0.05, 5000, "code"),
    "V1 ten iterations": ("ten", 0, True, 0.05, 5000, "code"), "V2 tolerance 1e-4": ("tol", 0, True, 0.05, 5000, "code"),
    "V3 1000 permutations": ("ica", 0, True, 0.05, 1000, "code")}
'''+C[19].source[b:]
rep(19,'''FORMAL = ["adopted", "O1b authors' epochs", "O3b not smoothed", "O4b cluster 0.01", "O1b and O3b"]''','''FORMAL = list(READ)[:1] + list(READ)[5:12]      # the readings the paper's text allows; the rest are variants''')
rep(19,'k, run, sm, _, _ = READ[reading]','k, run, sm, *_ = READ[reading]')
rep(19,'''masks, usual = {}, {}
for rd, (k, run, sm, cp, n_perm) in READ.items():''','''masks = {}
for rd, (k, run, sm, cp, n_perm, kind) in READ.items():''')
rep(19,'''        masks[rd, t] = fe.cluster_test(x, level, 0.01, fe.test_seed(claim, g, run), n_perm, cp)[0]
        if rd == "adopted":
            usual[t] = fe.standard_cluster_test(x, level, 0.01, fe.test_seed(claim, g + 5, run))
''','''        if kind == "code":
            masks[rd, t] = fe.cluster_test(x, level, 0.01, fe.test_seed(claim, g, run), n_perm, cp)[0]
        else:
            masks[rd, t] = fe.standard_cluster_test(x, level, 0.01, fe.test_seed(claim, g + 5, run), n_perm, cp)
''')
rep(19,'''        print("   usual cluster test (whole time courses change sign, clusters formed anew):", fe.intervals(usual[t]))
''','')
a=C[19].source.index('    print("\\nadopted:", judge'); b=C[19].source.index('print("Largest cluster p')
C[19].source=C[19].source[:a]+'''    agreement({rd: judge(rd, claim) for rd in READ})


def agreement(o):
    """Which seeds and which readings give another outcome than the adopted one."""
    a = o["adopted"]
    seeds = list(READ)[:5]
    print("\\nadopted:", a, "; five seeds:", [o[r] for r in seeds])
    print("other outcome under these seeds:", {r: o[r] for r in seeds if o[r] != a} or "none",
          "; under these readings of the open details:", {r: o[r] for r in FORMAL if o[r] != a} or "none",
          "; under these variants:", {r: o[r] for r in READ if r not in FORMAL and r not in seeds and o[r] != a} or "none")


'''+C[19].source[b:]
rep(51,'for rd, (k, run, sm, cp, n_perm) in READ.items():','for rd, (k, run, sm, cp, n_perm, kind) in READ.items():')
rep(51,'''            mask = fe.cluster_test(x, 0.5, 0.01, fe.test_seed(CT_CLAIM, 3 * i + j, run), n_perm, cp)[0]
''','''            seed = fe.test_seed(CT_CLAIM, 3 * i + j + (0 if kind == "code" else 20), run)
            mask = fe.cluster_test(x, 0.5, 0.01, seed, n_perm, cp)[0] if kind == "code" else fe.standard_cluster_test(x, 0.5, 0.01, seed, n_perm, cp)
''')
C[51].source+='''
    agreement({rd: judge2b(rd, claim)[0] for rd in READ})'''
rep(63,'''    rows.append([rd, fe''','''    dim[rd] = fe.n_of(sum(c[f"{f}N-{f}D"] < c[f"{f}N-{f}I"] for f in FACES), 3)
    rows.append([rd, fe''')
rep(63,'rows = []','rows, dim = [], {}')
C[63].source+='\nagreement(dim)'
# new cells after the clock check (18)
md=nbformat.v4.new_markdown_cell('''### What the decoding gives when there is nothing to decode

The code balances the two conditions and then splits the averaged trials at random, without keeping the balance in the
training and test sets. A training set with more trials of one condition then leaves more of the other in the test set.
The cell below decodes data with no effect, the recordings with the labels of the two conditions shuffled.''')
cc=nbformat.v4.new_code_cell('''rng_b = np.random.default_rng(fe.test_seed("fig2a-new-immediate-faces", 30))
null_sets = []
for x, lab in sets["ica"]:
    lab = lab.copy()
    for a, b in ((0, 1), (4, 5)):                   # FN with FI, UI with UD
        on = np.flatnonzero((lab == a) | (lab == b))
        lab[on] = rng_b.permutation(lab[on])
    null_sets.append((x, lab))
chance = np.einsum("sptt->spt", fe.decode(null_sets, [(0, 1), (4, 5)], [fe.test_seed("fig2a-new-immediate-faces", 31), fe.test_seed("fig2a-new-immediate-faces", 32)])[0])
for k, name in enumerate(("FN against FI, labels shuffled", "UI against UD, labels shuffled")):
    m = chance[:, k].mean(1)
    print(f"{name}: mean accuracy {m.mean():.3f}, sd over participants {m.std(ddof=1):.3f}, below 0.5 in {(m < 0.5).sum()} of 18")
before = {p: float(np.einsum("sptt->spt", acc["ica", 0])[:, k, :25].mean().round(3)) for k, p in enumerate(f"{a}-{b}" for a, b in pairs)}
print("real labels, mean accuracy before the image appears (-500 to 0 ms):", before)''')
cc.metadata['tags']=['finding-decoding-bias']
C[18].source=C[18].source
C.insert(18,cc); C.insert(18,md)
nbformat.write(nb,P)
E
venv/bin/python ed2.py
cat > runnb.py <<'E'
import sys,os,pickle,nbformat,time,matplotlib; matplotlib.use("Agg")
E='entries/lu-2023/'; sys.path.insert(0,E); D=os.environ["TMPDIR"]+"/dev/"
import facerep_eeg as fe, facerep_net as fn, matplotlib.pyplot as plt
w=sys.argv[1]; stop=int(sys.argv[2]) if len(sys.argv)>2 else 999
S,A=pickle.load(open(D+"eeg2.pkl","rb"))
for r in S:
    for k in ("eog","either"): r["sets"].setdefault(k,r["sets"]["ica"])
fe.preprocess_all=lambda *a,**k:S; fe.authors_all=lambda full=True:A
n=[0]
def show():
    n[0]+=1; plt.savefig(D+f"{w}_{n[0]}.png",dpi=60); plt.close("all")
plt.show=show
g={}
nb=nbformat.read(E+f"reproduce_lu_2023_{w}.ipynb",4); T=time.time()
for i,c in enumerate(nb.cells[:stop]):
    if c.cell_type=="code":
        t=time.time(); print(f"\n=== [{i}] {c.metadata.get('tags','')}",flush=True); exec(compile(c.source,f"cell{i}","exec"),g); print(f"   ({time.time()-t:.0f}s)",flush=True)
print("total",time.time()-T)
E
time venv/bin/python runnb.py fig2 > fig2.log 2>&1; tail -3 fig2.log; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/ed2.py", line 1, in <module>
    import nbformat
ModuleNotFoundError: No module named 'nbformat'

real	0m0.032s
user	0m0.028s
sys	0m0.004s
    import sys,os,pickle,nbformat,time,matplotlib; matplotlib.use("Agg")
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'nbformat'
Fri Jan  1 00:26:15 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && uv pip install --quiet --python venv/bin/python nbformat && venv/bin/python ed2.py && (time venv/bin/python runnb.py fig2 > fig2.log 2>&1); tail -3 fig2.log; date -u
```

```
real	7m43.820s
user	24m18.185s
sys	0m4.831s
other outcome under these seeds: none ; under these readings of the open details: none ; under these variants: none
   (0s)
total 459.9843339920044
Fri Jan  1 00:34:02 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && python3 - <<'E'
s=open('fig2.log').read()
import re
parts=re.split(r'\n(?==== \[)',s)
for p in parts:
    n=int(re.search(r'=== \[(\d+)\]',p).group(1)) if p.startswith('===') else -1
    if n>=12: print(p)
E
cd - >/dev/null
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/barcrecpf.txt

Preview (first 2KB):
=== [12] ['sanity']
    sub  eye comps    ICLabel p  next p  by EOG |r| with EOG  either  ICA steps VEOG left: none     ICLabel    EOG rule either rule
sub-002          2 [0.93, 0.93]    0.78       1       [0.85]       2         81     0.99 (0.66) 0.49 (0.16) 0.53 (0.18) 0.49 (0.16)
sub-003          2 [0.98, 0.93]    0.60       1       [0.94]       2         45     0.92 (0.69) 0.12 (0.06) 0.15 (0.07) 0.12 (0.06)
sub-004          1       [0.96]    0.85       2  [0.76, 0.9]       2         39     0.98 (0.72) 0.41 (0.15) 0.25 (0.05) 0.25 (0.05)
sub-005          2  [1.0, 0.97]    0.29       1       [0.98]       2         72     0.99 (0.74) 0.19 (0.03) 0.19 (0.03) 0.19 (0.03)
sub-006          1       [0.97]    0.65       2 [0.79, 0.91]       2         46     0.48 (0.86) 0.85 (0.93) 0.10 (0.05) 0.10 (0.05)
sub-007          2 [0.99, 0.97]    0.05       2  [0.8, 0.62]       2         38     0.70 (0.57) 0.09 (0.04) 0.09 (0.04) 0.09 (0.04)
sub-008          2  [0.97, 0.9]    0.90       2 [0.93, 0.65]       3         56     0.92 (0.70) 0.13 (0.09) 0.13 (0.09) 0.13 (0.09)
sub-009          2  [0.99, 1.0]    0.87       2 [0.86, 0.84]       2         43     0.98 (0.87) 0.49 (0.23) 0.49 (0.23) 0.49 (0.23)
sub-010          1       [0.98]    0.67       1       [0.64]       2         22     0.39 (0.16) 0.33 (0.12) 0.39 (0.16) 0.33 (0.12)
sub-011          1       [0.98]    0.13       2 [0.87, 0.64]       2         32     0.94 (0.80) 0.43 (0.27) 0.43 (0.27) 0.43 (0.27)
sub-012          2  [1.0, 0.98]    0.10       2 [0.69, 0.99]       2         32     0.98 (0.75) 0.05 (0.01) 0.05 (0.01) 0.05 (0.01)
sub-013          2 [0.98, 0.99]    0.77       2   [0.9, 0.8]       2         36     0.95 (0.69) 0.35 (0.11) 0.35 (0.11) 0.35 (0.11)
sub-014          1       [0.99
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ed4.py <<'E'
import nbformat
P='entries/lu-2023/reproduce_lu_2023_fig4.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
rep(1,'subjects = fe.preprocess_all(files)','subjects = fe.preprocess_all(files, {"": ("ica",), "default ": ("ica",)})')
rep(1,'sets = {"ica": [(r["ica"], r["labels"]) for r in subjects]}','sets = {k: [(r["sets"][k], r["labels"]) for r in subjects] for k in ("ica", "default ica")}')
rep(1,'eyes = [len(r["eye"]) for r in subjects]','eyes = [len(r["info"][""]["eye"]["ica"]) for r in subjects]')
# layer 2: more inputs, and standardised nodes
rep(5,'''    "with the coloured border"''','''    "0 to 1, no mean removed": lambda: (x_in + mean3) / 255,
    "port's means in the other order": lambda: x_in + mean3 - mean3[::-1],
    "with the coloured border"''')
rep(5,'''    return fn.n_components(e), np.cumsum(e)[306] / e.sum()
''','''    return fn.n_components(e), np.cumsum(e)[306] / e.sum()


def scaled(a):
    sd = a.std(0)
    return a[:, sd > 0] / sd[sd > 0]
''')
rep(5,'''    print(f"{name:36s} {a.shape} components {count(a)[0]}; share of variance in the first 307: {count(a)[1]:.4f}")
''','''    k, share = count(a)
    print(f"{name:36s} {a.shape} components {k}; share of variance in the first 307: {share:.4f}; with each node standardised first {count(scaled(a))[0]}")
''')
rep(8,'''for run in range(5):
    a, ten''','''for run in range(5):
    a, ten''')
rep(8,'''s = fe.smooth2d(fe.decode(sets["authors"], fe.PAIRS, [fe.decoding_seed((fe.CONDITIONS[i], fe.CONDITIONS[j])) for i, j in fe.PAIRS])[0])
diag["authors", 0], full16["authors", 0] = np.einsum("sptt->stp", s), s.astype(np.float32)
''','''for k in ("authors", "default ica"):
    s = fe.smooth2d(fe.decode(sets[k], fe.PAIRS, [fe.decoding_seed((fe.CONDITIONS[i], fe.CONDITIONS[j])) for i, j in fe.PAIRS])[0])
    diag[k, 0], full16[k, 0] = np.einsum("sptt->stp", s), s.astype(np.float32)
''')
rep(10,'face, face_k, face_rdm = fn','face, face_k, face_rdm, face_thin = fn')
rep(10,'untrained["vgg", run], un_k[run], big = fn','untrained["vgg", run], un_k["vgg", run], big, thin = fn')
rep(10,'        un_rdm = big\n','        un_rdm, un_thin = big, thin\n')
rep(10,'untrained["layer", 0], _, _ = fn','untrained["layer", 0], un_k["layer", 0], _, _ = fn')
C[10].source+='''
print("\\nUntrained networks, components kept for the 1350 vectors (fatigue, sharpening), and condition-level RDMs with undefined cells:")
rows = []
for (init, run), k in un_k.items():
    for mode in ("plain", "dropout"):
        ls = [l for l in fn.LAYERS if (l, mode, "450") in k]
        bad = [f"{m} {l}" for l in ls for m in fn.MODELS if np.isnan(untrained[init, run][l, mode, m, "main"]).any()]
        rows.append([init, run + 1, mode, *["" if l not in ls else f"{k[l, mode, ('fatigue', 'main')]}, {k[l, mode, ('sharpening', 'main')]}" for l in fn.LAYERS], "; ".join(bad) or "none"])
print(pd.DataFrame(rows, columns=["initialisation", "seed", "mode", *[f"layer {l}" for l in fn.LAYERS], "undefined"]).to_string(index=False))'''
# RDM figure, new cell after 13
fig=nbformat.v4.new_code_cell('''from matplotlib.colors import ListedColormap
rows = [("VGG-Face, fatigue", face_thin, "fatigue", "main"), ("VGG-Face, fatigue, O5b", face_thin, "fatigue", "O5b coefficient 0.9"),
        ("VGG-Face, sharpening", face_thin, "sharpening", "main"), ("untrained, fatigue", un_thin, "fatigue", "main"),
        ("untrained, sharpening", un_thin, "sharpening", "main")]
fig, axes = plt.subplots(len(rows), 8, figsize=(15, 9.8), layout="constrained")
for axs, (title, thin, m, rd) in zip(axes, rows):
    for ax, l in zip(axs, fn.LAYERS):
        d = thin[l, "dropout" if thin is un_thin and l >= 14 else "plain", m, rd]
        im = ax.imshow(pct(d), cmap=blues, vmin=0, vmax=1)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(f"layer {l}", fontsize=8)
    axs[0].set_ylabel(title, fontsize=8)
fig.colorbar(im, ax=axes, label="Dissimilarity (percentile)", shrink=0.5)
plt.show()
fig, axes = plt.subplots(1, 4, figsize=(12, 3.3), layout="constrained")
for ax, (title, thin, mode, rd) in zip(axes, (("VGG-Face, absolute ranking", face_thin, "plain", "main"), ("VGG-Face, signed ranking", face_thin, "plain", "O8 other rank, layer 16"),
                                              ("untrained, absolute ranking", un_thin, "dropout", "main"), ("untrained, signed ranking", un_thin, "dropout", "O8 other rank, layer 16"))):
    im = ax.imshow(pct(thin[16, mode, "sharpening", rd]), cmap=blues, vmin=0, vmax=1)
    ax.set_title(f"Sharpening, layer 16\\n{title}", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
fig.colorbar(im, ax=axes, label="Dissimilarity (percentile)", shrink=0.8)
plt.show()


def blocks(thin, l, mode, m, rd):
    """Mean percentile of the dissimilarity: immediate against immediate across face types, and immediate against new or delayed."""
    p, c = pct(thin[l, mode, m, rd]), np.repeat(np.arange(9), 30)
    f, t = c // 3, c % 3
    return [p[np.ix_(t == 1, t == 1)][f[t == 1][:, None] != f[t == 1][None]].mean(), p[np.ix_(t == 1, t != 1)].mean()]


print("Mean percentile of dissimilarity, immediate conditions of different face types with each other / immediate with new or delayed:")
table_ = {title: {f"layer {l}": "{:.2f} / {:.2f}".format(*blocks(thin, l, "dropout" if thin is un_thin and l >= 14 else "plain", m, rd)) for l in fn.LAYERS} for title, thin, m, rd in rows}
for title, thin, mode in (("VGG-Face, sharpening, signed", face_thin, "plain"), ("untrained, sharpening, signed", un_thin, "dropout")):
    table_[title] = {"layer 16": "{:.2f} / {:.2f}".format(*blocks(thin, 16, mode, "sharpening", "O8 other rank, layer 16"))}
print(pd.DataFrame(table_).T.fillna("").to_string())''')
fm=nbformat.v4.new_markdown_cell("RDMPLACE")
# similarity
rep(15,'''        "O1b authors' epochs": dict(eeg="authors"),''','''        "O1b authors' epochs": dict(eeg="authors"), "O2b default filter": dict(eeg="default ica"),''')
rep(15,'''"O7b PCA on new": dict(rd="O7b PCA on new"),''','''"O7b PCA on new": dict(rd="O7b PCA on new"), "O7d nodes standardised": dict(rd="O7d nodes standardised"),''')
rep(15,'''"V4 t-test, smoothed": dict(smooth=True, test="t")}''','''"V4 t-test, smoothed": dict(smooth=True, test="t"), "usual cluster test": dict(test="usual"), "O7d, usual test": dict(rd="O7d nodes standardised", test="usual")}''')
rep(15,'''FORMAL = [r for r in READ if r == "adopted" or r.startswith("O")]''','''FORMAL = [r for r in READ if r == "adopted" or r.startswith("O") or r == "usual cluster test"]''')
rep(15,'''def sig(layer, model, **change):
    o = {**AD, **change}''','''def sig(layer, model, **change):
    """The significant bins, or None where the similarity is undefined (an RDM from a single component)."""
    o = {**AD, **change}''')
rep(15,'''    m = np.zeros(100, bool)
''','''    if not np.isfinite(v[:, 25:]).all():
        return None
    m = np.zeros(100, bool)
''')
rep(15,'''        m[25:] = fe.cluster_test(v[:, 25:], 0, 0.05, fe.test_seed(claim, fn.LAYERS.index(layer), o["run"]), o["n_perm"])[0]
''','''        k = fn.LAYERS.index(layer)
        m[25:] = (fe.cluster_test(v[:, 25:], 0, 0.05, fe.test_seed(claim, k, o["run"]), o["n_perm"])[0] if o["test"] == "cluster"
                  else fe.standard_cluster_test(v[:, 25:], 0, 0.05, fe.test_seed(claim, 20 + k, o["run"]), o["n_perm"]))
''')
rep(15,'IV = {k: fe.intervals(v) for k, v in MASK.items()}','UNDEFINED = "undefined"\nspans = lambda m: UNDEFINED if m is None else fe.intervals(m)\nIV = {k: spans(v) for k, v in MASK.items()}')
rep(15,'''        usual = fe.intervals(np.r_[np.zeros(25, bool), fe.standard_cluster_test(v[:, 25:], 0, 0.05, fe.test_seed(OWNER.get((m, l), "fig4a-sharpening-almost-none"), 20 + l))])
''','''        usual = IV["usual cluster test", m, l]
''')
C[15].source+='''
print("\\nReadings with undefined similarity:", sorted({f"{rd}, {m}, layer {l}" for (rd, m, l), v in MASK.items() if v is None}))
print("\\nMean valid similarity (adopted), by part of the epoch:")
parts = {"100 to 500 ms": (100, 500), "500 to 1000 ms": (500, 1000), "600 to 860 ms": (600, 860), "1000 to 1500 ms": (1000, 1500)}
print(pd.DataFrame({(m, n): [valid(l, m)[0][:, (fe.BIN_START >= a) & (fe.BIN_START < b)].mean() for l in fn.LAYERS] for m in fn.MODELS for n, (a, b) in parts.items()}, index=[f"layer {l}" for l in fn.LAYERS]).round(3).to_string())'''
rep(17,'''    rows = [[rd, judge(rd)''','''    def settled(rd):            # a reading whose similarity is undefined at a layer the claim needs gives no outcome
        return UNDEFINED if any(IV[rd, model, l] == UNDEFINED for l in layers) else judge(rd)

    rows = [[rd, settled(rd)''')
rep(17,'''    o = {rd: judge(rd) for rd in READ}
    print("\\nadopted:", o["adopted"], "; five seeds:", list(o.values())[:5], "; outcomes over the formal readings:",
          {k: [r for r in FORMAL if o[r] == k] for k in fe.ORDER if k in [o[r] for r in FORMAL]})
''','''    agreement({rd: settled(rd) for rd in READ})
''')
C[17].source='''def agreement(o):
    """Which seeds and which readings give another outcome than the adopted one."""
    a, seeds = o["adopted"], list(READ)[:5]
    print("\\nadopted:", a, "; five seeds:", [o[r] for r in seeds])
    print("other outcome under these readings of the open details:", {r: o[r] for r in FORMAL if r in o and o[r] != a} or "none",
          "; under these variants:", {r: o[r] for r in o if r not in FORMAL and r not in seeds and o[r] != a} or "none")


'''+C[17].source
rep(34,'''[bool(fe.intervals(SIGNED[rd])) if signed else''','''[bool(spans(SIGNED[rd])) if signed else''')
rep(34,'{rd: fe.intervals(SIGNED[rd]) for rd in READ}','{rd: spans(SIGNED[rd]) for rd in READ}')
rep(37,'''        mask = fe.cluster_test(v, 0, 0.05, fe.test_seed(claim, 0, o["run"]), o["n_perm"])[0]
''','''        if not np.isfinite(v).all():
            CT[rd, m] = None
            continue
        mask = (fe.cluster_test(v, 0, 0.05, fe.test_seed(claim, 0, o["run"]), o["n_perm"])[0] if o["test"] == "cluster"
                else fe.standard_cluster_test(v, 0, 0.05, fe.test_seed(claim, 20, o["run"]), o["n_perm"]))
''')
rep(37,'''def compare(rd):
''','''def compare(rd):
    if CT[rd, "fatigue"] is None or CT[rd, "sharpening"] is None:
        return UNDEFINED
''')
rep(40,'''for rd in CT_READ:
''','''for rd in CT_READ:
    if CT[rd, "fatigue"] is None:
        rows.append([rd, UNDEFINED, *[""] * 5])
        continue
''')
C[40].source+='\nagreement({r[0]: r[1] for r in rows})'
C[43].source=C[43].source.replace('''rows = [[rd, compare(rd), int''','''rows = [[rd, UNDEFINED, *[""] * 4] if compare(rd) == UNDEFINED else
        [rd, compare(rd), int''')+'\nagreement({r[0]: r[1] for r in rows})'
rep(46,'''    k = [int(MASK[rd, m, l].sum()) for l in fn.LAYERS]
''','''    k = [0 if MASK[rd, m, l] is None else int(MASK[rd, m, l].sum()) for l in fn.LAYERS]
''')
rep(46,'''def judge_over(rd):
''','''def judge_over(rd):
    if any(MASK[rd, m, l] is None for m in fn.MODELS for l in fn.LAYERS):
        return UNDEFINED
''')
rep(46,'''print("outcomes over the formal readings:", {k: [r for r in FORMAL if judge_over(r) == k] for k in fe.ORDER if k in [judge_over(r) for r in FORMAL]})
''','''agreement({rd: judge_over(rd) for rd in READ})
early = {m: sum(int(MASK["adopted", m, l][25:50].sum()) for l in fn.LAYERS) for m in fn.MODELS}
print("significant bins from 0 to 500 ms, all layers, adopted:", early)
''')
C.insert(14,fig); C.insert(14,fm)
nbformat.write(nb,P)
E
cd $TMPDIR/dev && venv/bin/python ed4.py; cd - >/dev/null; date -u
```

```
Fri Jan  1 00:34:43 UTC 2027
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/barcrecpf.txt",
 "offset": 20
}
```

```
20	sub-019          2 [0.97, 0.96]    0.62       0           []       2         28     0.49 (0.25) 0.18 (0.07) 0.49 (0.25) 0.18 (0.07)
21	VEOG left: largest |r| of the first four channels with the vertical EOG, and in brackets the largest slope on it (microvolts per microvolt).
22	participants with |r| of 0.4 or more: {'none': 17, 'ica': 6, 'eog': 4, 'either': 3} ; with the adopted rule: ['sub-002', 'sub-004', 'sub-006', 'sub-009', 'sub-011', 'sub-017']
23	   (0s)
24	
25	=== [13] ['finding-authors-epochs-no-ica']
26	The authors' epochs (immediate repeats of familiar faces) against this dataset, sharp filter, no component removed:
27	    sub  same trial counts  gain frontal  gain other  r, 1-28 Hz  frontal power, authors/no ICA  frontal power, ICA/no ICA  rank, authors  rank, ICA  expected with ICA
28	sub-002               True        1.0002      1.0001      1.0000                         1.0001                     0.2054             70         68                 68
29	sub-003               True        0.9997      0.9996      1.0000                         1.0000                     0.1514             70         68                 68
30	sub-004               True        0.9995      0.9999      1.0000                         1.0006                     0.2668             70         69                 69
31	sub-005               True        0.9999      0.9998      1.0000                         0.9997                     0.0388             70         68                 68
32	sub-006               True        0.9999      0.9999      1.0000                         0.9993                     0.4366             70         69                 69
33	sub-007               True        1.0000      1.0000      1.0000                         0.9996                     0.7467             70         68                 68
34	sub-008               True        1.0000      0.9999      1.0000                         0.9997                     0.4403             70         68              
[... 502 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && (time timeout 3400 venv/bin/python runnb.py fig4 > fig4.log 2>&1); tail -5 fig4.log; date -u; free -g | head -2
```

```
real	41m25.887s
user	143m22.425s
sys	4m8.510s
  layer 12: fatigue higher [(100, 1500)]; sharpening higher []; mean difference 0.143; VGG-Face alone, fatigue minus sharpening 0.105
  layer 14: fatigue higher [(100, 1500)]; sharpening higher []; mean difference 0.128; VGG-Face alone, fatigue minus sharpening 0.088
  layer 16: fatigue higher [(140, 300)]; sharpening higher []; mean difference 0.081; VGG-Face alone, fatigue minus sharpening 0.096
   (0s)
total 2482.011768579483
Fri Jan  1 01:16:12 UTC 2027
               total        used        free      shared  buff/cache   available
Mem:              15           1          12           0           2          14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && grep -n "s)$" fig4.log | grep -v "(0s)" | tail -20; python3 - <<'E'
import re
s=open('fig4.log').read()
s='\n'.join(l for l in s.split('\n') if 'pci' not in l.lower())
p=re.split(r'\n(?==== \[)',s)
open('fig4a.txt','w').write('\n'.join(p[:9])); open('fig4b.txt','w').write('\n'.join(p[9:]))
E
wc -c fig4a.txt fig4b.txt; cat fig4a.txt
```

```
17:   (16s)
31:   (133s)
35:   (514s)
62:   (1743s)
65:   (1s)
89:   (3s)
127:   (15s)
131:   (1s)
342:   (55s)
 7290 fig4a.txt
35031 fig4b.txt
42321 total

=== [1] 
EEG loaded and preprocessed in 0 s
   (0s)

=== [3] ['sanity']
EEG: ds002718 1.1.0 ; participants 18 ; trials 882 to 889 ; eye components removed 1 to 2
trials per condition, range over participants: {'FN': '150-150', 'FI': '64-83', 'FD': '63-79', 'UN': '150-150', 'UI': '65-84', 'UD': '60-82', 'SN': '150-150', 'SI': '62-78', 'SD': '66-83'}
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/fig4b.txt | cut -c1-1500 | head -c 29000
```

```
=== [17] 
408 tests in 15 s

fatigue, adopted reading
  layer  2: significant [(400, 1100)]; usual cluster test [(400, 1100)]; mean valid similarity -0.008 to 0.031 (peak at 660 ms); at 0 to 1500 ms VGG-Face 0.337, untrained 0.324
  layer  4: significant [(120, 440), (1400, 1500)]; usual cluster test [(120, 440)]; mean valid similarity -0.024 to 0.041 (peak at 300 ms); at 0 to 1500 ms VGG-Face 0.309, untrained 0.303
  layer  6: significant [(100, 460)]; usual cluster test [(100, 460)]; mean valid similarity -0.091 to 0.137 (peak at 300 ms); at 0 to 1500 ms VGG-Face 0.315, untrained 0.302
  layer  8: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.166 to 0.331 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.317, untrained 0.306
  layer 10: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.144 to 0.369 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.323, untrained 0.307
  layer 12: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.152 to 0.387 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.321, untrained 0.308
  layer 14: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.177 to 0.368 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.308, untrained 0.303
  layer 16: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.126 to 0.388 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.327, untrained 0.296

sharpening, adopted reading
  layer  2: significant []; usual cluster test []; mean valid similarity -0.121 to 0.004 (peak at 80 ms); at 0 to 1500 ms VGG-Face 0.236, untrained 0.282
  layer  4: significant []; usual cluster test []; mean valid similarity -0.138 to -0.002 (peak at 0 ms); at 0 to 1500 ms VGG-Face 0.246, untrained 0.303
  layer  6: significant []; usual cluster test []; mean valid similarity -0.231 to 0.046 (peak at 160 ms); at 0 to 1500 ms VGG-Face 0.244, untrained 0.333
  layer  8: significant [(140, 280)]; 
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/fig4b.txt | cut -c1-1500 | tail -c +29001; ls $TMPDIR/dev/*.png
```

```
68          0.43            0.099
             O7b PCA on new           reproduced           1098               463         0.335            0.185
     O7d nodes standardised           reproduced           1673               205         0.391            0.101
             O8 before ReLU           reproduced           1574               268         0.387            0.099
         O8 layer 16 signed partially_reproduced           1226              2114         0.399              0.3
              O9 no dropout           reproduced           1474              1071          0.39             0.33
        O9 plain layer init           reproduced           2320              1597           0.5            0.485
                    O9 both            undefined                                                                
       V3 1000 permutations           reproduced           1574               268         0.387            0.099
         usual cluster test           reproduced           1540                 0         0.387            0.099
            O7d, usual test           reproduced           1636                 0         0.391            0.101
mean over the matrix: fatigue 0.035, sharpening -0.047; fatigue higher in 13 of 18 participants; paired t = 2.04, p = 0.0568

adopted: reproduced ; five seeds: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
other outcome under these readings of the open details: {'O8 layer 16 signed': 'partially_reproduced', 'O9 both': 'undefined'} ; under these variants: none
   (0s)

=== [48] ['claim:fatigue-over-sharpening']
                    reading        outcome  layers, fatigue  bins, fatigue  layers, sharpening  bins, sharpening
                    adopted     reproduced                8            159                   5                40
[... 46 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig4_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig4_3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/dev && grep -n "max.minutes\|max_minutes\|timeout" tools/entry.py | tail -8; python3 - <<'E'
import json
p='entries/lu-2023/facerep_eeg.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep('''            out, info[name] = clean_eyes(filt, ons, xyz[EEG70])
''','''            if kept == ("none",):               # no component is removed, so none is fitted
                out = {"none": binned(filt[EEG70], ons)}
            else:
                out, info[name] = clean_eyes(filt, ons, xyz[EEG70])
''')
open(p,'w').write(s)
E
cat > ed5.py <<'E'
import nbformat
R='entries/lu-2023/reproduce_lu_2023_'
nb=nbformat.read(R+'fig4.ipynb',4); C=nb.cells
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a); C[i].source=C[i].source.replace(a,b)
rep(1,'{"": ("ica",), "default ": ("ica",)}','{"": ("ica",), "default ": ("none",)}')
rep(1,'("ica", "default ica")','("ica", "default none")')
rep(8,'("authors", "default ica")','("authors", "default none")')
rep(17,'"O2b default filter": dict(eeg="default ica")','"O1b and O2b": dict(eeg="default none")')
nbformat.write(nb,R+'fig4.ipynb')
nb=nbformat.read(R+'fig2.ipynb',4); C=nb.cells
i=[k for k,c in enumerate(C) if 'finding-cluster-test' in c.metadata.get('tags',[])][0]
md=nbformat.v4.new_markdown_cell('''### Before the image appears

The tests run over all 100 bins and the claims concern those from 0 ms on. The cell below prints what is significant before 0 ms.''')
cc=nbformat.v4.new_code_cell('''def early(mask):
    d = np.diff(np.r_[False, mask[:25], False].astype(int))
    return [(int(fe.BIN_START[a]), int(fe.BIN_START[b - 1] + 20)) for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))]


for rd in ("adopted", "O1b authors' epochs", "O2b default filter", "usual cluster test"):
    print(f"{rd}: significant before 0 ms:", {t: early(masks[rd, t]) for t in TESTS if early(masks[rd, t])} or "nothing")''')
cc.metadata['tags']=['sanity']
C.insert(i+1,cc); C.insert(i+1,md)
nbformat.write(nb,R+'fig2.ipynb')
E
venv/bin/python ed5.py; git -C  status --short; date -u
```

```
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
 M entries/lu-2023/facerep_eeg.py
 M entries/lu-2023/facerep_net.py
 M entries/lu-2023/reproduce_lu_2023_fig2.ipynb
 M entries/lu-2023/reproduce_lu_2023_fig4.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/s3d.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, facerep_net as fn, numpy as np
from scipy import stats
names,ims,W=pickle.load(open(os.environ["TMPDIR"]+"/dev/net.pkl","rb"))
fn.SHOWN=("main","O7d nodes standardised","O6b all nodes"); x=fn.to_input(ims); s=fe.claim_seed("fig4a-fatigue-layer16",27,0)
pct=lambda d:stats.rankdata(d).reshape(d.shape)/d.size
def bl(d):
    p,c=pct(d),np.repeat(np.arange(9),30); f,t=c//3,c%3
    return f"{p[np.ix_(t==1,t==1)][f[t==1][:,None]!=f[t==1][None]].mean():.2f}/{p[np.ix_(t==1,t!=1)].mean():.2f}"
which=sys.argv[1]; t0=time.time()
w=W if which=="face" else fn.random_weights(s,which)
for l,a,_ in fn.layers(w,x):
    if l in (4,12,14,16) or (which=="face" and l!=8 and l!=14): 
        if which!="face" and l>12: break
    if l in (4,10,12,14):
        o,c,f,th=fn.layer_rdms(l,a,fn.SHOWN)
        print(which,l,{f"{m[:3]} {r[:3]}":bl(v) for (m,r),v in th.items()},{f"{k[0][:3]} {k[1][:3]}":v for k,v in c.items() if k!="450"},round(time.time()-t0),flush=True)
    if l==14 or (which!="face" and l==12): break
E
cd $TMPDIR/dev; for k in vgg layer face; do timeout 900 venv/bin/python s3d.py $k 2>&1 | grep -v -i pci; done; cd - >/dev/null; date -u
```

```
vgg 4 {'fat mai': '0.08/0.73', 'fat O7d': '0.11/0.73', 'fat O6b': '0.07/0.74', 'sha mai': '0.46/0.55', 'sha O7d': '0.16/0.69', 'sha O6b': '0.56/0.50'} {'fat mai': 244, 'fat O7d': 354, 'fat O6b': 231, 'sha mai': 341, 'sha O7d': 595, 'sha O6b': 269} 58
vgg 10 {'fat mai': '0.07/0.76', 'fat O7d': '0.09/0.74', 'fat O6b': '0.07/0.76', 'sha mai': '0.28/0.67', 'sha O7d': '0.11/0.75', 'sha O6b': '0.54/0.51'} {'fat mai': 185, 'fat O7d': 344, 'fat O6b': 163, 'sha mai': 448, 'sha O7d': 651, 'sha O6b': 290} 111
vgg 12 {'fat mai': '0.07/0.75', 'fat O7d': '0.10/0.73', 'fat O6b': '0.07/0.76', 'sha mai': '0.28/0.66', 'sha O7d': '0.12/0.73', 'sha O6b': '0.56/0.50'} {'fat mai': 229, 'fat O7d': 357, 'fat O6b': 199, 'sha mai': 479, 'sha O7d': 671, 'sha O6b': 286} 124
layer 4 {'fat mai': '0.08/0.72', 'fat O7d': '0.11/0.72', 'fat O6b': '0.07/0.73', 'sha mai': '0.48/0.53', 'sha O7d': '0.17/0.69', 'sha O6b': '0.56/0.50'} {'fat mai': 252, 'fat O7d': 357, 'fat O6b': 240, 'sha mai': 339, 'sha O7d': 591, 'sha O6b': 271} 58
layer 10 {'fat mai': '0.07/0.77', 'fat O7d': '0.08/0.76', 'fat O6b': '0.07/0.77', 'sha mai': '0.24/0.71', 'sha O7d': '0.10/0.76', 'sha O6b': '0.56/0.50'} {'fat mai': 182, 'fat O7d': 342, 'fat O6b': 154, 'sha mai': 462, 'sha O7d': 643, 'sha O6b': 274} 111
layer 12 {'fat mai': '0.07/0.78', 'fat O7d': '0.07/0.78', 'fat O6b': '0.10/0.78', 'sha mai': '0.34/0.78', 'sha O7d': '0.08/0.78', 'sha O6b': '0.56/0.50'} {'fat mai': 9, 'fat O7d': 267, 'fat O6b': 4, 'sha mai': 312, 'sha O7d': 629, 'sha O6b': 268} 124
face 4 {'fat mai': '0.07/0.73', 'fat O7d': '0.09/0.73', 'fat O6b': '0.07/0.73', 'sha mai': '0.54/0.51', 'sha O7d': '0.15/0.72', 'sha O6b': '0.56/0.50'} {'fat mai': 316, 'fat O7d': 351, 'fat O6b': 314, 'sha mai': 336, 'sha O7d': 439, 'sha O6b': 330} 59
face 10 {'fat mai': '0.28/0.60', 'fat O7d': '0.36/0.57', 'fat O6b': '0.18/0.63', 'sha mai': '0.59/0.50', 'sha O7d': '0.48/0.54', 'sha O6b': '0.61/0.50'} {'fat mai': 374, 'fat O7d': 388, 'fat O6b': 370, 'sha mai': 384, 'sha O7d': 443
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prep3.py <<'E'
import sys; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, pickle, time, os, numpy as np
if __name__=="__main__":
    D=os.environ["TMPDIR"]+"/dev/"; t=time.time()
    N=fe.preprocess_all(fe.snapshot(),{"":("ica","eog","either","none")})
    S,A=pickle.load(open(D+"eeg2.pkl","rb"))
    print("same ica as cached:",[float(np.abs(a["sets"]["ica"]-b["sets"]["ica"]).max().round(4)) for a,b in zip(N,S)])
    for a,b in zip(N,S):
        for k in ("default ica","default none"): a["sets"][k]=b["sets"][k]
        a["info"]["default "]=b["info"]["default "]; a["filt_examples"]=b["filt_examples"]
    del S; pickle.dump((N,A),open(D+"eeg2.pkl","wb")); print(time.time()-t)
E
cd $TMPDIR/dev; venv/bin/python prep3.py 2>&1 | grep -v -i pci; venv/bin/python runnb.py fig2 > fig2.log 2>&1; tail -1 fig2.log; date -u; cd - >/dev/null
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ed6.py <<'E'
import nbformat
R='entries/lu-2023/'
p=R+'facerep_net.py'; s=open(p).read()
a='SHOWN = ("main", "O5b coefficient 0.9", "O8 other rank, layer 16")'; assert a in s
s=s.replace(a,'SHOWN = ("main", "O5b coefficient 0.9", "O6b all nodes", "O7d nodes standardised", "O8 other rank, layer 16")'); open(p,'w').write(s)
nb=nbformat.read(R+'reproduce_lu_2023_fig4.ipynb',4); C=nb.cells
def rep(i,a,b,n=1):
    assert C[i].source.count(a)==n,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
def md(start,text):
    k=[i for i,c in enumerate(C) if c.cell_type=='markdown' and c.source.startswith(start)]; assert len(k)==1,(start,k); C[k[0]].source=text
# header
rep(0,'| O1, O3 EEG | ICA with automatic selection; accuracies smoothed | as for Figure 2 |','| O1 to O3 EEG | ICA with automatic selection, a filter that keeps only 0.1 to 30 Hz, accuracies smoothed | as for Figure 2 |')
rep(0,'the sentences of Modified DCNN RDMs, and Figure S3A |','the sentences of Modified DCNN RDMs; Figure S3A does not settle it, see below |')
rep(0,'| O7 PCA | fitted on the 1350 vectors | "we input these vectors into PCA" |','| O7 PCA | fitted on the 1350 vectors, nodes not standardised | "we input these vectors into PCA"; Figure S3, see below |')
rep(0,'| O8 layer 16 | ranked by absolute value | Figure S3B, see below;','| O8 layer 16 | ranked by absolute value | Figures S3B and S3D, see below;')
rep(0,'''These choices were made from the paper's figures of the network's RDMs, before any similarity with the EEG was computed
with them. The result under each other reading is shown for every claim.''','''These choices were made from the paper's figures of the network's RDMs, before any similarity with the EEG was computed
with them, and were kept after the first verification round. That round led to the change of the EEG's filter (O2), to the
readings `O7d` and `usual cluster test`, and to the comparison with Figure S3. The cluster test of M4 is the one in the
authors' code; the Methods do not say that clusters stay fixed across permutations, so the usual test is a reading too. The
result under each other reading is shown for every claim.''')
# fig RDM cell
i=[k for k,c in enumerate(C) if c.source=='RDMPLACE'][0]
C[i].source='''### The modified RDMs against Figure S3

Every fifth row and column of the 1350 x 1350 RDMs, in the order of Figure S3 (familiar, unfamiliar, scrambled, each new,
immediate, delayed), for one network of each kind. In Figure S3 the Fatigue RDMs (A, C) have blocks of low dissimilarity
where immediate repeats of any face type meet, and the Sharpening RDMs (B, D) have none, at any layer. The
table puts a number on the blocks: the first value is low when they are there, and both are near 0.5 when they are not.'''
j=i+1
rep(j,'''        ("untrained, sharpening", un_thin, "sharpening", "main")]''','''        ("untrained, sharpening", un_thin, "sharpening", "main"), ("untrained, sharpening, O6b", un_thin, "sharpening", "O6b all nodes")]''')
rep(j,'figsize=(15, 9.8)','figsize=(15, 11.6)')
rep(j,'''for title, thin, mode in (("VGG-Face, sharp''','''for title, thin, m, rd in (("VGG-Face, sharpening, O6b", face_thin, "sharpening", "O6b all nodes"), ("VGG-Face, sharpening, O7d", face_thin, "sharpening", "O7d nodes standardised"),
                           ("untrained, sharpening, O7d", un_thin, "sharpening", "O7d nodes standardised")):
    table_[title] = {f"layer {l}": "{:.2f} / {:.2f}".format(*blocks(thin, l, "dropout" if thin is un_thin and l >= 14 else "plain", m, rd)) for l in fn.LAYERS}
for title, thin, mode in (("VGG-Face, sharp''')
C.insert(j+1,nbformat.v4.new_markdown_cell('''What the comparison settles, by eye against the figure and by the table:

- **Layer 16 (O8).** Ranked by signed value, the Sharpening RDMs of layer 16 have strong blocks for the immediate repeats in
  both networks (0.16 and 0.07). Ranked by absolute value they have none, as in Figures S3B and S3D. This supports the
  adopted ranking, although Equation 1 taken alone suggests the signed one.
- **Standardised nodes (O7d).** They bring layer 2 within tolerance of 307 components, but give the Sharpening RDMs of the early
  layers blocks that Figures S3B and S3D do not have (0.15 and 0.16 at layer 4). They are shown as a reading and not adopted.
- **Node count (O6).** With active nodes counted, as adopted, the untrained network's Sharpening RDMs have blocks at layers
  6 to 12 that Figure S3D does not have. With all nodes counted they have none. So the authors may have counted all nodes
  for the Sharpening model. The claims file finds active nodes better supported and fixes them for
  fig4a-sharpening-almost-none. They are kept; no outcome below depends on it.
- **Fatigue parameters (O5).** Both readings give the blocks of Figure S3A, so the figure does not decide between them. The
  adopted one rests on the sentences of Modified DCNN RDMs.'''))
md('### Two details read from','''### Two details read from the supplement's figures

The paper's Figure S2B shows the untrained network's 450 x 450 RDMs with the same clear structure in layers 2 to 12, and
grain over it at layer 14 and more at layer 16. The numbers below ask which setting does that: the correlation of the
layer 12 RDM with those of layers 14 and 16. Dropout left on gives the grain and evaluation mode does not. Layer 14 is grainier here than
in the figure, where blocks can still be seen, so the match is not exact. Leaving dropout on is unusual, and no outcome changes
without it (reading `O9 no dropout`). The second table compares the condition-level RDMs of layer 16, ranked by
absolute and by signed value, with layer 14.''')
md('**Result: not reproduced, resting on an assumption about the weights','''**Result: not reproduced, resting on an assumption about the weights, the images and the PCA.** The adopted input gives 214
components for more than 95% of the variance, against 307 reported (tolerance 30.7). The other ways of preparing the images
give 152 to 221. The first 307 components hold 97.8 to 98.9% of the variance, so 307 does meet "over 95%" but is not the smallest
number that does. If each node is first divided by its standard deviation, which the Methods do not mention, the adopted input
gives 286 components, within tolerance, and the other inputs 266 to 311. The outcome follows the PCA as the
Methods describe it. Standardised nodes are carried through Figure 4 as the reading `O7d`, so that every claim is also
shown with a network that passes this check. Another port of the weights was not tried.''')
md('## Similarity and how the claims','''## Similarity and how the claims are judged

Valid similarity is the Spearman correlation of the EEG's 36 accuracies with VGG-Face's compressed RDM minus the same with
the untrained network's, per participant and bin, tested against zero from 0 to 1500 ms (M7, M4 at 0.05). The rows of each
table are the readings; each changes one thing from `adopted`, except where two are named. `O1b and O2b` takes the
default filter without ICA. A row reads `undefined` where an RDM cannot be computed: with PyTorch's plain
initialisation in evaluation mode (`O9 both`) the untrained network answers all images almost alike, one component holds
over 95% of the variance, and vectors of one number have no correlation.''')
md('**Result: partially reproduced, resting on an assumption.** Valid similarity at layer 16','''**Result: partially reproduced, resting on an assumption.** Valid similarity at layer 16 is significant from 120 to 460 ms.
This overlaps the reported 200 to 1320 ms, but begins 80 ms earlier and ends 860 ms earlier. Over the whole reported window the
mean is 0.029, above zero in 10 of 18 participants. All five seeds and every reading that is defined give this outcome,
the usual cluster test and the standardised nodes included.''')
md('**Result: partially reproduced, resting on an assumption.** Valid similarity at layer 14','''**Result: partially reproduced, resting on an assumption.** Valid similarity at layer 14 is significant from 120 to 460 ms,
where 160 to 1000 ms is reported. Both edges are out of tolerance. All five seeds and every reading that is defined give
this outcome.''')
md('**Result: partially reproduced, resting on an assumption and sensitive','''**Result: partially reproduced, resting on an assumption and sensitive to the random seed.** At layer 2 valid similarity is
significant from 400 to 1100 ms (reported 120 to 640 and 700 to 1420 ms), and at layer 4 from 120 to 440 and from 1400 to 1500 ms (reported
120 to 460 and 1040 to 1220 ms). Of the four edges only the first onset of layer 4 is within tolerance. The values are
small, at most 0.031 and 0.041, and depend on which untrained network is drawn: three of the five seeds give nothing at layer 2
and so not reproduced. Four readings of the open details give not reproduced as well: coefficient 0.9 alone and with all
nodes, standardised nodes, and activations before the ReLU. This outcome is the weakest of the Figure 4 claims.''')
md('**Result: partially reproduced, resting on an assumption.** One of the four','''**Result: partially reproduced, resting on an assumption.** One of the four reported windows is overlapped by a significant
interval. Both layers are significant in one early interval, 120 to 460 ms. This
overlaps the early activity reported for layer 12 (260 to 560 ms) and misses that of layer 10 (480 to 560 ms). In the late
window, 1380 to 1500 ms, mean valid similarity is below zero in both layers. Every reading and every seed gives this outcome.''')
md('**Result: not reproduced, resting on an assumption.** Both layers have','''**Result: not reproduced, resting on an assumption.** Both layers have a significant interval, 100 to 460 ms at layer 6 and 120 to 460 ms
at layer 8, where the paper's figure
has none. The largest mean valid similarity is 0.137 at layer 6 and 0.331 at layer 8. Every reading and every seed gives
this outcome, the usual cluster test included. Here the early effect grows steadily from layer 4 to layer 12; in the paper it is absent at layers 6 and 8.''')
md('**Result: not reproduced, resting on an assumption.** The Sharpening','''**Result: not reproduced, resting on an assumption.** The Sharpening model has significant valid similarity in layers other
than 8: from 140 to 280 ms at layers 10 and 12, from 140 to 300 ms at layer 14, and at layer 16 under either ranking (100 to 580 ms
by signed value, which the criterion fixes, and 140 to 360 ms by absolute value). Layer 8 is
significant from 140 to 280 ms and not at the reported 640 to 680 ms, where the mean is -0.269. Every seed and every reading that
is defined gives this outcome. The choice of cluster test matters for the layers and not for the outcome: with the usual test the intervals of
layers 8 to 14 are gone and the one at layer 16 stays, under either ranking, so part (i) fails on layer 16 alone.''')
md('**Result: partially reproduced, resting on an assumption.** There is a significant cluster','''**Result: partially reproduced, resting on an assumption.** There is a significant cluster, with about 1570 of 5625 cells significant
(28%) and a peak of 0.387, but it does not follow the diagonal from 300 to 1000 ms: 8 of those 35 bins are significant and the
diagonal is significant from 120 to 460 ms only. The rest of the effect lies off the diagonal, between early and later times. All five seeds
and every reading that is defined give this outcome. The reading nearest to the paper, PyTorch's plain initialisation, has 41% of the cells
and 18 of the 35 bins.''')
md('**Result: reproduced, resting on an assumption.** Sharpening has fewer','''**Result: reproduced, resting on an assumption.** Sharpening has fewer significant cells than Fatigue (about 270 against 1570) and a
lower peak (0.099 against 0.387). It does have significant clusters, small ones as in the paper's figure, which the usual cluster test does
not find. All five seeds
give this outcome, with about 110 to 530 cells for Sharpening. It depends on how layer 16 is ranked. By signed value
Sharpening has more significant cells than Fatigue (about 2110 against 1230) and a lower peak, which is partially reproduced. The
ranking by absolute value is adopted because only it gives Sharpening RDMs without blocks for immediate repeats, as in Figures S3B and
S3D. fig4a-sharpening-almost-none is judged with the signed ranking, because its criterion fixes that; the two claims
are therefore not judged on the same layer 16.''')
md('**Result: reproduced, resting on an assumption.** Fatigue has','''**Result: reproduced, resting on an assumption, on the counts that the criterion asks for.** Fatigue has a significant cluster in 8 of 8 layers and 159 significant bins in all;
Sharpening has one in 5 layers and 40 bins. All five seeds give this outcome, and so does the usual cluster test (8 layers and 154 bins against
1 and 11). In the direct comparison of the authors'
code, Fatigue is higher at every layer and Sharpening nowhere. The one reading that does not agree takes the
activations before the ReLU, where Sharpening has more (8 layers and 120 bins against 7 and 97).

The pattern is not the one the paper argues from. Of Fatigue's 159 bins, 124 lie before 500 ms. They include layers 6 and 8,
where the paper has none. From 600 to 860 ms the mean valid similarity of the Fatigue model is negative at layers 4 to 16, down to -0.140 at layer 14, where the
paper reports sustained similarity at layers 14 and 16. The Fatigue model is also ahead in similarity
to the EEG without the untrained baseline, by 0.063 to 0.106. The outcome concerns these two models, not mechanisms the paper did
not model.''')
md('## Summary','''## Summary

| Claim | Outcome | Measured | Reported |
|---|---|---|---|
| layer2-pca-307 | Not reproduced (assumption) | 214 components (286 with standardised nodes) | 307 |
| fig4a-fatigue-layer16 | Partially reproduced (assumption) | 120 to 460 ms | 200 to 1320 ms |
| fig4a-fatigue-layer14 | Partially reproduced (assumption) | 120 to 460 ms | 160 to 1000 ms |
| fig4a-fatigue-early-layers | Partially reproduced (assumption; depends on the seed) | layer 2 400 to 1100 ms, layer 4 120 to 440 and 1400 to 1500 ms | 120 to 1420 and 120 to 1220 ms, with gaps |
| fig4a-fatigue-layers-10-12 | Partially reproduced (assumption) | 120 to 460 ms at both | 480 to 560 and 260 to 560 ms, both also 1380 to 1500 ms |
| fig4a-fatigue-none-layers-6-8 | Not reproduced (assumption) | 100 to 460 and 120 to 460 ms | no interval |
| fig4a-sharpening-almost-none | Not reproduced (assumption) | 140 to 300 ms or less in layers 8 to 14, more in layer 16 | 640 to 680 ms in layer 8 only |
| fig4b-fatigue-layer16-extensive | Partially reproduced (assumption) | 28% of cells, diagonal to 460 ms | diagonal beyond 1000 ms |
| fig4b-sharpening-layer16-weak | Reproduced (assumption) | about 270 cells against 1570 | weaker than Fatigue |
| fatigue-over-sharpening | Reproduced (assumption) | 8 layers and 159 bins against 5 and 40 | Fatigue closer to the EEG |

The outcomes of the thirteen claims on Figure 2 are in `reproduce_lu_2023_fig2.ipynb`.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

By the count of significant layers and bins the Fatigue model is closer to the EEG than the Sharpening model, as the paper concludes. The
layers and times at which either model is significant are not those of Figure 4. Because the network inputs are not shown to be
the paper's, these mismatches cannot be put down to the paper.

**Differences from the paper's method.**
- The scripts that extracted and modified the activations are not deposited. The weights are a PyTorch port of VGG-Face
  the paper does not name, and the image preparation, the initialisation of the untrained network, its dropout and the
  ranking of negative activations at layer 16 are assumptions. Dropout and ranking were read from the supplement's figures.
- The number of components of layer 2, the paper's only check of the weights and images, is not matched (214 against 307). It is
  matched within tolerance if the nodes are standardised before the PCA, but the RDMs then look less like Figure S3.
- The untrained network's Sharpening RDMs have blocks at layers 6 to 12 that Figure S3D does not have, unless all nodes are
  counted (O6 b).
- The EEG is preprocessed as for Figure 2, with an assumed ICA and filter. The authors' own epochs give the same outcomes for
  every claim of Figure 4.
- The cluster test is that of the authors' code, which finds clusters too often on data with no effect
  (`reproduce_lu_2023_fig2.ipynb`). The usual test gives the same outcome for every claim of Figure 4.

**About the dataset.** The dataset holds the 450 images, and they were read from it. The problems found in its files are
shown in `reproduce_lu_2023_fig2.ipynb`.''')
assert not any('RDMPLACE' in c.source for c in C)
nbformat.write(nb,R+'reproduce_lu_2023_fig4.ipynb')
E
$TMPDIR/dev/venv/bin/python $TMPDIR/dev/ed6.py; date -u
```

```
same ica as cached: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
417.508469581604
total 452.56829142570496
Fri Jan  1 01:38:33 UTC 2027
```

```
Fri Jan  1 01:38:34 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > t1.py <<'E'
import sys,os; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, facerep_net as fn, numpy as np, pandas as pd, nbformat, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; from scipy import stats
nb=nbformat.read('entries/lu-2023/reproduce_lu_2023_fig4.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type=="code": compile(c.source,str(i),"exec")
c=[c for c in nb.cells if 'def blocks(' in c.source][0]
rng=np.random.default_rng(0); R=lambda: rng.random((270,270)).astype(np.float32)
K=lambda m,l:[r for r in fn.SHOWN if not (m=="sharpening" and r.startswith("O5b")) and not (r.startswith("O8") and l!=16)]
face_thin={(l,"plain",m,r):R() for l in fn.LAYERS for m in fn.MODELS for r in K(m,l)}
un_thin={**face_thin,**{(l,"dropout",m,r):R() for l in (14,16) for m in fn.MODELS for r in K(m,l)}}
from matplotlib.colors import LinearSegmentedColormap
g=dict(fn=fn,fe=fe,np=np,pd=pd,plt=plt,stats=stats,face_thin=face_thin,un_thin=un_thin,blues="Blues",pct=lambda d: stats.rankdata(d).reshape(d.shape)/d.size)
exec(c.source,g)
r=fe.preprocess(fe.snapshot(),"sub-005",{"": ("ica",), "default ": ("none",)}); print({k:v.shape for k,v in r["sets"].items()},r["seconds"])
E
venv/bin/python t1.py 2>&1 | grep -v -i pci
python3 - <<'E'
import re
s=open('fig2.log').read(); p=re.split(r'\n(?==== \[)',s)
for q in p:
    m=re.match(r'=== \[(\d+)\]',q)
    if m and int(m.group(1)) in (12,19): print(q)
    if 'before 0 ms:' in q and 'adopted:' in q or 'labels shuffled' in q: print(q)
    for l in q.split('\n'):
        if re.match(r'\s*(EOG rule|either rule|adopted|no ICA|other outcome)',l) : print(l[:420])
E
cd - >/dev/null; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig2_1.png"
}
```

```
Mean percentile of dissimilarity, immediate conditions of different face types with each other / immediate with new or delayed:
                                   layer 2      layer 4      layer 6      layer 8     layer 10     layer 12     layer 14     layer 16
VGG-Face, fatigue              0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.51 / 0.50  0.50 / 0.50  0.50 / 0.50
VGG-Face, fatigue, O5b         0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.49 / 0.50  0.51 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50
VGG-Face, sharpening           0.50 / 0.49  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50
untrained, fatigue             0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.51 / 0.50  0.49 / 0.50  0.50 / 0.50
untrained, sharpening          0.50 / 0.49  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.51 / 0.50  0.50 / 0.50
untrained, sharpening, O6b     0.49 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.51 / 0.50
VGG-Face, sharpening, O6b      0.49 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.50 / 0.50  0.51 / 0.50  0.50 / 0.50
VGG-Face, sharpening, O7d      0.50 / 0.50  0.50 / 0.50  0.51 / 0.50  0.51 / 0.50  0.50 / 0.50  0.49 / 0.50  0.49 / 0.50  0.51 / 0.50
untrained, sharpening, O7d     0.50 / 0.50  0.50 / 0.50  0.51 / 0.50  0.51 / 0.50  0.50 / 0.50  0.49 / 0.50  0.50 / 0.50  0.50 / 0.50
VGG-Face, sharpening, signed                                                                                              0.50 / 0.50
untrained, sharpening, signed                                                                                             0.50 / 0.50
{'ica': (884, 70, 100), 'default none': (884, 70, 100)} 110.15784811973572
=== [12] ['sanity']
    sub  eye comps    ICLabel p  next p  by EOG |r| with EOG  either  ICA steps VEOG left: none     ICLabel    EOG rule either rule
sub-002          2 [0.93, 0.93]    0.
[... 133 more lines not kept]
```

Result: no output.

**Agent**

Development runs are done. Three Figure 2 outcomes change from partially reproduced to reproduced, all because of the filter. Writing the Figure 2 text, README and metadata before the final full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ed7.py <<'E'
import nbformat,re
R='entries/lu-2023/'
nb=nbformat.read(R+'reproduce_lu_2023_fig2.ipynb',4); C=nb.cells
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
def after(tag,text):
    k=[i for i,c in enumerate(C) if 'claim:'+tag in c.metadata.get('tags',[])][0]
    assert C[k+1].source.startswith('**Result'); C[k+1].source=text
def md(start,text):
    k=[i for i,c in enumerate(C) if c.cell_type=='markdown' and c.source.startswith(start)]; assert len(k)==1,(start,k); C[k[0]].source=text
rep(0,'''reading of the preprocessing (O1 b of''','') if 'reading of the preprocessing (O1 b of' in C[0].source else None
a=C[0].source.index('**Adopted readings.**'); b=C[0].source.index('**Seeds.**')
C[0].source=C[0].source[:a]+'''**Adopted readings.** A filter that keeps only 0.1 to 30 Hz (O2), ICA with automatic selection of eye components (O1 a),
decoding accuracies smoothed as in the authors' code (O3 a), 0.01 per time point and 0.05 per cluster as in their code
(O4 a), and the cluster test of their code (M4). The result under every other
reading is shown for each claim. Codes (M, O, V) are those of the header of `claims/lu-2023.yaml`; the helper module
`facerep_eeg.py` says where each parameter comes from.

**Changed after the first verification round.** The first version used EEGLAB's default filter, which the claims file calls a
standard choice. The verifier asked whether slow drift explained why the authors' epochs decode differently. It does: their
epochs match a filter with a sharp edge at 0.1 Hz and not the default one (shown below). The filter was chosen from that
comparison of signals, before the claims were decoded with it. The default filter is kept as the reading `O2b`.

'''+C[0].source[b:]
md('Snapshot 1.1.0 no longer has',C[[i for i,c in enumerate(C) if c.source.startswith('Snapshot 1.1.0 no longer has')][0]].source.split('### Preprocessing')[0]+'''### Preprocessing

Band-pass 0.1 to 30 Hz, ICA, then epochs of -500 to 1500 ms without baseline correction (M1). Two details are open and are
assumptions here.

- **Filter (O2).** The Methods say "band-pass filtering to retain data within the 0.1 to 30 Hz range" and give no design. Adopted
  is a filter that keeps nothing outside that range. EEGLAB's default, which still passes half the amplitude at 0.05 Hz, is
  the other reading.
- **Eye components (O1).** Adopted is extended Infomax, which is EEGLAB's default, and removal of the components that ICLabel
  calls "eye" with a probability of 0.9 or more, which is EEGLAB's default flag. Variants: components whose correlation
  with an EOG channel is 0.5 or more, and the components that either rule picks.''')
k=[i for i,c in enumerate(C) if 'finding-authors-epochs-no-ica' in c.metadata.get('tags',[])][0]
C[k+1].source='''The authors' epochs are the dataset's recordings, participant for participant and trial for trial: same trial counts,
and nearly identical signals between 1 and 28 Hz. The gain is 1 also at the four frontal channels, where blinks are
largest, and the data keep their full rank. Removing a component would lower both. So the epochs in the deposit are band-passed and
epoched but carry no trace of the ICA correction the Methods describe.

**The filter.** Below 1 Hz the two filters part. The mean of an epoch carries the slow drift. With the sharp filter it agrees with the
authors' (r 0.953 to 0.997, gain 0.95 to 1.02); with EEGLAB's default filter it does not (r 0.605 to 0.966, gain 0.40 to 0.78), because that
filter lets more drift through. The difference from the authors' signal is 4 to 19% of its sd with the sharp filter
and 22 to 69% with the default one. The sharp filter is therefore the better supported reading of O2.

**The ICA.** The claims are tested with ICA, as the Methods say (O1 a), and the authors' epochs (O1 b) and no removal at all
are shown as readings.

**What the ICA leaves.** After the adopted rule the largest correlation of a frontal channel with the vertical EOG is still 0.4 or more in six
participants. In sub-006 it rises from 0.48 to 0.85, and the slope stays near 0.9: there ICLabel's rule misses the blink component, which the
EOG rule finds (0.10 left). Where both rules leave the same correlation (0.49 in sub-009, 0.43 in sub-011) the slope has
fallen to 0.23 to 0.27 from 0.80 or more. The variants `EOG rule` and `either rule` show what this does to each claim.'''
md('## Decoding','''## Decoding

Decoding as in M2 and M3: 100 iterations, linear SVM with C = 1 and tolerance 1e-3, averages of five trials, two thirds
for training. Runs: the adopted preprocessing under five seeds; one run each with components chosen by EOG correlation or by
either rule,
no component removed, the authors' epochs, the default filter with and without ICA, and libsvm tolerance 1e-4 (V2). The first ten iterations of the main run
give V1. New familiar against new scrambled faces is decoded as well, to check the clock.''')
k=[i for i,c in enumerate(C) if 'finding-decoding-bias' in c.metadata.get('tags',[])][0]
j=k+1; assert C[j].source.startswith('Familiar and scrambled faces cannot')
rest=C[j].source[C[j].source.index('## How the claims'):]
C[j].source='''With nothing to decode the mean accuracy is 0.484 and 0.483, not 0.5. This follows the authors' code. It makes the tests against 0.5
conservative, and it explains group means below 0.5. It does not favour either side of a difference between two face types.
Against this level, new and immediate repeats are told apart slightly already before the image appears (0.515 to 0.521), which never
reaches significance. Their trials differ in what came before them, and a filter without phase shift also spreads slow activity backwards.

'''+rest.replace('''`adopted` (ICA, smoothed, cluster level 0.05), `seed 2` to `seed 5`, the other readings the claims file names (O1 b, O3 b,
O4 b), and the variants (EOG rule, no ICA, V1 ten iterations, V2 tolerance, V3 1000 permutations).''','''`adopted` (sharp filter, ICA, smoothed, cluster level 0.05), `seed 2` to `seed 5`, the other readings of the open details (O1 b, O2 b, O3 b,
O4 b, and the usual cluster test, since the Methods do not say that clusters stay fixed across permutations), and the variants (EOG rule,
either rule, no ICA, V1 ten iterations, V2 tolerance, V3 1000 permutations).''')
assert 'usual cluster test, since' in C[j].source
C[k-2].source=C[k-2].source
# clock sentence goes after the clock check
q=[i for i,c in enumerate(C) if c.source.startswith('### What the decoding gives')][0]
C[q].source='''Familiar and scrambled faces cannot be told apart before the image appears and can from the latency expected of the
visual response, so the recordings and the trial table share a clock.

'''+C[q].source
md('### The cluster test','''### The cluster test

The authors' code shuffles each time point on its own and keeps the observed clusters, so a cluster's null distribution
is a sum of independent draws. The cell below compares it with the usual test, in which a participant's whole time
course changes sign and clusters are formed anew. The code's test is the adopted one, because M4 fixes it; the usual test is carried
through every claim as a reading.''')
k=[i for i,c in enumerate(C) if c.source.startswith('def early(mask)')][0]
C.insert(k+1,nbformat.v4.new_markdown_cell('''One pair, new against delayed unfamiliar faces, is decoded from -500 to -380 ms, before the image, under the adopted reading
and on the authors' epochs. It has nothing from 0 ms on, so no claim rests on it, but it shows that the trials before an image leave a
trace with this filter. With the default filter nothing is significant before 0 ms.'''))
after('fig2a-new-immediate-faces','''**Result: reproduced, resting on an assumption.** New and immediately repeated familiar faces are decoded
above chance from 220 to 1500 ms and unfamiliar faces from 180 to 1500 ms. All four edges are within tolerance of the reported 200 and
1500 ms. Mean accuracy over the reported window is above 0.5 in 18 of
18 participants for both. The outcome is the same under all five seeds, on the authors' own epochs, under the usual cluster test
and under either rule for eye components. It rests on the filter: with EEGLAB's default filter the familiar
onset is 260 ms and the claim is partially reproduced. It also rests on the smoothing in the authors' code: without it unfamiliar faces are decoded to 1240 ms only.''')
after('fig2a-new-immediate-scrambled','''**Result: partially reproduced.** New and immediately repeated scrambled faces are decoded from 300 to 1060 ms and again from 1180 to
1400 ms. The onset is 60 ms earlier than the reported 360 ms, outside the tolerance of 36 ms. The last offset, 1400 ms, is within tolerance of the 1500 ms of the text, and
the first interval ends at the 1060 ms of Figure 2A. With the onset out of tolerance both readings of the offset give the same outcome, and so
do all readings of the open details and all five seeds.''')
after('fig2a-new-immediate-familiar-over-unfamiliar','''**Result: partially reproduced.** Decoding is more accurate for familiar than for unfamiliar faces from 600 to 800 and
from 880 to 1020 ms. The first onset is within 62 ms of the reported 620 ms; the last offset, 1020 ms, is earlier than the
reported 1220 ms by more than the tolerance of 122 ms. Every reading and every seed gives this outcome. The difference is
small, 0.052 on average over the reported window, and positive in 13 of 18 participants.''')
after('fig2a-new-immediate-faces-over-scrambled','''**Result: partially reproduced.** Familiar faces are decoded better than scrambled ones from 240 to 1480 ms, as
reported. Unfamiliar faces are decoded better than scrambled ones from 220 to 1000 ms, close to the
reported 240 to 960 ms, and again from 1040 to 1180 ms, an interval the paper does not report. By its end the offset is out of tolerance.
Every reading and every seed gives this outcome. If the intervals that do not overlap the reported window were left out the adopted
reading would be reproduced, but two of the five seeds would not. With the default filter the familiar onset is 420 ms.''')
after('fig2a-new-delayed-familiar','''**Result: partially reproduced, resting on an assumption.** New and delayed familiar faces are decoded above
chance from 660 to 920 ms. The onset is that of the paper, and the offset is earlier than the reported 1160 ms by more than the tolerance: the third
reported interval, 1100 to 1160 ms, is not found. The effect is weak, with a group mean of at most 0.550, but all five seeds, the authors' epochs, the
usual cluster test and every rule for eye components find it. It rests on the filter: with the default filter the usual cluster
test finds nothing, which would be not reproduced.''')
after('fig2a-new-delayed-none-unfamiliar-scrambled','''**Result: reproduced.** No significant cluster from 0 to 1500 ms is found for unfamiliar or for scrambled faces between new and delayed
presentations, under any reading, variant or seed. The highest group-mean accuracy is 0.518 for unfamiliar and 0.502 for
scrambled faces. Data with no effect give about 0.484 here, so the test against 0.5 could miss a small effect.''')
after('fig2a-new-delayed-familiar-over-scrambled','''**Result: partially reproduced, resting on an assumption.** Decoding of new against delayed presentations is better for
familiar than for scrambled faces from 420 to 920 ms, which contains the reported 580 to 800 ms but is longer at both
ends by more than the tolerance. The difference over the reported window is positive in 16 of 18 participants. The
outcome is the same under all five seeds. It is reproduced under one combination of readings, the authors' epochs
without smoothing.''')
after('fig2a-immediate-delayed-above-chance','''**Result: partially reproduced, resting on an assumption and sensitive to the random seed.** Immediate and delayed repeats of familiar faces are decoded
from 280 to 1160 ms and of unfamiliar faces from 240 to 1000 ms, both as reported. Scrambled faces are decoded from 480 to 900 ms: the
offset is the reported one and the onset is 80 ms early, outside the tolerance of 56 ms. Over the five seeds that onset is 480 to 520 ms, and with
one of them all three windows match, as they do on the authors' own epochs (O1 b) and without ICA. With the default
filter decoding of scrambled faces ends at 600 ms, and the usual cluster test finds none.''')
after('fig2a-immediate-delayed-faces-over-scrambled','''**Result: reproduced, resting on an assumption and sensitive to the random seed.** Familiar faces are decoded better than scrambled ones from 440 to 840 ms and
unfamiliar faces from 420 to 760 ms, both within tolerance of the reported 440 to 840 and 440 to 780 ms. Four of the five seeds
give this outcome; the fifth adds an interval for familiar faces from 1060 to 1120 ms and is partially reproduced. The usual cluster test and no smoothing agree. On the
authors' epochs the windows match as well, but familiar faces also differ just after 0 ms, which rule W counts. It rests on the filter: with the default
one both differences last to 1160 ms or later.''')
after('fig2b-new-immediate-most-pronounced','''**Result: reproduced.** For each face type, new against immediate has more significant cells than the other two pairs (2607,
2180 and 938 of 5625 for familiar, unfamiliar and scrambled faces) and the highest mean accuracy. Both measures, every
reading and every seed agree. By mean accuracy it is the highest pair in 10 to 15 of 18 single participants.''')
after('fig2b-new-delayed-minimal','''**Result: reproduced, resting on an assumption.** New against delayed has the fewest significant cells for each face type: 207 of 5625 (3.7%) for
familiar faces and none for unfamiliar or scrambled ones. Every seed agrees, and every reading but one. With the default filter and the usual
cluster test together, scrambled faces have no cell for immediate against delayed either, a tie that the criterion does not
count.''')
after('fig2b-familiar-more-substantial','''**Result: reproduced, resting on an assumption.** By the number of significant cells, reading (a), familiar faces show the largest differences for all three
presentation pairs: 2607 cells against 2180 and 938, 207 against none, and 902 against 675 and 327. All five seeds, the authors' epochs
and the usual cluster test agree. By mean accuracy, reading (b), familiar faces lead for new against immediate only; for immediate against delayed unfamiliar faces have the
higher mean (0.514 against 0.510). The outcome rests on the filter: with the default one unfamiliar faces have more cells for
immediate against delayed (1634 against 1202). The differences between
familiar and unfamiliar faces are small, and familiar is the highest in 6 to 11 of 18 single participants.''')
after('suppression-diminishes-with-delay','''**Result: reproduced.** For each face type new against delayed has fewer significant bins than new against immediate: 13
against 64 for familiar, 0 against 66 for unfamiliar and 0 against 49 for scrambled faces, of 75. Every reading and every
seed agrees. Mean accuracy is higher for new against immediate in 15 to 18 of 18 participants. The delayed repeats are
also farther apart in time from their first presentation, but new trials of all images are pooled here, so this
compares conditions and not single pairs of presentations.''')
md('## Summary','''## Summary

| Claim | Outcome | Measured | Reported |
|---|---|---|---|
| fig2a-new-immediate-faces | Reproduced (assumption) | familiar 220 to 1500, unfamiliar 180 to 1500 ms | 200 to 1500 ms for both |
| fig2a-new-immediate-scrambled | Partially reproduced | 300 to 1060, 1180 to 1400 ms | 360 to 1500 ms (about 1060 in the figure) |
| fig2a-new-immediate-familiar-over-unfamiliar | Partially reproduced | 600 to 800, 880 to 1020 ms | 620 to 1220 ms, with gaps |
| fig2a-new-immediate-faces-over-scrambled | Partially reproduced | familiar 240 to 1480 ms; unfamiliar 220 to 1180 ms, with a gap | 240 to 1500 ms; 240 to 960 ms |
| fig2a-new-delayed-familiar | Partially reproduced (assumption) | 660 to 920 ms | 660 to 1160 ms, with gaps |
| fig2a-new-delayed-none-unfamiliar-scrambled | Reproduced | no interval | no interval |
| fig2a-new-delayed-familiar-over-scrambled | Partially reproduced (assumption) | 420 to 920 ms | 580 to 800 ms |
| fig2a-immediate-delayed-above-chance | Partially reproduced (assumption; depends on the seed) | familiar 280 to 1160, unfamiliar 240 to 1000, scrambled 480 to 900 ms | 280 to 1180, 240 to 980, 560 to 900 ms |
| fig2a-immediate-delayed-faces-over-scrambled | Reproduced (assumption; depends on the seed) | familiar 440 to 840, unfamiliar 420 to 760 ms | 440 to 840, 440 to 780 ms |
| fig2b-new-immediate-most-pronounced | Reproduced | largest for 3 of 3 face types | |
| fig2b-new-delayed-minimal | Reproduced (assumption) | fewest cells for 3 of 3 face types | |
| fig2b-familiar-more-substantial | Reproduced (assumption) | 3 of 3 pairs by cells, 1 of 3 by mean accuracy | |
| suppression-diminishes-with-delay | Reproduced | 3 of 3 face types | |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

The pattern of Figure 2 is present: immediate repeats are decoded from new presentations for most of the epoch, delayed
ones barely, and faces more than scrambled images. What differs is the edges of some intervals.

**Differences from the paper's method.**
- The paper does not describe its filter. Here it keeps nothing outside 0.1 to 30 Hz, which the authors' deposited epochs match. Three
  outcomes (fig2a-new-immediate-faces, fig2a-immediate-delayed-faces-over-scrambled, fig2b-familiar-more-substantial) are partially reproduced with EEGLAB's default filter.
- The paper says only that ICA was used to remove blinks and eye movements. Here it is extended Infomax fitted by Picard
  on every fourth sample, with the components that ICLabel calls eye with a probability of at least 0.9 removed (one or two per
  participant), which leaves the blinks of sub-006. The authors' deposited epochs match these recordings with no component removed.
- The accuracies are smoothed over 5 x 5 bins, as in the authors' code; the text does not mention it.
- The permutation test is the one in the authors' code, which shuffles each time point independently. On data with no
  effect it finds a cluster in 13.0% of draws here, against 6.0% for the usual test. With the adopted filter the usual test changes no outcome.
- The split into training and test trials is not balanced, as in the authors' code, so that chance is about 0.484 and not 0.5.
- The number of iterations (100) and permutations (5000) are those of the Methods; the code has 10 and 1000.

**About the dataset.** The recordings, trial tables and images agree with each other, and FN against SN is decoded from
140 ms after onset and not before 0 ms. There are 882 to 889 trials per participant and not 900. Snapshot 1.1.0 has no
participants table, its events dictionary does not match the columns, and its README still warns of wrong channel locations
for two participants that agree with `electrodes.tsv` in this snapshot.''')
nbformat.write(nb,R+'reproduce_lu_2023_fig2.ipynb')
# README
p=R+'README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('200 to 1500 ms, familiar and unfamiliar faces | Partially reproduced (assumption) |','200 to 1500 ms, familiar and unfamiliar faces | Reproduced (assumption) |')
r('familiar faces, limited intervals | Partially reproduced (depends on the seed) |','familiar faces, limited intervals | Partially reproduced (assumption) |')
r('all three face types | Partially reproduced (assumption) |','all three face types | Partially reproduced (assumption, depends on the seed) |')
r('Immediate against delayed, better for faces than scrambled faces | Partially reproduced (assumption) |','Immediate against delayed, better for faces than scrambled faces | Reproduced (assumption, depends on the seed) |')
r('new against delayed differ little | Reproduced |','new against delayed differ little | Reproduced (assumption) |')
r('familiar faces show the largest differences | Partially reproduced (assumption) |','familiar faces show the largest differences | Reproduced (assumption) |')
r('''The main ones are how ICA was used
to clean the EEG, and everything''','''The main ones are how the EEG
was filtered and how ICA was used to clean it, and everything''')
r('''onset; the authors' own epochs match the recordings.''','''onset; the authors' own epochs match the recordings, filtered with a sharp edge at 0.1 Hz and with no ICA component removed.''')
r('about 15 minutes','about 25 minutes'); r('about 50 minutes','about 55 minutes')
open(p,'w').write(s)
p=R+'entry.yaml'; s=open(p).read(); r('runtime_minutes: 15','runtime_minutes: 25'); open(p,'w').write(s)
t=' '.join(c.source for c in nb.cells)+open(R+'README.md').read()+' '.join(c.source for c in nbformat.read(R+'reproduce_lu_2023_fig4.ipynb',4).cells)
print('rather' in t.lower(), '\u2014' in t)
E
cd $TMPDIR/dev && venv/bin/python ed7.py; cd - >/dev/null; python3 tools/entry.py check entries/lu-2023; grep -n "0.95\|O1 b of\|second" <(python3 $TMPDIR/show.py entries/lu-2023/reproduce_lu_2023_fig2.ipynb 0 1) ; date -u
```

```
False False
0 error(s)
16:**Outside input.** The authors' own epochs (`EEGdata.zip`, OSF unhzm, file u6xwv version 1), used only as a second
Fri Jan  1 01:42:09 UTC 2027
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of reproduction attempt `lu-2023-01` (entry `entries/lu-2023`, repo ` branch `attempt/lu-2023`). Task: revise after verifier round 1 (`transcripts/lu-2023/verifier-1-report.md`), following docs/protocol.md step 6 "Hand over for verification":
- For each point in the report: fix it or say why not; add output asked for; where it disagrees with an outcome, change or keep with recorded disagreement. (After round 1 outcomes MAY change; round 2 reviews them.)
- Re-run with `python tools/entry.py all entries/lu-2023`, make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/lu-2023-01.yaml`: per claim `agrees`, `outcome` the verifier would give, `reason` in its own words (quote/close paraphrase, add nothing), `response` what I changed. No finding is rated `critical`, so no round `findings` needed.
- Keep record findings in order, new ones at the end. Do NOT change claims' statement/expected/criterion. Do NOT commit or push.
- Prose: plain, no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
- All commands in foreground; time long ones on a subset first.
- Final message: short report: what changed in outcomes, what was added/corrected, what was not done and why.
- **Time**: run started 23:31 UTC, hard stop **04:31 UTC**; stop analysing at **03:46 UTC** and finish (record, checks). Last clock reading: **01:40:49 UTC (Jan 1 2027)**.

## 2. Key Technical Concepts
EEG decoding (SVM, 100x100 temporal generalisation), EEGLAB-like filters, ICA (Picard)/ICLabel, NeuroRA fixed-cluster permutation test vs the usual sign-flip test, VGG-Face via onnxruntime, Fatigue/Sharpening models, PCA→RDM→Spearman; claims file open details O1 to O11, variants V1 to V4; `tools/entry.py` (check/run/all/handover; any edit of the entry forces a full rerun; limit 60 min per notebook). `executed/` is git-ignored.

## 3. Files and Code Sections
**`entries/lu-2023/facerep_eeg.py`** (modified, done): new adopted `bandpass_sharp` (Fourier coefficients outside 0.1–30 Hz set to zero, per run); `bandpass` = EEGLAB default is now variant O2b; `clean_eyes(filt, onsets, xyz)` giving treatments ica/eog/either/none; `FILTERS = {"": ("ica","eog","either","none"), "default ": ("ica","none")}`; `preprocess(files, sub, keep=FILTERS)` returns `sets`, `info[filter]["eye"|"left"|"prob"|"r_eog"|"n_iter"]`, `filt_examples[filter]`; skips ICA when kept == ("none",); `preprocess_all(files, keep, workers=4)`; `standard_cluster_test` extended to 2-D with numba `_null_clusters`, min sizes, cluster_p; `cluster_test` asserts finite input; docstring updated.

**`entries/lu-2023/facerep_net.py`** (modified, done): reading "O7d nodes standardised" (`scaled=True`), `pca_rdm` returns NaN when k<2, `layer_rdms`/`network_rdms` now return a 4th item (thinned 270x270 RDMs for `SHOWN = ("main","O5b coefficient 0.9","O6b all nodes","O7d nodes standardised","O8 other rank, layer 16")`, order `SORTED`).

**`entries/lu-2023/reproduce_lu_2023_fig4.ipynb`** (code + ALL prose edited and written, by ed4/ed5/ed6.py): new inputs and standardised counts at layer 2; readings `O1b and O2b` (default filter, no ICA), `O7d nodes standardised`, `usual cluster test`, `O7d, usual test`; undefined handling ("undefined"); component table for untrained networks; RDM figure/table cell plus markdown about Figure S3; `agreement()` outputs; mean by part of epoch; conclusions and summary rewritten.

**`entries/lu-2023/reproduce_lu_2023_fig2.ipynb`** (CODE edited and run in dev; **PROSE NOT YET UPDATED**): cells changed: 12 (eye table), 13 (authors' epochs against both filters, below 1 Hz), 16 (extra runs), 19→21 (READ with test type, FORMAL, `agreement`), 2B cells, suppression; new cells inserted: md "What the decoding gives when there is nothing to decode" + code tagged `finding-decoding-bias` (after clock check), md "Before the image appears" + code tagged `sanity` (after finding-cluster-test). Markdown still describing old default-filter results: header (adopted readings), Preprocessing text, text after authors' epochs cell, "Decoding" runs text, "How the claims are judged" (column list), cluster test section, every **Result** cell, Summary.

**Not yet touched**: `attempts/lu-2023-01.yaml`, `entries/lu-2023/README.md`, `entry.yaml` (runtime_minutes: fig2 15, fig4 55; update to about 21 / 50), questions file (none to add).

**Dev files** in `$TMPDIR/dev` (/tmp/claude-1001/dev): `venv` (+nbformat), `eeg2.pkl` (real cached subjects/authors, real eog/either), `net.pkl`, `runnb.py <fig2|fig4>` (runs notebook cells with cached EEG, log to fig2.log/fig4.log; `setdefault` alias harmless), `show.py` in $TMPDIR, `ed*.py`. fig4a.txt/fig4b.txt hold fig4 dev results. Helper to edit markdown: `md(start, text)` pattern in ed6.py. An insertion script must not be rerun (ed2, ed4, ed5, ed6 already applied).

## 4. Errors and fixes
- scipy `firls` ill-conditioned for the legacy eegfilt design: dropped. NameError lp: fixed. `nbformat` missing in the dev venv: installed.
- Previous prose vs output off by a cell (1463/1464, 2244/2245): fig4 prose now says "about".
- Warm-starting the second ICA gives other components (not a unique optimum) and saves little: not used. Fig4's default-filter ICA refit dropped (reading `O1b and O2b` instead) to save about 6 min.
- Untracked placeholder files (.bashrc, .mcp.json, .vscode, scripts etc.) in git status come from the sandbox: leave alone, mention nothing else.
- Repeated harness notices asked to keep commands short, parallelise independent ones, without skipping checks.

## 5. Problem Solving: checks run and results
**Filter (problem 1)**: chosen by signal comparison before any decoding. Authors' epochs vs default filter: epoch means r 0.605–0.966 (median 0.762), gain 0.403–0.779 (median 0.632), sd of difference 0.224–0.694 (median 0.375). Sharp filter: r 0.953–0.997 (median 0.992), gain 0.950–1.016 (0.990), sd diff 0.040–0.187 (0.063); 1–28 Hz r 0.9998–1.0000, gains 0.999–1.0006; frontal power authors/no ICA 0.9985–1.0006, ICA/no ICA 0.039–0.747; rank authors 70 in all. So authors' epochs = sharp 0.1–30 Hz filter with no component removed. Methods: "We applied band-pass filtering to retain data within the 0.1 to 30 Hz range". Claims O2 calls the EEGLAB default "a standard choice"; now adopted O2 sharp as ASSUMPTION, default shown as O2b (round-1 adopted).

**Eye artefacts (8)**: |r|≥0.4 with VEOG: none 17, ICLabel (adopted) 6 (sub-002, 004, 006, 009, 011, 017), EOG rule 4, either rule 3 participants. sub-006: 0.48 before, 0.85 after ICLabel (rule misses its blink component; slope 0.86→0.93), 0.10 with the EOG rule. Removed comps 1–2 per participant.

**Decoding bias (9)**: labels shuffled FN-FI 0.484 (below 0.5 in 15/18), UI-UD 0.483 (14/18). Real labels before 0 ms: FN-FI 0.521, UN-UI 0.520, SN-SI 0.515, FN-FD 0.501, UN-UD 0.517, SN-SD 0.501, FI-FD 0.508, UI-UD 0.495, SI-SD 0.493, FN-SN 0.512 (somewhat above the shuffled level: slow activity from neighbouring trials/filter could contribute, caveat). Significant before 0 ms: adopted only UN-UD −500 to −380 ms (also authors, usual test); authors' also I-D F>S −60 to 0; default filter nothing.
**Clock check**: FN-SN significant 140–1400 ms, none before 0; 0.512 before, 0.684 at 160–260; 18/18.
**Cluster test false positives**: 13.0% authors' test vs 6.0% usual (300 draws). Candidate clusters turned down: SN-SI 2 bins p 0.238, N-D F>S 3 bins p 0.068.
Group means 0.473–0.725; 2B values 0.465–0.725, 49.9% of cells below scale, 0.2% above.

**Fig 2 results (dev run with real eog/either; adopted = ICA + sharp filter, smoothed)**:
- new-immediate-faces: **REPRODUCED** (was partial), assumed. FN-FI 220–1500, UN-UI 180–1500; all 5 seeds reproduced (seed 4 FN onset 200). Mean 0.628 / 0.599, 18/18 both; peaks 0.725, 0.671. Partial under: O2b (260–1500), O3b (UN ends 1240), O1b+O3b (1300), O2b usual, no ICA default, V1. Usual test same as adopted. EOG/either rule 200–1500.
- new-immediate-scrambled: partial. 300–1060 and 1180–1400 (measured 300, 1400; onset 60 early, tol 36; offset within 150 of 1500, text reading matches; onset fails both). Seeds onset 280–300, offset 1400. All readings partial. mean 0.543, 16/18.
- familiar-over-unfamiliar: partial. 600–800, 880–1020 (600, 1020); offset 200 early. Seeds onset 600–620, offset 1000–1040. Mean 0.052, 13/18, d 0.74. All readings partial.
- faces-over-scrambled: partial. F>S 240–1480 (match); U>S 220–1000, 1040–1180 (offset 1180 vs 960, tol 96). Measured 240,1480,220,1180. Seeds: F onset 240–260; U onset 220–240, offset 1140–1180. Means 0.090 18/18; 0.073 18/18. All readings partial; authors' 260–1500; 240–920,1060–1260,1420–1500.
- new-delayed-familiar: partial, now NOT seed sensitive. 660–920 (onset matches, offset 240 early). Seeds 540–680 onset of first interval, last offset 900–920 (seeds: 660–900; 540–620+640–920; 540–600+680–900; 540–620+680–900). Peak 0.550, mean 0.536, 15/18. Usual test same. Not reproduced under O2b with the usual test and no-ICA default. So readings differ → `assumed: true` (O2/M4).
- new-delayed-none: reproduced, all readings/seeds. Peaks 0.518 (UN, 740 ms), 0.502 (SN, 1120 ms).
- new-delayed-familiar-over-scrambled: partial, assumed. 420–920. Seeds onset 420–460, offset 820–1220. Mean 0.052, 16/18. Authors 560–900; only O1b+O3b reproduced (560–740, 840–880).
- immediate-delayed-above-chance: partial, assumed, **seed_sensitive: true** (seed 5 reproduced). FI-FD 280–1160 (match), UI-UD 240–1000 (match), SI-SD 480–900 (onset 80 early, tol 56). Measured 280,1160,240,1000,480,900. Seeds SI onset 480–520, offset 900; FI onset 240–280, offset 1140–1160; UI offset 980–1000. Authors' epochs and no ICA reproduced. Usual test same.
- immediate-delayed-faces-over-scrambled: **REPRODUCED** (was partial), assumed, **seed_sensitive: true** (seed 5 partial: F>S 420–820 + 1060–1120). F>S 440–840, U>S 420–760. Seeds F onset 420–440, offset 820–840 (1120 seed 5); U 400–420, 760–780. Means 0.101 17/18, 0.082 16/18. Partial under O1b (0–40, 60–120, 420–820), O2b, O1b+O3b, O2b usual, EOG rule (0–60 extra), no ICA, no ICA default; reproduced under O3b, either rule, V1, V2, V3, usual.
- 2b most-pronounced: reproduced. Cells N-I 2607/2180/938, N-D 207/0/0, I-D 902/675/327; means 0.543/0.532/0.507 (0.5432,0.5324,0.5075), 0.500/0.501/0.491, 0.510/0.514/0.497; all readings; per participant N-I highest 15/13/10 of 18.
- 2b new-delayed-minimal: reproduced. 207 cells (3.7%), 0, 0; seeds 145–236; authors 311; partial only under O2b with usual test. N-D lowest mean in 14/11/9 of 18. → assumed true (readings differ).
- 2b familiar-more-substantial: **REPRODUCED** (was partial), assumed, by cells (reading a) in 3 of 3 pairs; by mean accuracy only 1 to 2 of 3 (I-D unfamiliar 0.514 vs 0.510). All 5 seeds. Partial under O2b, O2b usual, no ICA default. Per participant 11/6/8 of 18.
- suppression-diminishes: reproduced. Bins 13 vs 64, 0 vs 66, 0 vs 49 (seeds first count 12–18); group means 0.517 vs 0.614, 0.507 vs 0.589, 0.490 vs 0.536; N-I higher in 18/17/15 of 18; all readings.

**Fig 4 results (dev run passed)**: outcomes unchanged from round 1 for all ten claims; numbers are in the already written notebook prose. Key: layer2 214 (286 standardised; others 152–221, standardised 266–311; also dev: bicubic 222, lanczos 224, per-image standardised 223, padded 209). L16 120–460 (mean 0.029, 10/18); L14 120–460 (0.039, 12/18); L2 400–1100, L4 120–440 & 1400–1500 (measured 400,1100,120,1500; seeds: 3 of 5 (2,4,5) not_reproduced, seed_sensitive; readings O5b, O5b+O6b, O7d, O8 pre-ReLU not reproduced; layer 2 within tolerance nowhere); layers 10/12 both 120–460 (late means −0.079, −0.096); layers 6/8 100–460 and 120–460 (0.137, 0.331); sharpening layers 8/10/12 140–280, 14 140–300, 16 abs 140–360, signed 100–580, at 640–680 mean −0.269 (measured 140,280); usual test leaves only layer 16; layer 8 significant in 2 of 5 seeds (adopted, seed 5 140–200). Fig4b fatigue 1574 cells, peak 0.387, 8/35 bins, seeds 1467–1701, 7–8→all 8 bins; sharpening 268 cells peak 0.099, seeds 108–530, peaks 0.078–0.255 vs fatigue 0.359–0.387; signed 2114 vs 1226 partial. Plain init now reproduced (1597 vs 2320, peak 0.485 vs 0.500). fatigue-over-sharpening 8/159 vs 5/40; seeds 6–8 layers, 98–159 bins vs 4–5, 32–40; pre-ReLU 7/97 vs 8/120 not reproduced; usual 8/154 vs 1/11; 124 of 159 bins before 500 ms. O9 both undefined (fatigue 14, 16; sharpening 16; components 1, 1/1... ).
S3 comparison: signed L16 gives blocks (0.16, 0.07), absolute none → supports absolute ranking; O7d gives blocks at layer 4 (0.15/0.16) unlike S3B/D → not adopted; O6b for Sharpening fits S3D better, changes no outcome; O5 not settled by S3A. Fatigue S3A cited previously as O5 support must be removed from the record's deviations ("which Figure S3A also fits").
Dev checks passed: all fig4 cells compile; RDM cell runs on fake data with all keys; `preprocess` with fig4's keep option ran (sub-005, 110 s while loaded). fig4 edited code (RDM cell real data, `O1b and O2b`) not yet run on real data.

Runtime estimate: fig2 preprocess 13 min + 7.7 min ≈ 21 min; fig4 ≈ 7 min preprocess + 41.5 min ≈ 49 min; total ≈ 70–75 min, so start the full run by about 02:15.

## 6. All user messages
- The single task message (content in section 1), including "Do not commit or push: the workflow commits your changes", "do not change a claim's statement, expected values or criterion", "Run every command in the foreground", and the time limits.
- System constraints to keep: treat user/project info as private, never include it in requests to outside services; sandbox boundary (use `$TMPDIR`, don't use credentials or files not provided, no `dangerouslyDisableSandbox` unless a sandbox failure is evident); never stage/commit/delete sandbox placeholder files; use they/them for people of unstated pronouns; look at targets before deleting things I did not create; report outcomes faithfully.

## 7. Pending Tasks
1. Write fig2 notebook prose (header adopted readings incl. O2 sharp filter as assumption, disclosure that round 1 used the default filter and that the filter was picked by comparing signals, before decoding with it; preprocessing; authors' epochs text; residual VEOG comment incl. sub-006; runs list; judging columns; bias and its effect: tests against 0.5 conservative, sub-0.5 means; pre-stimulus caveat; cluster test as open reading; all Result cells; Summary table and differences). No em dashes, no "rather".
2. Update README.md (outcome table, assumption marks, main assumptions, "either" etc., runtimes) and entry.yaml runtime_minutes.
3. Run `python tools/entry.py check entries/lu-2023`, then `python tools/entry.py all entries/lu-2023` (foreground, timeout up to 7200000 ms), read executed outputs, confirm prose matches (esp. fig4 RDM cell, `O1b and O2b`), fix and rerun only if time allows.
4. Update `attempts/lu-2023-01.yaml`: outcomes/measured/notes/assumed/seed_sensitive/deviations (O2 ASSUMPTION text, M4 open detail, O7d, O5 without S3A claim, O8 with S3B and S3D, O9 both undefined); findings kept in order with updated statements (#6 authors' epochs incl. filter; #7 "three claims reproduced on deposited epochs" now only one partial differs: above-chance; #8 13.0%/6.0%; #12 network question add standardisation/node count); append new findings at the end (e.g. `other`, `about: paper`, decoding bias from unstratified split, cell `finding-decoding-bias`; optionally `methods_unavailable` on filter design; S3D mismatch). Add `verifications` round 1 (date 2027-01-01 or 2026-12-31, kind agent, by, reviewed, results for all 23 claims: verifier agreed with all 23 round-1 outcomes (7? its summary count says 7 reproduced, 13 partial, 3 not, while its table/the record has 6 reproduced + ... count from table), with reasons quoted from the report's table and related problems, responses).
   Verifier's outcomes per table: reproduced = new-delayed-none, 2b most-pronounced, 2b new-delayed-minimal, suppression, fig4b-sharpening-weak, fatigue-over-sharpening; not_reproduced = layer2, none-layers-6-8, sharpening-almost-none; the rest partial. Three outcomes are now changed to reproduced, with the reason in `response`.
5. No questions for a reader: verifier's two claims-file points (M4 fixed clusters, O8 fixed in one claim and open in another) are not misreadings of the paper, so handled as open details; explain in final report.
6. Run entry checks (and `handover` if useful) after the record is written; final short report incl. not done: another VGG-Face port not tried, fig4 default filter with ICA not run, OSF scripts unchanged.

## 8. Current Work
Just finished the dev validation of fig2 (with real EOG/either rules) and wrote all fig4 prose. I was about to write the fig2 markdown, then README/entry.yaml, then start the full run.

## 9. Optional Next Step
Check `date -u`, print the fig2 notebook's markdown cells with indices, write the new fig2 prose via a script (as in ed6.py `md(start, text)`), update README/entry.yaml, run `entry.py check`, then start `python tools/entry.py all entries/lu-2023` by about 02:15 UTC; write the attempt record afterwards. The task in the user's words: "Re-run the entry with `python tools/entry.py all entries/lu-2023` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The check is clean. I'll take a quick look at the cell order and CPU load before the full run.

**Agent calls Bash**

```bash
cd  nproc; uptime; free -g | sed -n 2p; df -h . | tail -1; git diff --stat; python3 tools/entry.py all --help | head -20
python3 - <<'E'
import json
for i,c in enumerate(json.load(open('entries/lu-2023/reproduce_lu_2023_fig2.ipynb'))['cells']):
    s=''.join(c['source']); print(i,c['cell_type'][:4],c['metadata'].get('tags',''),s[:85].replace('\n',' | '))
E
```

```
4
 01:43:14 up  2:15,  0 users,  load average: 0.45, 2.20, 3.57
Mem:              15           1           8           0           6          14
/dev/root       145G   68G   78G  47% 
 entries/lu-2023/README.md                    |  22 +-
 entries/lu-2023/entry.yaml                   |   2 +-
 entries/lu-2023/facerep_eeg.py               | 174 ++++++++----
 entries/lu-2023/facerep_net.py               |  39 ++-
 entries/lu-2023/reproduce_lu_2023_fig2.ipynb | 384 +++++++++++++++++++--------
 entries/lu-2023/reproduce_lu_2023_fig4.ipynb | 340 +++++++++++++++++-------
 6 files changed, 677 insertions(+), 284 deletions(-)
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def \|nbconvert\|timeout\|executed" tools/entry.py | head -70
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
27:directory. The executed copies
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
39:executed/<name>/handover/. Run the entry first.
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
70:REUSE_DAYS = 30                           # executed copies older than this are made again
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/lu-2023 2>&1 | tail -40; date -u
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lu-2023-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/lu-2023/verifier-1-report.md"
}
```

**Agent calls Bash**

```bash
cd  grep -n -A60 '"verifications"' tools/schema/attempt*.json schema/attempt*.json 2>/dev/null | head -120; grep -ln "^verifications:" attempts/*.yaml | head -4; grep -n -i -A12 "verifications" docs/protocol.md | head -90
```

```
Installed kernelspec registry-lu-2023 in executed/lu-2023/.venv/share/jupyter/kernels/registry-lu-2023
0 error(s)
pass  reproduce_lu_2023_fig2.ipynb  (1276 s)
pass  reproduce_lu_2023_fig4.ipynb  (2918 s)

real	70m15.281s
user	233m49.058s
sys	8m24.189s
Fri Jan  1 02:53:35 UTC 2027
```

```
1	schema_version: 3
2	id: lu-2023-01
3	datasets:
4	  - archive: openneuro
5	    id: ds002718
6	    version: 1.1.0
7	    doi: 10.18112/openneuro.ds002718.v1.1.0
8	    relation: primary
9	paper: doi:10.1016/j.isci.2023.108501
10	date: '2026-12-31'
11	entry: lu-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 836 more lines not kept]
```

```
1	## A. Outcomes
2	
3	My outcomes use the adopted readings. The claims file has 23 claims. I get 7 reproduced, 13 partially reproduced, 3 not reproduced and 0 blocked. Cells in the reasons are fig2 notebook cells down to `suppression-diminishes-with-delay`, and fig4 notebook cells from `layer2-pca-307` on.
4	
5	| Claim | Outcome | Reason |
6	|---|---|---|
7	| fig2a-new-immediate-faces | partially_reproduced | UN-UI runs 200–1500 ms, as reported. FN-FI starts at 260 ms (allowed 200 ± 20), and the weaker outcome counts (cell 24). With the authors' epochs it is reproduced. |
8	| fig2a-new-immediate-scrambled | partially_reproduced | Measured 280–1060 ms. The offset matches the figure (1060), but the onset is outside 360 ± 36 under every reading (cell 26). |
9	| fig2a-new-immediate-familiar-over-unfamiliar | partially_reproduced | 680–800 and 900–1000 ms. The onset is within tolerance, but the offset of 1000 is outside 1220 ± 122 (cell 28). |
10	| fig2a-new-immediate-faces-over-scrambled | partially_reproduced | F>S starts at 420 ms (reported 240). U>S starts at 280 ms and its last interval ends at 1500 ms (reported 960) (cell 30). |
11	| fig2a-new-delayed-familiar | partially_reproduced (fragile) | 680–740 and 840–900 ms; the offset misses 1160 ± 116. There is no cluster in seed 4, the EOG rule, no ICA, ten iterations or the usual cluster test (cell 32). |
12	| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | No cluster under any reading. Peak means are 0.511 and 0.495 (cell 34). |
13	| fig2a-new-delayed-familiar-over-scrambled | partially_reproduced | Measured 460–1160 ms against 580–800; overlaps, both edges out (cell 36). |
14	| fig2a-immediate-delayed-above-chance | partially_reproduced | FI-FD (280–1160) matches. UI-UD has an extra interval ending at 1500 ms. SI-SD is only 520–600 ms (reported 560–900) (cell 38). |
15	| fig2a-immediate-delayed-faces-over-scrambled | partially_reproduced | Onsets of 440 and 400 ms are within tolerance. Last offsets of 116
[... 87 more lines not kept]
```

```
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
attempts/agarwal-2018-01.yaml
attempts/aimon-2019-01.yaml
659:`verifications`, saying what was reviewed. Give the verifier's reasons in its
660-own words, and what you changed in reply under `response`. An outcome the verifier disagrees
661-with is either changed, with the reason, or left with the disagreement
662-recorded.
663-
664-After round 1 the revision may change outcomes, and round 2 reviews them.
665-From round 2 on, an outcome may not differ from the one the latest
666-verification round of that claim agreed with: `tools/entry.py check` fails
667-if it does. A verifier's result is recorded as it gave it; never change
668-`agrees` to get past this check. The final
669-revision corrects text and adds the outputs the verifier asked for. If it
670-finds that an outcome should change, it keeps the verified outcome and writes
671-the change under `proposed` on that outcome, with the analysis behind it in
```

**Agent**

Both notebooks pass (21 and 49 min). Next I'll compare the executed numbers with the text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open('executed/lu-2023/'+sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    if c['cell_type']=='markdown':
        if len(sys.argv)>4: print(f'\n#### md {i}\n'+''.join(c['source']))
        continue
    t=''
    for o in c['outputs']:
        t+=''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain',''))+'\n'
    print(f'\n#### out {i} {c["metadata"].get("tags","")}\n'+t)
E
python3 $TMPDIR/out.py reproduce_lu_2023_fig2.ipynb 12 55 | cut -c1-230
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/bi6mro0jf.txt

Preview (first 2KB):
#### out 12 ['sanity']
    sub  eye comps    ICLabel p  next p  by EOG |r| with EOG  either  ICA steps VEOG left: none     ICLabel    EOG rule either rule
sub-002          2 [0.93, 0.93]    0.78       1       [0.85]       2         81     0.99 (0.66) 0.49 (0.16) 0.53 (0.18) 0.49 (0.16)
sub-003          2 [0.98, 0.93]    0.60       1       [0.94]       2         45     0.92 (0.69) 0.12 (0.06) 0.15 (0.07) 0.12 (0.06)
sub-004          1       [0.96]    0.85       2  [0.76, 0.9]       2         39     0.98 (0.72) 0.41 (0.15) 0.25 (0.05) 0.25 (0.05)
sub-005          2  [1.0, 0.97]    0.29       1       [0.98]       2         72     0.99 (0.74) 0.19 (0.03) 0.19 (0.03) 0.19 (0.03)
sub-006          1       [0.97]    0.65       2 [0.79, 0.91]       2         46     0.48 (0.86) 0.85 (0.93) 0.10 (0.05) 0.10 (0.05)
sub-007          2 [0.99, 0.97]    0.05       2  [0.8, 0.62]       2         38     0.70 (0.57) 0.09 (0.04) 0.09 (0.04) 0.09 (0.04)
sub-008          2  [0.97, 0.9]    0.90       2 [0.93, 0.65]       3         56     0.92 (0.70) 0.13 (0.09) 0.13 (0.09) 0.13 (0.09)
sub-009          2  [0.99, 1.0]    0.87       2 [0.86, 0.84]       2         43     0.98 (0.87) 0.49 (0.23) 0.49 (0.23) 0.49 (0.23)
sub-010          1       [0.98]    0.67       1       [0.64]       2         22     0.39 (0.16) 0.33 (0.12) 0.39 (0.16) 0.33 (0.12)
sub-011          1       [0.98]    0.13       2 [0.87, 0.64]       2         32     0.94 (0.80) 0.43 (0.27) 0.43 (0.27) 0.43 (0.27)
sub-012          2  [1.0, 0.98]    0.10       2 [0.69, 0.99]       2         32     0.98 (0.75) 0.05 (0.01) 0.05 (0.01) 0.05 (0.01)
sub-013          2 [0.98, 0.99]    0.77       2   [0.9, 0.8]       2         36     0.95 (0.69) 0.35 (0.11) 0.35 (0.11) 0.35 (0.11)
sub-014          1       [0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sleep 1; python3 $TMPDIR/out.py reproduce_lu_2023_fig2.ipynb 55 71 | cut -c1-230
```

**Agent calls Bash**

```bash
cd  sleep 1; python3 $TMPDIR/out.py reproduce_lu_2023_fig4.ipynb 0 24 md | cut -c1-900
```

```
#### out 56 
Significant cells (adopted):
      familiar  unfamiliar  scrambled
N-I      2607        2180        938
N-D       207           0          0
I-D       902         675        327 
as a share of the matrix:
      familiar  unfamiliar  scrambled
N-I     0.463       0.388      0.167
N-D     0.037       0.000      0.000
I-D     0.160       0.120      0.058 
Mean accuracy:
      familiar  unfamiliar  scrambled
N-I    0.5432      0.5324     0.5075
N-D    0.5003      0.5005     0.4914
I-D    0.5098      0.5136     0.4971


#### out 57 
<Figure size 1000x900 with 10 Axes>
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sleep 1; python3 $TMPDIR/out.py reproduce_lu_2023_fig4.ipynb 24 60 md | cut -c1-900
```

```
#### md 0
# Lu and Ku (2023), Figure 4: the EEG against modified networks (ds002718)

**Paper.** Lu Z, Ku Y (2023). Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
suppression. *iScience* 26, 108501. [doi:10.1016/j.isci.2023.108501](https://doi.org/10.1016/j.isci.2023.108501).
The claims file was written from the full text in PubMed Central (PMC10711494), the supplement and the authors' code
(OSF unhzm).

**Dataset.** [OPENNEURO:ds002718](https://openneuro.org/datasets/ds002718/versions/1.1.0), snapshot 1.1.0,
doi:10.18112/openneuro.ds002718.v1.1.0, the most recent one; the paper cites no version. The recordings and the 450
images are the same files as in the snapshots of the time of the authors' code (shown in
`reproduce_lu_2023_fig2.ipynb`, which also holds the checks of the EEG and of the trial tables).

**Outside inputs.** The weights of VGG-Face, the paper's reference 50 (Parkhi et al. 2015), in the PyTorch port
`vgg_face_dag`, from the Hugging Face repository `KenjieDec/Time-Travel-Rephotography_vgg_face_dag` at commit ce9845a.
The authors' own epochs (`EEGdata.zip`, OSF unhzm, file u6xwv version 1), as a second reading of the preprocessing. The
claims file places the images in OSF unhzm (`stimuli.zip`); the dataset holds them too, and they are read from it.

**Adopted readings, and why.** The scripts that extracted and modified the network's activations are not in the
authors' deposit, so every Figure 4 outcome rests on assumptions. Codes are those of the header of
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^verifications:/,$p' attempts/abramson-2023-01.yaml | head -60; python3 - <<'E'
import json,glob
for p in glob.glob('**/*attempt*schema*.json',recursive=True)+glob.glob('schemas/*attempt*'):
    if 'node_modules' in p or 'venv' in p: continue
    d=json.load(open(p)); print(p); print(json.dumps(d['properties']['verifications'],indent=1)[:5000]); print(json.dumps(d['properties']['findings'],indent=1)[:3000]); break
E
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fe4abb09-65c7-44a5-b93a-db56b0645d49/tool-results/b4jlcrl40.txt

Preview (first 2KB):
#### md 24
## fig4a-fatigue-layer14

> VGG-Face layer 14 modified by the Fatigue model shows significant valid similarity with the EEG from 160 to 1000 ms.

#### out 25 ['claim:fig4a-fatigue-layer14']
                    reading              outcome     layer 14
                    adopted partially_reproduced [(120, 460)]
                     seed 2 partially_reproduced [(120, 460)]
                     seed 3 partially_reproduced [(120, 460)]
                     seed 4 partially_reproduced [(120, 440)]
                     seed 5 partially_reproduced [(120, 460)]
        O1b authors' epochs partially_reproduced [(120, 480)]
                O1b and O2b partially_reproduced [(120, 460)]
O3b accuracies not smoothed partially_reproduced [(140, 460)]
        O5b coefficient 0.9 partially_reproduced [(120, 500)]
[... 19 more lines not kept]
```

```
verifications:
- date: '2026-12-27'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 1: the executed notebook with the conclusion cells and the summary removed, the helper
    module, the claims file and the paper. The verifier ran helper functions on synthetic input, queried
    Dryad''s API and read five of the authors'' scripts at the cited commit. It did not download the dataset
    or re-run the notebook. It agreed with all 16 outcomes and found none blocked. Its points on single
    claims are answered under each. On the others: a table of outcomes under the 12 readings was added,
    with the margin by which acb is chosen (problem 1); the summary lists what the missing sessions do
    and do not decide (problem 2); the finding on silent runs now computes the shares with and without
    the invented onsets for each start of the walk back from the peak, and the fall from 66.7 to 56.2%
    is due to the onsets alone (problem 8); the smoothing calls of the earlier script, commit a70d30f,
    are printed in the notebook. It could not check the published author response and the eLife XML equations,
    which the claims file cites and this attempt does not use, or the look of the figures.
    The cell numbers in the reasons are those of the notebook handed over in this round, which had no conclusion cells, so they do not match the present notebook. The reasons
    for figs2-per-animal-dependence, figs3-max-firing-rate-similar and fig3c-shuffle include shortened
    versions of points from the report''s list of problems.'
  results:
  - claim: fig1bc-session-types
[... 212 more lines not kept]
```

**Agent**

Figure 2 matches so far. I still need to read the two truncated outputs.

**Agent calls Bash**

```bash
cd ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results; sed -n '15,140p' bi6mro0jf.txt | cut -c1-200
```

```
sub-013          2 [0.98, 0.99]    0.77       2   [0.9, 0.8]       2         36     0.95 (0.69) 0.35 (0.11) 0.35 (0.11) 0.35 (0.11)
sub-014          1       [0.99]    0.80       2 [0.92, 0.73]       2         34     0.92 (0.66) 0.21 (0.06) 0.21 (0.06) 0.21 (0.06)
sub-015          1       [0.98]    0.04       1       [0.98]       1         35     0.98 (0.74) 0.14 (0.03) 0.14 (0.03) 0.14 (0.03)
sub-016          1       [0.97]    0.84       2  [0.66, 0.9]       2         34     0.96 (0.71) 0.36 (0.11) 0.36 (0.11) 0.36 (0.11)
sub-017          1       [0.96]    0.60       2 [0.95, 0.87]       2         22     0.95 (0.81) 0.40 (0.21) 0.12 (0.04) 0.12 (0.04)
sub-018          2  [0.98, 1.0]    0.05       2 [0.91, 0.84]       2         32     0.86 (0.70) 0.10 (0.04) 0.10 (0.04) 0.10 (0.04)
sub-019          2 [0.97, 0.96]    0.62       0           []       2         28     0.49 (0.25) 0.18 (0.07) 0.49 (0.25) 0.18 (0.07)
VEOG left: largest |r| of the first four channels with the vertical EOG, and in brackets the largest slope on it (microvolts per microvolt).
participants with |r| of 0.4 or more: {'none': 17, 'ica': 6, 'eog': 4, 'either': 3} ; with the adopted rule: ['sub-002', 'sub-004', 'sub-006', 'sub-009', 'sub-011', 'sub-017']


#### out 13 ['finding-authors-epochs-no-ica']
The authors' epochs (immediate repeats of familiar faces) against this dataset, sharp filter, no component removed:
    sub  same trial counts  gain frontal  gain other  r, 1-28 Hz  frontal power, authors/no ICA  frontal power, ICA/no ICA  rank, authors  rank, ICA  expected with ICA
sub-002               True        1.0002      1.0001      1.0000                         1.0001                     0.2054             70         68                 68
sub-003               True        0.9997      0.9996      1.0000                         1.0000                     0.1514             70         68                 68
sub-004               True        0.9995      0.9999      1.0000                         1.
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results; sed -n '141,420p' bi6mro0jf.txt | grep -v "seed [2-5]\|^$" | cut -c1-260
```

```
usual cluster test           reproduced           reproduced [(220, 1500)] [(180, 1500)]
       O2b, usual test partially_reproduced partially_reproduced [(260, 1500)] [(200, 1500)]
              EOG rule           reproduced           reproduced [(200, 1500)] [(180, 1500)]
           either rule           reproduced           reproduced [(200, 1500)] [(180, 1500)]
                no ICA           reproduced           reproduced [(220, 1500)] [(200, 1500)]
no ICA, default filter partially_reproduced partially_reproduced [(280, 1500)] [(200, 1500)]
     V1 ten iterations partially_reproduced partially_reproduced [(200, 1500)] [(180, 1260)]
     V2 tolerance 1e-4           reproduced           reproduced [(220, 1500)] [(180, 1500)]
  V3 1000 permutations           reproduced           reproduced [(220, 1500)] [(180, 1500)]
FN-FI: peak group mean 0.725 at 700 ms (reference 0.5); mean over the window 200 to 1500 ms 0.628, above reference in 18 of 18 participants, d = 2.52
   reported (200, 1500), measured (220, 1500): reproduced
UN-UI: peak group mean 0.671 at 600 ms (reference 0.5); mean over the window 200 to 1500 ms 0.599, above reference in 18 of 18 participants, d = 1.47
   reported (200, 1500), measured (180, 1500): reproduced
adopted: reproduced ; five seeds: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
other outcome under these seeds: none ; under these readings of the open details: {'O2b default filter': 'partially_reproduced', 'O3b not smoothed': 'partially_reproduced', 'O1b and O3b': 'partially_reproduced', 'O2b, usual test':
#### out 32 ['claim:fig2a-new-immediate-scrambled']
               reading              outcome         overlap only                       SN-SI
               adopted partially_reproduced partially_reproduced [(300, 1060), (1180, 1400)]
   O1b authors' epochs partially_reproduced partially_reproduced [(300, 1060), (1260, 1380)]
    O2b default filter partially_reproduced partially_reproduced               [(280
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results; sed -n '28,190p' b4jlcrl40.txt | cut -c1-420
```

```
V1 ten iterations partially_reproduced [(120, 460)]
       V3 1000 permutations partially_reproduced [(120, 460)]
        V4 t-test, smoothed partially_reproduced [(120, 440)]
         usual cluster test partially_reproduced [(120, 460)]
            O7d, usual test partially_reproduced [(140, 360)]

adopted: partially_reproduced ; five seeds: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
other outcome under these readings of the open details: {'O9 both': 'undefined'} ; under these variants: none
layer 14, reported 160 to 1000 ms: mean valid similarity 0.039, above zero in 12 of 18 participants, d = 0.20
reported (160, 1000); measured ('partially_reproduced', 120, 460)


#### md 26
**Result: partially reproduced, resting on an assumption.** Valid similarity at layer 14 is significant from 120 to 460 ms,
where 160 to 1000 ms is reported. Both edges are out of tolerance. All five seeds and every reading that is defined give
this outcome.

#### md 27
## fig4a-fatigue-early-layers

[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results; sed -n '191,420p' b4jlcrl40.txt | cut -c1-420
```

```
> to 680 ms in layer 8.

Part (i), no cluster in the seven other layers, is judged with layer 16 ranked by signed value, as the criterion fixes
(O8 a); the column `layer 16 signed` shows it.

#### out 37 ['claim:fig4a-sharpening-almost-none']
                    reading        outcome       layer 2        layer 4      layer 6                  layer 8                 layer 10     layer 12                 layer 14                 layer 16
                    adopted not_reproduced            []             []           []             [(140, 280)]             [(140, 280)] [(140, 280)]             [(140, 300)]             [(140, 360)]
                     seed 2 not_reproduced            []             []           []                       []             [(140, 280)] [(140, 280)]             [(140, 280)]             [(120, 380)]
                     seed 3 not_reproduced            []             []           []                       []             [(140, 280)] [(140, 280)]             [(140, 300)] [(140, 220), (240, 360)]
                     seed 4 not_reproduced            []             []           []                       []             [(140, 280)] [(160, 220)]             [(140, 300)]             [(120, 440)]
                     seed 5 not_reproduced            []             []           []             [(140, 200)]             [(140, 280)] [(140, 280)]             [(140, 300)] [(140, 240), (260, 340)]
        O1b authors' epochs not_reproduced            []             [] [(160, 200)]             [(140, 280)]             [(140, 300)] [(140, 300)]             [(140, 340)] [(140, 220), (240, 360)]
                O1b and O2b not_reproduced            []             [] [(140, 180)]             [(140, 280)]             [(140, 300)] [(140, 280)]             [(140, 320)] [(120, 200), (260, 360)]
O3b accuracies not smoothed not_reproduced            []             [] [(140, 180)]             [(140, 260)]             [(140, 280)] [(140, 280)]             [(140, 280)] 
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep "seed [2-5]" ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bi6mro0jf.txt | cut -c1-210; python3 $TMPDIR/out.py reproduce_lu_2023_fig4.ipynb 51 60 md | sed -n '/^By the count/,$p'; cat entries/lu-2023/README.md | sed -n 1,75p
```

```
seed 2           reproduced           reproduced [(220, 1500)] [(180, 1500)]
                seed 3           reproduced           reproduced [(220, 1500)] [(180, 1500)]
                seed 4           reproduced           reproduced [(200, 1500)] [(180, 1500)]
                seed 5           reproduced           reproduced [(220, 1500)] [(180, 1500)]
                seed 2 partially_reproduced partially_reproduced [(280, 1060), (1320, 1400)]
                seed 3 partially_reproduced partially_reproduced [(300, 1080), (1180, 1400)]
                seed 4 partially_reproduced partially_reproduced [(280, 1060), (1260, 1400)]
                seed 5 partially_reproduced partially_reproduced [(300, 1080), (1200, 1400)]
                seed 2 partially_reproduced partially_reproduced                                     [(600, 1040)]
                seed 3 partially_reproduced partially_reproduced                                     [(620, 1020)]
                seed 4 partially_reproduced partially_reproduced                                     [(600, 1000)]
                seed 5 partially_reproduced partially_reproduced                         [(600, 860), (880, 1040)]
                seed 2 partially_reproduced           reproduced               [(260, 1480)]               [(240, 880), (1060, 1180)]
                seed 3 partially_reproduced partially_reproduced               [(260, 1480)]               [(220, 860), (1060, 1160)]
                seed 4 partially_reproduced           reproduced               [(260, 1480)]               [(220, 880), (1060, 1140)]
                seed 5 partially_reproduced partially_reproduced               [(240, 1480)]               [(240, 860), (1060, 1160)]
                seed 2 partially_reproduced partially_reproduced             [(660, 900)]
                seed 3 partially_reproduced partially_reproduced [(540, 620), (640, 920)]
                seed 4 partially_reproduced partially_reproduced [(540, 600), (680, 900)]
      
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/yd.py <<'E'
import yaml
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, False)
def dump(d): return yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=110)
E
python3 - <<'E'
import sys,os,yaml,difflib
sys.path.insert(0,os.environ['TMPDIR']); import yd
s=open('attempts/lu-2023-01.yaml').read(); t=yd.dump(yaml.safe_load(s))
d=list(difflib.unified_diff(s.splitlines(),t.splitlines(),lineterm='',n=0)); print(len(d)); print('\n'.join(d[:20]))
E
grep -n -i "assumed\|seed_sensitive\|ASSUMPTION" docs/protocol.md | head -30; date -u
```

```
0

26:stated as an assumption, and the outcome is marked as resting on it.
133:     adopts the reading the paper best supports, as an assumption, or blocks
136:     choice the paper does not make is marked as resting on an assumption.
227:   assumption and also give results per session.
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
337:     assumption.
344:     differ, and what was assumed), and add a `methods_unavailable` finding
422:  set `seed_sensitive: true` on the outcome (step 5).
426:  passage of the paper it was taken from (author, step 1.6), an assumption
537:- **`assumed`**: `true` on an outcome that rests on an assumption about a
538:  method the paper leaves open (step 1.6); a deviation says what was assumed
544:- **`seed_sensitive`**: `true` on an outcome that is not the same under all
779:   assumption; that
781:   run under every reading the paper allows; that each assumption is
786:   claims file; units; leakage between training and test data; the statistics; anything assumed and never
798:   assumption an outcome rests on (`assumed`) is stated and reasonable.
Fri Jan  1 02:54:15 UTC 2027
```

**Agent**

No mismatches, and the YAML round-trips exactly. Writing the record now.

**Agent calls Bash**

```bash
cd  cp attempts/lu-2023-01.yaml $TMPDIR/record-round1.yaml
cat > $TMPDIR/rec.py <<'E'
import sys,os,yaml
T=os.environ['TMPDIR']; sys.path.insert(0,T); import yd
d=yaml.safe_load(open(T+'/record-round1.yaml')); O={o['claim']:o for o in d['outcomes']}
# ---------- deviations
O1=("The Methods (Data and experimental information) say only that ICA in EEGLAB removed blinks and eye movements. "
"Assumed here are extended Infomax (fitted by Picard on every fourth sample) and removal of the components that ICLabel calls eye "
"with a probability of at least 0.9, one or two per participant, a standard automatic choice. It leaves the blinks of sub-006. "
"The authors' own epochs (OSF unhzm, EEGdata.zip), a rule based on the EOG channels, either rule, and no ICA are shown as other readings.")
O2=("The Methods say 'band-pass filtering to retain data within the 0.1 to 30 Hz range' and give no design. Assumed is a zero-phase filter that "
"keeps nothing outside that range, applied to each run before ICA. It was chosen after verification round 1 because the authors' deposited epochs "
"match it below 1 Hz and do not match EEGLAB's default filter, which round 1 used. The choice was made on the signals, before the claims were decoded with it. "
"The default filter is shown as another reading.")
O3="Accuracies are smoothed over 5 x 5 bins, the default the authors' code leaves on (eeg/decoding.py); the text does not mention it. Unsmoothed accuracies are shown as the other reading."
M4="The cluster test keeps the observed clusters fixed in every permutation, as the authors' code does and as M4 of the claims file fixes. The Methods do not say so, and the usual test, which forms clusters anew, is shown as another reading."
f2=list(O)[:13]; f4=list(O)[13:]
mark={'fig2a-new-immediate-faces':'O2 O3','fig2a-new-delayed-familiar':'O2 M4','fig2a-new-delayed-familiar-over-scrambled':'O1 O3',
 'fig2a-immediate-delayed-above-chance':'O1','fig2a-immediate-delayed-faces-over-scrambled':'O1 O2','fig2b-new-delayed-minimal':'O2 M4','fig2b-familiar-more-substantial':'O2'}
for c in f2:
    m=mark.get(c,'').split(); old=O[c]['deviations']
    new=[("ASSUMPTION (%s). "%k if k in m else k+'. ')+v for k,v in (('O1',O1),('O2',O2),('O3',O3))]
    new+=[x for x in old if x.startswith('O4')]; assert len(new)==4
    new+=[("ASSUMPTION (M4). " if 'M4' in m else 'M4. ')+M4]+[x for x in old if x.startswith('V1') or x.startswith('Each pair')]
    assert len(new)==7; O[c]['deviations']=new
    O[c].pop('assumed',None); O[c].pop('seed_sensitive',None)
def put(c,out,notes,measured=None,assumed=False,seed=False):
    o=O[c]; o['outcome']=out; o['notes']=notes
    new={}
    for k in ('claim','outcome','notebook','output'): new[k]=o[k]
    if measured is not None: new['measured']=measured
    if assumed: new['assumed']=True
    if seed: new['seed_sensitive']=True
    new['notes']=notes; new['deviations']=o['deviations']
    o.clear(); o.update(new)
R,P,N='reproduced','partially_reproduced','not_reproduced'
QF=" Question for the paper's authors, which filter was applied? See the findings."
put('fig2a-new-immediate-faces',R,"Familiar faces are decoded from 220 to 1500 ms and unfamiliar faces from 180 to 1500 ms, all within tolerance. Over the five seeds the familiar onset is 200 or 220 ms and the other edges do not change. Mean accuracy over 200 to 1500 ms is 0.628 for familiar and 0.599 for unfamiliar faces, above 0.5 in 18 of 18 participants for both. The authors' epochs, either rule for eye components and the usual cluster test agree. Partially reproduced in round 1 with EEGLAB's default filter, where the familiar onset is 260 ms. Without smoothing unfamiliar faces are decoded to 1240 ms only, also partially reproduced."+QF,[220,1500,180,1500],True)
put('fig2a-new-immediate-scrambled',P,"Scrambled faces are decoded from 300 to 1060 and from 1180 to 1400 ms. The onset is 60 ms earlier than reported (tolerance 36 ms). The last offset is within tolerance of reading (a), 1500 ms in the text, and the first interval ends at reading (b), about 1060 ms in Figure 2A. The outcome is the same under both, under all five seeds (onset 280 or 300 ms, offset 1400 ms) and under every reading. Mean accuracy over 360 to 1500 ms is 0.543, above 0.5 in 16 of 18 participants.",[300,1400])
put('fig2a-new-immediate-familiar-over-unfamiliar',P,"Familiar is above unfamiliar from 600 to 800 and from 880 to 1020 ms. The first onset is within tolerance and the last offset is 200 ms early (tolerance 122 ms). Over the five seeds the first onset is 600 to 620 ms and the last offset 1000 to 1040 ms. The mean difference over 620 to 1220 ms is 0.052, positive in 13 of 18 participants (d = 0.74). Every reading gives this outcome.",[600,1020])
put('fig2a-new-immediate-faces-over-scrambled',P,"Familiar is above scrambled from 240 to 1480 ms, as reported. Unfamiliar is above scrambled from 220 to 1000 ms, close to the reported 240 to 960 ms, and again from 1040 to 1180 ms, which the paper does not report and rule W counts, so its offset is out of tolerance. Over the five seeds the familiar onset is 240 or 260 ms, the unfamiliar onset 220 or 240 ms and its offset 1140 to 1180 ms. The mean differences over the reported windows are 0.090 and 0.073, positive in 18 of 18 participants. Every reading gives this outcome.",[240,1480,220,1180])
put('fig2a-new-delayed-familiar',P,"Familiar faces, new against delayed, are decoded from 660 to 920 ms. The onset is the reported one and the offset is 240 ms early (tolerance 116 ms); the interval reported from 1100 to 1160 ms is not found. All five seeds give this outcome, with a first onset of 540 to 680 ms and a last offset of 900 or 920 ms. The effect is weak. The group mean peaks at 0.550, and over 660 to 1160 ms it is 0.536, above 0.5 in 15 of 18 participants. The usual cluster test gives the same interval. With the default filter that test finds nothing, and nothing is found with the default filter and no ICA, which would be not reproduced. In round 1, with the default filter, one seed of five found nothing."+QF,[660,920],True)
O['fig2a-new-delayed-familiar']['notes']=O['fig2a-new-delayed-familiar']['notes'].replace('a first onset of 540 to 680 ms','a first onset of 540 to 660 ms')
put('fig2a-new-delayed-none-unfamiliar-scrambled',R,"Neither unfamiliar nor scrambled faces have a significant cluster between new and delayed presentations from 0 to 1500 ms, under any of the five seeds, readings or variants. The highest group-mean accuracy is 0.518 (unfamiliar, 740 ms) and 0.502 (scrambled, 1120 ms). Data with no effect give about 0.484 with this decoding, so the test against 0.5 could miss a small effect. Before the image, from -500 to -380 ms, unfamiliar faces do have a cluster, which the claim does not concern.")
put('fig2a-new-delayed-familiar-over-scrambled',P,"Familiar is above scrambled from 420 to 920 ms, which contains the reported 580 to 800 ms and is longer at both ends (tolerances 58 and 80 ms). Over the five seeds the onset is 420 to 460 ms and the last offset 820 to 1220 ms. The mean difference over the reported window is 0.052, positive in 16 of 18 participants. The authors' epochs give 560 to 900 ms, and without smoothing 560 to 740 and 840 to 880 ms, the one combination of readings that reproduces the claim. Question for the paper's authors, were eye components removed from the data behind Figure 2, and if so how were they chosen?",[420,920],True)
put('fig2a-immediate-delayed-above-chance',P,"Familiar faces are decoded from 280 to 1160 ms and unfamiliar faces from 240 to 1000 ms, as reported. Scrambled faces are decoded from 480 to 900 ms, with the reported offset and an onset 80 ms early (tolerance 56 ms). Over the five seeds that onset is 480 to 520 ms, and one seed gives reproduced. The authors' epochs (scrambled 540 to 900 ms) and no ICA also give reproduced. With the default filter scrambled faces are decoded from 520 to 600 ms only. Question for the paper's authors, were eye components removed from the data behind Figure 2, and if so how were they chosen?",[280,1160,240,1000,480,900],True,True)
put('fig2a-immediate-delayed-faces-over-scrambled',R,"Familiar is above scrambled from 440 to 840 ms and unfamiliar from 420 to 760 ms, all within tolerance. Four of five seeds give this outcome. The fifth adds an interval for familiar faces from 1060 to 1120 ms and is partially reproduced. The mean differences over the reported windows are 0.101 and 0.082, positive in 17 and 16 of 18 participants. No smoothing and the usual cluster test agree. On the authors' epochs, with the EOG rule and with no ICA the windows match too, but familiar faces also differ just after 0 ms, which rule W counts, and the outcome is partially reproduced. Partially reproduced in round 1 with the default filter, where the differences last to 1160 and 1200 ms."+QF,[440,840,420,760],True,True)
put('fig2b-new-immediate-most-pronounced',R,"Under both readings New vs. Immediate is the largest pair for all three face types. (a) Significant cells of 5625, New vs. Immediate, New vs. Delayed, Immediate vs. Delayed, are 2607, 207, 902 for familiar, 2180, 0, 675 for unfamiliar and 938, 0, 327 for scrambled faces. (b) Mean accuracies are 0.543, 0.500, 0.510; 0.532, 0.501, 0.514; 0.507, 0.491, 0.497. All five seeds and every reading agree.")
put('fig2b-new-delayed-minimal',R,"New vs. Delayed has the fewest significant cells for all three face types, 207 of 5625 (3.7%) for familiar and none for unfamiliar and scrambled faces. Over the five seeds the familiar count is 145 to 236, and with the authors' epochs 311. Every reading agrees except the default filter with the usual cluster test, where scrambled faces have no cell for Immediate vs. Delayed either, a tie that gives partially reproduced.",None,True)
put('fig2b-familiar-more-substantial',R,"By significant cells, reading (a), familiar is the largest face type for all three presentation pairs, 2607 against 2180 and 938, 207 against 0 and 0, and 902 against 675 and 327. By mean accuracy, reading (b), it leads only for New vs. Immediate (in two pairs under three of the five seeds). All five seeds, the authors' epochs and the usual cluster test give this outcome. Partially reproduced in round 1 with the default filter, where unfamiliar has more cells for Immediate vs. Delayed (1634 against 1202). Familiar has the highest mean in 6 to 11 of 18 single participants."+QF,None,True)
put('suppression-diminishes-with-delay',R,"Significant bins of 75, New vs. Delayed against New vs. Immediate, are 13 against 64 for familiar, 0 against 66 for unfamiliar and 0 against 49 for scrambled faces. Group-mean accuracies are 0.517 against 0.614, 0.507 against 0.589 and 0.490 against 0.536. Over the five seeds the first count is 12 to 18. Every reading agrees. The test compares pooled conditions, as the paper does, and not each image with its own first presentation.")
# ---------- figure 4
def sub(x):
    if x.startswith('O1 to O3.'):
        return "O1 to O3. The EEG is filtered, cleaned and decoded as for the Figure 2 claims (a filter that keeps only 0.1 to 30 Hz and ICA with automatic selection of eye components, both assumptions; accuracies smoothed as in the authors' code). The authors' own epochs, the default filter without ICA, and unsmoothed accuracies are shown as other readings. The default filter with ICA was not run for Figure 4 after round 1."
    if x.startswith('ASSUMPTION (O9). The untrained'):
        return "ASSUMPTION (O9). The untrained network has the usual VGG-16 initialisation (weights drawn as in torchvision, zero biases) and dropout left on, which is unusual. Figure S2B shows grain over the RDMs of layers 14 and 16 only, which dropout produces here and evaluation mode does not; layer 14 is grainier here than in the figure. PyTorch's plain layer initialisation and no dropout are shown as other readings. With both, one component holds over 95% of the variance at layer 16, and at layer 14 for the Fatigue model, and the similarity there is undefined."
    if x.startswith('ASSUMPTION (O5)'):
        return "ASSUMPTION (O5). Equation 1 and Modified DCNN RDMs give alpha and beta opposite meanings. The meanings in the sentences are followed (90% of nodes, coefficient 0.5 or 0.05). Figure S3A does not decide between the two. The reading by symbol is shown."
    if x.startswith('ASSUMPTION (O6, O7)'):
        return x+" Nodes are not standardised before the PCA, as the text does not mention it. Standardised nodes are shown as another reading; they bring layer 2 within tolerance of 307 components and give the Sharpening RDMs blocks that Figures S3B and S3D do not have."
    if x.startswith('ASSUMPTION (O8)'):
        return x.replace('because only then does its Sharpening RDM look like that of layer 14, as in Figure S3B','because only then do the Sharpening RDMs of layer 16 lack blocks for immediate repeats, as in Figures S3B and S3D')
    return x
for c in f4: O[c]['deviations']=[sub(x) for x in O[c]['deviations']]
for c in f4[1:]: O[c]['deviations'].insert(-2,'M4. '+M4)
O['layer2-pca-307']['deviations'].insert(1,"ASSUMPTION (O7). Nodes are not standardised before the PCA, as the text does not mention it. Standardised nodes are shown as another reading and bring the count within tolerance.")
QS=" Questions for the paper's authors are in the findings (weights, image preparation, standardisation, untrained network, ranking at layer 16)."
put('layer2-pca-307',N,"214 components hold over 95% of the variance of VGG-Face layer 2, against 307. Other image preparations give 200 (short side 256, central crop), 221 (nearest neighbour), 152 (0 to 255, no mean removed), 215 (ImageNet normalisation), 199 (with the coloured border of the authors' script) and 215 (before the ReLU). If each node is first divided by its standard deviation, which the Methods do not mention, the adopted input gives 286, within tolerance, and the other inputs 266 to 311. The first 307 components hold 97.8 to 98.9% of the variance. The images are those of the dataset, identical to those in the authors' deposit, so the difference comes from the weights, the image preparation or the PCA. Question for the paper's authors, which port of VGG-Face was used, how were the images resized and normalised, and were the nodes standardised before the PCA?",214,True)
put('fig4a-fatigue-layer16',P,"Significant from 120 to 460 ms (reported 200 to 1320 ms), the same under all five seeds. The mean over the reported window is 0.029, above zero in 10 of 18 participants. Every reading that is defined gives this outcome, with onsets of 100 to 140 ms and offsets of 440 to 660 ms. The shorter duration does not come from the EEG preprocessing, since the authors' epochs give 120 to 480 ms."+QS,[120,460],True)
put('fig4a-fatigue-layer14',P,"Significant from 120 to 460 ms (reported 160 to 1000 ms). Over the five seeds the offset is 440 or 460 ms. The mean over the reported window is 0.039, above zero in 12 of 18 participants. Every reading that is defined gives this outcome."+QS,[120,460],True)
put('fig4a-fatigue-early-layers',P,"Layer 2 is significant from 400 to 1100 ms, layer 4 from 120 to 440 and 1400 to 1500 ms. Only the first onset of layer 4 is within tolerance. The effect is small (group mean at most 0.031 and 0.041) and depends on the untrained network drawn. Three of the five seeds find nothing at layer 2 and give not reproduced. Coefficient 0.9 (O5 b), alone or with all nodes, standardised nodes, and activations before the ReLU give not reproduced as well. This is the weakest outcome of Figure 4."+QS,[400,1100,120,1500],True,True)
put('fig4a-fatigue-layers-10-12',P,"Layers 10 and 12 are both significant from 120 to 460 ms. Of the four windows, only the early one of layer 12 (260 to 560 ms) is overlapped. The early window of layer 10 (480 to 560 ms) and both late windows (1380 to 1500 ms) are not, and in the late window the mean is -0.079 and -0.096. No single value answers to the late windows, so none is given under measured. Every seed and every reading gives this outcome."+QS,None,True)
put('fig4a-fatigue-none-layers-6-8',N,"Layer 6 is significant from 100 to 460 ms and layer 8 from 120 to 460 ms, with largest mean valid similarities of 0.137 (300 ms) and 0.331 (180 ms). All five seeds and every reading find a significant cluster in both layers, and so does the usual cluster test."+QS,None,True)
put('fig4a-sharpening-almost-none',N,"Part (i) fails. Layers 10 and 12 are significant from 140 to 280 ms, layer 14 from 140 to 300 ms, and layer 16, ranked by signed value as the criterion fixes, from 100 to 580 ms (by absolute value 140 to 360 ms). Part (ii) fails too. Layer 8 is significant from 140 to 280 ms, in two seeds of five, and at 640 to 680 ms its mean is -0.269. All five seeds and every reading that is defined give this outcome. With the usual cluster test the intervals of layers 8 to 14 are gone and that of layer 16 stays under either ranking, so part (i) then fails on layer 16 alone."+QS,[140,280],True)
put('fig4b-fatigue-layer16-extensive',P,"About 1570 of 5625 cells are significant (28%), with a peak group mean of 0.387. The diagonal is significant from 120 to 460 ms, 8 of the 35 bins from 300 to 1000 ms. The rest of the effect lies off the diagonal, between early and later times. Over the five seeds there are 1467 to 1701 cells and always 8 bins. Plain initialisation comes nearest to the paper, with 2320 cells and 18 bins. Every reading that is defined gives this outcome."+QS,None,True)
put('fig4b-sharpening-layer16-weak',R,"Sharpening has about 270 significant cells against 1570 for Fatigue and a peak of 0.099 against 0.387. Its clusters are small, and the usual cluster test finds none. Over the five seeds it has 108 to 530 cells against 1467 to 1701, and peaks of 0.078 to 0.255 against 0.359 to 0.387. With signed ranking it has more cells (2114 against 1226) and a lower peak, which gives partially reproduced. Every other reading that is defined gives this outcome."+QS,None,True)
put('fatigue-over-sharpening',R,"Fatigue has a significant cluster in 8 layers and 159 significant bins, Sharpening in 5 layers and 40 bins. Over the five seeds these are 6 to 8 layers and 98 to 159 bins against 4 or 5 layers and 32 to 40 bins. The usual cluster test gives 8 layers and 154 bins against 1 and 11. The direct comparison of the authors' code finds Fatigue higher in some interval at every layer and Sharpening at none. Activations before the ReLU give 7 layers and 97 bins against 8 and 120, not reproduced; every other reading that is defined gives this outcome. The outcome holds on the counts the criterion asks for and not for the pattern of Figure 4A. Of Fatigue's 159 bins, 124 lie before 500 ms, layers 6 and 8 are among them, and from 600 to 860 ms its mean similarity is negative at layers 4 to 16."+QS,None,True)
# ---------- findings
F=d['findings']; n0=len(F)
assert F[5]['output']=='finding-authors-epochs-no-ica' and F[7]['output']=='finding-cluster-test' and F[9]['kind']=='paper_inconsistency' and F[11]['output']=='claim:layer2-pca-307'
F[5]['statement']="The Methods say that ICA removed blinks and eye movements. The epochs the authors deposited (OSF unhzm, EEGdata.zip), which their decoding script reads, equal the dataset's recordings after a band-pass filter alone (from 1 to 28 Hz, gain 0.999 to 1.001 and correlation above 0.999 in every participant). Their frontal power is 99.8 to 100.1% of that without ICA, where removing eye components leaves 4 to 75%. They keep their full rank of 70, which removing a component would lower. They show no sign of a removed component."
F[6]['statement']="Question for the paper's authors. Were the results of Figures 2 and 4 computed from the deposited epochs, or from others with eye components removed, and which algorithm and rule were used to choose the components? One claim that is partially reproduced here (fig2a-immediate-delayed-above-chance) is reproduced on the deposited epochs, and one that is reproduced here (fig2a-immediate-delayed-faces-over-scrambled) is partially reproduced on them."
F[7]['statement']="The cluster-based permutation test that the paper's code calls (NeuroRA) shuffles each time point independently and keeps the observed clusters fixed in every permutation. The Methods do not say this. It ignores the correlation between neighbouring time points. On data with no effect it finds a significant cluster in 13.0% of 300 draws, against 6.0% for a test that changes the sign of whole time courses and forms clusters anew. With the adopted readings the usual test changes no outcome here."
F[9]['statement']="The Results give 360 to 1500 ms for the decoding of new against immediate scrambled faces, and the markers of Figure 2A end at about 1060 ms. Here a first interval ends at 1060 ms and a second one runs from 1180 to 1400 ms."
F[11]['statement']="The authors' deposit lists a dcnn folder that is not in it, with the scripts that extracted and modified the network's activations. Questions for the paper's authors. Which port of VGG-Face was used, how were images resized and normalised, and were the nodes standardised before the PCA (layer 2 gives 214 components here, 286 with standardised nodes, and 307 in the paper)? How was the untrained VGG-16 initialised, was dropout active, and was one network used or several? How were the negative activations of layer 16 ranked, were layers 2 to 14 taken after the ReLU, and did n count all nodes or the active ones?"
nb2,nb4='reproduce_lu_2023_fig2.ipynb','reproduce_lu_2023_fig4.ipynb'
F+=[dict(kind='methods_unavailable',notebook=nb2,output='finding-authors-epochs-no-ica',statement="The Methods do not describe the band-pass filter. The epochs the authors deposited match a filter that keeps nothing outside 0.1 to 30 Hz (epoch means correlate at 0.953 to 0.997) and not EEGLAB's default filter (0.605 to 0.966), which lets more slow drift through. The choice decides three outcomes of Figure 2. Question for the paper's authors, which filter was applied?"),
 dict(kind='other',about='paper',notebook=nb2,output='finding-decoding-bias',statement="The decoding of the paper's code splits trials into training and test sets without balancing the conditions. With shuffled labels it gives a mean accuracy of 0.484 and 0.483 and not 0.5, here for two pairs of conditions. Tests against 0.5 are therefore conservative, and group means slightly below 0.5 are expected without an effect."),
 dict(kind='paper_inconsistency',notebook=nb4,output='claim:fig4b-sharpening-layer16-weak',statement="Equation 1 orders activations by value, which ranks the negative activations of layer 16 lowest. Ranked so, the Sharpening RDMs of layer 16 have strong blocks for immediate repeats here, and Figures S3B and S3D show none. Ranked by absolute value they have none. The ranking decides fig4b-sharpening-layer16-weak. Question for the paper's authors, how was layer 16 ranked?")]
# ---------- verification
V=[]
def v(c,out,reason,resp): V.append(dict(claim=c,agrees=True,outcome=out,reason=reason,response=resp))
CH="Outcome changed to reproduced. "
WHY="The filter was varied as problem 1 asks. The authors' epochs match a filter that keeps nothing outside 0.1 to 30 Hz and not EEGLAB's default one, so the sharp filter is now the adopted reading of O2, chosen on the signals before decoding with it. The default filter is kept as reading O2b. "
v(f2[0],P,"UN-UI runs 200–1500 ms, as reported. FN-FI starts at 260 ms (allowed 200 ± 20), and the weaker outcome counts (cell 24). With the authors' epochs it is reproduced. Problem 1: the high-pass filter is not varied; the likely source is content outside the compared band, probably slow drift below 1 Hz.",CH+WHY+"The familiar onset is then 220 ms under ICA. Under O2b it is 260 ms and the claim is partially reproduced.")
v(f2[1],P,"Measured 280–1060 ms. The offset matches the figure (1060), but the onset is outside 360 ± 36 under every reading (cell 26).","No change of outcome. With the new filter the onset is 300 ms and a second interval ends at 1400 ms.")
v(f2[2],P,"680–800 and 900–1000 ms. The onset is within tolerance, but the offset of 1000 is outside 1220 ± 122 (cell 28).","No change of outcome. The intervals are now 600 to 800 and 880 to 1020 ms.")
v(f2[3],P,"F>S starts at 420 ms (reported 240). U>S starts at 280 ms and its last interval ends at 1500 ms (reported 960) (cell 30).","No change of outcome. With the new filter F>S matches (240 to 1480 ms), and U>S still has an extra interval, to 1180 ms.")
v(f2[4],P,"Fragile. 680–740 and 840–900 ms; the offset misses 1160 ± 116. There is no cluster in seed 4, the EOG rule, no ICA, ten iterations or the usual cluster test (cell 32). Problem 2: under the usual test the claim would be not reproduced. Problem 10: cell 32 prints True for all formal readings agreeing although seed 4 gives not_reproduced.","No change of outcome. With the new filter all five seeds, the EOG rule, no ICA, ten iterations and the usual cluster test find the effect, so it is no longer marked as sensitive to the seed. It is marked as resting on the filter and the test, since the default filter with the usual test finds nothing. Seeds, readings and variants are now reported apart for every claim.")
v(f2[5],R,"No cluster under any reading. Peak means are 0.511 and 0.495 (cell 34). Problem 9: decoding is biased below chance, about 0.478 on pure noise, which makes tests against 0.5 conservative; the notebook does not mention it.","No change of outcome. The bias is now measured with shuffled labels on the real recordings (0.484 and 0.483) and the conclusion says that the test could miss a small effect.")
v(f2[6],P,"Measured 460–1160 ms against 580–800; overlaps, both edges out (cell 36).","No change of outcome. Now 420 to 920 ms.")
v(f2[7],P,"FI-FD (280–1160) matches. UI-UD has an extra interval ending at 1500 ms. SI-SD is only 520–600 ms (reported 560–900) (cell 38). Problem 1: the claim moves to reproduced with the authors' epochs.","No change of outcome. "+WHY+"UI-UD then matches (240 to 1000 ms) and SI-SD runs from 480 to 900 ms, an onset 80 ms early. One seed of five gives reproduced, so the outcome is now marked as sensitive to the seed.")
v(f2[8],P,"Onsets of 440 and 400 ms are within tolerance. Last offsets of 1160 and 1200 ms are not (reported 840 and 780) (cell 40).",CH+WHY+"The offsets are then 840 and 760 ms. One seed of five gives partially reproduced, and so do the authors' epochs, so the outcome is marked as sensitive to the seed and as resting on an assumption.")
v(f2[9],R,"N-I is largest for all three face types on both measures, under every reading (cell 45).","No change of outcome. The matrices are now also tested with the usual cluster test, which agrees.")
v(f2[10],R,"N-D has 39, 0 and 0 significant cells of 5625, the fewest for every face type (cell 47).","No change of outcome. Now 207, 0 and 0 cells. The default filter with the usual cluster test gives a tie for scrambled faces, so the outcome is marked as resting on an assumption.")
v(f2[11],P,"Holds for N-I and N-D. In I-D, unfamiliar exceeds familiar (1634 vs 1202 cells) (cell 49). With the authors' epochs it is reproduced. Problem 1: UI-UD has 688 cross-temporal cells with the authors' epochs and 1668 with \"no ICA\".",CH+WHY+"Familiar then has the most cells in all three pairs (902 against 675 in I-D). UI-UD without ICA now has 718 cells. By mean accuracy familiar leads in one pair only, which the notes state.")
v(f2[12],R,"Significant bins, N-D vs N-I: 6 vs 62, 0 vs 65, 0 vs 39 (cell 51).","No change of outcome. Now 13 against 64, 0 against 66 and 0 against 49.")
v(f4[0],N,"214 components against 307 ± 30.7. The input variants give 152 to 221 (cell 5). Problem 4: the count means the weights, image preparation or PCA differ from the paper's. All nine other Figure 4 outcomes rest on this unvalidated network. Their mismatches cannot be put down to the paper.","No change of outcome. Counts for standardised nodes were added, 286 for the adopted input, within tolerance. They are carried through Figure 4 as a reading and not adopted, because the Methods do not mention them and the RDMs then look less like Figure S3. The summary now says that the mismatches of Figure 4 cannot be put down to the paper. Another port of VGG-Face was not tried, because no second port was among the inputs of this attempt.")
v(f4[1],P,"120–460 ms against 200–1320; overlaps, both edges out (cell 18). Problem 5: the \"O9 both\" rows at layer 16 are undefined, not \"not_reproduced\".","No change of outcome. The component counts of every untrained network are printed. With both settings one component is kept at layer 16, and the row now reads undefined. The test refuses undefined input.")
v(f4[2],P,"120–440 ms against 160–1000 (cell 20). Problem 5: layer 14 in the \"O9 both\" row may have the same fault.","No change of outcome. Layer 14 has the same fault for the Fatigue model, and the row now reads undefined.")
v(f4[3],P,"Layer 2: 160–260 and 380–1320 ms. Layer 4: 120–440 ms only. Not reproduced under seed 2, O5b, O5b with O6b, or pre-ReLU (cell 22).","No change of outcome. With the new filter layer 2 runs from 400 to 1100 ms, and three of five seeds and standardised nodes also give not reproduced. The conclusion calls it the weakest outcome of Figure 4.")
v(f4[4],P,"Only layer 12's early window is overlapped. The other three of four windows fail, and mean similarity is negative in both late windows (cell 24).","No change.")
v(f4[5],N,"Both layers have a cluster at 120–440 ms, and both have clusters under every reading (cell 26).","No change of outcome. The usual cluster test is now a row of the table and agrees.")
v(f4[6],N,"Part (i) fails: clusters in layers 10, 12, 14 and signed layer 16. Layer 8 is at 140–280 ms, not 640–680 (cell 28). Problem 2: under the usual test all adopted Sharpening clusters (layers 8 to 16) also vanish. The failure of part (i) may therefore come from the test.","No change of outcome. The usual test was carried through to the outcome, signed layer 16 included. It removes the clusters of layers 8 to 14, but layer 16 stays significant under either ranking, so part (i) still fails and the outcome does not come from the test.")
v(f4[7],P,"1464 significant cells, but the diagonal is significant only at 120–460 ms, 8 of the 35 bins required (cell 33). Problem 5: the \"O9 both\" row is undefined.","No change of outcome. The row now reads undefined, and the matrices are also tested with the usual cluster test, which agrees.")
v(f4[8],R,"Depends on the reading. 97 vs 1464 cells, peak 0.086 vs 0.356. With signed ranking Sharpening has more cells (2245 vs 1057), which gives partial (cell 35). Problem 3: absolute ranking is adopted, though the claims file says signed ranking follows Equation 1. The choice is defensible and is stated. The two rankings are also mixed across claims.","No change of outcome. The modified RDMs of both networks are now shown next to a table of their blocks. Signed ranking gives blocks for immediate repeats at layer 16 that Figures S3B and S3D do not have. The conclusion says that the two claims are judged on different rankings, because the criterion of fig4a-sharpening-almost-none fixes the signed one.")
v(f4[9],R,"Criterion only. 8 vs 5 layers and 166 vs 37 bins. The pre-ReLU reading ties at 7 vs 7 and 121 vs 121 (cell 37). The timing and layers differ from the paper's. Problem 11: the claim passes on counts alone; Fatigue's clusters are mostly at 120–460 ms, include layers 6 and 8, and group-mean similarity is negative around 600–850 ms in layers 8–14. This is not the sustained pattern the paper argues from.","No change of outcome. The conclusion and the notes now say that the outcome holds on the counts and not for the pattern, with the number of bins before 500 ms and the mean similarity from 600 to 860 ms.")
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 reviewed="Round 1: the executed notebooks with the conclusions removed, the helper modules, the claims file, the paper and its supplement, and the code of NeuroRA 1.1.6.4 (transcripts/lu-2023/verifier-1-report.md). The verifier ran helper functions on synthetic input and queried OpenNeuro's API. It did not re-run the notebooks, download recordings or weights, or open the OSF deposit. It agreed with all 23 outcomes of round 1. Its opening sentence counts 7 reproduced and 13 partially reproduced, and its table, used here, has 6 and 14. Three outcomes were changed afterwards, as the responses say. The reasons are those of its table, with shortened versions of points from its list of problems; cell numbers are those of the notebooks it was given. Its points that are not on one claim were answered as follows. The signals are compared below 1 Hz and the filter is varied (problem 1). The usual cluster test is a row for every claim but layer2-pca-307 (problem 2). No outcome changes without dropout, and the text says that layer 14 is grainier than in Figure S2B (problem 6). Figure S3A is now compared and does not decide O5, so it is no longer cited for it (problem 7). The artefacts left after ICA are shown for each rule, and the text says that the adopted rule misses the blinks of sub-006 (problem 8). Its two points on the claims file, that fixed clusters (M4) come from the code alone and that O8 is fixed in one claim and open in another, are not errors in what the file says of the paper. Both are handled as open details and the claims file is unchanged.",results=V)]
assert [x['claim'] for x in V]==list(O)
# verifier outcomes must equal the round-1 outcomes it agreed with
r1={o['claim']:o['outcome'] for o in yaml.safe_load(open(T+'/record-round1.yaml'))['outcomes']}
assert all(r1[x['claim']]==x['outcome'] for x in V)
print('changed',[c for c in O if O[c]['outcome']!=r1[c]]); print(len(F)-n0,'new findings')
s=yd.dump(d); open('attempts/lu-2023-01.yaml','w').write(s)
print('rather' in s.lower(),'\u2014' in s)
def walk(x,p=''):
    if isinstance(x,dict):
        for k,y in x.items(): walk(y,p+'/'+k)
    elif isinstance(x,list):
        for i,y in enumerate(x): walk(y,p+f'/{i}')
    elif isinstance(x,str) and ': ' in x and 'verifications' not in p: print('colon',p,x[:60])
walk(d)
E
python3 $TMPDIR/rec.py && python tools/entry.py check entries/lu-2023; grep -n "round\|date\|^- \|files\|read" transcripts/lu-2023/*.md 2>/dev/null | head -5; git log -1 --format=%cd; git status --short | head -20; date -u
```

```
changed ['fig2a-new-immediate-faces', 'fig2a-immediate-delayed-faces-over-scrambled', 'fig2b-familiar-more-substantial']
3 new findings
False False
0 error(s)
transcripts/lu-2023/author-report.md:38:- One major problem, fixed in 1.1.0: in snapshots 1.0.2 to 1.0.5, `electrodes.tsv` has the positions of sub-008 and sub-014 rotated by 90 degrees.
transcripts/lu-2023/author-report.md:39:- Four minor problems in 1.1.0:
transcripts/lu-2023/author-report.md:46:- The authors' deposited epochs show no sign of the ICA the Methods describe. Three partially reproduced claims are reproduced on those epochs.
transcripts/lu-2023/author-report.md:47:- The code's cluster test finds an effect in 13.3% of draws from data with none, against 5.3% for the usual test.
transcripts/lu-2023/author-report.md:48:- The Methods and the code differ on iterations, permutations and smoothing.
Thu Dec 31 23:27:51 2026 +0000
 M attempts/lu-2023-01.yaml
 M entries/lu-2023/README.md
 M entries/lu-2023/entry.yaml
 M entries/lu-2023/facerep_eeg.py
 M entries/lu-2023/facerep_net.py
 M entries/lu-2023/reproduce_lu_2023_fig2.ipynb
 M entries/lu-2023/reproduce_lu_2023_fig4.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
[... 9 more lines not kept]
```

**Agent**

The checks pass. Last checks: one claim in the record whose row was cut off in the output, the figures themselves, and whether the executed copies still match the entry.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re,base64,os
T=os.environ['TMPDIR']
for n in ('fig2','fig4'):
    nb=json.load(open(f'executed/lu-2023/reproduce_lu_2023_{n}.ipynb'))
    for i,c in enumerate(nb['cells']):
        for k,o in enumerate(c.get('outputs',[])):
            if o['output_type']=='error': print('ERROR',n,i)
            p=o.get('data',{}).get('image/png')
            if p: open(f'{T}/{n}_{i}_{k}.png','wb').write(base64.b64decode(p)); print(n,i,k)
            t=''.join(o.get('text',''))
            for l in t.splitlines():
                if l.startswith('layer 16 signed:'): print(re.findall(r"'(?:usual cluster test|O7d, usual test|O9 both)': [^']*",l))
E
python3 - <<'E'
p='attempts/lu-2023-01.yaml'
import yaml,sys,os; sys.path.insert(0,os.environ['TMPDIR']); import yd
d=yaml.safe_load(open(p)); a=" Another port of VGG-Face was not tried, because no second port was among the inputs of this attempt."
r=[x for x in d['verifications'][0]['results'] if x['claim']=='layer2-pca-307'][0]; assert a in r['response']
r['response']=r['response'].replace(a," Another port of VGG-Face was not tried in this round."); open(p,'w').write(yd.dump(d))
E
python tools/entry.py all entries/lu-2023 | tail -5; python tools/entry.py handover entries/lu-2023 | tail -5; git diff --stat -- claims; git diff --quiet -- claims && echo claims unchanged; ls $TMPDIR/fig*_*.png
```

```
fig2 27 0
fig2 57 0
fig4 12 0
fig4 15 0
fig4 15 1
fig4 19 0
["'O9 both': [(120, 1080), (1100, 1280)], ", "'usual cluster test': [(100, 580)], ", "'O7d, usual test': [(100, 580)]}"]
fig4 41 0
0 error(s)
pass  reproduce_lu_2023_fig2.ipynb  (1276 s, reused)
pass  reproduce_lu_2023_fig4.ipynb  (2918 s, reused)
reused the executed copies of 2027-01-01 02:53 UTC: nothing the run reads has changed since (hash ac2c97a02416). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/lu-2023/handover
claims unchanged
/tmp/claude-1001/fig2_27_0.png
/tmp/claude-1001/fig2_57_0.png
/tmp/claude-1001/fig4_12_0.png
/tmp/claude-1001/fig4_15_0.png
/tmp/claude-1001/fig4_15_1.png
/tmp/claude-1001/fig4_19_0.png
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2_27_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4_15_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4_15_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2_57_0.png"
}
```

Result: no output.

**Agent**

The revision of `lu-2023-01` after round 1 is done. Three outcomes changed to reproduced, giving 9 reproduced, 11 partially reproduced and 3 not reproduced. Both notebooks passed the full re-run (21 and 49 minutes), and `entry.py check` gives 0 errors. Conclusions, README and record match the new numbers. Nothing is committed, and the claims file is unchanged.

## Outcomes that changed
These went from partially reproduced to reproduced, and all three rest on an assumption about the filter:
- `fig2a-new-immediate-faces`
- `fig2a-immediate-delayed-faces-over-scrambled`, which also depends on the seed (one of five gives partial)
- `fig2b-familiar-more-substantial`, by number of significant cells; by mean accuracy, familiar faces lead in only one of three pairs

**Cause:** the verifier suspected slow drift, and was right. The authors' own epochs match a filter that keeps nothing outside 0.1 to 30 Hz, not EEGLAB's default, which round 1 used. I chose the new filter by comparing signals, before decoding the claims with it. With the default filter, all three are still partially reproduced, and the notebook shows this.

**Marks that changed:**
- `fig2a-new-delayed-familiar` no longer depends on the seed.
- `fig2a-immediate-delayed-above-chance` now does.
- `fig2a-new-delayed-familiar` and `fig2b-new-delayed-minimal` are newly marked as resting on an assumption.

## Added or corrected
- **Usual cluster test:** it is now a row for every claim except `layer2-pca-307`, which has no such test. With the adopted readings it changes no outcome.
- **Layer 2 components:** standardising the nodes gives 286, within tolerance of 307, against 214 as adopted. I did not adopt it, because the Methods do not mention it and the results then look less like Figure S3.
- **Figure S3:** the modified networks are now compared with it. This supports the absolute ranking at layer 16, but does not settle the Fatigue parameters, so that citation is gone.
- **"O9 both" rows:** they now read undefined wherever the similarity cannot be computed.
- **Other points now shown:**
  - decoding without an effect gives about 0.484, not 0.5
  - eye artefacts remain after ICA, notably in sub-006
  - `fatigue-over-sharpening` holds on counts, not on the paper's pattern over time
- **Record:** round 1 is entered for all 23 claims, and three findings are added at the end. The verifier's opening count (7 reproduced, 13 partial) differs from its own table (6 and 14); I used the table and noted this.

## Not done
- **Another VGG-Face port** was not tried, so the Figure 4 mismatches still cannot be put down to the paper.
- **The default filter with ICA** was not re-run for Figure 4, to save time; it is shown there without ICA.
- **The verifier's two points on the claims file** (fixed clusters, and layer 16 ranking fixed in one claim but open in another) led to no edit. They do not misstate the paper, so I treated both as open details.

## End of run

77 turns, 188 minutes, $7.79 at API prices, result: success.
