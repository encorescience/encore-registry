# taylor-2025 · verifier-2 · run 52665943431

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat round-1-report.md; cat README.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.github
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 02:31 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 30 05:10 ./.yarnrc
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    if c['cell_type']=='code':
        for o in c['outputs']:
            t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
            print('--- OUT',o['output_type'],'png' if 'image/png' in o.get('data',{}) else ''); print(''.join(t))
E
for f in reproduce_taylor_2025 ica_and_distance_checks geometric_variants; do python3 -I $TMPDIR/dump.py $f.ipynb > $TMPDIR/$f.txt; wc $TMPDIR/$f.txt; done; echo $TMPDIR
```

```
1836  19464 147997 /tmp/claude-1001/reproduce_taylor_2025.txt
  306  3473 26891 /tmp/claude-1001/ica_and_distance_checks.txt
  584  7119 49308 /tmp/claude-1001/geometric_variants.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
head -c 36000 taylor-2025-01.yaml
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d5a57fee-0955-40a3-9d4b-8433b5adab25/tool-results/b0qrjnkdk.txt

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
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +36001 taylor-2025-01.yaml
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d5a57fee-0955-40a3-9d4b-8433b5adab25/tool-results/be1i9n8vv.txt

Preview (first 2KB):
, a standard choice.
  - Which responses drop an epoch is open (O1); both readings were run and give the same outcome.
  assumed: true
