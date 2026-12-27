# sicardi-2026 · claims · run 50866889767

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls -la paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l paper/*.txt; head -40 paper/*.txt; grep -n "github\|gitlab\|zenodo\|EBRAINS\|ebrains" paper/*.txt | head -30; cat papers/datasets/sicardi-2026.yaml; ls tools/; ls claims | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rli "ywyk" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v transcripts | head; grep -n "=== page\|^Supplement\|=== supp" paper/*.txt | awk 'NR%5==1' | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/ebrains-ywyk-mgf.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
for t in (items if isinstance(items,list) else items.values()):
  s=json.dumps(t)
  if 'ywyk' in s.lower(): print(json.dumps(t,indent=1)[:3000])
"; grep -n "SUPPLEMENT\|Supplementary\|supp[0-9]\|^=== " paper/*.txt | grep -v "=== page" | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.01.08.698542.txt",
 "offset": 40,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.01.08.698542.txt",
 "offset": 740,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.01.08.698542.txt",
 "offset": 1440,
 "limit": 800
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.01.08.698542.txt",
 "offset": 2238,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the main text and Methods; the paper links no analysis code. Now skimming the supplementary tables and the other supplements.

**Agent calls Bash**

```bash
grep -n "Table S[0-9]\|^Table\|fLi\|ICA\|functional connectivity\|rs-fMRI\|resting" paper/*.txt | sed -n '1,200p' | awk -F: '$1>2235'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.01.08.698542.txt",
 "offset": 4528,
 "limit": 780
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '6095,6120p;6195,6210p;6340,6362p;6550,6600p' paper/10.64898-2026.01.08.698542.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "dice\|wDSC" paper/*.txt | awk -F: '$1>5296' ; grep -n -i "fLi\|lateralization index\|one-sample\|Wilcoxon" paper/*.txt | awk -F: '$1>5296'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,80p' tools/claims_check.py; ls tools/api_schemas | head; grep -l "ebrains" claims/*.yaml | head -3
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
head -30 claims/domhof-2021.yaml; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
# Claims for Domhof, Jung, Eickhoff & Popovych (2021), "Parcellation-induced variation of empirical
# and simulated brain connectomes at group and subject levels", Network Neuroscience 5(3) 798-830,
# doi:10.1162/netn_a_00202, tested on EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, open access JATS from Europe PMC (PMC8567834), in
# paper/10.1162-netn_a_00202.txt: main text, Methods, figure legends 1 to 10, Tables 1 and 2, and the
# three supplements as extracted from their PDFs (s001 Supplementary Data Sheet, s002 Supplementary
# Method, s003 Supplementary Results, Figures S1 to S10). The equations are not in the text; their
# definitions were read from the code. Numbers shown only in figures (the R2 values of Figure 4, 9
# and 10, the bars of Figure 8A) could not be read: no main-text PDF was supplied, and the supplement
# PDFs are figure legends only. Claims on them carry the text's statements and criteria, not values.
#
# Code read. jugit.fz-juelich.de/inm7/public/parcellation-modelling at commit 92db808 (2021-06-25).
# 1GeneralCode holds the SC reconstruction shell scripts, the BOLD extraction and natural frequency
# code (DetermineOscillationFrequencies.py), the two model simulations (PhaseOscillator.py,
# ElectricalModel-CouplingDelay.py, with C++ integration in SupportLibraries), the grid maxima
# (ExtractMaxima.py) and the graph analysis (GraphAnalysis.py, GraphTheoryMetrics.py,
# LouvainFunctions.py). 3AnalysisVisualization holds the figure code (FigureCode.py, Figures.ipynb),
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));
p=s['\$defs'];print(json.dumps(p,indent=1)[:4000]); c=s['properties']['claims']['items']['properties']; print(json.dumps({k:v for k,v in c.items() if k in ('where','datasets')},indent=1))"
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 97 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.01.08.698542.pdf",
 "pages": "17"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import fitz
d=fitz.open('paper/10.64898-2026.01.08.698542.pdf')
for i in (16,):
  d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
print('ok')
"; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A6 "^AHA\|^SO $\|^SO$\|^MPOA\|^Brain" paper/*.txt | sed -n '1,80p'; sed -n '3155,3175p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>2293 && NR<3155 && /^AHA|^SO|^AVPV/{print NR": "$0; for(i=1;i<=10;i++){getline; print NR": "$0}}' paper/*.txt | head -50
```

Result: not kept, because it reads the paper's text.

**Agent**

I have what I need. Writing the claims file now: rs-fMRI claims (testable on this dataset) in full detail, the ex vivo volume, diffusion and MRS claims recorded from the paper.

**Agent calls Write**

```json
{
 "file_path": "claims/sicardi-2026.yaml",
 "content": "# Claims for Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, Prévot\n# & Ciobanu (2026), \"A 17.2T MRI atlas and multiparametric exploration of the mouse hypothalamus reveal\n# sexual dimorphism and lateralization\" (preprint title \"An Ultra-High-Resolution 17.2 T MRI Atlas\n# (HypoAtlas) and Multimodal Pipeline to Study the Mouse Hypothalamus: Sexual Dimorphism and\n# Lateralization Insights\"), doi:10.64898/2026.01.08.698542, tested on EBRAINS:YWYK-MGF.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol as stated in docs/protocol.md (version pilot-20, Reader).\n#\n# Text read. paper/10.64898-2026.01.08.698542.txt. Its header calls it the preprint with its\n# supplements, but the main text it holds is the Nature Communications \"Article in Press\" (doi\n# 10.1038/s41467-026-79208-y, received 8 February 2026, accepted 12 October 2026): Results, Discussion,\n# Methods, Table 1 and the legends of Figures 1 to 9. Three supplements: supp1, the Supplementary\n# Material (Supplementary Figures 1 to 3 legends, Tables S1 to S5); supp2, the Nature Portfolio\n# Reporting Summary; supp3, the Peer Review File with the authors' rebuttals. The figures could not be\n# viewed (no PDF renderer in this run), so values shown only in figure panels are not recorded. The\n# Source Data file the legends cite was not supplied.\n#\n# Code read. None. The paper links no analysis code. It names the software: Ginkgo\n# (framagit.org/cpoupon/gkg) for diffusion; AFNI 3dTshift and 3dWarp, FSL TOPUP, ANTs, RABIES 0.5.1,\n# FSL Melodic and dual regression, NBS 1.2 (MATLAB) and Python (nilearn 0.11.1, scipy 1.14.1,\n# statsmodels 0.14.4, mne-connectivity 0.7.0) for fMRI; LCModel 6.3 for MRS; GraphPad Prism 10 for the\n# volume, diffusion and MRS statistics (Reporting Summary, Software and code).\n#\n# Data the paper used (Methods; Table S5). 42 C57BL/6J mice, 21 male and 21 female, 2 to 5 months old,\n# in separate cohorts, all at 17.2 T:\n# - Ex vivo anatomy and diffusion: perfusion-fixed brains in the skull; 3D T2-weighted RARE at 40 um\n#   isotropic; multi-shell 3D diffusion PGSE-EPI at 100 um (b 2 to 19 ms/um2). Volumes on 7 females\n#   and 7 males (the Figure 2b legend says 6 females); sLi and tractography on \"13 mice\". A template\n#   was built from 12 of these images. Table S5 lists 7 females and 7 males.\n# - In vivo rs-fMRI under dexmedetomidine: two GE-EPI runs per mouse of 400 volumes, TR 1.5 s, 25\n#   coronal slices of 350 um, in-plane 173 um; n = 13 (Results, Figure 8 legend, Methods). Table S5\n#   lists 12 fMRI mice (6 female, 6 male); the archive describes 13 (6 male, 7 female). Estrous stage\n#   was not monitored for this cohort (rebuttal).\n# - In vivo 1H-MRS under isoflurane: a 6.5 uL voxel over the hypothalamus, LASER, females in diestrus;\n#   8 females and 7 males analysed (one male excluded, Reporting Summary).\n# EBRAINS:YWYK-MGF (\"17.2 T resting-state fMRI dataset from adult mouse brains normalized to the\n# HypoAtlas\") is described as the rs-fMRI of 13 mice, head-motion-corrected and normalized to the\n# HypoAtlas. So only the rs-fMRI claims (fmri-* and fig8*, fc-*, ica-*, fli-*) can be tested on it.\n# The volume, diffusion, tractography and MRS data are \"available from the corresponding authors upon\n# request\" (Data availability); those claims are recorded for completeness.\n#\n# Outside data (step 4). The fMRI ROI analysis uses the paper's atlas, deposited on EBRAINS: the 40 um\n# template, doi:10.25493/BCZD-T18, and the hypothalamic segmentation, doi:10.25493/2SN7-JH7 (Data\n# availability). The atlas used for \"all subsequent analyses\" is the HypoAtlas merged into the DSURQE\n# MRI atlas (Dorr et al. 2008, refs 25 to 27; Results, Atlas integration), which supplies the\n# non-hypothalamic ROIs (Table 1 numbers 101 to 243).\n#\n# rs-fMRI pipeline, from Methods, fMRI processing and Functional connectivity, and the Reporting Summary\n# (cited in the criteria as \"the FC pipeline\"). Denoising, slice timing (3dTshift), deobliquing, TOPUP,\n# RABIES motion correction and normalization to the HypoAtlas template; Gaussian smoothing 0.3 mm FWHM;\n# band-pass 0.01 to 0.1 Hz; linear detrending; the first and last 20 volumes of each 400-volume run\n# removed (the Reporting Summary says \"edge cutoff 20 seconds\"; both readings are open, the Methods\n# reading first); six motion parameters and the mean CSF signal regressed out, white matter not\n# regressed; framewise displacement threshold 0.05 mm (Reporting Summary; whether frames were censored\n# is not stated); the two runs of a mouse concatenated into one series. ROI mean time series; Pearson\n# correlation per ROI pair; Fisher z. Hypothalamic nuclei with fewer than 6 voxels (left plus right) in\n# functional space, or outside the intersection of all subjects' brain masks, are excluded. Which of\n# these steps the deposited series already carry is for the author to find. The CSF mask is not named\n# (RABIES's own CSF mask in commonspace is the reading the software implies).\nschema_version: 2\npaper: doi:10.64898/2026.01.08.698542\nclaims:\n- id: fmri-dataset-link\n  kind: link\n  statement: The dataset holds the paper's rs-fMRI, 13 mice with two runs each of 400 volumes at TR\n    1.5 s, normalized to the HypoAtlas template, and the paper's atlas labels can be placed on it.\n  source: Methods, In vivo MRI, fMRI acquisitions; Methods, Exploring functional connectivity\n    lateralization; Table S5; Data availability\n  quote: Two BOLD rs-fMRI time series were acquired using a ... single shot Gradient Echo Echoplanar\n    (GE-EPI) sequence ... 400 repetitions\n  data: with_inputs\n  criterion: Reproduced when the dataset holds 13 mice with two runs of 400 volumes each (or one\n    concatenated series per mouse of 800 volumes, or of 720 after the edge volumes are removed), at\n    TR 1.5 s, and the HypoAtlas segmentation (EBRAINS doi:10.25493/2SN7-JH7) aligns with the series'\n    space so that hypothalamic ROI time series can be taken. The sex split is reported against Table\n    S5 (6 and 6) and the archive (6 male, 7 female); the paper gives n = 13 without a split.\n- id: atlas-24-nuclei\n  statement: A 40 um isotropic template was built from twelve ex vivo T2-weighted images, and 24\n    hypothalamic nuclei were segmented manually on it, with left and right labelled apart.\n  source: Results, Segmentation of mouse hypothalamic nuclei in 40-um resolution MRI space, paragraph\n    1; Methods, Segmentation of hypothalamic nuclei\n  quote: A 40-μm isotropic resolution mouse brain template was generated based on twelve\n    three-dimensional (3D) T2-weighted images acquired ex vivo at 17.2 T. This template was then used\n    to manually segment 24 hypothalamic nuclei\n  data: elsewhere\n  where: EBRAINS doi:10.25493/2SN7-JH7 (segmentation) and doi:10.25493/BCZD-T18 (template)\n  expected:\n  - quantity: hypothalamic nuclei segmented\n    value: 24\n    tolerance: 0\n  criterion: Count the distinct hypothalamic nuclei in the deposited segmentation, left and right\n    counted as one. Reproduced when there are 24 with separate left and right labels and the names\n    match Table 1 (AHA, ARH, AVPV, DMH, LA, LHA, LPO, MBs, ME, MnPO, MPN, MPOA, PeVN, PH, PMd, PMv,\n    PVH, SCN, SO, SuM, VLPO, VMH, VMPO, VOLT). Count tolerance 0, as it is a count of labels.\n- id: fig8b-excluded-nuclei\n  statement: In the rs-fMRI images the ME, SCN, VLPO, VMPO, AVPV and PeVN were not distinguishable or\n    were cropped and were excluded from the functional connectivity analysis; the VMH was partly\n    altered by susceptibility artifacts but kept.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Figure 8b; Methods, fMRI processing\n  quote: some hypothalamic nuclei, including the ME, SCN, VLPO, VMPO, and AVPV, as well as the PeVN,\n    which were identifiable in the high-resolution anatomical images, were not distinguishable or were\n    significantly cropped in the resting-state fMRI images (rsfMRI) and therefore excluded from the\n    functional connectivity analysis\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  criterion: The Methods' rule (fMRI processing, last paragraphs). Resample the HypoAtlas\n    segmentation into the functional space by nearest neighbour (a standard choice for labels; the\n    paper does not name it), intersect with the voxels present in every mouse's series (the paper\n    uses an intersection of RS2-Net brain masks, which the dataset may not hold; the nonzero voxels\n    common to all series are the reading available), and count each nucleus's voxels, left and right\n    together. Reproduced when the six named nuclei each have fewer than 6 voxels and the 15 nuclei of\n    the fLi list (MPOA, LPO, MPN, PVH, SO, AHA, LA, LHA, VMH, ARH, DMH, PH, PMv, PMd, MBs) each have 6\n    or more. Partially reproduced when five of the six fall below 6 (the Discussion speaks of five\n    excluded nuclei). The VMH and ARH counts are reported: the Results call the VMH partly altered,\n    while the Figure 8b legend marks the ARH with (-).\n- id: fc-no-sex-difference\n  statement: Functional connectivity does not differ between males and females, within the\n    hypothalamus or between the hypothalamus and the rest of the brain.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Methods, Functional connectivity\n  quote: No significant differences in functional connectivity were found between male and female\n    groups, either within the hypothalamus or between the hypothalamus and the rest of the brain,\n    using FDR-corrected two-tailed Mann–Whitney U tests\n  statistics:\n  - test: two-tailed Mann-Whitney U test per ROI pair\n    p: 0.05\n    p_relation: \">\"\n    corrected: FDR (Benjamini-Hochberg)\n    n: 13 mice\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  criterion: A claim of absence, judged on the paper's test. The FC pipeline, with hypothalamic\n    nuclei as separate left and right ROIs (Methods, Functional connectivity). For every pair of\n    hypothalamic ROIs, and every pair of a hypothalamic ROI with a non-hypothalamic atlas ROI, a\n    two-tailed Mann-Whitney U test of male against female Fisher z, Benjamini-Hochberg FDR. The\n    family is open; the readings are (a) all comparisons together (Reporting Summary, \"FDR correction\n    applied across all comparisons\") and (b) each of the two networks apart. Reproduced when no pair\n    has FDR-corrected p < 0.05; not reproduced when any does. The smallest corrected p and the\n    largest male-female difference in z are reported. NBS (NBS 1.2) is also named by the Methods; its\n    primary threshold, statistic and permutation count are not given, so it is shown as a variant\n    (t threshold 3.0, 5000 permutations, both NBS defaults) and does not decide the outcome.\n- id: ica-no-sex-difference\n  statement: The resting-state networks found by group ICA do not differ between males and females in\n    FSL dual regression.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Methods, Independent component analysis\n  quote: No sex differences were observed in the resting-state networks identified by group ICA97\n    using FSL’s dual regression102\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  criterion: A claim of absence, judged on the paper's test as far as the Methods give it. Melodic\n    group ICA with 30 components on all 13 mice pooled (Methods, Independent component analysis),\n    then FSL dual_regression with an unpaired two-group design (male against female) in randomise.\n    The permutation count and the inference are not given; the readings are FSL dual_regression with\n    5000 permutations and (a) TFCE family-wise corrected p < 0.05 or (b) voxelwise corrected p <\n    0.05, over all 30 components. Reproduced when no component has a voxel significant in either\n    direction under the reading used; the result under both readings is reported.\n- id: fig8a-novel-hypothalamic-components\n  statement: Group ICA of the rs-fMRI finds components extending into hypothalamic regions not\n    described before, including one involving the diagonal bands of Broca and the lateral preoptic\n    area.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Figure 8a; Discussion, paragraph 2\n  quote: Independent component analysis highlighting functional components involving the diagonal\n    bands of Broca and the lateral preoptic nucleus, among other regions\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  criterion: Melodic group ICA, 30 components, all 13 mice pooled (Methods, Independent component\n    analysis). The spatial-map threshold is not given; the readings are (a) z > 2 (the lower end of\n    the colour scale printed with Figure 8, 2.0 to 6.0) and (b) Melodic's mixture-model threshold\n    of 0.5. How a component \"involves\" a region is not defined; fixed here as a component whose\n    suprathreshold voxels include at least one voxel of the LPO (HypoAtlas) and of the diagonal band\n    (DSURQE label). Reproduced when, under one reading, at least one component meets this and is not\n    one of the four known networks of figs3-known-networks. Novelty with respect to the literature\n    cannot be tested and is not judged.\n- id: figs3-known-networks\n  statement: Group ICA recovers resting-state networks reported before in the mouse, in the default\n    mode network, the hippocampus, the hypothalamus and the lateral cortical network.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Supplementary Figure 3\n  quote: ICA components in the mouse brain identified by prior studies ... These components were found\n    in the default mode network (a), the hippocampus (HIP) (b), the hypothalamus (c), and the lateral\n    cortical network (d)\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  criterion: The same ICA as fig8a-novel-hypothalamic-components, with its two threshold readings.\n    The paper gives no rule for naming a component; fixed here as the atlas group that holds the most\n    suprathreshold voxels of the component, with the groups taken from Table 1 and refs 98 and 99:\n    default mode (cingulate areas 24 to 32 and retrosplenial 29 and 30), hippocampus (labels 101 to\n    115), hypothalamus (HypoAtlas nuclei) and lateral cortex (somatosensory, motor, insular,\n    auditory). Reproduced when all four are found among the 30 components under one reading;\n    partially reproduced for three.\n- id: fig8cd-significant-connections\n  statement: With the sexes pooled, the hypothalamic nuclei show significant functional connections\n    among themselves and with whole-brain grey matter.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Figure 8c and 8d\n  quote: Therefore, data from male and female subjects were pooled, and connectivity matrices were\n    constructed from Fisher-transformed correlation values, retaining only significant connections\n    (two-tailed Mann–Whitney U, FDR-corrected, p < 0.01)\n  statistics:\n  - test: two-tailed Mann-Whitney U test\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n    n: 13 mice\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  - fig8b-excluded-nuclei\n  criterion: The FC pipeline on the retained nuclei. The paper names a two-sample test for a one-group\n    question and does not say what the z values are compared with; the readings are (a) a two-sided\n    Wilcoxon signed-rank test of the 13 z values against 0 and (b) a two-sided Mann-Whitney U test of\n    the 13 z values against 13 zeros. Whether nuclei are left and right apart or combined is open\n    (Methods, Functional connectivity, builds both); both are run. Benjamini-Hochberg FDR over the\n    pairs of each matrix (8c, nucleus pairs; 8d, nucleus by non-hypothalamic ROI). Reproduced when,\n    under one reading, both matrices hold significant connections at corrected p < 0.01. The figure's\n    edges could not be read here, so the number of significant pairs is reported, not matched.\n- id: fc-arh-vmh\n  statement: The ARH and VMH, strongly connected structurally, also show strong resting-state\n    functional connectivity.\n  source: Results, Coupling of structural and functional connectivity in the hypothalamus, paragraph 1;\n    Figure 6\n  quote: Notably, the substantial structural connectivity observed between the VMH and the ARH was\n    complemented by strong resting-state functional connectivity (Fig. 6)\n  data: with_inputs\n  depends_on:\n  - fig8cd-significant-connections\n  criterion: The ARH-VMH pair (left and right combined, as Figures 4 to 7 use) is significant under\n    the test of fig8cd-significant-connections. \"Strong\" is not defined; the readings are (a) the\n    ARH's largest mean z among its connections to other retained hypothalamic nuclei is with the\n    VMH and (b) the ARH-VMH mean z is in the top quarter of all significant hypothalamic pairs.\n    Reproduced when the pair is significant and one reading holds; partially reproduced when it is\n    significant only.\n- id: fc-subiculum-mpoa\n  statement: Functional connectivity is found between the subiculum and the MPOA, a connection known\n    anatomically but not detected by the tractography.\n  source: Results, Coupling of structural and functional connectivity in the hypothalamus, paragraph 1;\n    Figure 4\n  quote: functional connectivity was identified between the subiculum and the MPOA (Fig. 4)\n  data: with_inputs\n  depends_on:\n  - fig8cd-significant-connections\n  criterion: Reproduced when the pair of the MPOA (left and right combined) with the subiculum (DSURQE\n    label 242, either side) has a positive mean z significant under one reading of\n    fig8cd-significant-connections.\n- id: fc-lha-dmh\n  statement: Functional connectivity is found between the LHA and the DMH, a connection known\n    anatomically but not detected by the tractography.\n  source: Results, Coupling of structural and functional connectivity in the hypothalamus, paragraph 1;\n    Figure 6\n  quote: functional connectivity was shown between the LHA and the DMH, which are known to be\n    structurally connected88,104 but not identified by our structural connectivity data (Fig. 6)\n  data: with_inputs\n  depends_on:\n  - fig8cd-significant-connections\n  criterion: Reproduced when the LHA-DMH pair (left and right combined) has a positive mean z\n    significant under one reading of fig8cd-significant-connections.\n- id: fli-no-lateralization\n  statement: The functional lateralization index does not differ from zero for any hypothalamic\n    nucleus, and does not depend on sex.\n  source: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Methods, Exploring functional connectivity lateralization\n  quote: Functional lateralization indices (fLi) did not differ significantly from zero for any of the\n    hypothalamic nuclei, suggesting a lack of detectable hemispheric asymmetry in functional\n    connectivity under the conditions studied\n  statistics:\n  - test: ordinary least squares regression of fLi on mean-centred sex, intercept and sex effect\n    p: 0.05\n    p_relation: \">\"\n    corrected: FDR\n    n: 15 nuclei, 13 mice\n  data: with_inputs\n  depends_on:\n  - fmri-dataset-link\n  criterion: A claim of absence, judged on the Methods' test. For each of the 15 nuclei (MPOA, LPO,\n    MPN, PVH, SO, AHA, LA, LHA, VMH, ARH, DMH, PH, PMv, PMd, MBs), per mouse, fLi = (mean z of the\n    right ROI with the right hemisphere minus mean z of the left ROI with the left hemisphere) divided\n    by the overall mean. Open details, with readings. The hemisphere is all atlas ROIs on that side\n    other than the ROI itself, midline ROIs left out. The overall mean is (a) the mean of the two\n    hemispheric means or (b) the mean z of the left-right combined nucleus with all other ROIs. Then\n    OLS of fLi on sex coded and mean-centred, intercept and sex tested by t, Benjamini-Hochberg FDR\n    over the 15 nuclei. Reproduced when no intercept and no sex effect has corrected p < 0.05 under\n    the paper's test; the readings are shown and, if they disagree, reading (a) is the main result as\n    the simpler one. The Results' wording \"did not differ significantly from zero\" without sex is\n    shown as a variant (one-sample Wilcoxon per nucleus).\n- id: fig4-7-wdsc\n  statement: Structure-function coupling, the weighted Dice similarity between group-averaged\n    tractography and rs-fMRI connectivity, exceeds 0.5 for all hypothalamic nuclei except the PVH\n    (0.489) and the PH (0.472).\n  source: Results, Coupling of structural and functional connectivity in the hypothalamus, paragraph 1;\n    Figures 4 to 7 and Supplementary Figure 1\n  quote: The resulting structural connectivity (SC)–functional connectivity (FC) coupling exceeded 0.5\n    (out of 1) for all hypothalamic nuclei studied, except for the PVH and PH, for which the wDSC were\n    0.489 and 0.472, respectively\n  expected:\n  - quantity: wDSC of the PVH\n    value: 0.489\n    tolerance: 0.0489\n  - quantity: wDSC of the PH\n    value: 0.472\n    tolerance: 0.0472\n  depends_on:\n  - fig8cd-significant-connections\n  criterion: Needs the group-averaged tractography matrix (13 ex vivo mice, thresholded as in\n    Methods, Diffusion MRI processing), which is not in the dataset, with the rs-fMRI matrix. Per\n    seed nucleus (left and right combined), structural weights are streamline counts and functional\n    weights Fisher z, each normalized to sum 1 (Methods, Linking structural and functional brain\n    networks). The formula is called a \"standard\" wDSC (rebuttal) and not written; the readings are\n    (a) the sum over targets of the smaller of the two weights and (b) 2 times the sum of products\n    over the sum of squares. Whether negative z enter is open; the readings are (i) set to 0 and\n    (ii) absolute value. Reproduced when, under one reading, every nucleus with both profiles has\n    wDSC above 0.5 except the PVH and PH, which are within tolerance.\n- id: fig2b-mpn-volume\n  statement: The MPN, normalized to whole-brain volume, is larger in males than in females (0.055\n    against 0.044).\n  source: Results, Sexual dimorphism and lateralization in the volumes of hypothalamic nuclei,\n    paragraph 1; Figure 2b; Table S1\n  quote: the MPN was observed to be larger in males than in females (0.055 ± 0.002 for males and 0.044\n    ± 0.002 for females, respectively; two-tailed Mann–Whitney test: U = 0, p = 0.0012)\n  statistics:\n  - test: two-tailed Mann-Whitney test\n    statistic: U = 0\n    p: 0.0012\n    n: 7 females and 7 males (Figure 2b legend, 6 females and 7 males)\n  expected:\n  - quantity: MPN normalized volume, males\n    value: 0.055\n    tolerance: 0.002\n  - quantity: MPN normalized volume, females\n    value: 0.044\n    tolerance: 0.002\n  criterion: Tolerances are the reported SEM. Volumes by voxel count of each atlas ROI mapped to each\n    ex vivo brain, divided by the brain volume (Methods, Anatomical MRI processing); the printed\n    values are on the scale of Table S1. Reproduced when both means are within tolerance and the\n    two-tailed Mann-Whitney test gives p < 0.05 with males larger.\n- id: fig2b-volumes-male-larger\n  statement: The PH, PeVN, PVH and AHA, normalized to whole-brain volume, are larger in males than in\n    females.\n  source: Results, Sexual dimorphism and lateralization in the volumes of hypothalamic nuclei,\n    paragraph 1; Figure 2b; Table S1\n  quote: the volumes of the PH, PeVN, PVH, and AHA, normalized to the whole brain, were greater in\n    males compared to females\n  statistics:\n  - about: PH\n    test: two-tailed Mann-Whitney test\n    statistic: U = 5, Cohen's d = 1.43\n    p: 0.0221\n  - about: PeVN\n    test: two-tailed Mann-Whitney test\n    statistic: U = 6, Cohen's d = 1.23\n    p: 0.035\n  - about: PVH\n    test: two-tailed Mann-Whitney test\n    statistic: U = 4, Cohen's d = 2.08\n    p: 0.014\n  - about: AHA\n    test: two-tailed Mann-Whitney test\n    statistic: U = 2, Cohen's d = 2.34\n    p: 0.0047\n  expected:\n  - quantity: PH normalized volume, males\n    value: 0.055\n    tolerance: 0.001\n  - quantity: PH normalized volume, females\n    value: 0.052\n    tolerance: 0.001\n  - quantity: PeVN normalized volume, males\n    value: 0.061\n    tolerance: 0.002\n  - quantity: PeVN normalized volume, females\n    value: 0.052\n    tolerance: 0.002\n  - quantity: PVH normalized volume, males\n    value: 0.034\n    tolerance: 0.002\n  - quantity: PVH normalized volume, females\n    value: 0.026\n    tolerance: 0.001\n  - quantity: AHA normalized volume, males\n    value: 0.106\n    tolerance: 0.002\n  - quantity: AHA normalized volume, females\n    value: 0.091\n    tolerance: 0.003\n  criterion: Tolerances are the reported SEM. The Results print the AHA as 0.09 for males and 0.11\n    for females, which contradicts \"greater in males\"; Table S1 gives 0.091 for females and 0.106 for\n    males, and these are the values recorded. Reproduced when, for each nucleus, males are larger by a\n    two-tailed Mann-Whitney test at p < 0.05 and the means are within tolerance; partially reproduced\n    when three of the four nuclei hold.\n- id: volume-no-other-dimorphism\n  statement: No other hypothalamic nucleus differs in total volume between the sexes.\n  source: Results, Sexual dimorphism and lateralization in the volumes of hypothalamic nuclei,\n    paragraph 2; Table S1\n  quote: No other hypothalamic nuclei studied showed sexual dimorphism in total volume\n  criterion: A claim of absence, judged on the paper's test (Table S1). For every other nucleus, a\n    two-tailed Mann-Whitney test of female against male normalized volume, uncorrected, at p < 0.05.\n    Reproduced when none is significant.\n- id: fig2c-so-volume-left\n  statement: The SO volume is larger on the left than on the right in both sexes.\n  source: Results, Sexual dimorphism and lateralization in the volumes of hypothalamic nuclei,\n    paragraph 2; Figure 2c; Table S2\n  quote: the volume of the SO revealed significant lateralization in both sexes, being significantly\n    higher on the left\n  statistics:\n  - about: females\n    test: two-tailed Mann-Whitney test\n    statistic: U = 3, Cohen's d = 1.61\n    p: 0.0041\n    n: 6 females (Figure 2c legend prints p = 0.041)\n  - about: males\n    test: two-tailed Mann-Whitney test\n    statistic: U = 6, Cohen's d = 1.57\n    p: 0.0175\n    n: 6 males in the Results, 7 in the Figure 2c legend\n  expected:\n  - quantity: SO normalized volume, females, left\n    value: 0.006\n    tolerance: 0.0004\n  - quantity: SO normalized volume, females, right\n    value: 0.005\n    tolerance: 0.0001\n  - quantity: SO normalized volume, males, left\n    value: 0.006\n    tolerance: 0.0003\n  - quantity: SO normalized volume, males, right\n    value: 0.005\n    tolerance: 0.0002\n  criterion: Tolerances are the reported SEM. Left against right by the unpaired two-tailed\n    Mann-Whitney test the paper names, within each sex. Reproduced when the left is larger at p <\n    0.05 in both sexes; partially reproduced in one.\n- id: fig2d-fa-female-higher\n  statement: Fractional anisotropy is higher in females than in males in the AVPV, the MPN and the\n    AHA.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1;\n    Figure 2d; Table S1\n  quote: the AVPV exhibited higher FA values in females compared to males (0.139 ± 0.008 in females vs\n    0.114 ± 0.005 in males ... Similar sex differences were found in the MPN, with higher FA values in\n    females than in males (0.1107 ± 0.004 in females vs. 0.088 ± 0.002 in males ... Sex-related\n    differences were also observed in the FA of the AHA (0.105 ± 0.004 in females vs. 0.095 ± 0.002\n    in males\n  statistics:\n  - about: AVPV\n    test: two-tailed Mann-Whitney test\n    statistic: U = 5, Cohen's d = 1.368\n    p: 0.0111\n    n: 7 females, 7 males\n  - about: MPN\n    test: two-tailed Mann-Whitney test\n    statistic: U = 0, Cohen's d = 3.089\n    p: 0.0006\n    n: 7 females, 7 males\n  - about: AHA\n    test: two-tailed Mann-Whitney test\n    statistic: U = 7, Cohen's d = 1.265\n    p: 0.0262\n    n: 7 females, 7 males\n  expected:\n  - quantity: AVPV FA, females\n    value: 0.139\n    tolerance: 0.008\n  - quantity: AVPV FA, males\n    value: 0.114\n    tolerance: 0.005\n  - quantity: MPN FA, females\n    value: 0.1107\n    tolerance: 0.004\n  - quantity: MPN FA, males\n    value: 0.088\n    tolerance: 0.002\n  - quantity: AHA FA, females\n    value: 0.105\n    tolerance: 0.004\n  - quantity: AHA FA, males\n    value: 0.095\n    tolerance: 0.002\n  criterion: Tolerances are the reported SEM. Mean FA per ROI of the atlas mapped to diffusion space\n    (Methods, Diffusion MRI processing), two-tailed Mann-Whitney per nucleus. Reproduced when each\n    nucleus shows females higher at p < 0.05 with means within tolerance; partially reproduced for\n    two of three.\n- id: md-rd-no-difference\n  statement: Mean and radial diffusivity show no sex difference and no lateralization within either\n    sex in any hypothalamic nucleus.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1; Tables\n    S1 and S2\n  quote: No significant differences in MD or RD were observed between males and females, nor were there\n    lateralization effects within the same sex for these metrics\n  criterion: A claim of absence, judged on the paper's test (Tables S1 and S2). Two-tailed\n    Mann-Whitney tests per nucleus, females against males and left against right within each sex,\n    uncorrected at p < 0.05. Reproduced when none is significant.\n- id: ndi-range\n  statement: Neurite density index values across hypothalamic nuclei range from 0.7 to 0.9, higher\n    than typical grey matter values.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1\n  quote: NDI values ranged from 0.7 to 0.9, substantially higher than the 0.4–0.5 values typically\n    reported for gray matter\n  expected:\n  - quantity: lowest nucleus mean NDI\n    value: 0.7\n    tolerance: 0.07\n  - quantity: highest nucleus mean NDI\n    value: 0.9\n    tolerance: 0.09\n  criterion: Per nucleus mean NDI over mice (NODDI as in Methods, Diffusion MRI processing). A\n    reported range; holds when all nucleus means lie within 0.63 to 0.99.\n- id: fig2e-lpo-fa-right\n  statement: FA of the LPO is higher on the right than on the left in both sexes.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1;\n    Figure 2e; Table S2\n  quote: FA revealed a lateralization of the LPO in both sexes, with a significantly higher FA on the\n    right side compared to the left\n  statistics:\n  - about: females\n    test: two-tailed Mann-Whitney test\n    statistic: U = 5, Cohen's d = 1.6\n    p: 0.011\n    n: 7 females\n  - about: males\n    test: two-tailed Mann-Whitney test\n    statistic: U = 4, Cohen's d = 1.78\n    p: 0.007\n    n: 7 males\n  expected:\n  - quantity: LPO FA, females, left\n    value: 0.161\n    tolerance: 0.008\n  - quantity: LPO FA, females, right\n    value: 0.194\n    tolerance: 0.008\n  - quantity: LPO FA, males, left\n    value: 0.144\n    tolerance: 0.01\n  - quantity: LPO FA, males, right\n    value: 0.182\n    tolerance: 0.006\n  criterion: Tolerances are the reported SEM. Reproduced when the right is higher at p < 0.05 by the\n    two-tailed Mann-Whitney test in both sexes; partially reproduced in one.\n- id: fig2e-pmv-fa-female\n  statement: FA of the PMv is higher on the right than on the left in females but not in males.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1;\n    Figure 2e\n  quote: The FA of the PMv was significantly higher on the right than on the left in females (0.11 ±\n    0.006 for the left side and 0.132 ± 0.004 for the right ... but not in males\n  statistics:\n  - about: females\n    test: two-tailed Mann-Whitney test\n    statistic: U = 4, Cohen's d = 1.62\n    p: 0.007\n    n: 7 females\n  - about: males\n    test: two-tailed Mann-Whitney test\n    statistic: U = 16, Cohen's d = 0.42\n    p: 0.3176\n    n: 7 males\n  criterion: Two-tailed Mann-Whitney test of left against right within each sex. Reproduced when\n    females show the right higher at p < 0.05 and males show no difference at p < 0.05.\n- id: fig2e-mpn-mpoa-fa-male\n  statement: FA of the MPN and the MPOA is higher on the right than on the left in males but not in\n    females.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1;\n    Figure 2e\n  quote: Conversely, the FA was higher on the right than on the left side in males for both the MPN\n    and the MPOA ... but not in females\n  statistics:\n  - about: MPN, males\n    test: two-tailed Mann-Whitney test\n    statistic: U = 2, Cohen's d = 1.87\n    p: 0.002\n    n: 7 males (Figure 2e legend prints p = 0.0023)\n  - about: MPOA, males\n    test: two-tailed Mann-Whitney test\n    statistic: U = 3, Cohen's d = 1.8\n    p: 0.004\n    n: 7 males (Figure 2e legend prints p = 0.0041)\n  - about: MPN, females\n    test: two-tailed Mann-Whitney test\n    statistic: U = 16, Cohen's d = 0.34\n    p: 0.3176\n    n: 7 females\n  - about: MPOA, females\n    test: two-tailed Mann-Whitney test\n    statistic: U = 10, Cohen's d = 0.76\n    p: 0.0728\n    n: 7 females\n  criterion: Two-tailed Mann-Whitney test of left against right within each sex. Reproduced when both\n    nuclei show the right higher at p < 0.05 in males and neither does in females.\n- id: fig2f-lpo-odi-male\n  statement: In males the ODI of the LPO is higher on the left than on the right, with no change in\n    NDI; in females the LPO shows no left-right difference in ODI.\n  source: Results, Sex differences in MRI diffusion metrics of hypothalamic nuclei, paragraph 1;\n    Figure 2f\n  quote: In males, the lower FA of the left LPO is consistent with greater neurite orientation\n    dispersion (higher ODI) on the left than on the right within the structure (0.6433 ± 0.03 for\n    the left side and 0.489 ± 0.022 for the right\n  statistics:\n  - about: males\n    test: two-tailed Mann-Whitney test\n    statistic: U = 3, Cohen's d = 0.615\n    p: 0.0152\n    n: 6 males\n  - about: females\n    test: two-tailed Mann-Whitney test\n    statistic: U = 15, Cohen's d = 0.48\n    p: 0.2593\n    n: 7 females\n  expected:\n  - quantity: LPO ODI, males, left\n    value: 0.6433\n    tolerance: 0.03\n  - quantity: LPO ODI, males, right\n    value: 0.489\n    tolerance: 0.022\n  criterion: Tolerances are the reported SEM. Reproduced when males show the left higher at p < 0.05\n    and females show no difference at p < 0.05.\n- id: noddi-no-sex-difference\n  statement: NDI and ODI show no significant sex differences in any hypothalamic nucleus; the only\n    NODDI effect is the LPO lateralization in males.\n  source: Discussion, paragraph 4; Results, Sex differences in MRI diffusion metrics of hypothalamic\n    nuclei, paragraph 1\n  quote: With respectto neurite density and orientation dispersion indices, no significant sex\n    differences were found except for the LPO lateralization in males\n  criterion: A claim of absence, judged on the paper's test. Two-tailed Mann-Whitney test per\n    nucleus, females against males, for NDI and ODI, uncorrected at p < 0.05 (Table S1). Reproduced\n    when none is significant.\n- id: sc-no-sex-difference\n  statement: Structural connectivity of the hypothalamus shows no sex differences.\n  source: Results, Insights into the structural connectivity of the mouse hypothalamus, paragraph 2\n  quote: No significant sex differences were observed in hypothalamic structural connectivity, based on\n    either Python-based analysis (SciPy’s two-tailed Mann–Whitney U test, false discovery rate\n    (FDR)corrected84, p > 0.05 for all tests) or Network Based Statistics (NBS)\n  statistics:\n  - test: two-tailed Mann-Whitney U test\n    p: 0.05\n    p_relation: \">\"\n    corrected: FDR\n  criterion: A claim of absence, judged on the paper's test. Two-tailed Mann-Whitney test per\n    connection of the thresholded streamline-count matrices (Methods, Diffusion MRI processing),\n    FDR-corrected (ref. 84 is Benjamini-Yekutieli). Reproduced when no connection has corrected p <\n    0.05.\n- id: fig3bc-sli-right\n  statement: Seven of 20 hypothalamic nuclei (MPOA, MPN, SCN, SO, DMH, VMH and MBs) have structural\n    lateralization indices different from zero, all with more connectivity in the right hemisphere.\n  source: Results, Insights into the structural connectivity of the mouse hypothalamus, paragraph 2;\n    Figure 3b and 3c\n  quote: In terms of lateralization, among the 20 hypothalamic nuclei considered, seven displayed\n    structural lateralization indices (sLi) significantly ... different from zero (p < 0.05). These\n    hypothalamic regions showed greater structural connectivity in the right hemisphere than in the\n    left\n  statistics:\n  - test: two-tailed Mann-Whitney U test against zero\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FDR (Methods); the Figure 3c legend gives no correction\n    n: 13 mice\n  expected:\n  - quantity: nuclei with sLi different from zero\n    value: 7\n    tolerance: 1\n  criterion: sLi = (right minus left streamline totals of the nucleus with its own hemisphere) over\n    their sum, per mouse (Methods, Exploring structural connectivity lateralization). The test against\n    zero is named as a Mann-Whitney U test; the readings are (a) a one-sample Wilcoxon signed-rank\n    test and (b) a Mann-Whitney test against zeros, each (i) FDR-corrected and (ii) uncorrected.\n    Reproduced when, under one reading, 6 to 8 nuclei are significant, all positive, and they include\n    at least six of the seven named. Tolerance of one nucleus, 10% of 7 rounded up.\n- id: fig3de-lha-connections\n  statement: Tractography reproduces the major known LHA connections (BNST, amygdala, PVH, PVT, VTA,\n    MRF, NTS, LS, LPO, AHA, VMH, SuM, weaker PMd) but does not detect projections to the prefrontal\n    cortex, parabrachial nucleus or DMH.\n  source: Results, Insights into the structural connectivity of the mouse hypothalamus, paragraphs 3\n    and 4; Figure 3d and 3e\n  quote: Our dataset reproduced major LHA connections documented in the literature ... However, we did\n    not detect projections to the prefrontal cortex, parabrachial nucleus, or the DMH\n  criterion: In the thresholded group tractography (Methods, Diffusion MRI processing), reproduced\n    when the LHA has streamlines to each of the named regions and none to the cingulate areas used\n    for prefrontal cortex, the PB or the DMH; partially reproduced when all but one or two hold.\n- id: arh-vmh-me-structural\n  statement: Tractography shows strong structural connectivity between the ARH and the VMH, and\n    connectivity of the ME with the ARH, VMH, PeVN and SCN.\n  source: Results, Insights into the structural connectivity of the mouse hypothalamus, paragraphs 4\n    to 6; Figure 6; Supplementary Figure 2\n  quote: our dataset highlighted strong structural connectivity between the ARH and the VMH (Fig.\n    6-left panels)\n  criterion: In the thresholded group tractography, reproduced when the ARH-VMH connection is among\n    the ARH's two strongest hypothalamic connections by streamline count (a reading fixed here; the\n    paper does not define \"strong\") and the ME connects to the ARH, VMH, PeVN and SCN.\n- id: fig9c-gaba-male\n  statement: Hypothalamic GABA concentration is higher in males than in diestrous females (8.4 against\n    6.9 mmol/L).\n  source: Results, Apparent sex differences in hypothalamic metabolism revealed by 1H-MR spectroscopy,\n    paragraph 2; Figure 9c; Table S3\n  quote: γ-amino-butyric acid (GABA) (8.4 ± 0.4 mmol/L in males vs 6.9 ± 0.3 mmol/L in females,\n    Bonferroni’s multiple comparisons test, t = 3.846, p = 0.024, n = 7, 8)\n  statistics:\n  - test: two-way ANOVA, Bonferroni multiple comparisons test (two-sided)\n    statistic: t = 3.846\n    p: 0.024\n    corrected: Bonferroni\n    n: 7 males, 8 females (Figure 9c legend prints p = 0.028)\n  expected:\n  - quantity: GABA, males\n    value: 8.4\n    tolerance: 0.4\n    unit: mmol/L\n  - quantity: GABA, females\n    value: 6.9\n    tolerance: 0.3\n    unit: mmol/L\n  criterion: Tolerances are the reported SEM. LCModel concentrations referenced to tCr = 8 mmol/L\n    (Methods, MRS processing); two-way ANOVA (sex by metabolite) with Bonferroni-corrected two-sided\n    comparisons per metabolite (Figure 9c legend). Reproduced when males are higher at corrected p <\n    0.05 and the means are within tolerance.\n- id: fig9c-naa-male\n  statement: NAA plus NAAG is higher in males than in diestrous females (11.3 against 9.9).\n  source: Results, Apparent sex differences in hypothalamic metabolism revealed by 1H-MR spectroscopy,\n    paragraph 2; Figure 9c; Table S3\n  quote: (11.3 ± 0.5 μmol/g for males vs. 9.9 ± 0.2 mmol/L in females, Bonferroni’s multiple\n    comparisons test, t = 4.048, p = 0.011, n = 7, 8)\n  statistics:\n  - test: two-way ANOVA, Bonferroni multiple comparisons test (two-sided)\n    statistic: t = 4.048\n    p: 0.011\n    corrected: Bonferroni\n    n: 7 males, 8 females (Figure 9c legend prints p = 0.032, Table S3 p = 0.0011)\n  expected:\n  - quantity: NAA+NAAG, males\n    value: 11.3\n    tolerance: 0.5\n    unit: mmol/L\n  - quantity: NAA+NAAG, females\n    value: 9.9\n    tolerance: 0.2\n    unit: mmol/L\n  criterion: As fig9c-gaba-male. The text prints the male unit as umol/g; Table S3 and the tCr\n    reference give mmol/L. Reproduced when males are higher at corrected p < 0.05 and the means are\n    within tolerance.\n- id: fig9c-ins-gly-male\n  statement: Myoinositol plus glycine is higher in males than in diestrous females (13.0 against\n    11.4).\n  source: Results, Apparent sex differences in hypothalamic metabolism revealed by 1H-MR spectroscopy,\n    paragraph 2; Figure 9c; Table S3\n  quote: (13.0 ± 0.7 μmol/g for males vs 11.4 ± 0.4 mmol/L for females, Bonferroni’s multiple\n    comparisons test, t = 5.045, p = < 0.0001, n = 7, 8)\n  statistics:\n  - test: two-way ANOVA, Bonferroni multiple comparisons test (two-sided)\n    statistic: t = 5.045\n    p: 0.0001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    n: 7 males, 8 females\n  expected:\n  - quantity: Ins+Gly, males\n    value: 13.0\n    tolerance: 0.7\n    unit: mmol/L\n  - quantity: Ins+Gly, females\n    value: 11.4\n    tolerance: 0.4\n    unit: mmol/L\n  criterion: As fig9c-gaba-male. Reproduced when males are higher at corrected p < 0.05 and the means\n    are within tolerance.\n- id: mrs-no-other-differences\n  statement: No other metabolite, nor glucose, lipids or macromolecules, differs between the sexes.\n  source: Results, Apparent sex differences in hypothalamic metabolism revealed by 1H-MR spectroscopy,\n    paragraph 2; Table S3\n  quote: No differences were observed in other metabolites examined, including glucose, lipids, and\n    other macromolecules\n  criterion: A claim of absence, judged on the paper's test, the two-way ANOVA with Bonferroni\n    comparisons of Table S3. Reproduced when no other metabolite has corrected p < 0.05.\n- id: mrs-serine-detected\n  statement: At 17.2 T serine is resolved in the hypothalamic spectrum of every animal.\n  source: Results, Apparent sex differences in hypothalamic metabolism revealed by 1H-MR spectroscopy,\n    paragraph 1; Figure 9b\n  quote: serine, a metabolite that was not reliably detected by ... 1H-MRS previously, was clearly\n    resolved in every animal’s MRS spectrum\n  expected:\n  - quantity: serine, females\n    value: 1.858\n    tolerance: 0.099\n    unit: mmol/L\n  - quantity: serine, males\n    value: 1.674\n    tolerance: 0.167\n    unit: mmol/L\n  criterion: Values and SEM from Table S3. \"Resolved\" is not defined; the reading fixed here is the\n    LCModel Cramer-Rao lower bound for serine below 20%, the bound the Reporting Summary uses to drop\n    values. Reproduced when this holds in every animal and the means are within tolerance.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/LCModel Cramer-Rao lower bound for serine below 20%, the bound the Reporting Summary uses to drop/LCModel standard deviation (%SD) of serine below 20%, the bound the Reporting Summary uses to drop/' claims/sicardi-2026.yaml && python tools/claims_check.py claims/sicardi-2026.yaml paper/10.64898-2026.01.08.698542.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Colon-space in plain scalars; let me find all of them.

**Agent calls Bash**

```bash
grep -nE '^\s+[^#].*[^:]: ' claims/sicardi-2026.yaml | grep -vE '^\s*[0-9]+:\s+(- )?[a-z_]+: ' ; grep -nE '^[0-9]*:?\s+(- )?(statement|source|quote|criterion|inferred|test|statistic|n|about|quantity|corrected|where): .*: ' claims/sicardi-2026.yaml
```

```
116:    excluded nuclei). The VMH and ARH counts are reported: the Results call the VMH partly altered,
326:    ± 0.002 for females, respectively; two-tailed Mann–Whitney test: U = 0, p = 0.0012)
```

**Agent calls Bash**

```bash
sed -i '116s/counts are reported: the Results/counts are reported. The Results/' claims/sicardi-2026.yaml
sed -i '326s/    ± 0.002 for females, respectively; two-tailed Mann–Whitney test: U = 0, p = 0.0012)/    ± 0.002 for females/' claims/sicardi-2026.yaml
grep -n ': ' claims/sicardi-2026.yaml | grep -vE '^[0-9]+:\s*(#|- )?\s*[a-z_]+: ' ; python tools/claims_check.py claims/sicardi-2026.yaml paper/10.64898-2026.01.08.698542.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import re
for i,l in enumerate(open('claims/sicardi-2026.yaml'),1):
    if l.lstrip().startswith('#'): continue
    body=re.sub(r'^\s*(- )?[a-z_]+:( |$)','',l.rstrip('\n'))
    if re.search(r':( |$)',body): print(i,l.rstrip())
EOF
```

```
194     suprathreshold voxels of the component, with the groups taken from Table 1 and refs 98 and 99:
```

**Agent calls Bash**

```bash
sed -i '194s/refs 98 and 99:$/refs 98 and 99,/' claims/sicardi-2026.yaml && python tools/claims_check.py claims/sicardi-2026.yaml paper/10.64898-2026.01.08.698542.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/  quote: No sex differences were observed in the resting-state networks identified by group ICA97/  quote: No sex differences were observed in the restingstate networks identified by group ICA97/' claims/sicardi-2026.yaml && python tools/claims_check.py claims/sicardi-2026.yaml paper/10.64898-2026.01.08.698542.txt; grep -n "—\|rather" claims/sicardi-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/sicardi-2026.yaml'))['claims']
print(len(d),sum('criterion' in c for c in d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('expected' in c for c in d),[c['id'] for c in d if c.get('data') in ('with_inputs','elsewhere')])"; git status --short
```

```
34 34 16 28 14 ['fmri-dataset-link', 'atlas-24-nuclei', 'fig8b-excluded-nuclei', 'fc-no-sex-difference', 'ica-no-sex-difference', 'fig8a-novel-hypothalamic-components', 'figs3-known-networks', 'fig8cd-significant-connections', 'fc-arh-vmh', 'fc-subiculum-mpoa', 'fc-lha-dmh', 'fli-no-lateralization']
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/sicardi-2026.yaml
?? scripts
```

**Agent**

I wrote `claims/sicardi-2026.yaml`, and the quote checker passes it: 34 claims, 34 quotes, 28 statistical values, 0 problems. Nothing was committed.

**Text read.** `paper/10.64898-2026.01.08.698542.txt`. Its header says "preprint", but the main text is the Nature Communications Article in Press (doi 10.1038/s41467-026-79208-y), with full Methods and figure legends. It has three supplements:
- **supp1:** the legends of Supplementary Figs 1 to 3 and Tables S1 to S5.
- **supp2:** the Reporting Summary.
- **supp3:** the Peer Review File with the authors' rebuttals.

The paper links no analysis code; it only names the software it used (Ginkgo, RABIES, FSL, NBS, LCModel, Prism).

**Claims.**
- **Counts:** 34 claims, one of them a dataset link. All 34 have quotes and criteria, 16 have statistics (28 entries) and 14 have expected values.
- **Testable on EBRAINS:YWYK-MGF:** 12 claims, all on the rs-fMRI. Eleven use the paper's HypoAtlas labels, which are deposited on EBRAINS (doi:10.25493/2SN7-JH7 and BCZD-T18), so they are marked `with_inputs`. The atlas claim itself is marked `elsewhere`. The claims cover:
  - which nuclei were excluded in functional space
  - no sex difference in connectivity (Mann-Whitney with FDR, and NBS)
  - no sex difference in ICA dual regression
  - the new hypothalamic ICA components and the four networks known from earlier studies
  - the significant pooled connections (Fig 8c and 8d)
  - three specific connections: ARH-VMH, subiculum-MPOA, LHA-DMH
  - no functional lateralization (fLi)
- **Not testable on this dataset:** the volume, diffusion, tractography, structure-function coupling (wDSC) and MRS claims. The paper says those data are available only on request.

**Details the paper leaves open, with the readings named:**
- **Edge volumes removed:** the first and last 20 volumes (Methods) or 20 seconds (Reporting Summary). Whether frames were dropped at the 0.05 mm framewise displacement threshold is not stated. The CSF mask is not named.
- **The pooled "Mann-Whitney U against nothing" test, and the sLi test against zero:** read as (a) a Wilcoxon signed-rank test against 0 or (b) a Mann-Whitney test against zeros. Left and right nuclei kept apart or combined. For sLi, with or without FDR.
- **FDR family for the sex test:** all comparisons together, or each network apart. The NBS threshold and permutation count are not given; the NBS defaults are run as a variant only.
- **Dual regression:** permutation count and inference not given; read as TFCE or voxelwise corrected p < 0.05.
- **ICA:** spatial-map threshold read as z > 2 or Melodic's 0.5. How a component "involves" a region, and how a network is named, are fixed in the file and marked as not coming from the paper.
- **fLi:** the denominator ("the overall mean") is read as the mean of the two hemisphere means or the combined nucleus's mean. Which regions count as the hemisphere is fixed in the file.
- **wDSC formula:** read as the sum of the smaller weights or as 2 × sum of products over sum of squares. Negative z values set to 0 or taken as absolute.
- **Excluded nuclei:** the masking used to count voxels; "strong" ARH-VMH connectivity; "resolved" serine.

**Inconsistencies recorded in the file:**
- **fMRI sample:** the text says n = 13, Table S5 lists 12 mice (6 female, 6 male), and the archive says 13 (6 male, 7 female).
- **AHA volume:** the Results print the male and female values swapped; I used Table S1's values, which agree with the text's "greater in males".
- **p-values:** text and legends differ for SO (0.0041 against 0.041), GABA, NAA+NAAG, and the MPN and MPOA lateralization.
- **Group sizes:** they vary between text and legends (6 or 7 per sex).
- **Partially altered nucleus:** the Results name the VMH, but the Fig 8b legend marks the ARH.
- **Number excluded:** the Results list six nuclei, the Discussion says five.

**Missing:**
- **Figures:** I could not view them (no PDF renderer here), so values shown only in figure panels, such as the Fig 8c/d edges and the per-nucleus wDSC values, are not recorded.
- **Source data:** the Source Data file the legends cite was not supplied.

## End of run

31 turns, 5 minutes, $2.42 at API prices, result: success.
