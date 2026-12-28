# cowley-2024 · verifier-1 · run 48918383016

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; find . -maxdepth 3 -type f | head -50
```

```
total 276
drwxr-xr-x 6 runner runner   4096 Dec 12 03:45 .
drwxr-xr-x 8 runner runner   4096 Dec 12 03:45 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 02:18 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 02:18 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 12 03:45 .claude
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.development
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.local
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.production
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.test
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .env.test.local
drwx------ 2 runner runner   4096 Dec 12 03:45 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 02:18 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 02:18 .github
-rw-r--r-- 1 runner runner      0 Dec 12 03:45 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 02:18 .idea
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 02:18 .mcp.json
[... 62 more lines not kept]
```

**Agent**

Four notebooks. Let me read the claims file first.

**Agent calls Bash**

```bash
cd  cat cowley-2024.yaml
```

```
<persisted-output>
Output too large (59.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8b642ef5-ace1-40e6-a95d-7e977b3b2ba1/tool-results/bjr06r3hx.txt

Preview (first 2KB):
# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
# "Mapping model units to visual neurons reveals population code for social behaviour",
# doi:10.1038/s41586-024-07451-8, on dandiset 000951 ("Dataset for Mapping model units to visual
# neurons reveals population code for social behavior"; behavioural and cell population imaging
# data of Drosophila melanogaster).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):
# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and
# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;
# genetic lines of the silencing and imaging experiments). The figures themselves are not under
# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a
# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no
# expected number. The reference list is not in the text read; references cited by number (for
# example ref. 59 for the noise-corrected R2) are named by number.
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "cowley-2024.yaml"
}
```

```
1	# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
2	# "Mapping model units to visual neurons reveals population code for social behaviour",
3	# doi:10.1038/s41586-024-07451-8, on dandiset 000951 ("Dataset for Mapping model units to visual
4	# neurons reveals population code for social behavior"; behavioural and cell population imaging
5	# data of Drosophila melanogaster).
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
7	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
8	#
9	# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):
10	# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and
11	# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;
12	# genetic lines of the silencing and imaging experiments). The figures themselves are not under
13	# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a
14	# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no
15	# expected number. The reference list is not in the text read; references cited by number (for
16	# example ref. 59 for the noise-corrected R2) are named by number.
17	#
18	# Code read. github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6
19	# (2025-01-10), linked in Code availability. It holds the trained weights of the 10 knockout (KO),
20	# 10 dropout (DO) and 10 no-knockout (noKO) networks (saved_models/, Keras), the network class
[... 964 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml;d=yaml.safe_load(open('cowley-2024.yaml'));print(len(d['claims']));[print(c['id'],c.get('data')) for c in d['claims']]"
cat > $TMPDIR/rd.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f'===== CELL {i} [{c["cell_type"]}]')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain']))
            else: print('--OUT-- (non-text)', list(d.keys()))
        elif o.get('output_type')=='error': print('--ERR--',o['ename'],o['evalue'])
EOF
python3 $TMPDIR/rd.py 01_behaviour_and_data.ipynb
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8b642ef5-ace1-40e6-a95d-7e977b3b2ba1/tool-results/b7di78dro.txt

