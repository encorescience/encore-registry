# taylor-2025 · verifier-1 · run 52618392503

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f | grep -v '^./.claude' | xargs ls -la | head -80; cat claims* 2>/dev/null; cat docs/protocol.md | head -150
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.github
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 29 21:32 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 29 22:41 ./.yarnrc
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat taylor-2025.yaml
```

```
<persisted-output>
Output too large (54.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/71f5b7e9-e470-4b2f-a817-750edcfa8106/tool-results/boi3ufg9s.txt

Preview (first 2KB):
# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
# article was not supplied, so its figures were read from the figure files in the authors' repository
# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
# main text alone reports the quotes from it as not found; they are found when the extracted text of
# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
#
# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat letters_eeg.py
```

```
"""Streaming and preprocessing of OPENNEURO:ds005594 (snapshot 1.0.3), after Taylor et al. (2025).

Everything is read into memory from the snapshot's pinned addresses; nothing is written to disk.
Where the parameters come from: "P", "O1", "V3" and "V6" are the definitions in the opening comment of
claims/taylor-2025.yaml, which cite the paper's Methods (Preprocessing) and its code.

Standard choices for details that neither the paper nor the claims file gives:
- electrode positions are MNE's `standard_1005` template (the dataset has no electrodes file);
- filters are run forwards and backwards with scipy's `sosfiltfilt`, channel by channel, in place of MNE's
  wrapper of the same Butterworth design;
- the extended infomax is `mne.preprocessing.infomax` compiled with numba (same updates, learning rate
  schedule and stopping rule). Its random numbers come from the same seed (97) but are drawn in a
  different order, and the data are held in 32-bit floats.
"""
import concurrent.futures as cf
import io
import math
import re
import time
import warnings
[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
cat letter_models.py rsa_stats.py controls.py
```

```
"""Letter images and model RDMs: Jaccard, Wasserstein and Gromov-Wasserstein distance (Taylor et al. 2025).

"M" and "G" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Model RDMs and
Analyses of Geometric Invariance; Supplement A; the paper's 00_get_orth_model_rdms.py as the claims file reports it).

THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request from this machine (HTTP 403), and is not free. The main stand-in is Arimo, an open font drawn to
Arial's metrics, with its strokes thinned by 0.0134 em on every side. That amount makes the mean ink per letter equal to that in
the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure while preparing). It
was fixed before any neural data were compared with a model. The other fonts are shown as variants.

Assumption on the optimiser (G): for a given transport plan the best rotation, scale and translation of the point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet (T alone also
at the cross-correlation peak). The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
"""
import io
import itertools

import numpy as np
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open('reproduce_taylor_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o:
            print('--OUT--\n'+''.join(o['data'].get('text/plain','')), [k for k in o['data']])
        else: print('ERR',o.get('ename'),o.get('evalue'))
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1742  16806 131572 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Taylor et al. (2025) from OPENNEURO:ds005594

**Paper.** Taylor JE, Sinn R, Iaia C, Fiebach CJ (2025). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. *Neurobiology of Language*. [doi:10.1162/nol.a.19](https://doi.org/10.1162/nol.a.19). The claims file was written from the full text in PubMed Central (PMC12534030), the supplement and the authors' code.

**Dataset.** [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005594.v1.0.3. The paper cites no version. This is the newest one; its change log gives only text changes since 1.0.0 (font name, link to the preprint). EEG of 16 people who judged whether a character was a letter; 15 are analysed.

**Outside inputs, and what could not be had.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa) refused every request from the machine of this attempt (HTTP 403). It holds the stimulus font (Arial Light), the authors' phoneme transcriptions and the neural-network RDMs. In their place:
- the letters are drawn in **a stand-in font**, Arimo with thinned strokes (`letter_models.py` says how the thinning was fixed); four other fonts are shown;
- the phonemes are standard German transcriptions (`controls.py`); word counts are SUBTLEX-DE from the first author's public repository `orthoPE`;
- the claims on neural networks are blocked.

So every claim that uses a model RDM rests on an assumption about the letter images.

**Main analysis and variants.** The Methods decide the main analysis. The paper's code, as the claims file describes it, departs from them: V1 averages the samples of a window where the Methods concatenate them, V2 mislabels the last four letters, V3 and V6 (here "code") fit the ICA to other data. These are shown for every claim they touch.

| Claim | Data | In this notebook |
|---|---|---|
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 taylor-2025.yaml
```

```
# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
# article was not supplied, so its figures were read from the figure files in the authors' repository
# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
# main text alone reports the quotes from it as not found; they are found when the extracted text of
# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
#
# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
# 01_get_corpus_model_rdms.py), preprocessing (02_preprocessing.py), neural RDMs and noise ceiling
# (03_get_neural_rdms.py), the Bayesian models (04_rsa.R to 10_sensitivity_analysis.R), the figure code
# (fig_code/), the letter-image library (scold/), the font (Arial-Lgt.ttf) and the computed model RDMs
# (stim_sim/, including those of the ANN layers). No script that trains the ANNs was seen in it. The
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 taylor-2025.yaml
```

```
s biased very strongly towards 0, or to 1 and −1
  criterion: The planned model B refitted with 50 values of the LKJ eta, evenly spaced on a log10 scale from 0.001 to
    1000 (Supp. F; 10_sensitivity_analysis.R). The pattern is Wasserstein above Jaccard in the medians of both the
    plain and the partial correlations, with the Wasserstein 89% HDI above zero, as Figure 10b shows across the
    whole range. Reproduced when it holds for all 50 values. Partially reproduced when it fails only for eta above
    100, the range in which the figure shows the estimates to move. The medians across eta are reported.
  depends_on:
  - fig4-h1-wasserstein-positive
  - fig4-h2-wasserstein-above-jaccard
- id: supp-d-controls-do-not-explain
  statement: Adding RDMs of letter size, letter frequency, dominant phoneme and letter name to the planned model leaves
    a similar pattern for Jaccard and Wasserstein distance; Wasserstein distance still accounts for much unique variance.
  source: Results, Planned Analysis, last paragraph; Supplementary Materials D, Results, and its Figure 9a
  quote: This analysis revealed a similar pattern of results for Jaccard and Wasserstein distance to that detailed above
  data: with_inputs
  criterion: Model B with the four control RDMs added (8 chains, 6000 + 18000), posterior channels, 150 to 225 ms.
    Controls (Supp. D; 01_get_corpus_model_rdms.py) are the absolute difference in pixel sum, the absolute
    difference in SUBTLEX-DE letter count weighted by word frequency, and the correlation distances between the
    PanPhon features of the dominant phonemes (epitran with the authors' custom mapping) and of the letter names
    (authors' transcription), all in the repository. "Similar pattern" is given no test. It is read as the pattern
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v -E 'onnxruntime|^--OUT--$|^$' $TMPDIR/nb.txt > $TMPDIR/n2.txt; L=$(grep -n '\[10\] code' $TMPDIR/n2.txt|cut -d: -f1); tail -n +$L $TMPDIR/n2.txt > $TMPDIR/n3.txt; wc $TMPDIR/n3.txt; head -c 29000 $TMPDIR/n3.txt
```

```
1038 14114 98705 /tmp/claude-1001/n3.txt
##### [10] code
eeg = L.run_tasks(files, [("process", dict(sub=s)) for s in SUBS])
print(clock(), "recordings processed:", len(eeg))
# sub-12, Supplement B. The 64-component fit works in double precision and needs more memory: three at a time
tasks = [("ica", dict(sub=12, n_components=64, hi=100))]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, source=src, mask=m)) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
tasks += [("ica", dict(sub=12, n_components=32, hi=h, seed=97 + k)) for k in (1000,) for h in (100, 40)]
ica = L.run_tasks(files, tasks, workers=3)
names = eeg[0]["names"]
print(clock(), "ICA comparisons:", len(ica))
[23.5 min] recordings processed: 15
[33.6 min] ICA comparisons: 9
##### [11] code
KW = {"main": {}, "V1": dict(v1=True), "V2": dict(v2=True), "V1+V2": dict(v1=True, v2=True)}
posterior_ch = [names.index(c) for c in L.POSTERIOR]
def erps(v="P", reading="a"):
    return [r["out"][v]["readings"][reading]["erp"] for r in eeg]
def show(o, m):
    d = o[m]
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/n3.txt | head -c 29500
```

```
partial = +0.0443 [+0.024, +0.064]  |  J   r = -0.0036 [-0.024, +0.016]   partial = -0.0283 [-0.048, -0.009]  | BF H1 316, H2a 1817.2, H2b 1817.2
Arimo regular          main   W   r = +0.0633 [+0.043, +0.083]   partial = +0.0411 [+0.022, +0.062]  |  J   r = +0.0511 [+0.031, +0.070]   partial = +0.0168 [-0.003, +0.036]  | BF H1 inf, H2a 6.3, H2b 6.3
Arimo regular          V1+V2  W   r = +0.0511 [+0.031, +0.071]   partial = +0.0567 [+0.036, +0.076]  |  J   r = +0.0092 [-0.011, +0.029]   partial = -0.0262 [-0.046, -0.007]  | BF H1 inf, H2a 7999.0, H2b 7999.0
Roboto Light           main   W   r = +0.0519 [+0.032, +0.072]   partial = +0.0339 [+0.014, +0.053]  |  J   r = +0.0412 [+0.021, +0.061]   partial = +0.0120 [-0.008, +0.031]  | BF H1 inf, H2a 5.2, H2b 5.2
Roboto Light           V1+V2  W   r = +0.0480 [+0.028, +0.068]   partial = +0.0564 [+0.037, +0.076]  |  J   r = +0.0056 [-0.015, +0.025]   partial = -0.0301 [-0.050, -0.011]  | BF H1 inf, H2a 19999.0, H2b 19999.0
Open Sans Light        main   W   r = +0.0379 [+0.018, +0.058]   partial = +0.0220 [+0.002, +0.042]  |  J   r = +0.0358 [+0.016, +0.056]   partial = +0.0180 [-0.002, +0.038]  | BF H1 832, H2a 1.3, H2b 1.3
Open Sans Light        V1+V2  W   r = +0.0304 [+0.010, +0.050]   partial = +0.0302 [+0.010, +0.050]  |  J   r = +0.0094 [-0.010, +0.029]   partial = -0.0085 [-0.029, +0.011]  | BF H1 135, H2a 24.3, H2b 24.3
main, W at 75 px       main   W   r = +0.0562 [+0.036, +0.076]   partial = +0.0391 [+0.020, +0.059]  |  J   r = +0.0424 [+0.022, +0.062]   partial = +0.0126 [-0.008, +0.032]  | BF H1 inf, H2a 7.8, H2b 7.8
main, W at 75 px       V1+V2  W   r = +0.0457 [+0.026, +0.065]   partial = +0.0562 [+0.036, +0.076]  |  J   r = -0.0007 [-0.021, +0.019]   partial = -0.0327 [-0.053, -0.013]  | BF H1 9999, H2a 39999.0, H2b 39999.0
rank correlation per participant (Wasserstein, Jaccard):
      1      2      3      4      6      7      8      9      10     11     12     13     14     15     16
W  0.049  0.177 -0.076 -0
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/n3.txt | head -c 29500
```

```
st(range(64))
CF = {}
for area, ch in (("posterior", posterior_ch), ("all 64", all_ch)):
    for v, k in (("P", "main"), ("P", "V1"), ("P", "V1+V2"), ("code", "V1+V2")):
        o = CF[area, v, k] = control_fit(R.group_rdms(erps(v), ch, 150, 225, **KW[k]), R.seed_of("supp-d-controls-do-not-explain"), 144_000 if (v, k) == ("P", "main") else 40_000)
        if area == "posterior":
            print(f"\n{area}, {v}, {k} (acceptance {o['accept']:.2f})"); [print("  ", m.ljust(10), show(o, m)[3:]) for m in MODELS]
            print("   (a)", o["W"]["med"] > o["J"]["med"] and o["W"]["pmed"] > o["J"]["pmed"], " (b)", o["W"]["pmed"] > 0 > o["J"]["pmed"])
letter counts (millions): {'a': np.float64(7.11), 'b': np.float64(2.0), 'c': np.float64(4.43), 'd': np.float64(4.62), 'e': np.float64(17.31), 'f': np.float64(1.37), 'g': np.float64(2.6), 'h': np.float64(6.66), 'i': np.float64(10.26), 'j': np.float64(0.2), 'k': np.float64(1.36), 'l': np.float64(3.92), 'm': np.float64(3.02), 'n': np.float64(10.95), 'o': np.float64(2.78), 'p': np.float64(0.56), 'q': np.float64(0.01), 'r': np.float64(7.47), 's': np.float64(7.66), 't': np.float64(6.97), 'u': np.float64(4.12), 'v': np.float64(0.63), 'w': np.float64(1.89), 'x': np.float64(0.04), 'y': np.float64(0.27), 'z': np.float64(0.99), 'ä': np.float64(0.45), 'ö': np.float64(0.35), 'ü': np.float64(0.65), 'ß': np.float64(0.25)}
rank correlations of the model RDMs:
              W     J  size  frequency  phoneme  name
W          1.00  0.58  0.47      -0.11    -0.05 -0.01
J          0.58  1.00  0.20      -0.08     0.03  0.05
size       0.47  0.20  1.00       0.01    -0.01  0.03
frequency -0.11 -0.08  0.01       1.00    -0.02 -0.07
phoneme   -0.05  0.03 -0.01      -0.02     1.00  0.49
name      -0.01  0.05  0.03      -0.07     0.49  1.00
posterior, P, main (acceptance 0.57)
   W           r = +0.0523 [+0.032, +0.072]   partial = -0.0054 [-0.025, +0.014]
   J           r = +0.0423 [+0.023, +0.062]   partial = +0.0218 [+0.002, +0.042]
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/n3.txt
```

```
nts below '-': {[v for v, x in zip(M.VARIANTS, j) if x < j[0]]}")
main  J    (1) range 0.107 against Wasserstein 0.050: True; (2) best S, second -: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RS', 'RT', 'ST', 'RST']
main  Jtl  (1) range 0.066 against Wasserstein 0.050: True; (2) best S, second RS: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RT', 'ST', 'RST']
V1    J    (1) range 0.098 against Wasserstein 0.042: True; (2) best S, second -: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RS', 'RT', 'ST', 'RST']
V1    Jtl  (1) range 0.052 against Wasserstein 0.042: True; (2) best S, second RS: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RT', 'ST', 'RST']
V2    J    (1) range 0.122 against Wasserstein 0.041: True; (2) best S, second -: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RS', 'RT', 'ST', 'RST']
V2    Jtl  (1) range 0.083 against Wasserstein 0.041: True; (2) best S, second RS: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RT', 'ST', 'RST']
V1+V2 J    (1) range 0.113 against Wasserstein 0.033: True; (2) best S, second -: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RS', 'RT', 'ST', 'RST']
V1+V2 Jtl  (1) range 0.068 against Wasserstein 0.033: True; (2) best S, second -: (a) True, (b) True; (3) variants below '-': ['R', 'T', 'RS', 'RT', 'ST', 'RST']
##### [68] markdown
## fig7b-jaccard-translation-worst
The translation-only Jaccard variant, the method of the planned analysis, is among the worst of the Jaccard variants in the 150 to 225 ms window.
> performed among the worst of all the Jaccard distance variants compared for the period of interest
>
> (Results, Analyses of Geometric Invariance, paragraph 7; Figure 7B, upper right panel)
##### [69] code
for k in KW:
    for p in ("J", "Jtl"):
        j = med("150-225", k, p); o = np.argsort(j)
        print(f"{k:6s}{p:4s} from lowest: {[(M.VARIANTS[i], round(j[i], 3)) for i in o]}; rank of T from the bottom {int(np.flatnonzero(o == 3)[0]) + 1}
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import re
t=open('paper/10.1162-nol.a.19.txt').read()
i=t.find('Materials and Methods'); i = i if i>0 else t.lower().find('materials and methods')
print(len(t)); print(t[14000:43000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
t=open('paper/10.1162-nol.a.19.txt').read()
print(t[43000:66000])"; which pdftotext; python3 -c "import numpy,scipy,mne,ot;print('ok')"; python3 -c "import fitz" ; python3 -c "import pypdf"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -c '^- id:' taylor-2025.yaml; python3 -c "
t=open('paper/10.1162-nol.a.19.txt').read()
i=t.find('## Analyses of Geometric'); print(t[i:i+14500])"; python3 --version; ls ~/.cache/pip 2>/dev/null; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas pillow pot requests pypdf 2>&1 | tail -3
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.json <<'E'
{"query":"{ snapshot(datasetId: \"ds005594\", tag: \"1.0.3\") { files(recursive: true) { filename size } } }"}
E
curl -s -m 90 -H 'content-type: application/json' --data @$TMPDIR/q.json https://openneuro.org/crn/graphql > $TMPDIR/f.json; python3 -I -c "
import json,sys,collections
f=json.load(open(sys.argv[1]))['data']['snapshot']['files'];print(len(f))
print([x['filename'] for x in f if not x['filename'].startswith('sub-')])
print(collections.Counter(x['filename'].split('_')[-1] for x in f if x['filename'].startswith('sub-')))" $TMPDIR/f.json
curl -s -m 40 -o /dev/null -w '%{http_code}\n' https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
B=https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa; C=cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a
for p in Arial-Lgt.ttf stim_sim stim_sim/ANNs; do curl -s -m 40 -o $TMPDIR/p.html -w "src $p %{http_code} %{size_download}\n" $B/src/$C/$p; grep -oE "href=\"/JackEdTaylor/lettersim-ot-rsa/src/$C/[^\"]+" $TMPDIR/p.html | sed 's/.*814a//' | sort -u | head -40; done
mkdir -p $TMPDIR/font; curl -s -m 60 -o $TMPDIR/font/a.ttf -w 'font raw %{http_code} %{size_download}\n' $B/raw/$C/Arial-Lgt.ttf; head -c 60 $TMPDIR/font/a.ttf | xxd | head -3
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python -I -c "
import pypdf,sys
r=pypdf.PdfReader(sys.argv[1])
for i,p in enumerate(r.pages): print('=== p',i+1); print(p.extract_text())" paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; head -c 27000 $TMPDIR/supp.txt
```

```
src Arial-Lgt.ttf 404 83
src stim_sim 404 83
src stim_sim/ANNs 404 83
font raw 404 83
00000000: 3c68 746d 6c3e 3c62 6f64 793e 3c68 313e  <html><body><h1>
00000010: 3430 3420 4e6f 7420 466f 756e 643c 2f68  404 Not Found</h
00000020: 313e 0a54 6865 2072 6573 6f75 7263 6520  1>.The resource
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, rsa_stats as R
from scipy.stats import rankdata, spearmanr
rng=np.random.default_rng(0)
# sampler: correlation recovered, partial formula, H2a==H2b
W=rng.standard_normal(435); J=.6*W+.8*rng.standard_normal(435)
N=np.array([rankdata(.1*W+rng.standard_normal(435)) for _ in range(15)])
o=R.fit(N,[W,J],['W','J'],draws=40000)
print('W',o['W']['med'],np.mean([spearmanr(n,W)[0] for n in N]),o['W']['hdi'],'J',o['J']['med'],np.mean([spearmanr(n,J)[0] for n in N]))
print('sd W',o['W']['r'].std(), '1/sqrt n',6525**-.5)
# V2 order & RDM identity
E=rng.standard_normal((30,64,1201)); a=R.neural_rdm(E,list(range(30)),150,225)
k=[i for i,p in enumerate(R.PAIRS) if p==(5,3)][0]
x=E[:,:30,350:425].reshape(30,-1); d=[1-np.corrcoef(x[i],x[j])[0,1] for i,j in R.PAIRS]
print('rdm ok',np.allclose(rankdata(d),a))
# null pooled calibration: shared noise across subjects none -> BF>15 rate; with letter-structured shared noise
def rate(shared):
    c=0;c2=0
    for s in range(200):
        S=rng.standard_normal(435)
        N=np.array([rankdata(shared*S+rng.standard_normal(435)) for _ in range(15)])
        rw=np.mean([np.corrcoef(n,rankdata(W))[0,1] for n in N]); rj=np.mean([np.corrcoef(n,rankdata(J))[0,1] for n in N])
        c+=rw>1.53/6525**.5
    return c/200
print('false H1 BF>15 approx rate, independent pairs',rate(0),'shared letter-pair noise (0.3)',rate(.3))
n=R.noise_ceiling(N); print('nc',n)
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
W 0.07867667373932072 0.07880577953952038 (np.float64(0.05948253429336494), np.float64(0.09840349074287433)) J 0.04320649913314201 0.043364069878137484
sd W 0.012250183501349425 1/sqrt n 0.012379689211803458
rdm ok True
false H1 BF>15 approx rate, independent pairs 0.045 shared letter-pair noise (0.3) 0.1
nc (np.float64(0.026034288646378412), np.float64(0.2654851466569707))
```

**Agent calls Bash**

```bash
B=https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa; curl -s -m 40 $B | head -c 600; echo; for p in src/master commits/master raw/master/Arial-Lgt.ttf raw/master/README.md src/master/stim_sim; do curl -s -m 40 -o /dev/null -w "$p %{http_code} %{size_download}\n" $B/$p; done; tail -c +27000 $TMPDIR/supp.txt
```

**Agent calls Bash**

```bash
cat > $TMPDIR/m.py <<'E'
import sys,time; sys.path.insert(0,'
import numpy as np, letter_models as M
from scipy.stats import spearmanr
t0=time.time()
a=np.zeros((12,12)); a[2:10,2:4]=1; b=np.zeros((12,12)); b[2:10,5:7]=1
print('W shift 3 =',M.wasserstein_images(a,b),' J aligned =',M.jaccard_aligned(a,b),' J disjoint =',M.jaccard_at(a,b,0,0))
X,p=M.cloud(a);Y,q=M.cloud(b); print('full emd',M.emd(X,p,Y,q))
L=np.zeros((30,20)); L[:,:5]=1; L[25:,:]=1
s=L[::2,::2]
for v in M.VARIANTS: print(v,'self J',round(M.jaccard_variant(L,L,v),3),'self W',round(M.wasserstein_variant(L,L,v,(s,s))[0],3), 'rot180 J',round(M.jaccard_variant(L,L[::-1,::-1],v),3),'rot180 W',round(M.wasserstein_variant(L,L[::-1,::-1],v,(s,s[::-1,::-1]))[0],3))
try:
    f,w,th=M.FONTS['Arimo thinned (main)']; d=M.font_bytes(f)
    A=M.draw(d,250,w,th);B=M.draw(d,100,w,th);C=M.draw(d,75,w,th)
    # alignment jumps between sizes, in em fractions
    r=[]
    for k,(i,j) in enumerate(M.PAIRS):
        u=[np.array(M.peak_shift(Z[i],Z[j]))/px for Z,px in ((A,250),(B,100),(C,75))]
        r.append((np.abs(u[0]-u[1]).max(),np.abs(u[0]-u[2]).max()))
    r=np.array(r); print('pairs whose alignment differs by >0.03 em: 250 vs 100:',(r[:,0]>.03).sum(),' 250 vs 75:',(r[:,1]>.03).sum(), [M.LETTERS[i]+M.LETTERS[j] for (i,j),x in zip(M.PAIRS,r[:,0]) if x>.03])
    # W at 100 px but with 250-px alignment
    w1=[];w2=[]
    for i,j in M.PAIRS:
        w1.append(M.wasserstein_images(C[i],C[j],*M.peak_shift(C[i],C[j])))
        dy,dx=np.round(np.array(M.peak_shift(A[i],A[j]))*75/250).astype(int); w2.append(M.wasserstein_images(C[i],C[j],dy,dx))
    print('75px own vs 250-px alignment rho',spearmanr(w1,w2)[0]); np.save(sys.argv[1],np.array([w1,w2]))
except Exception as e: print('font',repr(e))
print(time.time()-t0)
E
OMP_NUM_THREADS=1 timeout 600 $TMPDIR/v/bin/python $TMPDIR/m.py $TMPDIR/w.npy
```

```
<!DOCTYPE html>
<html>
<head data-suburl="">
	<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
	<meta http-equiv="X-UA-Compatible" content="IE=edge"/>
	
		<meta name="author" content="JackEdTaylor"/>
		<meta name="description" content="lettersim-ot-rsa"/>
		<meta name="keywords" content="gin, data, sharing, science git">
	
	<meta name="referrer" content="no-referrer" />
	<meta name="_csrf" content="hYTfvAniUfr3i6lTnmzdOkC13Cw6MTc5ODU4NDIxMTQxOTYwMzM4MA" />
	<meta name="_suburl" content="" />
	
	
	
		<meta property="og:url" content="https://gin.g-node.org/JackEdTaylor/lette
src/master 200 46226
commits/master 200 32818
raw/master/Arial-Lgt.ttf 200 21948
[... 349 more lines not kept]
```

```
W shift 3 = 3.0  J aligned = 0.0  J disjoint = 1.0
full emd 3.0
- self J 0.0 self W 0.0 rot180 J 0.875 rot180 W 11.785
R self J 0.0 self W 0.0 rot180 J 0.174 rot180 W 0.0
S self J 0.0 self W 0.0 rot180 J 0.875 rot180 W 10.82
T self J 0.0 self W 0.0 rot180 J 0.5 rot180 W 5.792
RS self J 0.0 self W 0.0 rot180 J 0.034 rot180 W 0.0
RT self J 0.0 self W 0.0 rot180 J 0.127 rot180 W 0.0
ST self J 0.0 self W 0.0 rot180 J 0.5 rot180 W 5.477
RST self J 0.0 self W 0.0 rot180 J 0.034 rot180 W 0.0
pairs whose alignment differs by >0.03 em: 250 vs 100: 15  250 vs 75: 20 ['jc', 'mf', 'mj', 'nj', 'ok', 'rq', 'tk', 'wl', 'wp', 'xh', 'xn', 'äj', 'ök', 'öl', 'öw']
75px own vs 250-px alignment rho 0.9777256511895406
26.91158437728882
```

**Agent calls Bash**

```bash
B=https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa
curl -s -m 60 -o $TMPDIR/font/a.ttf $B/raw/master/Arial-Lgt.ttf; ls -l $TMPDIR/font; head -c 4 $TMPDIR/font/a.ttf | xxd
for p in stim_sim stim_sim/ANNs; do echo "== $p"; curl -s -m 40 $B/src/master/$p | grep -oE 'href="/JackEdTaylor/lettersim-ot-rsa/src/master/[^"]+' | sed 's/.*master.//' | sort -u | head -60; done
cat > $TMPDIR/r.py <<'E'
import sys,io,time; sys.path.insert(0,'
import numpy as np, letter_models as M
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
from scipy.stats import spearmanr
def draw(data,px):
    f=ImageFont.truetype(io.BytesIO(data),px); out=[]
    for ch in M.LETTERS:
        l,t,r,b=f.getbbox(ch); im=Image.new("L",(r-l+8,b-t+8),0); ImageDraw.Draw(im).text((4-l,4-t),ch,255,font=f); out.append(M.crop(np.asarray(im)/255.))
    return out
def w(x):
    A,B,a,b,s=x; own=M.wasserstein_images(a,b,*M.peak_shift(a,b)); sh=np.round(np.array(M.peak_shift(A,B))*s).astype(int)
    return M.jaccard_aligned(A,B),own,M.wasserstein_images(a,b,*sh)
if __name__=='__main__':
    t0=time.time(); real=open(sys.argv[1],'rb').read(); print(ImageFont.truetype(io.BytesIO(real),20).getname())
    f,wg,th=M.FONTS['Arimo thinned (main)']; d=M.font_bytes(f)
    S={'real':(draw(real,250),draw(real,100)),'standin':(M.draw(d,250,wg,th),M.draw(d,100,wg,th))}
    R={}
    with Pool(4) as p:
        for k,(A,a) in S.items():
            R[k]=np.array(p.map(w,[(A[i],A[j],a[i],a[j],.4) for i,j in M.PAIRS],chunksize=8)).T
            print(k,'mean ink',round(np.mean([x.sum() for x in A])),'rho J-W own align',round(spearmanr(R[k][0],R[k][1])[0],4),'250-px align',round(spearmanr(R[k][0],R[k][2])[0],4),round(time.time()-t0))
    for i,n in enumerate(['J','W own align','W 250-px align']): print(n,'real vs stand-in rho',round(spearmanr(R['real'][i],R['standin'][i])[0],4))
    sz={k:np.array([x.sum() for x in A]) for k,(A,a) in S.items()}
    I,Jx=np.array(M.PAIRS).T; print('size RDM rho',spearmanr(*[np.abs(z[I]-z[Jx]) for z in sz.values()])[0], 'ink rho',np.corrcoef(*sz.values())[0,1])
E
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 900 $TMPDIR/v/bin/python $TMPDIR/r.py $TMPDIR/font/a.ttf
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf",
 "pages": "11-14"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf",
 "pages": "21"
}
```

```
total 24
-rw-r--r-- 1 runner runner 21948 Dec 29 22:44 a.ttf
00000000: 0001 0000                                ....
== stim_sim
stim_sim/ANNs
stim_sim/complexity
stim_sim/frequency
stim_sim/jacc_geom
stim_sim/ot_geom
stim_sim/ot_variants
stim_sim/phonology
stim_sim/preregistered
stim_sim?lang=bg-BG
stim_sim?lang=cs-CZ
stim_sim?lang=de-DE
stim_sim?lang=en-GB
stim_sim?lang=es-ES
stim_sim?lang=fa-IR
stim_sim?lang=fi-FI
stim_sim?lang=fr-FR
[... 65 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
B=https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa; mkdir -p $TMPDIR/pre
ls_() { curl -s -m 40 $B/src/master/$1 | grep -oE 'href="/JackEdTaylor/lettersim-ot-rsa/src/master/[^"?]+' | sed 's/.*master.//' | sort -u; }
ls_ stim_sim/preregistered; echo; ls_ stim_sim/ANNs/cornet-z_letters
for f in $(ls_ stim_sim/preregistered | grep -E '\.(csv|tsv|npy|txt)$'); do curl -s -m 60 -o $TMPDIR/pre/$(basename $f) $B/raw/master/$f; done; ls -l $TMPDIR/pre; for f in $TMPDIR/pre/*; do head -c 300 $f; echo; done
cat > $TMPDIR/s.py <<'E'
import sys; sys.path.insert(0,' sys.path.insert(0,sys.argv[3])
import numpy as np,pandas as pd,glob,letter_models as M
from multiprocessing import Pool
from scipy.stats import spearmanr
from r import draw,w
if __name__=='__main__':
    real=open(sys.argv[1],'rb').read(); A,a=draw(real,250),draw(real,100)
    with Pool(4) as p: R=np.array(p.map(w,[(A[i],A[j],a[i],a[j],.4) for i,j in M.PAIRS],chunksize=8)).T
    np.save(sys.argv[3]+'/real.npy',R)
    for g in glob.glob(sys.argv[2]+'/*'):
        try:
            d=pd.read_csv(g,sep=None,engine='python'); print(g.split('/')[-1],d.shape,list(d.columns)[:6])
            cc=[c for c in d if d[c].dtype==object or 'str' in str(d[c].dtype)][:2]; vals=[c for c in d if c not in cc and pd.api.types.is_numeric_dtype(d[c])]
            for v in vals:
                m={frozenset((x,y)):z for x,y,z in zip(d[cc[0]],d[cc[1]],d[v])}
                q=[m.get(frozenset((M.LETTERS[i],M.LETTERS[j])),np.nan) for i,j in M.PAIRS]
                print(v,'missing',int(np.isnan(q).sum()),'rho with J, W own, W250align:',[round(spearmanr(q,r,nan_policy='omit')[0],4) for r in R])
        except Exception as e: print(g,repr(e))
E
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 300 $TMPDIR/v/bin/python $TMPDIR/s.py $TMPDIR/font/a.ttf $TMPDIR/pre $TMPDIR
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/71f5b7e9-e470-4b2f-a817-750edcfa8106/tool-results/bj2zqw22k.txt

Preview (first 2KB):
stim_sim
stim_sim/preregistered
stim_sim/preregistered/jacc.csv
stim_sim/preregistered/jacc.npy
stim_sim/preregistered/ot.csv
stim_sim/preregistered/ot.npy

stim_sim
stim_sim/ANNs
stim_sim/ANNs/cornet-z_letters
stim_sim/ANNs/cornet-z_letters/IT.csv
stim_sim/ANNs/cornet-z_letters/IT.npy
stim_sim/ANNs/cornet-z_letters/V1.csv
stim_sim/ANNs/cornet-z_letters/V1.npy
stim_sim/ANNs/cornet-z_letters/V2.csv
stim_sim/ANNs/cornet-z_letters/V2.npy
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 900 /home/runner/.claude/projects/-home-runner-work--temp-work/71f5b7e9-e470-4b2f-a817-750edcfa8106/tool-results/bj2zqw22k.txt
$TMPDIR/v/bin/python - $TMPDIR <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np,pandas as pd; from scipy.stats import spearmanr; import letter_models as M
t=sys.argv[1]; R=np.load(t+'/real.npy')
g=lambda n,c:{frozenset(x):z for x,z in zip(zip(*[pd.read_csv(f'{t}/pre/{n}.csv',keep_default_na=False)[k] for k in ('char1','char2')]),pd.read_csv(f'{t}/pre/{n}.csv')[c])}
o=g('ot','ot');j=g('jacc','jacc')
q=lambda m:np.array([m[frozenset((M.LETTERS[a],M.LETTERS[b]))] for a,b in M.PAIRS])
o,j=q(o),q(j); print('stored rho',spearmanr(o,j)[0]); print('J',spearmanr(j,R[0])[0],np.abs(j-R[0]).max()); print('W',[spearmanr(o,r)[0] for r in R[1:]],'ratio to 2.5x',np.percentile(o/(2.5*R[2]),[5,50,95]))
E
```

```
xd7\xffJK\xe8?\xb0\xa1D\xff}\xf8\xe9?4\x1cdS\xc3\xb6\xea?\x18m\x0b\xc4"5\xe9?A\xd3d\xc8W\xb1\xe9?\x9a\x9b\x1cCd\xc4\xdf?\x8fC\xcb\x04TQ\xe0?\x00\x00\x00\x00\x00\x00\x00\x00"za\'S\xe7\xe4?\xe02\xa7k\xa2\xf6\xe7? \xd0\xc3o\x18\xb3\xe4?\xccU\x8fV\x84I\xe7?\xaaP\xe0~Z\xf4\xe8?|\xf5\xad\xed\x19w\xe7?\x12\xe5+\x82\xb8\x0e\xe4?\x90\xe8ef\xc6p\xe6?\xa4\xd2\x18\x93\xb6\xce\xe3?\xb3jI\x03\x9d\x14\xe7?H%\xe4\xfbQf\xe6?\x92\x06\xe6\xd5\xbe\xbd\xe4?\xe4[\xd3\x14\xd5y\xe5?\x94 \x10\x1e",\xe7?\xea\xc8\xe45\xdfK\xe5?\xd0B\xca\'\x07\xac\xe7?b#\xb0\xb93\x02\xe6?"f\'\x01\x1e\xfe\xe8?\xa2\xc2\xd9\xb0\t\x9b\xe5?\x1a\x1d\x072\xa7\x89\xe7?)&\xebl\x90&\xe6?4F\xb2\xd6\xe9\xbb\xe5?Q\xf8\xef{\x94\xbe\xe9?N\xb0\xcbx\xd6\xcd\xe9?\x18\xe9\xe80-p\xe7?\x0b\xe5\x15a8\xa7\xe9?\xdd\xcd\xa1AN\x7f\xe9?\x8a\x95f\xc1\x1d)\xe7?\xf6[\x1c7\xcc\xba\xe6?"za\'S\xe7\xe4?\x00\x00\x00\x00\x00\x00\x00\x00', 0, 1, 'invalid start byte')
stored rho 0.5743577034042485
J 0.9999998542140168 0.00013264401317236718
W [np.float64(0.983098885174586), np.float64(0.9895163841577287)] ratio to 2.5x [0.91738099 0.99689014 1.07008376]
```

**Agent**

**A. Outcomes**

The claims file has 33 claims. I count 20 reproduced, 6 partially reproduced, 3 not reproduced and 4 blocked. Main analysis means the Methods pipeline P with response reading (a). The paper states no chance level for any selection, so there was none to compare.

| Claim | My outcome | Reason |
|---|---|---|
| preprocessing-epochs-kept | not_reproduced | Mean excluded is 8.67 (a) or 8.53 (b), against a limit of 8.217. The percentage also fails on either base. The other four values pass. Only "amplitude only" (6.93) fits, and O1 does not allow that reading. |
| preprocessing-channels-interpolated | reproduced | Mean 1.533, max 5 (cell 16). |
| supp-c-no-exclusions | reproduced | At most 12 errors, at most 5 bad channels, at least 20 epochs per letter (cell 18). |
| supp-b-ica-64-components-fail | partially_reproduced | 32 components explain 96.08% with one eye component (0.997). 64 components explain 0.00%, not 4.1 ± 0.41, with no eye component. That is less than half of the 32-component value. |
| supp-b-ica-lowpass-similar | reproduced | 96.1% and 96.6% explained. RMS difference 0.376 µV, against 0.861 and 0.914 from the ERP without ICA. The outcome rests on the criterion's assumed measure. |
| fig2d-model-rdm-correlation | reproduced | ρ = 0.583; five fonts give 0.546 to 0.611. I got 0.603 with the real font (B1). |
| fig4-h1-wasserstein-positive | reproduced | Median 0.0525 (limit 0.055), BF about 36,000. The margin is small (B2). |
| fig4-jaccard-correlation | partially_reproduced | Median 0.0424 is outside 0.014 ± 0.022 and the HDI [0.023, 0.063] excludes zero. It is below Wasserstein. |
| fig4-partial-wasserstein | reproduced | 0.0343 [0.014, 0.054], above Jaccard's 0.0145. |
| fig4-partial-jaccard | not_reproduced | +0.0145: wrong sign and outside tolerance. Only 12% of draws are below zero. |
| fig4-h2-wasserstein-above-jaccard | partially_reproduced | Both BFs are 4.39: equal, above 1, below 15. |
| fig4-noise-ceiling | partially_reproduced | 0.235 to 0.387, against 0.085 to 0.297. Only the order holds. |
| supp-f-prior-sensitivity | reproduced | The pattern holds for 50 of 50 eta values. |
| supp-d-controls-do-not-explain | not_reproduced | The Wasserstein partial (-0.005) is below Jaccard's (+0.022), so (a) and (b) both fail. |
| supp-d-visual-size-early | reproduced | HDI is above zero in all five bins from 80 to 130 ms. At the peak, plain 0.118 drops to partial 0.055. |
| supp-d-letter-frequency-late | reproduced | Readings (a) and (b) both hold, with the peak at 660 ms. However, 29 of 50 bins from 0 to 500 ms have an HDI excluding zero, so "no clear effect" rests on the criterion. |
| supp-d-no-phonological-effect | reproduced | All four HDIs include zero. |
| supp-d-all-channels-similar | reproduced | (a), (b), (i) and (ii) hold, but barely: partials are +0.009 and -0.002, both HDIs including zero. The posterior analysis it should resemble fails the same pattern. |
| fig5a-early-peak | partially_reproduced | Times are right (100 and 110 ms) and Wasserstein is 0.155. Jaccard is 0.119, just below the 0.12 limit. |
| fig5b-partial-peaks | partially_reproduced | Wasserstein is 0.116 at 100 ms and is the higher peak. Jaccard peaks at 280 ms, not 110. The criterion defines no partial outcome; this is my reading. |
| fig5a-poi-difference | reproduced | Mean difference +0.022 to +0.023, largest at 140 ms. |
| fig5c-evidence-periods | reproduced | All six bins have BF above 3,000; the later median is 14.9. See B7. |
| fig5a-jaccard-negative-late | reproduced | Median is negative in 56 of 60 bins, HDI below zero in 43. |
| fig7-invariance-no-gain-poi | reproduced | No HDI lies wholly above "-". Jaccard RS misses by about 0.002 (B5). |
| fig7a-p1-gromov-lowest | reproduced | (b) holds for all eight variants, and G-W is lowest (0.109). (a) holds for only 2 of 8. |
| fig7b-p1-jaccard-variability | reproduced | Range 0.107 against 0.050; S is best; six variants fall below "-". |
| fig7b-jaccard-translation-worst | reproduced | T is lowest of eight in every variant. |
| fig7-wasserstein-outperforms-jaccard | reproduced | 5 of 8 and 11 of 16 pairs. This is the narrowest majority under (a). |
| fig7a-gromov-later | reproduced | All three parts hold. The peak is at 155 ms (0.147 against 0.099), and G-W is highest in 66 of 83 later bins. |
| fig8-anns-similar-to-wasserstein | blocked (other) | The inputs were not obtained, but they are obtainable (B3). |
| fig8-architectures-compared | blocked (other) | As above. |
| fig8-deep-not-final-layers | blocked (other) | As above. |
| supp-g-ann-letter-accuracy | blocked (data_missing) | The letter-trained networks are not in the dataset. The paper names no deposit, and the claims file reports none in the repository. |

**B. Problems**

1. **[affects a conclusion] The stand-in font is a weak substitute, and the real one can be had** (`letter_models.FONTS`, cells 0 and 24).
   - The notebook says GIN refused every request with HTTP 403. From here, `raw/master/Arial-Lgt.ttf` returned the font ("Arial Light"). Pinned-commit URLs gave 404.
   - I compared the planned RDMs from both fonts. Rank correlation is 0.956 for Jaccard but only 0.888 for Wasserstein.
   - With the real font, the Jaccard helper matches the authors' stored RDM (ρ = 1.0000, largest difference 0.00013). Wasserstein at 100 px gives ρ = 0.983 with theirs. The helpers are sound; the font is the main error.
   - Every model-RDM claim should be rerun with the real font. Most exposed are H1, H2, both Jaccard claims, the controls, fig5a, and the Figure 7 claims.

2. **[affects a conclusion] Wasserstein is computed at 100 px, not 250** (`planned_rdms`, cells 24 and 26).
   - The check does not show that rank order is preserved. 75 against 100 px gives only 0.962, and 150 px was tried on 40 pairs only.
   - One cause is that the cross-correlation peak jumps. For the stand-in font, 15 of 435 pairs align differently (by more than 0.03 em) at 100 px than at 250 px.
   - At 75 px the H1 median is 0.0562, outside tolerance, so H1 would become partial. "Arimo regular" (0.0633) does the same.

3. **[affects a conclusion] The three Figure 8 claims are blocked only by access** (cell 74).
   - I confirmed through the OpenNeuro API that snapshot 1.0.3 (135 files) holds no fonts, stimuli or ANN RDMs.
   - The authors' repository lists folders for all six networks under `stim_sim/ANNs`. I opened one listing, `cornet-z_letters`, which has files for V1, V2, V4 and IT.
   - All three claims therefore look testable. The ImageNet-only networks are also public (Supp. G gives the sources) and would allow a partial test.
   - `not_runnable` is not one of the allowed reasons.

4. **[affects a conclusion] Text and code differ, and this decides several outcomes** (cells 26 to 36 and 50).
   - With V1 (averaging over time), H2 has BF 644 and the Jaccard median is 0.009 with an HDI including zero. The Jaccard partial is -0.019, and the control pattern holds.
   - The noise ceiling becomes 0.094 to 0.302, close to the printed values.
   - The Methods decide, so my outcomes stand. The conclusion must say these mismatches probably reflect the paper's text and code disagreeing, not the data.

5. **[affects a conclusion] Marginal outcomes were not tested for robustness** (cells 40, 61 and 63).
   - The fig5a Jaccard height misses by about 0.001 and passes under "code V1+V2".
   - fig7-invariance flips for Jaccard under V2, where RS lies wholly above "-".
   - Neither was run with other fonts, other seeds, or O1 reading (b). The one-sample bin shift was not tried for fig5a.

6. **[does not affect a conclusion] The 64-component fit is degenerate** (`_mne_fit`, cell 20).
   - It explains exactly 0.00%. The "cleaned" ERP is 0.000 µV although no component was removed, so the back-projection itself returns zero.
   - The paper's fit gave 4.1% and a small non-zero ERP. The fit is also cut at 60 passes on an unshown claim that the weights no longer move.
   - The required V6 variant was not run.

7. **[does not affect a conclusion] The per-bin Bayes factors are not specific** (cell 46).
   - The 0 to 10 ms bin already has an infinite BF for Wasserstein above Jaccard, and 47 of 77 later bins exceed 15.
   - The paper's pooled model treats 6,525 rows as independent. "Clearest evidence at 70 to 100 and 130 to 160 ms" is therefore weaker than the pass suggests, and the notes should say so.

8. **[does not affect a conclusion] The Wasserstein optimiser is imperfect** (`wasserstein_variant`, cell 60).
   - In up to 22 of 435 pairs the "optimised" distance exceeds the default one, which a true minimum cannot do. Taking the minimum with the default would fix it.
   - The alternating scheme is a stated departure from the paper.

9. **[does not affect a conclusion] Required variants are incomplete.**
   - V2 alone is missing for the control models, and V1 and V2 alone for the control time course.
   - V5 is argued from the largest shift (0.46), not run, which is reasonable.
   - Only one extra ICA seed was run.

10. **[does not affect a conclusion] ICA cleaning differs sharply between pipelines** (cell 11). P removes 2 to 17 components per person and "code" removes 1 to 4. Amplitude rejections are 60 and 71. Which components were removed, and their labels, is not shown.

11. **[does not affect a conclusion] Labels.** Cell 0 calls the Figure 4, 5 and 7 claims "dataset", although they used a stand-in font. Cells 50, 56 and 58 print garbled row names ("quency r").

I found no place where the claims file misreads the main text or the supplement's text. It gives no partial rule for fig5b.

**Checks that passed**
- On synthetic data the sampler recovers the mean Spearman correlation and the expected posterior width.
- `neural_rdm` matches a direct calculation.
- `wasserstein_images` gives the exact distance for a shifted bar.
- The rotation variants recover a 180° turn: the Wasserstein distance falls to 0.
- Averaging the per-participant correlations in cell 26 gives the reported medians.

**C. What I could not check**

- **Effect of the real font on the EEG results.** Needed: cells 26, 40, 50 and 61 rerun with `Arial-Lgt.ttf`, or the per-participant neural RDMs saved.
- **Wasserstein at 250 px.** Needed: a comparison over all 435 pairs, or with the authors' `stim_sim/preregistered/ot.csv`.
- **Why 130 epochs were excluded and not about 112.** Needed: a list of excluded epochs with reason, channel and key-press time.
- **Whether the removed ICA components are artefacts.** Needed: ICLabel class and probability per removed component, with topographies for sub-12.
- **The compiled infomax against MNE's own.** Needed: one participant fitted with both, comparing explained variance and cleaned ERPs.
- **Convergence of the 64-component fit.** Needed: weight change per pass and the singular values used in the inverse.
- **Values the claims file read from figures** (noise ceiling, HDI widths, Supp. Figures 7, 9 and 10). I had no way to render the PDF pages here.
- **V1 to V6 as descriptions of the authors' code.** I did not read that code.

## End of run

26 turns, 6 minutes, $2.09 at API prices, result: success.
