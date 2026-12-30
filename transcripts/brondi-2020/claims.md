# brondi-2020 · claims · run 49513253422

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls; ls paper claims tools; grep -n "^#" docs/protocol.md
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 543 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/brondi-2020.yaml 2>/dev/null; grep -rl "74DX-JVC" --include=*.yaml . 2>/dev/null | grep -v node_modules | head; wc -l paper/*.txt; head -30 paper/*.txt; cat tools/claims_check.py | head -60; ls schemas
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "offset": 30,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "offset": 30,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the Results through Figure 5 so far; continuing with the remaining sections and Methods.

**Agent calls Bash**

```bash
cd  grep -n "^## \|^# " paper/*.txt; awk 'length($0)>0' paper/*.txt | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "offset": 150,
 "limit": 58
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "offset": 320,
 "limit": 125
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A25 "74dx-jvc" targets/ebrains_choices.yaml | head -80; which pdftotext; python -c "import fitz" 2>&1; python -c "import pypdf" 2>&1
```

```
Exit code 1
45-  - 10.25493/C8P7-6X0
46-  - 10.25493/HT6M-VF
47-  - 10.25493/VKV1-X9C
48:  - 10.25493/74DX-JVC
49-  - 10.25493/QFZK-FXS
50-  - 10.25493/XMPH-MTS
51-  - 10.25493/F9DP-WCQ
52-  - 10.25493/3PMM-FPW
53-  - 10.25493/YWYK-MGF
54-  behaviour:
55-  - 10.25493/8ATR-V87
56-  - 10.25493/A6JP-E63
57-  - 10.25493/9WBS-PK4
58-  - 10.25493/VTP5-8J9
59-  pharmacology:
60-  - 10.25493/9V51-TJT
61-exclude:
62-  atlases_and_maps:
63-    why: 'Reference atlases, parcellations, group-average connectivity and contrast maps, and atlas coordinates of recordings
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn -i "74dx" targets/ papers/ entries/ 2>/dev/null | grep -v ebrains_choices | head; ls targets | head -30
```

```
targets/ebrains.json:5502:   "id": "74dx-jvc",
targets/ebrains.json:5506:   "doi": "10.25493/74DX-JVC",
targets/ebrains.json:5510:    "10.25493/74DX-JVC"
papers/manifest.yaml:4331:  ebrains-74dx-jvc:
papers/match/ebrains-74dx-jvc.yaml:1:# Whether each paper EBRAINS:74dx-jvc names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/ebrains-74dx-jvc.yaml:5:  id: 74dx-jvc
papers/datasets/brondi-2020.yaml:8:  id: 74dx-jvc
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 5495,5560p targets/ebrains.json; cat papers/match/ebrains-74dx-jvc.yaml
```

```
"resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "74dx-jvc",
   "kg_id": "424f8f13-9d5f-41ac-a225-ba4c8517f19e",
   "name": "Recordings of mice layer IV barrel cortex activity using two-photon functional microscopy and Smart Line Scanning",
   "url": "https://search.kg.ebrains.eu/instances/424f8f13-9d5f-41ac-a225-ba4c8517f19e",
   "doi": "10.25493/74DX-JVC",
   "published_version": "v1",
   "latest": true,
   "versions": [
    "10.25493/74DX-JVC"
   ],
   "released": "2021-03-18",
   "license": "Creative Commons Attribution 4.0 International",
   "description": "Two-photon functional imaging using genetically encoded calcium indicators (GECIs) is one prominent tool to map neural activity. Under optimized experimental conditions, GECIs detect single action potentials in individual cells with high accuracy. However, using current approaches, these optimized conditions are never met when imaging large ensembles of neurons. Here, we developed a method that substantially increases the signal-to-noise ratio (SNR) of population imaging of GECIs by using galvanometric mirrors and fast smart line scan (SLS) trajectories. We validated our approach in anesthetized and awake mice on deep and dense GCaMP6 staining in the mouse barrel cortex during spontaneous and sensory-evoked activity. Compared to raster population imaging, SLS led to the availability of data with increased SNR and higher probability of detecting calcium events. Here, we share an example of a raster acquisition and multiple SLS acquisitions: such data can be used to perform population activity studies and to get a more precise identification of functional neuronal ensembles.",
[... 74 more lines not kept]
```

**Agent**

The main text and STAR Methods are complete; the code is "available on request" (no link). Supplementary figure legends (S1–S9) are only in the PDF, so I'll read those next.

**Agent calls Bash**

```bash
cd  which pdftotext pdfinfo mutool qpdf; ls -la paper/; pdfinfo paper/*mmc1.pdf 2>/dev/null | grep Pages; pdfinfo paper/*mmc2.pdf 2>/dev/null | grep Pages
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.supp-mmc1.pdf",
 "pages": "1-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "import pdfminer; print('pdfminer')" 2>&1 | tail -1; python -c "import PyPDF2; print('pypdf2')" 2>&1 | tail -1; ls node_modules | grep -i pdf; pip list 2>/dev/null | grep -i -E "pdf|mupdf"
```

```
ModuleNotFoundError: No module named 'pdfminer'
ModuleNotFoundError: No module named 'PyPDF2'
```

**Agent calls Bash**

```bash
cd $TMPDIR && pip install --target $TMPDIR/pylib pypdf 2>&1 | tail -2
```

```
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  PYTHONPATH=$TMPDIR/pylib python -c "
import pypdf,sys
for f in ['paper/10.1016-j.celrep.2020.01.105.supp-mmc1.pdf','paper/10.1016-j.celrep.2020.01.105.supp-mmc2.pdf']:
    r=pypdf.PdfReader(f); print(f,len(r.pages))
r=pypdf.PdfReader('paper/10.1016-j.celrep.2020.01.105.supp-mmc1.pdf')
open('$TMPDIR/mmc1.txt','w').write('\n\n=====PAGE=====\n'.join(p.extract_text() for p in r.pages))
"; wc -c $TMPDIR/mmc1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat $TMPDIR/mmc1.txt
```

```
Cell Reports, Volume 30
Supplemental Information
High-Accuracy Detection of Neuronal Ensemble
Activity in Two-Photon Functional Microscopy
Using Smart Line Scanning
Marco Brondi, Monica Moroni, Dania Vecchia, Manuel Molano-Mazón, Stefano
Panzeri, and Tommaso Fellin

=====PAGE=====
 
 
Figure S1. Selective expression of GCaMP6s in layer IV principal neurons of the mouse barrel cortex. Related to 
Figure 2. (A)  Two-photon image showing a coronal section of the barrel cortex of a Scnn1a-cre mouse injected with 
AAV1.Syn.Flex.GCaMP6s. (B)  Normalized fluorescence intensity as a function of cortical depth. The grey lines represent 
standard deviation, the dark line represents the average across FOVs (N = 4). (C)  Two-photon image showing a zoom on 
a single barrel. (D)  Normalized fluorescence intensity as a function of the barrel width (N = 4). (E-G) Two-photon image 
showing TdTomato expression (left panel, red), GCaMP6 (middle panel, green), and the merge in a coronal section of 
the barrel cortex from a bigenic Scnn1a-cre mouse x Floxed-TdTomato mouse injected with AAV1.Syn.Flex.GCaMP6s. 
(H) Percentage of observed cells under the different experimental conditons (N = 4 mice). (I) 3D intensity profile for four 
representative layer IV cells expressing GCaMP6s in vivo . (J) Fluorescence intensity profile along the cell’s diameter (N 
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat schemas/claims.schema.json | head -200
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 200,400p schemas/claims.schema.json
```

```
"then": {
              "required": [
                "where"
              ]
            }
          }
        ]
      }
    },
    "checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,400p tools/claims_check.py
```

```
return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
        m, e = f"{float(m):g}", str(int(e))
        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
        if m == "1":
            out.add(f"10{e}")
    if 0 < abs(v) < 0.001:
        plain = f"{v:.12f}".rstrip("0")
        out |= {plain, plain.lstrip("0")}
    return {f.lower() for f in out}


def check(claims_path: Path, paper_paths: list[Path]) -> int:
    doc = yaml.safe_load(claims_path.read_text())
[... 33 more lines not kept]
```

**Agent**

Now I'll look at a recent agent-written claims file to match the opening-comment convention.

**Agent calls Bash**

```bash
cd  ls -t claims/*.yaml | head -3; head -40 $(ls -t claims/*.yaml | head -1)
```

```
claims/zynudheen-2026.yaml
claims/zhuang-2025.yaml
claims/zhu-2023.yaml
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
[... 23 more lines not kept]
```

**Agent**

I have everything needed. Writing the claims file now (37 claims; supplement-only statistics come from the S7 to S9 legends in mmc1.pdf).

**Agent calls Write**

```json
{
 "file_path": "claims/brondi-2020.yaml",
 "content": "# Claims for Brondi, Moroni, Vecchia, Molano-Mazón, Panzeri & Fellin (2020), Cell Reports 30,\n# \"High-Accuracy Detection of Neuronal Ensemble Activity in Two-Photon Functional Microscopy Using\n# Smart Line Scanning\", doi:10.1016/j.celrep.2020.01.105, on EBRAINS 74DX-JVC\n# (doi:10.25493/74DX-JVC, \"Recordings of mice layer IV barrel cortex activity using two-photon\n# functional microscopy and Smart Line Scanning\").\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record: the open access JATS text from Europe PMC (PMC7043026; Summary,\n# Introduction, Results, Discussion, STAR Methods, figure legends of Figures 1 to 7), and the\n# Supplemental Information, Document S1 (mmc1.pdf, legends of Figures S1 to S9), whose text was\n# extracted from the PDF because the JATS text does not hold the supplementary legends. Document S2\n# (mmc2.pdf) is the article plus supplement and was not needed. No figure page was opened (no\n# renderer was available); no number below is read from a figure. Quotes are from the JATS text;\n# the statistics of Figures S2, S5 to S9 are from the supplementary legends and are not in the\n# JATS text, so the quote checker cannot find them there (they were confirmed by reading mmc1.pdf).\n#\n# Code read. None. The paper links no analysis code; its Data and Code Availability statement says\n# \"The dataset/code supporting the current study are available from the corresponding author on\n# request.\" Analyses used a custom MATLAB GUI (unpublished), NoRMCorre, CaImAn-MATLAB, FluoroSNNAP\n# (Miller et al., 2014, ensembles) and a genetic-algorithm travelling salesman solver (Key Resources\n# Table). Every method detail below is from the STAR Methods, the figure legends or the supplement,\n# and the details they leave open are named in the criteria.\n#\n# Data the paper used, as it reports them. Scnn1a-cre mice (crossed with C57BL/6J, or with a\n# tdTomato reporter line for Figure S1), AAV1.Syn.Flex.GCaMP6s injected in barrel cortex at P30 to\n# P33, imaged 10 to 20 days later in layer IV; 16 animals in total, both sexes. Anesthetized\n# (urethane) and awake head-fixed mice free to run on a wheel. Bruker Ultima II, 920 nm, dwell time\n# 4.4 us, pixel 0.77 um, 16 bit. Raster t-series (reference series of 60 to 100 frames for SLS\n# design; 16 raster t-series from 8 animals, frame period 0.79 +/- 0.17 s, 700 +/- 288 s long) and\n# smart line scans (SLS) with surround regions of 0 to 3 pixels, saved with their .xml\n# trajectories. Whisker stimulation by air puff (trains of 4 puffs of 200 ms, 1.5 psi, duty cycle\n# 0.5, 4 trains at 0.5 Hz per trial) or spontaneous activity. Simultaneous juxtasomal recordings\n# (MultiClamp 700B, filtered at 8 kHz, digitized at 10 kHz, Digidata 1440A, pClamp) with raster at\n# 10 or 30 Hz and SLS at 30 or 62.5 Hz (16 acquisitions, 8 FOVs, 4 animals), aligned by TTL. Galvo\n# command and feedback signals, a pollen grain and a fluorescent grid for the precision tests, and\n# a cortical slice for Figure S6A to S6C. Measured variables are pixel fluorescence over time (raster\n# frames, SLS lines), stimulus times, and spike times. The archive description says it holds \"an\n# example of a raster acquisition and multiple SLS acquisitions\", with ABF files; the comparisons\n# of SLS with raster scanning may therefore rest on few raster series.\n#\n# Methods common to the claims (STAR Methods), cited in each criterion that uses them.\n#   Pixel SNR (Semi-automatic FOV segmentation): the maximum of a pixel's fluorescence over the\n#   series divided by the standard deviation of its values below their 25th percentile. ROI SNR:\n#   the maximum of the ROI's mean trace divided by the standard deviation of the values below the\n#   25th percentile of the pooled fluorescence of its pixels.\n#   Signal SNR (Calcium activity extraction): the absolute maximum fluorescence of a ROI divided by\n#   the standard deviation of the fluorescence in its no-activity periods, these being the values\n#   below the 25th percentile of the mean trace.\n#   Events (Calcium activity extraction): on dF/F0 (F0 from the no-activity periods), outside\n#   baseline, above the 50th percentile of the ROI signal, with a time to peak compatible with\n#   GCaMP6s; timed at the peak. Evoked events in a 2 s window after a stimulus, with baseline from a\n#   7 s no-activity period before it. Small and large events split at the 50th percentile of their\n#   amplitude distribution.\n#   Neuropil (Motion correction and neuropil decontamination): raster, minus 0.7 times a visually\n#   chosen neuropil region; SLS, three ways (0.7 times PC1 of global neuropil pixels, 0.7 times PC1\n#   of the local surround pixels, or the ROI-weighted PC1 of the ROI raster), then pixel\n#   reassignment within ROI plus surround in a 10 s sliding window.\n#   Statistics (Quantification and Statistical Analysis): normality by Kolmogorov-Smirnov; paired t\n#   or Wilcoxon signed-rank for paired data, unpaired t, two-sample KS or Wilcoxon rank-sum for\n#   unpaired data; two-sided; alpha 0.05. Each claim uses the test its legend names.\n# Open details shared by several claims (each criterion says which it uses):\n#   S. Which trace the signal SNR is taken on. Readings: (a) the raw ROI fluorescence after the\n#      neuropil subtraction of its modality; (b) dF/F0 of that trace. For SLS, which of the three\n#      neuropil strategies; readings: global PC1, local PC1 (surround of 2 or more pixels only), and\n#      weighted ROI PC1. The outcome is the one all readings give.\n#   T. \"Time to peak compatible with GCaMP6s dynamics\" has no number. Readings chosen here, as the\n#      paper gives none: a rise from the last baseline sample to the peak of at most 0.5 s, and of\n#      at most 1 s.\n#   E. Ensembles (Ensembles detection): CaImAn NMF-denoised traces, a frame active when above 3 s.d.\n#      above 0, 1000 surrogates per ROI by shuffling active and inactive frames, threshold the\n#      coactive count exceeded by 5% of surrogates. Open: (a) the s.d. is that of the NMF trace, or\n#      (b) the noise level CaImAn estimates for the ROI; and the ensemble rate counts (c) every frame\n#      above threshold, or (d) runs of consecutive frames above threshold once, per minute of\n#      recording. Downsampled data are binned at 0.5 s after event detection (Methods).\nschema_version: 2\npaper: doi:10.1016/j.celrep.2020.01.105\nclaims:\n- id: intro-sls-gain\n  statement: Compared with raster scanning, SLS increased the SNR of calcium signals by about 60% on\n    average and the probability of detecting calcium events over the population by about 36%.\n  source: Introduction, paragraph 3\n  quote: \"Compared to raster scanning, SLS increased the SNR of calcium signals (average increase: ∼60%)\n    and led to a higher probability of detecting calcium events over population of neurons (average\n    probability increase: ∼36%)\"\n  expected:\n  - quantity: average SNR increase, SLS over raster\n    value: 60\n    tolerance: 6\n    unit: percent\n  - quantity: average increase in event detection probability, SLS over raster\n    value: 36\n    tolerance: 3.6\n    unit: percent\n  depends_on:\n  - fig5d-sls-higher-snr\n  - fig5e-more-responsive-cells\n  criterion: The paper does not say which data or which average these numbers come from. Readings\n    (a) the 360 cells of Figure 5D and 5E, as the ratio of the mean SLS value to the mean raster\n    value minus 1; (b) the same cells, as the mean of per-cell ratios minus 1; (c) for detection,\n    the difference of the fractions of responsive cells, in percentage points. Signal SNR and\n    responsiveness as in the Methods (open detail S for the trace). Reproduced when, under one\n    reading, both values are within tolerance; partially reproduced when one is.\n- id: fig2b-cytoplasm-higher-snr\n  statement: Pixel SNR is low in nuclear regions and high in the cytoplasm (1.4 +/- 0.4 against 3.6\n    +/- 1.5, 8 FOVs from 8 mice).\n  source: Results, SLS Samples Only the Pixels with the Most Information, paragraph 2; Figure 2B\n  quote: \"nuclear regions associated with low average SNR and cytoplasmic compartments with high\n    average SNR ( Figure 2 B; average SNR in nuclear region: 1.4 ± 0.4; average SNR in cytoplasm: 3.6\n    ± 1.5; n = 8 FOVs from 8 mice)\"\n  expected:\n  - quantity: average SNR in nuclear region\n    value: 1.4\n    tolerance: 0.4\n  - quantity: average SNR in cytoplasm\n    value: 3.6\n    tolerance: 1.5\n  criterion: Pixel SNR as defined in the Methods (Semi-automatic FOV segmentation) on raster\n    reference t-series of anesthetized mice. Nuclear and cytoplasmic regions were drawn by hand in\n    Fiji (Methods, Colocalization analysis); the drawings are needed or must be redrawn, which is\n    stated as an assumption. The \"average SNR\" of a region is open; readings (a) the mean of its\n    pixel SNRs, (b) the ROI SNR of the Methods over its pixels. Per FOV the mean over cells, then\n    mean and SD over FOVs. Reproduced when both means are within tolerance and the cytoplasm mean\n    exceeds the nuclear mean in every FOV.\n- id: fig2c-pixel-snr-heterogeneous\n  statement: Within the cytoplasm, pixel SNR is heterogeneous, its distribution differing from a\n    uniform distribution.\n  source: Results, SLS Samples Only the Pixels with the Most Information, paragraph 2; Figure 2C\n  quote: Within the cytoplasm, SNR values of individual pixels were variable, reflecting\n    non-homogeneous GCaMP6s staining inside cells\n  statistics:\n  - test: two-sample Kolmogorov-Smirnov, observed against uniform distribution\n    p: 3e-13\n    n: 164 cells from 8 mice\n  depends_on:\n  - fig2b-cytoplasm-higher-snr\n  criterion: Pixel SNR of cytoplasmic pixels pooled over the 164 cells. The uniform reference is not\n    specified; readings (a) a sample of the same size drawn uniformly between the observed minimum\n    and maximum, compared by two-sample KS (the paper's test; seed fixed, a standard choice); (b) a\n    one-sample KS test against the continuous uniform on that range; and the pooling, (c) all pixels\n    together, (d) per-cell SNR normalised to the cell's range. Reproduced when p < 0.05 under the\n    readings run.\n- id: fig2e-snr-peak\n  statement: In 94% of cells (571 of 604) the ROI SNR rises with the number of pixels added in order\n    of SNR and peaks (5.0 +/- 1.8) at 48 +/- 32 pixels, out of a box of 182 +/- 36 pixels about 11.8\n    um wide.\n  source: Results, SLS Samples Only the Pixels with the Most Information, paragraph 3; Figure 2E\n  quote: \"In the majority of the cells (94%, 571 out of 604 cells from 8 mice), we observed that the\n    average SNR within a ROI was an increasing function of the number of pixels ( n ) that reached a\n    peak (average peak value: 5.0 ± 1.8, n = 571 cells from 8 mice) for n = 48 ± 32 pixels per cell\n    (average total ROI surface: 182 ± 36 pixels\"\n  expected:\n  - quantity: fraction of cells with a peaked SNR curve\n    value: 94\n    tolerance: 9.4\n    unit: percent\n  - quantity: peak ROI SNR\n    value: 5.0\n    tolerance: 1.8\n  - quantity: number of pixels at the peak\n    value: 48\n    tolerance: 32\n    unit: pixels\n  - quantity: box surface\n    value: 182\n    tolerance: 36\n    unit: pixels\n  - quantity: box side\n    value: 11.8\n    tolerance: 0.7\n    unit: um\n  criterion: Per cell, pixels of the box ranked by pixel SNR, and the SNR computed for the first n\n    pixels for every n (Methods, Semi-automatic FOV segmentation). The mean of ranked pixel SNRs\n    cannot rise, so the curve is read as the ROI SNR of the Methods; its noise term is open,\n    readings (a) the SD of the pooled values below the 25th percentile of the n pixels' values, as\n    printed, (b) the SD of the values below the 25th percentile of the mean trace. A curve \"peaks\"\n    when its maximum lies at an n below the box size. Box centres and sizes were set by hand (Methods);\n    the SLS .xml trajectories or the GUI files are needed to recover them, else boxes of the reported\n    side are centred by hand, an assumption. Reproduced when, under one reading, all values are within\n    tolerance.\n- id: fig2-semiauto-beats-manual\n  statement: SNR-selected ROIs have a higher SNR than hand-drawn whole-cell ROIs (5.0 +/- 1.8 against\n    3.1 +/- 1.5) with fewer pixels (48 +/- 32 against 75 +/- 27).\n  source: Results, SLS Samples Only the Pixels with the Most Information, paragraph 3\n  quote: \"(average SNR in semiautomatic segmentation: 5.0 ± 1.8; average SNR of manual ROIs: 3.1 ±\n    1.5; n = 571 cells from 8 mice; two-sample KS test, p = 2E-50)\"\n  statistics:\n  - about: SNR, semiautomatic against manual ROIs\n    test: two-sample KS test\n    p: 2e-50\n    n: 571 cells from 8 mice\n  - about: pixel number, semiautomatic against manual ROIs\n    test: two-sample KS test\n    p: 2e-46\n    n: 571 cells from 8 mice\n  expected:\n  - quantity: SNR of manual ROIs\n    value: 3.1\n    tolerance: 1.5\n  - quantity: pixels in manual ROIs\n    value: 75\n    tolerance: 27\n    unit: pixels\n  depends_on:\n  - fig2e-snr-peak\n  criterion: Manual ROIs cover cytoplasm and nucleus, drawn in Fiji (Methods, Colocalization\n    analysis); if the drawings are not in the dataset they are redrawn by hand, an assumption. ROI\n    SNR as in fig2e-snr-peak. Reproduced when both KS tests give p < 0.05 with semiautomatic SNR\n    higher and pixel number lower, and the manual values are within tolerance.\n- id: figs2-pixel-selection-stable\n  statement: Pixel selection is stable over time; trajectories computed on quarter-length t-series\n    select as many pixels as on the whole series (6,513 +/- 1,113 against 6,547 +/- 1,190; ratio\n    1.03 +/- 0.25), 74.0% of pixels co-localize in all four quarters, and few non-colocalized pixels\n    fall in ROIs (0.21 +/- 0.08).\n  source: Results, Stability of Trajectory Computation and Precision of SLS, paragraph 1; Figure S2\n  quote: \"the average number of pixels was not different when SLS trajectory was computed on the\n    long versus short t-series (6,513 ± 1,113 pixels for the 8 long t-series versus 6,547 ± 1,190\n    pixels for 32 short t-series, F-test, p = 0.23)\"\n  statistics:\n  - about: pixel number, long against short t-series\n    test: F-test\n    p: 0.23\n    n: 8 long and 32 short t-series\n  - about: non-colocalized pixels inside against outside ROIs\n    test: two-sample KS test\n    p: 2e-4\n    n: 8 groups of 4 short t-series\n  expected:\n  - quantity: ratio of selected pixels, short over long t-series\n    value: 1.03\n    tolerance: 0.25\n  - quantity: pixels with 100% colocalization\n    value: 74.0\n    tolerance: 0.3\n    unit: percent\n  - quantity: fraction of non-colocalized pixels inside ROIs\n    value: 0.21\n    tolerance: 0.08\n  criterion: Reference raster t-series cut into four 62.5 s quarters (Figure S2) and segmented with\n    the semiautomatic method; colocalization as the Methods (Colocalization analysis) define it. The\n    absence of a difference in pixel number is judged on the paper's F-test (variance ratio, as named)\n    at 0.05; the means and the difference are reported. Reproduced when the F-test is not significant,\n    the KS test is, and the three values are within tolerance; partially reproduced when the tests\n    agree and a value is out of tolerance. The box placement is by hand (as fig2e-snr-peak).\n- id: figs2-scan-duration-stable\n  statement: Line scan duration does not differ between trajectories computed on long and short\n    t-series (0.049 +/- 0.019 s against 0.048 +/- 0.004 s).\n  source: Results, Stability of Trajectory Computation and Precision of SLS, paragraph 1\n  quote: \"We found no difference in scan duration under the different conditions (average line scan\n    duration for 8 long t-series: 0.049 ± 0.019 s; average line scan duration for 32 short t-series:\n    0.048 ± 0.004 s; paired t test, p = 0.77)\"\n  statistics:\n  - test: paired t test\n    p: 0.77\n    n: 8 long and 32 short t-series\n  depends_on:\n  - figs2-pixel-selection-stable\n  criterion: A claim of absence, judged on the paper's paired t test at 0.05. The pairing of 8 long\n    with 32 short series is not stated; reading, each long series paired with the mean of its four\n    quarters, the only pairing the numbers allow. Duration from the trajectory length (from the\n    genetic algorithm, Key Resources Table) at 4.4 us per pixel, or as recorded. Reproduced when the\n    test is not significant; the effect size is reported.\n- id: figs4-mirror-lag-and-position\n  statement: The lag between galvo command and feedback signals is largely independent of trajectory\n    angle (20 to 160 degrees), similar for SLS and raster scanning, and the mirror positioning error\n    of SLS against raster is below 1 um.\n  source: Results, Stability of Trajectory Computation and Precision of SLS, paragraphs 2 and 3;\n    Figure S4D and S4H\n  quote: We found that the time lag was largely independent on the trajectory angle and was similar\n    to the one observed during raster scanning ... We found this value to be <1 μm\n  criterion: Lag as the time of the peak of the command-feedback cross-correlogram, per polygon\n    trajectory, SLS and raster; positioning error as the distance at the peak of the cross-correlation\n    of SLS and raster intensity profiles across a pollen grain (Results, paragraphs 2 and 3). The\n    paper gives no test or bound for \"largely independent\"; readings (a) the range of lags across\n    angles within the spread of the SLS lags, (b) no significant linear trend of lag on angle at\n    0.05. Reproduced when under one reading lag is independent of angle, the SLS and raster lags are\n    within each other's spread, and the positioning error is below 1 um. Needs the galvo signals and\n    the pollen grain scans, which may not be in the dataset.\n- id: figs4jk-dwell-time-limit\n  statement: SLS signals acquired at dwell times of 3.6 to 4.4 us are highly correlated, while\n    correlation falls at 1.6 to 3.2 us, so mirror positioning becomes less accurate below 3.6 us.\n  source: Results, Stability of Trajectory Computation and Precision of SLS, paragraph 4; Figure S4J\n    and S4K\n  quote: Fluorescence signals acquired in the range 3.6 μs–4.4 μs were highly correlated, whereas\n    correlation decreased from those SLS acquired in the range 1.6 μs–3.2 μs\n  criterion: SLS on a fluorescent grid at dwell times 4.4 to 1.6 us in 0.4 us steps; Pearson\n    correlation of the signals between dwell times (Figure S4K). \"Highly correlated\" has no number;\n    readings (a) every pairwise r among 3.6, 4.0 and 4.4 us above every r involving a dwell of 3.2 us\n    or less with 4.4 us, (b) r with 4.4 us of at least 0.9 for 3.6 and 4.0 us and lower for each\n    shorter dwell. Reproduced under either reading.\n- id: figs5-repeated-scans-reliable\n  statement: Repeated SLS on a fluorescent grid show sharp transitions between fluorescent and dark\n    regions, so mirror movements are reliable across repetitions.\n  source: Results, Stability of Trajectory Computation and Precision of SLS, paragraph 5; Figure S5C\n  quote: We performed repetitive SLS on a grid ( Figure S5 ) and found that transitions between\n    fluorescent and non-fluorescent regions of the grid were sharp\n  statistics:\n  - about: SLS above noise, 0 against 0.77 um from the fluorescent region\n    test: paired t-test\n    p: 1e-7\n    n: 4 sequences of 10,000 SLS\n  - about: 0.77 against 1.54 um\n    test: paired t-test\n    p: 2e-8\n    n: 4 sequences of 10,000 SLS\n  - about: 1.54 against 2.31 um\n    test: paired t-test\n    p: 6e-9\n    n: 4 sequences of 10,000 SLS\n  - about: 2.31 against 3.08 um\n    test: paired t-test\n    p: 7e-12\n    n: 4 sequences of 10,000 SLS\n  - about: 3.08 against 3.85 um\n    test: paired t-test\n    p: 2e-8\n    n: 4 sequences of 10,000 SLS\n  criterion: Per border region (100 regions), the number of repetitions with intensity above noise as\n    a function of distance from the fluorescent region, averaged within each of the 4 sequences\n    (Figure S5C legend). The noise level is not given (the legend points to the STAR Methods, which\n    do not define it); readings (a) mean plus 3 SD of pixels in dark grid regions, (b) mean plus 2 SD.\n    Reproduced when the count falls with each 0.77 um step, each step significant by paired t at 0.05\n    across the 4 sequences. Needs the grid acquisitions.\n- id: figs6abc-rate-vs-cells-surround\n  statement: SLS duration rises linearly with the number of scanned cells, more steeply for larger\n    surrounds, the fraction of raster pixels scanned falls with cell number, and the acquisition rate\n    falls as the surround grows.\n  source: Results, Acquisition Rate versus Number of Imaged Cells in SLS, paragraph 1; Figure S6A to\n    S6C\n  quote: SLS duration was a linearly increasing function of the number of scanned cells and the slope\n    of the linear fit was higher for SLS with increasing surround\n  statistics:\n  - about: acquisition rate, surround 0 against 1\n    test: paired t-test\n    p: 0.009\n    n: 8 SLS acquisitions from 8 FOVs\n  - about: surround 0 against 2\n    test: paired t-test\n    p: 6e-4\n    n: 8 SLS acquisitions from 8 FOVs\n  - about: surround 0 against 3\n    test: paired t-test\n    p: 6e-4\n    n: 8 SLS acquisitions from 8 FOVs\n  criterion: For S6A and S6B, trajectories for subsets of 1 to 292 cells with surrounds 0 to 3, a\n    linear fit of duration on cell number per surround (slice data). Reproduced for A when every fit\n    has R2 of at least 0.9 (a standard choice, the paper gives none) and slopes increase with\n    surround; for B when the ratio falls with cell number. For S6C, acquisition rate by surround over\n    8 in vivo SLS; reproduced when surround 0 is faster than 1, 2 and 3 by paired t at 0.05. The\n    claim is reproduced when A, B and C hold, partially when some do.\n- id: figs6d-expression-level\n  statement: Low-expressing FOVs have fewer segmented cells (39 +/- 19 against 135 +/- 51) but need\n    more pixels per cell to maximise SNR (58 +/- 11 against 36 +/- 6), and their SLS acquisition\n    rate is higher.\n  source: Results, Acquisition Rate versus Number of Imaged Cells in SLS, paragraph 2; Figure S6D\n  quote: The number of segmented cells in low-expressing mice was lower than in high-expressing ones\n    (39 ± 19 cells, N = 4 experiments versus 135 ± 51 cells, N = 4 experiments; unpaired t test, p =\n    0.026) ... the number of pixels required to maximize the SNR in each cell in low-expressing cells\n    was higher than that in high-expressing animals (58 ± 11 pixels versus 36 ± 6 pixels,\n    respectively; N = 4 experiments; unpaired t test, p = 4E-4). The acquisition rate was higher for\n    low-expressing animals than in high-expressing animals\n  statistics:\n  - about: segmented cells, low against high expression\n    test: unpaired t test\n    p: 0.026\n    n: 4 and 4 experiments\n  - about: pixels per cell, low against high expression\n    test: unpaired t test\n    p: 4e-4\n    n: 4 and 4 experiments\n  - about: acquisition rate, low against high expression\n    test: paired t-test\n    p: 0.003\n    n: 16 SLS acquisitions from 4 FOVs each\n  expected:\n  - quantity: segmented cells, low expression\n    value: 39\n    tolerance: 19\n  - quantity: segmented cells, high expression\n    value: 135\n    tolerance: 51\n  - quantity: pixels per cell, low expression\n    value: 58\n    tolerance: 11\n  - quantity: pixels per cell, high expression\n    value: 36\n    tolerance: 6\n  depends_on:\n  - fig2e-snr-peak\n  criterion: FOVs split by mean fluorescence of the reference raster t-series, the 4 highest of 8 as\n    high (Methods, Image analysis). Reproduced when the three tests give p < 0.05 in the stated\n    direction and the four values are within tolerance; partially when the tests hold only.\n- id: fig3a-running-displacement\n  statement: Running awake mice show sudden large (3 um or more) displacements of the field of view,\n    while displacements in quiet wakefulness are small (below 3 um) and comparable to anesthesia.\n  source: Results, Motion Artifacts in SLS, paragraph 1; Figure 3A\n  quote: Sudden and large (≥3 μm) displacements of the FOV were observed upon running in awake\n    animals, whereas during quite wakefulness displacements were small (<3 μm) and comparable to those\n    observed under anesthesia\n  criterion: Raster t-series aligned offline by maximising frame-wise correlation (Results), per frame\n    X and Y displacement, 3 mice per state. Running periods are not defined and no wheel signal is\n    described; readings (a) states as labelled in the dataset, (b) frames with displacement of 3 um\n    or more taken as running. Reproduced when awake running series contain displacements of 3 um or\n    more and quiet and anesthetized series stay below 3 um. Needs raster series in all three states.\n- id: fig3b-large-artifacts-discarded\n  statement: A drop of the AR(2) fit to PC1 below a correlation of 0.3 flags large motion artifacts;\n    5 of 26 line scans in 3 awake mice and none of 22 in 3 anesthetized mice were discarded, and none\n    with a surround of 3 pixels.\n  source: Results, Motion Artifacts in SLS, paragraph 1; Figure 3B\n  quote: All SLS acquisitions with AR(2)-PC1 correlation values below 0.3 (5 out of 26 line scans in 3\n    awake mice and 0 out of 22 line scans in 3 anesthetized animals) were discarded\n  expected:\n  - quantity: discarded SLS, awake\n    value: 5\n    tolerance: 0.5\n  - quantity: discarded SLS, anesthetized\n    value: 0\n    tolerance: 0\n  - quantity: discarded SLS with surround 3, awake\n    value: 0\n    tolerance: 0\n  criterion: Per SLS, PC1 time vector of the [pixels x frames] raster by SVD (MATLAB pca), an AR(2)\n    fit, and the correlation of PC1 with its fit in a sliding window of about 10 s moved one frame at\n    a time; an artifact when it drops below 0.3 (Methods, Motion correction). Open, how the AR(2) is\n    fitted; readings (a) one fit over the whole series, one-step predictions compared in each window,\n    (b) a fit within each window. Pixel signals before neuropil subtraction. Reproduced when under one\n    reading the counts match (tolerance 10% of 5 rounds to exactly 5).\n- id: fig3de-pixel-reassignment\n  statement: Reassigning pixels by SNR in a 10 s sliding window (10 +/- 8 pixels per ROI) improves the\n    signal quality of SLS ROIs.\n  source: Results, Motion Artifacts in SLS, paragraph 2; Figure 3D and 3E\n  quote: \"(average number of reassigned pixels per ROI: 10 ± 8, n = 48 line scans from 3 awake and 3\n    anesthetized mice ... We observed that reassigning a limited number of pixels based on SNR values\n    within each ROI along the SLS improved signal quality\"\n  expected:\n    quantity: reassigned pixels per ROI\n    value: 10\n    tolerance: 8\n    unit: pixels\n  criterion: Reassignment as in the Methods (Motion correction, paragraph 2), after neuropil\n    subtraction; a pixel counts as reassigned when it is among the N best in any window and was not in\n    the original ROI (an open detail; reading (b) counts the mean per window). The paper shows SNR\n    gain for one ROI only; judged here per ROI with the Methods' paired test (paired t or Wilcoxon\n    signed-rank per KS normality) on signal SNR (open detail S) after against before reassignment.\n    Reproduced when the count is within tolerance and SNR is higher after, p < 0.05.\n- id: fig3f-reassignment-tracks-y\n  statement: The Y position of reassigned ROI pixels correlates with the Y motion that NoRMCorre finds\n    on the reference patch more than random pixels do, at every downsampling rate.\n  source: Results, Motion Artifacts in SLS, paragraph 3; Figure 3F right\n  quote: Correlation values between the average Y position of ROI pixels selected with pixel\n    reassignment and the Y shifts obtained by NoRMCorre on the reference patch were higher than\n    correlation values between the average Y position of randomly selected pixels\n  statistics:\n  - about: downsampling 0.5 Hz\n    test: paired t test\n    p: 2e-6\n    n: 13 SLS acquisitions\n  - about: downsampling 1 Hz\n    test: paired t test\n    p: 2e-4\n    n: 13 SLS acquisitions\n  - about: downsampling 2 Hz\n    test: paired t test\n    p: 2e-5\n    n: 13 SLS acquisitions\n  - about: downsampling 5 Hz\n    test: paired t test\n    p: 8e-9\n    n: 13 SLS acquisitions\n  depends_on:\n  - fig3de-pixel-reassignment\n  criterion: Reference patch data downsampled to 0.5, 1, 2 and 5 Hz, NoRMCorre shifts, and per\n    acquisition the Pearson correlation with the mean Y position of the reassigned ROI pixels (Figure\n    3F legend). The random control is not specified; readings (a) the same number of pixels drawn at\n    random from ROI plus surround in each window, (b) drawn at random from the whole SLS. Reproduced\n    when, under one reading, the paired t test across the 13 acquisitions gives p < 0.05 with\n    reassigned higher at all four rates; partially at one to three.\n- id: fig3f-x-not-significant\n  statement: For the X direction, reassigned ROI pixels tend to correlate more with NoRMCorre shifts\n    than random pixels, without reaching significance.\n  source: Results, Motion Artifacts in SLS, paragraph 3; Figure 3F left\n  quote: For the X direction, correlation of ROI pixels tended to be higher than those for randomly\n    selected pixels, but the effect did not reach significance\n  statistics:\n  - about: downsampling 0.5 Hz\n    test: paired t test\n    p: 0.08\n    n: 13 SLS acquisitions\n  - about: downsampling 1 Hz\n    test: paired t test\n    p: 0.18\n    n: 13 SLS acquisitions\n  - about: downsampling 2 Hz\n    test: paired t test\n    p: 0.06\n    n: 13 SLS acquisitions\n  - about: downsampling 5 Hz\n    test: paired t test\n    p: 0.32\n    n: 13 SLS acquisitions\n  depends_on:\n  - fig3f-reassignment-tracks-y\n  criterion: A claim of absence, judged on the paper's paired t test at 0.05 at each of the four\n    rates, with the random control of fig3f-reassignment-tracks-y reading (a). Reproduced when no rate\n    is significant; the mean differences are reported.\n- id: fig4cd-neuropil-pc1-correlation\n  statement: PC1 of local neuropil correlates strongly with PC1 of global neuropil for all surround\n    sizes, and PC1 of the ROIs correlates highly with global neuropil, so local and global neuropil\n    carry similar information.\n  source: Results, Neuropil Decontamination in SLS, paragraph 1; Figure 4C and 4D\n  quote: We observed a strong correlation between the two principal components ( Figures 4 B and 4C)\n    for all values of surround regions investigated ... Similarly, we observed a high correlation\n    between PC1 of the ROIs and the global neuropil\n  statistics:\n  - about: local against global PC1 correlation, surround 1 against 2 pixels\n    test: paired t test\n    p: 1e-11\n    n: 172 ROIs from 11 SLS\n  - about: surround 2 against 3 pixels\n    test: paired t test\n    p: 0.04\n    n: 172 ROIs from 11 SLS\n  - about: surround 3 against 4 pixels (as printed)\n    test: paired t test\n    p: 2e-9\n    n: 172 ROIs from 11 SLS\n  - about: ROI against global PC1 correlation, surround 0 against 1\n    test: paired t test\n    p: 0.1\n    n: 90 ROIs from 5 SLS\n  - about: surround 1 against 2\n    test: paired t test\n    p: 0.1\n    n: 90 ROIs from 5 SLS\n  - about: surround 2 against 3\n    test: paired t test\n    p: 0.96\n    n: 90 ROIs from 5 SLS\n  criterion: Pixel groups as in the Methods (Segmentation and ROIs detection; ROI within 1 pixel,\n    surround 2 to 4 pixels, background beyond 4); PC1 time vectors by SVD; per ROI the Pearson\n    correlation of its local neuropil PC1 (C) or ROI PC1 (D) with the global PC1, per surround value.\n    The legend for C prints a comparison of surround 3 against 4 although the panel spans 0 to 3, so\n    which surround values C holds is open; the readings are the four values 0 to 3 and the values\n    present in the data. \"Strong\" and \"high\" have no number; readings (a) mean r of at least 0.7, (b)\n    mean r of at least 0.5, at every surround. Reproduced when, under one reading, C and D hold at\n    every surround; the paired t tests between surrounds are reported.\n- id: fig4f-neuropil-reduces-correlation\n  statement: Each neuropil decontamination strategy (global, local and weighted PC1 subtraction)\n    reduces the pairwise correlation between SLS ROIs compared with raw signals.\n  source: Results, Neuropil Decontamination in SLS, paragraph 1; Figure 4F\n  quote: After this procedure was performed, we found that the correlation between the signals of\n    different ROIs was reduced\n  statistics:\n  - about: raw against global np subtraction\n    test: Wilcoxon rank-sum test\n    p: 0.02\n    n: 3,656 ROI pairs from 11 SLS\n  - about: raw against local np subtraction\n    test: Wilcoxon rank-sum test\n    p: 2e-4\n    n: 3,656 ROI pairs from 11 SLS\n  - about: raw against PC1 of the global np\n    test: Wilcoxon rank-sum test\n    p: 0.02\n    n: 3,656 ROI pairs from 11 SLS\n  criterion: The three strategies of the Methods (Motion correction and neuropil decontamination).\n    The scale of an SVD time vector is arbitrary, so what is multiplied by 0.7 is open; readings (a)\n    the rank-one reconstruction of the neuropil pixels averaged over pixels, in fluorescence units,\n    (b) the PC score (time vector times singular value) divided by the square root of the pixel\n    count. Pearson correlation of every ROI pair within each SLS, pooled. Reproduced when, under one\n    reading, each strategy lowers the correlation with Wilcoxon rank-sum p < 0.05; partially when one\n    or two do.\n- id: methods-pc1-variance\n  statement: The first principal component explains 15.5 +/- 9.2% of the variance of SLS pixel data,\n    12.4 +/- 7.7% of global neuropil pixels, 33.4 +/- 15.1% of local neuropil pixels and 55.9 +/-\n    12.1% of the ROI raster.\n  source: STAR Methods, Motion correction and neuropil decontamination\n  quote: PC1 accounted, on average across sessions, for 15.5 ± 9.2% of the variance of the data\n  expected:\n  - quantity: variance explained by PC1, all SLS pixels\n    value: 15.5\n    tolerance: 9.2\n    unit: percent\n  - quantity: variance explained by PC1, global neuropil pixels\n    value: 12.4\n    tolerance: 7.7\n    unit: percent\n  - quantity: variance explained by PC1, local neuropil pixels\n    value: 33.4\n    tolerance: 15.1\n    unit: percent\n  - quantity: variance explained by PC1, ROI raster\n    value: 55.9\n    tolerance: 12.1\n    unit: percent\n  criterion: MATLAB pca convention (mean-centred per pixel or ROI) on each SLS session; mean and SD\n    over sessions. For local neuropil the mean over ROIs within a session is taken first (open; the\n    pooled reading over all ROIs is run too). Reproduced when all four means are within tolerance.\n- id: fig5d-sls-higher-snr\n  statement: In the same 360 cells imaged by both methods during whisker stimulation, the SNR of\n    fluorescence events is higher with SLS (about 49 Hz) than with raster scanning (about 1 Hz).\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 1; Figure 5D\n  quote: The SNR of fluorescence transients ( Figure 5 D) and the fraction of responsive neurons (\n    Figure 5 E) were higher for SLS than for raster scanning\n  statistics:\n  - test: paired t test\n    p: 5e-4\n    n: 360 cells from 4 animals\n  expected:\n  - quantity: SLS acquisition rate\n    value: 49\n    tolerance: 2\n    unit: Hz\n  - quantity: raster acquisition rate\n    value: 1.0\n    tolerance: 0.1\n    unit: Hz\n  criterion: Signal SNR as in the Methods (Calcium activity extraction), open detail S, per cell in\n    raster and SLS series of the same cells in anesthetized mice. Reproduced when, under the readings\n    of S, the paired t test gives p < 0.05 with SLS higher. Needs raster and SLS series of the same\n    cells; the archive describes one raster example.\n- id: fig5e-more-responsive-cells\n  statement: A larger fraction of cells respond to whisker stimulation with SLS than with raster\n    scanning.\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 1; Figure 5E\n  quote: The SNR of fluorescence transients ( Figure 5 D) and the fraction of responsive neurons (\n    Figure 5 E) were higher for SLS than for raster scanning\n  statistics:\n  - test: paired t test\n    p: 4e-12\n    n: 360 cells from 4 animals\n  depends_on:\n  - fig5d-sls-higher-snr\n  criterion: A cell is responsive when at least one event is detected in the 2 s window after at\n    least one puff of a train (Methods), events as in the Methods with open detail T. A fraction\n    tested over 360 cells with a paired t test is open; readings (a) per cell, the fraction of trains\n    (or puffs) with a response, paired across methods; (b) per FOV, the fraction of responsive cells.\n    Reproduced when, under one reading, SLS is higher with p < 0.05 (paired t test).\n- id: fig5h-isolated-ap-snr\n  statement: For events from isolated APs, SNR is lower with raster at 10 Hz than at 30 Hz, similar\n    between raster and SLS at 30 Hz, and higher with SLS at 62.5 Hz than at 30 Hz.\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 2; Figure 5H\n  quote: We found that the SNR of fluorescence events recorded with SLS at 30 Hz had a similar SNR of\n    fluorescence transients recorded in the raster scanning at the same acquisition frequency of 30\n    Hz ... Raster scanning at 10 Hz reduced the SNR associated with fluorescence transients compared\n    to 30 Hz. In contrast, SLS at 62.5 Hz increased the SNR of fluorescence signals compared to that\n    of events recorded at 30 Hz\n  statistics:\n  - about: raster 10 Hz against raster 30 Hz\n    test: Wilcoxon rank-sum test\n    p: 5e-4\n    n: 16 acquisitions from 8 FOVs in 4 animals\n  - about: raster 30 Hz against SLS 30 Hz\n    test: Wilcoxon rank-sum test\n    p: 0.12\n    n: 16 acquisitions from 8 FOVs in 4 animals\n  - about: SLS 30 Hz against SLS 62.5 Hz\n    test: Wilcoxon rank-sum test\n    p: 7e-3\n    n: 16 acquisitions from 8 FOVs in 4 animals\n  criterion: Isolated APs have no AP 0.4 s before and 1 s after; APs from the juxtasomal trace\n    high-passed at 100 Hz with a threshold of 2 SD of a 10 s quiet period (Methods); SNR of the\n    associated events per open detail S, averaged per acquisition. Tests as the legend names them\n    (rank-sum; Wilcoxon signed-rank shown as a variant). Reproduced when the two differences are\n    significant in the stated direction at 0.05 and raster 30 Hz against SLS 30 Hz is not (absence on\n    the paper's test); partially when two of the three hold.\n- id: fig5i-single-ap-accuracy\n  statement: Accuracy of single AP detection rises with acquisition rate in both methods, is higher\n    with SLS than raster at 30 Hz, and reaches 0.9 with SLS at 62.5 Hz.\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 2; Figure 5I\n  quote: Importantly, the accuracy in detecting a single AP in SLS over a large group of cells was\n    higher than that recorded in raster scanning ( Figure 5 I), and it reached the value of 0.9 at\n    62.5 Hz\n  statistics:\n  - about: raster 10 Hz against raster 30 Hz\n    test: Wilcoxon rank-sum test\n    p: 2e-3\n    n: 16 acquisitions from 8 FOVs in 4 animals\n  - about: raster 30 Hz against SLS 30 Hz\n    test: Wilcoxon rank-sum test\n    p: 0.01\n    n: 16 acquisitions from 8 FOVs in 4 animals\n  - about: SLS 30 Hz against SLS 62.5 Hz\n    test: Wilcoxon rank-sum test\n    p: 2e-3\n    n: 16 acquisitions from 8 FOVs in 4 animals\n  expected:\n    quantity: single AP detection accuracy, SLS at 62.5 Hz\n    value: 0.9\n    tolerance: 0.09\n  depends_on:\n  - fig5h-isolated-ap-snr\n  criterion: Isolated APs as in fig5h-isolated-ap-snr; events per the Methods with open detail T. The\n    Methods define accuracy as the number of isolated APs over the number of corresponding events,\n    which can exceed 1; readings (a) the fraction of isolated APs with a detected event in a window\n    after the AP (window open; 1 s, the isolation interval, and the 2 s response window are run), (b)\n    the ratio as printed. Reproduced when, under one reading, the three comparisons are significant in\n    the stated direction (rank-sum at 0.05) and the SLS 62.5 Hz accuracy is within tolerance.\n- id: figs7-temporal-downsampling\n  statement: Temporal downsampling mildly but significantly lowers SNR and single AP accuracy; halving\n    the SLS rate lowers SNR by about 7% and accuracy by about 6%, and raster at 30 Hz downsampled to a\n    third still beats raster at 10 Hz.\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 3; Figure S7C,\n    S7C1, S7D, S7D1\n  quote: In SLS, downsampling the acquisition rate to half reduced the SNR by ∼7% and the accuracy by\n    ∼6% ( Figures S7 C and S7D). In raster scanning, downsampling to one-third data from series\n    acquired at 30 Hz led to SNR and accuracy values higher than those obtained by raster scanning a\n    larger FOV containing the same cell at 10 Hz\n  statistics:\n  - about: SNR, SLS 62.5 Hz against 50% of lines\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  - about: accuracy, SLS 62.5 Hz against 50% of lines\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  - about: SNR, raster 33% of 30 Hz frames against raster 10 Hz\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  - about: accuracy, raster 33% of 30 Hz frames against raster 10 Hz\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  expected:\n  - quantity: SNR reduction, SLS at half rate\n    value: 7\n    tolerance: 0.7\n    unit: percent\n  - quantity: accuracy reduction, SLS at half rate\n    value: 6\n    tolerance: 0.6\n    unit: percent\n  depends_on:\n  - fig5i-single-ap-accuracy\n  criterion: SLS lines or raster frames removed to keep 75, 50, 33 and 25% (Figure S7A); which lines\n    are removed is open, readings (a) regular decimation, (b) random removal (seed fixed). Reduction\n    as 1 minus the ratio of means across the 16 cells (or the mean of per-cell ratios, both run).\n    Reproduced when, under one reading, the two reductions are within tolerance and the four tests\n    give p < 0.05 in the stated direction; partially when the tests hold only.\n- id: figs7-spatial-downsampling\n  statement: Halving the pixels per cell lowers SNR by about 31% and accuracy by about 33% in SLS, and\n    by about 22% and 15% in raster scanning, a stronger dependence than on acquisition rate.\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 3; Figure S7G,\n    S7G1, S7H, S7H1\n  quote: In SLS, decreasing the number of pixels to half reduced the SNR by ∼31% and the accuracy by\n    ∼33% ( Figures S7 G and S7H). In raster scanning mode, decreasing the number of pixels to half\n    reduced the SNR by ∼22% and the accuracy by ∼15%\n  statistics:\n  - about: SNR, SLS all pixels at 62.5 Hz against 50%\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  - about: accuracy, SLS all pixels at 62.5 Hz against 50%\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  - about: SNR, raster all pixels at 30 Hz against 50%\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  - about: accuracy, raster all pixels at 30 Hz against 50%\n    test: paired sample Wilcoxon signed rank test\n    p: 4.8e-4\n    n: 16 cells from 8 FOV in 4 animals\n  expected:\n  - quantity: SNR reduction, SLS at half pixels\n    value: 31\n    tolerance: 3.1\n    unit: percent\n  - quantity: accuracy reduction, SLS at half pixels\n    value: 33\n    tolerance: 3.3\n    unit: percent\n  - quantity: SNR reduction, raster at half pixels\n    value: 22\n    tolerance: 2.2\n    unit: percent\n  - quantity: accuracy reduction, raster at half pixels\n    value: 15\n    tolerance: 1.5\n    unit: percent\n  depends_on:\n  - fig5i-single-ap-accuracy\n  criterion: Pixels of the cell removed at random to keep 75, 50, 33 and 25% (Figure S7E); one random\n    draw per cell with a fixed seed, and the mean over 100 draws as a variant (the number of draws is\n    not given). Reductions as in figs7-temporal-downsampling. Reproduced when the four reductions are\n    within tolerance and the four tests give p < 0.05; partially when the tests hold and the SLS\n    reductions exceed the SLS temporal ones.\n- id: photodamage-none\n  statement: Repeated SLS over 4 h causes no photodamage; firing rate (0.29 Hz) and the numbers of\n    identified and filled cells do not change between the first and fourth hour.\n  source: Results, Population Imaging with Single AP Resolution Using SLS, paragraph 4\n  quote: \"We found that the firing rate of imaged cells recorded in juxtasomal configuration did not\n    change between the first and the 4th h of imaging sessions (average firing rate estimated in 120\n    s: 0.29 ± 0.13 Hz during the first hour versus 0.29 ± 0.08 Hz during the 4th h of the imaging\n    session; paired t test, p = 0.85 from 4 FOVs in 4 anesthetized animals)\"\n  statistics:\n  - about: firing rate, first against fourth hour\n    test: paired t test\n    p: 0.85\n    n: 4 FOVs in 4 anesthetized animals\n  - about: total and filled cells, first against fourth hour\n    test: paired t test\n    p: 1\n    n: 4 FOVs in 4 anesthetized mice\n  expected:\n  - quantity: firing rate, first hour\n    value: 0.29\n    tolerance: 0.13\n    unit: Hz\n  - quantity: firing rate, fourth hour\n    value: 0.29\n    tolerance: 0.08\n    unit: Hz\n  criterion: A claim of absence, judged on the paper's paired t tests at 0.05. Firing rate over 120 s\n    of juxtasomal recording (spikes as in fig5h-isolated-ap-snr) in each hour; which 120 s is open,\n    readings the first and the last 120 s of the hour's recordings. Cell counts by the semiautomatic\n    segmentation, filled cells by eye. Reproduced when no test is significant and the rates are within\n    tolerance; the differences are reported.\n- id: fig6bc-ensemble-rate\n  statement: Ensemble rate is higher with SLS than with raster scanning during spontaneous and\n    air-puff evoked activity, in anesthetized mice at every SLS rate class and in awake mice.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure 6B\n    and 6C\n  quote: Indeed, ensemble rate was higher for SLS than for raster scanning during spontaneous and\n    sensory-evoked activities in both anesthetized ( Figure 6 B) and awake mice ( Figure 6 C)\n  statistics:\n  - about: anesthetized, spontaneous, raster against SLS 0 to 20 Hz\n    test: paired t test\n    p: 0.01\n    n: 6 raster and 6 SLS from 6 mice\n  - about: anesthetized, spontaneous, raster against SLS 20 to 40 Hz\n    test: paired t test\n    p: 3e-7\n    n: 6 raster and 6 SLS from 6 mice\n  - about: anesthetized, spontaneous, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 6e-8\n    n: 6 raster and 3 SLS from 6 mice\n  - about: anesthetized, air puff, raster against SLS 0 to 20 Hz\n    test: unpaired t test\n    p: 1e-7\n    n: 20 raster and 15 SLS from 6 mice\n  - about: anesthetized, air puff, raster against SLS 20 to 40 Hz\n    test: unpaired t test\n    p: 6e-8\n    n: 20 raster and 13 SLS from 6 mice\n  - about: anesthetized, air puff, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 6e-7\n    n: 20 raster and 7 SLS from 6 mice\n  - about: awake, spontaneous, raster against SLS 0 to 20 Hz\n    test: unpaired t test\n    p: 4e-9\n    n: 5 raster and 4 SLS from 2 mice\n  - about: awake, air puff, raster against SLS 0 to 20 Hz\n    test: unpaired t test\n    p: 4e-9\n    n: 7 raster and 8 SLS from 2 mice\n  criterion: Ensembles per open detail E, on the original acquisition rate. SLS acquisitions grouped\n    by rate into 0 to 20, 20 to 40 and above 40 Hz (Results). Each comparison with the test the\n    legend names, at 0.05. Reproduced when, under the readings of E, SLS is higher in every\n    comparison the data allow; partially when in at least half. Needs raster series of the same\n    animals; the archive describes one raster example, and comparisons without raster data are\n    reported as untestable.\n- id: fig6de-ensemble-rate-downsampled\n  statement: Ensemble rate stays higher with SLS than raster scanning after SLS is downsampled to the\n    raster acquisition rate, in anesthetized and awake mice.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure 6D\n    and 6E\n  quote: We found that the ensemble rate of spontaneous and sensory-evoked activities was still higher\n    in downsampled SLS than in raster scanning in both anesthetized ( Figure 6 D) and awake mice (\n    Figure 6 E)\n  statistics:\n  - about: anesthetized, spontaneous, raster against SLS 0 to 20 Hz\n    test: paired t test\n    p: 0.01\n  - about: anesthetized, spontaneous, raster against SLS 20 to 40 Hz\n    test: paired t test\n    p: 1e-4\n  - about: anesthetized, spontaneous, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 5e-5\n  - about: anesthetized, air puff, raster against SLS 0 to 20 Hz\n    test: unpaired t test\n    p: 2e-6\n  - about: anesthetized, air puff, raster against SLS 20 to 40 Hz\n    test: unpaired t test\n    p: 7e-7\n  - about: anesthetized, air puff, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 3e-5\n  - about: awake, spontaneous\n    test: unpaired t test\n    p: 2e-7\n  - about: awake, air puff\n    test: t test\n    p: 3e-7\n  depends_on:\n  - fig6bc-ensemble-rate\n  criterion: As fig6bc-ensemble-rate, after events are detected on the original traces and binned at\n    0.5 s for both raster and SLS (Methods, Ensembles detection). The Results say SLS was downsampled\n    to match the raster rate (about 1 Hz) while the Methods give 0.5 s bins for both; readings (a)\n    0.5 s bins for both, (b) SLS binned to the raster frame period of the session. Reproduced when,\n    under one reading, SLS is higher in every testable comparison at 0.05; partially in at least half.\n- id: fig7ab-event-rate\n  statement: The rate of detected calcium events is higher with SLS than raster scanning, at the\n    original rate and after downsampling, in anesthetized and awake mice, except at the original rate\n    for spontaneous activity with SLS at 0 to 20 Hz in anesthetized mice.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure 7A and\n    7B\n  quote: we observed that the rate of detected calcium events for spontaneous and sensory-evoked\n    activities was higher for SLS than for raster scanning in both anesthetized ( Figure 7 A, left)\n    and awake mice ( Figure 7 B, left). The higher calcium event rate in SLS was still observed when\n    SLS acquisitions were downsampled\n  statistics:\n  - about: anesthetized, spontaneous, original rate, raster against SLS 0 to 20 Hz\n    test: paired t test\n    p: 0.32\n  - about: anesthetized, spontaneous, original rate, raster against SLS 20 to 40 Hz\n    test: paired t test\n    p: 4e-3\n  - about: anesthetized, spontaneous, original rate, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 1e-4\n  - about: anesthetized, spontaneous, downsampled, raster against SLS 0 to 20 Hz\n    test: paired t test\n    p: 0.02\n  - about: anesthetized, spontaneous, downsampled, raster against SLS 20 to 40 Hz\n    test: paired t test\n    p: 1e-4\n  - about: anesthetized, spontaneous, downsampled, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 1e-4\n  - about: anesthetized, air puff, original rate, raster against SLS 0 to 20 Hz\n    test: unpaired t test\n    p: 0.01\n  - about: anesthetized, air puff, original rate, raster against SLS 20 to 40 Hz and above 40 Hz\n    test: unpaired t test\n    p: 1e-4\n  - about: anesthetized, air puff, downsampled, raster against SLS 0 to 20 Hz\n    test: unpaired t test\n    p: 1e-4\n  - about: anesthetized, air puff, downsampled, raster against SLS 20 to 40 Hz\n    test: unpaired t test\n    p: 3e-6\n  - about: anesthetized, air puff, downsampled, raster against SLS above 40 Hz\n    test: unpaired t test\n    p: 6e-8\n  - about: awake, spontaneous, original rate\n    test: unpaired t test\n    p: 4e-6\n  - about: awake, spontaneous, downsampled\n    test: unpaired t test\n    p: 9e-6\n  - about: awake, air puff, original rate\n    test: unpaired t test\n    p: 2e-8\n  - about: awake, air puff, downsampled\n    test: unpaired t test\n    p: 6e-8\n  criterion: Events per the Methods (open detail T) on dF/F0 of each ROI; rate as events per ROI per\n    minute, averaged over ROIs per acquisition (the paper gives no unit; events per acquisition per\n    minute is run as a variant). Downsampling as in fig6de-ensemble-rate-downsampled. Each comparison\n    with the legend's test at 0.05. Reproduced when SLS is higher in every testable comparison the\n    legend reports significant and the anesthetized spontaneous SLS 0 to 20 Hz comparison at the\n    original rate is not significant; partially when at least half hold.\n- id: figs8ab-coactivity-threshold\n  statement: The coactivity threshold for ensemble detection is lower with SLS than with raster\n    scanning, in anesthetized and awake mice, during spontaneous and evoked activity.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure S8A\n    and S8B, left panels\n  quote: The coactivity threshold (left panels in Figures S8 A and S8B) was lower\n  statistics:\n  - about: anesthetized, spontaneous, raster against SLS 0 to 20 Hz\n    test: paired t-test\n    p: 1e-4\n  - about: anesthetized, spontaneous, raster against SLS 20 to 40 Hz\n    test: paired t-test\n    p: 1e-5\n  - about: anesthetized, spontaneous, raster against SLS above 40 Hz\n    test: paired t-test\n    p: 1e-4\n  - about: anesthetized, air puff, raster against each SLS rate class\n    test: paired t-test\n    p: 6e-8\n  - about: awake, spontaneous\n    test: paired t-test\n    p: 1e-4\n  - about: awake, air puff\n    test: paired t-test\n    p: 4e-5\n  depends_on:\n  - fig6bc-ensemble-rate\n  criterion: The coactivity threshold is the surrogate-based count of open detail E, per acquisition,\n    at the original rate. Since thresholds count cells, readings (a) the count, (b) the count over\n    the number of ROIs (the paper does not say which it plots). Reproduced when, under one reading,\n    SLS is lower in every testable comparison at 0.05 by the legend's test.\n- id: figs8cd-time-to-peak\n  statement: The time to peak of isolated calcium events is shorter with SLS than with raster\n    scanning, in anesthetized and awake mice.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure S8C\n    and S8D\n  quote: the time to peak of calcium events ( Figures S8 C and S8D) was smaller in SLS than in raster\n    scanning\n  statistics:\n  - about: anesthetized, each comparison of raster against an SLS rate class, spontaneous and air puff\n    test: paired t-test\n    p: 6e-8\n  - about: awake, spontaneous\n    test: paired t-test\n    p: 2e-6\n  - about: awake, air puff\n    test: paired t-test\n    p: 8e-8\n  criterion: Events per the Methods with open detail T (whose bound limits time to peak, so both\n    readings are run); \"isolated\" events in imaging-only data are not defined, readings (a) events\n    with no other event in the preceding 0.4 s and following 1 s, as for isolated APs, (b) all\n    events. Time to peak from the last baseline sample before the event to the peak. Reproduced when,\n    under one reading, SLS is shorter in every testable comparison at 0.05. Raster frame periods near\n    1 s bound time to peak from below; this is reported.\n- id: fig7cd-small-event-amplitude\n  statement: The normalized amplitude of small calcium events is smaller with SLS than with raster\n    scanning, in anesthetized and awake mice.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure 7C and\n    7D; Figure S9B\n  quote: The amplitude of these small events was smaller in SLS than in raster scanning\n  statistics:\n  - about: anesthetized, each comparison of raster against an SLS rate class, spontaneous and air puff\n    test: paired or unpaired t test, as in the legend\n    p: 6e-8\n  - about: awake, spontaneous\n    test: unpaired t test\n    p: 2e-6\n  - about: awake, air puff\n    test: unpaired t test\n    p: 1e-7\n  depends_on:\n  - fig7ab-event-rate\n  criterion: Small events are those below the 50th percentile of the event amplitude distribution\n    (Methods); whether that distribution is per ROI, per acquisition or pooled is open, and all three\n    are run. The normalization of amplitude is not given; readings (a) amplitude over the ROI's\n    maximum dF/F0, (b) amplitude over the median event amplitude of the ROI. Reproduced when, under\n    one reading, SLS is lower in every testable comparison at 0.05 by the legend's test.\n- id: figs9de-nmf-modules\n  statement: More NMF modules, relative to the number of ROIs, are needed to reach a given VAF with SLS\n    than with raster scanning, and the difference disappears when SLS is downsampled to the raster\n    rate.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 2; Figure S9D\n    and S9E\n  quote: We found that higher numbers of modules were needed to reach a given VAF level for SLS than\n    for raster scanning ( Figures S9 D and S9E) ... Upon downsampling of SLS (SLS binned in Figures S9\n    D and S9E), this difference in VAF was no longer observed\n  statistics:\n  - about: anesthetized, VAF 10%\n    test: paired t-test\n    p: 3e-12\n  - about: anesthetized, VAF 20%\n    test: paired t-test\n    p: 1e-12\n  - about: anesthetized, VAF 30%\n    test: paired t-test\n    p: 1e-12\n  - about: anesthetized, VAF 40%\n    test: paired t-test\n    p: 2e-12\n  - about: anesthetized, VAF 50%\n    test: paired t-test\n    p: 2e-11\n  - about: anesthetized, VAF 60%\n    test: paired t-test\n    p: 4e-8\n  - about: anesthetized, VAF 70%\n    test: paired t-test\n    p: 0.025\n  - about: anesthetized, VAF 80%\n    test: paired t-test\n    p: 0.072\n  - about: anesthetized, VAF 90%\n    test: paired t-test\n    p: 0.003\n  - about: awake, VAF 10%\n    test: paired t-test\n    p: 7e-5\n  - about: awake, VAF 20%\n    test: paired t-test\n    p: 1e-4\n  - about: awake, VAF 30%\n    test: paired t-test\n    p: 2e-4\n  - about: awake, VAF 40%\n    test: paired t-test\n    p: 0.001\n  - about: awake, VAF 50%\n    test: paired t-test\n    p: 0.078\n  - about: awake, VAF 60%\n    test: paired t-test\n    p: 0.88\n  - about: awake, VAF 70%\n    test: paired t-test\n    p: 0.12\n  - about: awake, VAF 80%\n    test: paired t-test\n    p: 0.008\n  - about: awake, VAF 90%\n    test: paired t-test\n    p: 0.01\n  depends_on:\n  - fig6bc-ensemble-rate\n  criterion: Spatial NMF of the normalized activity at ensemble frames (Figure S9D legend, \"from\n    ensemble activity\"), modules from 1 to the number of ROIs, VAF as in the Methods; the normalized\n    number of modules to reach each VAF level, 10 to 100%. Open, the normalization of activity\n    (readings, each ROI divided by its maximum, or z-scored then shifted to be non-negative) and the\n    NMF initialisation (a standard choice, multiplicative updates with a fixed seed). Reproduced when\n    SLS needs more modules at 10 to 40% VAF in both states at 0.05 by paired t, and SLS binned does\n    not differ from raster at any level; partially when only the first part holds.\n- id: figs9f-module-sparseness\n  statement: Functional modules from ensemble activity are spatially sparser with SLS than with raster\n    scanning, in anesthetized and awake mice.\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 2; Figure S9F\n  quote: the spatial sparseness of functional modules (computed in each FOV using the number of modules\n    giving 50% of VAF) was higher in SLS than in raster scanning\n  statistics:\n  - about: anesthetized raster against anesthetized SLS\n    test: two sample KS test\n    p: 6e-14\n    n: 38 raster and 31 SLS modules or acquisitions in total\n  - about: awake raster against awake SLS\n    test: two sample KS test\n    p: 2e-7\n    n: 38 raster and 31 SLS modules or acquisitions in total\n  depends_on:\n  - figs9de-nmf-modules\n  criterion: Modules at the number giving 50% VAF per FOV. The sparseness formula as extracted reads\n    sum of squared weights over sum of weights, while the text says it is 1 when one ROI takes part;\n    readings (a) sum of w squared over the square of the sum of w, (b) the printed form with weights\n    scaled to a maximum of 1. Reproduced when, under one reading, both KS tests give p < 0.05 with SLS\n    higher.\n- id: svm-decoding\n  statement: A support vector machine decodes the presence of the whisker stimulus above chance more\n    accurately from SLS than from raster data (0.09 +/- 0.02 against 0.01 +/- 0.03 above chance).\n  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 3\n  quote: \"We found that SVM decoded the presence/absence of the sensory stimulus with higher accuracy\n    in SLS acquisitions than raster scanning (see STAR Methods ; accuracy above chance level for SLS:\n    0.09 ± 0.02, n = 30; accuracy above chance level for raster scan: 0.01 ± 0.03, n = 20; Wilcoxon\n    rank-sum test, p = 3E-8)\"\n  statistics:\n  - test: Wilcoxon rank-sum test\n    p: 3e-8\n    n: 30 SLS and 20 raster acquisitions\n  expected:\n  - quantity: accuracy above chance, SLS\n    value: 0.09\n    tolerance: 0.02\n  - quantity: accuracy above chance, raster\n    value: 0.01\n    tolerance: 0.03\n  criterion: Methods, Support vector machine. Per series, frames labelled stimulus or baseline, chance\n    the fraction of baseline frames, 50% train and 50% test, 10-fold cross-validation on the training\n    half to choose parameters, series kept when at least half of ROIs show events in at least half of\n    the stimuli. Open; which frames are \"stimulus\" (readings, the puff train frames, or the 2 s\n    response windows), the input trace (dF/F0, or NMF-denoised traces), the split (random frames, or\n    first and second half), and the kernel and grid (readings, linear with C over 10^-3 to 10^3, and\n    RBF over the same C and gamma). Reproduced when, under one reading, both values are within\n    tolerance and the rank-sum test gives p < 0.05 with SLS higher; partially when only the test holds.\n- id: figs1-layer4-expression\n  statement: GCaMP6s expression in Scnn1a-cre mice is dense, deep and confined to layer IV principal\n    neurons of the barrel cortex.\n  source: Results, SLS Samples Only the Pixels with the Most Information, paragraph 2; Figure S1\n  quote: To test SLS, we used a dense and deep GCaMP6s staining in the mouse cortical layer IV\n  criterion: Histology (coronal sections, Figure S1A to S1H) is needed; the claim is judged by the\n    fluorescence profile over depth peaking within layer IV (Figure S1B, 4 FOVs) and, when the\n    tdTomato sections are present, most GCaMP6s cells also tdTomato-positive (the paper gives no\n    number; at least 80%, a standard choice). Not testable from in vivo functional data alone.\n"
}
```

```
File created successfully at: claims/brondi-2020.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt; echo ---; python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt $TMPDIR/mmc1.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

PyYAML reads `3e-13` as a string; I'll write the exponents with a decimal mantissa.

**Agent calls Bash**

```bash
cd  sed -i -E 's/^(\s+p: )([0-9])e-([0-9]+)$/\1\2.0e-\3/' claims/brondi-2020.yaml; python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt; echo ---; python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt $TMPDIR/mmc1.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

All 37 quotes pass. The supplement-only p-values also "pass" against the main text alone, which can only be chance substring matches, so I'll check that and correct the header note.

**Agent calls Bash**

```bash
cd  for v in 4.8E-4 7E-12 6E-9 0.009 0.003 0.025 0.072 0.88 6E-14 7E-5 1E-5 4E-5 8E-8 4E-8; do printf "%s: " $v; grep -o -i -- "$v" paper/*.txt | wc -l; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "7E-12\|Figure S9\. \|Figure S7\. " paper/*.txt | cut -c1-200; sed -n 445,460p paper/*.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent**

The text file does include the supplement (mmc1 and mmc2 extracted after the main text), so I'll correct the header accordingly.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "# Supplemental Information, Document S1 (mmc1.pdf, legends of Figures S1 to S9), whose text was\n# extracted from the PDF because the JATS text does not hold the supplementary legends. Document S2\n# (mmc2.pdf) is the article plus supplement and was not needed. No figure page was opened (no\n# renderer was available); no number below is read from a figure. Quotes are from the JATS text;\n# the statistics of Figures S2, S5 to S9 are from the supplementary legends and are not in the\n# JATS text, so the quote checker cannot find them there (they were confirmed by reading mmc1.pdf).",
 "new_string": "# Supplemental Information, Document S1 (mmc1.pdf, legends of Figures S1 to S9), as extracted into\n# the same text file after the main text. Document S2 (mmc2.pdf) is the article plus supplement and\n# added nothing. No figure page was opened (no renderer was available); no number below is read\n# from a figure. The statistics of Figures S2 and S5 to S9 are from the supplementary legends."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
n=yaml.compose(open('claims/brondi-2020.yaml'))
def walk(x):
    if isinstance(x,yaml.ScalarNode):
        if x.style is None and ': ' in x.value: print('PLAIN COLON', x.value[:80])
    elif isinstance(x,yaml.MappingNode):
        for k,v in x.value: walk(k); walk(v)
    elif isinstance(x,yaml.SequenceNode):
        for v in x.value: walk(v)
walk(n)
EOF
grep -n -i "—\|rather" claims/brondi-2020.yaml; python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/brondi-2020.yaml`. The quote checker passes: 37 claims, 37 quotes, 116 statistical values, 0 problems. The file has no plain scalars containing ": ", no em dashes and no "rather". Nothing was committed.

**Text read.** I read the version of record: the open-access JATS text from Europe PMC (PMC7043026), with the main text, STAR Methods and the legends of Figures 1 to 7. I also read the Supplemental Information, Document S1 (legends of Figures S1 to S9), which is in the same `.txt` file after the main text. Document S2 is the article plus the supplement and added nothing. No figure page was opened, because no PDF renderer was available, so no number is read from a figure.

**Code.** The paper links none. It says data and code are "available from the corresponding author on request", so every method detail is cited to the Methods, the legends or the supplement.

**Claims.**
- **Coverage:** 37 claims, all with quotes and none needing `inferred`. They cover pixel SNR and ROI selection (Fig 2), stability and precision of the trajectories (S2, S4, S5), acquisition rate (S6), motion artifacts and pixel reassignment (Fig 3), neuropil (Fig 4), SNR, responsive cells and single-AP accuracy (Fig 5, S7), photodamage, ensemble and event rates (Fig 6, Fig 7, S8), NMF modules and sparseness (S9), SVM decoding and expression (S1).
- **Statistics:** 30 claims carry them, 116 p-values in all.
- **Expected values:** 17 claims have them. The tolerance is the paper's stated SD, or 10% where no spread is given.
- **Criteria:** 33 claims have one. Five are claims of absence, judged on the paper's own test: the Fig 3F X direction, scan duration, photodamage, and the raster 30 Hz against SLS 30 Hz comparison in Fig 5H, plus the pixel count, judged on the paper's F-test.

**Details the paper leaves open, with the readings named:**
- **SNR trace (detail S):** raw fluorescence or dF/F0 after neuropil subtraction, and for SLS, which of the three neuropil strategies (global, local or weighted ROI PC1).
- **Event rise time (detail T):** "compatible with GCaMP6s" has no number. The readings, chosen here, are at most 0.5 s and at most 1 s.
- **Ensembles (detail E):** the 3 SD is that of the NMF trace or CaImAn's noise estimate. The rate counts every frame above threshold, or each run of frames once.
- **Downsampling for ensembles:** 0.5 s bins for both methods, or SLS binned to the raster frame period.
- **ROI SNR curve (Fig 2E):** the mean of ranked pixel SNRs cannot peak, so it is read as the Methods' ROI SNR. Two noise terms are named.
- **Single-AP accuracy:** the Methods state the ratio upside down (APs over events). Readings are the fraction of APs with an event (with 1 s and 2 s windows) or the ratio as printed.
- **Responsive fraction:** per cell across stimuli, or per FOV.
- **Neuropil scaling:** what the 0.7 multiplies, since an SVD time vector has arbitrary scale.
- **Sparseness formula:** as printed it cannot equal 1 for a single ROI. Readings are Σw²/(Σw)², or weights scaled to a maximum of 1.
- **Uniform reference in the KS test (Fig 2C).**
- **Random-pixel control (Fig 3F).**
- **Normalization of small-event amplitude, and the percentile pool that defines "small".**
- **NMF input normalization.**
- **SVM:** the stimulus frames, input trace, train/test split and kernel.
- **"Strong" correlation (Fig 4C/D):** no number given.
- **Legend inconsistency (Fig 4C):** the legend compares surround 3 against 4 although the panel spans 0 to 3.
- **Downsampling method (S7):** regular or random removal.
- **Smaller items:** the Fig 3B AR(2) fitting, the pairing in the duration test, the noise level in S5, and the running state in Fig 3A.

**Missing for some claims.**
- **Hand-drawn ROIs and boxes:** the manual Fiji ROIs and the hand-placed segmentation boxes (Figs 2B and 2E, and the manual-ROI comparison) are not described as deposited. They would have to be redrawn by hand, which is stated as an assumption.
- **Raster data:** the archive says it holds only "an example of a raster acquisition", so most SLS-against-raster comparisons (Figs 5D/E, 6, 7, S8, S9) may not be testable.
- **Calibration and histology data:** the galvo signals, pollen grain, fluorescent grid, cortical slice and histology (S1, S4 to S6) are probably not in the dataset.

## End of run

30 turns, 6 minutes, $2.52 at API prices, result: success.