Preview (first 2KB):
36
methods-courtship-sessions None
methods-courtship-frames None
fig1e-distance-changes None
extfig1c-distance-values None
extfig1c-blind-larger elsewhere
fig1e-sine-proportion None
extfig1f-lc10a-lc9-less-song None
extfig1b-female-in-front None
extfig1g-control-years None
fig1f-behaviour-prediction with_inputs
fig1gh-mean-change-prediction with_inputs
extfig4d-ko-beats-do-nok-means with_inputs
extfig3d-ko-vs-do-nok-runs with_inputs
methods-imaging-flies None
extfig8a-reliable-combinations None
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8b642ef5-ace1-40e6-a95d-7e977b3b2ba1/tool-results/b7di78dro.txt"
}
```

```
1	36
2	methods-courtship-sessions None
3	methods-courtship-frames None
4	fig1e-distance-changes None
5	extfig1c-distance-values None
6	extfig1c-blind-larger elsewhere
7	fig1e-sine-proportion None
8	extfig1f-lc10a-lc9-less-song None
9	extfig1b-female-in-front None
10	extfig1g-control-years None
11	fig1f-behaviour-prediction with_inputs
12	fig1gh-mean-change-prediction with_inputs
13	extfig4d-ko-beats-do-nok-means with_inputs
14	extfig3d-ko-vs-do-nok-runs with_inputs
15	methods-imaging-flies None
16	extfig8a-reliable-combinations None
17	fig2-artificial-responses with_inputs
18	fig2e-noise-corrected-r2 with_inputs
19	fig2e-ko-beats-other-networks with_inputs
20	extfig8b-all-runs with_inputs
[... 572 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "cowley.py"
}
```

```
1	"""Loading and measures for Cowley et al. (2024) on dandiset 000951.
2	
3	Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), "Mapping model units
4	to visual neurons reveals population code for social behaviour", Nature,
5	doi:10.1038/s41586-024-07451-8. Claims: claims/cowley-2024.yaml.
6	
7	Data are streamed from DANDI (remfile + h5py) at the pinned version below; nothing is written to
8	disk. The trained networks come from the paper's code repository, pinned at a commit
9	(MODEL_REPO, MODEL_COMMIT), and are read over HTTPS into memory.
10	
11	Where each parameter comes from:
12	- FRAME_RATE = 30 Hz: Methods, Courtship experiments ("downsampled to 30 Hz"), and the files'
13	  starting_time rate.
14	- Courtship frames (courtship_mask): Methods, Courtship experiments, the four criteria and the 20-s
15	  centred window; the readings of the angle average (shared detail C of the claims file) are
16	  both implemented. Windows at the session edges are truncated (a standard choice; it touches the
17	  first and last 10 s of a session only).
18	- Velocities: the files' own forward, lateral and angular velocity series, per bin, converted to
19	  per second with the 30 Hz rate their descriptions give.
20	- Permutation tests: Methods, Statistical analysis (1,000 runs, two-sided, non-paired unless
[... 563 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/rd.py 02_networks_on_courtship.ipynb > $TMPDIR/nb2.txt; wc -c $TMPDIR/nb2.txt
```

```
33901 /tmp/claude-1001/nb2.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb2.txt"
}
```

```
1	===== CELL 0 [markdown]
2	# Cowley et al. (2024): the trained networks on courtship frames from dandiset 000951
3	
4	Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml` (version of record, PMC11136655). Dataset: DANDI:000951 version 0.240418.2218, the only published version (see `01_behaviour_and_data.ipynb`).
5	
6	The networks are the paper's released weights, github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6 (`saved_models/`), an input the claims file names (`data: with_inputs`). The `.keras` files were written by Keras 2 and do not load in Keras 3, so `cowley.Net` reads the weights file and evaluates the architecture of `classes/class_model.py`; a numpy forward pass and a Keras 3 forward pass of the vision network are compared below. The network input is the dataset's own reconstructed visual input (`Reconstructed stimuli`, 64 x 256 per frame), cropped to 64 x 228 as the code does.
7	
8	Test frames (shared detail S, reading a): per session, four 3-s windows of courtship frames drawn at random within one image chunk (1,664 frames), about 6 min of test frames per type where the paper used 15 min. These frames were mostly training frames for the released weights (reading S a); retraining on a new split (reading S b) is not run.
9	
10	| claim | status |
11	|---|---|
12	| fig1f-behaviour-prediction | tested |
13	| fig1gh-mean-change-prediction | tested |
14	| extfig4d-ko-beats-do-nok-means | tested |
15	| extfig3d-ko-vs-do-nok-runs | tested |
16	| fig3a-units-respond | tested |
17	| fig3b-no-single-unit-code | tested |
18	| extfig11-one-hot | tested |
19	| fig4-single-inactivation-small | tested |
20	| fig4bc-clip-contributors | tested |
[... 524 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i "clip\|cumulative\|normaliz" 10.1038-s41586-024-07451-8.txt | head -60
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8b642ef5-ace1-40e6-a95d-7e977b3b2ba1/tool-results/brq3224bt.txt

Preview (first 2KB):
81:Model LC responses from the 1-to-1 network match real LC neural responses. a , We recorded LC responses using calcium imaging while a head-fixed male fly viewed dynamic stimulus (stim) sequences. We fed the same stimuli into the 1-to-1 network and tested whether the predicted responses (black trace) for a given model LC unit matched the real response of the corresponding LC neuron (orange trace, summed calcium dynamics within the region occupied by the glomerulus ‘imaged region’) by computing the noise-corrected R 2 between the two (normalized) traces over time ( Methods ). The 1-to-1 network never had access to real LC responses during training, and only one pre-specified model LC unit was used to predict responses of each LC type. b , Real (top) and model (bottom) responses of LC11 to a moving spot with different speeds. a.u., arbitrary units. c , Real and model responses of LC15 to a spot with linearly increasing size. d , Real (colour traces) and model (black traces) LC responses to stimulus sequences of a fictive female changing in position and size (dashed traces). Shaded regions denote 90% bootstrapped confidence intervals of the mean; noise-corrected R 2 values are indicated. e , Average noise-corrected R 2 across all stimulus sequences and LC types for different networks (bars). Each dot denotes one LC type and stimulus pair. Dots with low R 2 values primarily corresponded to weakly driving stimuli (Extended Data Fig. 8 ). The knockout network outperformed all other networks (* P < 0.05, paired, one-sided permutation test; n = 27). f , Real (colour traces, repeat-averaged responses) and model LC (black traces, unnormalized) responses across all presented artificial and natural stimuli. LC17 and LC15 are shown here; LC6, LC11 and LC12 responses a
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n "CLIP\|knocking out\|inactivat" 10.1038-s41586-024-07451-8.txt | cut -c1-200 | head; echo; awk '/Analysing how model LC/{f=1} f{print; n++} n>12{exit}' 10.1038-s41586-024-07451-8.txt | fold -w 200
```

```
23:Identifying a one-to-one mapping between real neurons and internal units of a DNN with knockout training. a , We model the transformation from vision to behaviour in male flies with a DNN that comp
27:a , We model the transformation from vision to behaviour in male flies with a DNN that comprises a bottleneck of model units to match the bottleneck of optic glomeruli in the visual system of the f
33:Testing the efficacy of knockout training with simulations. We tested the ability of knockout training to correctly identify the one-to-one mapping of silenced neuron types with two simulations. We
37:We tested the ability of knockout training to correctly identify the one-to-one mapping of silenced neuron types with two simulations. We compare a network trained with knockout (‘KO network’) to a
53:Predicting behavior frame-by-frame. Here we compare the extent to which the 1-to-1 network better predicts frame-by-frame behavior versus other network architectures and baseline models as well as 
57:Here we compare the extent to which the 1-to-1 network better predicts frame-by-frame behavior versus other network architectures and baseline models as well as other training procedures. a . We co
61:Assessing model predictions of mean changes in behavior. Given the mean changes in behavior due to silencing (where the mean is taken over the entire session, Extended Data Fig. 1 ), we wondered to
65:Given the mean changes in behavior due to silencing (where the mean is taken over the entire session, Extended Data Fig. 1 ), we wondered to what extent the knockout (KO) network predicted these ov
69:Consistency in behavioral predictions across networks with different random initializations. Deep neural networks with the same architecture and trained on the same data may converge to different i
73:Deep neural networks with the same architecture and trained on the same data may converge to different internal representations depending on their parameter initializations and the orderin
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/rd.py 03_networks_on_simple_stimuli.ipynb > $TMPDIR/nb3.txt; python3 $TMPDIR/rd.py 04_knockout_simulations.ipynb > $TMPDIR/nb4.txt; wc -c $TMPDIR/nb3.txt $TMPDIR/nb4.txt
```

```
39021 /tmp/claude-1001/nb3.txt
 7609 /tmp/claude-1001/nb4.txt
46630 total
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb3.txt"
}
```

```
1	===== CELL 0 [markdown]
2	# Cowley et al. (2024): the trained networks on the paper's simple stimulus sequences
3	
4	Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml`. These claims rest on the paper's code repository, github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6: the saved KO, DO and noKO networks (`saved_models/`) and the three simple sequences (`stimuli/simple_seqs/`: vary size, vary position, vary rotation). The claims file marks them `data: elsewhere`; they use no data from dandiset 000951 (DANDI:000951 version 0.240418.2218 is the dataset of this entry, used in notebooks 01 and 02).
5	
6	| claim | status |
7	|---|---|
8	| fig3g-size-encoders | tested |
9	| fig3g-distributed-code | tested |
10	| fig4d-size-forward-sufficient-necessary | tested |
11	| fig4e-pslow-all-but-two | tested |
12	| fig4f-simple-stimuli-contributors | tested |
13	| extfig6d-neural-consistency | tested |
14	| extfig5c-behaviour-consistency | tested |
15	| fig3e-variance-decomposition | tested |
16	| fig3d-tuning-examples | tested |
17	===== CELL 1 [code]
18	import os, zlib, time, itertools
19	os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
20	import numpy as np
[... 557 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb4.txt"
}
```

```
1	===== CELL 0 [markdown]
2	# Cowley et al. (2024): the knockout-training simulations of Extended Data Figure 2
3	
4	Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml`, claim extfig2-simulation-recovery (`data: elsewhere`). The simulations are the paper's own scripts, `code/extfig2_KO_simulations/script_linearnetwork_samebottleneck.py` (8 hidden units, all silenced) and `script_linearnetwork_diffbottleneck.py` (16 hidden units, the first 8 silenced), from github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6. They use no data from dandiset 000951 (DANDI:000951 version 0.240418.2218, the dataset of this entry).
5	
6	Each script is run as published except for its random seed (`seed_index = 314159` in the script), which is replaced by the claim's seed plus 1000 k for k = 0 to 9 (the criterion asks for 10 seeds); the script's own seed is run as a variant. The scripts' printed progress is discarded; their result lists (`R2s_behavior_KO`, `R2s_behavior_noKO`, `R2s_neural_KO`, `R2s_neural_noKO`) are read.
7	
8	| claim | status |
9	|---|---|
10	| extfig2-simulation-recovery | tested |
11	===== CELL 1 [code]
12	import os, io, zlib, contextlib, time
13	os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
14	import matplotlib
15	matplotlib.use("Agg")
16	import numpy as np
17	import pandas as pd
18	import cowley as c
19	
20	PAPER = "cowley-2024"
[... 74 more lines not kept]
```

**Agent**

Read all four notebooks and the helper. Now checking specific paper passages behind a few criteria (Ext Data Fig 2, Fig 3e, Fig 1f, velocity definitions).

**Agent calls Bash**

```bash
cd paper; sed -n 33,40p 10.1038-s41586-024-07451-8.txt | fold -w 220 | head -60
```

```
Testing the efficacy of knockout training with simulations. We tested the ability of knockout training to correctly identify the one-to-one mapping of silenced neuron types with two simulations. We compare a network trai
ned with knockout (‘KO network’) to a network trained without knockout (‘noKO network’) for which no model units are inactivated (i.e., the noKO network has no knowledge that any silencing occurred). a . A simple simulat
ion with 2 layer linear networks. The ground truth network (top) is a randomly-initialized, untrained 2 layer linear network with 48 input variables ( x ∈ R 48 where x j ~ N ( 0 , 1 ) ), 8 hidden units ( h i for i = 1, …
, 8), and 1 output unit ( y ). We use the same network architecture for the KO network (bottom). We seek a one-to-one mapping between the ground truth hidden units h i and the model’s estimated hidden units h ^ i . We ge
nerated training data by silencing each hidden unit of the ground truth network (i.e., setting h i = 0) and recording the resulting silenced output y as well as observing control data (for which no silencing occurred). F
or each case, we drew 1,000 input samples, which yielded 9, 000 training samples in total. We then trained the model either using knockout training (‘KO network’) or without it (‘noKO network’). We generated a test set i
n the same way as but independent of the training set; the test set also had 9, 000 test samples in total. b . We tested the KO network’s ability to correctly predict the silenced output y of the ground truth network. We
 collected the KO network’s predicted output y ^ to 1, 000 test samples for each silenced hidden unit of the ground truth network by knocking out the corresponding hidden unit in the KO network. We then computed the R 2 
(coefficient of determination) between y and y ^ for each silenced unit as well as control (red dots). We evaluated the noKO network with the same test set but did not knockout any hidden units during training or evaluat
ion (black 
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000951/versions/0.240418.2218/assets/?page_size=1000&glob=*ophys*" | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['count'])
for a in d['results'][:40]: print(a['asset_id'],a['path'],a['size'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for id in 7f4fbb15-ff41-4eb9-b556-39000f259dcf 991be16b-a7ba-4022-9cef-0a31329b262a; do curl -s "https://api.dandiarchive.org/api/dandisets/000951/versions/0.240418.2218/assets/$id/" | python3 -c "
import json,sys;d=json.load(sys.stdin)
for k in ('wasAttributedTo','wasGeneratedBy','measurementTechnique','variableMeasured','approach','description'):
  print(k, json.dumps(d.get(k))[:1500])
"; echo ----; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000951/versions/0.240418.2218/assets/?page_size=1000&glob=*ophys*" | python3 -c "
import json,sys;d=json.load(sys.stdin)
import urllib.request
hits={}
for a in d['results']:
  m=json.load(urllib.request.urlopen(f\"https://api.dandiarchive.org/api/dandisets/000951/versions/0.240418.2218/assets/{a['asset_id']}/\"))
  s=json.dumps(m)
  import re
  hits[a['path'].split('/')[1][:45]]=(sorted(set(re.findall(r'L?P?LC\d+[a-z]*',s))), [p.get('genotype') for p in m.get('wasAttributedTo',[])])
for k,v in hits.items(): print(k,v)
"; curl -s https://api.dandiarchive.org/api/dandisets/000951/versions/0.240418.2218/ | python3 -c "
import json,sys,re;d=json.load(sys.stdin);s=json.dumps(d);print(len(s));print(sorted(set(re.findall(r'L?P?LC\d+[a-z]*',s))));print(d.get('description','')[:3000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  for id in $(python3 -c "import yaml;[print(c['id']) for c in yaml.safe_load(open('cowley-2024.yaml'))['claims']]"); do echo "$id: $(grep -l -- "$id" *.ipynb | tr '\n' ' ')"; done
```

```
methods-courtship-sessions: 01_behaviour_and_data.ipynb 
methods-courtship-frames: 01_behaviour_and_data.ipynb 
fig1e-distance-changes: 01_behaviour_and_data.ipynb 
extfig1c-distance-values: 01_behaviour_and_data.ipynb 
extfig1c-blind-larger: 01_behaviour_and_data.ipynb 
fig1e-sine-proportion: 01_behaviour_and_data.ipynb 
extfig1f-lc10a-lc9-less-song: 01_behaviour_and_data.ipynb 
extfig1b-female-in-front: 01_behaviour_and_data.ipynb 
extfig1g-control-years: 01_behaviour_and_data.ipynb 
fig1f-behaviour-prediction: 02_networks_on_courtship.ipynb 
fig1gh-mean-change-prediction: 02_networks_on_courtship.ipynb 
extfig4d-ko-beats-do-nok-means: 02_networks_on_courtship.ipynb 
extfig3d-ko-vs-do-nok-runs: 02_networks_on_courtship.ipynb 
methods-imaging-flies: 01_behaviour_and_data.ipynb 
extfig8a-reliable-combinations: 
fig2-artificial-responses: 
fig2e-noise-corrected-r2: 
fig2e-ko-beats-other-networks: 
extfig8b-all-runs: 
extfig8d-linear-mapping: 
[... 16 more lines not kept]
```

**Agent**

Imaging metadata on the archive has no LC labels, which confirms that part of the block. Next I'm running the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import numpy as np, sys
sys.modules['remfile']=type(sys)('remfile')
import cowley as c
rng=np.random.default_rng(0)
# perm_test: null calibration and power
ps=[c.perm_test(rng.normal(size=15),rng.normal(size=75),rng,n=200)[1] for _ in range(300)]
print("null frac p<.05:",np.mean(np.array(ps)<.05))
print("shift:",c.perm_test(rng.normal(1,1,15),rng.normal(size=75),rng))
# paired one-sided
print("paired a>b:",c.paired_perm_test(np.ones(10)+rng.normal(0,.1,10),np.zeros(10),rng))
print("paired a<b:",c.paired_perm_test(np.zeros(10),np.ones(10),rng))
# bh vs statsmodels
try:
    from statsmodels.stats.multitest import multipletests
    for _ in range(200):
        p=rng.uniform(0,0.1,23)**2
        assert (multipletests(p,0.05,'fdr_bh')[0]==c.bh(p)).all()
    print("bh matches statsmodels")
except ImportError: print("no statsmodels")
# female_angle: male at origin heading +x, female at +y
t={"male_head":np.array([[1.,0]]),"male_body":np.array([[0.,0]]),"female_body":np.array([[1.,1],[3,0],[1,-1],[-2,0]])}
t={k:np.repeat(v,4,0) if len(v)==1 else v for k,v in t.items()}
print("female_angle:",c.female_angle(t))
# visual params size: d=4mm -> 2*atan(0.5)/pi
t["female_head"]=t["female_body"]+np.array([1.,0])
print("visual_params:",c.visual_params(t).round(3))
# centred mean window
x=np.zeros(1000);x[500]=600
print("centred mean at 500,200,201,799,800:",c._centred_mean(x,600)[[500,200,201,799,800]])
# r2 and bce
print(c.r2([1,2,3],[1,2,3]),c.r2([1,2,3],[2,2,2]),c.bce(np.array([1,0]),np.array([.5,.5])))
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
cd  ls ~/.venv* /opt 2>/dev/null | head; which -a python3 python uv pip 2>/dev/null; uv --version 2>/dev/null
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
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv venv -q $TMPDIR/v && uv pip install -q -p $TMPDIR/v numpy pandas h5py statsmodels 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import numpy;print(numpy.__version__)"
```

```
2.5.5
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF'
import numpy as np, sys
sys.modules['remfile']=type(sys)('remfile')
import cowley as c
rng=np.random.default_rng(0)
ps=[c.perm_test(rng.normal(size=15),rng.normal(size=75),rng,n=200)[1] for _ in range(300)]
print("null frac p<.05:",np.mean(np.array(ps)<.05))
print("shift:",c.perm_test(rng.normal(1,1,15),rng.normal(size=75),rng))
print("paired a>b:",c.paired_perm_test(np.ones(10)+rng.normal(0,.1,10),np.zeros(10),rng))
print("paired a<b:",c.paired_perm_test(np.zeros(10),np.ones(10),rng))
from statsmodels.stats.multitest import multipletests
for _ in range(500):
    p=rng.uniform(0,0.1,23)**2
    assert (multipletests(p,0.05,'fdr_bh')[0]==c.bh(p)).all()
print("bh matches statsmodels")
t={"male_head":np.array([[1.,0]]*4),"male_body":np.zeros((4,2)),"female_body":np.array([[1.,1],[3,0],[1,-1],[-2,0]])}
print("female_angle (expect 90,0,-90,180):",c.female_angle(t))
t["female_head"]=t["female_body"]+np.array([1.,0])
print("visual_params:",c.visual_params(t).round(3), "expected size at d=1:",2*np.arctan(2)/np.pi)
x=np.zeros(1000);x[500]=600
cm=c._centred_mean(x,600)
print("window covers:",np.where(cm>0)[0][[0,-1]])
print(c.r2([1,2,3],[1,2,3]),c.r2([1,2,3],[2,2,2]),c.bce(np.array([1,0]),np.array([.5,.5])))
# courtship_mask: male stationary far, female in front
n=2000
t={"male_head":np.tile([1.,0],(n,1)),"male_body":np.zeros((n,2)),"female_body":np.tile([20.,0],(n,1)),"female_head":np.tile([21.,0],(n,1)),
   "sine":np.zeros(n,bool),"pfast":np.zeros(n,bool),"pslow":np.zeros(n,bool)}
print("front only (expect all True):",c.courtship_mask(t).mean())
t["female_body"]=np.tile([-20.,0],(n,1))
print("behind, far, still (expect 0):",c.courtship_mask(t).mean())
EOF
```

```
null frac p<.05: 0.05
shift: (np.float64(0.8280246024936554), np.float64(0.000999000999000999))
paired a>b: (np.float64(1.0149012266697723), np.float64(0.000999000999000999))
paired a<b: (np.float64(-1.0), np.float64(1.0))
bh matches statsmodels
female_angle (expect 90,0,-90,180): [ 90.   0. -90. 180.]
visual_params: [[   0.705    0.5    -90.   ]
 [   0.5      0.       0.   ]
 [   0.705   -0.5     90.   ]
 [   0.374    1.    -180.   ]] expected size at d=1: 0.7048327646991335
window covers: [201 800]
1.0 0.0 0.6931471805599453
front only (expect all True): 1.0
behind, far, still (expect 0): 0.0
```

**Agent**

**A. Outcomes** (36 claims in `cowley-2024.yaml`)

| claim | outcome | reason |
|---|---|---|
| methods-courtship-sessions | reproduced | NB01 cell 13: total 459, control 75, all 24 per-genotype counts match. |
| methods-courtship-frames | not_reproduced | NB01 cell 14: under all four readings the control share is 78 to 90% and LC9 is 59 to 86% (target 42 ± 4.2). LC9 is the lowest only under angle reading a. |
| fig1e-distance-changes | partially_reproduced | NB01 cell 16, difference of medians: LC10a, LC6 and LC26 are BH-significant in the stated direction, and LC9 has the stated sign (p 0.055). With the difference of means, none of the 23 types survives BH. |
| extfig1c-distance-values | not_reproduced | NB01 cell 17: LC10a +1.05 mm is within tolerance, but LC6 is −1.82 mm (outside −2.15 ± 0.215), and the largest decrease is LC26 (−2.08), not LC6. |
| extfig1c-blind-larger | blocked (data_missing) | The dandiset holds only the 23 LC lines and PDB-control (NB01 cell 3). The CSTul and blind sessions are not in it. |
| fig1e-sine-proportion | partially_reproduced | NB01 cell 18, difference of means, claim seed: 5 of 6 are significant (LPLC1 p 0.023, not significant after BH). Other seeds give 6 of 6 in 3 of 5, so this is borderline. |
| extfig1f-lc10a-lc9-less-song | reproduced | NB01 cell 19: all 6 comparisons are below control. |
| extfig1b-female-in-front | reproduced | NB01 cell 20: LC9, LC10a, LC10ad and LC21 are all below control (0.58 to 0.65 vs 0.685). None is significant, which the criterion does not require. |
| extfig1g-control-years | reproduced | NB01 cell 21, difference of means: only Pfast differs (p 0.032), the same under all 5 seeds. With medians nothing is significant, including Pfast. |
| fig1f-behaviour-prediction | not_reproduced | NB02 cell 7: forward R2 is 0.431, 0.426 and 0.444 across the three readings, all below 0.45. Lateral (0.16) is within tolerance, angular (0.09) is not. Forward under control-only is 0.006 short, so this is borderline (problems 1 and 2). |
| fig1gh-mean-change-prediction | reproduced | NB02 cell 9: Pearson r is 0.912 for forward and 0.803 for sine, both p = 0.001, under all seeds and also with Spearman. |
| extfig4d-ko-beats-do-nok-means | partially_reproduced | NB02 cell 11: KO beats both DO and noKO for Pfast, Pslow and sine only (3 of 6), under all seeds. |
| extfig3d-ko-vs-do-nok-runs | reproduced | NB02 cell 12, reading b (higher mean R2): KO is above DO in 8 runs and above noKO in 4, both within tolerance. Under reading a the counts are 5 and 1. |
| methods-imaging-flies | blocked (metadata_insufficient) | No LC type in the file names. I checked the archive API: no asset metadata of the 36 imaging files names an LC type or genotype. There are 27 subject IDs, which are dates, not flies. |
| extfig8a-reliable-combinations | blocked (metadata_insufficient) | Needs the LC type per file (absent, as above). Not attempted in any notebook. |
| fig2-artificial-responses | blocked (metadata_insufficient) | Same reason. |
| fig2e-noise-corrected-r2 | blocked (metadata_insufficient) | Same reason. |
| fig2e-ko-beats-other-networks | blocked (metadata_insufficient) | Same reason. |
| extfig8b-all-runs | blocked (metadata_insufficient) | Same reason. |
| extfig8d-linear-mapping | blocked (metadata_insufficient) | Same reason. |
| extfig6d-neural-consistency | reproduced | NB03 cell 13, reading a: KO is significantly above DO and noKO for all 3 sequences at the claim seed. Vary position vs noKO has p 0.048, and seed +2000 gives only 2 of 3, so this is fragile. |
| extfig5c-behaviour-consistency | partially_reproduced | NB03 cell 15: 12 of 18 with inactivation to zero, the minimum for partial. It is 0 of 18 with inactivation to the mean. |
| fig3a-units-respond | reproduced (weak) | NB02 cell 14: under reading a, position (10) and rotation (11) are not above 11. It passes only under reading b (23 of 23 units have nonzero variance), and that reading cannot fail (problem 9). |
| fig3b-no-single-unit-code | reproduced | NB02 cell 15: the all-unit R2 values (0.94, 0.87, 0.53) exceed every single unit's, and 11 of 69 unit-parameter values are above 0.30. |
| fig3e-variance-decomposition | not_reproduced | NB03 cell 18: the mean interaction share is 32.3% (target 25 ± 2.5). The position, size and rotation parts hold. |
| fig3d-tuning-examples | not_reproduced | NB03 cell 19: none of the three examples holds. LPLC2's size marginal has Spearman ρ = −1.0, and LC10a's front tuning is larger at small sizes. |
| fig3g-size-encoders | partially_reproduced | NB03 cell 6: the 8-unit part holds (7 of 8), as do LC10a and the LC17 lag (peak R2 only 0.096). LC13 fails: speed R2 0.045. |
| fig3g-distributed-code | reproduced | NB03 cell 7: every feature with any entry above 0.30 has at least 2 units above it, and 18 of 23 units exceed 0.30 for at least 2 features. |
| extfig11-one-hot | not_reproduced | NB02 cell 16: it works for 21 units under reading a and for 15 under reading b (4 of the named 5 plus 11 others). |
| fig4-single-inactivation-small | reproduced | NB02 cell 18: all 138 normalized changes are below 0.30 (largest 0.21), and inactivating all units lowers every output. |
| fig4bc-clip-contributors | not_reproduced | NB02 cell 19: 2 of 6 parts hold under reading a and 1 of 6 under reading b. The last three units for forward velocity are LC6, LC4 and LC21. |
| fig4d-size-forward-sufficient-necessary | reproduced | NB03 cell 9: under both readings, the first 10 give 0.07 or 0.06 and the other 13 give 1.11 or 0.93. |
| fig4e-pslow-all-but-two | not_reproduced | NB03 cell 10: LC25 is 13th in the order, and no third unit raises the change above 0.14. |
| fig4f-simple-stimuli-contributors | not_reproduced | NB03 cell 11: 1 of 4 parts hold under both readings. LC12 contributes to 9 sequence-output pairs. |
| fig5bc-connectome-sharing | blocked (other: not attempted) | No notebook mentions it or gives a reason. The data is FlyWire release 630, outside the dandiset. |
| extfig2-simulation-recovery | not_reproduced | NB04 cell 4: the criterion holds for 1 of 10 seeds. The KO-better parts hold in nearly every seed. The failing part is "units 9 to 16 below 0.3 for both" (KO maximum 0.22 to 0.75). |

**B. Problems**

1. [affects a conclusion] NB02 cell 7 and `sample_session`: the angular velocity target was never cleaned of the ±180°/bin wrap jumps the notebook itself reports (NB01 cell 10; present in 449 of 459 sessions, median 4.3e-4 of frames). The jumps are about 30 SD in size, so at that rate they could make up roughly a third of the angular variance in the test frames. Removing them could raise the angular R2 from 0.094 towards 0.15. This was not checked.
2. [affects a conclusion] `sample_session`: each session contributes 4 windows from a single 1,664-frame chunk, and only courtship reading a is used (reading b of shared detail C is not run). The seed checks in NB02 cell 7 only take halves of the same windows; no fresh windows are drawn. Forward R2 for control-only (0.444) is 0.006 below tolerance, so a different draw could change fig1f.
3. [affects a conclusion] NB01 header: the imaging files are declared to "hold no stimulus timing", yet NB01 cell 11 shows 32 series under `stimulus/presentation` per file, and their names and timestamps are never printed. The LC-type absence is better supported (my archive check agrees), so the imaging claims stay blocked, but the stated reason is only half shown.
4. [affects a conclusion] fig5bc-connectome-sharing is silently omitted. It has no cell and no blocked statement.
5. [affects a conclusion] NB03 cell 17: the code-scale size variant that the claims file requires for fig3e and fig3d was not run. NB03 cell 16 shows the repository's frames are drawn with width = size, which makes the run as drawn plausible. Even so, the interaction share (32%) and the LPLC2 and LC10a results are untested under the other scale.
6. [does not affect a conclusion] `perm_test` and `paired_perm_test` use p = (k+1)/(n+1). I checked the BH outcomes in fig1e and the sine claim with k/n, and none changes.
7. [does not affect a conclusion] fig4e (NB03 cell 10): CLIP ties among units silent on vary rotation (LC11, LC4, LC24 at 0.00) are broken by index order. The reading-a test (every third unit gives a change below 0.14) fails regardless.
8. [does not affect a conclusion] extfig11 (NB02 cell 16): the candidate pool is 26,640 control test frames, not the 500,000 the criterion names. A larger pool would only add units that "work", so the failure would stand.
9. [claims file, affects fig3a] Reading b of fig3a ("nonzero response variance over the sequence") is not specific to any parameter and cannot fail. The claim passes only through this reading.
10. [claims file, does not affect a conclusion] extfig1b readings a and b are identical: position is angle/180, so |position| < 0.25 is the same test as |angle| < 45°.
11. [does not affect a conclusion] Helpers on synthetic inputs, all correct: `perm_test` gives 5.0% false positives under the null; `paired_perm_test` has the right one-sided direction; `bh` matches statsmodels on 500 random cases; `female_angle` returns 90/0/−90/180 for the four cardinal positions; `visual_params` size matches 2·arctan(2/d)/π; `_centred_mean` covers a 600-frame centred window; `courtship_mask` gives all True for a female in front and 0 for a still, far female behind; `r2` and `bce` are correct. The numpy forward pass agrees with Keras 3 (4e-6, NB02 cell 4), and the prediction correlations (forward r = 0.66) support the weight loading. Rendering reproduces the stored images (r ≥ 0.998, NB03 cell 16).

**C. Could not check, and the output that would have let me**

- Imaging: the names, sizes and timestamps of the 32 `stimulus/presentation` series, and `general/subject/genotype`, `general/experiment_description` and the imaging-plane description or location for each of the 36 files. These would settle whether any imaging claim, or the per-file part of extfig8a, could be tested.
- fig1f: the number of angular wrap frames in the test windows, and angular R2 with those frames excluded; R2 on independently redrawn windows across chunks; R2 under courtship reading b.
- methods-courtship-frames: per-criterion shares (distance, song, angle, approach speed) pooled per genotype across all sessions, not two example sessions, to see which criterion admits the extra frames.
- fig3e and fig3d: the tuning bank redrawn under the code size scale.
- fig5bc: any attempt or block statement.
- I did not open the paper's repository, so the layer order, the output constants and the claim that the Pslow example uses the vary-rotation sequence rest on the helper's docstrings and the claims file.

## End of run

23 turns, 4 minutes, $2.14 at API prices, result: success.
