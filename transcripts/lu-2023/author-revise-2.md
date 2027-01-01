# lu-2023 · author-revise-2 · run 53088520490

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/lu-2023/verifier-2-report.md; ls -R entries/lu-2023 transcripts/lu-2023 questions paper | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Fri Jan  1 04:49:03 UTC 2027
## 1. Outcomes and assumptions

The claims file has 23 claims and the record has 23 outcomes, with matching ids. They are 9 reproduced, 11 partially reproduced, 3 not reproduced and 0 blocked. **I agree with all 23.** Seventeen carry `assumed: true`; each assumption is stated, and I find each reasonable. Cells are those of the current notebooks.

| Claim | Recorded | Comment |
|---|---|---|
| fig2a-new-immediate-faces | reproduced, assumed (O2, O3) | Agree (cell 29). The onsets, 220 and 180 ms, sit exactly on the 200 ± 20 limit. |
| fig2a-new-immediate-scrambled | partial | Agree (32). |
| fig2a-new-immediate-familiar-over-unfamiliar | partial | Agree (35). |
| fig2a-new-immediate-faces-over-scrambled | partial | Agree (38). |
| fig2a-new-delayed-familiar | partial, assumed (O2, M4) | Agree (41). No longer sensitive to the seed. |
| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | Agree (44). |
| fig2a-new-delayed-familiar-over-scrambled | partial, assumed (O1, O3) | Agree (47). |
| fig2a-immediate-delayed-above-chance | partial, assumed (O1), seed | Agree (50). |
| fig2a-immediate-delayed-faces-over-scrambled | reproduced, assumed (O1, O2), seed | Agree, but fragile (53). Seed 5, the authors' epochs, the EOG rule and no ICA all give partial. |
| fig2b-new-immediate-most-pronounced | reproduced | Agree (59). |
| fig2b-new-delayed-minimal | reproduced, assumed (O2, M4) | Agree (62). |
| fig2b-familiar-more-substantial | reproduced, assumed (O2) | Agree, by cell count only (65). By mean accuracy it holds for 1 of 3 pairs. |
| suppression-diminishes-with-delay | reproduced | Agree (68). |
[... 165 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf7e7022-a16b-4ca9-945d-1faf97786ac0/tool-results/be0iadyj2.txt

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 440
}
```

```
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
451	  memory, record the claim as blocked, `too_large`, with the estimate, and do
452	  not run it. To survey the dataset, read each file's
453	  metadata and array shapes, not its data.
454	
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "lu-2023" --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; ls transcripts/lu-2023; cat questions/lu-2023.yaml; nproc; free -g; df -h . | tail -1
```

```
./papers/keys.yaml
./entries/lu-2023/reproduce_lu_2023_fig4.ipynb
./entries/lu-2023/facerep_eeg.py
./entries/lu-2023/facerep_net.py
./entries/lu-2023/reproduce_lu_2023_fig2.ipynb
./entries/lu-2023/README.md
./entries/lu-2023/entry.yaml
./executed/lu-2023/.clean-run.json
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/__init__.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/html.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/footnotes.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/__init__.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/table.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/formatting.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/__init__.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/links.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/emphasis.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/delimiters.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/__pycache__/__init__.cpython-313.pyc
./executed/lu-2023/.venv/lib/python3.13/site-packages/mistune/__pycache__/list_parser.cpython-313.pyc
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/lu-2023-01.yaml; wc claims/lu-2023.yaml
```

```
<persisted-output>
Output too large (98.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf7e7022-a16b-4ca9-945d-1faf97786ac0/tool-results/bkgnj4ymr.txt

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
cat entries/lu-2023/README.md entries/lu-2023/entry.yaml entries/lu-2023/facerep_eeg.py; ls -la executed/lu-2023; cat executed/lu-2023/.clean-run.json | head -50
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf7e7022-a16b-4ca9-945d-1faf97786ac0/tool-results/bh562l0v7.txt

Preview (first 2KB):
# Lu and Ku (2023) from OpenNeuro ds002718

Tests the findings of [Lu and Ku (2023)](https://doi.org/10.1016/j.isci.2023.108501) on
[OPENNEURO:ds002718](https://openneuro.org/datasets/ds002718/versions/1.1.0), snapshot 1.1.0: the EEG of 18
participants who saw familiar, unfamiliar and scrambled faces, each new, repeated at once or repeated after several
trials.

| Claim | Outcome |
|---|---|
| New against immediate repeats decoded from 200 to 1500 ms, familiar and unfamiliar faces | Reproduced (assumption) |
| The same for scrambled faces, 360 to 1500 ms | Partially reproduced |
| Better for familiar than unfamiliar faces, 620 to 1220 ms | Partially reproduced |
| Better for faces than for scrambled faces | Partially reproduced |
| New against delayed repeats, familiar faces, limited intervals | Partially reproduced (assumption) |
| New against delayed repeats, none for unfamiliar and scrambled faces | Reproduced |
| New against delayed, better for familiar than scrambled faces, 580 to 800 ms | Partially reproduced (assumption) |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- out'); print(t)
E
for f in fig2 fig4; do python3 $TMPDIR/dump.py executed/lu-2023/reproduce_lu_2023_$f.ipynb > $TMPDIR/$f.txt; done; wc $TMPDIR/*.txt
```

```
1485  14125 117804 /tmp/claude-1001/fig2.txt
  1250  11635  92375 /tmp/claude-1001/fig4.txt
  2735  25760 210179 total
```

**Agent calls Bash**

```bash
sed -n 1,420p attempts/lu-2023-01.yaml | cut -c1-2000 | head -c 29000
```

```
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
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58000 attempts/lu-2023-01.yaml | tail -c +29001
```

```
design.
        Assumed is a zero-phase filter that keeps nothing outside that range, applied to each run before ICA. It
        was chosen after verification round 1 because the authors' deposited epochs match it below 1 Hz and do not
        match EEGLAB's default filter, which round 1 used. The choice was made on the signals, before the claims
        were decoded with it. The default filter is shown as another reading.
      - O3. Accuracies are smoothed over 5 x 5 bins, the default the authors' code leaves on (eeg/decoding.py);
        the text does not mention it. Unsmoothed accuracies are shown as the other reading.
      - O4. p < 0.01 is taken as the threshold per time point with 0.05 for clusters, as in the authors' plotting
        scripts; 0.01 for clusters as well gives the same intervals.
      - M4. The cluster test keeps the observed clusters fixed in every permutation, as the authors' code does and
        as M4 of the claims file fixes. The Methods do not say so, and the usual test, which forms clusters anew,
        is shown as another reading.
      - V1 (10 iterations), V2 (SVM tolerance 1e-4) and V3 (1000 permutations) are shown as variants of the code.
      - Each pair of conditions is decoded once, with the seed of the first claim that uses it, and shared by later
        claims. Permutation tests have the claim's own seed.
  - claim: fig2b-new-delayed-minimal
    outcome: reproduced
    notebook: reproduce_lu_2023_fig2.ipynb
    output: claim:fig2b-new-delayed-minimal
    assumed: true
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/lu-2023-01.yaml | head -c 29000
```

```
mages were prepared. Assumed
        are the PyTorch port vgg_face_dag with its own preprocessing (images stretched to 224 x 224, its mean colour
        removed). It gives 214 components at layer 2 where the paper has 307, so the paper's input was probably
        different.
      - ASSUMPTION (O9). The untrained network has the usual VGG-16 initialisation (weights drawn as in torchvision,
        zero biases) and dropout left on, which is unusual. Figure S2B shows grain over the RDMs of layers 14 and
        16 only, which dropout produces here and evaluation mode does not; layer 14 is grainier here than in the
        figure. PyTorch's plain layer initialisation and no dropout are shown as other readings. With both, one
        component holds over 95% of the variance at layer 16, and at layer 14 for the Fatigue model, and the similarity
        there is undefined.
      - ASSUMPTION (O5). Equation 1 and Modified DCNN RDMs give alpha and beta opposite meanings. The meanings in
        the sentences are followed (90% of nodes, coefficient 0.5 or 0.05). Figure S3A does not decide between the
        two. The reading by symbol is shown.
      - ASSUMPTION (O6, O7). n counts the nodes with nonzero activation (Modified DCNN RDMs; Figure 1E), and PCA
        is fitted on the 1350 vectors ('we input these vectors into PCA'). All nodes, and PCA fitted on the 450
        originals, are shown. PCA fitted per presentation condition gives vectors of different lengths that cannot
        be correlated, so it was not run. Nodes are not standardised before the PCA, as the text does not mention
        it. Standardised nodes are shown as another reading; they bring layer 2 within tolerance of 307 components
        and give the Sharpening RDMs blocks that Figures S3B and S3D do not have.
      - ASSUMPTION (O8). Layers 2 to 14 are taken after the ReLU, as Equation 1 orders activations down to zero.
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 attempts/lu-2023-01.yaml
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/fig2.txt
```

```
yer 14 is grainier than in Figure S2B (problem 6). Figure S3A is
      now compared and does not decide O5, so it is no longer cited for it (problem 7). The artefacts left after
      ICA are shown for each rule, and the text says that the adopted rule misses the blinks of sub-006 (problem
      8). Its two points on the claims file, that fixed clusters (M4) come from the code alone and that O8 is fixed
      in one claim and open in another, are not errors in what the file says of the paper. Both are handled as open
      details and the claims file is unchanged.'
    results:
      - claim: fig2a-new-immediate-faces
        agrees: true
        outcome: partially_reproduced
        reason: 'UN-UI runs 200–1500 ms, as reported. FN-FI starts at 260 ms (allowed 200 ± 20), and the weaker
          outcome counts (cell 24). With the authors'' epochs it is reproduced. Problem 1: the high-pass filter
          is not varied; the likely source is content outside the compared band, probably slow drift below 1 Hz.'
        response: Outcome changed to reproduced. The filter was varied as problem 1 asks. The authors' epochs match
          a filter that keeps nothing outside 0.1 to 30 Hz and not EEGLAB's default one, so the sharp filter is
          now the adopted reading of O2, chosen on the signals before decoding with it. The default filter is kept
          as reading O2b. The familiar onset is then 220 ms under ICA. Under O2b it is 260 ms and the claim is partially
          reproduced.
      - claim: fig2a-new-immediate-scrambled
        agrees: true
[... 169 more lines not kept]
```

```
=== [0] markdown 
# Lu and Ku (2023), Figure 2: decoding repetition from the EEG (ds002718)

**Paper.** Lu Z, Ku Y (2023). Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
suppression. *iScience* 26, 108501. [doi:10.1016/j.isci.2023.108501](https://doi.org/10.1016/j.isci.2023.108501).
The claims file was written from the full text in PubMed Central (PMC10711494), the supplement and the authors' code
(OSF unhzm).

**Dataset.** [OPENNEURO:ds002718](https://openneuro.org/datasets/ds002718/versions/1.1.0), snapshot 1.1.0,
doi:10.18112/openneuro.ds002718.v1.1.0. The paper cites the dataset without a version. 1.1.0 is the most recent
snapshot. It was made in 2025, after the paper, so its files are compared below with 1.0.5 and 1.0.4, the snapshots of
the time of the authors' code: the recordings and the images are the same files. The `id` (checksum) of each file read
is printed below.

**Outside input.** The authors' own epochs (`EEGdata.zip`, OSF unhzm, file u6xwv version 1), used only as a second
reading of the preprocessing (O1 of the claims file) and to check the recordings against what the authors analysed.

**Adopted readings.** A filter that keeps only 0.1 to 30 Hz (O2), ICA with automatic selection of eye components (O1 a),
decoding accuracies smoothed as in the authors' code (O3 a), 0.01 per time point and 0.05 per cluster as in their code
(O4 a), and the cluster test of their code (M4). The result under every other
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/fig2.txt | head -c 29500
```

```
0.0388             70         68                 68
sub-006               True        0.9999      0.9999      1.0000                         0.9993                     0.4366             70         69                 69
sub-007               True        1.0000      1.0000      1.0000                         0.9996                     0.7467             70         68                 68
sub-008               True        1.0000      0.9999      1.0000                         0.9997                     0.4403             70         68                 68
sub-009               True        1.0000      0.9999      1.0000                         0.9999                     0.2101             70         68                 68
sub-010               True        0.9999      1.0000      1.0000                         1.0002                     0.5801             70         69                 69
sub-011               True        0.9996      0.9991      0.9999                         0.9986                     0.7215             70         69                 69
sub-012               True        1.0000      1.0000      1.0000                         1.0000                     0.0643             70         68                 68
sub-013               True        1.0000      1.0000      1.0000                         0.9999                     0.2746             70         68                 68
sub-014               True        0.9999      1.0000      1.0000                         0.9996                     0.2220             70         69                 69
sub-015               True        1.0000      1.0001      1.0000                         0.9993                     0.1855             70         69                 69
sub-016               True        0.9999      1.0001      1.0000                         0.9999                     0.6013             70         69                 69
sub-017               True        1.0006      1.0002      0.9998                         1.0000     
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/fig2.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/fig2.txt
```

```
only                       SN-SI
               adopted partially_reproduced partially_reproduced [(300, 1060), (1180, 1400)]
                seed 2 partially_reproduced partially_reproduced [(280, 1060), (1320, 1400)]
                seed 3 partially_reproduced partially_reproduced [(300, 1080), (1180, 1400)]
                seed 4 partially_reproduced partially_reproduced [(280, 1060), (1260, 1400)]
                seed 5 partially_reproduced partially_reproduced [(300, 1080), (1200, 1400)]
   O1b authors' epochs partially_reproduced partially_reproduced [(300, 1060), (1260, 1380)]
    O2b default filter partially_reproduced partially_reproduced               [(280, 1060)]
      O3b not smoothed partially_reproduced partially_reproduced    [(300, 360), (380, 940)]
      O4b cluster 0.01 partially_reproduced partially_reproduced [(300, 1060), (1180, 1400)]
           O1b and O3b partially_reproduced partially_reproduced               [(300, 1020)]
    usual cluster test partially_reproduced partially_reproduced [(300, 1060), (1180, 1400)]
       O2b, usual test partially_reproduced partially_reproduced               [(280, 1060)]
              EOG rule partially_reproduced partially_reproduced               [(300, 1040)]
           either rule partially_reproduced partially_reproduced               [(300, 1040)]
                no ICA partially_reproduced partially_reproduced [(300, 1080), (1260, 1380)]
no ICA, default filter partially_reproduced partially_reproduced               [(280, 1060)]
     V1 ten iterations partially_reproduced partially_reproduced   [(320, 460), (480, 1000)]
     V2 tolerance 1e-4 partially_reproduced partially_reproduced [(300, 1060), (1180, 1400)]
  V3 1000 permutations partially_reproduced partially_reproduced [(300, 1060), (1180, 1400)]
[... 322 more lines not kept]
```

```
sual test': 'partially_reproduced'} ; under these variants: {'EOG rule': 'partially_reproduced', 'no ICA': 'partially_reproduced', 'no ICA, default filter': 'partially_reproduced'}


=== [54] markdown 
**Result: reproduced, resting on an assumption and sensitive to the random seed.** Familiar faces are decoded better than scrambled ones from 440 to 840 ms and
unfamiliar faces from 420 to 760 ms, both within tolerance of the reported 440 to 840 and 440 to 780 ms. Four of the five seeds
give this outcome; the fifth adds an interval for familiar faces from 1060 to 1120 ms and is partially reproduced. The usual cluster test and no smoothing agree. On the
authors' epochs the windows match as well, but familiar faces also differ just after 0 ms, which rule W counts. It rests on the filter: with the default
one both differences last to 1160 ms or later.

=== [55] markdown 
## Figure 2B: cross-temporal decoding

Each of the nine matrices is tested against 0.5 over 0 to 1500 ms on both axes (M4, 0.01). The two measures are the number
of significant cells (of 5625) and the group-mean accuracy over all those 5625 cells.

=== [56] code 
PRES, FACES = ["N-I", "N-D", "I-D"], ["F", "U", "S"]
CT_CLAIM = "fig2b-new-immediate-most-pronounced"
cells, means, ct_masks = {}, {}, {}
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/fig4.txt
```

```
=== [0] markdown 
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
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/fig4.txt | head -c 29500
```

```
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
  adopted one rests on the sentences of Modified DCNN RDMs.

=== [17] markdown 
## Similarity and how the claims are judged

Valid similarity is the Spearman correlation of the EEG's 36 accuracies with VGG-Face's compressed RDM minus the same with
the untrained network's, per participant and bin, tested against zero from 0 to 1500 ms (M7, M4 at 0.05). The rows of each
table are the readings; each changes one thing from `adopted`, except where two are named. `O1b and O2b` takes the
default filter without ICA. A row reads `undefined` where an RDM cannot be computed: with PyTorch's plain
initialisation in evaluation mode (`O9 both`) the untrained network answers all images almost alike, one component holds
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/fig4.txt | head -c 29500;
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/fig4.txt; cat entries/lu-2023/README.md entries/lu-2023/entry.yaml; ls -la executed/lu-2023; date -u
```

**Agent calls Bash**

```bash
cat entries/lu-2023/facerep_eeg.py
```

```
[(100, 460)] [(120, 580)]
              O6b all nodes not_reproduced             [(120, 420)] [(120, 460)]
                O5b and O6b not_reproduced             [(120, 420)] [(120, 520)]
             O7b PCA on new not_reproduced [(120, 220), (240, 360)] [(120, 380)]
     O7d nodes standardised not_reproduced             [(120, 460)] [(120, 460)]
             O8 before ReLU not_reproduced             [(120, 440)] [(140, 360)]
         O8 layer 16 signed not_reproduced             [(100, 460)] [(120, 460)]
              O9 no dropout not_reproduced             [(100, 460)] [(120, 460)]
        O9 plain layer init not_reproduced             [(100, 440)] [(120, 460)]
                    O9 both not_reproduced             [(100, 440)] [(120, 460)]
 O10b similarities smoothed not_reproduced              [(80, 460)] [(100, 460)]
          V1 ten iterations not_reproduced             [(120, 460)] [(120, 460)]
       V3 1000 permutations not_reproduced             [(100, 460)] [(120, 460)]
        V4 t-test, smoothed not_reproduced             [(100, 440)] [(120, 440)]
         usual cluster test not_reproduced             [(100, 460)] [(120, 460)]
            O7d, usual test not_reproduced             [(120, 460)] [(120, 460)]

adopted: not_reproduced ; five seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
other outcome under these readings of the open details: none ; under these variants: none
layer 6: largest mean valid similarity 0.137 at 300 ms
[... 321 more lines not kept]
```

```
kes the
activations before the ReLU, where Sharpening has more (8 layers and 120 bins against 7 and 97).

The pattern is not the one the paper argues from. Of Fatigue's 159 bins, 124 lie before 500 ms. They include layers 6 and 8,
where the paper has none. From 600 to 860 ms the mean valid similarity of the Fatigue model is negative at layers 4 to 16, down to -0.140 at layer 14, where the
paper reports sustained similarity at layers 14 and 16. The Fatigue model is also ahead in similarity
to the EEG without the untrained baseline, by 0.063 to 0.106. The outcome concerns these two models, not mechanisms the paper did
not model.

=== [51] markdown 
## Summary

| Claim | Outcome | Measured | Reported |
|---|---|---|---|
| layer2-pca-307 | Not reproduced (assumption) | 214 components (286 with standardised nodes) | 307 |
| fig4a-fatigue-layer16 | Partially reproduced (assumption) | 120 to 460 ms | 200 to 1320 ms |
| fig4a-fatigue-layer14 | Partially reproduced (assumption) | 120 to 460 ms | 160 to 1000 ms |
| fig4a-fatigue-early-layers | Partially reproduced (assumption; depends on the seed) | layer 2 400 to 1100 ms, layer 4 120 to 440 and 1400 to 1500 ms | 120 to 1420 and 120 to 1220 ms, with gaps |
| fig4a-fatigue-layers-10-12 | Partially reproduced (assumption) | 120 to 460 ms at both | 480 to 560 and 260 to 560 ms, both also 1380 to 1500 ms |
| fig4a-fatigue-none-layers-6-8 | Not reproduced (assumption) | 100 to 460 and 120 to 460 ms | no interval |
[... 117 more lines not kept]
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf7e7022-a16b-4ca9-945d-1faf97786ac0/tool-results/bigwjjvvg.txt

Preview (first 2KB):
"""EEG side of the Lu & Ku (2023) attempt on OpenNeuro ds002718, snapshot 1.1.0.

Streams the EEGLAB recordings, preprocesses them, decodes pairs of conditions and runs the cluster test.
Where each parameter comes from (M, O and V numbers are those of the header of claims/lu-2023.yaml):

- band-pass 0.1 to 30 Hz, then ICA for blinks and eye movements, then epochs of -500 to 1500 ms without
  baseline correction: Methods, "Data and experimental information" (M1).
- the filter keeps what lies between 0.1 and 30 Hz and nothing else, run by run. ASSUMPTION (O2): the Methods give no
  design, only "to retain data within the 0.1 to 30 Hz range", and the authors' own epochs match this filter at every
  frequency. Variant: EEGLAB's default (pop_eegfiltnew, Hamming windowed sinc, transition 0.1 Hz here because of the
  low edge), which passes half the amplitude at 0.05 Hz; the authors' epochs do not match it below 1 Hz.
- ICA is extended Infomax, EEGLAB's default algorithm, solved with Picard, which maximises the same likelihood;
  components with an ICLabel "eye" probability of 0.9 or more (EEGLAB's default flag for eye components) are
  removed. ASSUMPTION (O1): the paper gives neither the algorithm nor the rule. Variants: components picked by
  their correlation with the EOG channels, by either rule, no removal at all, and the authors' own epochs (OSF unhzm).
- channels 61 to 64 (EOG, ECG) dropped, leaving 70: the authors' eeg/decoding.py (M1).
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,420p entries/lu-2023/facerep_eeg.py
```

```
import math
import multiprocessing
import time
import urllib.request
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from types import SimpleNamespace

import numba as nb
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import ndimage, stats
from scipy.signal import firwin, oaconvolve

DATASET = "ds002718"
VERSION = "1.1.0"
SUBJECTS = [f"sub-{i:03d}" for i in range(2, 20)]
FS = 250
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "O2\b\|O7\|O1 \|O1b\|O8\|O6\|EEGLAB" -A4 claims/lu-2023.yaml | head -230; grep -n "fig4b-sharpening-layer16-weak" -A45 claims/lu-2023.yaml | head -80
```

```
10:# on the archive was seen ("Face processing EEG dataset for EEGLAB", snapshot 1.1.0).
11-#
12-# Code read. OSF project unhzm (https://osf.io/unhzm), files dated 2022-12-26, no version tag. Read:
13-# analysis_info.md and the Python scripts in eeg.zip, eeg-dcnn.zip, eeg-model.zip, dcnn-model.zip,
14-# plot.zip and pre.zip. The archives also hold derived results (.h5, .txt, images); the reader opened
--
37:#      EEGLAB to remove blinks and eye movements; epochs -500 to 1500 ms from stimulus onset; no
38-#      baseline correction. The 70 channels are those left after dropping channels 61 to 64 of the
39-#      recording's 74 (eeg/decoding.py).
40-#   M2 Decoding (Methods, Time-by-time EEG decoding). Per participant and pair of conditions: average
41-#      every five time points (500 to 100 bins of 20 ms); shuffle trials; under-sample to equal
--
95:#   O1 ICA. Neither the algorithm, the rule for choosing components, nor their number is given.
96:#      Readings: (a) EEGLAB's default algorithm, with components for blinks and eye movements picked
97-#      by inspection or by an automatic label; (b) the authors' own preprocessed epochs in
98-#      EEGdata.zip at OSF unhzm, which embody their choice (an outside input).
99:#   O2 Filter design, and whether filtering and ICA come before epoching. The text's order (filter,
100:#      ICA, epoch) is followed with EEGLAB's default filter, a standard choice.
101-#   O3 Smoothing of decoding accuracies. The paper mentions none. eeg/decoding.py leaves NeuroRA's
102-#      default on, a 5 x 5 bin moving average of each participant's matrix, from whose diagonal the
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lu-2023/verifier-1-report.md | head -150; git status --short; python3 - <<'E'
import json
for f in('fig2','fig4'):
    nb=json.load(open(f'entries/lu-2023/reproduce_lu_2023_{f}.ipynb')); ex=json.load(open(f'executed/lu-2023/reproduce_lu_2023_{f}.ipynb'))
    print(f,len(nb['cells']),len(ex['cells']),all(''.join(a['source'])==''.join(b['source']) for a,b in zip(nb['cells'],ex['cells'])), type(nb['cells'][0]['source']))
E
head -c 300 entries/lu-2023/reproduce_lu_2023_fig4.ipynb; which python; python --version; python -c "import yaml,nbformat"
```

```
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
| fig2a-immediate-delayed-faces-over-scrambled | partially_reproduced | Onsets of 440 and 400 ms are within tolerance. Last offsets of 1160 and 1200 ms are not (reported 840 
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^def preprocess_all/,/^def authors_all/p' entries/lu-2023/facerep_eeg.py; cat > $TMPDIR/snap.py <<'E'
import sys; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, numpy as np, pandas as pd, json, urllib.request
q='{ dataset(id:"ds002718"){ snapshots { tag created } } }'
r=urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"python"}))
tags=[s["tag"] for s in json.load(r)["data"]["dataset"]["snapshots"]]; print(tags)
new=fe.snapshot()
S={t:fe.snapshot(t) for t in tags}
for t,o in S.items():
    d=[s for s in fe.SUBJECTS if fe.eeg_name(s,"electrodes.tsv") not in o or o[fe.eeg_name(s,"electrodes.tsv")]["id"]!=new[fe.eeg_name(s,"electrodes.tsv")]["id"]]
    print(t,[n for n in o if n.startswith("participants")],len(o),"electrodes differ",d)
    for s in ("sub-008","sub-014"):
        n=fe.eeg_name(s,"electrodes.tsv")
        if n in o:
            x=fe.read_tsv(o,n); print("  ",s,o[n]["id"],x.iloc[0].tolist())
    if "README" in o:
        rd=fe.fetch(o["README"]["urls"][0]).decode(); print("   warning in README:","Import warning" in rd)
E
executed/lu-2023/.venv/bin/python -c "import sys" && time executed/lu-2023/.venv/bin/python $TMPDIR/snap.py
```

```
def preprocess_all(files, keep=FILTERS, workers=4):
    ctx = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(workers, mp_context=ctx) as ex:
        return list(ex.map(_prep, [(files, s, keep) for s in SUBJECTS]))


def authors_all(keep_full=True):
['1.0.0', '1.0.1', '1.0.2', '1.0.3', '1.0.4', '1.0.5', '1.1.0']
1.0.0 ['participants.json', 'participants.tsv'] 629 electrodes differ ['sub-002', 'sub-003', 'sub-004', 'sub-005', 'sub-006', 'sub-007', 'sub-008', 'sub-009', 'sub-010', 'sub-011', 'sub-012', 'sub-013', 'sub-014', 'sub-015', 'sub-016', 'sub-017', 'sub-018', 'sub-019']
   sub-008 dc8a16eeb7c34094f9a34841120e06c3c3483a76 ['EEG001', np.float64(-4.57), np.float64(-7.47), np.float64(1.64)]
   sub-014 a98c7d2b8f9dc57f419318051e5f6e7dfc612d44 ['EEG001', np.float64(-4.62), np.float64(-7.1), np.float64(2.51)]
   warning in README: False
1.0.1 ['participants.json', 'participants.tsv'] 629 electrodes differ ['sub-002', 'sub-003', 'sub-004', 'sub-005', 'sub-006', 'sub-007', 'sub-008', 'sub-009', 'sub-010', 'sub-011', 'sub-012', 'sub-013', 'sub-014', 'sub-015', 'sub-016', 'sub-017', 'sub-018', 'sub-019']
   sub-008 dc8a16eeb7c34094f9a34841120e06c3c3483a76 ['EEG001', np.float64(-4.57), np.float64(-7.47), np.float64(1.64)]
   sub-014 a98c7d2b8f9dc57f419318051e5f6e7dfc612d44 ['EEG001', np.float64(-4.62), np.float64(-7.1), np.float64(2.51)]
   warning in README: False
1.0.2 ['participants.json', 'participants.tsv'] 630 electrodes differ ['sub-008', 'sub-014']
   sub-008 dc8a16eeb7c34094f9a34841120e06c3c3483a76 ['EEG001', np.float64(-4.57), np.float64(-7.47), np.float64(1.64)]
   sub-014 a98c7d2b8f9dc57f419318051e5f6e7dfc612d44 ['EEG001', np.float64(-4.62), np.float64(-7.1), np.float64(2.51)]
   warning in README: False
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/snap2.py <<'E'
import sys,re; sys.path.insert(0,'entries/lu-2023')
import facerep_eeg as fe, numpy as np, pandas as pd
for t in ('1.0.0','1.0.1','1.0.2','1.0.3','1.0.4','1.0.5','1.1.0'):
    o=fe.snapshot(t)
    print("=====",t,[n for n in o if '/' not in n])
    for n in ("README","README.md","CHANGES"):
        if n in o:
            s=fe.fetch(o[n]["urls"][0]).decode(errors='replace')
            print('--',n,len(s)); 
            if n=="CHANGES" and t in('1.0.5','1.1.0'): print(s)
            for l in s.splitlines():
                if re.search(r'rotat|locat|90|subjects? 8|electrode|import',l,re.I): print('   >',l[:400])
    a=[]
    for s in fe.SUBJECTS:
        x=fe.read_tsv(o,fe.eeg_name(s,"electrodes.tsv"))[["x","y","z"]].apply(pd.to_numeric,errors="coerce").values; a.append(x[0].round(1).tolist())
    print(a)
E
executed/lu-2023/.venv/bin/python $TMPDIR/snap2.py
```

```
===== 1.0.0 ['CHANGES', 'README', 'dataset_description.json', '._README', '._dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv']
-- README 1137
-- CHANGES 180
[[-4.2, -6.6, 1.7], [-4.3, -7.1, 2.5], [-5.0, -6.8, 3.2], [-3.9, -6.7, 3.5], [-4.2, -7.3, 3.8], [-5.2, -7.4, 2.8], [-4.6, -7.5, 1.6], [-3.8, -6.8, 1.8], [-4.1, -7.7, 3.8], [-4.2, -7.6, 3.0], [-5.0, -7.2, 3.0], [-4.4, -7.3, 1.9], [-4.6, -7.1, 2.5], [-4.7, -7.9, 4.0], [-4.2, -6.7, 3.0], [-3.9, -7.7, 4.8], [-4.7, -7.2, 0.4], [-3.9, -8.3, 3.1]]
===== 1.0.1 ['CHANGES', 'README', 'dataset_description.json', '._README', '._dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv']
-- README 1137
-- CHANGES 225
[[-4.2, -6.6, 1.7], [-4.3, -7.1, 2.5], [-5.0, -6.8, 3.2], [-3.9, -6.7, 3.5], [-4.2, -7.3, 3.8], [-5.2, -7.4, 2.8], [-4.6, -7.5, 1.6], [-3.8, -6.8, 1.8], [-4.1, -7.7, 3.8], [-4.2, -7.6, 3.0], [-5.0, -7.2, 3.0], [-4.4, -7.3, 1.9], [-4.6, -7.1, 2.5], [-4.7, -7.9, 4.0], [-4.2, -6.7, 3.0], [-3.9, -7.7, 4.8], [-4.7, -7.2, 0.4], [-3.9, -8.3, 3.1]]
===== 1.0.2 ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv']
-- README 1137
-- CHANGES 325
   >   - Rotation of channel montage to fit RAS coordinates
   >  - Rotation of channel montage to fit RAS coordinates
[[-6.6, 4.2, 1.7], [-7.1, 4.3, 2.5], [-6.8, 5.0, 3.2], [-6.7, 3.9, 3.5], [-7.3, 4.2, 3.8], [-7.4, 5.2, 2.8], [-4.6, -7.5, 1.6], [-6.8, 3.8, 1.8], [-7.7, 4.1, 3.8], [-7.6, 4.2, 3.0], [-7.2, 5.0, 3.0], [-7.3, 4.4, 1.9], [-4.6, -7.1, 2.5], [-7.9, 4.7, 4.0], [-6.7, 4.2, 3.0], [-7.7, 3.9, 4.8], [-7.2, 4.7, 0.4], [-8.3, 3.9, 3.1]]
===== 1.0.3 ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv']
-- README 1138
-- CHANGES 372
   >   - Rotation of channel montage to fit RAS coordinates
   >  - Rotation of channel montage to fit RAS coordinates
[[-6.6, 4.2, 1.7], [-7.1, 4.3, 2.5], [-6.8, 5.0, 3.2], [-6.7,
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/lu-2023/facerep_net.py | sed -n '1,400p'; sed -n '/^def decode/,$p' entries/lu-2023/facerep_eeg.py
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/entry.py | grep -n "def \|max_workers\|stamp\|parallel" | head -60; grep -n "nbclient\|nbconvert\|execute" tools/entry.py | head
```

```
<persisted-output>
Output too large (32.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf7e7022-a16b-4ca9-945d-1faf97786ac0/tool-results/bl7zxj5kw.txt

Preview (first 2KB):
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
[... 6 more lines not kept]
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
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
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
25:`run` builds a fresh virtual environment from the lock file and executes each
27:directory. The executed copies
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,420p entries/lu-2023/facerep_net.py | grep -v "^$" | tail -230; sed -n '/^def decode(/,$p' entries/lu-2023/facerep_eeg.py
```

```
else:
            if spatial:
                nodes.append(helper.make_node("Flatten", [x], ["flat"]))
                x, spatial = "flat", False
            nodes.append(helper.make_node("Gemm", [x, name + ".weight", name + ".bias"], [name], transB=1))
        nodes.append(helper.make_node("Relu", [name], [name + "r"]))
        x, pre = name + "r", name
        if name in POOL_AFTER:
            for a in (x, pre):
                nodes.append(helper.make_node("MaxPool", [a], [a + "p"], kernel_shape=[2, 2], strides=[2, 2]))
            x, pre = x + "p", pre + "p"
    outs = [pre, x]
    graph = helper.make_graph(nodes, "stage", [helper.make_tensor_value_info("x", TensorProto.FLOAT, None)],
                              [helper.make_tensor_value_info(o, TensorProto.FLOAT, None) for o in outs],
                              [numpy_helper.from_array(w[f"{n}.{k}"], f"{n}.{k}") for n in names for k in ("weight", "bias")])
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 13)], ir_version=8)
    opt = ort.SessionOptions()
    opt.intra_op_num_threads = threads
    return ort.InferenceSession(model.SerializeToString(), opt, providers=["CPUExecutionProvider"]), outs
def layers(w, x, both=False, batch=15, threads=4, dropout=None, start=2):
[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def run\|def _run\|def execute\|ThreadPool\|--only\|add_argument\|def _stamp\|code_of" -A3 tools/entry.py | sed -n 1,90p; date -u
```

```
175:def code_of(notebook_path: Path) -> str:
176-    nb = nbformat.read(notebook_path, as_version=4)
177-    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")
178-
--
241:        code = code_of(path)
242-        for dandiset in dandisets:
243-            if dandiset not in code and dandiset not in helper_code:
244-                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
--
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
634-    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
635-    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636-    if stamp:
--
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
737-                        help="the entry directory, e.g. entries/000582-sargolini-2006; `check` takes several")
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
[... 11 more lines not kept]
```

**Agent**

Now I'll run the checks that supply the missing numbers, with the EEG and network parts side by side. The edits that don't depend on those numbers go in at the same time.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev && cat > $TMPDIR/dev/a.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/lu-2023')
import numpy as np, facerep_eeg as fe
D=os.environ['TMPDIR']+'/dev/'
if __name__=="__main__":
    t=time.time(); files=fe.snapshot()
    sub=fe.preprocess_all(files,workers=3)
    sets={k:[(r["sets"][k],r["labels"]) for r in sub] for k in sub[0]["sets"]}
    del sub
    sets["authors"]=[(x,l) for x,l,_ in fe.authors_all(False)]
    pickle.dump(sets,open(D+'sets.pkl','wb'),4); print('pre',time.time()-t,flush=True)
    seeds=[fe.decoding_seed((fe.CONDITIONS[i],fe.CONDITIONS[j])) for i,j in fe.PAIRS]
    for k in ("ica","default ica","eog","either","none","authors"):
        a=fe.decode(sets[k],fe.PAIRS,seeds)[0]; np.save(D+k.replace(' ','_')+'.npy',a); print(k,time.time()-t,flush=True)
    w=[(0,1),(3,4),(6,7),(0,2),(3,5),(6,8),(1,2),(4,5),(7,8)]
    C="fig2a-new-immediate-faces"; rng=np.random.default_rng(fe.test_seed(C,30)); ns=[]
    for x,l in sets["ica"]:
        l=l.copy()
        for f in range(3):
            on=np.flatnonzero(l//3==f); l[on]=rng.permutation(l[on])
        ns.append((x,l))
    c=np.einsum("sptt->spt",fe.decode(ns,w,[fe.test_seed(C,31+k) for k in range(9)])[0]).mean(2)
    np.save(D+'null.npy',c); print('done',time.time()-t)
E
cat > $TMPDIR/dev/b.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/lu-2023')
import numpy as np, facerep_eeg as fe, facerep_net as fn
D=os.environ['TMPDIR']+'/dev/'
t=time.time(); files=fe.snapshot(); _,im=fn.stimuli(files); x=fn.to_input(im); w,_=fn.trained_weights()
L="fig4a-fatigue-layer16"; short=("main","O8 other rank, layer 16")
f=fn.network_rdms(w,x,short)[0]; print('face',time.time()-t,flush=True); del w
s,d=fe.claim_seed(L,27),np.random.default_rng(fe.claim_seed(L,28))
u=fn.network_rdms(fn.random_weights(s,"vgg"),x,short,d)[0]; print('un',time.time()-t,flush=True)
pickle.dump((f,u),open(D+'net.pkl','wb'))
d=np.random.default_rng(fe.claim_seed(L,28))
u2=fn.network_rdms(fn.random_weights(s,"layer"),x,short,d)[0]
pickle.dump((f,u,u2),open(D+'net.pkl','wb')); print('layer',time.time()-t)
E
P=executed/lu-2023/.venv/bin/python
$P $TMPDIR/dev/b.py > $TMPDIR/dev/b.log 2>&1 & $P $TMPDIR/dev/a.py > $TMPDIR/dev/a.log 2>&1 & wait; grep -v onnxruntime $TMPDIR/dev/a.log; tail -5 $TMPDIR/dev/b.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json
def load(f): return json.load(open(f'entries/lu-2023/reproduce_lu_2023_{f}.ipynb'))
def save(f,nb):
    json.dump(nb,open(f'entries/lu-2023/reproduce_lu_2023_{f}.ipynb','w'),indent=1,ensure_ascii=False); open(f'entries/lu-2023/reproduce_lu_2023_{f}.ipynb','a').write('\n')
def rep(nb,i,old,new):
    s=''.join(nb['cells'][i]['source']); assert s.count(old)==1,(i,s.count(old),old)
    nb['cells'][i]['source']=s.replace(old,new).splitlines(True)
def setsrc(nb,i,s): nb['cells'][i]['source']=s.strip('\n').splitlines(True)
if __name__=="__main__":
    a=load('fig2')
    rep(a,0,"""match a filter with a sharp edge at 0.1 Hz and not the default one (shown below). The filter was chosen from that
comparison of signals, before the claims were decoded with it. The default filter is kept as the reading `O2b`.""",
"""match a filter with a sharp edge at 0.1 Hz and not the default one (shown below). The filter was chosen from that
comparison of signals, before the claims were decoded with it. The choice was not blind to the outcomes, though. Three outcomes changed
from partially reproduced to reproduced with it, and the first round had already shown that the authors' epochs, which this filter matches, give
reproduced for two of the three (fig2a-new-immediate-faces and fig2b-familiar-more-substantial; the third is
fig2a-immediate-delayed-faces-over-scrambled). The default filter is kept as the reading `O2b`.""")
    setsrc(a,8,'''
for tag in ("1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.0.4", "1.0.5", "1.1.0"):
    names = old[tag] = fe.snapshot(tag)
    print(tag, "participants files:", [n for n in names if n.startswith("participants")])
print(fe.read_tsv(old["1.0.5"], "participants.tsv").head(3).to_string(index=False))
''')
    s=''.join(a['cells'][10]['source'])
    setsrc(a,10,s+'''

place = lambda o, s: fe.read_tsv(o, fe.eeg_name(s, "electrodes.tsv"))[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").values
print("\\nEach snapshot: participants whose electrodes.tsv is over 1 cm from that of 1.1.0, EEG001 (x, y) in three participants, and whether README or CHANGES name subjects 8 and 14")
for tag in sorted(old):
    at = {s: place(old[tag], s) for s in fe.SUBJECTS}
    far = [s for s, r in zip(fe.SUBJECTS, subjects) if np.nanmax(np.abs(at[s] - r["elec"])) > 1]
    text = "".join(fe.fetch(old[tag][n]["urls"][0]).decode() for n in ("README", "CHANGES"))
    print(tag, "all 18" if len(far) == 18 else far or "none", {s: at[s][0, :2].tolist() for s in ("sub-002", "sub-008", "sub-014")}, "; named:", "subjects 8 and 14" in text)
''')
    rep(a,11,"which all the earlier ones checked here had","which all six earlier ones had")
    rep(a,11,"""`electrodes.tsv`; it was the `electrodes.tsv` of 1.0.5 that differed, and 1.1.0 corrected it. None of this affects the
analysis.""","""`electrodes.tsv`. It was `electrodes.tsv` that was wrong, in the snapshots 1.0.2 to 1.0.5. Snapshot 1.0.2 turned the positions of the other
16 participants by 90 degrees and left these two as they were. No README or change log before 1.1.0 names the two participants, and 1.1.0 corrected
their files. The one step here that uses positions is ICLabel, which is given those of `electrodes.tsv` of 1.1.0, so none of this affects the analysis.""")
    setsrc(a,19,'''
rng_b = np.random.default_rng(fe.test_seed("fig2a-new-immediate-faces", 30))
null_sets = []
for x, lab in sets["ica"]:
    lab = lab.copy()
    for f in range(3):                              # new, immediate and delayed shuffled within each face type
        on = np.flatnonzero(lab // 3 == f)
        lab[on] = rng_b.permutation(lab[on])
    null_sets.append((x, lab))
null_pairs = [(f + a, f + b) for a, b in ((0, 1), (0, 2), (1, 2)) for f in (0, 3, 6)]
chance = np.einsum("sptt->spt", fe.decode(null_sets, null_pairs, [fe.test_seed("fig2a-new-immediate-faces", 31 + k) for k in range(9)])[0]).mean(2)
print("Labels shuffled within each face type: mean accuracy, sd over participants, participants below 0.5")
for k, (i, j) in enumerate(null_pairs):
    m = chance[:, k]
    print(f"  {fe.CONDITIONS[i]}-{fe.CONDITIONS[j]}: {m.mean():.3f}, {m.std(ddof=1):.3f}, {(m < 0.5).sum()} of 18")
print("Differences between face types with labels shuffled (mean, paired t-test, 18 participants):")
for k, name in enumerate(("N-I", "N-D", "I-D")):
    for (a, b), label in zip(((0, 1), (0, 2), (1, 2)), ("F - U", "F - S", "U - S")):
        d = chance[:, 3 * k + a] - chance[:, 3 * k + b]
        print(f"  {name} {label}: {d.mean():+.3f}, p = {stats.ttest_1samp(d, 0)[1]:.2f}")
before = {p: float(np.einsum("sptt->spt", acc["ica", 0])[:, k, :25].mean().round(3)) for k, p in enumerate(f"{a}-{b}" for a, b in pairs)}
print("real labels, mean accuracy before the image appears (-500 to 0 ms):", before)
''')
    rep(a,1,"import pandas as pd\n","import pandas as pd\nfrom scipy import stats\n")
    rep(a,25,"""for rd in ("adopted", "O1b authors' epochs", "O2b default filter", "usual cluster test"):""","for rd in READ:")
    rep(a,51,"""With the default
filter decoding of scrambled faces ends at 600 ms, and the usual cluster test finds none.""","""With the default
filter decoding of scrambled faces ends at 600 ms, and the default filter and the usual cluster test together find none. With the adopted filter the
usual test finds the same 480 to 900 ms.""")
    rep(a,70,"""What differs is the edges of some intervals.""","""What differs is the edges of some intervals, two reported intervals that are
missing here (familiar over unfamiliar faces, new against immediate, 1120 to 1220 ms, and new against delayed familiar faces, 1100 to 1160 ms), and one that
the paper does not report (unfamiliar over scrambled faces, new against immediate, 1040 to 1180 ms).""")
    rep(a,70,"""fig2b-familiar-more-substantial) are partially reproduced with EEGLAB's default filter.""","""fig2b-familiar-more-substantial) are partially reproduced with EEGLAB's default filter, which the claims file calls the standard choice. The filter was changed after the first
  verification round, on the evidence of the signals, when two of these three were already known to be reproduced on the authors' epochs.""")
    rep(a,70,"""for two participants that agree with `electrodes.tsv` in this snapshot.""","""for two participants that agree with `electrodes.tsv` in this snapshot. In the snapshots 1.0.2 to 1.0.5 it is `electrodes.tsv` that is rotated for these two.""")
    save('fig2',a)
    b=load('fig4')
    rep(b,0,"""result under each other reading is shown for every claim.""","""result under each other reading is shown for every claim, except `O7c` (PCA fitted for each presentation condition apart), which cannot be computed.
The adopted filter departs from EEGLAB's default, which the claims file calls a standard choice, for the reasons given in
`reproduce_lu_2023_fig2.ipynb`; the default filter is the reading `O2b`.""")
    rep(b,1,"""{"": ("ica",), "default ": ("none",)}""","""{"": ("ica",), "default ": ("ica", "none")}""")
    rep(b,1,"""for k in ("ica", "default none")}""","""for k in ("ica", "default ica", "default none")}""")
    rep(b,8,"""for k in ("authors", "default none"):""","""for k in ("authors", "default ica", "default none"):""")
    rep(b,7,"and once from the authors' epochs.","and once each from the authors' epochs and from the default filter with and without ICA.")
    rep(b,16,"""have blocks at layers
  6 to 12 that Figure S3D does not have.""","""have blocks at layers
  6 to 14 that Figure S3D does not have (0.39 at layer 6, 0.28 at layers 10 and 12, 0.37 at layer 14).""")
    rep(b,17,"""`O1b and O2b` takes the
default filter without ICA.""","""`O2b default filter` is
EEGLAB's default filter with the adopted ICA, and `no ICA, default filter` the same filter with no component removed.""")
    rep(b,18,""""O1b and O2b": dict(eeg="default none"),""",""""O2b default filter": dict(eeg="default ica"),""")
    rep(b,18,""""V1 ten iterations": dict(eeg="ten"),""",""""no ICA, default filter": dict(eeg="default none"), "V1 ten iterations": dict(eeg="ten"),""")
    rep(b,46,"""agreement({r[0]: r[1] for r in rows})""","""agreement({r[0]: r[1] for r in rows})


def extents(mask):
    \"\"\"Each cluster of a matrix, largest first: cells, and the training and test times it spans (ms).\"\"\"
    lab, k = ndimage.label(mask)
    spans_ = [(int((lab == c).sum()), *[(int(v.min()) * 20, int(v.max()) * 20 + 20) for v in np.nonzero(lab == c)]) for c in range(1, k + 1)]
    return sorted(spans_, reverse=True)


print("\\nClusters (cells, training times, test times):")
for rd, m in [(r, "sharpening") for r in [*list(READ)[:5], "O9 no dropout", "O9 plain layer init", "O8 layer 16 signed"]] + [("adopted", "fatigue")]:
    print(f"  {m}, {rd}:", extents(CT[rd, m][1]))""")
    rep(b,51,"blocks at layers 6 to 12 that Figure S3D","blocks at layers 6 to 14 that Figure S3D")
    b['cells'].insert(51,{"cell_type":"code","id":"fig4-resources","metadata":{"tags":["sanity"]},"execution_count":None,"outputs":[],"source":'''import resource
peak = {k: resource.getrusage(v).ru_maxrss / 2 ** 20 for k, v in (("this process", resource.RUSAGE_SELF), ("the largest preprocessing worker, of four", resource.RUSAGE_CHILDREN))}
print("Peak memory (GB):", {k: round(v, 1) for k, v in peak.items()})'''.splitlines(True)})
    save('fig4',b)
    print("ok")
E
python3 $TMPDIR/edit1.py && git diff --stat && grep -n '"id"' entries/lu-2023/reproduce_lu_2023_fig4.ipynb | sed -n '45,56p'
```

```
pre 1196.6875247955322
ica 1289.7677211761475
default ica 1366.6881804466248
eog 1444.8542058467865
either 1521.8880290985107
none 1599.0723624229431
authors 1676.2723088264465
done 1693.1211576461792
[0;93m2027-01-01 04:52:07.545135390 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
face 307.7343270778656
un 649.0900523662567
layer 984.2659335136414
Fri Jan  1 05:20:09 UTC 2027
```

```
ok
 entries/lu-2023/reproduce_lu_2023_fig2.ipynb | 60 +++++++++++++++++++---------
 entries/lu-2023/reproduce_lu_2023_fig4.ipynb | 54 +++++++++++++++++++------
 2 files changed, 84 insertions(+), 30 deletions(-)
955:   "id": "fig4-041",
967:   "id": "fig4-042",
979:   "id": "fig4-043",
1009:   "id": "fig4-044",
1024:   "id": "fig4-045",
1036:   "id": "fig4-046",
1073:   "id": "fig4-047",
1091:   "id": "fig4-resources",
1107:   "id": "fig4-048",
```

**Agent**

Both parts finished. Now I'm running the edited notebook cells on those cached results. Readings I didn't compute get a stand-in, and I'm ignoring their rows.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/c2.py <<'E'
import sys,os,json; sys.path.insert(0,'entries/lu-2023')
import numpy as np, pandas as pd, facerep_eeg as fe
from scipy import stats
D=os.environ['TMPDIR']+'/dev/'; nb=json.load(open('entries/lu-2023/reproduce_lu_2023_fig2.ipynb')); src=lambda i:''.join(nb['cells'][i]['source'])
pairs=fe.WITHIN+[("FN","SN")]; ix=[fe.pair(a,b) for a,b in pairs]
index=[(fe.CONDITIONS.index(a),fe.CONDITIONS.index(b)) for a,b in pairs]
L={k:np.load(D+k.replace(' ','_')+'.npy')[:,ix] for k in("ica","default ica","eog","either","none","authors")}
acc={(k,0):v for k,v in L.items()}
for k in [("ica",r) for r in range(1,5)]+[("ten",0),("tol",0),("default none",0)]: acc[k]=L["ica"]
smooth={}
for k,v in acc.items(): smooth[k]=smooth[("ica",0)] if v is L["ica"] and k!=("ica",0) else fe.smooth2d(v)
exec(src(21)); exec(src(25))
c=np.load(D+'null.npy')
s=src(19); s=s[s.index("null_pairs ="):s.index("chance =")]+"chance=c\n"+s[s.index('print("Labels'):]
exec(s)
E
cat > $TMPDIR/dev/c4.py <<'E'
import sys,os,json,pickle,time; sys.path.insert(0,'entries/lu-2023')
import numpy as np, pandas as pd, facerep_eeg as fe, facerep_net as fn
from scipy import stats,ndimage
pd.set_option("display.width",230,"display.max_columns",40,"display.max_rows",200,"display.max_colwidth",150)
D=os.environ['TMPDIR']+'/dev/'; nb=json.load(open('entries/lu-2023/reproduce_lu_2023_fig4.ipynb')); src=lambda i:''.join(nb['cells'][i]['source'])
class F(dict):
    def __missing__(s,k): return s[(*k[:3],"main")]
f,u,u2=pickle.load(open(D+'net.pkl','rb')); face=F(f); untrained={("vgg",r):F(u) for r in range(5)}; untrained["layer",0]=F(u2)
diag,full16={},{}
for k in("ica","default ica","authors"):
    s=fe.smooth2d(np.load(D+k.replace(' ','_')+'.npy')); diag[k,0]=np.einsum("sptt->stp",s); full16[k,0]=s.astype(np.float32)
for k in [("ica",r) for r in range(1,5)]+[("raw",0),("ten",0),("default none",0)]: diag[k]=diag["ica",0]; full16[k]=full16["ica",0]
L16="fig4a-fatigue-layer16"
import re
for i in (18,20,22,25,28,31,34,37,40,43,46,49): exec(src(i).replace('"cluster"]','"cluster"]'))
E
P=executed/lu-2023/.venv/bin/python
(time $P $TMPDIR/dev/c2.py) > $TMPDIR/dev/c2.log 2>&1 & (time $P $TMPDIR/dev/c4.py) > $TMPDIR/dev/c4.log 2>&1 & wait
cat $TMPDIR/dev/c2.log; echo ======; grep -n "reading  \|adopted\|O2b\|no ICA\|O1b\|no dropout\|layer init\|^  sharp\|^  fatigue\|Error\|real\|other outcome\|reported\|signed:\|windows\|from 0 to 500\|undefined" $TMPDIR/dev/c4.log | cut -c1-900; python3 tools/entry.py check entries/lu-2023 | tail -5; date -u
```

```
Largest cluster p of any interval tested, and how many candidate clusters the test turned down (adopted reading):
  FN-FI    candidates 1, kept 1; sizes and p: [(64, 0.0)]
  UN-UI    candidates 1, kept 1; sizes and p: [(66, 0.0)]
  SN-SI    candidates 3, kept 2; sizes and p: [(2, 0.2364), (38, 0.0), (11, 0.0)]
  N-I F>U  candidates 2, kept 2; sizes and p: [(10, 0.0), (7, 0.0)]
  N-I F>S  candidates 1, kept 1; sizes and p: [(62, 0.0)]
  N-I U>S  candidates 2, kept 2; sizes and p: [(39, 0.0), (7, 0.0006)]
  FN-FD    candidates 1, kept 1; sizes and p: [(13, 0.0)]
  UN-UD    candidates 1, kept 1; sizes and p: [(6, 0.0)]
  SN-SD    candidates 0, kept 0; sizes and p: []
  N-D F>S  candidates 2, kept 1; sizes and p: [(25, 0.0), (3, 0.0684)]
  FI-FD    candidates 1, kept 1; sizes and p: [(44, 0.0)]
  UI-UD    candidates 1, kept 1; sizes and p: [(38, 0.0)]
  SI-SD    candidates 1, kept 1; sizes and p: [(20, 0.0)]
  I-D F>S  candidates 1, kept 1; sizes and p: [(20, 0.0)]
  I-D U>S  candidates 1, kept 1; sizes and p: [(17, 0.0)]
adopted: significant before 0 ms: {'UN-UD': [(-500, -380)]}
seed 2: significant before 0 ms: {'UN-UD': [(-500, -380)]}
seed 3: significant before 0 ms: {'UN-UD': [(-500, -380)]}
seed 4: significant before 0 ms: {'UN-UD': [(-500, -380)]}
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/f2.py <<'E'
import sys,os,json,pickle,time; sys.path.insert(0,'entries/lu-2023')
import matplotlib; matplotlib.use("Agg")
import numpy as np, pandas as pd, facerep_eeg as fe
from scipy import stats
pd.set_option("display.width",220,"display.max_columns",40,"display.max_rows",200,"display.max_colwidth",110)
D=os.environ['TMPDIR']+'/dev/'; nb=json.load(open('entries/lu-2023/reproduce_lu_2023_fig2.ipynb')); src=lambda i:''.join(nb['cells'][i]['source'])
S=pickle.load(open(D+'sets.pkl','rb')); authors=S.pop("authors")
subjects=[dict(sets={k:S[k][i][0] for k in S},labels=S["ica"][i][1]) for i in range(18)]
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i>=16 and i not in (27,57):
        print(f"=== [{i}]",flush=True); exec(src(i))
E
(time executed/lu-2023/.venv/bin/python $TMPDIR/dev/f2.py) > $TMPDIR/dev/f2.log 2>&1; grep real $TMPDIR/dev/f2.log
python3 - <<'E'
import os,re
T=os.environ['TMPDIR']
old=open(T+'/fig2.txt').read(); 
ol=set(l.strip() for l in old.splitlines())
cur=''
for l in open(T+'/dev/f2.log'):
    if l.startswith('=== ['): cur=l.strip()
    if l.strip() and l.strip() not in ol: print(cur,l.rstrip()[:420])
E
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rt.py <<'E'
import yaml
s=open('attempts/lu-2023-01.yaml').read(); d=yaml.safe_load(s)
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
for w in range(95,125):
    if yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=w)==s: print('width',w)
E
python3 $TMPDIR/rt.py; ls schema* 2>/dev/null; grep -n "findings" -A25 schemas/attempt*.json | grep -n "verif\|number\|severity\|agrees" ; grep -rn "kind: agent" -A12 attempts/*.yaml | grep -n "Round 2" | head -5
```

```
real labels, mean accuracy before the image appears (-500 to 0 ms): {'FN-FI': 0.5210000276565552, 'UN-UI': 0.5199999809265137, 'SN-SI': 0.5149999856948853, 'FN-FD': 0.5009999871253967, 'UN-UD': 0.5170000195503235, 'SN-SD': 0.5, 'FI-FD': 0.5080000162124634, 'UI-UD': 0.4950000047683716, 'SI-SD': 0.49300000071525574, 'FN-SN': 0.5120000243186951}
real	8m7.084s
=== [16] === [16]
=== [16] decoded in 293 s; accuracies from 0.10 to 0.96
=== [17] === [17]
=== [17] Per participant, mean accuracy at 160 to 260 ms: [0.6000000238418579, 0.6600000262260437, 0.75, 0.5600000023841858, 0.7799999713897705, 0.7200000286102295, 0.6700000166893005, 0.7400000095367432, 0.6499999761581421, 0.6200000047683716, 0.7099999785423279, 0.8199999928474426, 0.6200000047683716, 0.6600000262260437, 0.6800000071525574, 0.5899999737739563, 0.8199999928474426, 0.6399999856948853] ; above their own mean b
=== [19] === [19]
=== [19] Labels shuffled within each face type: mean accuracy, sd over participants, participants below 0.5
=== [19]   FN-FI: 0.479, 0.025, 14 of 18
=== [19]   UN-UI: 0.483, 0.024, 14 of 18
=== [19]   SN-SI: 0.474, 0.019, 17 of 18
=== [19]   FN-FD: 0.479, 0.024, 15 of 18
=== [19]   UN-UD: 0.489, 0.021, 13 of 18
=== [19]   SN-SD: 0.476, 0.024, 14 of 18
=== [19]   FI-FD: 0.473, 0.030, 14 of 18
=== [19]   UI-UD: 0.489, 0.028, 12 of 18
=== [19]   SI-SD: 0.478, 0.037, 14 of 18
=== [19] Differences between face types with labels shuffled (mean, paired t-test, 18 participants):
=== [19]   N-I F - U: -0.004, p = 0.61
=== [19]   N-I F - S: +0.005, p = 0.56
[... 118 more lines not kept]
```

```
width 110
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
2:467-            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
9:474-                "agrees"
13:478:                  "description": "The finding's number in this record's `findings`, from 1.",
17:482-                "agrees": {
18:483-                  "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
21:486-                "severity": {
22:487-                  "description": "The severity the verifier would give, where it differs.",
31:496-                  "description": "The verifier's reason, in its own words.",
67:597:      "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
106:636-                "description": "The earlier finding's number in its record, from 1.",
121:764:      "description": "For an attempt made before protocol pilot-18, whose findings carry no severity: the severity a later review gave each finding about the data, and whether the review checked it against the notebook's outputs. Added to the record afterwards; nothing else in the record changes.",
146:789-              "severity"
150:793:                "description": "The finding's number in this record's `findings`, from 1.",
154:797-              "severity": {
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
L=$TMPDIR/dev/c4.log; sed -n 4,34p $L; grep -n "signed\|mean over" $L | cut -c1-260; sed -n 320,336p $L; sed -n 440,520p schemas/attempt.schema.json; python3 - <<'E'
import re
s=open('claims/lu-2023.yaml').read(); print(s.count('O11'))
E
grep -n "O11" -A4 claims/lu-2023.yaml | head -12
```

```
layer  2: significant [(400, 1100)]; usual cluster test [(400, 1100)]; mean valid similarity -0.008 to 0.031 (peak at 660 ms); at 0 to 1500 ms VGG-Face 0.337, untrained 0.324
  layer  4: significant [(120, 440), (1400, 1500)]; usual cluster test [(120, 440)]; mean valid similarity -0.024 to 0.041 (peak at 300 ms); at 0 to 1500 ms VGG-Face 0.309, untrained 0.303
  layer  6: significant [(100, 460)]; usual cluster test [(100, 460)]; mean valid similarity -0.091 to 0.137 (peak at 280 ms); at 0 to 1500 ms VGG-Face 0.315, untrained 0.302
  layer  8: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.165 to 0.331 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.318, untrained 0.306
  layer 10: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.143 to 0.370 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.323, untrained 0.307
  layer 12: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.152 to 0.388 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.321, untrained 0.307
  layer 14: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.177 to 0.369 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.309, untrained 0.303
  layer 16: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.125 to 0.389 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.328, untrained 0.296

sharpening, adopted reading
  layer  2: significant []; usual cluster test []; mean valid similarity -0.120 to 0.005 (peak at 80 ms); at 0 to 1500 ms VGG-Face 0.236, untrained 0.282
  layer  4: significant []; usual cluster test []; mean valid similarity -0.137 to -0.002 (peak at 0 ms); at 0 to 1500 ms VGG-Face 0.246, untrained 0.303
  layer  6: significant []; usual cluster test []; mean valid similarity -0.231 to 0.047 (peak at 160 ms); at 0 to 1500 ms VGG-Face 0.244, untrained 0.333
  layer  8: significant [(140, 280)]; usual cluster test []; mean valid similarity -0.289 to 0
[... 142 more lines not kept]
```

**Agent**

Now the notebook conclusions and README, after which I'll start the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from edit1 import load,save,rep,setsrc
a=load('fig2')
rep(a,18,"The cell below decodes data with no effect, the recordings with the labels of the two conditions shuffled.",
"The cell below decodes data with no effect, the recordings with the labels of new, immediate and delayed trials shuffled within each face type, for all nine pairs.")
rep(a,20,"""With nothing to decode the mean accuracy is 0.484 and 0.483, not 0.5. This follows the authors' code. It makes the tests against 0.5
conservative, and it explains group means below 0.5. It does not favour either side of a difference between two face types.
""","""With nothing to decode the mean accuracy is 0.473 to 0.489 over the nine pairs, not 0.5. This follows the authors' code. It makes the tests against 0.5
conservative, and it explains group means below 0.5. In this one shuffle it does not clearly favour a face type: for each pair of presentations the three face
types differ by at most 0.017 (p of 0.07 or more in all nine comparisons, without correction).
""")
rep(a,20,"before the image appears (0.515 to 0.521), which never\nreaches significance.","before the image appears (0.515 to 0.521), which never\nreaches significance for these pairs.")
setsrc(a,26,"""
Two comparisons are significant before the image appears, under some readings.

- New against delayed unfamiliar faces are decoded from -500 to -380 ms under the adopted reading and on the authors' epochs, and in
  part of that time under all five seeds. This pair has nothing from 0 ms on, so no claim rests on it.
- Familiar over scrambled faces, immediate against delayed, is significant from -60 to 0 ms on the authors' epochs and without ICA, and from -40 to
  0 ms with the EOG rule and on the authors' epochs without smoothing. These are the readings in which fig2a-immediate-delayed-faces-over-scrambled has an interval from 0 ms on that
  the paper does not report; that interval therefore begins before the image. The adopted reading does not have it.

So the trials before an image leave a trace with this filter. With the default filter nothing is significant before 0 ms, with or without ICA.
""")
rep(a,39,"reading would be reproduced, but two of the five seeds would not.","reading would be reproduced, but one of the five seeds would not.")
rep(a,45,"Data with no effect give about 0.484 here, so","Data with no effect give 0.489 and 0.476 for these two pairs (shuffled labels, above), so")
rep(a,51,"Scrambled faces are decoded from 480 to 900 ms: the\noffset is the reported one and the onset is 80 ms early, outside the tolerance of 56 ms. Over the five seeds that onset is 480 to 520 ms,",
"Scrambled faces are decoded from 500 to 900 ms: the\noffset is the reported one and the onset is 60 ms early, just outside the tolerance of 56 ms. Over the five seeds that onset is 500 or 520 ms,")
rep(a,51,"usual test finds the same 480 to 900 ms.","usual test finds the same 500 to 900 ms.")
rep(a,54,"""Four of the five seeds
give this outcome; the fifth adds an interval for familiar faces from 1060 to 1120 ms and is partially reproduced. The usual cluster test and no smoothing agree. On the
authors' epochs the windows match as well, but familiar faces also differ just after 0 ms, which rule W counts. It rests on the filter: with the default
one both differences last to 1160 ms or later.""","""Three of the five seeds
give this outcome; the other two add an interval for familiar faces that ends at 1120 ms and are partially reproduced. The usual cluster test and no smoothing agree. On the
authors' epochs the windows match as well, but familiar faces also differ from -60 to 40 and from 60 to 120 ms. That difference begins before the image appears, so it is not a
response to it, but rule W counts its part after 0 ms and the outcome is partially reproduced. The same holds with the EOG rule (-40 to 60 ms) and without ICA (-60 to 120 ms). The outcome rests on the filter: with the default
one the differences last to 1160 and 1200 ms (980 and 1200 ms with the usual cluster test).""")
rep(a,60,"(2607,\n2180 and 938 of 5625","(2606,\n2182 and 932 of 5625")
rep(a,63,"207 of 5625 (3.7%)","209 of 5625 (3.7%)")
rep(a,66,"2607 cells against 2180 and 938, 207 against none, and 902 against 675 and 327.","2606 cells against 2182 and 932, 209 against none, and 901 against 672 and 317.")
rep(a,70,"scrambled 480 to 900 ms |","scrambled 500 to 900 ms |")
rep(a,70,"in 13.0% of draws here, against 6.0% for","in 13.3% of draws here, against 6.3% for")
rep(a,70,"so that chance is about 0.484 and not 0.5.","so that chance is 0.473 to 0.489 and not 0.5.")
save('fig2',a)
b=load('fig4')
rep(b,35,"every reading","every reading") if False else None
rep(b,44,"with about 1570 of 5625 cells significant\n(28%) and a peak of 0.387,","with about 1580 of 5625 cells significant\n(28%) and a peak of 0.388,")
setsrc(b,47,"""
**Result: reproduced, resting on an assumption.** Sharpening has fewer significant cells than Fatigue (about 270 against 1580) and a
lower peak (0.098 against 0.388), as the criterion asks. Its cells form one connected cluster, with training times from 80 to 620 ms and test times from 100 to
1000 ms, and not several small ones as in the paper's figure. The usual cluster test does not find it. All five seeds give this outcome.

Whether Sharpening is also weak, as the paper says, depends on two assumptions.

- **The untrained network.** Without dropout Sharpening has about 1080 cells against 1480 and a peak of 0.33 against 0.39. With PyTorch's plain initialisation it has
  about 1580 against 2330 and 0.49 against 0.50. It is then still below Fatigue, so the criterion is met, but it is not weak.
- **The ranking of layer 16.** By signed value Sharpening has more significant cells than Fatigue (about 2120 against 1230) and a lower peak, which is partially reproduced. The
  ranking by absolute value is adopted because only it gives Sharpening RDMs without blocks for immediate repeats, as in Figures S3B and
  S3D. The claims file finds the other evidence for it weak and says that signed ranking follows Equation 1. fig4a-sharpening-almost-none is judged with the signed ranking, because its criterion fixes that; the two claims
  are therefore not judged on the same layer 16.
""")
rep(b,52,"about 270 cells against 1570 |","about 270 cells against 1580; not weak without dropout or with plain initialisation |")
rep(b,52,"these mismatches cannot be put down to the paper.","these mismatches cannot be put down to the paper. All ten outcomes here rest on that network, the matches as well as the mismatches.")
save('fig4',b)
p='entries/lu-2023/README.md'; s=open(p).read()
def r(o,n):
    global s; assert s.count(o)==1,o; s=s.replace(o,n)
r("""The main ones are how the EEG
was filtered and how ICA was used to clean it, and everything about the networks that was in scripts the authors did not deposit. The notebooks show
the result under each other reading.""","""The main ones are how the EEG
was filtered and how ICA was used to clean it, and everything about the networks that was in scripts the authors did not deposit. The notebooks show
the result under each other reading that can be computed.

The filter was changed after the first verification round, from EEGLAB's default to one that keeps nothing outside 0.1 to 30 Hz. It
decides three outcomes, which are partially reproduced with the default filter and reproduced with this one: new against immediate repeats
of familiar and unfamiliar faces, immediate against delayed for faces over scrambled faces, and the largest differences across times for familiar faces.
It was chosen because the authors' own epochs match it and not the default, but by then two of the three were already known to be reproduced on those epochs.
""")
r("order of the images; no participant is deposited twice;","order of the images; no participant is deposited twice;")
r("""It needs
  about 8 GB of memory.""","""It prints
  the memory it used.""")
r("""OSF limits
how often it is asked, and refused a run that asked too often, so `facerep_eeg.py` reads each participant in one request.""","""OSF limits
how often it is asked. It refused a run made while preparing the entry (not shown in the notebooks), so `facerep_eeg.py` reads each participant in as few requests as it can.""")
open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py && grep -rnE "—|\brather\b" entries/lu-2023/*.ipynb entries/lu-2023/README.md; grep -n "0\.387\|1570\|0\.484\|13\.0%\|2607\|207 \|O1b and O2b\|12 that" entries/lu-2023/*.ipynb; python tools/entry.py check entries/lu-2023; date -u
```

```
0 error(s)
Fri Jan  1 05:31:56 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from edit1 import load,save,rep
b=load('fig4')
rep(b,52,"All ten outcomes here rest on that network, the matches as well as the mismatches.","The nine outcomes after the first all rest on these networks, the matches as well as the mismatches.")
rep(b,52,"The authors' own epochs give the same outcomes for\n  every claim of Figure 4.","The authors' own epochs, and EEGLAB's default filter with the adopted\n  ICA, give the same outcomes for every claim of Figure 4.")
save('fig4',b)
p='entries/lu-2023/facerep_eeg.py'; s=open(p).read()
o="low edge), which passes half the amplitude at 0.05 Hz; the authors' epochs do not match it below 1 Hz."
assert s.count(o)==1
s=s.replace(o,o[:-1]+". The claims file calls\n  the default a standard choice, so the adopted filter departs from it; the change was made after verification round 1.")
open(p,'w').write(s)
E
python3 $TMPDIR/edit3.py && sed -n 8,20p entries/lu-2023/facerep_eeg.py && date -u && (time python tools/entry.py all entries/lu-2023) > $TMPDIR/all.log 2>&1; tail -15 $TMPDIR/all.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,copy
P='attempts/lu-2023-01.yaml'
d=yaml.safe_load(open(P))
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
O={o['claim']:o for o in d['outcomes']}
def rn(c,old,new):
    s=O[c]['notes']; assert s.count(old)==1,(c,old,s); O[c]['notes']=s.replace(old,new)
# deviations
n2=n4=0
for o in d['outcomes']:
    dv=o.get('deviations',[])
    for i,t in enumerate(dv):
        old="The choice was made on the signals, before the claims were decoded with it. The default filter is shown as another reading."
        if old in t:
            dv[i]=t.replace(old,"The choice was made on the signals, before the claims were decoded with it, but not blind to the outcomes. Round 1 had already shown that the authors' epochs give reproduced for two of the three claims whose outcome then changed (fig2a-new-immediate-faces and fig2b-familiar-more-substantial). The claims file says that EEGLAB's default filter, a standard choice, is followed, so this departs from it. The default filter is shown as another reading."); n2+=1
        old="The authors' own epochs, the default filter without ICA, and unsmoothed accuracies are shown as other readings. The default filter with ICA was not run for Figure 4 after round 1."
        if old in t:
            dv[i]=t.replace(old,"The filter departs from EEGLAB's default, which the claims file calls a standard choice, for the reasons given with the Figure 2 claims. The authors' own epochs, the default filter with and without ICA, and unsmoothed accuracies are shown as other readings."); n4+=1
print(n2,n4)
rn('fig2a-new-immediate-faces','is 0.628 for familiar','is 0.629 for familiar')
rn('fig2a-new-immediate-familiar-over-unfamiliar','(d = 0.74)','(d = 0.73)')
rn('fig2a-new-immediate-faces-over-scrambled','the unfamiliar onset 220 or 240 ms and its offset 1140 to 1180 ms','the unfamiliar onset 200 to 240 ms and its offset 1160 or 1180 ms')
rn('fig2a-new-delayed-none-unfamiliar-scrambled','Data with no effect give about 0.484 with this decoding,','Data with no effect (shuffled labels) give 0.489 and 0.476 for these two pairs,')
c='fig2a-immediate-delayed-above-chance'
O[c]['measured'][4]=500
rn(c,'Scrambled faces are decoded from 480 to 900 ms, with the reported offset and an onset 80 ms early (tolerance 56 ms). Over the five seeds that onset is 480 to 520 ms,','Scrambled faces are decoded from 500 to 900 ms, with the reported offset and an onset 60 ms early (tolerance 56 ms). Over the five seeds that onset is 500 or 520 ms,')
rn(c,'With the default filter scrambled faces are decoded from 520 to 600 ms only.','With the default filter scrambled faces are decoded from 520 to 600 ms only, and not at all with the usual cluster test as well. The run reviewed in round 2, on another machine, had this onset at 480 ms.')
c='fig2a-immediate-delayed-faces-over-scrambled'
rn(c,'Four of five seeds give this outcome. The fifth adds an interval for familiar faces from 1060 to 1120 ms and is partially reproduced.','Three of five seeds give this outcome (four in the run reviewed in round 2, on another machine). The other two add an interval for familiar faces that ends at 1120 ms and are partially reproduced.')
rn(c,'but familiar faces also differ just after 0 ms, which rule W counts, and the outcome is partially reproduced.','but familiar faces also differ around 0 ms (-60 to 40 and 60 to 120 ms on the authors\' epochs). That difference begins before the image, so it is not a response to it, but rule W counts its part after 0 ms and the outcome is partially reproduced.')
rn(c,'where the differences last to 1160 and 1200 ms.','where the differences last to 1160 and 1200 ms (980 and 1200 ms with the usual cluster test).')
rn('fig2b-new-immediate-most-pronounced','are 2607, 207, 902 for familiar, 2180, 0, 675 for unfamiliar and 938, 0, 327 for scrambled faces.','are 2606, 209, 901 for familiar, 2182, 0, 672 for unfamiliar and 932, 0, 317 for scrambled faces.')
rn('fig2b-new-delayed-minimal','207 of 5625 (3.7%)','209 of 5625 (3.7%)')
rn('fig2b-new-delayed-minimal','is 145 to 236','is 146 to 237')
rn('fig2b-familiar-more-substantial','2607 against 2180 and 938, 207 against 0 and 0, and 902 against 675 and 327.','2606 against 2182 and 932, 209 against 0 and 0, and 901 against 672 and 317.')
c='fig4b-sharpening-layer16-weak'
rn(c,'Its clusters are small, and the usual cluster test finds none.','Its cells form one connected cluster (training times 80 to 620 ms, test times 100 to 1000 ms), not several small ones as in the paper\'s figure, and the usual cluster test does not find it.')
rn(c,'Every other reading that is defined gives this outcome.','Every other reading that is defined gives this outcome. The criterion asks only that Sharpening be below Fatigue. Whether it is weak depends on the untrained network as well. Without dropout it has about 1080 cells against 1480 and a peak of 0.33 against 0.39, and with plain initialisation about 1580 against 2330 and 0.49 against 0.50, so it is then not weak.')
# findings
F=d['findings']
def rf(i,old,new):
    s=F[i-1]['statement']; assert s.count(old)==1,(i,old); F[i-1]['statement']=s.replace(old,new)
rf(3,'so the warning no longer applies.','so the warning does not apply. It was added in this snapshot, which also corrected electrodes.tsv.')
F[3]['statement']=("In snapshots 1.0.2 to 1.0.5 electrodes.tsv gives channel positions for sub-008 and sub-014 that are rotated by 90 degrees against those of the other 16 participants (EEG001 at x -4.57, y -7.47 cm in sub-008, and at x -6.62, y 4.17 cm in sub-002), up to 12 and 13 cm from the positions in the .set files. Snapshot 1.0.2 turned the positions of the other participants and not of these two. No README or change log before 1.1.0 names them, but the .set files, which have the orientation of the other participants, disagree with electrodes.tsv. 1.1.0 corrected electrodes.tsv, and its README names the .set positions as the wrong ones. The analyses here do not use positions, except that ICLabel does, from electrodes.tsv of 1.1.0.")
rf(8,'13.0% of 300 draws, against 6.0%','13.3% of 300 draws, against 6.3%')
rf(14,'The choice decides three outcomes of Figure 2.','The choice decides three outcomes of Figure 2, and was made after round 1 had shown that two of the three are reproduced on the deposited epochs.')
rf(15,'With shuffled labels it gives a mean accuracy of 0.484 and 0.483 and not 0.5, here for two pairs of conditions.','With labels shuffled within each face type it gives a mean accuracy of 0.473 to 0.489 and not 0.5, over the nine pairs of Figure 2.')
# round 1 reason, omission
for r in d['verifications'][0]['results']:
    if r['claim']=='fig4b-sharpening-layer16-weak':
        o='though the claims file says signed ranking follows Equation 1.'; assert o in r['reason']
        r['reason']=r['reason'].replace(o,'though the claims file says signed ranking follows Equation 1 and that support for absolute ranking is weak.')
out={o['claim']:o['outcome'] for o in d['outcomes']}
none='No change.'
filt='No change of outcome. The notebook, the record and the README now say that the filter was changed after round 1, when the authors\' epochs were already known to give reproduced for two of the three claims that changed, and that it departs from the filter the claims file names.'
net4='No change of outcome. The summary states that the outcomes rest on networks not shown to be the paper\'s. The default filter with ICA was added as a reading and agrees.'
R={
'fig2a-new-immediate-faces':('Agree (cell 29). The onsets, 220 and 180 ms, sit exactly on the 200 ± 20 limit. The filter choice was not blind to outcomes. Round 1 had already shown that the authors\' epochs, which this filter matches, give reproduced. The signal evidence justifies the choice, but the notebook and record should state this.',filt),
'fig2a-new-immediate-scrambled':('Agree (32).',none),
'fig2a-new-immediate-familiar-over-unfamiliar':('Agree (35).','No change of outcome. The summary now names the reported interval that is missing here, 1120 to 1220 ms.'),
'fig2a-new-immediate-faces-over-scrambled':('Agree (38). The summary says that what differs is the edges of some intervals; an unreported interval appears (U>S, 1040–1180 ms).','No change of outcome. The summary now names that interval.'),
'fig2a-new-delayed-familiar':('Agree (41). No longer sensitive to the seed. The summary says that what differs is the edges of some intervals; a reported interval is missing (FN-FD, 1100–1160 ms).','No change of outcome. The summary now names that interval.'),
'fig2a-new-delayed-none-unfamiliar-scrambled':('Agree (44).','No change of outcome. The reference for no effect now comes from shuffled labels of these two pairs (0.489 and 0.476).'),
'fig2a-new-delayed-familiar-over-scrambled':('Agree (47).',none),
'fig2a-immediate-delayed-above-chance':('Agree (50). Cell 51 says that the usual cluster test finds none for scrambled faces. This is true only for the default filter with the usual test. With the adopted filter the usual test finds 480–900 ms.','No change of outcome. The sentence was corrected. In the new run the onset for scrambled faces is 500 ms (480 before), still outside the tolerance.'),
'fig2a-immediate-delayed-faces-over-scrambled':('Agree, but fragile (53). Seed 5, the authors\' epochs, the EOG rule and no ICA all give partial. On the authors\' epochs the interval just after 0 ms starts before the image, and this is not said. With the usual test, F>S ends at 980 ms.','No change of outcome. The conclusion and the notes now say that the interval begins before the image, and for which readings, and give the offsets under the usual test. What is significant before 0 ms is now printed for every reading. In the new run two of the five seeds give partially reproduced.'),
'fig2b-new-immediate-most-pronounced':('Agree (59).',none),
'fig2b-new-delayed-minimal':('Agree (62).',none),
'fig2b-familiar-more-substantial':('Agree, by cell count only (65). By mean accuracy it holds for 1 of 3 pairs. The filter choice was not blind to outcomes. Round 1 had already shown that the authors\' epochs, which this filter matches, give reproduced. The signal evidence justifies the choice, but the notebook and record should state this.',filt+' The conclusion already said that by mean accuracy familiar faces lead in one pair only.'),
'suppression-diminishes-with-delay':('Agree (68).',none),
'layer2-pca-307':('Agree (fig4 cell 5). Standardised nodes give 286 and are carried through. No other port was tried, and the Summary states the limit.','No change. Another port was not tried in this round either.'),
'fig4a-fatigue-layer16':('Agree (22). The network is still not shown to be the paper\'s. All nine other Figure 4 outcomes rest on it. This is stated.',net4),
'fig4a-fatigue-layer14':('Agree (25). The network is still not shown to be the paper\'s. This is stated.',net4),
'fig4a-fatigue-early-layers':('Agree under the fixed-seed rule (28). Three of five seeds give not reproduced.',net4),
'fig4a-fatigue-layers-10-12':('Agree (31). One window of four is overlapped.',net4),
'fig4a-fatigue-none-layers-6-8':('Agree (34).',net4),
'fig4a-sharpening-almost-none':('Agree (37). It fails on layer 16 under either cluster test and either ranking. The node count (O6) is doubtful for Sharpening. Figure S3D fits "all nodes" better. This is stated, and it changes no outcome.','No change of outcome. The text now says that the untrained network\'s blocks reach from layer 6 to layer 14, and not only to layer 12.'),
'fig4b-fatigue-layer16-extensive':('Agree (43).',net4),
'fig4b-sharpening-layer16-weak':('Agree under the adopted reading (46). "Weak" Sharpening at layer 16 depends on the untrained network as well as the ranking. Without dropout it has 1071 cells against 1474, and a peak of 0.33 against 0.39. With plain initialisation it has 1597 against 2320, and 0.485 against 0.5. The criterion still passes, but Sharpening is then not weak. The conclusion and notes mention only the ranking. No cluster sizes are printed, and the figure appears to show one connected L-shaped cluster, out to about 1000 ms.','No change of outcome. The conclusion, the summary and the notes now say that Sharpening is not weak without dropout or with plain initialisation. The size and extent of each cluster are printed. It is one connected cluster, as the verifier saw, and the text that called the clusters small was corrected.'),
'fatigue-over-sharpening':('Agree, on the counts only (49).',net4),
}
assert set(R)==set(out)
d['verifications'].append(dict(date='2027-01-01',kind='agent',by=d['verifications'][0]['by'],
 reviewed=("Round 2: the full executed notebooks with their conclusions, the helper modules, the README, the attempt record and the claims file (transcripts/lu-2023/verifier-2-report.md). It agreed with all 23 outcomes, 9 reproduced, 11 partially reproduced and 3 not reproduced, and found each assumption stated and reasonable. Cell numbers are those of the notebooks it was given. It found no new misreading of the paper in the claims file. "
 "No finding is rated critical, and it would raise none to critical, so no finding is reviewed below. Of finding 4 it said that major is defensible and that 1.0.2 to 1.0.4 were not shown. The notebook now checks all seven snapshots. They show the problem in 1.0.2 to 1.0.5. They also show that the README's warning, which the verifier took as the files disclosing the conflict, is in 1.1.0 only. The rating stays major because the .set files still show the conflict, but the verifier has not seen this. "
 "Its points that are not on one claim were answered as follows. Finding 1 now rests on a check of every snapshot. ICLabel's positions are said to come from electrodes.tsv (finding 4). The default filter with ICA was run for Figure 4 and the reading O7c is named as the one that cannot be run. The label O1b and O2b was wrong and is now no ICA, default filter. Labels were shuffled for all nine pairs, and the sentence on differences between face types rests on that. The memory used is printed, and the README says that the refusal by OSF is not shown. A sentence missing from the round 1 reason for fig4b-sharpening-layer16-weak was restored. "
 "The entry was run again on another machine, where the ICA gives slightly different values. Some counts and edges moved by a few cells or one bin, and no outcome changed."),
 results=[dict(claim=c,agrees=True,outcome=out[c],reason=R[c][0],response=R[c][1]) for c in out]))
yaml.dump(d,open(P,'w'),Dumper=D,sort_keys=False,allow_unicode=True,width=110)
E
ls $TMPDIR/rec.py; grep -n "provenance" -A14 attempts/lu-2023-01.yaml | head -3
```

```
- the filter keeps what lies between 0.1 and 30 Hz and nothing else, run by run. ASSUMPTION (O2): the Methods give no
  design, only "to retain data within the 0.1 to 30 Hz range", and the authors' own epochs match this filter at every
  frequency. Variant: EEGLAB's default (pop_eegfiltnew, Hamming windowed sinc, transition 0.1 Hz here because of the
  low edge), which passes half the amplitude at 0.05 Hz; the authors' epochs do not match it below 1 Hz. The claims file calls
  the default a standard choice, so the adopted filter departs from it; the change was made after verification round 1.
- ICA is extended Infomax, EEGLAB's default algorithm, solved with Picard, which maximises the same likelihood;
  components with an ICLabel "eye" probability of 0.9 or more (EEGLAB's default flag for eye components) are
  removed. ASSUMPTION (O1): the paper gives neither the algorithm nor the rule. Variants: components picked by
  their correlation with the EOG channels, by either rule, no removal at all, and the authors' own epochs (OSF unhzm).
- channels 61 to 64 (EOG, ECG) dropped, leaving 70: the authors' eeg/decoding.py (M1).
- decoding: Methods, "Time-by-time EEG decoding" (M2, M3); order of balancing and averaging, the split drawn
  anew for each bin, no scaling: eeg/decoding.py and NeuroRA 1.1.6.4 ct_decoding_holdout.
- cluster test: Methods, "Quantification and statistical analysis", and NeuroRA 1.1.6.4 stuff.py (M4). The Methods do
Fri Jan  1 05:32:08 UTC 2027
Installed kernelspec registry-lu-2023 in executed/lu-2023/.venv/share/jupyter/kernels/registry-lu-2023
0 error(s)
pass  reproduce_lu_2023_fig2.ipynb  (1225 s)
pass  reproduce_lu_2023_fig4.ipynb  (3052 s)

real	71m37.191s
[... 3 more lines not kept]
```

```
/tmp/claude-1001/rec.py
12:provenance:
13-  kind: agent
14-  accountable:
```

**Agent**

Both notebooks passed, in 20 and 51 minutes. The `facerep_eeg.py` change is my own docstring edit. Next I'm comparing the new outputs with the text.

**Agent calls Bash**

```bash
for f in fig2 fig4; do python3 $TMPDIR/dump.py executed/lu-2023/reproduce_lu_2023_$f.ipynb > $TMPDIR/$f.new.txt; done
python3 - <<'E'
import os
T=os.environ['TMPDIR']
def sec(p):
    r={};c=None
    for l in open(p):
        if l.startswith('=== ['): c=l.strip()
        elif c and l.strip() and 'onnxruntime' not in l: r.setdefault(c,[]).append(l.rstrip())
    return r
# fig2 : new vs predicted cached run
new=sec(T+'/fig2.new.txt'); pred=set(l.strip() for l in open(T+'/dev/f2.log')); 
old=set(l.strip() for l in open(T+'/fig2.txt'))
for c,v in new.items():
    if ' code' in c:
        n=int(c.split('[')[1].split(']')[0])
        src=set()
        for l in v:
            if l.strip() not in old and l.strip() not in pred: print('F2',n,l[:330])
E
echo; awk '/=== \[/{c=$0} c ~ /\[(8|10|12|13)\] code/' $TMPDIR/fig2.new.txt | grep -v onnx | sed -n 1,90p
```

```
F2 1 from scipy import stats
F2 1 18 participants streamed from ds002718 1.1.0 and preprocessed in 653 s
F2 8 for tag in ("1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.0.4", "1.0.5", "1.1.0"):
F2 8     names = old[tag] = fe.snapshot(tag)
F2 8 1.0.1 participants files: ['participants.json', 'participants.tsv']
F2 8 1.0.2 participants files: ['participants.json', 'participants.tsv']
F2 10 place = lambda o, s: fe.read_tsv(o, fe.eeg_name(s, "electrodes.tsv"))[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce").values
F2 10 print("\nEach snapshot: participants whose electrodes.tsv is over 1 cm from that of 1.1.0, EEG001 (x, y) in three participants, and whether README or CHANGES name subjects 8 and 14")
F2 10 for tag in sorted(old):
F2 10     at = {s: place(old[tag], s) for s in fe.SUBJECTS}
F2 10     far = [s for s, r in zip(fe.SUBJECTS, subjects) if np.nanmax(np.abs(at[s] - r["elec"])) > 1]
F2 10     text = "".join(fe.fetch(old[tag][n]["urls"][0]).decode() for n in ("README", "CHANGES"))
F2 10     print(tag, "all 18" if len(far) == 18 else far or "none", {s: at[s][0, :2].tolist() for s in ("sub-002", "sub-008", "sub-014")}, "; named:", "subjects 8 and 14" in text)
F2 10 Each snapshot: participants whose electrodes.tsv is over 1 cm from that of 1.1.0, EEG001 (x, y) in three participants, and whether README or CHANGES name subjects 8 and 14
F2 10 1.0.0 all 18 {'sub-002': [-4.17, -6.62], 'sub-008': [-4.57, -7.47], 'sub-014': [-4.62, -7.1]} ; named: False
F2 10 1.0.1 all 18 {'sub-002': [-4.17, -6.62], 'sub-008': [-4.57, -7.47], 'sub-014': [-4.62, -7.1]} ; named: False
F2 10 1.0.2 ['sub-008', 'sub-014'] {'sub-002': [-6.62, 4.17], 'sub-008': [-4.57, -7.47], 'sub-014': [-4.62, -7.1]} ; named: False
F2 10 1.0.3 ['sub-008', 'sub-014'] {'sub-002': [-6.62, 4.17], 'sub-008': [-4.57, -7.47], 'sub-014': [-4.62, -7.1]} ; named: False
F2 10 1.0.4 ['sub-008', 'sub-014'] {'sub-002': [-6.62, 4.17], 'sub-008': [-4.57, -7.47], 'sub-014': [-4.62, -7.1]} ; named: False
F2 10 1.0.5 ['sub-008', 's
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR']
old=set(l.strip() for l in open(T+'/fig4.txt'));c=''
for l in open(T+'/fig4.new.txt'):
    if l.startswith('=== ['): c=l.split(']')[0][5:]; code=' code' in l; out=False
    if l.startswith('--- out'): out=True
    if c and code and out and l.strip() and l.strip() not in old and 'onnx' not in l: print(c,l.rstrip()[:420])
E
```

```
1 EEG loaded and preprocessed in 807 s
8 decoded in 633 s; group-mean accuracy at 160 to 260 ms: pairs within a face type 0.513, across 0.550; at 600 to 800 ms: 0.595 and 0.617
10 VGG-Face 377 s
10 all networks 1401 s
18 425 tests in 12 s
18   layer  6: significant [(100, 460)]; usual cluster test [(100, 460)]; mean valid similarity -0.091 to 0.137 (peak at 280 ms); at 0 to 1500 ms VGG-Face 0.315, untrained 0.302
18   layer  8: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.165 to 0.331 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.318, untrained 0.306
18   layer 10: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.143 to 0.370 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.323, untrained 0.307
18   layer 12: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.152 to 0.388 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.321, untrained 0.307
18   layer 14: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.177 to 0.369 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.309, untrained 0.303
18   layer 16: significant [(120, 460)]; usual cluster test [(120, 460)]; mean valid similarity -0.125 to 0.389 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.328, untrained 0.296
18   layer  2: significant []; usual cluster test []; mean valid similarity -0.120 to 0.005 (peak at 80 ms); at 0 to 1500 ms VGG-Face 0.236, untrained 0.282
18   layer  4: significant []; usual cluster test []; mean valid similarity -0.137 to -0.002 (peak at 0 ms); at 0 to 1500 ms VGG-Face 0.246, untrained 0.303
18   layer  6: significant []; usual cluster test []; mean valid similarity -0.231 to 0.047 (peak at 160 ms); at 0 to 1500 ms VGG-Face 0.244, untrained 0.333
18   layer  8: significant [(140, 280)]; usual cluster test []; mean valid similarity -0.289 to 0.173 (peak at 180 ms); at 0 to 1500 ms VGG-Face 0.231, untrained 0.329
18   layer 10: significant [(140, 280)]; usual cluste
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from edit1 import load,save,rep
b=load('fig4')
rep(b,38,"-0.269","-0.268")
rep(b,50,"8 layers and 120 bins against 7 and 97","8 layers and 120 bins against 7 and 98")
rep(b,47,"The usual cluster test does not find it. All five seeds give this outcome.","The usual cluster test does not find it. All five seeds give this outcome,\nwith about 110 to 530 cells for Sharpening in one to seven clusters.")
save('fig4',b)
p='entries/lu-2023/README.md'; s=open(p).read()
o="It prints\n  the memory it used."; assert s.count(o)==1
open(p,'w').write(s.replace(o,"It needs\n  about 10 GB of memory, which it prints."))
p=os.environ['TMPDIR']+'/rec.py'; s=open(p).read()
m="# findings\n"; assert s.count(m)==1
s=s.replace(m,'''rn('fig4a-fatigue-none-layers-6-8','0.137 (300 ms)','0.137 (280 ms)')
rn('fig4a-sharpening-almost-none','its mean is -0.269','its mean is -0.268')
c='fig4b-fatigue-layer16-extensive'
rn(c,'About 1570 of 5625 cells are significant (28%), with a peak group mean of 0.387.','About 1580 of 5625 cells are significant (28%), with a peak group mean of 0.388.')
rn(c,'1467 to 1701 cells','1475 to 1711 cells'); rn(c,'with 2320 cells','with 2330 cells')
c='fig4b-sharpening-layer16-weak'
rn(c,'about 270 significant cells against 1570 for Fatigue and a peak of 0.099 against 0.387.','about 270 significant cells against 1580 for Fatigue and a peak of 0.098 against 0.388.')
rn(c,'it has 108 to 530 cells against 1467 to 1701, and peaks of 0.078 to 0.255 against 0.359 to 0.387.','it has 111 to 532 cells, in one to seven clusters, against 1475 to 1711, and peaks of 0.078 to 0.254 against 0.360 to 0.388.')
rn(c,'(2114 against 1226)','(2123 against 1233)')
rn('fatigue-over-sharpening','7 layers and 97 bins','7 layers and 98 bins')
'''+m)
open(p,'w').write(s)
E
python3 $TMPDIR/edit4.py && python3 $TMPDIR/rec.py && grep -nE "—|\brather\b" attempts/lu-2023-01.yaml; python tools/entry.py check entries/lu-2023 && date -u && (time python tools/entry.py all entries/lu-2023) > $TMPDIR/all.log 2>&1; tail -7 $TMPDIR/all.log; date -u
```

**Agent calls Bash**

```bash
cd 
for f in fig2 fig4; do python3 $TMPDIR/dump.py executed/lu-2023/reproduce_lu_2023_$f.ipynb | grep -v onnx > $TMPDIR/$f.fin.txt; diff <(grep -v onnx $TMPDIR/$f.new.txt | grep -v '^--- out\|^$') <(grep -v '^--- out\|^$' $TMPDIR/$f.fin.txt); done
python tools/entry.py check entries/lu-2023; cat executed/lu-2023/result.json; git status --short | grep -v '^??'; git diff attempts | grep '^[-+]' | grep -v "deviation" | cut -c1-260 | grep -n "outcome:\|notes\|seed_sens\|severity" | head -60
python3 - <<'E'
import yaml,subprocess
new=yaml.safe_load(open('attempts/lu-2023-01.yaml')); old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/lu-2023-01.yaml']))
print([a['claim'] for a,b in zip(new['outcomes'],old['outcomes']) if a['outcome']!=b['outcome'] or a.get('seed_sensitive')!=b.get('seed_sensitive')],len(new['findings']),len(new['verifications']),len(new['verifications'][1]['results']))
for o in new['outcomes']: print('*',o['claim'],o.get('measured'),'\n  ',o['notes'])
print(new['findings'][3])
E
```

```
13 9
0 error(s)
Fri Jan  1 06:44:38 UTC 2027
0 error(s)
pass  reproduce_lu_2023_fig2.ipynb  (1214 s)
pass  reproduce_lu_2023_fig4.ipynb  (2932 s)

real	69m24.823s
user	223m54.567s
sys	14m18.700s
Fri Jan  1 07:54:03 UTC 2027
```

```
58c58
< 18 participants streamed from ds002718 1.1.0 and preprocessed in 653 s
---
> 18 participants streamed from ds002718 1.1.0 and preprocessed in 637 s
419c419
< decoded in 291 s; accuracies from 0.10 to 0.96
---
> decoded in 289 s; accuracies from 0.10 to 0.96
68c68
< EEG loaded and preprocessed in 807 s
---
> EEG loaded and preprocessed in 684 s
178c178
< decoded in 633 s; group-mean accuracy at 160 to 260 ms: pairs within a face type 0.513, across 0.550; at 600 to 800 ms: 0.595 and 0.617
---
> decoded in 636 s; group-mean accuracy at 160 to 260 ms: pairs within a face type 0.513, across 0.550; at 600 to 800 ms: 0.595 and 0.617
213,214c213,214
< VGG-Face 377 s
< all networks 1401 s
---
[... 119 more lines not kept]
```

**Agent**

The round-2 revision is finished: no outcome changed and none is proposed for change. The verifier agreed with all 23 outcomes: 9 reproduced, 11 partially reproduced, 3 not reproduced. Both notebooks passed the full run (20 and 49 minutes), the entry check gives 0 errors, and the notebook conclusions and record match the new numbers. Nothing is committed.

**Added**
- **Default filter with ICA for Figure 4:** this reading had not been run before, and it gives the same outcome on all nine claims that use the EEG.
- **All seven dataset snapshots checked:** this covers the participants table and the channel positions.
- **Shuffled labels for all nine pairs:** chance accuracy is 0.473 to 0.489, and no face type is clearly favoured.
- **More printed output:** significance before the image for every reading, the size and extent of the Sharpening clusters, and peak memory (about 10 GB).

**Corrected**
- **Filter choice:** the notebook, record and README now say it was not blind to the outcomes. Round 1 had already shown two of the three claims that changed as reproduced on the authors' epochs. The notebooks and record also say it departs from the filter the claims file names.
- **"Weak" Sharpening at layer 16:** the text now says this fails without dropout or with plain initialisation. The cells form one connected cluster, not several small ones.
- **Immediate against delayed, familiar over scrambled:** the extra interval near 0 ms begins before the image appears, and the text now says so.
- **Wording:** every other sentence the verifier listed was fixed, along with a statement missing from its round-1 reasons.

**Worth knowing**
- **Finding 4 (rotated channel positions) was partly wrong:** the README warning is only in 1.1.0, while the faulty positions are in 1.0.2 to 1.0.5. The verifier accepted `major` partly because the files disclose the conflict. I kept `major` because the `.set` files still contradict the positions, but the verifier has not seen this.
- **Results shift slightly between machines:** the ICA differs a little. Scrambled immediate against delayed now starts at 500 ms, not 480, against a limit of 504. Faces over scrambled now holds in three of five seeds, not four.

**Not done**
- **Another VGG-Face version:** I did not try one, so the network is still not shown to be the paper's.
- **PCA fitted per presentation condition:** this cannot be computed, and the text says so.
- **Critical findings and reader questions:** there were none to record.

## End of run

44 turns, 186 minutes, $7.82 at API prices, result: success.
