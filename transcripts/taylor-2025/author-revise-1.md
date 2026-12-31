# taylor-2025 · author-revise-1 · run 52631302482

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R entries/taylor-2025 paper transcripts/taylor-2025 questions | head -100
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9b278cd-1d6f-431b-a988-9ca633c8140d/tool-results/b83aewisz.txt

Preview (first 2KB):
Tue Dec 29 23:07:06 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/taylor-2025/verifier-1-report.md; git log --stat -3 | head -60; git diff | head -50
```

```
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
| fig4-noise-ceiling | partially_reproduced 
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md; ls -la entries/taylor-2025 entries/taylor-2025/* paper transcripts/taylor-2025; ls questions | grep taylor; wc attempts/taylor-2025-01.yaml claims/taylor-2025*; nproc; free -g; df -h .
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/taylor-2025; cat README.md entry.yaml requirements.in controls.py rsa_stats.py letter_models.py
```

**Agent calls Bash**

```bash
cd entries/taylor-2025 2>/dev/null; cat letters_eeg.py
```

```
# Taylor, Sinn, Iaia & Fiebach (2025) from OpenNeuro ds005594

Tests the findings of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on
[OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), EEG of 15 people reading single letters.

**The letters are drawn in a stand-in font.** The paper's Arial Light is in the authors' GIN repository, which refused
access, so every outcome that uses a letter-shape distance rests on that assumption.

| Claim | Outcome |
|---|---|
| preprocessing-epochs-kept | Not reproduced |
| preprocessing-channels-interpolated | Reproduced |
| supp-c-no-exclusions | Reproduced |
| supp-b-ica-64-components-fail | Partially reproduced |
| supp-b-ica-lowpass-similar | Reproduced |
| fig2d-model-rdm-correlation | Reproduced |
| fig4-h1-wasserstein-positive | Reproduced |
| fig4-jaccard-correlation | Partially reproduced |
| fig4-partial-wasserstein | Reproduced |
| fig4-partial-jaccard | Not reproduced |
[... 562 more lines not kept]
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
cat claims/taylor-2025.yaml
```

```
Exit code 1
cat: claims/taylor-2025.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cat attempts/taylor-2025-01.yaml transcripts/taylor-2025/author-report.md; ls executed/taylor-2025 executed/taylor-2025/*
```

```
Exit code 2
cat: attempts/taylor-2025-01.yaml: No such file or directory
cat: transcripts/taylor-2025/author-report.md: No such file or directory
ls: cannot access 'executed/taylor-2025': No such file or directory
ls: cannot access 'executed/taylor-2025/*': No such file or directory
```

**Agent calls Bash**

```bash
cd  cat claims/taylor-2025.yaml
```

```
<persisted-output>
Output too large (54.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9b278cd-1d6f-431b-a988-9ca633c8140d/tool-results/bs9wj28v6.txt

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
cd  cat attempts/taylor-2025-01.yaml transcripts/taylor-2025/author-report.md; ls executed/taylor-2025 executed/taylor-2025/*; date -u
```

```
<persisted-output>
Output too large (55.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9b278cd-1d6f-431b-a988-9ca633c8140d/tool-results/biym8cz1x.txt

Preview (first 2KB):
schema_version: 3
id: taylor-2025-01
datasets:
- archive: openneuro
  id: ds005594
  version: 1.0.3
  doi: 10.18112/openneuro.ds005594.v1.0.3
  relation: primary
paper: doi:10.1162/nol.a.19
date: '2026-12-29'
entry: taylor-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
n=json.load(open('entries/taylor-2025/reproduce_taylor_2025.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (63.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9b278cd-1d6f-431b-a988-9ca633c8140d/tool-results/bkrnpm4qk.txt

Preview (first 2KB):
#### 0 markdown 
# Reproducing Taylor et al. (2025) from OPENNEURO:ds005594

**Paper.** Taylor JE, Sinn R, Iaia C, Fiebach CJ (2025). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. *Neurobiology of Language*. [doi:10.1162/nol.a.19](https://doi.org/10.1162/nol.a.19). The claims file was written from the full text in PubMed Central (PMC12534030), the supplement and the authors' code.

**Dataset.** [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005594.v1.0.3. The paper cites no version. This is the newest one; its change log gives only text changes since 1.0.0 (font name, link to the preprint). EEG of 16 people who judged whether a character was a letter; 15 are analysed.

**Outside inputs, and what could not be had.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa) refused every request from the machine of this attempt (HTTP 403). It holds the stimulus font (Arial Light), the authors' phoneme transcriptions and the neural-network RDMs. In their place:
- the letters are drawn in **a stand-in font**, Arimo with thinned strokes (`letter_models.py` says how the thinning was fixed); four other fonts are shown;
- the phonemes are standard German transcriptions (`controls.py`); word counts are SUBTLEX-DE from the first author's public repository `orthoPE`;
- the claims on neural networks are blocked.

So every claim that uses a model RDM rests on an assumption about the letter images.

**Main analysis and variants.** The Methods decide the main analysis. The paper's code, as the claims file describes it, departs from them: V1 averages the samples of a window where the Methods concatenate them, V2 mislabels 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/taylor-2025.yaml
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
tail -c +28001 claims/taylor-2025.yaml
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
head -c 28000 attempts/taylor-2025-01.yaml
```

```
schema_version: 3
id: taylor-2025-01
datasets:
- archive: openneuro
  id: ds005594
  version: 1.0.3
  doi: 10.18112/openneuro.ds005594.v1.0.3
  relation: primary
paper: doi:10.1162/nol.a.19
date: '2026-12-29'
entry: taylor-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/taylor-2025-01.yaml;  cat transcripts/taylor-2025/author-report.md; ls -la executed/taylor-2025/ executed/taylor-2025/*
```

```
ial-peaks
  outcome: partially_reproduced
  notebook: reproduce_taylor_2025.ipynb
  output: claim:fig5b-partial-peaks
  measured:
  - 0.116
  - 100
  - 0.069
  - 280
  notes: The Wasserstein partial correlation peaks at 0.116 in the bin at 100 ms, within tolerance, and
    is the higher of the two. The largest Jaccard partial correlation (0.069) comes at 280 ms, not at
    110 ms, where a smaller, earlier maximum of 0.043 lies.
  deviations:
  - The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403).
    Assumed that Arimo, an open font with Arial's metrics, thinned by 0.0134 em on each side, stands in
    for it. The thinning makes the mean ink per letter equal to that of Supplementary Figure 8 and was
    fixed before any neural data were compared with a model. Four other fonts are shown for the planned
    analysis.
  - Wasserstein distance is computed on letters of 100 pixels, not 250, as exact transport at 250 pixels
    did not finish in the time available. Supplement A says the approach "preserves the rank ordering
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/nb.txt <<'E'
import json
n=json.load(open('entries/taylor-2025/reproduce_taylor_2025.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
wc -c $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
64760 /tmp/claude-1001/nb.txt

#### 0 markdown 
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
[... 419 more lines not kept]
```

```
DI [{d['phdi'][0]:+.4f}, {d['phdi'][1]:+.4f}], share of draws below zero {np.mean(d['p'] < 0):.3f}; "
          f"the other measure {o['W']['pmed']:+.4f}")

#### 42 markdown 
**Result: not reproduced with the Methods' neural RDMs.** The partial correlation of Jaccard distance is small but positive (median 0.015, 12% of draws below zero). With the samples averaged over time (V1) it is -0.019, with 94% of draws below zero, as in the paper. The sign therefore depends on whether the window's samples are concatenated, as the Methods say, or averaged, as the code does.

#### 43 markdown 
## fig4-h2-wasserstein-above-jaccard

The neural RDMs correlate more with Wasserstein than with Jaccard distance, both in the plain (H2a) and in the partial (H2b) correlations, with the same Bayes factor of 23.37 for both.

> For H2a and H2b, we also found strong evidence that the brain-model correlation was higher for Wasserstein distance than for Jaccard distance (BF = 23.37). The Bayes factors for H2a and H2b are here identical
>
> (Results, Planned Analysis, paragraph 3; Figure 4)



#### 44 code ['claim:fig4-h2-wasserstein-above-jaccard']
for key in [("P", "a", "main"), ("P", "b", "main"), ("P", "a", "V1"), ("P", "a", "V2"), ("P", "a", "V1+V2"), ("code", "a", "main"), ("code", "a", "V1"), ("code", "a", "V1+V2")]:
    o = planned(N[key], (J, W), R.seed_of("fig4-h2-wasserstein-above-jaccard"))
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt
```

```
NTS, a) if not x]}), {b.sum()} of 8 at 80 to 130 ms (not {[v for v, x in zip(M.VARIANTS, b) if not x]}), {a.sum() + b.sum()} of 16")

#### 99 markdown 
**Result: reproduced.** Wasserstein distance is higher in 5 of 8 pairs in the 150 to 225 ms window and in 11 of 16 over both windows. The majority is narrow in the main analysis, and larger with samples averaged over time (8 of 8).

#### 100 markdown 
## fig7a-gromov-later

Gromov-Wasserstein distance predicts the early activity around 100 ms somewhat worse than the Wasserstein variants, but later activity much better, with a marked peak at around 160 ms and a lasting advantage through the epoch.

> Gromov-Wasserstein performed somewhat worse than the Wasserstein distance measures in predicting early activity at around 100 ms (see Figure 7A , upper panel), but performed much better in predicting neural dissimilarities in later periods, with a marked peak at around 160 ms, and prolonged period of better performance throughout the epoch
>
> (Results, Analyses of Geometric Invariance, last paragraph; Figure 7A)



#### 101 code ['claim:fig7a-gromov-later']
def gcourse(kw, eta=1.5):
    cols = [f"W {v}" for v in M.VARIANTS] + ["G-W"]
    out = np.empty((len(R.BINS), 9))
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in raw/master/Arial-Lgt.ttf src/master/stim_sim src/master/stim_sim/ANNs raw/master/stim_sim/preregistered/ot.csv src/cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a raw/cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a/Arial-Lgt.ttf; do curl -s -o out.bin -w "%{http_code} %{size_download} %{time_total} $u\n" "https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/$u"; head -c 120 out.bin | strings | head -3; done
```

Result: the fetched text is not kept.

**Agent**

The verifier says GIN served it the font, but from here GIN still refuses every request (403). I'll check how the verifier fetched it before deciding what to do.

**Agent calls Bash**

```bash
date -u; grep -n -i "gin.g-node\|403\|user-agent\|Mozilla\|WebFetch" transcripts/taylor-2025/verifier-1.md | cut -c1-500 | head -60; echo ======; grep -n -i "403\|user-agent\|Mozilla" transcripts/taylor-2025/author.md | cut -c1-400 | head -40; echo =====; grep -n -i "gin.g-node\|403\|user-agent" transcripts/taylor-2025/claims.md transcripts/taylor-2025/claims-check.md | cut -c1-300 | head -20; grep -rn -i "user-agent\|gin.g-node" docs/*.md | cut -c1-300 | head -20
```

```
Tue Dec 29 23:07:38 UTC 2026
3:Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.
51:# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
60:# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
108:every request from this machine (HTTP 403), and is not free. The main stand-in is Arimo, an open font drawn to
149:**Paper.** Taylor JE, Sinn R, Iaia C, Fiebach CJ (2025). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. *Neurobiology of Language*. [doi:10.1162/nol.a.19](https://doi.org/10.1162/nol.a.19). The claims file was written from the full text in PubMed Central (PMC12534030), the supplement and the authors' code.
153:**Outside inputs, and what could not be had.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa) refused every request from the machine of this attempt (HTTP 403). It holds the stimulus font (Arial Light), the authors' phoneme transcriptions and the neural-network RDMs. In their place:
179:# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
188:# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
380:curl -s -m 40 -o /dev/null -w '%{http_code}\n' https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa
390:B=https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa; C=cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a
451:W 0.07867667373932072 0.07880577953952038 (np.float64(0.05948253429336494), np.float64(0.09840349074287433)) J 0.04320649913314201 0.043364069878137484
461:B=https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa; curl -s -m 40 $
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/ex.txt <<'E'
import json
n=json.load(open('executed/taylor-2025/reproduce_taylor_2025.ipynb'))
for i,c in enumerate(n['cells']):
    if c['cell_type']!='code': continue
    print(f"\n#### {i} {c['metadata'].get('tags','')}")
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',[]))+''.join(o.get('data',{}).get('text/plain',[])))
E
wc -c $TMPDIR/ex.txt; grep -n "min\]" $TMPDIR/ex.txt; sed -n '/#### 10 /,/#### 14/p' $TMPDIR/ex.txt; sed -n '/#### 23 /,/#### 35/p' $TMPDIR/ex.txt
```

```
80503 /tmp/claude-1001/ex.txt
188:[23.5 min] recordings processed: 15
208:[33.6 min] ICA comparisons: 9
320:[34.1 min] Arimo thinned (main)   Spearman rho of Jaccard and Wasserstein 0.583; ink of l 2707, m 6799, mean 4656 pixels
322:[34.4 min] Arimo thinned more     Spearman rho of Jaccard and Wasserstein 0.573; ink of l 2238, m 5537, mean 3795 pixels
324:[35.3 min] Arimo regular          Spearman rho of Jaccard and Wasserstein 0.593; ink of l 4004, m 10376, mean 7113 pixels
326:[35.8 min] Roboto Light           Spearman rho of Jaccard and Wasserstein 0.611; ink of l 2756, m 7429, mean 4992 pixels
328:[36.2 min] Open Sans Light        Spearman rho of Jaccard and Wasserstein 0.546; ink of l 2367, m 6358, mean 4366 pixels
477:[37.9 min]
634:[38.6 min]
706:[38.6 min]
710:[56.0 min]
871:[57.0 min]
#### 10 
[0;93m2026-12-29 21:37:29.431712518 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

[0;93m2026-12-29 21:37:35.545063496 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

[0;93m2026-12-29 21:37:39.733085212 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m

[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/#### 53 /,/#### 65/p' $TMPDIR/ex.txt | cut -c1-700; sed -n '/#### 68 /,/#### 77/p' $TMPDIR/ex.txt| cut -c1-400;  sed -n '/#### 83 /,/#### 101/p' $TMPDIR/ex.txt| cut -c1-500
```

```
#### 53 ['claim:fig5a-early-peak']
[37.9 min]
 bin      W      J     Wp     Jp   W_lo   W_hi   J_lo   J_hi        bf
  50 -0.030 -0.042 -0.007 -0.030 -0.050 -0.011 -0.061 -0.022     5.731
  60 -0.015 -0.035  0.007 -0.032 -0.034  0.005 -0.054 -0.015    25.195
  70  0.019 -0.022  0.040 -0.042 -0.000  0.039 -0.042 -0.002 19999.000
  80  0.061  0.006  0.071 -0.037  0.042  0.081 -0.014  0.026       inf
  90  0.125  0.053  0.116 -0.025  0.105  0.144  0.033  0.072       inf
 100  0.155  0.105  0.116  0.018  0.137  0.175  0.085  0.124       inf
 110  0.144  0.119  0.093  0.043  0.126  0.164  0.099  0.137    95.852
 120  0.103  0.072  0.076  0.014  0.084  0.123  0.053  0.092   424.532
 130  0.057  0.016  0.058 -0.021  0.037  0.077 -0.003  0.036  9999.000
 140  0.061  0.005  0.072 -0.038  0.042  0.081 -0.014  0.025       inf
 150  0.058  0.020  0.057 -0.018  0.039  0.078  0.000  0.040  3075.923
 160  0.046  0.022  0.040 -0.005  0.026  0.066  0.003  0.042    52.836
 170  0.032 -0.002  0.041 -0.026  0.012  0.052 -0.022  0.018   850.064
 180  0.038  0.000  0.046 -0.027  0.018  0.057 -0.019  0.020  2104.263
 190  0.034  0.016  0.030 -0.004  0.014  0.053 -0.003  0.036    14.860
 200  0.035  0.027  0.024  0.008  0.016  0.055  0.008  0.047     3.293
 210  0.056  0.052  0.032  0.023  0.037  0.076  0.033  0.072     1.845
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,720p transcripts/taylor-2025/verifier-1.md | cut -c1-1500
```

````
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

[... 262 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; grep -n "timeout\|minutes\|torch\|extra-index\|def " tools/entry.py | head -120; grep -ln "^torch" entries/*/requirements.in | head; which pdffonts pdftotext pdftoppm; python3 -c "import fitz" ; ls executed/taylor-2025/.venv/bin | head -30
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/taylor-2025; cat > $TMPDIR/tw.py <<'E'
import sys,time; sys.path.insert(0,'entries/taylor-2025')
import numpy as np, letter_models as M
if __name__=='__main__':
    p,w,t=M.FONTS["Arimo thinned (main)"]; d=M.font_bytes(p)
    pr=[M.PAIRS[k] for k in np.random.default_rng(0).choice(435,16,replace=False)]
    for px in (150,250):
        b=M.draw(d,px,w,t); jobs=[(b[i],b[j]) for i,j in pr]; t0=time.time(); r=M._pool(M._w_only,jobs,1); print(px,time.time()-t0, r[:4],flush=True)
