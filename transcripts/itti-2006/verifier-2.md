# itti-2006 · verifier-2 · run 51689755565

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md; cat README.md
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.github
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 24 23:54 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 25 01:40 ./.yarnrc
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cat *.yaml *.yml *.json 2>/dev/null | head -c 100000
```

```
<persisted-output>
Output too large (97.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7a2ed198-0a51-4729-a9db-41e1a6efe795/tool-results/bf72jvwot.txt

Preview (first 2KB):
schema_version: 3
id: itti-2006-01
datasets:
- archive: crcns
  id: eye-1
  version: unversioned
  doi: 10.6080/K0TD9V7F
  relation: primary
paper: doi:10.1080/13506280500195672
date: 2026-12-22
entry: itti-2006
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "itti-2006-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: itti-2006-01
3	datasets:
4	- archive: crcns
5	  id: eye-1
6	  version: unversioned
7	  doi: 10.6080/K0TD9V7F
8	  relation: primary
9	paper: doi:10.1080/13506280500195672
10	date: 2026-12-22
11	entry: itti-2006
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 881 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "itti-2006.yaml",
 "allow_large": true
}
```

```
1	# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
4	# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
5	#
6	# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
7	# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
8	# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
9	# and cites no supplement.
10	#
11	# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
12	# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
13	# not supplied and were not read.
14	#
15	# Data the paper used (Methods, Human eye movement experiments).
16	# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
17	#   four to six valid traces per clip. The subset is 15 clips (309 to 2083 frames each, 13,770
18	#   frames in all, 7 min 37.0 s) and three traces per clip, 45 traces, 324,036 valid samples.
19	# - Clips: outdoor scenes, video games, television news, commercials, sports and other content.
20	#   Two clips were drawn at random from each category with at least two clips, except the last (14
[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
for f in sys.argv[1:]:
    nb=json.load(open(f))
    out=open(f.split('/')[-1]+'.txt','w') if 0 else open(sys.argv[0].replace('d.py',f.split('/')[-1]+'.txt'),'w')
    for i,c in enumerate(nb['cells']):
        out.write(f"\n##### CELL {i} {c['cell_type']} {c.get('id','')} {c['metadata'] or ''}\n"+''.join(c['source'])+'\n')
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain') or str(o.get('traceback',''))
            if 'image/png' in o.get('data',{}): out.write('[IMAGE]\n')
            out.write('--- OUT\n'+''.join(t)+'\n')
E
python3 -I $TMPDIR/d.py $PWD/reproduce_itti_2006.ipynb $PWD/readings_itti_2006.ipynb; wc $TMPDIR/*.txt; echo $TMPDIR
```

```
445   7013  48502 /tmp/claude-1001/readings_itti_2006.ipynb.txt
  1722  17494 126892 /tmp/claude-1001/reproduce_itti_2006.ipynb.txt
  2167  24507 175394 total
/tmp/claude-1001
```

**Agent calls Bash**

```bash
head -c 45000 $TMPDIR/reproduce_itti_2006.ipynb.txt | head -c 29000
```

```
##### CELL 0 markdown main000 
# Reproducing Itti (2006) from CRCNS eye-1

**Paper.** Itti L (2006). Quantitative modelling of perceptual salience at human eye position. *Visual
Cognition* 14(4-8):959-984. [doi:10.1080/13506280500195672](https://doi.org/10.1080/13506280500195672). The
claims file was written from the version of record, and this attempt read the same text.

**Data set.** [CRCNS eye-1](https://crcns.org/data-sets/eye/eye-1), doi:10.6080/K0TD9V7F. The archive gives
no versions, so it is pinned as `unversioned`; there is no other version to compare with. The MD5 sums of the
four archives, from the bucket's own list, are printed in the data check.

**What it holds for this paper.** The 50 clips and all 235 eye traces of the experiment. It does not say which
15 clips and 45 traces the paper used.

**Outside inputs.** (1) The author's copy of the paper, archived by the Wayback Machine, embeds the photograph
of Figure 3 at its full 2048 x 1400 pixels. The third model variant (S.F) needs it. The file is checked against
its SHA-256 sum. (2) The iLab Neuromorphic Vision Toolkit (`github.com/mezl/saliency`, commit 2d930ac) was read
for filter details that the paper and its references leave open. No code of it is run here.

**Model.** Written anew from the paper, Itti, Koch & Niebur (1998) and Itti & Koch (2001b); `salience.py` says
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/reproduce_itti_2006.ipynb.txt | head -c 29000
```

```
tail minus random tail: NS.NF 0.104, NS.F 0.198, S.F 0.242
gaze of another clip, below random in: NS.NF 0.568 of 34340, p 3.2e-141, NS.F 0.650 of 34513, p 0.0e+00, S.F 0.694 of 34692, p 0.0e+00
[40.9 min]


##### CELL 23 code main023 {'execution': {'iopub.execute_input': '2026-12-25T00:36:42.663220Z', 'iopub.status.busy': '2026-12-25T00:36:42.663025Z', 'iopub.status.idle': '2026-12-25T00:36:59.940352Z', 'shell.execute_reply': '2026-12-25T00:36:59.939945Z'}}
cols = lambda names: [S.COLS.index(n) for n in names]
every = {**main, **runs["more"]}
of = lambda sel: {k: r for k, r in every.items() if k[1:] in set(pairs(sel))}
settings = {
    "main: A, R, half diagonal, frame refresh": (main, {}),
    "[valid] b: blinks left out": (main, dict(blinks=False)),
    "[border] b: gaze in the border left out": (main, dict(border=False)),
    "[feature maps] b: features integrated": (main, dict(columns=cols(["salience R"] + [c + " R integrated" for c in S.CATS]))),
    "[implementation] M: 12 features, equal weight": (main, dict(columns=cols(["salience M"] + [c + " M" for c in S.CATS]))),
    "[implementation] T: competition across categories": (main, dict(columns=cols(["salience T"] + [c + " R" for c in S.CATS]))),
    "[clips] a: selection B": (of(B), {}),
    "[clips] b, in part: 31 clips, 93 traces": (every, {}),
    "[clips] b: all 235 traces, NS.NF only": ({k: r for k, r in {**every, **runs["rest"]}.items() if k[0] == "NS.NF"}, {}),
}
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/reproduce_itti_2006.ipynb.txt | head -c 29000
```

```
F 99.991

features, claim's seed: {'NS.NF': {'colour': '100.08', 'flicker': '100.03', 'intensity': '100.03', 'orientation': '99.94', 'motion': '99.99'}, 'NS.F': {'colour': '100.02', 'flicker': '99.99', 'intensity': '99.97', 'orientation': '99.99', 'motion': '100.00'}, 'S.F': {'colour': '99.94', 'flicker': '99.97', 'intensity': '100.01', 'orientation': '99.94', 'motion': '99.96'}}

--- OUT

standard error of a mean over the samples if they were independent: [0.036 0.036 0.044]

all 25 draws of the main run: mean [100.016 100.    100.   ] SD [0.039 0.044 0.043] range [99.957 99.901 99.906] [100.081 100.122 100.076]
draws in which all three are within 0.1 points of the paper's values: 17 of 25


--- OUT
main: A, R, half diagonal, frame refresh             reproduced             random NS.NF 100.023, NS.F 100.012, S.F 99.930

--- OUT
[valid] b: blinks left out                           reproduced             random NS.NF 100.020, NS.F 100.027, S.F 99.940

--- OUT
[border] b: gaze in the border left out              reproduced             random NS.NF 100.020, NS.F 100.006, S.F 99.942
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 $TMPDIR/reproduce_itti_2006.ipynb.txt | head -c 29000
```

```
olour 96.6

--- OUT
[feature maps] b: features integrated                partially_reproduced   smallest share below random NS.NF 0.600, NS.F 0.606, S.F 0.589; highest human score NS.NF intensity 94.4, NS.F colour 94.0, S.F colour 94.5
[implementation] M: 12 features, equal weight        partially_reproduced   smallest share below random NS.NF 0.604, NS.F 0.617, S.F 0.589; highest human score NS.NF intensity 95.8, NS.F intensity 95.4, S.F colour 95.9

--- OUT
[implementation] T: competition across categories    partially_reproduced   smallest share below random NS.NF 0.604, NS.F 0.617, S.F 0.605; highest human score NS.NF intensity 95.8, NS.F intensity 95.4, S.F colour 96.5

--- OUT
[clips] a: selection B                               partially_reproduced   smallest share below random NS.NF 0.563, NS.F 0.576, S.F 0.572; highest human score NS.NF intensity 97.9, NS.F intensity 97.6, S.F intensity 97.4

--- OUT
[clips] b, in part: 31 clips, 93 traces              partially_reproduced   smallest share below random NS.NF 0.567, NS.F 0.580, S.F 0.585; highest human score NS.NF intensity 97.7, NS.F intensity 97.4, S.F colour 97.0

--- OUT
NS.NF traces with a mean below 100%: {'colour': 36, 'flicker': 40, 'intensity': 30, 'orientation': 39, 'motion': 42}
NS.F traces with a mean below 100%: {'colour': 36, 'flicker': 45, 'intensity': 33, 'orientation': 43, 'motion': 44}
S.F traces with a mean below 100%: {'colour': 33, 'flicker': 45, 'intensity': 34, 'orientation': 42, 'motion': 44}

[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116001 $TMPDIR/reproduce_itti_2006.ipynb.txt
```

```
by F: intensity 246 < colour 361 < motion 3111 < orientation 4941 < flicker 14067
[valid] b: blinks left out                           reproduced             order by F: intensity 231 < colour 307 < motion 3015 < orientation 4623 < flicker 13483
[border] b: gaze in the border left out              reproduced             order by F: intensity 104 < colour 552 < motion 2706 < orientation 4351 < flicker 12885
[feature maps] b: features integrated                not_reproduced         order by F: colour 72 < intensity 1515 < orientation 21267 < motion 24105 < flicker 66205
[implementation] M: 12 features, equal weight        reproduced             order by F: intensity 246 < colour 342 < motion 3157 < orientation 6431 < flicker 14067
[implementation] T: competition across categories    reproduced             order by F: intensity 246 < colour 361 < motion 3111 < orientation 4941 < flicker 14067
[clips] a: selection B                               reproduced             order by F: intensity 58 < colour 496 < motion 2958 < orientation 3134 < flicker 12428
[clips] b, in part: 31 clips, 93 traces              not_reproduced         order by F: colour 171 < intensity 761 < motion 9609 < orientation 11068 < flicker 33460

over the 19 selections: Counter({'reproduced': 14, 'not_reproduced': 5})
selection 1              colour    477  intensity    175  next   3151  reproduced
selection 2              colour    440  intensity    172  next   2595  reproduced
selection 3              colour    783  intensity    268  next   3793  reproduced
selection 4              colour    660  intensity    322  next   3743  reproduced
selection 5 (B)          colour    496  intensity     58  next   2958  reproduced
selection 6              colour    413  intensity     30  next   1925  reproduced
selection 7 (A, main)    colour    361  intensity    246  next   3111  reproduced
selection 8              colour    290  intensity    290  next   4119  not_reproduced
selection 9              colour   
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/readings_itti_2006.ipynb.txt
```

```
##### CELL 0 markdown read000 
# Itti (2006): readings of the foveation, the refresh, the onset and the photograph

The second notebook of this entry. `reproduce_itti_2006.ipynb` tests the claims under the main setting: the coarsest level of
the foveation is reached at half the diagonal of the input (400 pixels in NS.F, 640 in S.F), the input follows the eye once per video frame, and the photograph is used
at its printed brightness. This notebook repeats the criteria with those choices changed, and with the clip starting at another sample of the trace. It uses the same data (CRCNS eye-1,
`unversioned`, doi:10.6080/K0TD9V7F), the same selection A of clips, and for each claim the same random locations.

No outcome is decided here. The tables show how far each outcome depends on the choice.

##### CELL 1 code read001 {'execution': {'iopub.execute_input': '2026-12-25T00:39:58.171752Z', 'iopub.status.busy': '2026-12-25T00:39:58.171579Z', 'iopub.status.idle': '2026-12-25T00:40:06.185894Z', 'shell.execute_reply': '2026-12-25T00:40:06.185239Z'}, 'tags': ['sanity']}
import collections
import time

import numpy as np

import measures as M
import salience as S

started = time.time()
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/readings_itti_2006.ipynb.txt
```

```
reproduced             intensity minus salience NS.NF +10.79, NS.F +16.91, S.F +42.23

foveation-improves-flicker-orientation
[K] a: 400 px in both, 45 traces                     reproduced             NS.F minus NS.NF (share of samples lower): colour +0.12 (0.462, p 0e+00), flicker -7.70 (0.775, p 0e+00), intensity -0.36 (0.672, p 0e+00), orientation -4.42 (0.635, p 0e+00), motion -1.72 (0.728, p 0e+00)
[K] a: 400 px in both, one trace per clip            reproduced             NS.F minus NS.NF (share of samples lower): colour +0.12 (0.449, p 8e-243), flicker -8.07 (0.781, p 0e+00), intensity -0.34 (0.667, p 0e+00), orientation -4.19 (0.642, p 0e+00), motion -1.83 (0.721, p 0e+00)
[K] b: 530 px in both, one trace per clip            reproduced             NS.F minus NS.NF (share of samples lower): colour +0.15 (0.436, p 0e+00), flicker -6.42 (0.766, p 0e+00), intensity -0.21 (0.668, p 0e+00), orientation -2.96 (0.623, p 0e+00), motion -1.22 (0.722, p 0e+00)
[K] NS.F at 640 px, 45 traces                        reproduced             NS.F minus NS.NF (share of samples lower): colour +0.15 (0.437, p 0e+00), flicker -5.18 (0.748, p 0e+00), intensity -0.17 (0.676, p 0e+00), orientation -2.42 (0.602, p 0e+00), motion -0.86 (0.724, p 0e+00)
[K] NS.F at 700 px, 45 traces                        reproduced             NS.F minus NS.NF (share of samples lower): colour +0.15 (0.433, p 0e+00), flicker -4.82 (0.744, p 0e+00), intensity -0.15 (0.677, p 0e+00), orientation -2.15 (0.596, p 0e+00), motion -0.77 (0.722, p 0e+00)
400 px, one trace per clip, 300 frames               reproduced             NS.F minus NS.NF (share of samples lower): colour +0.32 (0.422, p 2e-186), flicker -10.22 (0.799, p 0e+00), intensity -0.36 (0.711, p 0e+00), orientation -4.40 (0.670, p 0e+00), motion -1.93 (0.757, p 0e+00)
[onset]: 260 samples dropped (header), same frames   reproduced             NS.F minus NS.NF (share of samples lower): colour +0.30 (0.425, p 1e-173), flicker -9.84 (0.793, p 0e+0
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "foveat|chamfer|constant|slightly|brighter|darker|across-feature|competition|half-way|surround|three map|edges of" 10.1080-13506280500195672.txt | head -120; grep -n -i -E "trash|271|270|outside|screen|9830|wander|blink" eye-1.data-description.txt
```

```
22:processes the raw video clips. The second adds a gaze-contingent foveation filter.
27:visual stimulus is captured by a constantly rotating retina during active vision has a
38:the stimulus was horizontal or slightly tilted off horizontal). Over the course
110:foveation filter to the saliency map rather than the retinal inputs only is a
111:coarse approximation of how active foveation may modulate salience.
119:local image properties, but also on how these are captured by a foveated
151:video frames. The second variant adds a foveation filter, by which each input
157:field of view, and applies a foveation filter to the field of view before
193:indicate that the details of foveation, eye movements, and background
267:variants, recorded human eye position was then used to drive the foveated
297:centre-surround neurons (Hubel & Wiesel, 1962; Kuffler, 1953). Twelve
306:motion. Centre and surround scales are obtained using dyadic pyramids with
308:256 horizontally and vertically). Centre-surround differences are then
310:of three centre scales (c�/{2, 3, 4}) and two centre-surround scale differences
316:Overview of the computational framework. Depending on the model variant used, incoming video input may be used as it is, foveated around human
317:eye position, or embedded within a background image, shifted so as to become centred at current human eye position, and foveated at the centre. Low-level visual
319:After nonlinear within-feature and across-feature competition for salience, all feature maps provide input to the saliency map. At each human eye position sample,
327:operate a strong spatial within-feature and within-scale competition for
328:activity, followed by within-feature, across-scale competition (Itti & Koch,
331:stand out from their surroundings. All feature maps are then summed (Itti &
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat salience.py | sed -n 1,620p
```

```
cat: salience.py: No such file or directory
```

**Agent calls Bash**

```bash
cat measures.py
```

```
Exit code 1
cat: measures.py: No such file or directory
```

**Agent calls Bash**

```bash
cd ..; sed -n 295,345p paper/10.1080-13506280500195672.txt; sed -n 377,500p paper/10.1080-13506280500195672.txt; sed -n 225,240p paper/eye-1.data-description.txt; sed -n 740,850p paper/10.1080-13506280500195672.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat salience.py
```

```
<persisted-output>
Output too large (38.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7a2ed198-0a51-4729-a9db-41e1a6efe795/tool-results/b1g1wot3g.txt

Preview (first 2KB):
"""Loading CRCNS eye-1 and running the salience model of Itti (2006) at eye position.

Data set: crcns:eye-1/unversioned (doi:10.6080/K0TD9V7F). Files are read in place from the public
bucket, opening the zip archives with range requests; nothing is written to disk.

Where each parameter comes from. "Paper" is Itti (2006), Visual Cognition 14:959-984. "JEI" is Itti &
Koch (2001b), J Electronic Imaging 10:161-169, which the paper cites for the competition. "Toolkit" is
the iLab Neuromorphic Vision Toolkit (github.com/mezl/saliency at commit
2d930acb36611264761c2f93f11ed1d98db43d19), by the same laboratory; the paper does not cite it, so
what is taken from it is an ASSUMPTION for details that the paper and JEI leave open.

- 12 features in 5 categories, 9-level dyadic pyramids, centre scales 2-4, surround = centre + 3 or 4,
  map at scale 4, leaky integration with a 500 ms time constant: paper, Methods, Baseline model.
- One iteration of competition within each map, then one on the sum of a feature's six maps: paper,
  same section. Its form (map scaled to 0-1, difference of Gaussians with sigma 2% and 25% of the map
  width, strengths 0.5 and 1.5, inhibition of 2% of the maximum, truncated borders): JEI, eq. 3-5.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat measures.py
```

```
"""Statistics of the scores from salience.py, following the criteria of claims/itti-2006.yaml.

A set of scores is {(variant, clip, observer): result of salience.score_clip}. Status codes of the traces
(data set's README): 0 fixation, 1 saccade, 2 and 3 the same during a blink, 4 smooth pursuit, 5 loss of
tracking. The tests are those of the claims file: two-sided sign
test over samples with ties dropped, and one-way ANOVA over samples. Bins of Figure 5: 0.25 wide, centred on
0 to 1.5 (claims file).
"""
import numpy as np
from salience import CATS, sign_test

VARIANTS = ("NS.NF", "NS.F", "S.F")
NAMES = ("salience",) + CATS


def valid(status, blinks=True):
    """Samples counted as valid: not lost tracking; with blinks=False also not blinks."""
    return (status != 5) & (blinks | ((status != 2) & (status != 3)))


[... 278 more lines not kept]
```

**Agent**

Numbers check done; now reading the changed foveation, seeding and refresh code in the helper.

**Agent calls Bash**

```bash
sed -n 28,75p salience.py; grep -n "^def \|^class \|    def " salience.py
```

```
set to 0, 5-tap Gaussian pyramids, oriented pyramids from a 9-tap Laplacian pyramid, flicker as the
  absolute difference of successive inputs, Reichardt motion energy with a one-pixel shift at each
  scale and a threshold of 3, border attenuation of the centre-surround maps, 9-tap decimation to
  scale 4: toolkit (ColorOps.C, PyramidOps.C, FilterOps.C, FlickerChannel.C, PyrBuilder.C,
  DirectionChannel.C, SingleChannel.C, fancynorm.C). ASSUMPTION.
- Foveation: paper, eq. 1-2 (9 x 9 Gaussian pyramid, 3/4-chamfer distance to a 2 degree disc, linear
  interpolation between levels). `reach` is the distance at which the coarsest level is used, so K is
  (levels - 1) / reach; the readings 400 and 530 pixels are the claims file's [K]. The view printed in
  Figure 4b (640 pixels wide) fits 400, and those of Figure 3 (1024 wide) fit 600 to 800.
  ASSUMPTION (main setting, reach=None): the coarsest level is reached at half the diagonal of the input,
  400 pixels in NS.F and 640 in S.F, the one rule that fits both figures. For NS.F this is reading (a) of
  the claims file, which gives its 400 pixels "of a frame 640 wide"; 400 pixels in S.F too is a reading.
- S.F: paper, Figure 3 and Input shifting and embedding (photograph 2048 x 1400, field of view
  1024 x 768 centred at the eye). ASSUMPTION: the photograph is used at its printed brightness (the paper
  says the one used was slightly darker, not by how much), the yellow rectangle drawn on it is filled in
  from its two sides, and where the view passes the edge of the photograph it is grey (level 64).
- Sampling area: display minus 48 pixels (paper, Results, paragraph 3). Metric: paper, equation 3.
"""
import functools
import io
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "reach\|random_draws\|DRAW_CLAIMS\|def rng\|first_frames\|view_misfit\|panel_misfit" salience.py
```

```
34:  interpolation between levels). `reach` is the distance at which the coarsest level is used, so K is
35:  (levels - 1) / reach; the readings 400 and 530 pixels are the claims file's [K]. The view printed in
37:  ASSUMPTION (main setting, reach=None): the coarsest level is reached at half the diagonal of the input,
427:    """Paper, equations 1 and 2. `reach`: distance in pixels at which the coarsest level is used."""
429:    def __init__(self, w, h, reach, levels=4):
435:        self.s = np.minimum(d * ((levels - 1) / reach), levels - 1).astype(np.float32)
546:def score_clip(clip, variant, traces, nframes, draws, onset=270, reach=None, levels=4, refresh="frame",
559:            out.update(score_clip(clip, variant, {o: traces[o]}, nframes, {o: draws[o]}, onset, reach, levels,
565:    reach = reach or np.hypot(W, H) / 2                          # half the diagonal: 400 (NS.F) and 640 (S.F)
566:    fov = None if variant == "NS.NF" else Foveator(W, H, reach, levels)
634:        r["random"], r["random_all"] = q[:, MAIN], q[:, :, ::max(q.shape[2] // len(DRAW_CLAIMS), 1)].copy()
723:DRAW_CLAIMS = ("table1-random-at-chance", "own", "table1-features-above-chance",
727:def rng(claim, k=0):
732:def random_draws(groups, traces, claims=DRAW_CLAIMS):
770:def first_frames(scores, limit):
809:def model_maps(frames, eyes=None, photo=None, reach=400):
814:    fov = None if eyes is None else Foveator(w, h, reach)
848:def view_misfit(view, frame, photo, eye, reach, levels):
850:    f = Foveator(1024, 768, reach, levels)(embed(frame, photo, eye), 512, 384).astype(float)
858:def panel_misfit(view, frame, eye, reach, levels):
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
L=$(grep -n "^def foveat\|^def view_misfit\|^def panel_misfit" salience.py | cut -d: -f1); for l in $L; do sed -n "${l},$((l+38))p" salience.py; echo =====; done; l=$(grep -n "^def score_clip" salience.py | cut -d: -f1); sed -n "$((l-45)),$((l+150))p" salience.py
```

```
def view_misfit(view, frame, photo, eye, reach, levels):
    """RMS difference (grey levels) inside the clip between a view printed in Figure 3 and this foveation."""
    f = Foveator(1024, 768, reach, levels)(embed(frame, photo, eye), 512, 384).astype(float)
    u, v = np.meshgrid(np.arange(1024), np.arange(768))
    ok = (abs(u + eye[0] - 512 - 320) < 312) & (abs(v + eye[1] - 384 - 240) < 232) & (np.hypot(u - 512, v - 384) > 30)
    t = view.astype(float)
    ok &= ~cv2.dilate(((t[..., 1] > 200) & (t[..., 2] < 140)).astype(np.uint8), np.ones((9, 9))).astype(bool)
    return rms_after_fit(t, f, ok)


def panel_misfit(view, frame, eye, reach, levels):
    """The same for the foveated frame printed in the middle of Figure 4b (640 x 480)."""
    ok = np.zeros((480, 640), bool)
    ok[8:-8, 8:-8] = True
    return rms_after_fit(view.astype(float), Foveator(640, 480, reach, levels)(frame, *eye).astype(float), ok & ~marks(view))
=====
def panel_misfit(view, frame, eye, reach, levels):
    """The same for the foveated frame printed in the middle of Figure 4b (640 x 480)."""
    ok = np.zeros((480, 640), bool)
    ok[8:-8, 8:-8] = True
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
# F under single-constant 640, scaled from printed means (between-group sum of squares, within unchanged)
def b(x): m=sum(x)/3; return sum((v-m)**2 for v in x)
I=(95.81,95.45,94.62);C=(95.30,95.43,96.52)
for name,i,c in [("check 400",(95.81,95.45,95.45-1.30),(95.30,95.43,95.43+1.06)),("640 both",(95.81,95.64,94.62),(95.30,95.45,96.52)),("700/640",(95.81,95.66,94.62),(95.30,95.45,96.52))]:
    print(name,"intensity",246*b(i)/b(I),"colour",361*b(c)/b(C))
print((8.67+8.39+9.71+9.56)/4,(7.86+8.49+9.03+9.36)/4,(7.76+9.08+9.15+9.89)/4)
E
python3 -I $TMPDIR/f.py
python3 -I -c "
import yaml,collections
c=yaml.safe_load(open('itti-2006.yaml'));a=yaml.safe_load(open('itti-2006-01.yaml'))
print(len(c['claims']),[x['id'] for x in c['claims']]==[o['claim'] for o in a['outcomes']] , {x['id'] for x in c['claims']}=={o['claim'] for o in a['outcomes']})
print(collections.Counter(o['outcome'] for o in a['outcomes']));print([o['claim'] for o in a['outcomes'] if o.get('assumed')].__len__(),[o['claim'] for o in a['outcomes'] if o.get('seed_sensitive')])
print([(i+1,f['kind'],f.get('severity')) for i,f in enumerate(a['findings'])])"
```

```
check 400 intensity 503.66920254184186 colour 342.66451325463026
640 both intensity 273.6097735612634 colour 355.96042177173933
700/640 intensity 277.4407947731126 colour 355.96042177173933
9.082500000000001 8.685 8.97
21 True True
Counter({'reproduced': 11, 'partially_reproduced': 6, 'not_reproduced': 3, 'blocked': 1})
17 ['table1-random-at-chance']
[(1, 'metadata_error', 'minor'), (2, 'other', 'minor'), (3, 'selection_undocumented', None), (4, 'methods_unavailable', None), (5, 'paper_inconsistency', None), (6, 'methods_unavailable', None), (7, 'methods_unavailable', None), (8, 'paper_inconsistency', None), (9, 'other', None)]
```

**Agent**

Cell numbers count from 0. "R" is the second notebook, `readings_itti_2006.ipynb`.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 21 claims, and the ids match. The record gives 11 reproduced, 6 partially reproduced, 3 not reproduced and 1 blocked. I agree with 20 and disagree with one.

| Claim | Recorded | Agree? | Basis |
|---|---|---|---|
| valid-sample-count | reproduced | yes | cell 12 |
| gaze-stays-inside-display | not reproduced | yes | cell 15 |
| table1-three-humans-predict-one | partially | yes | cell 47 |
| table1-random-at-chance | reproduced | yes, seed-sensitive as stated | cell 38: 4 of 5 seeds, 17 of 25 draws |
| table1-nsnf-salience | partially | yes | cells 25, 29: 4 of 19 selections within tolerance |
| table1-nsf-salience | partially | yes | cell 32; only T is within tolerance |
| table1-sf-salience | partially | yes | cell 35 |
| foveation-improves-salience | reproduced | yes | cell 41 |
| shifting-improves-salience | reproduced | yes | cell 44 |
| table1-features-above-chance | partially | yes | cell 57: 4 of 15 within tolerance |
| salience-better-than-each-feature | reproduced | yes | cell 60 |
| salience-better-than-intensity | reproduced | yes | cell 63 |
| foveation-improves-flicker-orientation | reproduced | yes | cell 66 |
| foveation-intensity-unchanged | not reproduced | yes | cell 69 |
| shifting-feature-changes | partially | yes | cell 72 |
| table2-variant-affects-human-scores | reproduced | yes | cell 76 |
| table2-variant-barely-affects-random | reproduced | yes, but it should be marked seed-sensitive | cell 79 |
| **intensity-least-affected** | reproduced | **no** | cell 82, R cell 5 |
| fig5-human-tail-towards-zero | reproduced | yes | cell 53 |
| all-variants-between-humans-and-chance | not reproduced | yes | cells 47, 50 |
| saccade-transients-seldom-in-saliency-map | blocked | yes | no method in the paper |

**Why I disagree on intensity-least-affected**
- The claims file says K "is one constant", as in the paper's equation 2. Its readings put the coarsest level at 400 or 530 pixels.
- The new main setting uses 400 pixels in NS.F and 640 in S.F. With four levels, that means K = 0.0075 and 0.0047, so it is two constants and neither of the file's readings.
- Under both of the file's readings the outcome is not reproduced (R cell 5):
  - 400 pixels: colour 339, intensity 498.
  - 530 pixels, one trace per clip: colour 46, intensity 98.
- The setting was changed after the 400-pixel scores were known, and this is the only outcome it flipped.
- I would record "not reproduced, fragile", with the half-diagonal setting as a reading that gives the paper's order.
- There is evidence the other way:
  - Figure 3 does favour a larger distance in S.F (cell 9).
  - A single constant at 640 pixels was run for both variants but never combined. Scaling the printed F values by the printed means, I estimate intensity about 274 and colour about 356, which is the paper's order. This is my estimate, not a notebook output.

**Assumptions (17 outcomes have `assumed: true`)**
- **Feature combination (R):** stated and reasonable. Each deviation justifies R over M (0.906 against 0.741) but omits that T fits better still (0.936, cell 9). Only finding 5 gives that figure. It matters for table1-nsf-salience, which is reproduced under T.
- **Toolkit filter details:** stated and reasonable.
- **[K]:** stated. It is reasonable as a reading, but not as the main setting, because the paper has one constant. No deviation says so outright.
- **[photograph]:** stated and reasonable. Brightness was varied only with S.F at 400 pixels, never at the main setting. Only the table1-sf-salience note says this.
- **[border], [feature maps], [refresh]:** stated and reasonable.
- **Eye-centred integrators in S.F:** this appears only as a question to the authors. It should be listed as an assumption.

**Claims file against the paper**
- "One constant" is a correct reading.
- The upper limit of about 600 pixels is measured on the schematic Figure 2. It is doubtful, because the Figure 3 views fit best at 600 to 800 (cell 9).
- I found no other misreading that affects an outcome.

## 2. Sentences the outputs do not support

**Affects a conclusion**
1. Cell 83: "the change follows the fit to Figure 3, made because the verifier asked for the constant that the figures support". The record's response says the same.
   - I asked for a full NS.F run at 640 and 700 pixels as a check.
   - I did not ask for a new main setting, or for different distances in the two variants.
2. README: "The foveation constant is not given in the paper; the one used fits its Figures 3 and 4b."
   - Two distances are used. No single tested distance is best for both figures (cell 9: Figure 4b best at 400, Figure 3 at 600 to 800).
   - The README does not mention the two distances, or that the change came after scores were known.
3. Cell 33: "A coarsest level at 640 or 700 pixels, which Figure 4b does not support". The table1-nsf-salience note says the same.
   - This is true of the foveated view.
   - The saliency map in the same figure fits slightly better at 640 than at 400 (R 0.879 against 0.864, cell 9). This is not mentioned.
4. Record, [photograph] deviation: "no outcome changes".
   - This holds only against the matching 300-frame run at 400 pixels.
   - For intensity-least-affected those rows print not reproduced, against the recorded reproduced. The rows for table1-random-at-chance and table2-variant-affects-human-scores also differ from the recorded outcomes (R cell 4).
5. Cell 80: "Every reading and all 19 selections, each with the claim's own draw, agree." The record says much the same.
   - This is true for the first seed.
   - Selection B at seed + 1000 prints not reproduced (motion F 4.58, p .01, cell 79). Seven of 25 draws on A also have a feature below .05.
   - The record gives the 7 of 25, but not the selection B failure, and does not set `seed_sensitive`.

**Does not affect a conclusion**

6. "as the main setting does on the same frames" (record, [refresh] deviations of table1-random-at-chance and table2-variant-affects-human-scores) and "in the main setting too" (R cell 6). Those short runs use 400 pixels in both variants. No short run at the main setting is reported there.
7. Cell 70 and the record: "No reading and no selection gives a p near 0.1." For most selections only the outcome is printed, which shows p < 0.1 and not how far below.
8. Cell 58: "60 to 84% of untied samples". Cell 57 gives at most 0.834, so the record's "60 to 83%" is right.
9. Cell 83 and the record: five selections give "the reverse". Selection 8 prints 290 and 290, a tie at the printed precision (cell 82).
10. README: "every open detail named by the claims file is run as a reading". Reading [clips] (b), all traces, was run only for NS.NF, as cell 19 says.
11. README: "about 52 minutes" and "about 55 minutes". The notebooks print 44.1 and 46.8 (cell 85, R cell 5).
12. Cell 86: the toolkit is called the laboratory's "later" toolkit. No output shows this.
13. Cell 19 has a broken sentence: "the implementation, the and the clips".

The other result sentences, the Summary and the notes match the printed values.

**My round-1 reasons:** the record states them faithfully, condensed and mostly in my words. The only misstatement is the response in item 1. My problem 6 (R departs from the Methods) is not among the reasons, but finding 5 covers its substance.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Wrong random draws | Resolved. Each claim uses its own seed and the same draw in every row. |
| 2. Foveation constant for NS.F | Resolved for table1-nsf-salience (79.27 and 79.58, below 80.03). The new main setting raises the issue in section 1. |
| 3. 240 Hz reading | Resolved. All variants were run, empty maps are counted (88% and 28%), and motion is given no weight. |
| 4. Clip selections | Resolved. All 19 were scored. |
| 5. Gain not specific to gaze | Resolved. The caveat is in the conclusions, Summary, README and finding 9. |
| 6. R departs from the Methods | Resolved as a stated assumption. Figures 4b and 4c were added. |
| 7. Photograph brightness | Mostly resolved. It was tested at 400 pixels only. |
| 8. Short runs | Resolved, apart from the wrong "main setting" label. |
| 9. All traces only in NS.NF | Resolved. The reason is given, and 93 traces were run in all variants. |
| 10. Random score is 100% by construction | Resolved. It is stated. |
| 11. Human-derived score | Reported as unresolved. 2.0 degree blobs give 53.84. |

**What remains that bears on a conclusion**
- **intensity-least-affected:** it depends on a two-constant setting chosen after the scores were known. Printing the outcomes for NS.F and S.F both at 640 pixels needs only runs already made.
- **table2-variant-barely-affects-random:** mark it seed-sensitive and mention the selection B failure.
- **README:** state the two distances and when the change was made.
- **S.F and human-derived scores:** the causes of the low S.F score (63.63 against 77.24) and the high human-derived score (76.34 against 52.21) are unknown. all-variants-between-humans-and-chance rests on both, and the record says so.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. Two of the nine findings carry a severity, both `minor`:

- **Finding 1 (260 samples in the header against first frame at 271):** cell 6 shows it. Observer CZ fits best at 268 samples dropped (0.4 px), with 1.2 px at 270 and 17.7 px at 260. This rests on one trace of one clip. `minor` is right, because the README gives the correct sample and the shift is 42 ms.
- **Finding 2 (gaze outside the display):** cell 15 shows it, with 2,947 of 1,729,489 samples overall and 1,140 in selection A. `minor` is right, because the values show it and the README warns of it.

No finding gives `versions` or `fixed_in`. The data check (cell 3) shows no duplicate traces and nothing else that would be critical.

## End of run

23 turns, 2 minutes, $1.79 at API prices, result: success.