- claim: fig5c-evidence-periods
  outcome: reproduced
  notebook: reproduce_taylor_2025.ipynb
  output: claim:fig5c-evidence-periods
  notes: Every bin of both periods has a Bayes factor above 700, and the median of each period is above
    that of the bins from 160 to 230 ms (1.2). The three bins between the periods are above 15 as well,
    and so are 47 of the 77 bins from 230 ms, all 6 bins from 0 to 60 ms and 8 of the 20 bins before the
    letter appears. The model treats 435 pairs of 15 participants as 6525 independent rows, so small differences,
    and noise shared by pairs of letters, give large Bayes factors.
  deviations:
  - The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403
    to every request of both author runs, though it answered the verifier). Assumed that Arimo, an open
    font with Arial's metrics, made lighter along its weight axis by 0.73 of the step from bold to regular,
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "taylor-2025-01.yaml",
 "limit": 620,
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: taylor-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005594
6	  version: 1.0.3
7	  doi: 10.18112/openneuro.ds005594.v1.0.3
8	  relation: primary
9	paper: doi:10.1162/nol.a.19
10	date: '2026-12-29'
11	entry: taylor-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "taylor-2025-01.yaml",
 "offset": 621,
 "allow_large": true
}
```

```
621	  outcome: reproduced
622	  notebook: geometric_variants.ipynb
623	  output: claim:fig7b-p1-jaccard-variability
624	  notes: 'The Jaccard medians span 0.113 and the Wasserstein medians 0.051, scale-optimised Jaccard
625	    distance is the best (0.193), and six of the seven invariant variants are below the default one. With
626	    Roboto Light the outcome is the same (0.094 against 0.070). The notebook''s conclusion text says
627	    0.052, from the development run; the executed output has the value given here.'
628	  deviations:
629	  - The paper's font, Arial Light, could not be fetched (the authors' GIN repository answered HTTP 403
630	    to every request of both author runs, though it answered the verifier). Assumed that Arimo made lighter
631	    along its weight axis, matched to the ink of Supplementary Figure 8 before any comparison with neural
632	    data, stands in for it, drawn at the 75 pixels of the claims file. One other font, Roboto Light, is
633	    shown at 50 pixels.
634	  - The optimiser alternates between the transport plan and the transformation for Wasserstein distance,
635	    from the five starting values per dimension of the Methods for rotation and scale and from the meeting
636	    of the centres of mass for translation, and keeps the default position when it is better. The paper
637	    runs Nelder-Mead on the distance itself. The code's optimiser could not be read.
638	  - The posterior is sampled with an independence Metropolis chain in place of Stan, a standard choice.
639	  - Which responses drop an epoch is open (O1); both readings were run and give the same outcome.
640	  assumed: true
[... 416 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "taylor-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Taylor, Sinn, Iaia & Fiebach (2025), "Beyond Letters: Optimal Transport as a Model for
2	# Sub-Letter Orthographic Processing", Neurobiology of Language, doi:10.1162/nol.a.19.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
7	# text, Methods and figure legends; and the Supplementary Materials (PDF, 32 pages, sections A to G),
8	# read from text extracted from the PDF. "Supp. A" to "Supp. G" below are its sections. The PDF of the
9	# article was not supplied, so its figures were read from the figure files in the authors' repository
10	# (fig/, same commit as the code). The supplement is a PDF only, so tools/claims_check.py run on the
11	# main text alone reports the quotes from it as not found; they are found when the extracted text of
12	# the PDF is given as well. The main text prints the lower bound of one interval as "[-008, 0.036]", a
13	# misprint for -0.008 (Figure 4 shows it), so the checker reports that value too.
14	#
15	# Code read. https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa (the paper's link), commit
16	# cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a. It holds the model RDMs (00_get_orth_model_rdms.py,
17	# 01_get_corpus_model_rdms.py), preprocessing (02_preprocessing.py), neural RDMs and noise ceiling
18	# (03_get_neural_rdms.py), the Bayesian models (04_rsa.R to 10_sensitivity_analysis.R), the figure code
19	# (fig_code/), the letter-image library (scold/), the font (Arial-Lgt.ttf) and the computed model RDMs
20	# (stim_sim/, including those of the ANN layers). No script that trains the ANNs was seen in it. The
[... 628 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_taylor_2025.txt",
 "limit": 900,
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Reproducing Taylor et al. (2025) from OPENNEURO:ds005594
4	
5	**Paper.** Taylor JE, Sinn R, Iaia C, Fiebach CJ (2025). Beyond Letters: Optimal Transport as a Model for Sub-Letter Orthographic Processing. *Neurobiology of Language*. [doi:10.1162/nol.a.19](https://doi.org/10.1162/nol.a.19). The claims file was written from the full text in PubMed Central (PMC12534030), the supplement and the authors' code.
6	
7	**Dataset.** [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005594.v1.0.3. The paper cites no version. This is the newest one; its change log gives only text changes since 1.0.0 (font name, link to the preprint). EEG of 16 people who judged whether a character was a letter; 15 are analysed.
8	
9	**Three notebooks.** This one checks the data and tests the claims on preprocessing, the planned analysis, the time course and the control variables. `ica_and_distance_checks.ipynb` has the ICA of Supplement B and checks of the methods, `geometric_variants.ipynb` Figures 7 and 8.
10	
11	**Outside inputs, and what could not be had.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa) refused every request from the machines of both author runs (HTTP 403), though it answered the verifier of the first round. It holds the stimulus font (Arial Light), the authors' phoneme transcriptions and the neural-network RDMs. In their place:
12	- the letters are drawn in **a stand-in font**, Arimo made lighter along its weight axis (`letter_models.py` says how the amount was fixed, before any comparison with neural data); four other fonts are shown;
13	- the phonemes are standard German transcriptions (`controls.py`); word counts are SUBTLEX-DE from the first author's public repository `orthoPE`;
14	- the claims on neural networks are blocked.
15	
16	So every claim with "yes" under "Stand-in letters" rests on an assumption about the letter images, although the pa
[... 884 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_taylor_2025.txt",
 "offset": 901,
 "allow_large": true
}
```

```
901	
902	--- OUT display_data png
903	<Figure size 700x300 with 1 Axes>
904	
905	=== [30] markdown
906	**Result: reproduced, with a stand-in font.** The median correlation is 0.036 (89% HDI 0.017 to 0.056), against 0.035 in the paper, and the Bayes factor is 506, far above 15 under both readings, all seeds, all variants and all fonts. The median depends on the font: with two of the four others, the eroded and the regular Arimo, it is 0.057 to 0.058, just outside the tolerance. The correlation is positive in 11 of 15 participants.
907	
908	=== [31] markdown
909	## fig4-jaccard-correlation
910	
911	In the planned analysis the rank correlation of the Jaccard distance RDM with the neural RDMs is smaller than that of Wasserstein distance (median 0.014) and its 89% interval includes zero.
912	
913	> and a smaller correlation for Jaccard distance (median = 0.014, 89% HDI = [−008, 0.036])
914	>
915	> (Results, Planned Analysis, paragraph 1; Figure 4)
916	
917	
918	
919	=== [32] code
920	for key in [("P", "a", "main"), ("P", "b", "main"), ("P", "a", "V1"), ("P", "a", "V2"), ("P", "a", "V1+V2"), ("code", "a", "main"), ("code", "a", "V1+V2")]:
[... 917 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ica_and_distance_checks.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Taylor et al. (2025), OPENNEURO:ds005594: the ICA of Supplement B, and checks of the methods
4	
5	Second notebook of the entry. It tests the two claims of Supplement B on the example participant sub-12 of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, and shows the checks the first round of verification asked for: which components are removed, whether the compiled infomax agrees with MNE's own, why the 64-component fit fails, and how exact the Wasserstein distances of the other notebooks are. The claims file was written from the full text in PubMed Central, the supplement and the authors' code. The definitions P, V3 and V6 are those of the claims file.
6	
7	| Claim | Data | In this notebook |
8	|---|---|---|
9	| supp-b-ica-64-components-fail | dataset | tested |
10	| supp-b-ica-lowpass-similar | dataset | tested |
11	
12	=== [1] code
13	import os
14	os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
15	import time
16	import warnings
17	from concurrent.futures import ThreadPoolExecutor
18	
19	import matplotlib.pyplot as plt
20	import mne
[... 287 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/geometric_variants.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Taylor et al. (2025), OPENNEURO:ds005594: geometric invariance
4	
5	Third notebook of the entry. It tests the claims on Figure 7 of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on the EEG of 15 participants of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, and applies the criteria for Figure 8 to the two networks that are public. The claims file was written from the full text in PubMed Central, the supplement and the authors' code. The data checks, the preprocessing outcomes and the planned analysis are in `reproduce_taylor_2025.ipynb`.
6	
7	**The letters are drawn in a stand-in font**, Arimo made lighter along its weight axis (`letter_models.py`), because the paper's Arial Light could not be fetched. Every outcome here rests on that assumption. The Methods decide the main analysis. V1 (samples averaged over time) and V2 (last four letters mislabelled) are what the paper's code does according to the claims file.
8	
9	| Claim | Data | In this notebook |
10	|---|---|---|
11	| fig7-invariance-no-gain-poi | dataset, stand-in letters | tested |
12	| fig7a-p1-gromov-lowest | dataset, stand-in letters | tested |
13	| fig7b-p1-jaccard-variability | dataset, stand-in letters | tested |
14	| fig7b-jaccard-translation-worst | dataset, stand-in letters | tested |
15	| fig7-wasserstein-outperforms-jaccard | dataset, stand-in letters | tested |
16	| fig7a-gromov-later | dataset, stand-in letters | tested |
17	| fig8-anns-similar-to-wasserstein | with inputs | blocked, shown for two of six networks |
18	| fig8-architectures-compared | with inputs | blocked, shown for two of six networks |
19	| fig8-deep-not-final-layers | with inputs | blocked, shown for two of six networks |
20	
[... 565 more lines not kept]
```

**Agent calls Bash**

```bash
cat letter_models.py; cat rsa_stats.py
```

```
"""Letter images and model RDMs: Jaccard, Wasserstein and Gromov-Wasserstein distance (Taylor et al. 2025).

"M" and "G" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Model RDMs and
Analyses of Geometric Invariance; Supplement A; the paper's 00_get_orth_model_rdms.py as the claims file reports it).

THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request from the machines of both author runs (HTTP 403), and is not free. The main stand-in is Arimo, an open font
drawn to Arial's metrics, made lighter along its own weight axis: each outline point is moved from the regular weight by
0.73 of the step from bold to regular, continued in the same direction (`lighten`). The amount makes the mean ink per
letter equal to that in the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure
while preparing). This replaces the first round's stand-in, Arimo with its strokes eroded by 0.0134 em on every side, which
also shortened the letters. Over the 30 letters the ink of the lightened font agrees better with the figure (rank
correlation 0.99 against 0.98; spread of the ratio 4.2% against 5.5%). It was chosen on those numbers alone, before it was
compared with neural data. The other fonts are shown as variants.

Assumption on the optimiser (G): for a given transport plan the best rotation, scale and translation of the point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet (T alone also
at the cross-correlation peak). The paper runs Nelder-Mead on the exact distance itself. Both minimise the same quantity.
The default position is always allowed, so the smaller of the distance found and the default distance is kept.
[... 474 more lines not kept]
```

**Agent calls Bash**

```bash
cat networks.py controls.py; python3 - <<'E'
import re,collections
try:
    import yaml
except ImportError: print('noyaml'); raise SystemExit
a=yaml.safe_load(open('taylor-2025-01.yaml')); c=yaml.safe_load(open('taylor-2025.yaml'))
print(len(c['claims']),len(a['outcomes']),{x['id'] for x in c['claims']}^{x['claim'] for x in a['outcomes']})
print(collections.Counter(x['outcome'] for x in a['outcomes']))
print([(i+1,f['kind'],f.get('severity')) for i,f in enumerate(a['findings'])])
rep=open('round-1-report.md').read()
for r in a['verifications'][0]['results']:
    m=re.search(r'\| '+r['claim']+r' \| (.*?) \| (.*?) \|\n',rep)
    n=lambda s:' '.join(s.split())
    if n(m[2])!=n(r['reason']) or not m[1].startswith(r['outcome']): print(r['claim'],m[1],'|',m[2],'|',r['reason'])
o={x['claim']:x['outcome'] for x in a['outcomes']}
for l in open('README.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| (.*?) \|',l)
    if m and m[1] in o and not m[2].lower().replace(' ','_').startswith(o[m[1]]): print('README',m[0],o[m[1]])
E
python3 - <<'E'
import json
for f in ['reproduce_taylor_2025','ica_and_distance_checks','geometric_variants']:
    nb=json.load(open(f+'.ipynb'))
    print(f,[(i,c['metadata'].get('tags')) for i,c in enumerate(nb['cells']) if c['metadata'].get('tags')])
E
python3 -c "import numpy,scipy,PIL;print('ok')"; python3 -c "import ot"; which pdftotext pdftoppm; python3 -c "import fitz" ; 
mkdir -p $TMPDIR/font; curl -sS -m 60 -o $TMPDIR/font/Arial-Lgt.ttf -w '%{http_code} %{size_download}\n' https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/raw/master/Arial-Lgt.ttf
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat $TMPDIR/font/Arial-Lgt.ttf; echo; grep -n -i -E "concatenat|flatten|averag|250 pixels|75 pixels|25 trials|responded to no-go|Nelder|greatly increase|similar pattern|robust, even" paper/10.1162-nol.a.19.txt | cut -c1-700; python3 - <<'E'
import re
try: import yaml
except: raise SystemExit
t=open('paper/10.1162-nol.a.19.txt').read(); n=lambda s:re.sub(r'\W+','',s).lower(); T=n(t)
for c in yaml.safe_load(open('taylor-2025.yaml'))['claims']:
    for q in c.get('quote','').split('...'):
        if q and n(q) not in T: print(c['id'],'not in main text:',q[:90])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Round 2 verification, taylor-2025-01**

Counts from the claims file and the attempt record: 33 claims, 33 outcomes. 17 are reproduced, 5 partially reproduced, 7 not reproduced and 4 blocked. The README table and the notebook summaries give the same outcomes.

Cell numbers are 0-based. R = `reproduce_taylor_2025`, I = `ica_and_distance_checks`, G = `geometric_variants`.

## 1. Outcomes

I agree with all 33 outcomes as the criteria are written. One is lenient.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| preprocessing-epochs-kept | not reproduced | yes | Mean 8.67 (a) or 8.53 (b), limit 8.217 (R16) |
| preprocessing-channels-interpolated | reproduced | yes | 1.533, max 5 (R20) |
| supp-c-no-exclusions | reproduced | yes | At most 12 errors and 5 bad channels, at least 20 epochs (R23) |
| supp-b-ica-64-components-fail | partial | yes | 0.00% against 96.08%; eye component only with 32 (I5) |
| supp-b-ica-lowpass-similar | reproduced | yes | 0.376 µV, below 0.861 and 0.914 (I8) |
| fig2d-model-rdm-correlation | reproduced | yes | 0.614, limit 0.627 (R26) |
| fig4-h1-wasserstein-positive | reproduced | yes | 0.0363, BF 508 (R29) |
| fig4-jaccard-correlation | not reproduced | yes | 0.0402, above Wasserstein's 0.0363 (R32) |
| fig4-partial-wasserstein | partial | yes, lenient | Only the median passes (0.0146, limit 0.013). The HDI includes zero and Jaccard is higher (R35) |
| fig4-partial-jaccard | not reproduced | yes | +0.0228, wrong sign (R38) |
| fig4-h2-wasserstein-above-jaccard | not reproduced | yes | Both BFs 0.54 (R41) |
| fig4-noise-ceiling | partial | yes | 0.235 to 0.387; only the order holds (R44) |
| supp-f-prior-sensitivity | not reproduced | yes | Pattern holds for 0 of 50 values. The robustness itself does hold, and the notes say so (R47) |
| supp-d-controls-do-not-explain | not reproduced | yes | -0.0143 against +0.0229 (R65) |
| supp-d-visual-size-early | reproduced | yes | All five HDIs above zero, partials smaller (R68) |
| supp-d-letter-frequency-late | reproduced | yes | Both readings hold (R71) |
| supp-d-no-phonological-effect | reproduced | yes | All four HDIs include zero (R74) |
| supp-d-all-channels-similar | partial | yes | Jaccard partial +0.0015, so (b) fails; no phonological effect (R77) |
| fig5a-early-peak | reproduced | yes, marginal | Jaccard 0.1204, limit 0.12 (R50) |
| fig5b-partial-peaks | partial | yes | Jaccard peak at 290 ms (R53) |
| fig5a-poi-difference | reproduced | yes | +0.0117 (+0.0104 with the 220 ms bin), largest at 140 ms (R56) |
| fig5c-evidence-periods | reproduced | yes | Lowest BF 753.7, later median 1.23 (R59) |
| fig5a-jaccard-negative-late | reproduced | yes | 57 and 44 of 60 bins (R62) |
| fig7-invariance-no-gain-poi | not reproduced | yes | Jaccard RS lies above "-" by 0.005 to 0.006 (G7) |
| fig7a-p1-gromov-lowest | reproduced | yes | Reading (b) only (G10) |
| fig7b-p1-jaccard-variability | reproduced | yes | 0.113 against 0.051; S best (G13) |
| fig7b-jaccard-translation-worst | reproduced | yes | Second lowest (G16) |
| fig7-wasserstein-outperforms-jaccard | reproduced | yes, weak | Reading (b) only, 10 of 16; the planned window gives 4 of 8 (G19) |
| fig7a-gromov-later | reproduced | yes | All three parts hold (G22) |
| fig8, three claims | blocked, other | yes | The six networks' RDMs were not obtained |
| supp-g-ann-letter-accuracy | blocked, data missing | yes | No deposit is known |

**Assumptions**
- **Font.** Stated for every claim that uses it, and reasonable as a substitute. It is not neutral: the main stand-in is the only one of five fonts that puts Jaccard above Wasserstein in the planned window (R29). The choice by ink per letter, "before it was compared with neural data", is stated in `letter_models.py`. No output shows it.
- **Similarity measure for the low-pass claim.** Stated and reasonable.
- **Phoneme transcriptions.** Stated and reasonable.
- **Visual size.** The assumption about shared variance is in the notes but not among the deviations.
- **fig7-invariance.** The outcome also rests on reading "did not seem to greatly increase" as a comparison of HDIs. The conclusion says so; the record's deviations do not.

**Claims file.** I found no misreading of the main text. All main-text quotes are in the supplied text. I did not recheck the supplement quotes.

## 2. Sentences the numbers do not support

**Attempt record**
1. fig7a-p1-gromov-lowest: "Gromov-Wasserstein distance is the lowest of the nine (0.109)" and "The notebook's conclusion text says 0.111, from the development run; the executed output has the value given here." The output is 0.111 (G5, G10). The conclusion is right and the note is wrong.
2. fig7a-gromov-later: "0.138 against at most 0.098" and "64 of the 83 bins". The output is 0.137 and 65 (G22). The claim that these are the executed values is false for both.
3. fig5a-early-peak:
   - "0.1205" and "0.0005 above its lower limit". The main fit gives 0.1204, so 0.0004 (R50).
   - "The five seeds give Jaccard heights of 0.1205 to 0.1207". The output is 0.1204 to 0.1206; 0.1207 is V1.
   - The notes omit that V1+V2, the code's full treatment of the neural RDMs, also fails (0.1118).
4. Responses for the six Figure 7 claims: "aligned at 250 pixels". Those letters are drawn at 75 pixels, or 50 for Roboto (G3, G4). The record's own deviations say 75.

**Notebook conclusions and text**
1. R30: "the Bayes factor is 506". Output 508 (R29). The record discloses this.
2. R51: "0.1205" and "0.0005 above". As above.
3. G14: "the Wasserstein medians 0.052". Output 0.051 (G13). Disclosed.
4. G23: "at most 0.097" and "62 of the 83 bins". Output 0.098 and 65 (G22). The record's correction is itself wrong.
5. G26: "0.056 against 0.098". Output 0.099 (G25).
6. I4: "V6 was not run for 64 components, for lack of time." It was run (I3, I5), and I6 relies on it ("with or without the breaks").
7. G3: "An optimised distance that came out above the default one is replaced by it". One pair still exceeds it for the top-left Jaccard variant T (G4). No outcome is affected.

**Attribution to text and code**
- R36: "This difference probably reflects the paper's text and code disagreeing, not the data." This is not established for fig4-partial-wasserstein. With the Methods' concatenated samples, all four other fonts meet the full criterion: partial 0.0247 to 0.0404, HDI above zero, above Jaccard (R29). The font alone can explain this failure. The text gives those numbers but never says the outcome would be "reproduced".
- R33 and R43 have the same weakness in part, since the other fonts would lift both claims to partial.
- R43, R80 and finding 5 cite a V1 Bayes factor of 34 as near the paper's 23.37. That holds for the main font only. With the others, V1 gives 8.1, 754, 1,110 and 1,332 (R29). This must be stated.
- R66 says that with V1 "the paper's pattern returns". With Open Sans Light, part (b) still fails (R65).
- The noise ceiling, which needs no font, remains good evidence for V1.

**Summary (R80)**
- The table is correct.
- "The outcomes of … supp-f-prior-sensitivity … would be better with another font" is an inference. No eta sweep was run with another font (R47).
- "The outcomes for Figure 4 that fail therefore probably reflect the paper's text and code disagreeing" sits badly with the next paragraph, which says the order depends on the font.

**README.** The table and stated facts hold. "Most differences follow from one choice" should add that several also follow from the font.

**Round-1 reasons.** All 33 match my report word for word.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Real font | **Open.** One request from my machine today also returned HTTP 403, so I can no longer say it is obtainable from here. |
| 2. 250 pixels | Resolved. Error at most 0.054% on eight pairs; blocks of 3 against 2 give ρ = 1.00000 (I16). |
| 3. Figure 8 | Resolved as far as access allows. The reason is now `other`, and two public networks are shown without deciding an outcome. |
| 4. Text against code | Resolved in substance, but now overstated (section 2). |
| 5. Marginal outcomes | Resolved. Fonts, seeds, reading (b) and the bin shift were run. |
| 6. 64-component fit | Resolved. Cause and convergence are shown and V6 was run; the sentence in I4 is stale. |
| 7. Bayes factors not specific | Resolved (R60). |
| 8. Optimiser | Resolved for all main variants (G4). |
| 9. Missing variants | Resolved. |
| 10. ICA components | Resolved. Classes, probabilities and excluded epochs are listed (R12, R17), and the compiled infomax matches MNE's (I13). |
| 11. Labels | Resolved in R0. The table in G27 still says "dataset" without naming the stand-in letters. |

**What remains that bears on a conclusion**
- **The font.** It decides fig4-jaccard-correlation, fig4-partial-wasserstein, fig4-h2 and supp-d-all-channels-similar, and probably supp-f. It also puts fig4-h1 and fig5a-early-peak at risk.
- **The attribution sentences.** They should name the font as a second cause, and give the V1 Bayes factors for all fonts.
- **Wrong numbers.** The record's values for fig7a-p1-gromov-lowest, fig7a-gromov-later and fig5a-early-peak need correcting. No outcome changes.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. Four of the eight findings carry a severity:

- **Finding 1 (major).** R8 shows no stimulus, font or electrode files. The rating is right.
- **Finding 2 (minor).** R6 shows 869 trials, 82 in block 10, 1 in block 11, and no boundary marker. The README sentence it cites is not printed. The rating is right.
- **Finding 3 (minor).** R7 shows 25 rows in 11 recordings, and the undescribed event type. The rating is right.
- **Finding 4 (minor).** R7 shows 28 targets without a response, all with accuracy 0. The rating is right.

No finding gives `versions` or `fixed_in`.

## End of run

15 turns, 2 minutes, $2.09 at API prices, result: success.