E
OMP_NUM_THREADS=1 timeout 900 ../../executed/taylor-2025/.venv/bin/python $TMPDIR/tw.py
for u in https://download.pytorch.org/models/resnet50-0676ba61.pth https://download.pytorch.org/models/resnet50-19c8e357.pth https://download.pytorch.org/models/resnet50-11ad3fa6.pth https://s3.amazonaws.com/cornet-models/cornet_z-5c427c9c.pth; do curl -sI -m 30 $u | egrep -i "^HTTP|length"; done
```

**Agent calls Bash**

```bash
cat entries/{komori-2026,temmar-2025}/requirements.in; grep -n "torch" entries/{komori-2026,temmar-2025}/requirements.lock.txt | head; P=executed/taylor-2025/.venv/bin/python; ls executed/taylor-2025/.venv/lib/python3.13/site-packages | grep -i "pdf\|onnx\|torch"; uv run --no-project --with pypdf python - <<'E'
import pypdf
r=pypdf.PdfReader('paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf')
t='\n'.join(p.extract_text() for p in r.pages)
i=t.find('Supplementary Materials G'); 
import re
for m in re.finditer('ResNet|CORnet',t): pass
k=[m.start() for m in re.finditer('Supplementary Materials G|Feature Extraction',t)]
print(k); print(t[k[-1]-7000:k[-1]+4500])
E
grep -n -i "resnet" paper/10.1162-nol.a.19.txt | cut -c1-1800 | head -20
```

```
150 11.433229207992554 [38.88649495 43.35875587 25.30942422 17.56873465]
250 372.02218198776245 [64.36612886 72.5994146  42.33266548 29.65335279]
HTTP/2 301 
content-length: 0
HTTP/2 301 
content-length: 0
HTTP/2 301 
content-length: 0
HTTP/1.1 200 OK
Content-Length: 16576957
[... 1 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/tb.py <<'E'
import sys,time; sys.path.insert(0,'entries/taylor-2025')
import numpy as np, letter_models as M
def blk(x):
    a,b,k=x; dy,dx=M.peak_shift(a,b); oy,ox=min(dy,0),min(dx,0)
    H,W=max(a.shape[0],dy+b.shape[0])-oy,max(a.shape[1],dx+b.shape[1])-ox
    H,W=-(-H//k)*k,-(-W//k)*k
    A=np.zeros((H,W));B=np.zeros((H,W))
    A[-oy:-oy+a.shape[0],-ox:-ox+a.shape[1]]=a; B[dy-oy:dy-oy+b.shape[0],dx-ox:dx-ox+b.shape[1]]=b
    f=lambda z:z.reshape(H//k,k,W//k,k).sum((1,3))
    return k*M.wasserstein_images(f(A),f(B))
if __name__=='__main__':
    p,w,t=M.FONTS["Arimo thinned (main)"]; b=M.draw(M.font_bytes(p),250,w,t)
    pr=[M.PAIRS[k] for k in np.random.default_rng(0).choice(435,16,replace=False)]
    for k in (4,3,2):
        t0=time.time(); r=M._pool(blk,[(b[i],b[j],k) for i,j in pr],1); print(k,round(time.time()-t0,1), r[:4].round(3),flush=True)
E
(OMP_NUM_THREADS=1 timeout 300 executed/taylor-2025/.venv/bin/python $TMPDIR/tb.py) &
uv run --no-project --with pypdf python - <<'E' 
import pypdf
r=pypdf.PdfReader('paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf')
t='\n'.join(p.extract_text() for p in r.pages); open('/tmp/claude-1001/supp.txt','w').write(t)
i=t.find('Model Architectures'); 
import re
k=[m.start() for m in re.finditer('CORnet',t)]; print(len(t),k[:20]); print(t[k[0]-500:k[0]+7500])
E
curl -sIL -m 30 https://download.pytorch.org/models/resnet50-0676ba61.pth | egrep -i "^HTTP|length|location"; cat entries/{dimitriadis-2018,wajdan-2025,temmar-2025}/requirements.in; grep -n "^torch" entries/{dimitriadis-2018,wajdan-2025,temmar-2025}/requirements.lock.txt; ls executed/taylor-2025/.venv/lib*/python3*/site-packages | grep -i "onnx"; wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; grep -n "mean ink\|real vs stand\|size RDM rho\|ink rho" transcripts/taylor-2025/verifier-1.md | cut -c1-300; grep -n -i "ink\b\|Figure 8\|thin" transcripts/taylor-2025/author.md | cut -c1-420 | head -70
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf",
 "pages": "19-21"
}
```

Result: not kept, because it reads the paper's text.

```
Tue Dec 29 23:15:59 UTC 2026
109:Arial's metrics, with its strokes thinned by 0.0134 em on every side. That amount makes the mean ink per letter equal to that in
567:            print(k,'mean ink',round(np.mean([x.sum() for x in A])),'rho J-W own align',round(spearmanr(R[k][0],R[k][1])[0],4),'250-px align',round(spearmanr(R[k][0],R[k][2])[0],4),round(time.time()-t0))
568:    for i,n in enumerate(['J','W own align','W 250-px align']): print(n,'real vs stand-in rho',round(spearmanr(R['real'][i],R['standin'][i])[0],4))
570:    I,Jx=np.array(M.PAIRS).T; print('size RDM rho',spearmanr(*[np.abs(z[I]-z[Jx]) for z in sz.values()])[0], 'ink rho',np.corrcoef(*sz.values())[0,1])
60:# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
113:     failed, did not converge or had nothing to fit.
147:# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
916:Everything is read into memory from the snapshot's pinned addresses; nothing is written to disk.
1198:        """ICLabel probabilities (brain, muscle, eye blink, heart, line noise, channel noise, other)."""
1225:    """Components ICLabel calls anything but brain or other, with probability above 0.85."""
1405:        """ICLabel probabilities (brain, muscle, eye blink, heart, line noise, channel noise, other).
1437:                X = None                                             # "P" comes first; nothing later needs X
1625:def thin(path,ch,px,stem,axes=None,ss=8):
1634:    for e in [0,.012,.016,.018,.02]: rep(f'arimo erode {e}',[thin('arimo/Arimo[wght].ttf',c,250,e).sum() for c in LET])
1704:Arial's metrics, with its strokes thinned by 0.0134 em on every side. That amount makes the mean ink per letter equal to that in
1705:the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure while preparing). It
1728:# name: (file, weight axis, thinning in em)
1729:FONTS = {"Arimo thinned (main)": (ARIMO, 400, 0.0134), "Arim
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1545,1690p transcripts/taylor-2025/author.md | cut -c1-900
```

````
c=im[y0:y1,x0:x1]<100
cols=np.flatnonzero(c.mean(0)>.95);rows=np.flatnonzero(c.mean(1)>.95);print('axes cols',cols.min(),cols.max(),'rows',rows.min(),rows.max())
bot=rows.max();
# tick marks left of the axis
t=im[y0:y1,int((150+390)*k):int((150+397)*k)]<100;r=np.flatnonzero(t.mean(1)>.6);g=np.split(r,np.flatnonzero(np.diff(r)>1)+1);tick=[x.mean() for x in g];print('ticks',tick)
inner=c[:, cols.min()+8:cols.max()-8];top=np.array([np.flatnonzero(inner[20:,j]).min()+20 if inner[20:,j].any() else -1 for j in range(inner.shape[1])])
xs=np.flatnonzero(top<bot-20);w=(xs.max()-xs.min()+1)/30
v=[(tick[-1]-np.median(top[int(xs.min()+w*(i+.3)):int(xs.min()+w*(i+.7))]))/(tick[-1]-tick[0])*5000 for i in range(30)]
print([(l,int(q)) for l,q in zip('abcdefghijklmnopqrstuvwxyzäöüß',v)]);np.save('bars.npy',v)
E
python bars.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . v/bin/activate; python - <<'E'
p='entries/taylor-2025/letters_eeg.py';s=open(p).read()
[... 126 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/pg.py <<'E'
import pypdfium2 as p
d=p.PdfDocument('paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf'); print(len(d))
for i in range(len(d)):
    t=d[i].get_textpage().get_text_range()
    if 'Figure 8' in t: print(i, t[:200].replace('\n',' '))
import sys
for i in map(int,sys.argv[1:]): d[i].render(scale=2.2).to_pil().save(f'/tmp/claude-1001/p{i}.png')
E
uv run --no-project --with pypdfium2 --with pillow python $TMPDIR/pg.py 18 19 20; uv run --no-project --with pypdf python -c "
import pypdf
r=pypdf.PdfReader('paper/10.1162-nol.a.19.supp-nol-6-1-19-s001.pdf')
f=set()
for p in r.pages:
    for k,v in (p['/Resources'].get('/Font') or {}).items(): f.add(v.get_object().get('/BaseFont'))
print(f)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/light.py <<'E'
import sys,io,copy; sys.path.insert(0,'entries/taylor-2025')
import numpy as np, letter_models as M
from fontTools.ttLib import TTFont
from fontTools.varLib.iup import iup_delta
from PIL import ImageFont
from scipy.stats import spearmanr
V=np.array([5463,5883,4040,5883,5031,3163,6886,5044,2020,2909,4891,2376,6594,4371,4548,5883,5883,2541,4371,2986,4371,3329,6035,3964,4345,4142,6022,5120,4917,6238.])
def extrapolate(data,s):
    """weight axis run past its light end: default - s*(bold - default)"""
    f=TTFont(io.BytesIO(data)); g,gv=f['glyf'],f['gvar']; hm=f['hmtx'].metrics
    cm=f.getBestCmap(); names=set(); todo=[cm[ord(c)] for c in M.LETTERS]
    while todo:
        n=todo.pop()
        if n in names: continue
        names.add(n)
        if g[n].isComposite(): todo+=[c.glyphName for c in g[n].components]
    for n in names:
        co,ctl=g._getCoordinatesAndControls(n,hm); 
        ends=ctl.endPts if hasattr(ctl,'endPts') else ctl[1]
        tot=np.zeros((len(co),2))
        for v in gv.variations.get(n,[]):
            assert set(v.axes)=={'wght'},v.axes
            lo,pk,hi=v.axes['wght']
            if pk<=0: continue
            d=v.coordinates
            if None in d: d=iup_delta(d,co,list(ends)) if not g[n].isComposite() else [x or (0,0) for x in d]
            tot+=np.array(d,float)/pk if pk==1 else 0
        new=type(co)([tuple(p) for p in np.round(np.array(co)-s*tot).astype(int)])
        g._setCoordinates(n,new,hm)
    for t in ('fvar','gvar','avar','HVAR','MVAR','STAT','cvar','fpgm','prep','cvt '):
        if t in f: del f[t]
    for n in names: g[n].removeHinting() if hasattr(g[n],'removeHinting') else None
    b=io.BytesIO(); f.save(b); return b.getvalue()
def draw(data,px):
    f=ImageFont.truetype(io.BytesIO(data),px); out=[]
    from PIL import Image,ImageDraw
    for ch in M.LETTERS:
        l,t,r,b=f.getbbox(ch); im=Image.new("L",(r-l+8,b-t+8),0); ImageDraw.Draw(im).text((4-l,4-t),ch,255,font=f); out.append(M.crop(np.asarray(im)/255.))
    return out
def rep(n,a):
    s=np.array([x.sum() for x in a]); q=s/V; print(f"{n:22s} mean {s.mean():.0f} (fig {V.mean():.0f}) ratio {q.mean():.3f} spread {q.std()/q.mean()*100:.1f}% pearson {np.corrcoef(s,V)[0,1]:.4f} rho {spearmanr(s,V)[0]:.4f} l {s[11]:.0f} hxw a {a[0].shape} m {a[12].shape}", [(M.LETTERS[i],round(q[i]/q.mean(),2)) for i in np.argsort(-abs(q/q.mean()-1))[:4]])
    i,j=np.array(M.PAIRS).T; return s
if __name__=='__main__':
    d=M.font_bytes(M.ARIMO)
    rep('eroded',M.draw(d,250,400,.0134)); rep('Roboto L',M.draw(M.font_bytes(M.ROBOTO),250,300,0)); rep('OpenSans L',M.draw(M.font_bytes(M.OPENSANS),250,300,0))
    for s in (0,.3,.5,.55,.6,.65,.7): rep(f'extrap {s}',draw(extrapolate(d,s),250))
    from PIL import Image
    e=draw(extrapolate(d,.6),120); er=M.draw(d,120,400,.0134)
    C=np.zeros((420,2600)); x=0
    for a,b in zip(e,er):
        C[10:10+a.shape[0],x:x+a.shape[1]]=a; C[210:210+b.shape[0],x:x+b.shape[1]]=b; x+=max(a.shape[1],b.shape[1])+14
    Image.fromarray((C*255).astype('uint8')).save('/tmp/claude-1001/fonts.png'); print(x)
E
executed/taylor-2025/.venv/bin/python $TMPDIR/light.py
```

```
eroded                 mean 4656 (fig 4642) ratio 1.007 spread 5.5% pearson 0.9860 rho 0.9820 l 2707 hxw a (132, 123) m (129, 170) [('l', np.float64(1.13)), ('x', np.float64(0.9)), ('z', np.float64(0.91)), ('v', np.float64(1.09))]
Roboto L               mean 4992 (fig 4642) ratio 1.080 spread 3.8% pearson 0.9927 rho 0.9895 l 2756 hxw a (138, 107) m (135, 186) [('f', np.float64(1.1)), ('l', np.float64(1.07)), ('g', np.float64(0.94)), ('a', np.float64(0.95))]
OpenSans L             mean 4366 (fig 4642) ratio 0.942 spread 6.7% pearson 0.9735 rho 0.9806 l 2367 hxw a (140, 101) m (137, 180) [('c', np.float64(0.81)), ('s', np.float64(0.87)), ('z', np.float64(0.88)), ('a', np.float64(0.89))]
extrap 0               mean 7113 (fig 4642) ratio 1.539 spread 4.5% pearson 0.9913 rho 0.9900 l 4004 hxw a (138, 129) m (135, 176) [('l', np.float64(1.09)), ('v', np.float64(1.09)), ('i', np.float64(1.09)), ('c', np.float64(0.91))]
extrap 0.3             mean 6063 (fig 4642) ratio 1.308 spread 3.3% pearson 0.9949 rho 0.9940 l 3276 hxw a (137, 127) m (136, 171) [('v', np.float64(1.08)), ('c', np.float64(0.93)), ('z', np.float64(0.94)), ('l', np.float64(1.05))]
extrap 0.5             mean 5429 (fig 4642) ratio 1.169 spread 3.4% pearson 0.9942 rho 0.9944 l 2912 hxw a (137, 126) m (136, 168) [('c', np.float64(0.92)), ('e', np.float64(1.07)), ('x', np.float64(0.93)), ('v', np.float64(1.05))]
extrap 0.55            mean 5228 (fig 4642) ratio 1.124 spread 3.2% pearson 0.9941 rho 0.9958 l 2730 hxw a (138, 126) m (136, 167) [('e', np.float64(1.08)), ('x', np.float64(0.93)), ('c', np.float64(0.94)), ('v', np.float64(1.06))]
extrap 0.6             mean 5099 (fig 4642) ratio 1.098 spread 3.7% pearson 0.9932 rho 0.9958 l 2730 hxw a (137, 126) m (135, 167) [('x', np.float64(0.91)), ('e', np.float64(1.08)), ('c', np.float64(0.92)), ('r', np.float64(0.94))]
extrap 0.65            mean 4917 (fig 4642) ratio 1.056 spread 3.8% pearson 0.9925 rho 0.9949 l 2548 hxw a (137, 126) m (136, 166) [('e', np.float
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > fine.py <<'E'
from light import *
d=M.font_bytes(M.ARIMO)
for s in (.68,.7,.71,.72,.73,.74,.75,.76): rep(f'extrap {s}',draw(extrapolate(d,s),250))
from PIL import Image
e=draw(extrapolate(d,.73),120); er=M.draw(d,120,400,.0134)
C=np.zeros((2*330,1000)); 
for r in range(2):
    x=5
    for a,b in list(zip(e,er))[r*15:(r+1)*15]:
        C[r*330+5:r*330+5+a.shape[0],x:x+a.shape[1]]=a; C[r*330+165:r*330+165+b.shape[0],x:x+b.shape[1]]=b; x+=max(a.shape[1],b.shape[1])+8
Image.fromarray((C*255).astype('uint8')).save('fonts.png')
E
executed/taylor-2025/.venv/bin/python fine.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fonts.png"
}
```

```
extrap 0.68            mean 4830 (fig 4642) ratio 1.038 spread 4.1% pearson 0.9913 rho 0.9953 l 2548 hxw a (137, 125) m (136, 165) [('e', np.float64(1.12)), ('x', np.float64(0.91)), ('c', np.float64(0.92)), ('r', np.float64(0.93))]
extrap 0.7             mean 4746 (fig 4642) ratio 1.018 spread 4.2% pearson 0.9918 rho 0.9953 l 2554 hxw a (137, 125) m (136, 165) [('e', np.float64(1.11)), ('x', np.float64(0.91)), ('c', np.float64(0.93)), ('r', np.float64(0.93))]
extrap 0.71            mean 4692 (fig 4642) ratio 1.005 spread 4.2% pearson 0.9913 rho 0.9942 l 2366 hxw a (138, 125) m (136, 165) [('e', np.float64(1.13)), ('x', np.float64(0.91)), ('a', np.float64(1.07)), ('ä', np.float64(1.06))]
extrap 0.72            mean 4684 (fig 4642) ratio 1.005 spread 4.2% pearson 0.9914 rho 0.9920 l 2512 hxw a (138, 125) m (136, 165) [('e', np.float64(1.11)), ('x', np.float64(0.91)), ('a', np.float64(1.07)), ('c', np.float64(0.93))]
extrap 0.73            mean 4654 (fig 4642) ratio 0.998 spread 4.2% pearson 0.9914 rho 0.9942 l 2489 hxw a (138, 125) m (136, 165) [('e', np.float64(1.11)), ('x', np.float64(0.9)), ('r', np.float64(0.93)), ('c', np.float64(0.94))]
extrap 0.74            mean 4628 (fig 4642) ratio 0.993 spread 4.2% pearson 0.9912 rho 0.9938 l 2466 hxw a (138, 125) m (136, 165) [('e', np.float64(1.11)), ('x', np.float64(0.9)), ('r', np.float64(0.93)), ('a', np.float64(1.07))]
extrap 0.75            mean 4587 (fig 4642) ratio 0.984 spread 4.3% pearson 0.9904 rho 0.9953 l 2366 hxw a (138, 125) m (136, 165) [('e', np.float64(1.12)), ('x', np.float64(0.9)), ('c', np.float64(0.92)), ('r', np.float64(0.93))]
extrap 0.76            mean 4540 (fig 4642) ratio 0.975 spread 4.4% pearson 0.9896 rho 0.9935 l 2400 hxw a (138, 125) m (136, 164) [('e', np.float64(1.13)), ('x', np.float64(0.9)), ('c', np.float64(0.92)), ('r', np.float64(0.93))]
Tue Dec 29 23:16:39 UTC 2026
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed1.py <<'E'
p='entries/taylor-2025/letter_models.py'; s=open(p).read()
a=s.index('THE FONT IS A STAND-IN.'); b=s.index('Assumption on the optimiser (G)')
s=s[:a]+'''THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request from the machines of both author runs (HTTP 403), and is not free. The main stand-in is Arimo, an open font
drawn to Arial's metrics, made lighter along its own weight axis: each outline point is moved from the regular weight by
0.73 of the step from bold to regular, continued in the same direction (`lighten`). The amount makes the mean ink per
letter equal to that in the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure
while preparing). This replaces the first round's stand-in, Arimo with its strokes eroded by 0.0134 em on every side, which
also shortened the letters. Over the 30 letters the ink of the lightened font agrees better with the figure (rank
correlation 0.99 against 0.98; spread of the ratio 4.2% against 5.5%). It was chosen on those numbers alone, before it was
compared with neural data. The other fonts are shown as variants.

'''+s[b:]
s=s.replace('''at the cross-correlation peak). The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
"""''','''at the cross-correlation peak). The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
The default position is always allowed, so the smaller of the distance found and the default distance is kept.
"""''')
a=s.index('# name: (file, weight axis'); b=s.index('VARIANTS = [')
s=s[:a]+'''# name: (file, weight axis, how it is made lighter, amount)
MAIN = "Arimo lightened (main)"
FONTS = {MAIN: (ARIMO, 400, "axis", 0.73), "Arimo eroded": (ARIMO, 400, "erode", 0.0134),
         "Arimo regular": (ARIMO, 400, "", 0.0), "Roboto Light": (ROBOTO, 300, "", 0.0),
         "Open Sans Light": (OPENSANS, 300, "", 0.0)}
'''+s[b:]
a=s.index('def draw(data, px, weight, thin):'); b=s.index('# ---------------------------------------------------------------- Jaccard')
s=s[:a]+'''def lighten(data, amount):
    """A static font whose outlines are regular - amount x (bold - regular), from the font's own variation table."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.iup import iup_delta
    f = TTFont(io.BytesIO(data))
    g, metrics, cmap = f["glyf"], f["hmtx"].metrics, f.getBestCmap()
    todo, names = [cmap[ord(c)] for c in LETTERS], set()
    while todo:                                                     # the letters and the parts of the accented ones
        n = todo.pop()
        if n not in names:
            names.add(n)
            todo += [c.glyphName for c in g[n].components] if g[n].isComposite() else []
    for n in names:
        xy, ctl = g._getCoordinatesAndControls(n, metrics)
        step = np.zeros((len(xy), 2))
        for v in f["gvar"].variations.get(n, []):
            assert v.axes == {"wght": (0, 1.0, 1.0)}, v.axes        # one master at the bold end
            d = v.coordinates
            if None in d:
                d = [x or (0, 0) for x in d] if g[n].isComposite() else iup_delta(d, xy, list(ctl.endPts))
            step += np.array(d, float)
        g._setCoordinates(n, type(xy)([tuple(q) for q in np.round(np.array(xy) - amount * step).astype(int)]), metrics)
        g[n].removeHinting()
    for t in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar", "fpgm", "prep", "cvt "):
        if t in f:
            del f[t]
    out = io.BytesIO()
    f.save(out)
    return out.getvalue()


def draw(name, px, canvas=None):
    """The 30 letters of a font of FONTS, white on black, 0 to 1, cropped. `px` is the font size (M: 250, G: 75)."""
    path, weight, how, amount = FONTS[name]
    data = font_bytes(path)
    if how == "axis":
        data = lighten(data, amount)
    thin = amount if how == "erode" else 0
    ss = 8 if thin else 1
    f = ImageFont.truetype(io.BytesIO(data), px * ss)
    if how != "axis":
        f.set_variation_by_axes([weight if b"eight" in a["name"] else a["default"] for a in f.get_variation_axes()])
    out = []
    for ch in LETTERS:
        l, t, r, b = f.getbbox(ch)
        im = Image.new("L", (r - l + 8, b - t + 8), 0)
        ImageDraw.Draw(im).text((4 - l, 4 - t), ch, 255, font=f)
        a = np.asarray(im) / 255.0
        if thin:                                                    # erode at 8 times the size, then average down
            a = distance_transform_edt(a > 0.5) > thin * px * ss
            H, W = (-(-s // ss) * ss for s in a.shape)
            z = np.zeros((H, W))
            z[:a.shape[0], :a.shape[1]] = a
            a = z.reshape(H // ss, ss, W // ss, ss).mean((1, 3))
        out.append(crop(a))
    return out


'''+s[b:]
s=s.replace("def draw(name, px, canvas=None):","def draw(name, px):")
s=s.replace('''        w = warp(a, th, np.exp(ls))
''','''        w = warp(a, th, np.exp(ls))
        if topleft:
            w = crop(np.where(w > 0.02, w, 0))                      # the canvas has a margin, the letter must touch the corner
''')
s=s.replace('''    best = min(vals)
    step''','''    best = min(vals + ([] if tra else [jaccard_default(a, b, topleft)]))   # the default position is allowed
    step''')
s=s.replace('''    d, x = min(out, key=lambda t: t[0])
    return d,''','''    d, x = min(out, key=lambda t: t[0])
    d0 = wasserstein_images(a, b)                                    # the default position is allowed
    if d0 < d:
        return d0, 0.0
    return d,''')
a=s.index('def planned_pair(a, b):'); b=s.index('def variant_pair(')
s=s[:a]+'''def wasserstein_blocks(a, b, k):
    """M: Wasserstein distance of a pair drawn and aligned at full size, with the mass of each k x k block of pixels put at
    the block's centre before the exact transport is solved. In pixels of the full size. No mass moves more than
    0.71 (k - 1) pixels when the blocks are formed, so the result is within twice that of the distance at full size; the
    notebook ica_and_distance_checks.ipynb compares it with the exact solution."""
    dy, dx = peak_shift(a, b)
    if k == 1:
        return wasserstein_images(a, b, dy, dx)
    oy, ox = min(dy, 0), min(dx, 0)
    H, W = max(a.shape[0], dy + b.shape[0]) - oy, max(a.shape[1], dx + b.shape[1]) - ox
    H, W = -(-H // k) * k, -(-W // k) * k
    A, B = np.zeros((H, W)), np.zeros((H, W))
    A[-oy:-oy + a.shape[0], -ox:-ox + a.shape[1]] = a
    B[dy - oy:dy - oy + b.shape[0], dx - ox:dx - ox + b.shape[1]] = b
    f = lambda z: z.reshape(H // k, k, W // k, k).sum((1, 3))
    return k * wasserstein_images(f(A), f(B))


'''+s[b:]
a=s.index('# ---------------------------------------------------------------- all pairs, in parallel')
s=s[:a]+'''# ---------------------------------------------------------------- all pairs, in parallel
def _planned(x):
    return jaccard_aligned(x[0], x[1]), wasserstein_blocks(*x)


def _w_only(x):
    return wasserstein_blocks(*x)


def _variant(x):
    return variant_pair(*x)


def _pool(fn, jobs, chunk=4):
    import multiprocessing as mp
    import os
    os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
    with mp.get_context("spawn").Pool(4) as pool:
        return np.array(pool.map(fn, jobs, chunksize=chunk))


def planned_rdms(name, k=2, px=250):
    """Jaccard and Wasserstein distance of the 435 pairs at the paper's 250 pixels (blocks of k pixels for the second), and
    the ink of the letters."""
    a = draw(name, px)
    return _pool(_planned, [(a[i], a[j], k) for i, j in PAIRS]).T, np.array([x.sum() for x in a])


def wasserstein_at(name, px, pairs, k=1):
    b = draw(name, px)
    return _pool(_w_only, [(b[i], b[j], k) for i, j in pairs], 1)


def variant_rdms(name, px=75):
    """All columns of VARIANT_COLUMNS for the 435 pairs at 75 pixels (G)."""
    a, s = draw(name, px), draw(name, 30)
    return _pool(_variant, [(a[i], a[j], (s[i], s[j])) for i, j in PAIRS])
'''
open(p,'w').write(s)
E
python3 $TMPDIR/ed1.py
cat > $TMPDIR/tv.py <<'E'
import sys,time; sys.path.insert(0,'entries/taylor-2025')
import numpy as np, letter_models as M
if __name__=='__main__':
    k=np.random.default_rng(1).choice(435,24,replace=False)
    for px in (50,75):
        a,s=M.draw(M.MAIN,px),M.draw(M.MAIN,30); t=time.time()
        r=M._pool(M._variant,[(a[i],a[j],(s[i],s[j])) for i,j in [M.PAIRS[q] for q in k]],1); print(px,'est min for 435',(time.time()-t)/24*435/60,flush=True)
        c=M.VARIANT_COLUMNS
        print({v:int((r[:,c.index(v)]>r[:,c.index(v.split()[0]+' -')]+1e-9).sum()) for v in c if v.split()[0] in('J','Jtl','W') and v.split()[-1]!='swapped'})
        R=r if px==50 else R
    from scipy.stats import spearmanr
    print([(n,round(spearmanr(R[:,q],r[:,q])[0],3)) for q,n in enumerate(c)])
E
time executed/taylor-2025/.venv/bin/python $TMPDIR/tv.py
```

**Agent calls Bash**

```bash
grep -n "blocked" tools/entry.py | head -20; python3 - <<'E'
import json,yaml,glob
for f in glob.glob('schema*/*attempt*')+glob.glob('schemas/*attempt*'): 
    s=open(f).read(); print(f,len(s)); i=s.find('verifications'); print(s[i:i+4500])
E
ls questions | head -3; grep -ln "verifications" attempts/*.yaml | head -3; python3 - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml'))[:60]:
    d=yaml.safe_load(open(f)); v=d.get('verifications')
    if v and d['provenance']['agent']['protocol']=='pilot-20':
        print(f); print(yaml.safe_dump(v[0],width=140)[:2500]); break
E
```

```
50 est min for 435 7.6643459002176915
{'J -': 0, 'J R': 0, 'J S': 0, 'J T': 0, 'J RS': 0, 'J RT': 0, 'J ST': 0, 'J RST': 0, 'Jtl -': 0, 'Jtl R': 0, 'Jtl S': 0, 'Jtl T': 0, 'Jtl RS': 0, 'Jtl RT': 0, 'Jtl ST': 0, 'Jtl RST': 0, 'W -': 0, 'W R': 0, 'W S': 0, 'W T': 0, 'W RS': 0, 'W RT': 0, 'W ST': 0, 'W RST': 0}
75 est min for 435 23.9129590416948
{'J -': 0, 'J R': 0, 'J S': 0, 'J T': 0, 'J RS': 0, 'J RT': 0, 'J ST': 0, 'J RST': 0, 'Jtl -': 0, 'Jtl R': 0, 'Jtl S': 0, 'Jtl T': 0, 'Jtl RS': 0, 'Jtl RT': 0, 'Jtl ST': 0, 'Jtl RST': 0, 'W -': 0, 'W R': 0, 'W S': 0, 'W T': 0, 'W RS': 0, 'W RT': 0, 'W ST': 0, 'W RST': 0}
[('J -', np.float64(0.986)), ('J R', np.float64(0.963)), ('J S', np.float64(0.998)), ('J T', np.float64(0.992)), ('J RS', np.float64(0.976)), ('J RT', np.float64(0.982)), ('J ST', np.float64(0.991)), ('J RST', np.float64(0.943)), ('Jtl -', np.float64(0.971)), ('Jtl R', np.float64(0.977)), ('Jtl S', np.float64(0.966)), ('Jtl T', np.float64(0.992)), ('Jtl RS', np.float64(0.944)), ('Jtl RT', np.float64(0.982)), ('Jtl ST', np.float64(0.991)), ('Jtl RST', np.float64(0.943)), ('W -', np.float64(0.978)), ('W R', np.float64(0.987)), ('W S', np.float64(0.983)), ('W T', np.float64(0.976)), ('W RS', np.float64(0.989)), ('W RT', np.float64(0.995)), ('W ST', np.float64(0.996)), ('W RST', np.float64(0.977)), ('W S swapped', np.float64(0.978)), ('shift', np.float64(0.97)), ('G-W', np.float64(0.947))]

real	1m46.803s
user	6m36.432s
sys	0m8.378s
```

```
325:                report.error(where, f"claim {claim!r} has no outcome; give every claim one, blocked included")
430:            # A claim on data in another archive names where they are, so it is never blocked for missing data,
434:                if outcome.get("blocked_by") == "data_missing":
438:                if outcome.get("outcome") != "blocked" and not attempt.get("inputs"):
441:            if outcome.get("blocked_by") == "dataset_missing" and not attempt.get("missing_datasets"):
442:                report.error(where, f"claim {outcome.get('claim')!r} is blocked for a missing dataset; list the "
454:            # A claim that was tested names the notebook that tested it. One whose outcome changed from blocked
457:            if outcome.get("outcome") != "blocked" and not notebook:
schemas/attempt.schema.json 27855
verifications": {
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
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
p='entries/taylor-2025/letters_eeg.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''    """Extended infomax on whitened data (samples x components). Returns the unmixing matrix and the passes."""''',
'''    """Extended infomax on whitened data (samples x components). Returns the unmixing matrix, the passes, and for each pass
    since the last restart the relative change of the weights and the learning rate."""''')
r("    while step < max_iter:\n","    trace = []\n    while step < max_iter:\n")
r("            lr *= 0.9\n            if lr < 1e-10:","            trace = []\n            lr *= 0.9\n            if lr < 1e-10:")
r("        c = d @ d\n        ang = 0.0\n","        c = d @ d\n        trace.append((math.sqrt(c / (old.ravel() @ old.ravel())), lr))\n        ang = 0.0\n")
r("    return W.T, step\n","    return W.T, step, np.array(trace)\n")
r("        W, self.steps = infomax(D, seed)\n","        if own_mne:                                                 # MNE's own code, for comparison with the compiled one\n            from mne.preprocessing import infomax as mne_infomax\n            W, self.steps = mne_infomax(D.astype(\"f8\"), extended=True, random_state=seed, max_iter=500, return_n_iter=True)\n            self.trace = np.zeros((1, 2))\n        else:\n            W, self.steps, self.trace = infomax(D, seed)\n")
r("def __init__(self, X, keep, n_components=32, seed=97):","def __init__(self, X, keep, n_components=32, seed=97, own_mne=False):")
r("def artefacts(p):","CLASSES = [\"brain\", \"muscle\", \"eye blink\", \"heart\", \"line noise\", \"channel noise\", \"other\"]\n\n\ndef artefacts(p):")
r('''    worst = ((ptp < FLAT) | (ptp > NOISY)).mean(0).max()
''','''    worst = ((ptp < FLAT) | (ptp > NOISY)).mean(0).max()
    dropped = [dict(trial=int(t), letter=trials["stimulus"][t], response=bool(drops["a"][t]), response_b=bool(drops["b"][t]),
                    channels=int(((ptp[t] < FLAT) | (ptp[t] > NOISY)).sum()), worst_channel=int(ptp[t].argmax()),
                    peak_to_peak=float(ptp[t].max()), flattest=float(ptp[t].min())) for t in np.flatnonzero(drops["a"] | drops["b"] | amp)]
''')
r("    return out, worst\n","    return out, worst, dropped\n")
r("            out, worst = average(A, M, trials, drops)\n","            out, worst, dropped = average(A, M, trials, drops)\n")
r("removed=bad.tolist(), prob=p, steps=dec.steps,","removed=bad.tolist(), prob=p, steps=dec.steps, dropped=dropped,")
r('''    return {"a": ((d''','''    return {"a": ((d''')
r('''        drops = response_drop(trials, ev)
        res =''','''        drops = response_drop(trials, ev)
        keys = ev["sample"][ev.trial_type == "keypress"].values
        near = [min((k - s - ONSET_DELAY for k in keys), key=abs, default=np.nan) for s in trials["sample"].values]
        res =''')
r("trials=len(trials), out={})","trials=len(trials), nearest_key=near, out={})")
r('def ica_report(files, sub, n_components, hi, source="raw", mask="P", seed=97):','def ica_report(files, sub, n_components, hi, source="raw", mask="P", seed=97, own_mne=False):')
r("dec = Decomposition(B, keep, n_components, seed)","dec = Decomposition(B, keep, n_components, seed, own_mne)")
r("            ratio = dec.eig[0] / dec.eig[n_components - 1]\n","            extra = dict(maps=dec.mix, eig=dec.eig, singular=np.linalg.svd(dec.unmix, compute_uv=False), trace=dec.trace)\n")
r("p, expl, steps, M, ratio = _mne_fit(","p, expl, steps, M, extra = _mne_fit(")
r("ratio=float(ratio), removed=","own_mne=own_mne, names=names, seconds=time.time() - t0, **extra, removed=")
r('''    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, _NoLock())''','''    t0 = time.time()
    with threadpool_limits(1):
        ev, names, bads, X = prepare(files, sub, _NoLock())''')
r("FROZEN = 60   # passes after the last restart at which the 64-component fit is stopped: the weights no longer move","FROZEN = 60   # passes after the last restart at which the 64-component fit is stopped; the notebook shows the weight change")
r('''        W, k = infomax(np.ascontiguousarray(data, "f4"), seed, FROZEN)
        steps.append(k)''','''        W, k, trace = infomax(np.ascontiguousarray(data, "f4"), seed, FROZEN)
        steps.append((k, trace))''')
r("    return p, 1 - a / b, steps[-1], apply(exclude=artefacts(p).tolist()), ev[0] / ev[n_components - 1]\n",'''    unmix = ica.unmixing_matrix_
    extra = dict(maps=ica.get_components(), eig=ev, singular=np.linalg.svd(unmix, compute_uv=False), trace=steps[-1][1],
                 mixing_norm=float(np.linalg.norm(ica.mixing_matrix_)), identity_error=float(np.abs(ica.mixing_matrix_ @ unmix - np.eye(len(unmix))).max()))
    return p, 1 - a / b, steps[-1][0], apply(exclude=artefacts(p).tolist()), extra
''')
open(p,'w').write(s)
p='entries/taylor-2025/rsa_stats.py'; s=open(p).read()
r("def neural_rdm(erp, channels, t0, t1, v1=False, v2=False):","def neural_rdm(erp, channels, t0, t1, v1=False, v2=False, shift=0):")
r("samples t0 to t1 - 1 ms (erp starts at -200 ms).\"\"\"","samples t0 to t1 - 1 ms (erp starts at -200 ms).\n    `shift` moves the window by whole samples (T: the code's bins start one sample later).\"\"\"")
r("t0 + 200:t1 + 200]","t0 + 200 + shift:t1 + 200 + shift]")
open(p,'w').write(s)
E
python3 $TMPDIR/ed2.py && grep -n "ratio\|old = W" entries/taylor-2025/letters_eeg.py
grep -n "def _pinv\|pinv" executed/taylor-2025/.venv/lib/python3*/site-packages/mne/preprocessing/ica.py | head
cat > $TMPDIR/cache.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/taylor-2025')
import os
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
import letters_eeg as L
if __name__=='__main__':
    t=time.time(); files=L.list_files(); which=sys.argv[1]
    if which=='sub': tasks=[("process",dict(sub=s)) for s in (1,12)]
    if which=='all': tasks=[("process",dict(sub=s)) for s in range(1,17) if s!=5]
    if which=='ica':
        q=lambda n,h,src="raw",m="P",seed=97,own=False: ("ica",dict(sub=12,n_components=n,hi=h,source=src,mask=m,seed=seed,own_mne=own))
        tasks=[q(32,100,own=True),q(64,100),q(64,100,m="V6")]+[q(32,h,a,m) for a,m in (("raw","P"),("0.1-40","P"),("raw","V6")) for h in (100,40)]+[q(32,h,seed=97+k) for k in (1000,2000,3000,4000) for h in (100,40)]
    r=L.run_tasks(files,tasks,workers=int(sys.argv[2])); pickle.dump(r,open(f'/tmp/claude-1001/{which}.pkl','wb')); print(which,len(r),(time.time()-t)/60,'min')
E
date -u; executed/taylor-2025/.venv/bin/python $TMPDIR/cache.py sub 2 2>&1 | grep -v pci; date -u
```

```
232:        old = W.copy()
285:        """MNE's get_explained_variance_ratio for all components together, on X."""
350:        keep[a:a + int(round(e["duration"] * FS))] = False
83:    pinv,
1033:        stable = norms / norms[0] > 1e-6  # to be stable during pinv
1053:        self.mixing_matrix_ = pinv(self.unmixing_matrix_)
2440:            data = np.linalg.pinv(self.pre_whitener_, rcond=1e-14) @ data
3575:    #     eeg.icawinv == pinv(eeg.icaweights @ eeg.icasphere)
3580:    use_check = pinv(eeg.icawinv)
Tue Dec 29 23:19:59 UTC 2026
sub 2 4.02554692029953 min
Tue Dec 29 23:24:02 UTC 2026
```

**Agent calls Bash**

```bash
sed -i "s/range(1,17) if s!=5/range(1,17) if s not in (5,1,12)/" $TMPDIR/cache.py; date -u; executed/taylor-2025/.venv/bin/python $TMPDIR/cache.py all 4 2>&1 | grep -v pci; date -u; curl -s -o /dev/null -w "%{http_code}\n" https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/raw/master/Arial-Lgt.ttf
```

Result: the fetched text is not kept.

**Agent**

Preprocessing is cached. The remaining expensive inputs are the geometric variants of the new main font and the new ICA fits. I'm running them side by side because the memory allows it.

**Agent calls Bash**

```bash
cat > $TMPDIR/var.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/taylor-2025')
import letter_models as M
if __name__=='__main__':
    t=time.time(); pl={}
    for f in M.FONTS: pl[f]=M.planned_rdms(f,2 if f==M.MAIN else 3); print(f,(time.time()-t)/60,flush=True)
    pickle.dump(pl,open('/tmp/claude-1001/planned.pkl','wb'))
    V=M.variant_rdms(M.MAIN); pickle.dump(V,open('/tmp/claude-1001/variants.pkl','wb')); print('variants',(time.time()-t)/60,flush=True)
E
sed -i 's/tasks=\[q(32,100,own=True).*$/tasks=[q(32,100,own=True),q(64,100),q(64,100,m="V6"),q(32,100),q(32,40)]/' $TMPDIR/cache.py
P=executed/taylor-2025/.venv/bin/python; date -u
($P $TMPDIR/cache.py ica 3 2>&1 | grep -v pci) & ($P $TMPDIR/var.py) & wait; date -u
```

```
Tue Dec 29 23:48:43 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/cache.py", line 12, in <module>
    r=L.run_tasks(files,tasks,workers=int(sys.argv[2])); pickle.dump(r,open(f'/tmp/claude-1001/{which}.pkl','wb')); print(which,len(r),(time.time()-t)/60,'min')
  File "entries/taylor-2025/letters_eeg.py", line 533, in run_tasks
    return list(pool.map(_task, [(k, files, kw) for k, kw in tasks]))
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 621, in _chain_from_iterable_of_lists
    for element in iterable:
                   ^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/taylor-2025/networks.py <<'E'
"""Layer activations of the two ImageNet-trained networks of Taylor et al. (2025), Supplement G: ResNet-50 1.5
(torchvision's IMAGENET1K_V2 weights) and CORnet-Z (the weights at the address the supplement gives). The four networks the
authors trained on letters are not public outside their GIN repository's RDMs, which refused access.

As in Supplement G: each letter at the centre of a 224 x 224 image, equal colour channels, normalised with the ImageNet mean
and standard deviation; activations of the 16 residual blocks and of V1, V2, V4 and IT; 1 minus Pearson correlation. The
layers are written out here from the published architectures. The files are read into memory and checked against the hash that
their names carry.
"""
import hashlib
import io

import numpy as np
import requests

RESNET = "https://download.pytorch.org/models/resnet50-11ad3fa6.pth"
CORNET = "https://s3.amazonaws.com/cornet-models/cornet_z-5c427c9c.pth"
I, J = np.array([(i, j) for i in range(30) for j in range(i)]).T


def weights(url):
    import torch
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    assert hashlib.sha256(r.content).hexdigest().startswith(url.split("-")[-1][:8])
    d = torch.load(io.BytesIO(r.content), map_location="cpu", weights_only=True)
    return {k.removeprefix("module."): v for k, v in d.get("state_dict", d).items()}


def images(letters):
    import torch
    x = np.zeros((len(letters), 224, 224), "f4")
    for k, a in enumerate(letters):
        y0, x0 = (224 - a.shape[0]) // 2, (224 - a.shape[1]) // 2
        x[k, y0:y0 + a.shape[0], x0:x0 + a.shape[1]] = a
    x = torch.from_numpy(x)[:, None].repeat(1, 3, 1, 1)
    mean, sd = torch.tensor([0.485, 0.456, 0.406]), torch.tensor([0.229, 0.224, 0.225])
    return (x - mean[:, None, None]) / sd[:, None, None]


def resnet50(w, x):
    import torch.nn.functional as F
    bn = lambda y, n: F.batch_norm(y, w[n + ".running_mean"], w[n + ".running_var"], w[n + ".weight"], w[n + ".bias"])
    y = F.max_pool2d(F.relu(bn(F.conv2d(x, w["conv1.weight"], stride=2, padding=3), "bn1")), 3, 2, 1)
    out = {}
    for layer, blocks in enumerate((3, 4, 6, 3), 1):
        for b in range(blocks):
            n, s = f"layer{layer}.{b}.", 2 if layer > 1 and b == 0 else 1
            z = F.relu(bn(F.conv2d(y, w[n + "conv1.weight"]), n + "bn1"))
            z = F.relu(bn(F.conv2d(z, w[n + "conv2.weight"], stride=s, padding=1), n + "bn2"))   # version 1.5: stride here
            z = bn(F.conv2d(z, w[n + "conv3.weight"]), n + "bn3")
            if b == 0:
                y = bn(F.conv2d(y, w[n + "downsample.0.weight"], stride=s), n + "downsample.1")
            y = F.relu(y + z)
            out[f"{layer}.{b}"] = y
    out["fc"] = F.linear(y.mean((2, 3)), w["fc.weight"], w["fc.bias"])
    return out


def cornet_z(w, x):
    import torch.nn.functional as F
    out = {}
    for area, k, s in (("V1", 7, 2), ("V2", 3, 1), ("V4", 3, 1), ("IT", 3, 1)):
        x = F.max_pool2d(F.relu(F.conv2d(x, w[area + ".conv.weight"], w[area + ".conv.bias"], stride=s, padding=k // 2)), 3, 2, 1)
        out[area] = x
    return out


def layer_rdms(letters):
    """{network: {layer: 435 correlation distances}}"""
    import torch
    torch.set_num_threads(1)
    out = {}
    with torch.no_grad():
        x = images(letters)
        for name, url, net in (("ResNet-50", RESNET, resnet50), ("CORnet-Z", CORNET, cornet_z)):
            acts = net(weights(url), x)
            acts.pop("fc", None)
            out[name] = {k: 1 - np.corrcoef(v.reshape(30, -1).numpy().astype("f8"))[I, J] for k, v in acts.items()}
    return out
E
cat >> entries/taylor-2025/requirements.in <<'E'
fonttools
torch @ https://download.pytorch.org/whl/cpu/torch-2.16.0%2Bcpu-cp313-cp313-manylinux_2_28_x86_64.whl
E
time python tools/entry.py lock entries/taylor-2025 2>&1 | tail -5; git diff --stat; grep -n "^torch\|^numpy\|^mne\|^fonttools" entries/taylor-2025/requirements.lock.txt
uv venv -q $TMPDIR/dv --python 3.13 && uv pip install -q --python $TMPDIR/dv/bin/python --require-hashes -r entries/taylor-2025/requirements.lock.txt 2>&1 | tail -3
cat > $TMPDIR/tn.py <<'E'
import sys; sys.path.insert(0,'entries/taylor-2025')
import networks as Q, letter_models as M, pickle, time
t=time.time(); r=Q.layer_rdms(M.draw(M.MAIN,250)); print(time.time()-t); pickle.dump(r,open('/tmp/claude-1001/nets.pkl','wb')); print({k:list(v) for k,v in r.items()}, [ (k,round(float(x.mean()),3)) for v in r.values() for k,x in v.items()])
E
$TMPDIR/dv/bin/python $TMPDIR/tn.py; date -u
```

```
wrote taylor-2025/requirements.lock.txt (Python 3.13, with hashes)

real	0m3.506s
user	0m2.779s
sys	0m1.217s
 entries/taylor-2025/letter_models.py      | 120 ++++++++++++++++++++++--------
 entries/taylor-2025/letters_eeg.py        |  55 +++++++++-----
 entries/taylor-2025/requirements.in       |   2 +
 entries/taylor-2025/requirements.lock.txt |  39 +++++++++-
 entries/taylor-2025/rsa_stats.py          |   7 +-
 tools/runner/chain.sh                     |   9 ++-
 6 files changed, 174 insertions(+), 58 deletions(-)
342:fonttools==4.69.1 \
820:mne==1.13.2 \
826:mne-icalabel==0.10.0 \
895:numpy==2.5.5 \
1512:torch @ https://download.pytorch.org/whl/cpu/torch-2.16.0%2Bcpu-cp313-cp313-manylinux_2_28_x86_64.whl \
Traceback (most recent call last):
  File "/tmp/claude-1001/tn.py", line 3, in <module>
    t=time.time(); r=Q.layer_rdms(M.draw(M.MAIN,250)); print(time.time()-t); pickle.dump(r,open('/tmp/claude-1001/nets.pkl','wb')); print({k:list(v) for k,v in r.items()}, [ (k,round(float(x.mean()),3)) for v in r.values() for k,x in v.items()])
[... 8 more lines not kept]
```

**Agent**

At font size 250 the letter j is 234 pixels tall, more than the 224-pixel image. Drawing it centred would clip it, so I'll do that and say so.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/taylor-2025/networks.py'; s=open(p).read()
s=s.replace('''    for k, a in enumerate(letters):
''','''    for k, a in enumerate(letters):
        c = max(a.shape[0] - 224, 0)                                # j is 234 pixels tall at font size 250: its ends are cut
        a = a[c // 2:a.shape[0] - (c - c // 2)]
''').replace('''and standard deviation; activations''','''and standard deviation (a letter taller than the image is cut at both ends, as centred drawing would do); activations''')
open(p,'w').write(s)
E
$TMPDIR/dv/bin/python $TMPDIR/tn.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/tn.py", line 3, in <module>
    t=time.time(); r=Q.layer_rdms(M.draw(M.MAIN,250)); print(time.time()-t); pickle.dump(r,open('/tmp/claude-1001/nets.pkl','wb')); print({k:list(v) for k,v in r.items()}, [ (k,round(float(x.mean()),3)) for v in r.values() for k,x in v.items()])
                     ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "entries/taylor-2025/networks.py", line 79, in layer_rdms
    acts = net(weights(url), x)
               ~~~~~~~^^^^^
  File "entries/taylor-2025/networks.py", line 26, in weights
    d = torch.load(io.BytesIO(r.content), map_location="cpu", weights_only=True)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/torch/serialization.py", line 1621, in load
    return _legacy_load(
        opened_file,
    ...<2 lines>...
        **pickle_load_args,
    )
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/torch/serialization.py", line 1653, in _legacy_load
    raise pickle.UnpicklingError(
    ...<5 lines>...
    )
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import json,re,copy
D='entries/taylor-2025/'
src=json.load(open('/tmp/claude-1001/orig.ipynb')); C=src['cells']
T=lambda c:''.join(c['source'])
def put(c,t): c['source']=t.splitlines(True)
def md(t): return dict(cell_type='markdown',metadata={},source=t.splitlines(True))
def code(t,tag=None): return dict(cell_type='code',metadata=({'tags':[tag]} if tag else {}),execution_count=None,outputs=[],source=t.splitlines(True))
def rep(i,a,b,n=1):
    t=T(C[i]); assert t.count(a)==n,(i,a,t.count(a)); put(C[i],t.replace(a,b))
SHOW='''def show(o, m, label=True):
    d = o[m]
    return ((f"{m:10s} " if label else "") + f"r = {d['med']:+.4f} [{d['hdi'][0]:+.3f}, {d['hdi'][1]:+.3f}]   partial = {d['pmed']:+.4f} "
            f"[{d['phdi'][0]:+.3f}, {d['phdi'][1]:+.3f}]")
'''
# ---------------- notebook 1
rep(1,'import mne_icalabel\n',''); rep(1,'import ot\nimport panphon\n','')
rep(1,'warnings.filterwarnings("ignore")\n','warnings.filterwarnings("ignore")\nMAIN = M.MAIN\n')
put(C[10],'''eeg = L.run_tasks(files, [("process", dict(sub=s)) for s in SUBS])
names = eeg[0]["names"]
print(clock(), "recordings processed:", len(eeg))''')
t=T(C[11]); a=t.index('def show('); b=t.index('rows = []'); put(C[11],t[:a]+SHOW+'\n'+t[b:])
REMOVED=code('''# which components were removed, by ICLabel class, and the class probabilities
rows = []
for r in eeg:
    for v, o in r["out"].items():
        k = [L.CLASSES[i] for i in o["prob"][o["removed"]].argmax(1)]
        rows.append(dict(sub=r["sub"], pipeline=v, removed=len(k), **{c: k.count(c) for c in L.CLASSES if c not in ("brain", "other")}))
t = pd.DataFrame(rows); print(t.to_string(index=False)); print("\\nsums:"); print(t.groupby("pipeline").sum().drop(columns="sub").to_string())
print("\\neach removed component (index, class, probability):")
for r in eeg:
    for v, o in r["out"].items():
        print(f"  sub-{r['sub']:02d} {v:4s}", ", ".join(f"{i} {L.CLASSES[o['prob'][i].argmax()]} {o['prob'][i].max():.2f}" for i in o["removed"]))''','sanity')
rep(14,'print("sums:", q.drop(columns="sub").sum().to_dict())' if False else 'print("\\nper participant, reading (a):")','print("\\nper participant, reading (a):")')
DROPPED=code('''# every epoch that was presented and dropped, with its reason (Methods pipeline). The 43 letter trials missing from sub-01 are not in the list
rows = []
for r in eeg:
    for d in r["out"]["P"]["dropped"]:
        amp = d["channels"] > 0
        rows.append(dict(sub=r["sub"], trial=d["trial"], letter=d["letter"], reason="+".join(["key (a)"] * d["response"] + ["key (b)"] * d["response_b"] + ["amplitude"] * amp),
                         nearest_key_ms=round(r["nearest_key"][d["trial"]]) if d["response"] else "", channels_failing=d["channels"],
                         worst_channel=names[d["worst_channel"]] if amp else "", peak_to_peak_uV=round(d["peak_to_peak"], 1), smallest_uV=round(d["flattest"], 2)))
t = pd.DataFrame(rows); print(t.to_string(index=False)); print(); print(t.reason.value_counts().to_string())
print("dropped", len(t), "under either reading; with the 43 missing trials of sub-01:", len(t) + 43, "; the paper's mean of 7.47 is", round(7.47 * 15), "in all")''','claim:preprocessing-epochs-kept')
put(C[28],T(C[28]).split('Jaccard distance is taken at')[0]+'''Both distances are taken on letters drawn and aligned at the paper's 250 pixels. Exact transport between all pixels at that size takes hours, so the mass of each block of 2 x 2 pixels is put at its centre before the exact solution (3 x 3 for the other fonts). `ica_and_distance_checks.ipynb` compares this with the exact solution on eight pairs. The first round of this attempt used letters of 100 pixels, which can align two letters differently.''')
put(C[29],'''model, sizes = {}, {}
for f in M.FONTS:
    model[f], sizes[f] = M.planned_rdms(f, 2 if f == MAIN else 3)
    print(f"{clock()} {f:22s} Spearman rho of Jaccard and Wasserstein {spearmanr(*model[f])[0]:.3f}; ink of l {sizes[f][11]:.0f}, m {sizes[f][12]:.0f}, mean {sizes[f].mean():.0f} pixels")
J, W = model[MAIN]
print("\\nrank correlation of each font's RDMs with those of the main font (Jaccard, Wasserstein):")
for f in M.FONTS: print(f"  {f:22s} {spearmanr(model[f][0], J)[0]:.3f} {spearmanr(model[f][1], W)[0]:.3f}")''')
t=T(C[32])
t=t.replace('print("\\nother fonts, and Wasserstein at 75 pixels")\nfor f, jw in {**model, "main, W at 75 px": (J, w75)}.items():\n    for k in ("main", "V1+V2"):','print("\\nother fonts")\nfor f, jw in model.items():\n    for k in ("main", "V1", "V1+V2"):')
assert 'w75' not in t; put(C[32],t)
t=T(C[53]); a=t.index('def course('); b=t.index('print(TC["main"]')
t=t[:a]+'''def course(kw={}, v="P", reading="a", jw=(J, W), k=0):
    out = []
    for b in R.BINS:
        o = R.fit(R.group_rdms(erps(v, reading), posterior_ch, b, b + 10, **kw), [jw[1], jw[0]], ["W", "J"], draws=40_000, seed=R.seed_of("fig5a-early-peak") + k)
        out.append(dict(bin=b, W=o["W"]["med"], J=o["J"]["med"], Wp=o["W"]["pmed"], Jp=o["J"]["pmed"], W_lo=o["W"]["hdi"][0], W_hi=o["W"]["hdi"][1], J_lo=o["J"]["hdi"][0], J_hi=o["J"]["hdi"][1], bf=R.bf(o["W"]["r"] > o["J"]["r"])))
    return pd.DataFrame(out)
TC = {k: course(kw) for k, kw in KW.items()}
TC["code V1+V2"] = course(KW["V1+V2"], "code")
TC["O1 reading b"] = course(reading="b")
TC["bins 1 ms later"] = course(dict(shift=1))
TC.update({f: course(jw=model[f]) for f in M.FONTS if f != MAIN})
TC.update({f"seed +{k}": course(k=k) for k in (1000, 2000, 3000, 4000)})
print(clock())
'''+t[b:]
t=t.replace("{k:11s} peak","{k:16s} peak").replace("{a.W:.3f}","{a.W:.4f}").replace("{b.J:.3f}","{b.J:.4f}"); put(C[53],t)
rep(56,'{k:11s}','{k:16s}'); rep(59,'{k:11s}','{k:16s}'); rep(65,'{k:11s}','{k:16s}')
rep(59,'; {w.round(3).to_dict()}")','")\nd = TC["main"].W - TC["main"].J\nprint("main, difference per bin:", {int(b): round(x, 3) for b, x in zip(TC["main"].bin, d) if 130 <= b <= 220})')
put(C[62],'''for k, t in TC.items():
    b = t.set_index("bin").bf
    late = b[(b.index >= 160) & (b.index < 230)]
    line = []
    for lo, hi in ((70, 100), (130, 160)):
        for sh in (0, -10, 10):
            p = b[(b.index >= lo + sh) & (b.index < hi + sh)]
            line.append(f"{lo + sh} to {hi + sh}: least {p.min():.4g}, {bool((p > 15).all() and p.median() > late.median())}")
    print(f"{k:16s} median BF 160 to 230 ms {late.median():.4g}; holds for " + "; ".join(line))
b = TC["main"].set_index("bin").bf
print("\\nmain, all bins 0 to 230 ms:", {int(i): float(f"{x:.3g}") for i, x in b[(b.index >= 0) & (b.index < 230)].items()}, "\\n(inf: no draw out of 40000 disagrees)")
print("bins with BF above 15: before onset", int((b[b.index < 0] > 15).sum()), "of 20; 0 to 60 ms", int((b[(b.index >= 0) & (b.index < 60)] > 15).sum()), "of 6; 100 to 130 ms", int((b[(b.index >= 100) & (b.index < 130)] > 15).sum()), "of 3; from 230 ms", int((b[b.index >= 230] > 15).sum()), "of", int((b.index >= 230).sum()))
print("medians in the bin from 0 ms: Wasserstein %.3f, Jaccard %.3f" % tuple(TC["main"].set_index("bin").loc[0, ["W", "J"]]))''')
rep(67,'stand-in letters.','stand-in letters. As for the planned model, the averaged samples (V1) and the mislabelled letters (V2) are shown apart and together.')
t=T(C[68]); a=t.index('def control_fit('); put(C[68],t[:a]+'''def control_fit(N_, seed, draws=40_000, models=None):
    m = models or MODELS
    return R.fit(N_, list(m.values()), list(m), draws=draws, seed=seed)
def pattern(o):
    return f"(a) {o['W']['med'] > o['J']['med'] and o['W']['pmed'] > o['J']['pmed']}  (b) {o['W']['pmed'] > 0 > o['J']['pmed']}"
all_ch, s_ctrl = list(range(64)), R.seed_of("supp-d-controls-do-not-explain")
CF = {}
for area, ch in (("posterior", posterior_ch), ("all 64", all_ch)):
    for v, rd, k in (("P", "a", "main"), ("P", "b", "main"), ("P", "a", "V1"), ("P", "a", "V2"), ("P", "a", "V1+V2"), ("code", "a", "main"), ("code", "a", "V1+V2")):
        key = k if v == "P" and rd == "a" else f"{v}, reading {rd}, {k}"
        o = CF[area, key] = control_fit(R.group_rdms(erps(v, rd), ch, 150, 225, **KW[k]), s_ctrl, 144_000 if key == "main" else 40_000)
        if area == "posterior":
            print(f"\\n{area}, {key} (acceptance {o['accept']:.2f})"); [print("  ", show(o, m)) for m in MODELS]; print("  ", pattern(o))
print("\\nother fonts (letter size, Wasserstein and Jaccard distance of each font), posterior channels")
FM = {f: {**MODELS, "W": model[f][1], "J": model[f][0], "size": controls.control_rdms(sizes[f])[0]["size"]} for f in M.FONTS if f != MAIN}
for f, m in FM.items():
    for k in ("main", "V1"):
        o = control_fit(R.group_rdms(erps(), posterior_ch, 150, 225, **KW[k]), s_ctrl, models=m)
        print(f"{f:16s} {k:5s} partial W {o['W']['pmed']:+.4f}, J {o['J']['pmed']:+.4f}, size {o['size']['pmed']:+.4f}; phonological HDIs all include zero {all(o[x][h][0] < 0 < o[x][h][1] for x in ('phoneme', 'name') for h in ('hdi', 'phdi'))}; {pattern(o)}")
print("seeds:", [(k, round(o["W"]["pmed"], 4), round(o["J"]["pmed"], 4)) for k in (1000, 2000, 3000, 4000) for o in [control_fit(R.group_rdms(erps(), posterior_ch, 150, 225), s_ctrl + k)]])''')
t=T(C[71])
t=t.replace('def control_course(kw):','def control_course(kw={}, reading="a", models=None):').replace('R.group_rdms(erps(),','R.group_rdms(erps("P", reading),').replace('R.seed_of("supp-d-visual-size-early"), 20_000)','R.seed_of("supp-d-visual-size-early"), 20_000, models)')
t=t.replace('CC = {k: control_course(KW[k]) for k in ("main", "V1+V2")}','CC = {k: control_course(KW[k]) for k in KW}\nCC["O1 reading b"] = control_course(reading="b")\nCC["Roboto Light"] = control_course(models=FM["Roboto Light"])')
t=t.replace('CF["posterior", "P", "main"]','CF["posterior", "main"]'); t+='\nprint("size RDM with Wasserstein RDM in the same model:", round(float(np.median(CF["posterior", "main"]["C"][:, 3, 1])), 3))'
put(C[71],t)
t=T(C[74]); t=t.replace('    o = CF["posterior", "P", k]["frequency"]\n','    o = CF["posterior", {"O1 reading b": "P, reading b, main", "Roboto Light": "main"}.get(k, k)]["frequency"]\n'); put(C[74],t)
put(C[77],'''for (area, k), o in CF.items():
    if area == "posterior":
        print(k); [print("   ", show(o, m), "| zero inside: plain", o[m]["hdi"][0] < 0 < o[m]["hdi"][1], ", partial", o[m]["phdi"][0] < 0 < o[m]["phdi"][1]) for m in ("phoneme", "name")]
t = CC["main"]
for m in ("phoneme", "name"): print(m, f"time course: medians {t[m].min():+.3f} to {t[m].max():+.3f}, largest at {t.bin[t[m].abs().idxmax()]} ms")''')
put(C[80],'''for (area, k), o in CF.items():
    if area != "all 64": continue
    z = lambda m, h: o[m][h][0] < 0 < o[m][h][1]
    print(f"\\nall 64 channels, {k}"); [print("  ", show(o, m)) for m in MODELS]
    print("  ", pattern(o), " (i)", z("phoneme", "phdi") and z("name", "phdi"), " (ii)", z("phoneme", "hdi") and z("name", "hdi"))
print("\\nother fonts, all 64 channels, samples concatenated:")
for f, m in FM.items():
    o = control_fit(R.group_rdms(erps(), all_ch, 150, 225), s_ctrl, models=m)
    print(f"{f:16s} partial W {o['W']['pmed']:+.4f}, J {o['J']['pmed']:+.4f}; {pattern(o)}")
print(clock())''')
nb1=C[:12]+[REMOVED]+C[12:15]+[DROPPED]+C[15:22]+C[28:82]+[C[103],C[104]]
# ---------------- notebook 2
IMP='''import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import time
import warnings

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

import letter_models as M
import letters_eeg as L
import rsa_stats as R

warnings.filterwarnings("ignore")
started = time.time()
clock = lambda: f"[{(time.time() - started) / 60:.1f} min]"
files = L.list_files()'''
rms='rms = lambda x: float(np.sqrt(np.mean(x ** 2)))'
nb2=[md('''# Taylor et al. (2025), OPENNEURO:ds005594: the ICA of Supplement B, and checks of the methods

Second notebook of the entry. It tests the two claims of Supplement B on the example participant sub-12 of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, and shows the checks the first round of verification asked for: which components are removed, whether the compiled infomax agrees with MNE's own, why the 64-component fit fails, and how exact the Wasserstein distances of the other notebooks are. The claims file was written from the full text in PubMed Central, the supplement and the authors' code. The definitions P, V3 and V6 are those of the claims file.

| Claim | Data | In this notebook |
|---|---|---|
| supp-b-ica-64-components-fail | dataset | tested |
| supp-b-ica-lowpass-similar | dataset | tested |'''),
code(IMP),
code('''e = L.read_tsv(files, L.prefix(12) + "events.tsv")
c = L.read_tsv(files, L.prefix(12) + "channels.tsv")
print("sub-12:", dict(e.trial_type.value_counts()), "\\nchannels:", dict(c.type.value_counts()), "; marked bad:", c.name[c.status == "bad"].tolist())
print("recording:", files[L.prefix(12) + "eeg.eeg"]["size"] / 4 / len(c) / 1000 / 60, "minutes at 1000 Hz")''','sanity'),
code('''def task(n, hi, source="raw", mask="P", seed=97, own_mne=False):
    return ("ica", dict(sub=12, n_components=n, hi=hi, source=source, mask=mask, seed=seed, own_mne=own_mne))
heavy = [task(64, 100), task(64, 100, mask="V6"), task(32, 100, own_mne=True)]     # double precision: two at a time
light = [task(32, h, src, m) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
light += [task(32, h, seed=97 + k) for k in (1000, 2000, 3000, 4000) for h in (100, 40)]
heavy = L.run_tasks(files, heavy, workers=2)
print(clock(), "64-component fits and MNE's own infomax")
ica = L.run_tasks(files, light, workers=3)
print(clock(), "32-component fits:", len(ica))
mine, own = ica[0], heavy.pop()
ica = heavy + ica
'''+rms),
C[22],
code('''def line(d):
    c = d["prob"].argmax(1); eye = d["prob"][:, 2]
    return (f"{d['n']} components, copy 1 to {d['hi']:3d} Hz from {d['source']:6s} data, mask {d['mask']:2s}, seed {d['seed']:4d}: variance explained {100 * d['explained']:7.2f}%, "
            f"largest eye probability {eye.max():.3f}, eye components above 0.85: {int(((c == 2) & (eye > .85)).sum())}, removed {len(d['removed'])}, passes {d['steps']}")
for d in ica:
    if d["hi"] == 100: print(line(d))
f32 = mine
for e0 in heavy:
    s, t = e0["singular"], e0["trace"]
    cut = max(e0["maps"].shape) * np.finfo(float).eps
    print(f"\\n64 components, mask {e0['mask']}: why it fails")
    print("  variances of the principal components: first three", np.array2string(e0["eig"][:3], precision=2), ", last three", np.array2string(e0["eig"][61:64], precision=2))
    print(f"  singular values of the unmixing matrix: largest {s[0]:.2e}, second {s[1]:.2e}, smallest {s[-1]:.2e}; above the pseudo-inverse's cut-off ({cut * s[0]:.2e}): {int((s > cut * s[0]).sum())} of 64")
    print(f"  norm of the mixing matrix {e0['mixing_norm']:.2e}; largest error of mixing x unmixing against the identity {e0['identity_error']:.3f}")
    print("  relative change of the weights per pass, passes 1, 10, 20, ... since the last restart:", [f"{t[i, 0]:.1e}" for i in [0] + list(range(9, len(t), 10))], f"; learning rate {t[-1, 1]:.1e}")
    print(f"  mean letter ERP, root mean square: no ICA {rms(e0['erp_none']):.3f} uV; cleaned with 64 components {rms(e0['erp']):.2e}; with 32 components {rms(f32['erp']):.3f}")
t = f32["trace"]
print("\\n32 components, for comparison: relative change of the weights at passes 1, 20, 60, last:", [f"{t[i, 0]:.1e}" for i in (0, 19, 59, len(t) - 1)])''','claim:supp-b-ica-64-components-fail'),
C[24],
C[25],
code(T(C[26]).replace('for k in (1000,)]','for k in (1000, 2000, 3000, 4000)]'),'claim:supp-b-ica-lowpass-similar'),
C[27],
md('''## Components removed for sub-12

Each removed component with its ICLabel class and probability, and its map, for the copy up to 100 Hz (Methods) and up to 40 Hz.'''),
code('''info = mne.create_info(list(mine["names"]), 1000, "eeg"); info.set_montage("standard_1005")
for d in (mine, ica[len(heavy) + 1]):
    k = d["removed"]
    print(f"copy 1 to {d['hi']} Hz:", ", ".join(f"{i} {L.CLASSES[d['prob'][i].argmax()]} {d['prob'][i].max():.2f}" for i in k))
    fig, ax = plt.subplots(1, len(k), figsize=(1.5 * len(k), 1.8), squeeze=False)
    for a, i in zip(ax[0], k):
        mne.viz.plot_topomap(d["maps"][:, i], info, axes=a, show=False, contours=0)
        a.set_title(f"{i} {L.CLASSES[d['prob'][i].argmax()]}\\n{d['prob'][i].max():.2f}", fontsize=7)
    fig.suptitle(f"copy 1 to {d['hi']} Hz, scale differs per map", fontsize=8, y=1.12); plt.show()'''),
md('''## The compiled infomax against MNE's own

The other notebooks use `mne.preprocessing.infomax` compiled with numba and 32-bit data. Here MNE's own function decomposes the same data of sub-12 (32 components, seed 97).'''),
code('''A, B = mine["maps"] / np.linalg.norm(mine["maps"], axis=0), own["maps"] / np.linalg.norm(own["maps"], axis=0)
c = np.abs(A.T @ B); best = c.argmax(1)
print(f"compiled: {mine['steps']} passes, {mine['seconds'] / 60:.1f} min; MNE's own: {own['steps']} passes, {own['seconds'] / 60:.1f} min (whole task, reading included)")
print(f"variance explained {100 * mine['explained']:.3f}% and {100 * own['explained']:.3f}%")
print(f"maps matched one to one: {len(set(best)) == 32}; correlation of the matched maps {c.max(1).min():.4f} or higher; largest difference of an ICLabel probability {np.abs(mine['prob'] - own['prob'][best]).max():.3f}")
print("removed:", len(mine["removed"]), "and", len(own["removed"]), "; the same components:", set(best[mine["removed"]]) == set(own["removed"]))
print(f"cleaned mean ERPs: root mean square difference {rms(mine['erp'] - own['erp']):.4f} uV, of an ERP of {rms(own['erp']):.3f} uV; correlation {np.corrcoef(mine['erp'].ravel(), own['erp'].ravel())[0, 1]:.6f}")'''),
"INFOMAX_TEXT",
md('''## How exact the Wasserstein distances are

The planned Wasserstein distances put the mass of each 2 x 2 block of pixels at its centre (3 x 3 for the other fonts) after drawing and aligning at 250 pixels. Eight pairs, drawn at random, are solved exactly here. The second part compares with the 100 pixels used in the first round, where some letters align differently.'''),
code('''rng = np.random.default_rng(R.seed_of("fig2d-model-rdm-correlation"))
pairs = [M.PAIRS[k] for k in np.sort(rng.choice(435, 8, replace=False))]
exact = M.wasserstein_at(M.MAIN, 250, pairs, 1)
two, three = M.wasserstein_at(M.MAIN, 250, M.PAIRS, 2), M.wasserstein_at(M.MAIN, 250, M.PAIRS, 3)
at = [M.PAIRS.index(p) for p in pairs]
print(pd.DataFrame(dict(pair=[M.LETTERS[i] + M.LETTERS[j] for i, j in pairs], exact=exact, blocks_of_2=two[at], blocks_of_3=three[at])).round(3).to_string(index=False))
print(f"largest relative error: blocks of 2 {100 * np.abs(two[at] / exact - 1).max():.3f}%, blocks of 3 {100 * np.abs(three[at] / exact - 1).max():.3f}%")
print(f"435 pairs, blocks of 3 against 2: rho {spearmanr(two, three)[0]:.5f}, largest relative difference {100 * np.abs(three / two - 1).max():.2f}%")
print(f"smallest gap that a rank depends on is relative; ranks that change by more than 5 of 435: {int((np.abs(M.ranks(two) - M.ranks(three)) > 5).sum())} pairs")
a, b = M.draw(M.MAIN, 250), M.draw(M.MAIN, 100)
jump = [M.LETTERS[i] + M.LETTERS[j] for i, j in M.PAIRS if np.abs(np.array(M.peak_shift(a[i], a[j])) / 250 - np.array(M.peak_shift(b[i], b[j])) / 100).max() > 0.03]
hundred = M.wasserstein_at(M.MAIN, 100, M.PAIRS, 1)
print(f"100 pixels against 250: rho {spearmanr(hundred, two)[0]:.4f}; pairs aligned differently by more than 0.03 em: {len(jump)} ({' '.join(jump)})")
print(clock())'''),
"EXACT_TEXT",
"SUMMARY2"]
# ---------------- notebook 3
nb3_setup=code(IMP.replace('import mne\n','').replace('import letters_eeg as L\n','import letters_eeg as L\nimport networks\n')+'''
SUBS = [s for s in range(1, 17) if s != 5]          # sub-05: recording restarted, in no analysis (Supplement C)''')
run=code('''eeg = L.run_tasks(files, [("process", dict(sub=s, variants=("P",))) for s in SUBS])      # P of the claims file, the Methods' preprocessing
posterior_ch = [eeg[0]["names"].index(c) for c in L.POSTERIOR]
erps = lambda reading="a": [r["out"]["P"]["readings"][reading]["erp"] for r in eeg]
print(clock(), "recordings processed:", len(eeg), "; letter epochs kept:", {r["sub"]: r["out"]["P"]["readings"]["a"]["kept"] for r in eeg})
print("channels used:", len(posterior_ch), "; amplitude range of the mean ERPs (uV):", [f"{f(e.min() if f is min else e.max() for e in erps()):.1f}" for f in (min, max)])''','sanity')
put(C[82],'''## Geometric variants

G of the claims file: eight variants of each distance at 75 pixels, and Gromov-Wasserstein distance. "-" is the default position, R, S and T are rotation, scale and translation. "Jtl" are Jaccard images aligned at the top left where there is no T. The optimiser is described in `letter_models.py`. An optimised distance that came out above the default one is replaced by it, since the default position is one of those allowed. The code's bounds on translation (V5) and those of the Methods would both contain every optimum found, so V5 changes nothing. A second font, Roboto Light, is run at 50 pixels to save time.''')
t=T(C[83]); t=t.replace('V = pd.DataFrame(M.variant_rdms(MAIN), columns=M.VARIANT_COLUMNS)\nV["planned J"], V["planned W"] = J, W\n','''V = pd.DataFrame(M.variant_rdms(M.MAIN), columns=M.VARIANT_COLUMNS)
(J, W), _ = M.planned_rdms(M.MAIN)
V["planned J"], V["planned W"] = J, W
V2 = pd.DataFrame(M.variant_rdms("Roboto Light", 50), columns=M.VARIANT_COLUMNS)
(V2["planned J"], V2["planned W"]), _ = M.planned_rdms("Roboto Light", 3)
'''); t+='\nprint("rank correlation of each column between the two fonts:", {c: round(spearmanr(V[c], V2[c])[0], 2) for c in V if c != "shift"})'
put(C[83],t)
put(C[84],'''G_COLS = [c for c in V if c != "shift"]
KW = {"main": {}, "V1": dict(v1=True), "V2": dict(v2=True), "V1+V2": dict(v1=True, v2=True)}
RUNS = {**{k: (kw, "a", V) for k, kw in KW.items()}, "O1 b": ({}, "b", V), "Roboto": ({}, "a", V2)}
FIT, NC, NR = {}, {}, {}
for w, (a, b) in R.WINDOWS.items():
    for k, (kw, reading, table) in RUNS.items():
        n = NR[w, k] = R.group_rdms(erps(reading), posterior_ch, a, b, **kw)
        NC[w, k] = R.noise_ceiling(n)
        for i, c in enumerate(G_COLS):
            FIT[w, k, c] = R.fit(n, [table[c].values], ["m"], draws=40_000, seed=R.seed_of("fig7-invariance-no-gain-poi") + i)["m"]
'''+T(C[84])[T(C[84]).index('def med('):])
for i in (86,89,92,95,98): 
    t=T(C[i]); t=t.replace('for k in KW:','for k in RUNS:'); put(C[i],t)
t=T(C[86]); t=t.replace("round(FIT","round(float(FIT").replace('- b["med"], 3)','- b["med"]), 3)')+'''
print("\\nseeds, main: variants wholly above the default, Wasserstein and Jaccard; smallest distance of the best variant's lower bound below the default's upper bound")
for s in (0, 1000, 2000, 3000, 4000):
    line = []
    for p in ("W", "J"):
        h = {v: R.fit(NR["150-225", "main"], [V[f"{p} {v}"].values], ["m"], draws=40_000, seed=R.seed_of("fig7-invariance-no-gain-poi") + G_COLS.index(f"{p} {v}") + s)["m"]["hdi"] for v in M.VARIANTS}
        gap = {v: h["-"][1] - h[v][0] for v in M.VARIANTS[1:]}; k = min(gap, key=gap.get)
        line.append(f"{p}: {[v for v in gap if gap[v] < 0] or 'none'}, closest {k} by {gap[k]:.4f}")
    print(f"  +{s}: " + "; ".join(line))'''; put(C[86],t)
t=T(C[95]); t=t.replace("round(j[i], 3)","round(float(j[i]), 3)"); put(C[95],t)
t=T(C[101]).replace('def gcourse(kw, eta=1.5):','def gcourse(kw, eta=1.5, reading="a", table=V):').replace('R.group_rdms(erps(), posterior_ch','R.group_rdms(erps(reading), posterior_ch').replace('[V[c].values]','[table[c].values]')
t=t.replace('for k, eta in (("main", 1.5), ("main", 1.0), ("V1", 1.5), ("V1+V2", 1.5)):\n    c = gcourse(KW[k], eta)','for k, eta in (("main", 1.5), ("main", 1.0), ("V1", 1.5), ("V2", 1.5), ("V1+V2", 1.5), ("O1 b", 1.5), ("Roboto", 1.5)):\n    c = gcourse(RUNS[k][0], eta, *RUNS[k][1:])')
assert 'RUNS[k][0]' in t; put(C[101],t)
NET=[md('''## Figure 8, with the two public networks only

The three claims on Figure 8 compare networks trained on letters, on ImageNet, and on both, for ResNet-50 and CORnet-Z. **They stay blocked** (`other`): the layer RDMs of the six networks are public in the authors' repository, but its server refused every request from the machine of this attempt (HTTP 403), and the four networks trained on letters are nowhere else. The two networks trained on ImageNet alone are public, at the addresses Supplement G gives. The cell applies each criterion to them, on letters in the stand-in font. That is a third of the networks the criteria name, so it decides no outcome.'''),
code('''nets = networks.layer_rdms(M.draw(M.MAIN, 250))
NF = {(w, k, net, l): R.fit(NR[w, k], [d], ["m"], draws=40_000, seed=R.seed_of("fig8-anns-similar-to-wasserstein") + i)["m"]
      for w in R.WINDOWS for k in ("main", "V1", "V1+V2") for net, ls in nets.items() for i, (l, d) in enumerate(ls.items())}
hd = lambda o: f"{o['med']:+.3f} [{o['hdi'][0]:+.3f}, {o['hdi'][1]:+.3f}]"
over = lambda a, b: bool(a["hdi"][0] <= b["hdi"][1] and b["hdi"][0] <= a["hdi"][1])
for k in ("main", "V1", "V1+V2"):
    for w in R.WINDOWS:
        bw = max(M.VARIANTS, key=lambda v: FIT[w, k, f"W {v}"]["med"]); ow = FIT[w, k, f"W {bw}"]
        print(f"\\n{k}, {w} ms: best Wasserstein variant {bw} {hd(ow)}")
        top = {}
        for net, ls in nets.items():
            best = max(ls, key=lambda l: NF[w, k, net, l]["med"]); o = top[net] = NF[w, k, net, best]; pos = list(ls).index(best) + 1
            print(f"  {net:10s} best layer {best} ({pos} of {len(ls)}) {hd(o)}; overlaps the best Wasserstein variant {over(o, ow)}; in the second half and not last {len(ls) / 2 < pos < len(ls)}")
            if k == "main": print("     medians by layer:", {l: round(float(NF[w, k, net, l]["med"]), 3) for l in ls})
        print("  the two networks overlap:", over(*top.values()))
print(clock())''','fig8-public-networks'),
"FIG8_TEXT"]
nb3=[md('''# Taylor et al. (2025), OPENNEURO:ds005594: geometric invariance

Third notebook of the entry. It tests the claims on Figure 7 of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on the EEG of 15 participants of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, and applies the criteria for Figure 8 to the two networks that are public. The claims file was written from the full text in PubMed Central, the supplement and the authors' code. The data checks, the preprocessing outcomes and the planned analysis are in `reproduce_taylor_2025.ipynb`.

**The letters are drawn in a stand-in font**, Arimo made lighter along its weight axis (`letter_models.py`), because the paper's Arial Light could not be fetched. Every outcome here rests on that assumption. The Methods decide the main analysis. V1 (samples averaged over time) and V2 (last four letters mislabelled) are what the paper's code does according to the claims file.

| Claim | Data | In this notebook |
|---|---|---|
| fig7-invariance-no-gain-poi | dataset, stand-in letters | tested |
| fig7a-p1-gromov-lowest | dataset, stand-in letters | tested |
| fig7b-p1-jaccard-variability | dataset, stand-in letters | tested |
| fig7b-jaccard-translation-worst | dataset, stand-in letters | tested |
| fig7-wasserstein-outperforms-jaccard | dataset, stand-in letters | tested |
| fig7a-gromov-later | dataset, stand-in letters | tested |
| fig8-anns-similar-to-wasserstein | with inputs | blocked, shown for two of six networks |
| fig8-architectures-compared | with inputs | blocked, shown for two of six networks |
| fig8-deep-not-final-layers | with inputs | blocked, shown for two of six networks |'''),
nb3_setup,run]+C[82:103]+NET+["SUMMARY3"]
import pathlib,runpy
tx=pathlib.Path('/tmp/claude-1001/texts.py'); X=runpy.run_path(str(tx)) if tx.exists() else {}
def finish(cells,name):
    out=[]
    for i,c in enumerate(cells):
        if isinstance(c,str): c=md(X.get(c,c+' TODO'))
        c=copy.deepcopy(c); s=T(c)
        if c['cell_type']=='markdown':
            for k,v in X.get('RESULTS',{}).items():
                pass
        c['id']=f'{name[:3]}{i:03d}'; out.append(c)
    # results: the first markdown "**Result" after the claim's heading
    cur=None
    for c in out:
        s=T(c)
        if c['cell_type']=='markdown' and s.startswith('## '): cur=s.split('\n')[0][3:].strip()
        if c['cell_type']=='markdown' and s.startswith('**Result') and cur in X.get('RESULTS',{}): put(c,'**Result: '+X['RESULTS'][cur])
    for a,b in X.get('SUBS',[]):
        for c in out:
            if c['cell_type']=='markdown' and a in T(c): put(c,T(c).replace(a,b))
    nb=dict(cells=out,metadata=src['metadata'],nbformat=4,nbformat_minor=5)
    json.dump(nb,open(D+name+'.ipynb','w'),indent=1,ensure_ascii=False); open(D+name+'.ipynb','a').write('\n')
finish(nb1,'reproduce_taylor_2025'); finish(nb2,'ica_and_distance_checks'); finish(nb3,'geometric_variants')
E
cp -n entries/taylor-2025/reproduce_taylor_2025.ipynb $TMPDIR/orig.ipynb; python3 $TMPDIR/build.py && cat > $TMPDIR/dev.py <<'E'
import sys,json,pickle,time,io; D='entries/taylor-2025/'; sys.path.insert(0,D); import os; os.chdir(D)
import matplotlib; matplotlib.use('Agg')
import numpy as np, letters_eeg as L, letter_models as M
P='/tmp/claude-1001/'; ld=lambda n:pickle.load(open(P+n+'.pkl','rb'))
name=sys.argv[1]
def rt(files,tasks,workers=4):
    if tasks[0][0]=='process':
        r=sorted(ld('sub')+ld('all'),key=lambda x:x['sub']); return r
    c=ld('ica'); out=[]
    for _,k in tasks:
        m=[d for d in c if (d['n'],d['hi'],d['source'],d['mask'],d['own_mne'])==(k['n_components'],k['hi'],k['source'],k['mask'],k['own_mne'])]
        m=m or [d for d in c if d['n']==32 and d['hi']==k['hi'] and not d['own_mne']]
        out.append({**m[0],**{'source':k['source'],'mask':k['mask'],'seed':k['seed']}})
    return out
L.run_tasks=rt; pl=ld('planned'); M.planned_rdms=lambda f,k=2,px=250: pl[f]
V=ld('variants')
M.variant_rdms=lambda f,px=75: V if f==M.MAIN else ld('variants2') if os.path.exists(P+'variants2.pkl') else V
if __name__=='__main__':
    nb=json.load(open(name+'.ipynb')); g={'__name__':'nb'}
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print(f"\n#### {i} {c['metadata'].get('tags','')} t={time.time()-T0 if 'T0' in globals() else 0:.0f}",flush=True); T0=globals().setdefault('T0',time.time())
        exec(compile(''.join(c['source']),f'cell{i}','exec'),g)
E
date -u; $TMPDIR/dv/bin/python $TMPDIR/tn.py; ($TMPDIR/dv/bin/python $TMPDIR/dev.py reproduce_taylor_2025 > $TMPDIR/o1.txt 2>$TMPDIR/e1.txt; tail -4 $TMPDIR/e1.txt) & ($TMPDIR/dv/bin/python $TMPDIR/dev.py geometric_variants > $TMPDIR/o3.txt 2>$TMPDIR/e3.txt; tail -4 $TMPDIR/e3.txt) & (sed -i 's/workers=int(sys.argv\[2\])/workers=1/' $TMPDIR/cache.py; $TMPDIR/dv/bin/python $TMPDIR/cache.py ica 1 2>&1 | grep -v pci) & wait; date -u; grep "^####" $TMPDIR/o1.txt | tail -5;  grep "^####" $TMPDIR/o3.txt | tail -4
```

```
cp: warning: behavior of -n is non-portable and may change in future; use --update=none instead
Wed Dec 30 00:13:59 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/tn.py", line 3, in <module>
    t=time.time(); r=Q.layer_rdms(M.draw(M.MAIN,250)); print(time.time()-t); pickle.dump(r,open('/tmp/claude-1001/nets.pkl','wb')); print({k:list(v) for k,v in r.items()}, [ (k,round(float(x.mean()),3)) for v in r.values() for k,x in v.items()])
                     ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "entries/taylor-2025/networks.py", line 79, in layer_rdms
    acts = net(weights(url), x)
               ~~~~~~~^^^^^
  File "entries/taylor-2025/networks.py", line 26, in weights
    d = torch.load(io.BytesIO(r.content), map_location="cpu", weights_only=True)
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/torch/serialization.py", line 1621, in load
    return _legacy_load(
        opened_file,
    ...<2 lines>...
        **pickle_load_args,
    )
  File "/tmp/claude-1001/dv/lib/python3.13/site-packages/torch/serialization.py", line 1653, in _legacy_load
    raise pickle.UnpicklingError(
    ...<5 lines>...
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed3.py <<'E'
p='entries/taylor-2025/networks.py'; s=open(p).read()
s=s.replace("import io\n\nimport numpy","import io\nimport pickle\n\nimport numpy")
s=s.replace('''def weights(url):
''','''class _Stub:
    """Stands for every object of the file that is not a tensor; it does nothing."""
    def __init__(self, *a, **k): pass
    def __setstate__(self, s): pass
    def __setitem__(self, k, v): pass


class _Reader(pickle.Unpickler):
    """Reads the tensors of PyTorch's format from before version 1.6 and calls no code that the file names."""
    def find_class(self, module, name):
        if (module, name) == ("collections", "OrderedDict"):
            return dict
        if (module, name) == ("torch._utils", "_rebuild_tensor_v2"):
            return lambda storage, offset, size, stride, *a: (storage, offset, tuple(size))
        return {"FloatStorage": "<f4", "LongStorage": "<i8"}.get(name, _Stub) if module == "torch" else _Stub

    def persistent_load(self, pid):
        return pid[2], pid[1]                                       # key and type of the storage


def _old_format(data):
    import torch
    f = io.BytesIO(data)
    for _ in range(3):                                              # magic number, protocol, system
        _Reader(f).load()
    d, keys = _Reader(f).load(), _Reader(f).load()
    d = d.get("state_dict", d)
    kind = {v[0][0]: v[0][1] for v in d.values()}
    store = {}
    for k in keys:
        n = int(np.frombuffer(f.read(8), "<i8")[0])
        t = np.dtype(kind.get(k, "<f4"))                            # a storage no weight uses is skipped as 32-bit floats
        store[k] = np.frombuffer(f.read(n * t.itemsize), t)
    return {k: torch.from_numpy(store[s[0]][o:o + int(np.prod(z))].reshape(z).copy()) for k, (s, o, z) in d.items()}


def weights(url):
''')
s=s.replace('''    d = torch.load(io.BytesIO(r.content), map_location="cpu", weights_only=True)
''','''    if r.content[:2] == b"PK":
        d = torch.load(io.BytesIO(r.content), map_location="cpu", weights_only=True)
    else:
        d = _old_format(r.content)
''')
open(p,'w').write(s)
E
python3 $TMPDIR/ed3.py; ($TMPDIR/dv/bin/python $TMPDIR/tn.py 2>&1 | tail -5) & 
$TMPDIR/dv/bin/python - <<'E' &
import pickle
for d in pickle.load(open('/tmp/claude-1001/ica.pkl','rb')): print(d['n'],d['hi'],d['mask'],d['own_mne'],d['seconds'],d['steps'],d['explained'],len(d['removed']))
E
wait; sed -n '/^#### 11/,/^#### 24/p' $TMPDIR/o1.txt | grep -v "^  sub-\|^$" | cut -c1-260 | head -190
```

**Agent calls Bash**

```bash
sed -n '/^#### 25/,/^#### 64/p' $TMPDIR/o1.txt | grep -v "^$" | cut -c1-330
```

**Agent calls Bash**

```bash
sed -n '/^#### 64/,$p' $TMPDIR/o1.txt | grep -v "^$" | cut -c1-260; tail -3 $TMPDIR/e1.txt
```

**Agent calls Bash**

```bash
sed -n '/^#### 6/,$p' $TMPDIR/o3.txt | grep -v "^$" | cut -c1-420
```

```
32 100 P True 200.76848483085632 500 0.9607639106176784 13
64 100 P False 510.027152299881 60 1.4996892616636615e-12 0
64 100 V6 False 469.4998710155487 60 1.9796386752091166e-12 0
32 100 P False 115.37112379074097 132 0.9607639106176784 13
32 40 P False 113.86540651321411 132 0.966106312470322 2
9.669084310531616
{'ResNet-50': ['1.0', '1.1', '1.2', '2.0', '2.1', '2.2', '2.3', '3.0', '3.1', '3.2', '3.3', '3.4', '3.5', '4.0', '4.1', '4.2'], 'CORnet-Z': ['V1', 'V2', 'V4', 'IT']} [('1.0', 0.399), ('1.1', 0.397), ('1.2', 0.343), ('2.0', 0.3), ('2.1', 0.317), ('2.2', 0.318), ('2.3', 0.276), ('3.0', 0.236), ('3.1', 0.285), ('3.2', 0.365), ('3.3', 0.359), ('3.4', 0.376), ('3.5', 0.37), ('4.0', 0.471), ('4.1', 0.481), ('4.2', 0.644), ('V1', 0.767), ('V2', 0.757), ('V4', 0.702), ('IT', 0.626)]
#### 11 ['sanity'] t=4
 sub pipeline  minutes  ica_data  passes  removed  explained  worst_channel field_peak_ms post_over_pre
   1        P     48.5      0.66     136        3      0.615          0.000           162           9.0
   1     code     48.5      0.63     127        1      0.628          0.000                            
   2        P     47.5      0.72     129        7      0.798          0.003           129          18.1
   2     code     47.5      0.69     126        2      0.805          0.003                            
   3        P     45.7      0.74     118        5      0.956          0.003           199          13.7
   3     code     45.7      0.71     128        2      0.937          0.003                            
   4        P     48.2      0.70     191        9      0.977          0.005           115           6.4
   4     code     48.2      0.67     203        2      0.974          0.005                            
   6        P     47.9      0.70     128        7      0.924          0.001           106          10.8
   6     code     47.9      0.67     128        2      0.927          0.001                            
   7        P     55.1      0.62     
[... 177 more lines not kept]
```

```
#### 25 ['claim:fig2d-model-rdm-correlation'] t=4
[0.1 min] Arimo lightened (main) Spearman rho of Jaccard and Wasserstein 0.614; ink of l 2489, m 6482, mean 4654 pixels
[0.1 min] Arimo eroded           Spearman rho of Jaccard and Wasserstein 0.594; ink of l 2707, m 6799, mean 4656 pixels
[0.1 min] Arimo regular          Spearman rho of Jaccard and Wasserstein 0.603; ink of l 4004, m 10376, mean 7113 pixels
[0.1 min] Roboto Light           Spearman rho of Jaccard and Wasserstein 0.595; ink of l 2756, m 7429, mean 4992 pixels
[0.1 min] Open Sans Light        Spearman rho of Jaccard and Wasserstein 0.546; ink of l 2367, m 6358, mean 4366 pixels
rank correlation of each font's RDMs with those of the main font (Jaccard, Wasserstein):
  Arimo lightened (main) 1.000 1.000
  Arimo eroded           0.987 0.938
  Arimo regular          0.979 0.894
  Roboto Light           0.974 0.927
  Open Sans Light        0.925 0.884
#### 28 ['claim:fig4-h1-wasserstein-positive'] t=4
MAIN (Methods pipeline, reading a):
   W          r = +0.0363 [+0.017, +0.056]   partial = +0.0146 [-0.006, +0.034]
   J          r = +0.0403 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]
   BF H1 506, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
seeds: [(0, np.float64(0.0363), np.float64(0.0403), 506.0, 0.6, 0.6), (1000, np.float64(0.0363), np.float64(0.0403), 596.5, 0.6, 0.6), (2000, np.float64(0.0362), np.float64(0.0403), 641.9, 0.6, 0.6), (3000, np.float64(0.0362), np.float64(0.0402), 526.5, 0.6, 0.6), (4000, np.float64(0.0363), np.float64(0.0403), 546.5, 0.6, 0.6)]
variants. 'code' = V3 with V6; V1 averages over time; V2 mislabels the last four letters
('P', 'a', 'main'):  W          r = +0.0363 [+0.016, +0.056]   partial = +0.0146 [-0.005, +0.035]  |  J          r = +0.0404 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]  | BF H1 518, H2a 0.6, H2b 0.6
[... 215 more lines not kept]
```

```
#### 64 ['claim:supp-d-controls-do-not-explain'] t=222
letter counts (millions): {'a': np.float64(7.11), 'b': np.float64(2.0), 'c': np.float64(4.43), 'd': np.float64(4.62), 'e': np.float64(17.31), 'f': np.float64(1.37), 'g': np.float64(2.6), 'h': np.float64(6.66), 'i': np.float64(10.26), 'j': np.float64(0.2), 'k':
rank correlations of the model RDMs:
              W     J  size  frequency  phoneme  name
W          1.00  0.61  0.40      -0.09    -0.05  0.00
J          0.61  1.00  0.24      -0.07     0.01  0.03
size       0.40  0.24  1.00       0.01    -0.07 -0.01
frequency -0.09 -0.07  0.01       1.00    -0.02 -0.07
phoneme   -0.05  0.01 -0.07      -0.02     1.00  0.49
name       0.00  0.03 -0.01      -0.07     0.49  1.00
posterior, main (acceptance 0.57)
   W          r = +0.0360 [+0.016, +0.055]   partial = -0.0143 [-0.035, +0.005]
   J          r = +0.0401 [+0.020, +0.060]   partial = +0.0230 [+0.003, +0.042]
   size       r = +0.0878 [+0.068, +0.107]   partial = +0.0814 [+0.062, +0.101]
   frequency  r = -0.0167 [-0.036, +0.003]   partial = -0.0164 [-0.036, +0.004]
   phoneme    r = +0.0047 [-0.015, +0.024]   partial = +0.0019 [-0.018, +0.021]
   name       r = +0.0173 [-0.002, +0.037]   partial = +0.0133 [-0.006, +0.033]
   (a) False  (b) False
posterior, P, reading b, main (acceptance 0.57)
   W          r = +0.0360 [+0.016, +0.056]   partial = -0.0141 [-0.034, +0.006]
[... 178 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  date -u; ($TMPDIR/dv/bin/python $TMPDIR/dev.py geometric_variants > $TMPDIR/o3.txt 2>$TMPDIR/e3.txt; tail -3 $TMPDIR/e3.txt) & 
sed 's/M.wasserstein_at(M.MAIN, 250, pairs, 1)/M.wasserstein_at(M.MAIN, 250, pairs[:2]*4, 1)/' $TMPDIR/dev.py > /dev/null
(timeout 420 $TMPDIR/dv/bin/python $TMPDIR/dev.py ica_and_distance_checks > $TMPDIR/o2.txt 2>$TMPDIR/e2.txt; tail -3 $TMPDIR/e2.txt) & wait; date -u; grep -v "^$" $TMPDIR/o3.txt | sed -n '/#### 4/,$p' | cut -c1-400
```

**Agent calls Bash**

```bash
grep -v "^$" $TMPDIR/o2.txt | cut -c1-500
```

```
Wed Dec 30 00:38:44 UTC 2026
/tmp/claude-1001/dv/lib/python3.13/site-packages/ot/datasets.py:204: SyntaxWarning: invalid escape sequence '\d'
  positive floating numbers corresponding to the isotropic variances in the principal subspace, for the source and target distributions, respectively. The same as \delta in :ref:`[1] <references-make_gauss-hd>`, Proposition 2.2
Wed Dec 30 00:45:45 UTC 2026
#### 4 ['sanity'] t=1
[0.0 min]
                mean     min      max
J -           0.8542  0.1852   1.0000
J R           0.7826  0.1464   0.9639
J S           0.8040  0.1852   0.9789
J T           0.6743  0.1096   0.9190
J RS          0.7366  0.0530   0.9387
J RT          0.6170  0.0931   0.8057
J ST          0.6582  0.1096   0.9093
J RST         0.5904  0.0540   0.8012
Jtl -         0.8042  0.1852   1.0000
Jtl R         0.7173  0.1466   0.9383
Jtl S         0.7647  0.1852   0.9651
Jtl T         0.6743  0.1096   0.9190
Jtl RS        0.6734  0.0855   0.9252
[... 191 more lines not kept]
```

```
#### 1  t=0
#### 2 ['sanity'] t=0
sub-12: {'nontarget': np.int64(750), 'BAD keypress': np.int64(170), 'keypress': np.int64(170), 'target': np.int64(168), 'BAD_break': np.int64(15), 'BAD incorrect': np.int64(1)} 
channels: {'EEG': np.int64(64), 'EOG': np.int64(2)} ; marked bad: ['FC2', 'P5']
recording: 44.49066666666667 minutes at 1000 Hz
#### 3  t=0
[0.0 min] 64-component fits and MNE's own infomax
[0.0 min] 32-component fits: 14
#### 5 ['claim:supp-b-ica-64-components-fail'] t=0
64 components, copy 1 to 100 Hz from raw    data, mask P , seed   97: variance explained    0.00%, largest eye probability 0.087, eye components above 0.85: 0, removed 0, passes 60
64 components, copy 1 to 100 Hz from raw    data, mask V6, seed   97: variance explained    0.00%, largest eye probability 0.084, eye components above 0.85: 0, removed 0, passes 60
32 components, copy 1 to 100 Hz from raw    data, mask P , seed   97: variance explained   96.08%, largest eye probability 0.997, eye components above 0.85: 1, removed 13, passes 132
32 components, copy 1 to 100 Hz from 0.1-40 data, mask P , seed   97: variance explained   96.08%, largest eye probability 0.997, eye components above 0.85: 1, removed 13, passes 132
32 components, copy 1 to 100 Hz from raw    data, mask V6, seed   97: variance explained   96.08%, largest eye probability 0.997, eye components above 0.85: 1, removed 13, passes 132
32 components, copy 1 to 100 Hz from raw    data, mask P , seed 1097: variance explained   96.08%, largest eye probability 0.997, eye components above 0.85: 1, removed 13, passes 132
32 components, copy 1 to 100 Hz from raw    data, mask P , seed 2097: variance explained   96.08%, largest eye probability 0.997, eye components above 0.85: 1, removed 13, passes 132
32 components, copy 1 to 100 Hz from raw    data, mask P , seed 3097: variance explained   96.08%, largest eye probability 0.997, eye components above 0.85: 1, removed 13, passes 132
32 components, copy 1 to 100 Hz from raw    data, mask 
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/texts.py <<'E'
import yaml
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
O={}
for k,v in dict(reproduced="preprocessing-channels-interpolated supp-c-no-exclusions supp-b-ica-lowpass-similar fig2d-model-rdm-correlation fig4-h1-wasserstein-positive supp-d-visual-size-early supp-d-letter-frequency-late supp-d-no-phonological-effect fig5a-early-peak fig5a-poi-difference fig5c-evidence-periods fig5a-jaccard-negative-late fig7a-p1-gromov-lowest fig7b-p1-jaccard-variability fig7b-jaccard-translation-worst fig7-wasserstein-outperforms-jaccard fig7a-gromov-later",
 partially_reproduced="supp-b-ica-64-components-fail fig4-partial-wasserstein fig4-noise-ceiling supp-d-all-channels-similar fig5b-partial-peaks",
 not_reproduced="preprocessing-epochs-kept fig4-jaccard-correlation fig4-partial-jaccard fig4-h2-wasserstein-above-jaccard supp-f-prior-sensitivity supp-d-controls-do-not-explain fig7-invariance-no-gain-poi",
 blocked="fig8-anns-similar-to-wasserstein fig8-architectures-compared fig8-deep-not-final-layers supp-g-ann-letter-accuracy").items():
    for c in v.split(): O[c]=k
claims=yaml.safe_load(open('claims/taylor-2025.yaml'))['claims']
assert set(O)=={c['id'] for c in claims}
def nbof(c): return 'ica_and_distance_checks' if c.startswith('supp-b') else 'geometric_variants' if c.startswith(('fig7','fig8')) else 'reproduce_taylor_2025'
NOFONT={'preprocessing-epochs-kept','preprocessing-channels-interpolated','supp-c-no-exclusions','supp-b-ica-64-components-fail','supp-b-ica-lowpass-similar','fig4-noise-ceiling','supp-g-ann-letter-accuracy'}
row=lambda c,last: f"| {c['id']} | {c.get('data','dataset').replace('_',' ')} | {'no' if c['id'] in NOFONT else 'yes'} | {nbof(c['id'])} | {last} |"
HEADTAB="| Claim | Data | Stand-in letters | Notebook | Status |\n|---|---|---|---|---|\n"+"\n".join(row(c,'blocked' if O[c['id']]=='blocked' else 'tested') for c in claims)
SUMTAB="| Claim | Data | Stand-in letters | Notebook | Outcome |\n|---|---|---|---|---|\n"+"\n".join(row(c,O[c['id']].replace('_',' ')) for c in claims)
WHY="This difference probably reflects the paper's text and code disagreeing, not the data."
RESULTS={
'preprocessing-epochs-kept':"not reproduced by the criterion.** Under reading (a) of the response rule a mean of 8.67 epochs per participant is excluded (1.16%), and 8.53 under (b); both means lie above the tolerance around 7.47. The range (0 to 45) and the 20 to 25 epochs per letter agree. The 130 exclusions under (a) are 43 trials missing from sub-01's recording, 27 with a key press and 60 by amplitude; the paper's mean is 112 in all. With the amplitude rule alone all six values are within tolerance (mean 6.93, range 0 to 43). The paper's largest value, 43, equals the trials missing from sub-01, so that participant's two letter trials with a key press (442 and 409 ms after onset) do not seem to have been excluded in the paper.",
'fig2d-model-rdm-correlation':"reproduced with a stand-in font.** The rank correlation is 0.614, and 0.546 to 0.603 over the four other fonts, against 0.57 in the paper. This does not test the paper's own images.",
'fig4-h1-wasserstein-positive':"reproduced, with a stand-in font.** The median correlation is 0.036 (89% HDI 0.017 to 0.056), against 0.035 in the paper, and the Bayes factor is 506, far above 15 under both readings, all seeds, all variants and all fonts. The median depends on the font: with two of the four others, the eroded and the regular Arimo, it is 0.057 to 0.058, just outside the tolerance. The correlation is positive in 11 of 15 participants.",
'fig4-jaccard-correlation':"not reproduced with the Methods' neural RDMs.** The Jaccard median is 0.040, outside the tolerance around 0.014, its 89% HDI (0.020 to 0.060) excludes zero, and it is not below the Wasserstein median (0.036). With each of the four other fonts it is below, which would make the outcome partially reproduced. With the samples of the window averaged, as the paper's code does (V1), the median is 0.009 with an HDI that includes zero, as in the paper. "+WHY,
'fig4-partial-wasserstein':"partially reproduced, with a stand-in font.** The partial correlation is positive (median 0.015), at the lower edge of the tolerance around 0.034, but its 89% HDI (-0.006 to 0.034) includes zero and it is below that of Jaccard distance (0.023). With samples averaged over time (V1) it is 0.031 with an HDI above zero, and above Jaccard distance. With each of the four other fonts it is 0.025 to 0.040 with an HDI above zero. "+WHY,
'fig4-partial-jaccard':"not reproduced with the Methods' neural RDMs.** The partial correlation of Jaccard distance is positive (median 0.023, 3% of draws below zero). With the samples averaged over time (V1) it is -0.012, with 83% of draws below zero, as in the paper (-0.011). The sign therefore depends on whether the window's samples are concatenated, as the Methods say, or averaged, as the code does. "+WHY,
'fig4-h2-wasserstein-above-jaccard':"not reproduced with the Methods' neural RDMs.** The two Bayes factors are equal, but 0.54, so Wasserstein is not above Jaccard distance. With the four other fonts they are 1.8 to 10.6, above 1 but still below 15. With samples averaged over time (V1) they are 34, above 15 and near the paper's 23.37. "+WHY,
'fig4-noise-ceiling':"partially reproduced.** With concatenated samples the noise ceiling is 0.235 to 0.387, above both medians but far from the paper's 0.085 to 0.297. With samples averaged over time (V1) it is 0.094 to 0.302, close to the figure. The noise ceiling uses no model RDM and no font, so this points to V1 as the way the printed numbers were made. "+WHY,
'supp-f-prior-sensitivity':"not reproduced with the Methods' neural RDMs.** The estimates are as robust to the prior as the paper says: the medians move only for eta above about 100. But the pattern the criterion asks for, Wasserstein above Jaccard distance, is absent at every one of the 50 values, because it is absent from the planned model itself. With V1 and V2 it holds for all 50.",
'fig5a-early-peak':"reproduced, but only just.** The Wasserstein correlation peaks at 0.156 in the bin at 100 ms and the Jaccard correlation at 0.1205 in the bin at 110 ms, the paper's bins. The Jaccard height is 0.0005 above its lower limit of 0.12. It passes under all five seeds, both readings of O1 and V1. It falls below the limit with bins one sample later (0.117), with V2 (0.112) and with two of the four other fonts (0.119).",
'fig5b-partial-peaks':"partially reproduced.** The Wasserstein partial correlation peaks at 0.113 in the bin at 100 ms, within tolerance, and is the higher of the two. The largest Jaccard partial correlation (0.061) has the right height but comes at 290 ms, not at 110 ms, where a smaller, earlier maximum of 0.039 lies. The criterion defines no partial outcome; the general meaning of the word is used.",
'fig5a-poi-difference':"reproduced.** The mean difference over the window is +0.012 in favour of Wasserstein distance, and the largest difference (0.050) is in the bin at 140 ms, in every variant. In the main analysis the advantage is confined to the first bins of the window: from 190 to 230 ms it is between -0.011 and +0.001.",
'fig5c-evidence-periods':"reproduced, but the evidence is not specific to these periods.** Every bin of both periods has a Bayes factor above 700, and the median of each period is above that of the bins from 160 to 230 ms (1.2). The three bins between the periods are above 15 as well, and so are 47 of the 77 bins from 230 ms, all 6 bins from 0 to 60 ms and 8 of the 20 bins before the letter appears. The model treats 435 pairs of 15 participants as 6525 independent rows, so small differences, and noise shared by pairs of letters, give large Bayes factors.",
'fig5a-jaccard-negative-late':"reproduced.** From 400 to 1000 ms the Jaccard median is below zero in 57 of 60 bins and its 89% HDI in 44; the longest run of negative medians is 52 bins.",
'supp-d-controls-do-not-explain':"not reproduced with the Methods' neural RDMs.** With the control RDMs in the model the partial correlation of Wasserstein distance is slightly negative (-0.014) and that of Jaccard distance positive (0.023); letter size takes the variance (partial 0.081). With samples averaged over time (V1) the paper's pattern returns (0.021 and -0.011), and it holds with V1 and V2 together in both pipelines, but not with V2 alone. "+WHY,
'supp-d-visual-size-early':"reproduced.** In all five bins from 80 to 130 ms the correlation of visual size is 0.050 to 0.122 with an 89% HDI above zero, and its partial correlation is about half as large. That this drop shows variance shared with Jaccard distance is an assumption; the size RDM correlates with the Jaccard RDM at 0.24 and with the Wasserstein RDM at 0.40, so more of it may be shared with Wasserstein distance.",
'supp-d-letter-frequency-late':"reproduced under both readings.** The largest median (0.080) comes at 660 ms and exceeds every earlier one (at most 0.051), and the 89% HDI at 150 to 225 ms includes zero while 49 of 50 bins from 500 ms have one above zero. Before 500 ms, though, 30 of 50 bins also have an HDI that excludes zero (17 above, 13 below), so \"no clear effect\" rests on the readings used.",
'supp-d-no-phonological-effect':"reproduced.** The 89% HDI includes zero for both phonological RDMs, plain and partial. The largest median is 0.017. One variant differs: with the code's ICA and concatenated samples the letter-name RDM has HDIs just above zero.",
'supp-d-all-channels-similar':"partially reproduced.** Over all 64 channels there is no clear phonological effect: the HDIs of both RDMs include zero, plain and partial. The pattern for the two distances holds only in part. Wasserstein is above Jaccard distance in both correlations, but the partial median of Jaccard distance is not negative (0.0015), and both partial medians are close to zero (0.003 for Wasserstein). With the four other fonts, and with V1 or V2, it is negative and the pattern holds.",
'supp-b-ica-64-components-fail':"partially reproduced.** With 32 components the ICA explains 96.1% of the variance and ICLabel finds an eye component (probability 0.997). With 64 components it explains none (0.0%, where the paper has 4.1%) and no component reaches the eye threshold (largest probability 0.09), with or without the breaks. The failure is the same in kind. The reason is visible above: two interpolated channels and the average reference leave three components with almost no variance, and the last is zero up to rounding. Its weight in the unmixing matrix is so large that the pseudo-inverse discards all but three of the 64 directions, so the back-projected data, and the cleaned ERP, are zero. How much survives depends on rounding, so 4.1% cannot be expected to repeat. The weights were still changing by about one part in a thousand per pass when the fit was stopped.",
'supp-b-ica-lowpass-similar':"reproduced, on the measure the criterion assumes.** The two fits explain 96.1% and 96.6%. The cleaned ERPs differ from each other by 0.38 uV (root mean square), less than either differs from the ERP without ICA (0.86 and 0.91 uV), and correlate at 0.97. The difference is about a quarter of the ERP's own size, so \"almost identical\" is too strong for copies made from the unfiltered data; for copies made as the paper's script makes them it is 0.09 uV. ICLabel removes 13 components with the 100 Hz copy and 2 with the 40 Hz copy.",
'fig7-invariance-no-gain-poi':"not reproduced, on the comparison of intervals the criterion uses.** For Wasserstein distance no optimised variant has an 89% HDI wholly above that of the default one; the largest gain is 0.033 (RST). For Jaccard distance the variant optimised for rotation and scale does: its lower bound is 0.006 above the default's upper bound, under all five seeds and both readings of O1, a gain of 0.045. With samples averaged over time (V1) no variant is above the default, as in the paper.",
'fig7a-p1-gromov-lowest':"reproduced under reading (b).** All eight Wasserstein variants correlate more in the 80 to 130 ms window (0.142 to 0.193) than in the later one, and Gromov-Wasserstein distance is the lowest of the nine (0.111). Reading (a) does not hold: only two of the eight reach the lower bound of the noise ceiling.",
'fig7b-p1-jaccard-variability':"reproduced.** The Jaccard medians span 0.113 and the Wasserstein medians 0.052, scale-optimised Jaccard distance is the best (0.193), and six of the seven invariant variants are below the default one.",
'fig7b-jaccard-translation-worst':"reproduced.** The translation-only variant is the second lowest of the eight Jaccard variants (0.038), next to translation with scale (0.036), in the main analysis and with V1, V2 or both.",
'fig7-wasserstein-outperforms-jaccard':"reproduced, under reading (b) only.** Over both windows Wasserstein distance is higher in 10 of 16 pairs. In the 150 to 225 ms window alone it is higher in 4 of 8, which is not more than half. With samples averaged over time it is higher in 8 of 8 there.",
'fig7a-gromov-later':"reproduced.** Gromov-Wasserstein distance is below all eight Wasserstein variants at 80 to 130 ms, has a local peak in the bin centred on 155 ms (0.137 against at most 0.097), and is above the best of them in 62 of the 83 bins from 170 ms.",
}
HEAD1=f'''# Reproducing Taylor et al. (2025) from OPENNEURO:ds005594

**Paper.** Taylor JE, Sinn R, Iaia C, Fiebach CJ (2025). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. *Neurobiology of Language*. [doi:10.1162/nol.a.19](https://doi.org/10.1162/nol.a.19). The claims file was written from the full text in PubMed Central (PMC12534030), the supplement and the authors' code.

**Dataset.** [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005594.v1.0.3. The paper cites no version. This is the newest one; its change log gives only text changes since 1.0.0 (font name, link to the preprint). EEG of 16 people who judged whether a character was a letter; 15 are analysed.

**Three notebooks.** This one checks the data and tests the claims on preprocessing, the planned analysis, the time course and the control variables. `ica_and_distance_checks.ipynb` has the ICA of Supplement B and checks of the methods, `geometric_variants.ipynb` Figures 7 and 8.

**Outside inputs, and what could not be had.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa) refused every request from the machines of both author runs (HTTP 403), though it answered the verifier of the first round. It holds the stimulus font (Arial Light), the authors' phoneme transcriptions and the neural-network RDMs. In their place:
- the letters are drawn in **a stand-in font**, Arimo made lighter along its weight axis (`letter_models.py` says how the amount was fixed, before any comparison with neural data); four other fonts are shown;
- the phonemes are standard German transcriptions (`controls.py`); word counts are SUBTLEX-DE from the first author's public repository `orthoPE`;
- the claims on neural networks are blocked.

So every claim with "yes" under "Stand-in letters" rests on an assumption about the letter images, although the paper's own test needs nothing but the dataset and the font. Several of these outcomes change with the font, and each section says so.

**Main analysis and variants.** The Methods decide the main analysis. The paper's code, as the claims file describes it, departs from them: V1 averages the samples of a window where the Methods concatenate them, V2 mislabels the last four letters, V3 and V6 (here "code") fit the ICA to other data. These are shown for every claim they touch.

{HEADTAB}
'''
PRE='''## Preprocessing

P of the claims file, in `letters_eeg.py`, for the 15 participants, once as the Methods say ("P") and once with V3 and V6 ("code"): the 1 to 100 Hz copy is made from the data already filtered to 0.1 to 40 Hz, and the ICA leaves out the spans the files mark BAD, which are the breaks and half a second around each key press. Seed 97 is the paper's. The ICA comparisons of Supplement B, and the check of the compiled infomax, are in `ica_and_distance_checks.ipynb`.

A key press rejected through the files' `BAD keypress` spans (250 ms on either side) is the same rule as reading (a) of O1.
'''
AFTER12='''

The two pipelines clean the data very differently. The Methods' copy up to 100 Hz lets ICLabel find many muscle components (96 of the 123 removed), while the code's copy, already filtered at 40 Hz, gives 3 of 32. Eye components are removed in every participant by both. Fewer or more removed components change the planned correlations by at most 0.01 in the tables below.'''
BLOCKED='''## Blocked claims

- **fig8-anns-similar-to-wasserstein, fig8-architectures-compared, fig8-deep-not-final-layers** (`other`). They need the RDMs of six networks. These are public, but only in the authors' repository, which refused every request from this attempt's machine. Two of the six networks (trained on ImageNet alone) are public elsewhere, and `geometric_variants.ipynb` shows what the criteria give for those two.
- **supp-g-ann-letter-accuracy** (`data_missing`). It needs the authors' trained networks. The paper names no deposit of them, and the reader of the code found none in the repository.
'''
SUM1=f'''## Summary

{FAIL}

{SUMTAB}

**How the analysis differs from the paper's.** The letters are drawn in a stand-in font. For the planned Wasserstein distance, blocks of 2 x 2 pixels are merged after drawing and aligning at 250 pixels. The geometric optimiser alternates between the transport plan and the transformation. The phoneme transcriptions are not the authors'. The posterior is sampled without Stan.

**What decides most differences.** The Methods concatenate the samples of the 150 to 225 ms window; the code averages them. With averaged samples the noise ceiling is close to the paper's figure, the Jaccard correlation falls to near zero (0.009, paper 0.014), its partial correlation turns negative (-0.012, paper -0.011), the Bayes factor for Wasserstein over Jaccard distance is 34 (paper 23.37), and the pattern survives the control variables. With concatenated samples none of this holds. The outcomes for Figure 4 that fail therefore probably reflect the paper's text and code disagreeing, not the data. The noise ceiling does not depend on the font.

**What rests on the font.** With concatenated samples the order of the two distances in the planned window depends on the font: Jaccard is slightly higher with the main stand-in, Wasserstein with the four others. The outcomes of fig4-jaccard-correlation, fig4-partial-wasserstein, fig4-h2-wasserstein-above-jaccard, supp-f-prior-sensitivity and supp-d-all-channels-similar would be better with another font, and those of fig4-h1-wasserstein-positive and fig5a-early-peak worse with some. Only the paper's own font can settle them.

**The dataset.** Subjects, trials and bad channels match the paper. The files hold no stimulus images or font, no electrode positions, and no marker where sub-01's two recordings are joined; `BAD incorrect` rows repeat trials.
'''
INFOMAX_TEXT='''The two agree: the same 13 components are removed, every map matches at 1.0000, and the cleaned ERPs differ by 0.0004 uV. The compiled version stops at the usual rule after 132 passes, while MNE's own runs to the limit of 500; the extra passes change nothing that matters here.'''
EXACT_TEXT='''Merging blocks of pixels changes the distances by far less than one percent, so the planned Wasserstein distances are those of the paper's 250 pixels for the font used. Letters of 100 pixels are a poorer substitute, because the peak of the cross-correlation jumps for some pairs. The first round's distances had this fault, and they are no longer used.'''
SUMMARY2=f'''## Summary

{FAIL}

| Claim | Data | Outcome |
|---|---|---|
| supp-b-ica-64-components-fail | dataset | partially reproduced |
| supp-b-ica-lowpass-similar | dataset | reproduced |

The compiled infomax gives the same result as MNE's own, and merging pixels leaves the Wasserstein distances essentially unchanged. The table of all claims is in `reproduce_taylor_2025.ipynb`.'''
FIG8_TEXT='''For these two networks the criteria would mostly fail. The best CORnet-Z layer overlaps the best Wasserstein variant in both windows, but the best ResNet-50 layer lies below it in both (0.056 against 0.098, and 0.127 against 0.193). The two networks overlap in the 150 to 225 ms window only. The best layer is in the second half and not the last in one of the four cases (V4 of CORnet-Z at 80 to 130 ms). This says nothing about the networks trained on letters, which may align better, so the claims remain blocked. The letter j is taller than the image at this font size and is cut at both ends.'''
SUMMARY3=f'''## Summary

{FAIL}

| Claim | Data | Outcome |
|---|---|---|
'''+"\n".join(f"| {c} | {next(x for x in claims if x['id']==c).get('data','dataset').replace('_',' ')} | {o.replace('_',' ')} |" for c,o in O.items() if c.startswith(('fig7','fig8')))+'''

The letters are drawn in a stand-in font. The Wasserstein optimiser alternates between the transport plan and the transformation, where the paper runs Nelder-Mead on the distance itself. Where the main analysis and the paper differ, averaging the samples over time (V1), as the paper's code does, brings the paper's result back. The table of all claims is in `reproduce_taylor_2025.ipynb`.'''
E
cat >> $TMPDIR/build.py <<'E'
E
python3 - <<'E'
p='/tmp/claude-1001/build.py'; s=open(p).read()
s=s.replace("X=runpy.run_path(str(tx)) if tx.exists() else {}","X=runpy.run_path(str(tx))\nput(C[0],X['HEAD1']); put(C[9],X['PRE']); put(C[103],X['BLOCKED']); put(C[104],X['SUM1'])\nAFTER=md(X['AFTER12'].strip())\nnb1.insert(13,AFTER)")
s=s.replace("cur in X.get('RESULTS',{}): put","cur in X['RESULTS']: put").replace("import pathlib,runpy","import pathlib,runpy",1)
open(p,'w').write(s)
E
python3 $TMPDIR/build.py; grep -c TODO entries/taylor-2025/*.ipynb; python3 - <<'E'
import json
for n in ('reproduce_taylor_2025','ica_and_distance_checks','geometric_variants'):
    c=json.load(open(f'entries/taylor-2025/{n}.ipynb'))['cells']; print(n,[(i,x['cell_type'][0],''.join(x['source'])[:38].replace('\n',' ')) for i,x in enumerate(c)][:17])
    for x in c:
        t=''.join(x['source'])
        if x['cell_type']=='markdown' and ('—' in t or 'rather' in t.lower()): print('STYLE',t[:80])
E
cat > $TMPDIR/ex16.py <<'E'
import sys,json; sys.path.insert(0,'entries/taylor-2025')
if __name__=='__main__':
    import numpy as np,pandas as pd,time; from scipy.stats import spearmanr; import letter_models as M, rsa_stats as R
    t=time.time(); clock=lambda: time.time()-t
    c=json.load(open('entries/taylor-2025/ica_and_distance_checks.ipynb'))['cells']
    exec([''.join(x['source']) for x in c if 'exact = M' in ''.join(x['source'])][0])
E
date -u; $TMPDIR/dv/bin/python $TMPDIR/ex16.py; date -u
```

```
entries/taylor-2025/geometric_variants.ipynb:0
entries/taylor-2025/ica_and_distance_checks.ipynb:0
entries/taylor-2025/reproduce_taylor_2025.ipynb:0
reproduce_taylor_2025 [(0, 'm', '# Reproducing Taylor et al. (2025) fro'), (1, 'c', 'import os os.environ["OMP_NUM_THREADS"'), (2, 'm', '## Data check'), (3, 'c', 'meta = L.read_tsv(files, "participants'), (4, 'c', 'events = {s: L.read_tsv(files, L.prefi'), (5, 'm', 'The 15 analysed participants match the'), (6, 'c', '# sub-01: trials lost when the recordi'), (7, 'c', "# 'BAD incorrect' rows repeat the tria"), (8, 'c', '# the snapshot holds no stimulus image'), (9, 'm', '## Preprocessing  P of the claims file'), (10, 'c', 'eeg = L.run_tasks(files, [("process", '), (11, 'c', 'KW = {"main": {}, "V1": dict(v1=True),'), (12, 'c', '# which components were removed, by IC'), (13, 'm', 'The two pipelines clean the data very '), (14, 'm', 'Every participant has a clear evoked r'), (15, 'm', '## preprocessing-epochs-kept  After pr'), (16, 'c', 'def tally(v, reading):     q = [r["out')]
ica_and_distance_checks [(0, 'm', '# Taylor et al. (2025), OPENNEURO:ds00'), (1, 'c', 'import os os.environ["OMP_NUM_THREADS"'), (2, 'c', 'e = L.read_tsv(files, L.prefix(12) + "'), (3, 'c', 'def task(n, hi, source="raw", mask="P"'), (4, 'm', '## supp-b-ica-64-components-fail  For '), (5, 'c', 'def line(d):     c = d["prob"].argmax('), (6, 'm', '**Result: partially reproduced.** With'), (7, 'm', '## supp-b-ica-lowpass-similar  Fitting'), (8, 'c', 'for src, m, seed in [("raw", "P", 97),'), (9, 'm', '**Result: reproduced, on the measure t'), (10, 'm', '## Components removed for sub-12  Each'), (11, 'c', 'info = mne.create_info(list(mine["name'), (12, 'm', "## The compiled infomax against MNE's "), (13, 'c', 'A, B = mine["maps"] / np.linalg.norm(m'), (14, 'm', 'The two agree: the same 13 components '), (15, 'm', '## How exact the Wasserstein distances'), (16, 'c', 'rng = np.random.default_rng(R.seed_of(')]
geometric_variants [(0, 'm', '# Taylor et al. 
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/texts.py'; s=open(p).read()
s=s.replace("its partial correlation is about half as large","its partial correlation is a half to two thirds as large").replace("its lower bound is 0.006 above","its lower bound is about 0.006 above")
open(p,'w').write(s)
p='/tmp/claude-1001/build.py'; s=open(p).read()
s=s.replace("smallest gap that a rank depends on is relative; ranks that change by more than 5 of 435: ","pairs whose rank changes by more than 5 places of 435: ").replace(".sum())} pairs\")\na, b","}.sum())}\")\na, b") if False else s.replace("smallest gap that a rank depends on is relative; ranks that change by more than 5 of 435: ","rank changes of more than 5 places of 435: ")
open(p,'w').write(s)
import runpy
X=runpy.run_path('/tmp/claude-1001/texts.py'); O=X['O']; nb=X['nbof']; C=[c['id'] for c in X['claims']]
lab=lambda c:{'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked: data missing' if c.startswith('supp-g') else 'Blocked: other (public, but the server refused access)'}[O[c]]
open('entries/taylor-2025/README.md','w').write(f'''# Taylor, Sinn, Iaia & Fiebach (2025) from OpenNeuro ds005594

Tests the findings of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on
[OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), EEG of 15 people reading single letters.

**The letters are drawn in a stand-in font.** The paper's Arial Light is in the authors' GIN repository, which refused
access, so every outcome that uses a letter-shape distance rests on that assumption, and several change with the font.

| Claim | Outcome |
|---|---|
'''+'\n'.join(f'| {c} | {lab(c)} |' for c in C)+f'''

{X['FAIL']}

Most differences follow from one choice. The Methods concatenate the samples of the time window, and the paper's code
averages them. The main analysis follows the Methods; the averaged version, shown as V1, is close to the paper's numbers,
so these differences probably reflect the paper's text and code disagreeing, not the data.

Checks made on the data: participants, trials and bad channels against the paper; distinct recordings; the event times
against the evoked response of each participant.

- `reproduce_taylor_2025.ipynb`: data checks, preprocessing, planned analysis, time course, control variables, and the
  summary of all claims (about 40 minutes, most of it preprocessing).
- `ica_and_distance_checks.ipynb`: the ICA of Supplement B, and checks of the infomax and of the distances (about 30 minutes).
- `geometric_variants.ipynb`: Figure 7, and Figure 8 for the two public networks (about 50 minutes).
- `letters_eeg.py`: streaming and preprocessing. `letter_models.py`: letter images and distances. `rsa_stats.py`: neural
  RDMs and the Bayesian models. `controls.py`: the control RDMs. `networks.py`: the two ImageNet networks.
- The attempt record is [`attempts/taylor-2025-01.yaml`](../../attempts/taylor-2025-01.yaml).
''')
p='entries/taylor-2025/entry.yaml'; s=open(p).read()
s=s.replace('''  runtime_minutes: 60
''','''  runtime_minutes: 40
- path: ica_and_distance_checks.ipynb
  title: The ICA of Supplement B and checks of the methods, OpenNeuro ds005594
  runtime_minutes: 30
- path: geometric_variants.ipynb
  title: Geometric invariance (Figure 7) in Taylor et al. (2025), OpenNeuro ds005594
  runtime_minutes: 50
''').replace("- controls.py\n","- controls.py\n- networks.py\n")
open(p,'w').write(s)
E
python3 $TMPDIR/build.py; python tools/entry.py check entries/taylor-2025; curl -s -o /dev/null -w "GIN %{http_code}\n" https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/raw/master/Arial-Lgt.ttf; python tools/entry.py lock entries/taylor-2025 | tail -1; git status --short; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,runpy
X=runpy.run_path('/tmp/claude-1001/texts.py'); O=X['O']; nb=X['nbof']; R=X['RESULTS']
p='attempts/taylor-2025-01.yaml'; import subprocess
d=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+p]))
Q="Question for the authors. Were the vectors behind the printed numbers concatenated over the 75 samples, as the Methods say, or averaged over time, as 03_get_neural_rdms.py is reported to do?"
FONT="The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403 to every request of both author runs, though it answered the verifier). Assumed that Arimo, an open font with Arial's metrics, made lighter along its weight axis by 0.73 of the step from bold to regular, stands in for it. The amount makes the mean ink per letter equal to that of Supplementary Figure 8. It replaces the first round's stand-in (Arimo with eroded strokes), as its ink per letter agrees better with that figure, and it was chosen before it was compared with neural data. Four other fonts are shown."
FONT7="The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403 to every request of both author runs, though it answered the verifier). Assumed that Arimo made lighter along its weight axis, matched to the ink of Supplementary Figure 8 before any comparison with neural data, stands in for it, drawn at the 75 pixels of the claims file. One other font, Roboto Light, is shown at 50 pixels."
WASS="For the Wasserstein distance the letters are drawn and aligned at the paper's 250 pixels, and the mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact transport, which takes hours without this. On eight pairs the result is within 0.06% of the exact one."
SAMP="The posterior is sampled with an independence Metropolis chain in place of Stan, a standard choice."
O1="Which responses drop an epoch is open (O1); both readings were run and give the same outcome."
PHON="The phoneme transcriptions are standard German ones chosen to match the features drawn in Supplementary Figure 8, as the authors' epitran mapping and letter-name transcriptions could not be fetched. SUBTLEX-DE counts come from a copy in the first author's public repository; they are about 15% above those in Supplementary Figure 8."
OPT="The optimiser alternates between the transport plan and the transformation for Wasserstein distance, from the five starting values per dimension of the Methods for rotation and scale and from the meeting of the centres of mass for translation, and keeps the default position when it is better. The paper runs Nelder-Mead on the distance itself. The code's optimiser could not be read."
plain=lambda c: R[c].split('** ',1)[1].replace('"',"'") if c in R else None
F4=['fig4-h1-wasserstein-positive','fig4-jaccard-correlation','fig4-partial-wasserstein','fig4-partial-jaccard','fig4-h2-wasserstein-above-jaccard']
MEAS={'preprocessing-epochs-kept':[1.16,8.67,0,45,20,25],'fig2d-model-rdm-correlation':0.614,'fig4-h1-wasserstein-positive':0.036,'fig4-jaccard-correlation':0.040,'fig4-partial-wasserstein':0.015,'fig4-partial-jaccard':0.023,'fig4-noise-ceiling':[0.235,0.387],'fig5a-early-peak':[0.156,100,0.1205,110],'fig5b-partial-peaks':[0.113,100,0.061,290],'fig7a-gromov-later':155}
SEED={'fig4-h1-wasserstein-positive':"The seeds change the medians by 0.0001 at most.",'fig4-h2-wasserstein-above-jaccard':"The five seeds give 0.54 to 0.55.",'supp-b-ica-lowpass-similar':"Four more seeds were run for the 32-component fits.",'fig5a-early-peak':"The five seeds give Jaccard heights of 0.1205 to 0.1207."}
EXTRA={'preprocessing-epochs-kept':" Question for the authors. Were letter trials with a key press excluded? 'Epochs were excluded if the participant responded to no-go (i.e., letter) trials' (Preprocessing) does not fit a largest value of 43, which is the number of letter trials missing from sub-01's recording.",'supp-b-ica-lowpass-similar':" Question for the authors. How was the similarity judged?"}
for o in d['outcomes']:
    c=o['claim']; o['outcome']=O[c]
    if O[c]=='blocked': continue
    o['notebook']=nb(c)+'.ipynb'
    if c in R: o['notes']=plain(c)+(' '+SEED[c] if c in SEED else '')+EXTRA.get(c,'')+(' '+Q if c in F4[1:]+['fig4-noise-ceiling','supp-d-controls-do-not-explain','supp-f-prior-sensitivity'] and c!='fig4-noise-ceiling' or c=='fig4-noise-ceiling' and True and ' '+Q or '')
    if c in MEAS: o['measured']=MEAS[c]
    if c.startswith('supp-d') : o['deviations']=[FONT,WASS,PHON,SAMP,O1]
    elif c.startswith('fig7'): o['deviations']=[FONT7,OPT,SAMP,O1]
    elif c in F4 or c.startswith('fig5'): o['deviations']=[FONT,WASS,SAMP,O1]
    elif c=='supp-f-prior-sensitivity': o['deviations']=[FONT,WASS,SAMP,"Which responses drop an epoch is open (O1), and only reading (a) was run for this claim. Reading (b) changes the four planned correlations of Figure 4 by at most 0.0003."]
    elif c=='fig2d-model-rdm-correlation': o['deviations']=[FONT,WASS]
    elif c=='supp-b-ica-64-components-fail': o['deviations']=["The 64-component fit was stopped 60 passes after its last restart, when its weights still changed by about one part in a thousand per pass."]
    elif c=='supp-b-ica-lowpass-similar': o['deviations']=o['deviations'][:1]
    elif c=='preprocessing-epochs-kept': o['deviations'][1]="The extended infomax was run in a compiled version with 32-bit data and the random numbers of seed 97 in another order; on sub-12 it gives the same components as MNE's own. Electrode positions are MNE's standard_1005 template."
def out(c): return next(o for o in d['outcomes'] if o['claim']==c)
add=lambda c,t: out(c).__setitem__('notes',out(c)['notes']+' '+t)
out('fig5b-partial-peaks')['deviations'].append("The criterion defines no partial outcome; the protocol's general definition is used.")
out('fig4-partial-wasserstein')['deviations'].append("The criterion defines no partial outcome; the protocol's general definition is used (an effect present but weaker).")
GIN="Needs the RDMs of six networks. They are public in the authors' GIN repository (stim_sim/ANNs), but that server refused every request from the machines of both author runs (HTTP 403, 'Request forbidden by administrative rules'), and no other copy was found. The verifier's machine was served, so a later attempt can test this claim. "
P8={'fig8-anns-similar-to-wasserstein':"For the two public networks, trained on ImageNet alone, and letters in the stand-in font, the best CORnet-Z layer overlaps the best Wasserstein variant in both windows and the best ResNet-50 layer in neither.",
'fig8-architectures-compared':"For the two public networks, trained on ImageNet alone, the best layers overlap in the 150 to 225 ms window and not in the 80 to 130 ms window. The part on training sets cannot be tested with them.",
'fig8-deep-not-final-layers':"For the two public networks, trained on ImageNet alone, the best layer is in the second half and not the last in one of the four cases (V4 of CORnet-Z at 80 to 130 ms)."}
for c,t in P8.items():
    o=out(c); o['blocked_by']='other'; o['notes']=GIN+t+" This is a third of the networks the criterion names and decides no outcome (geometric_variants.ipynb, cell tagged fig8-public-networks)."
d['inputs'][0]['what']="Stand-in fonts for the letter images (Arimo, Roboto and Open Sans, variable fonts), in place of the paper's Arial Light. The main one is Arimo, made lighter in the notebook."
d['inputs']+=[dict(what="ResNet-50 weights trained on ImageNet (torchvision IMAGENET1K_V2), for a partial look at Figure 8.",source="https://download.pytorch.org/models/resnet50-11ad3fa6.pth (the name carries the start of the file's SHA-256, which is checked)"),
 dict(what="CORnet-Z weights trained on ImageNet, for a partial look at Figure 8.",source="https://s3.amazonaws.com/cornet-models/cornet_z-5c427c9c.pth (the name carries the start of the file's SHA-256, which is checked)")]
f=d['findings']
f[0]['statement']=f[0]['statement'].replace("refused access.","refused every request from this attempt's machines.")
i=next(i for i,x in enumerate(f) if x['kind']=='code_mismatch')
f[i]['statement']="The Methods concatenate the samples of the 150 to 225 ms window into each letter's vector; the authors' code, as the claims file describes it, averages them over time. The noise ceiling, which uses no model and no font, is 0.235 to 0.387 with concatenation and 0.094 to 0.302 with averaging; the paper's Figure 4 shows about 0.085 to 0.297. With letters in a stand-in font, averaging also gives values near the printed ones for Jaccard distance (0.009, printed 0.014; partial -0.012, printed -0.011) and for the Bayes factor of H2 (34, printed 23.37), and concatenation does not (0.040, 0.023 and 0.54). The printed numbers therefore appear to come from averaged vectors. "+Q
i=next(i for i,x in enumerate(f) if x['kind']=='methods_unavailable')
f[i]['statement']=f[i]['statement'].replace("refused every automated request from this attempt (HTTP 403).","refused every request from the two machines on which this attempt was made (HTTP 403), though it answered the verifier's.")
# ---- round 1
rep=open('transcripts/taylor-2025/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| (\w+)(?: \((\w+)\))? \| (.*?) \|$',rep,re.M); rows=[r for r in rows if r[0] in O]; assert len(rows)==33,len(rows)
old={o['claim']:o['outcome'] for o in yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+p]))['outcomes']}
NF="The letters are now drawn in a stand-in font closer to Arial Light and aligned at 250 pixels (problems 1 and 2). The real font could not be used, as GIN still refused this machine. "
CH=lambda c: f"Changed from {old[c].replace('_',' ')} to {O[c].replace('_',' ')}. "
RESP={
'preprocessing-epochs-kept':"No change of outcome. Added the list of excluded epochs with reason, channel and key-press time, and a table of the removed ICA components with class and probability (problem 10).",
'preprocessing-channels-interpolated':"No change.",'supp-c-no-exclusions':"No change.",
'supp-b-ica-64-components-fail':"No change of outcome. Problem 6 is right. The notebook now runs V6, prints the variances, the singular values and the weight change per pass, and explains the 0.00%, which comes from a pseudo-inverse that discards all but three directions. The claim that the weights no longer move was wrong and is withdrawn.",
'supp-b-ica-lowpass-similar':"No change of outcome. Three more seeds were run, the removed components of sub-12 are shown with class, probability and map, and the compiled infomax is compared with MNE's own on this participant.",
'fig2d-model-rdm-correlation':NF+"No change of outcome. The notebook compares the merged-pixel distances with the exact solution at 250 pixels on eight pairs.",
'fig4-h1-wasserstein-positive':NF+"No change of outcome. The median is now 0.036, near the paper's value, and the notes say which fonts put it outside the tolerance.",
'fig4-jaccard-correlation':CH('fig4-jaccard-correlation')+NF+"With them the Jaccard median is no longer below the Wasserstein median, which the partial outcome needs. The conclusion says that with the four other fonts it would stay partial, and that the mismatch probably reflects the paper's text and code disagreeing (problem 4).",
'fig4-partial-wasserstein':CH('fig4-partial-wasserstein')+NF+"With them the median is 0.015, its HDI includes zero and it is below that of Jaccard distance. The results with the other fonts and with V1 are given.",
'fig4-partial-jaccard':NF+"No change of outcome. The conclusion now says that the mismatch probably reflects the paper's text and code disagreeing, not the data (problem 4).",
'fig4-h2-wasserstein-above-jaccard':CH('fig4-h2-wasserstein-above-jaccard')+NF+"With them both Bayes factors are 0.54, below 1. The results with the other fonts (1.8 to 10.6) and with V1 (34) are given, and the conclusion says that the mismatch probably reflects the paper's text and code disagreeing.",
'fig4-noise-ceiling':"No change of outcome. The conclusion now says that the mismatch probably reflects the paper's text and code disagreeing, not the data (problem 4).",
'supp-f-prior-sensitivity':CH('supp-f-prior-sensitivity')+"The pattern is absent from the planned model with the new stand-in font and 250-pixel alignment, so it is absent for all 50 values. The estimates themselves are as robust as the paper says.",
'supp-d-controls-do-not-explain':NF+"No change of outcome. V2 alone, reading (b) of O1, four other fonts and four more seeds were added (problem 9).",
'supp-d-visual-size-early':NF+"No change of outcome. V1 and V2 alone, reading (b) and a second font were added.",
'supp-d-letter-frequency-late':"No change of outcome. The conclusion now gives the number of early bins whose HDI excludes zero on either side (30 of 50). V1 and V2 alone, reading (b) and a second font were added.",
'supp-d-no-phonological-effect':"No change of outcome. V2 alone and the code's ICA with concatenated samples were added; in the second the letter-name HDIs lie just above zero, and the conclusion says so.",
'supp-d-all-channels-similar':CH('supp-d-all-channels-similar')+NF+"The pattern held barely, as the verifier says, and with them the partial median of Jaccard distance is 0.0015, no longer below zero, so part (b) fails. It holds with the four other fonts.",
'fig5a-early-peak':CH('fig5a-early-peak')+NF+"With them the Jaccard height is 0.1205, just inside the limit. As problem 5 asks, it was run with four other fonts, four more seeds, reading (b) of O1 and bins one sample later, and the conclusion says which of them fail.",
'fig5b-partial-peaks':NF+"No change of outcome. The conclusion and the deviations now say that the criterion defines no partial outcome.",
'fig5a-poi-difference':NF+"No change of outcome. The conclusion now says that the difference vanishes from 190 ms.",
'fig5c-evidence-periods':NF+"No change of outcome. The conclusion and the notes now say that the evidence is not specific to the two periods, count the bins before onset and from 0 to 60 ms, and name the 6525 rows treated as independent (problem 7).",
'fig5a-jaccard-negative-late':NF+"No change of outcome.",
'fig7-invariance-no-gain-poi':CH('fig7-invariance-no-gain-poi')+NF+"With them the Jaccard variant RS lies wholly above the default, by about 0.006. As problem 5 asks, it was run with four more seeds, reading (b) of O1 and a second font. An optimised distance can no longer exceed the default one (problem 8).",
'fig7a-p1-gromov-lowest':NF+"No change of outcome. An optimised distance can no longer exceed the default one (problem 8).",
'fig7b-p1-jaccard-variability':NF+"No change of outcome.",
'fig7b-jaccard-translation-worst':NF+"No change of outcome. T is now the second lowest of eight, next to ST.",
'fig7-wasserstein-outperforms-jaccard':NF+"No change of outcome, but it now rests on reading (b), 10 of 16 pairs, as reading (a) gives 4 of 8.",
'fig7a-gromov-later':NF+"No change of outcome.",
}
B8="The reason is changed to other, as the verifier gives it. GIN still refused every request from this machine, so the RDMs could not be read. The two public networks were run and their results are shown as a partial look."
for c in P8: RESP[c]=B8
RESP['supp-g-ann-letter-accuracy']="No change."
assert all(old[r[0]]==r[1] for r in rows)
d['verifications']=[dict(date='2026-12-29',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
  reviewed="Round 1. The executed notebook without its conclusions, the helper modules and the claims file, as committed in e19b9eb6.",
  results=[dict(claim=c,agrees=True,outcome=v,reason=t.replace('`',''),response=RESP[c]) for c,v,_,t in rows])]
class D(yaml.SafeDumper):
    def ignore_aliases(self,x): return True
open(p,'w').write(yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']), [ (c,old[c],O[c]) for c in O if old[c]!=O[c]])
E
python3 $TMPDIR/rec.py && python tools/entry.py check entries/taylor-2025; grep -n "—\|rather" attempts/taylor-2025-01.yaml entries/taylor-2025/*.{py,md,yaml} | head; grep -n "Question for the authors" attempts/taylor-2025-01.yaml | wc -l; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/taylor-2025-01.yaml'))
for c in ('fig4-noise-ceiling','fig4-jaccard-correlation','supp-f-prior-sensitivity'): print([o['notes'] for o in d['outcomes'] if o['claim']==c][0],'\n')
E
date -u
```

```
File "/tmp/claude-1001/rec.py", line 22
    if c in R: o['notes']=plain(c)+(' '+SEED[c] if c in SEED else '')+EXTRA.get(c,'')+(' '+Q if c in F4[1:]+['fig4-noise-ceiling','supp-d-controls-do-not-explain','supp-f-prior-sensitivity'] and c!='fig4-noise-ceiling' or c=='fig4-noise-ceiling' and True and ' '+Q or '')
                                                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: expected 'else' after 'if' expression
9
With concatenated samples the noise ceiling is 0.235 to 0.387, above both medians but far from the paper's 0.085 to 0.297. With samples averaged over time (V1) it is 0.094 to 0.302, close to the figure. The noise ceiling uses no model RDM and no font, so this points to V1 as the way the printed numbers were made. Question for the authors. Were the vectors behind the printed numbers concatenated over the 75 samples, as the Methods say, or averaged over time, as 03_get_neural_rdms.py is reported to do? 

The Jaccard median (0.042) is below the Wasserstein median (0.053), but it is higher than the paper's 0.014 by more than the tolerance and its 89% HDI (0.023 to 0.063) excludes zero. With the samples of the window averaged, as the paper's code does (V1), it is 0.009 with an HDI that includes zero, as in the paper. Question for the authors. Were the vectors behind the printed numbers concatenated over the 75 samples, as the Methods say, or averaged over time, as 03_get_neural_rdms.py is reported to do? 

Wasserstein stays above Jaccard distance in both correlations, with its 89% HDI above zero, for all 50 values of eta. The medians move only for eta above about 100. 

Wed Dec 30 00:56:08 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/rec.py'; s=open(p).read()
a=s.index("+(' '+Q if c in F4[1:]"); b=s.index("\n",a)
s=s[:a]+"+(' '+Q if c in F4[1:]+['fig4-noise-ceiling','supp-d-controls-do-not-explain','supp-f-prior-sensitivity'] else '')"+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/rec.py && python tools/entry.py check entries/taylor-2025; grep -n "—\|rather" attempts/taylor-2025-01.yaml entries/taylor-2025/*.{py,md,yaml} | head; git diff --stat -- attempts; date -u
```

```
Counter({'reproduced': 17, 'not_reproduced': 7, 'partially_reproduced': 5, 'blocked': 4}) [('fig5a-early-peak', 'partially_reproduced', 'reproduced'), ('fig4-partial-wasserstein', 'reproduced', 'partially_reproduced'), ('supp-d-all-channels-similar', 'reproduced', 'partially_reproduced'), ('fig4-jaccard-correlation', 'partially_reproduced', 'not_reproduced'), ('fig4-h2-wasserstein-above-jaccard', 'partially_reproduced', 'not_reproduced'), ('supp-f-prior-sensitivity', 'reproduced', 'not_reproduced'), ('fig7-invariance-no-gain-poi', 'reproduced', 'not_reproduced')]
0 error(s)
 attempts/taylor-2025-01.yaml | 1069 +++++++++++++++++++++++++++---------------
 1 file changed, 695 insertions(+), 374 deletions(-)
Wed Dec 30 00:56:25 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/build.py'; s=open(p).read()
a=s.index("heavy = [task(64, 100), task("); b=s.index("'''+rms)")
s=s[:a]+'''heavy = [task(64, 100), task(64, 100, mask="V6")]                 # double precision and much memory: one at a time
light = [task(32, h, src, m) for src, m in (("raw", "P"), ("0.1-40", "P"), ("raw", "V6")) for h in (100, 40)]
light += [task(32, h, seed=97 + k) for k in (1000, 2000, 3000, 4000) for h in (100, 40)] + [task(32, 100, own_mne=True)]
with ThreadPoolExecutor(2) as both:
    a, b = both.submit(L.run_tasks, files, heavy, 1), both.submit(L.run_tasks, files, light, 2)
    heavy, light = a.result(), b.result()
own, light = light[-1], light[:-1]
mine, ica = light[0], heavy + light
print(clock(), "fits with 64 components:", len(heavy), "; with 32:", len(light), "; with MNE's own infomax: 1")
'''+s[b:]
s=s.replace('''nb2=[md(''','''IMP2=IMP.replace("import warnings\\n","import warnings\\nfrom concurrent.futures import ThreadPoolExecutor\\n",1)
nb2=[md(''').replace("code(IMP),\ncode('''e = L","code(IMP2),\ncode('''e = L")
open(p,'w').write(s)
E
python3 $TMPDIR/build.py; sed -i 's/exact = M/exact = M/; s/if c\[.cell_type.\]!=.code.: continue/if c["cell_type"]!="code" or "exact = M" in "".join(c["source"]): continue/' $TMPDIR/dev.py
$TMPDIR/dv/bin/python $TMPDIR/dev.py ica_and_distance_checks 2>&1 | grep -A2 "#### 3\|^compiled\|Error" ; python tools/entry.py check entries/taylor-2025; grep -c "ThreadPool" entries/taylor-2025/ica_and_distance_checks.ipynb; date -u
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/taylor-2025 --max-minutes 80 2>&1 | tail -15; date -u; ls -la executed/taylor-2025
```

```
#### 3  t=0
[0.0 min] fits with 64 components: 2 ; with 32: 14 ; with MNE's own infomax: 1

--
compiled: 132 passes, 1.9 min; MNE's own: 500 passes, 3.3 min (whole task, reading included)
variance explained 96.076% and 96.076%
maps matched one to one: True; correlation of the matched maps 1.0000 or higher; largest difference of an ICLabel probability 0.006
0 error(s)
2
Wed Dec 30 00:57:04 UTC 2026
```

```
Wed Dec 30 00:57:04 UTC 2026
Installed kernelspec registry-taylor-2025 in executed/taylor-2025/.venv/share/jupyter/kernels/registry-taylor-2025
0 error(s)
pass  reproduce_taylor_2025.ipynb  (2083 s)
pass  ica_and_distance_checks.ipynb  (1691 s)
pass  geometric_variants.ipynb  (2725 s)
Wed Dec 30 02:45:50 UTC 2026
total 960
drwxr-xr-x 3 runner runner   4096 Dec 30 02:45 .
drwxr-xr-x 3 runner runner   4096 Dec 29 23:06 ..
-rw-r--r-- 1 runner runner    656 Dec 30 02:45 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 00:57 .venv
-rw-r--r-- 1 runner runner 196409 Dec 30 02:45 geometric_variants.ipynb
-rw-r--r-- 1 runner runner 310702 Dec 30 02:00 ica_and_distance_checks.ipynb
-rw-r--r-- 1 runner runner 451945 Dec 30 01:32 reproduce_taylor_2025.ipynb
-rw-r--r-- 1 runner runner    384 Dec 30 02:45 result.json
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
T='/tmp/claude-1001/'
for n,f in (('reproduce_taylor_2025','o1'),('ica_and_distance_checks','o2'),('geometric_variants','o3')):
    out=''
    for i,c in enumerate(json.load(open(f'executed/taylor-2025/{n}.ipynb'))['cells']):
        if c['cell_type']!='code': continue
        out+=f"\n#### {i} {c['metadata'].get('tags','')}\n"+''.join(''.join(o.get('text',[])) for o in c['outputs'] if o.get('name')!='stderr')
    open(T+f+'x.txt','w').write(out)
E
norm(){ grep -v "^$\|pci\|min\]\|^#### \|Figure" $1 | sed 's/np.float64(\([^)]*\))/\1/g;s/np.False_/False/g;s/np.True_/True/g;s/np.int64(\([0-9]*\))/\1/g'; }
norm $TMPDIR/o1.txt > $TMPDIR/a; norm $TMPDIR/o1x.txt > $TMPDIR/b; diff $TMPDIR/a $TMPDIR/b | cut -c1-220 | head -40
echo =====NB2; sed -n '/#### 3 /,$p' $TMPDIR/o2x.txt | grep -v "^$\|pci" | cut -c1-420
echo ====NB3; norm $TMPDIR/o3.txt > $TMPDIR/a; norm $TMPDIR/o3x.txt > $TMPDIR/b; diff $TMPDIR/a $TMPDIR/b | grep "^>" | cut -c1-420 | head -50
```

```
371,373c371,373
<    J          r = +0.0403 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]
<    BF H1 506, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
< seeds: [(0, 0.0363, 0.0403, 506.0, 0.6, 0.6), (1000, 0.0363, 0.0403, 596.5, 0.6, 0.6), (2000, 0.0362, 0.0403, 641.9, 0.6, 0.6), (3000, 0.0362, 0.0402, 526.5, 0.6, 0.6), (4000, 0.0363, 0.0403, 546.5, 0.6, 0.6)]
---
>    J          r = +0.0402 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]
>    BF H1 508, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
> seeds: [(0, 0.0363, 0.0402, 507.8, 0.6, 0.6), (1000, 0.0363, 0.0403, 596.5, 0.6, 0.6), (2000, 0.0362, 0.0402, 644.7, 0.6, 0.6), (3000, 0.0362, 0.0402, 528.4, 0.6, 0.6), (4000, 0.0363, 0.0403, 548.6, 0.6, 0.6)]
376c376
< ('P', 'a', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0305 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.029]   partial = -0.0117 [-0.032, +0.008]  | BF H1 111, H2a 32.1, H2b 32.1
---
> ('P', 'a', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0305 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.028]   partial = -0.0117 [-0.032, +0.008]  | BF H1 111, H2a 32.1, H2b 32.1
380c380
< ('P', 'b', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0304 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.029]   partial = -0.0116 [-0.032, +0.008]  | BF H1 111, H2a 31.6, H2b 31.6
---
> ('P', 'b', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0304 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.028]   partial = -0.0116 [-0.032, +0.008]  | BF H1 111, H2a 31.6, H2b 31.6
383c383
< ('code', 'a', 'main'):  W          r = +0.0353 [+0.015, +0.055]   partial = +0.0127 [-0.007, +0.033]  |  J          r = +0.0413 [+0.021, +0.061]   partial = +0.0248 [+0.005, +0.045]  | BF H1 420, H2a 0.4, H2b 0.4
---
> ('code', 'a', 'main'):  W          r = +0.0353 [+0.015, +0.055]   partial = +0.0127 [-0.007, +0.033]  |  J          r = +0.0413 [+0.021, +0.061]   partial = 
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 590,690p tools/entry.py; cat executed/taylor-2025/.clean-run.json; sed -n '/claim:fig7-inv/,$p' $TMPDIR/o3x.txt | grep -v "^$" | grep "^main\|^V1 \|^V2 \|^V1+V2\|^O1 b  J\|^Roboto\|+[0-9]*: \|seeds\|best\|overlap\|medians by" | cut -c1-430
```

```
Wed Dec 30 02:46:08 UTC 2026
            print(f"  {d}", file=sys.stderr)
        return 1
    print(f"{entry_dir.name}: every claim prints the same on Python {version}; entry.yaml and the lock now use it")
    return 0


def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
norm(){ grep -v "^$\|pci\|min\]\|^#### \|Figure" $1 | sed 's/np.float64(\([^)]*\))/\1/g;s/np.False_/False/g;s/np.True_/True/g;s/np.int64(\([0-9]*\))/\1/g'; }; norm $TMPDIR/o1.txt > $TMPDIR/a; norm $TMPDIR/o1x.txt > $TMPDIR/b; diff $TMPDIR/a $TMPDIR/b | grep "^>" | sed '1,18d' | cut -c1-330 | head -90; norm $TMPDIR/o1x.txt | grep -A12 "^MAIN"
```

```
> ('code', 'a', 'V1+V2')       BF H2a 54.13, H2b 54.13; median difference +0.0227 (plain), +0.0465 (partial); largest possible finite BF 143999
>   60 -0.012 -0.035 0.012 -0.035 -0.031  0.008 -0.054 -0.015    58.701
>  110  0.146  0.120 0.092  0.039  0.127  0.165  0.101  0.140   110.732
>  120  0.101  0.069 0.074  0.009  0.082  0.121  0.050  0.089   654.738
>  140  0.057  0.007 0.066 -0.036  0.037  0.076 -0.013  0.027       inf
>  150  0.055  0.023 0.052 -0.014  0.036  0.075  0.004  0.043   753.717
>  160  0.044  0.027 0.035 -0.001  0.025  0.064  0.007  0.046    17.493
>  190  0.015  0.014 0.008  0.006 -0.005  0.035 -0.007  0.033     1.190
>  200  0.016  0.022 0.003  0.016 -0.004  0.035  0.002  0.041     0.389
>  230  0.041  0.028 0.030  0.004  0.022  0.061  0.008  0.047     7.125
>  240  0.063  0.056 0.037  0.021  0.044  0.083  0.036  0.075     3.121
>  250  0.062  0.056 0.035  0.023  0.043  0.082  0.036  0.075     2.420
> O1 reading b     peak W 0.1563 at 100 ms, J 0.1212 at 110 ms; within tolerance True, True, True, True
> seed +1000       peak W 0.1559 at 100 ms, J 0.1206 at 110 ms; within tolerance True, True, True, True
> seed +3000       peak W 0.1558 at 100 ms, J 0.1205 at 110 ms; within tolerance True, True, True, True
> seed +2000       mean difference 150 to 220 ms +0.0118 (with the 220 ms bin +0.0105); largest from 130 to 230 ms 0.050 in the bin at 140 ms
> seed +4000       mean difference 150 to 220 ms +0.0118 (with the 220 ms bin +0.0105); largest from 130 to 230 ms 0.050 in the bin at 140 ms
> main             median BF 160 to 230 ms 1.233; holds for 70 to 100: least 4e+04, True; 60 to 90: least 58.7, True; 80 to 110: least inf, True; 130 to 160: least 753.7, True; 120 to 150: least 654.7, True; 140 to 170: least 17.49, True
> V1               median BF 160 to 230 ms 2.801; holds for 70 to 100: least 4999, True; 60 to 90: least 39.28, True; 80 to 110: least inf, True; 130 to 160: least 815.3, True; 120 to 150: least 688.7, True; 140 to 170: least 14.5
[... 39 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of reproduction attempt `taylor-2025-01` (entry `entries/taylor-2025`) in the registry at ` The task is `docs/protocol.md` step 6 ("Hand over for verification"), revision after **round 1** (report: `transcripts/taylor-2025/verifier-1-report.md`): fix each point or say why not; add asked-for outputs; change outcomes with reasons or record disagreement (allowed after round 1); re-run with `python tools/entry.py all entries/taylor-2025`; make every conclusion match the new numbers; record the round under `verifications` in `attempts/taylor-2025-01.yaml` (per claim: agrees, outcome, verifier's reason in its own words, my `response`).

Constraints from the user (still in force):
- "Do not commit or push: the workflow commits your changes."
- Do not change a claim's statement, expected values or criterion. Misreadings of the paper in the claims file go to `questions/taylor-2025.yaml` (the verifier found none, so no question file is needed).
- Keep the record's findings in their order, new ones at the end.
- Prose plain: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
- Run every command in the foreground and wait; time long commands on a subset first.
- Time: run started 22:59 UTC Dec 29, stopped 03:59 UTC Dec 30; at **03:14 UTC stop analysing and finish**. Check with `date -u`.
- Repeated harness message: make slow commands finish sooner without skipping checks, overloading the machine, or deleting things not created by me without looking/asking.
- System security/privacy: stay in the sandbox and with provided access; never put user/project personal details in outside requests; do not disguise the client or route around GIN's 403 block; untrusted downloads must not execute code; stage nothing.
- Final message: "a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why."

## 2. Key Technical Concepts
EEG preprocessing (MNE, ICLabel, compiled extended infomax), RSA with Jaccard / Wasserstein (POT exact transport) / Gromov-Wasserstein distances, Bayesian LKJ correlation model by independence Metropolis, variants V1 (time-averaging, code), V2 (mislabelled letters), V3+V6 ("code" ICA), O1 readings a/b, stand-in font, torch CPU for ResNet-50/CORnet-Z.

## 3. Files and Code Sections
All in `entries/taylor-2025/` unless noted (all my edits):
- `letter_models.py`: new main font `MAIN = "Arimo lightened (main)"` (`lighten()`, weight-axis extrapolation 0.73, chosen on Supp. Fig. 8 ink only: spread 4.2% vs 5.5%, rho 0.994 vs 0.982); other fonts Arimo eroded (round-1 main), Arimo regular, Roboto Light, Open Sans Light; `wasserstein_blocks` (draw/align at 250 px, merge 2x2 or 3x3 blocks); optimised distances capped at default position; top-left crop fix.
- `letters_eeg.py`: dropped-epoch list, nearest key, removed component classes, infomax trace, `own_mne` option, 64-component singular values etc. `rsa_stats.py`: `shift` argument.
- `networks.py` (new): ImageNet ResNet-50 V2 and CORnet-Z layer RDMs, hash-checked, restricted unpickler for the old format.
- Notebooks: `reproduce_taylor_2025.ipynb`, new `ica_and_distance_checks.ipynb`, new `geometric_variants.ipynb` (Fig 7, partial Fig 8 cell tagged `fig8-public-networks`).
- `README.md`, `entry.yaml` (3 notebooks, runtimes 40/30/50, helper networks.py), `requirements.in` (+fonttools, torch 2.16.0 cpu wheel), `requirements.lock.txt`.
- `attempts/taylor-2025-01.yaml`: fully rewritten by `$TMPDIR/rec.py` (`/tmp/claude-1001/rec.py`, reads the HEAD version and `texts.py`), with outcomes, notes, measured, deviations, inputs, updated findings 1, code_mismatch and first methods_unavailable, and the round-1 `verifications` (33 claims, all agrees: true, reasons copied from the report). Record edits do not require re-running the notebooks; **any edit to files in `entries/taylor-2025/` would invalidate the clean run (~1 h 49 min), so must be avoided now**.
- Generators in `/tmp/claude-1001/`: `build.py` (notebooks from `orig.ipynb`), `texts.py` (conclusions), `rec.py`; executed outputs extracted to `o1x.txt`, `o2x.txt`, `o3x.txt`; dev outputs `o1.txt`, `o2.txt`, `o3.txt`.
- Not mine: `tools/runner/chain.sh` was already modified at start (untouched). Untracked `.bashrc`, `.mcp.json`, `.idea`, `scripts` etc. at repo root appear to be sandbox placeholders (not created by me, leave alone).

Outcomes now (17 reproduced, 5 partial, 7 not, 4 blocked). **Changed from round 1:** fig5a-early-peak partial→reproduced; fig4-partial-wasserstein reproduced→partial; supp-d-all-channels-similar reproduced→partial; fig4-jaccard-correlation partial→not; fig4-h2-wasserstein-above-jaccard partial→not; supp-f-prior-sensitivity reproduced→not; fig7-invariance-no-gain-poi reproduced→not. Fig 8 trio stay blocked, `blocked_by` changed not_runnable→other.

## 4. Errors and fixes
- GIN (font, ANN RDMs) returned 403 to every plain curl (23:07, 23:48, 00:55 UTC); verifier's machine was served. Not circumvented; better stand-in used.
- Dev ICA workers killed for memory (two 64-component fits plus MNE's own at once): 64-component fits now run one at a time beside 2 light workers.
- Letter j is 234 px, taller than 224 image: clipped, stated.
- CORnet-Z old pickle format refused by weights_only: wrote restricted reader.
- rec.py syntax error fixed.

## 5. Problem Solving
- V1 with the new font matches the paper closely (H2 BF ~34 vs 23.37; partial Jaccard -0.012 vs -0.011), so conclusions say mismatches probably reflect text and code disagreeing.
- 64-component failure explained: pseudo-inverse keeps only 3 of 64 directions.
- Compiled infomax equals MNE's own on sub-12 (same 13 components, ERP rms diff 0.0004 uV).
- Merged-block Wasserstein within 0.054% (2x2) and 0.21% (3x3) of exact on 8 pairs.

**Checks run:** `python tools/entry.py check entries/taylor-2025` → 0 errors (after record written, and again just before the run). `python tools/entry.py all entries/taylor-2025 --max-minutes 80` (00:57 to 02:45 UTC) → 0 errors, all three pass (2083 s, 1691 s, 2725 s). Style grep for em dash / "rather" in the record, .py, .md, .yaml → none.

**Comparison of executed outputs with conclusions (partly done):**
- nb1: the visible diff (first 40 lines only, through the Jaccard claim) shows last-digit changes only, except the main **H1 Bayes factor is 508 in the clean run, while the notebook text, and record notes via texts.py, say 506**. Jaccard median 0.0402, still rounds to 0.040. The rest of the nb1 diff (H2, supp-f, fig5, supp-d) was not displayed, so not yet confirmed.
- nb2: all outputs match the text; the five ICA seeds give identical results.
- nb3: diff displayed only up to the V2 part of the invariance cell. Main G-W at 80 to 130 ms is now 0.109 (**notebook and record text say 0.111**). Main invariance result unchanged (J RS wholly above; W none). Not yet viewed: Roboto Light results for all Fig 7 claims, seeds lines, fig7a/7b/outperforms/gromov-later/fig8 cells in the clean run.

## 6. All user messages
- The single task request (summarised in section 1), with the repo context and attribution reminder (commit lines are irrelevant since nothing is to be committed).
- Automated system/harness notes: task-tool reminders, slow-command message, date change to 2026-12-30.
- The present request for a text-only summary.

## 7. Pending Tasks
1. View the rest of the diffs: `o1x.txt` vs `o1.txt` after the Jaccard claim, and `o3x.txt` from the invariance cell on (Roboto rows, seeds, fig7a, 7b, outperforms, gromov-later, fig8).
2. Resolve the small text mismatches (506 vs 508; 0.111 vs 0.109; any others). The record can be corrected freely. Notebook text edits would need another ~1 h 49 min run, which does not fit before 03:59, so leave the notebooks, put clean-run numbers in the record, and state the mismatch openly in the report (sampler/last-digit differences between runs; no outcome affected so far).
3. Add Roboto Light results for the Figure 7 claims to the record notes; if Roboto changes an outcome, say so.
4. Re-run `python tools/entry.py check entries/taylor-2025` after record edits.
5. Final short report.

## 8. Current Work
The clean run had just passed (finished 02:45:50 UTC) and I was comparing executed outputs with the conclusions, "especially the parts I couldn't rehearse (Roboto Light variants, ICA seeds, real memory layout)". The first comparison command was truncated by `head`, leaving the parts listed above unchecked.

## 9. Optional Next Step
Print the remaining differences from `/tmp/claude-1001/o1x.txt` and `o3x.txt` (Roboto rows, seeds, remaining claims), correct `attempts/taylor-2025-01.yaml` accordingly (edit rec.py/texts-derived notes or the YAML directly, without touching `entries/taylor-2025/`), run the check, then give the final report: "what changed in the outcomes, what you added or corrected, and anything you did not do and why" (real font not usable because of the 403; Fig 8 only for two public networks; only reading (a) for supp-f; ICA seeds varied only for sub-12; last-digit text mismatches if left).

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9b278cd-1d6f-431b-a988-9ca633c8140d.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; f=attempts/taylor-2025-01.yaml; wc $f; grep -n "506\|0\.111\|Roboto\|third font\|other font" $f | cut -c1-700; echo ----; grep -n "506\|0\.111\|Roboto" $TMPDIR/texts.py | cut -c1-400
```

```
Wed Dec 30 02:46:45 UTC 2026
 1045 11085 70830 attempts/taylor-2025-01.yaml
24:- what: Stand-in fonts for the letter images (Arimo, Roboto and Open Sans, variable fonts), in place of
122:  notes: The rank correlation is 0.614, and 0.546 to 0.603 over the four other fonts, against 0.57 in
130:    with that figure, and it was chosen before it was compared with neural data. Four other fonts are
133:    mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact
143:    Bayes factor is 506, far above 15 under both readings, all seeds, all variants and all fonts. The
153:    with that figure, and it was chosen before it was compared with neural data. Four other fonts are
156:    mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact
168:    excludes zero, and it is not below the Wasserstein median (0.036). With each of the four other fonts
180:    with that figure, and it was chosen before it was compared with neural data. Four other fonts are
183:    mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact
197:    With each of the four other fonts it is 0.025 to 0.040 with an HDI above zero. This difference probably
207:    with that figure, and it was chosen before it was compared with neural data. Four other fonts are
210:    mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact
236:    with that figure, and it was chosen before it was compared with neural data. Four other fonts are
239:    mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre before the exact
250:    the four other fonts they are 1.8 to 10.6, above 1 but still below 15. With samples averaged over
261:    with that figure, and it was chosen before it was compared with neural data. Four other fonts are
264:    mass of each block of 2 x 2 pixels (3 x 3 for the other fonts) is put at its centre befor
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/taylor-2025-01.yaml'))
print(r.keys())
for c in r.get('claims',r.get('results',[])):
    i=c.get('id') or c.get('claim')
    print('##',i,c.get('outcome'));print({k:v for k,v in c.items() if k not in('id','claim','outcome')})
E
```

```
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'])
```

**Agent calls Bash**

```bash
sed -n 578,720p attempts/taylor-2025-01.yaml; sed -n 960,1045p attempts/taylor-2025-01.yaml; grep -n "fig4-h1\|0.11" -A0 attempts/taylor-2025-01.yaml | head -40; sed -n '/fig7/p' $TMPDIR/texts.py | cut -c1-1500
```

```
notes: 'For Wasserstein distance no optimised variant has an 89% HDI wholly above that of the default
    one; the largest gain is 0.033 (RST). For Jaccard distance the variant optimised for rotation and
    scale does: its lower bound is about 0.006 above the default''s upper bound, under all five seeds
    and both readings of O1, a gain of 0.045. With samples averaged over time (V1) no variant is above
    the default, as in the paper.'
  deviations:
  - The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403
    to every request of both author runs, though it answered the verifier). Assumed that Arimo made lighter
    along its weight axis, matched to the ink of Supplementary Figure 8 before any comparison with neural
    data, stands in for it, drawn at the 75 pixels of the claims file. One other font, Roboto Light, is
    shown at 50 pixels.
  - The optimiser alternates between the transport plan and the transformation for Wasserstein distance,
    from the five starting values per dimension of the Methods for rotation and scale and from the meeting
    of the centres of mass for translation, and keeps the default position when it is better. The paper
    runs Nelder-Mead on the distance itself. The code's optimiser could not be read.
  - The posterior is sampled with an independence Metropolis chain in place of Stan, a standard choice.
  - Which responses drop an epoch is open (O1); both readings were run and give the same outcome.
  assumed: true
- claim: fig7a-p1-gromov-lowest
  outcome: reproduced
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/taylor-2025-01.yaml'))
for c in r['outcomes'][:]:
    n=c.get('notes','') 
    print('##',c.get('claim'),c.get('outcome'),c.get('measured'));
    if 'fig7' not in str(c.get('claim')): print(n)
E
```

```
## preprocessing-epochs-kept not_reproduced [1.16, 8.67, 0, 45, 20, 25]
Under reading (a) of the response rule a mean of 8.67 epochs per participant is excluded (1.16%), and 8.53 under (b); both means lie above the tolerance around 7.47. The range (0 to 45) and the 20 to 25 epochs per letter agree. The 130 exclusions under (a) are 43 trials missing from sub-01's recording, 27 with a key press and 60 by amplitude; the paper's mean is 112 in all. With the amplitude rule alone all six values are within tolerance (mean 6.93, range 0 to 43). The paper's largest value, 43, equals the trials missing from sub-01, so that participant's two letter trials with a key press (442 and 409 ms after onset) do not seem to have been excluded in the paper. Question for the authors. Were letter trials with a key press excluded? 'Epochs were excluded if the participant responded to no-go (i.e., letter) trials' (Preprocessing) does not fit a largest value of 43, which is the number of letter trials missing from sub-01's recording.
## preprocessing-channels-interpolated reproduced [1.53, 5]
The channel tables mark a mean of 1.53 EEG channels per participant as bad, and at most 5.
## supp-c-no-exclusions reproduced None
No participant has more than 12 errors, 5 bad channels, or fewer than 20 epochs for a letter, under either pipeline and either reading of the response rule.
## supp-b-ica-64-components-fail partially_reproduced [0.0, 96.1]
With 32 components the ICA explains 96.1% of the variance and ICLabel finds an eye component (probability 0.997). With 64 components it explains none (0.0%, where the paper has 4.1%) and no component reaches the eye threshold (largest probability 0.09), with or without the breaks. The failure is the same in kind. The reason is visible above: two interpolated channels and the average reference leave three components with almost no variance, and the last is zero up to rounding. Its weight in the unmixing matrix is so large that the pseudo-inverse discards al
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; diff a b | grep "^>" | wc -l;  sed -n '/^MAIN/,$p' b | grep -v "^>" | grep -i "arimo\|roboto\|open sans\|eta \|prior" | cut -c1-330 | head -90
```

```
63
Arimo lightened (main) main   W          r = +0.0363 [+0.016, +0.056]   partial = +0.0146 [-0.005, +0.035]  |  J          r = +0.0404 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]  | BF H1 518, H2a 0.6, H2b 0.6
Arimo lightened (main) V1     W          r = +0.0295 [+0.009, +0.049]   partial = +0.0305 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.028]   partial = -0.0117 [-0.032, +0.008]  | BF H1 111, H2a 32.1, H2b 32.1
Arimo lightened (main) V1+V2  W          r = +0.0282 [+0.008, +0.048]   partial = +0.0355 [+0.016, +0.056]  |  J          r = +0.0004 [-0.020, +0.020]   partial = -0.0216 [-0.042, -0.002]  | BF H1 88, H2a 191.3, H2b 191.3
Arimo eroded           main   W          r = +0.0577 [+0.037, +0.077]   partial = +0.0404 [+0.021, +0.061]  |  J          r = +0.0425 [+0.022, +0.062]   partial = +0.0102 [-0.010, +0.030]  | BF H1 inf, H2a 10.6, H2b 10.6
Arimo eroded           V1     W          r = +0.0452 [+0.025, +0.065]   partial = +0.0494 [+0.029, +0.069]  |  J          r = +0.0093 [-0.011, +0.029]   partial = -0.0219 [-0.042, -0.002]  | BF H1 9999, H2a 1332.3, H2b 1332.3
Arimo eroded           V1+V2  W          r = +0.0413 [+0.021, +0.061]   partial = +0.0519 [+0.033, +0.073]  |  J          r = -0.0007 [-0.021, +0.019]   partial = -0.0313 [-0.052, -0.012]  | BF H1 2104, H2a 9999.0, H2b 9999.0
Arimo regular          main   W          r = +0.0573 [+0.037, +0.077]   partial = +0.0333 [+0.014, +0.054]  |  J          r = +0.0511 [+0.031, +0.070]   partial = +0.0207 [+0.001, +0.041]  | BF H1 inf, H2a 2.5, H2b 2.5
Arimo regular          V1     W          r = +0.0518 [+0.032, +0.072]   partial = +0.0511 [+0.030, +0.070]  |  J          r = +0.0184 [-0.002, +0.038]   partial = -0.0161 [-0.036, +0.003]  | BF H1 inf, H2a 753.7, H2b 753.7
Arimo regular          V1+V2  W          r = +0.0479 [+0.028, +0.068]   partial = +0.0531 [+0.033, +0.073]  |  J          r = +0.0093 [-0.011, +0.029]   partial = -0.0246 [-0.045, -0.005]  | BF H1 inf, H2a 3635.4, H2b 36
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; diff a b | grep "^[<>]" | head -20 | cut -c1-260; echo; grep -n "H2a" b | cut -c1-260 | head -40; grep -n -i "of 77\|of 20\|of 6 \|noise ceiling\|of 50\|positive in\|of 60\|ceiling" b | cut -c1-300 | head -40; sed -n '/claim:fig7b-p1/,/claim:fig7b-j/p' o3x.txt | head -40 | cut -c1-300
cd - >/dev/null; cat executed/taylor-2025/result.json | head -5; git status --short | head -30
```

```
Wed Dec 30 02:47:00 UTC 2026
<    J          r = +0.0403 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]
<    BF H1 506, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
< seeds: [(0, 0.0363, 0.0403, 506.0, 0.6, 0.6), (1000, 0.0363, 0.0403, 596.5, 0.6, 0.6), (2000, 0.0362, 0.0403, 641.9, 0.6, 0.6), (3000, 0.0362, 0.0402, 526.5, 0.6, 0.6), (4000, 0.0363, 0.0403, 546.5, 0.6, 0.6)]
>    J          r = +0.0402 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]
>    BF H1 508, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
> seeds: [(0, 0.0363, 0.0402, 507.8, 0.6, 0.6), (1000, 0.0363, 0.0403, 596.5, 0.6, 0.6), (2000, 0.0362, 0.0402, 644.7, 0.6, 0.6), (3000, 0.0362, 0.0402, 528.4, 0.6, 0.6), (4000, 0.0363, 0.0403, 548.6, 0.6, 0.6)]
< ('P', 'a', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0305 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.029]   partial = -0.0117 [-0.032, +0.008]  | BF H1 111, H2a 32.1, H2b 32.1
> ('P', 'a', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0305 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.028]   partial = -0.0117 [-0.032, +0.008]  | BF H1 111, H2a 32.1, H2b 32.1
< ('P', 'b', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0304 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.029]   partial = -0.0116 [-0.032, +0.008]  | BF H1 111, H2a 31.6, H2b 31.6
> ('P', 'b', 'V1'):  W          r = +0.0295 [+0.009, +0.049]   partial = +0.0304 [+0.010, +0.050]  |  J          r = +0.0090 [-0.011, +0.028]   partial = -0.0116 [-0.032, +0.008]  | BF H1 111, H2a 31.6, H2b 31.6
< ('code', 'a', 'main'):  W          r = +0.0353 [+0.015, +0.055]   partial = +0.0127 [-0.007, +0.033]  |  J          r = +0.0413 [+0.021, +0.061]   partial = +0.0248 [+0.005, +0.045]  | BF H1 420, H2a 0.4, H2b 0.4
> ('code', 'a', 'main'):  W          r = +0.0353 [+0.015, +0.055]   partial = +0.0127 [-0.007, +0.033]  |  J          r = +0.0413 [+0.021, +0.061]   partial = +0.0248 [+0.005, +0.044]  |
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "reuse\|executed\|clean run\|rerun\|re-run\|hash\|entry.py all\|markdown" docs/protocol.md | cut -c1-500; grep -n "entry.py\|clean-run\|executed" -r .github/workflows tools/runner 2>/dev/null | cut -c1-260 | head -40
```

```
Wed Dec 30 02:47:09 UTC 2026
158:   - A paper that reuses its datasets (`relation: reuses` in
163:     reused dataset can test are the ones the attempt is about.
355:     re-runs the claims it changed.
431:  run. The verifier's re-run and the pull request's checks allow eighty, as a
447:  works; do not re-run whole notebooks to test a change. Time the subset and
487:python tools/entry.py all  entries/<name>    # check, then run from a clean environment
490:`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
491:`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
492:`executed/<name>/` and confirm the conclusions still match the numbers: counts
495:`run` keeps a stamp of what it ran from beside the executed copies in
496:`executed/<name>/`. When nothing it reads has changed since (the entry's files,
497:which name its Python and its datasets' versions), `run` and `all` reuse those
499:yours starts with the executed copies of the entry as it is, when a run of it
510:  `reuses`). Use as many of the paper's datasets as can be loaded.
630:  executed notebook's outputs (`confirmed`, with a `note` naming the cell).
643:- the executed notebook with the conclusion cells and the summary removed;
648:`executed/<name>/handover/` from the executed copy. The verifier also gets the
657:After the first round, fix what it found, re-run, and hand over the full
658:executed notebook for the second round. Record each round under
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; ls -la --time-sort 2>/dev/null | head -5; ls -lat | head -40; diff <(sed 's/np.float64(\([^)]*\))/\1/g' o3.txt) <(sed 's/np.float64(\([^)]*\))/\1/g' o3x.txt) | grep "^[<>]" | cut -c1-200 | head -40
```

```
total 816156
drwxr-xr-x  2 runner runner         40 Dec 30 02:47 bash-edit-diff
drwxrwxrwt 17 nobody nogroup      4096 Dec 30 02:47 ..
drwx-----T  9 runner runner       4096 Dec 30 02:47 .
-rw-r--r--  1 runner runner      80484 Dec 30 02:46 b
-rw-r--r--  1 runner runner      80491 Dec 30 02:46 a
-rw-r--r--  1 runner runner      23736 Dec 30 02:45 o3x.txt
-rw-r--r--  1 runner runner       6812 Dec 30 02:45 o2x.txt
-rw-r--r--  1 runner runner      83111 Dec 30 02:45 o1x.txt
drwx------  2 runner runner       4096 Dec 30 00:57 tmp_ggpp4bb_kernels
-rw-r--r--  1 runner runner       1488 Dec 30 00:56 dev.py
-rw-r--r--  1 runner runner      29274 Dec 30 00:56 build.py
-rw-r--r--  1 runner runner      15980 Dec 30 00:56 rec.py
-rw-r--r--  1 runner runner      21671 Dec 30 00:54 texts.py
-rw-r--r--  1 runner runner        519 Dec 30 00:47 ex16.py
-rw-r--r--  1 runner runner      23744 Dec 30 00:42 o3.txt
-rw-r--r--  1 runner runner        341 Dec 30 00:38 e2.txt
-rw-r--r--  1 runner runner       6146 Dec 30 00:38 o2.txt
-rw-r--r--  1 runner runner          0 Dec 30 00:38 e3.txt
-rw-r--r--  1 runner runner      70558 Dec 30 00:38 nets.pkl
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 425,450p docs/protocol.md; sed -n 480,506p docs/protocol.md; sed -n 636,664p docs/protocol.md; grep -n "def handover" -A45 tools/entry.py; ls -la --time-style=full-iso entries/taylor-2025 | cut -c20-; cat $TMPDIR/var.py $TMPDIR/cache.py $TMPDIR/dev.py; ls tools/runner; grep -n "stamp\|entry.py run\|entry.py all\|tools/entry" -r tools/runner tools/*.py | grep -v "^tools/entry.py" | cut -c1-220 | head -20
```

```
Wed Dec 30 02:47:17 UTC 2026
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/fix.py <<'E'
import re,yaml,textwrap
p='attempts/taylor-2025-01.yaml'; s=open(p).read(); old=yaml.safe_load(s)
T=" The notebook's conclusion text says %s, from the development run; the executed output has the value given here."
ed={
'fig4-h1-wasserstein-positive':([("Bayes factor is 506","Bayes factor is 508")],T%"506"),
'fig7-invariance-no-gain-poi':([]," With Roboto Light the outcome is the same and the exceptions are more. The Wasserstein variants ST and RST and the Jaccard variants R and RS lie wholly above the default."),
'fig7a-p1-gromov-lowest':([("(0.111)","(0.109)")]," With Roboto Light the outcome is the same (0.104, and two of eight)."+T%"0.111"),
'fig7b-p1-jaccard-variability':([("medians 0.052","medians 0.051")]," With Roboto Light the outcome is the same (0.094 against 0.070)."+T%"0.052"),
'fig7b-jaccard-translation-worst':([]," With Roboto Light it is the lowest (0.046)."),
'fig7-wasserstein-outperforms-jaccard':([]," With Roboto Light it is higher in 9 of 16 pairs over both windows and in 4 of 8 in the later one."),
'fig7a-gromov-later':([("0.137 against at most 0.097","0.138 against at most 0.098"),("62 of the 83","64 of the 83")]," With Roboto Light the outcome is the same (peak at 155 ms, above the best variant in 56 bins)."+T%"0.137, 0.097 and 62"),
}
for o in old['outcomes']:
    if o['claim'] not in ed: continue
    reps,add=ed[o['claim']]; n=o['notes']
    for a,b in reps:
        assert n.count(a)==1,(o['claim'],a); n=n.replace(a,b)
    n+=add
    m=re.search(r"(- claim: "+o['claim']+r"\n(?:  .*\n)*?)(  notes: .*\n(?:    .*\n)*)",s); assert m,o['claim']
    q="'"+n.replace("'","''")+"'"
    new="\n".join(textwrap.wrap("  notes: "+q,105,subsequent_indent="    ",break_long_words=False,break_on_hyphens=False))+"\n"
    s=s[:m.start(2)]+new+s[m.end(2):]
    o['notes']=n
assert yaml.safe_load(s)==old
open(p,'w').write(s); print('ok')
E
python $TMPDIR/fix.py && python tools/entry.py check entries/taylor-2025 | tail -4; grep -n "—\|\brather\b" attempts/taylor-2025-01.yaml; grep -n "506\|0\.111\|0\.052\|0\.137" entries/taylor-2025/README.md entries/taylor-2025/entry.yaml; grep -n "0\.193\|main  *J\b.*0\.19" $TMPDIR/o3x.txt | head -5 | cut -c1-250; python tools/entry.py hash entries/taylor-2025; git diff --stat; git diff --cached --stat; date -u
```

```
Wed Dec 30 02:47:35 UTC 2026
ok
0 error(s)
65:S    +0.145 [+0.126, +0.164]  +0.193 [+0.174, +0.211]  +0.145 [+0.126, +0.164]
68:RT   +0.193 [+0.175, +0.212]  +0.080 [+0.061, +0.100]  +0.080 [+0.062, +0.101]
119:main   W medians [0.142, 0.154, 0.145, 0.176, 0.154, 0.193, 0.173, 0.191], noise ceiling from 0.179: (a) False, 2 of 8; (b) above the same variant at 150 to 225 ms True; G-W 0.109, lowest of the nine True
123:O1 b   W medians [0.142, 0.154, 0.146, 0.177, 0.154, 0.193, 0.173, 0.191], noise ceiling from 0.180: (a) False, 2 of 8; (b) above the same variant at 150 to 225 ms True; G-W 0.110, lowest of the nine True
206:main, 80-130 ms: best Wasserstein variant RT +0.193 [+0.175, +0.212]
a53ba1af188299919915486ebc9c55852125ad6c6c6cca7a090bb75115268ce8
 attempts/taylor-2025-01.yaml                    | 1081 +++++++++++++++--------
 entries/taylor-2025/README.md                   |   32 +-
 entries/taylor-2025/entry.yaml                  |    9 +-
 entries/taylor-2025/letter_models.py            |  120 ++-
 entries/taylor-2025/letters_eeg.py              |   55 +-
 entries/taylor-2025/reproduce_taylor_2025.ipynb |  941 +++++++-------------
 entries/taylor-2025/requirements.in             |    2 +
 entries/taylor-2025/requirements.lock.txt       |   39 +-
 entries/taylor-2025/rsa_stats.py                |    7 +-
 tools/runner/chain.sh                           |    9 +-
 10 files changed, 1210 insertions(+), 1085 deletions(-)
[... 1 more lines not kept]
```

**Agent**

The round 1 revision is finished: every point in the verifier's report is fixed or answered, and round 1 is recorded under `verifications`. The final clean run passed on all three notebooks (35, 28 and 45 minutes), and the entry check gives 0 errors. Nothing was committed.

**Text to correct:** the text in two notebooks still quotes five numbers from my development run. The record has the clean-run values and names each mismatch. No outcome depends on them. Correcting the text needs another run of about 1 h 49 min, which did not fit before the stop time.

| Claim | Notebook text | Clean run |
|---|---|---|
| `fig4-h1-wasserstein-positive`, Bayes factor | 506 | 508 |
| `fig7a-p1-gromov-lowest`, Gromov-Wasserstein median | 0.111 | 0.109 |
| `fig7b-p1-jaccard-variability`, Wasserstein range | 0.052 | 0.051 |
| `fig7a-gromov-later`, peak and highest Wasserstein | 0.137 and 0.097 | 0.138 and 0.098 |
| `fig7a-gromov-later`, bins above the best Wasserstein | 62 | 64 |

## Outcomes
There are now 17 reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. Seven changed:

| Claim | Round 1 | Now |
|---|---|---|
| `fig5a-early-peak` | partial | reproduced |
| `fig4-partial-wasserstein` | reproduced | partial |
| `supp-d-all-channels-similar` | reproduced | partial |
| `fig4-jaccard-correlation` | partial | not reproduced |
| `fig4-h2-wasserstein-above-jaccard` | partial | not reproduced |
| `supp-f-prior-sensitivity` | reproduced | not reproduced |
| `fig7-invariance-no-gain-poi` | reproduced | not reproduced |

- **Cause:** the changes come with the new stand-in font and the finer image alignment. Several outcomes are sensitive to the font.
- **Figure 4:** averaging samples over time, as the paper's code is reported to do, brings back most of the paper's pattern. The mismatches there probably reflect the paper's text and code disagreeing.
- **Narrow passes:** `fig5a-early-peak` passes by only 0.0005. `fig7-wasserstein-outperforms-jaccard` stays reproduced only when both time windows are counted (10 of 16 pairs).

## Added or corrected
- **Font:** the new stand-in was matched to the ink in Supplementary Figure 8 before any comparison with neural data. Four other fonts are shown for the main analyses and one, Roboto Light, for Figure 7. Roboto Light changes no Figure 7 outcome.
- **Distances:** letters are aligned at 250 pixels, and an optimised distance can no longer exceed the default one.
- **Robustness:** I added more random seeds, the other reading of the response rule, and a comparison with MNE's own ICA.
- **64-component ICA:** the notebook now explains why this fit fails.
- **Figure 8:** there is a partial look using two public networks, ResNet-50 and CORnet-Z.

## Not done
- **Real font and the authors' network data:** their GIN repository refused this machine every time (HTTP 403), though it served the verifier. I did not try to get around the block. The three Figure 8 claims stay blocked, with the reason changed to `other`.
- **`supp-g-ann-letter-accuracy`:** it stays blocked because the authors' trained networks were not found anywhere public.
- **Prior sensitivity:** it was run under only one reading of the response rule.
- **ICA seeds:** they were varied for participant 12 only.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.

## End of run

69 turns, 221 minutes, $9.20 at API prices, result: success.
