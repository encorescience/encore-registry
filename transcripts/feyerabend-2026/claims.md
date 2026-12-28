# feyerabend-2026 · claims · run 48195908715

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; git log --oneline | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/; git log --oneline | head -3; git show --stat HEAD | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; ls papers/datasets/ | grep -i feyer; cat papers/datasets/feyerabend-2026.yaml 2>/dev/null; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-73734-5.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-73734-5.txt",
 "offset": 364,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 613,2173p paper/10.1038-s41467-026-73734-5.txt | grep -v '^\s*$' | tr '\n' ' ' | fold -w 4000 | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/mfeyerab/MATFX && cd MATFX && git log -1 --format='%H %cd' && ls -R | head -80; curl -s https://api.dandiarchive.org/api/dandisets/001776/ | python -c "import json,sys;d=json.load(sys.stdin);print(d['draft_version']['name'])"; curl -s https://api.dandiarchive.org/api/dandisets/001776/versions/draft/info/ | python -c "import json,sys;d=json.load(sys.stdin)['metadata'];print(d.get('description'));print(d.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/MATFX && cat README.md | head -60; cat utilities/FeatureTable.csv | head -60; grep -rn -i "burst\|sagRat\|hero\|AdaRat\|medInsta\|fIslope\|DFR" --include=*.m . | head -60
```

```
# MATFX

## Overview
This MATLAB code is meant for feature extraction and quality control of intracellular characterizations of cellular biophysical properties in current clamp, saved in the NWB format. It was developed in the Martinez Lab.

This code is intended for laboratories that also convert their intracellular recordings into NWB files following certain standards and conventions in the documentation and organization of metadata. You can find MATLAB code used for conversion of recordings following those standards, from various different software and hardware, [here](https://github.com/neuronex-wm/irg2_conversion). This code has been used successfully to analyze data originally recorded in formats such as abf (Molecular Devices, MultiClamp 700), dat (HEKA, Patchmaster) and cfs (Cambridge Electronic Design). See more on the required NWB conversion standards [here](#nwb-conversion-standards).

So far the code is meant for extracting features from standard electrophysiological characterization protocols: a long square pulse (hyperpolarizing and depolarizing; subthreshold and suprathreshold) and a short square pulse meant to elicit a single spike (depolarizing suprathreshold).

## Additional Requirements

- This code has been developed in MATLAB 2020b and requires the following additional toolboxes: Curve Fitting and Statistics. Compatibility with other versions has not been tested.

- **MATNWB repository:** Code has been written using Release v2.4, which you can find [here](https://github.com/NeurodataWithoutBorders/matnwb), and should be compatible with v2.4.0. For analysis of NWB 1.0 files, a transcription using the script `\utilities\oldAIBSfiles2NWB` is necessary. That script was written specifically to transcribe the first release of the Allen Institute for Brain Science cell types database into a format that can be processed with `runPipeline`.

## Independent functions

**1) runPipeline:** This is the main script. It determines which cells or sweeps do not 
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/MATFX/low level function/analysis" && sed -n 1,300p LPsummary.m; sed -n 1,80p getAPTrainParams.m
```

```
function [icSum, PS] = LPsummary(nwb, icSum, ClNr, PS, QC, SubStats, SpPattrn, APTab)

IcephysTab = nwb.general_intracellular_ephys_intracellular_recordings;     % Assign new variable for readability
SwpRespTbl = IcephysTab.responses.response.data.load.timeseries;           % Assign new variable for readability
SwpAmps = IcephysTab.stimuli.vectordata.values{1}.data.load;               % Assign new variable for readability
Proto = strtrim(string(IcephysTab.vectordata.Map('protocol_type').data.load));
LPIdx = contains(cellstr(Proto),PS.LPtags);  
IdxPassSwps = QC.pass.QC_total_pass;                                       % creates indices from passing QC (sweeps x 1)and LP type indices                              
SwpPaths = {SwpRespTbl.path};                                              % Gets all sweep paths of sweep response table and assigns it to a new variable  
SwpIDs = cellfun(@(a) str2double(a), cellfun(@(v)v(1),...                  % Extract the numbers from the sweep names as doubles  
                                       regexp(SwpPaths,'\d*','Match')));   % inner cellfun necessary if sweep name contains mutliple numbers for example an extra AD01 
IdPassSwps = SwpIDs(IdxPassSwps);                                          % Variable contains numbers of sweeps which passed QC  
IdPassSwpsC = cellstr(string(IdPassSwps));
  
if ~isempty(IdPassSwps) & ~isempty(SubStats.SwpName)
  %% subthreshold parameters  
  [icSum.RinHD(ClNr), icSum.RinSS(ClNr)] = getRin(SubStats,PS, IdPassSwps);% Assign resistance of cell in summary table
  SubAmps = SubStats.SwpAmp;

  %Vrest
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/MATFX" && sed -n 80,100p "low level function/analysis/subThresFeatures.m"; cat "low level function/analysis/features/getRin.m" | head -60; grep -n "PS\.\w* *=" Example_loadParams.m | head -60
```

```
end

if all(PoSSQ) && min(PoSSQ) < 0.75*PS.RMSElt
    SubStats.SteadyState(PS.subCount,1) = ...
        PoSS(find(PoSSQ==min(PoSSQ),1,'last'));
else
    SubStats.SteadyState(PS.subCount,1) = NaN;
end    

SubStats.sag(PS.subCount,1) = abs(...
    SubStats.SteadyState(PS.subCount,1)-SubStats.VmHD(PS.subCount,1));
SubStats.sagRat(PS.subCount,1) = (SubStats.VmHD(PS.subCount,1)- ...
 SubStats.baseVm(PS.subCount,1))/ ...
(SubStats.SteadyState(PS.subCount,1)-SubStats.baseVm(PS.subCount,1));

%% rebound slope
[val,loc] = max(CCSers.data.load(PS.SwDat.StimOff:...
  PS.SwDat.StimOff+round(PS.reboundWindow*CCSers.starting_time_rate/1000)));
x = (loc:loc+round(PS.reboundWindow*CCSers.starting_time_rate/1000))-loc;
[f,~] = polyfit(x,data(PS.SwDat.StimOff+loc:...
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "def \|KEYS\|allowed\|fields" tools/claims_check.py | head -40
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

[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
```

```
required": [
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
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/MATFX && git branch -a && git log --oneline | wc -l; grep -n "Rin\|RinHD\|RinSS" "low level function/script_blocks/initICSummary.m" | head
```

```
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/Michael
  remotes/origin/Noise-stimulation
  remotes/origin/dev
  remotes/origin/main
143
6:    'Vrest' 'RinHD' 'RinSS' 'tau' 'Rheo' 'sagVrest' ...
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/MATFX && git log -1 --format='%H %cd' origin/dev && git show origin/dev:"low level function/analysis/getAPTrainParams.m" | grep -n "burst =" ; git diff --stat main origin/dev | tail -2
```

```
c7f4f0ed7333412b730cb4e1efe79bea0651a372 Mon Sep 16 09:28:43 2024 -0400
37:        burst = 1-(sum(ISI(1))/2)/mean(ISI(2:end));
39:        burst = NaN;
47:	burst = NaN;
 {utilities => utilites}/oldAIBSfiles2NWB.m         |   0
 23 files changed, 615 insertions(+), 374 deletions(-)
Shell cwd was reset to
```

**Agent**

The paper's full text and supplement are both present, and I've read the MATFX code. Next I'm writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/feyerabend-2026.yaml",
 "content": "# Claims for Feyerabend, Pommer et al. (2026), \"Intrinsic neuronal diversity as a substrate for\n# cortical area specialization in primate vision\", Nature Communications,\n# doi:10.1038/s41467-026-73734-5, tested on DANDI:001776.\n#\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md. No data of the dataset were seen;\n# only its title and description on DANDI were read.\n#\n# Text read: the version of record, open access through Europe PMC (PMC13402634, JATS flattened):\n# main text, figure legends, Table 1 and Methods. The Supplementary Information PDF\n# (41467_2026_73734_MOESM1_ESM.pdf, Supplementary Figures 1 to 6 and Supplementary Tables 1 to 5)\n# was read from its extracted text. The Source Data file, the Reporting Summary and the peer\n# review file were not under paper/ and were not read.\n#\n# Code read: MATFX (github.com/mfeyerab/MATFX), branch main, commit b825115519819d559fd941ffe24e8b7a54cff964\n# (branch dev, c7f4f0e, has the same feature formulas used here). It holds the quality control and\n# the extraction of the electrophysiological features from NWB files (runPipeline.m; LPsummary.m,\n# getAPTrainParams.m, subThresFeatures.m, getRin.m; parameters in Example_loadParams.m; feature\n# definitions in utilities/FeatureTable.csv). It does not hold the PPCA, UMAP, random forest\n# classification, the statistics, or the morphology analysis; the paper calls these \"custom\n# MATLAB scripts\" and links no code for them.\n#\n# Data the paper used: 535 neurons recorded by whole-cell patch clamp in acute slices from 51\n# common marmosets (33 male, 18 female; 26 at Western University, 25 at the University of\n# Goettingen; median age 5.08 years); 483 passed quality control, 269 in LPFC (BA 8/46) and 214\n# in V1, mostly in layers I to III. Hyper- and depolarizing 1 s square current pulses (\"long\n# pulse\") in current clamp, with synaptic blockers. Amplifiers differed across experimenters\n# (Multiclamp 700B, npi SEC-10LX or SEC-05X, HEKA EPC 10). Biocytin fills give dendritic type\n# (spiny or aspiny), layer and, for a subset, Neurolucida reconstructions (31 EXC: 20 LPFC, 11\n# V1; 14 FSI: 10 LPFC, 4 V1). The DANDI description says the files hold the current clamp\n# series and stimuli, histology (layer and so on) under processing/misc/histology, and\n# reconstructions under processing/morphology/SWC for some cells; it lists 483 files and 51\n# subjects.\n#\n# Outside data: the e-type labels (EXC, FSI, NFSI) come from a random forest classifier trained\n# on mouse cells of the Allen Institute (AIBS) Cell Types Database (celltypes.brain-map.org), in a\n# UMAP space built with AIBS mouse (1909) and human (401) cells and the marmoset cells. The\n# per-cell labels and processed features are said to be in the paper's Source Data file (Data\n# availability). The cross-area claims need those labels (claim etype-labels); the classifier\n# claims need the AIBS data.\n#\n# Method details fixed from the paper and its code, for all claims below unless a claim says\n# otherwise:\n# - Features (Supplementary Table 2, MATFX LPsummary.m). Rheobase is the current step of the\n#   rheobase sweep; AP half-width is the width at half amplitude (threshold to peak) of the first\n#   AP of the rheobase sweep; latency is stimulus onset to threshold of the first AP of the\n#   rheobase sweep; sag ratio is the highest deflection over the steady-state deflection at the\n#   sag sweep (subThresFeatures.m); median instantaneous rate, DFRP90 and DFRIQR come from the ISIs\n#   pooled across sweeps; fI-slope is a robust linear fit of the f-I curve up to the maximal rate;\n#   tau and RMP as in Supplementary Table 2. QC criteria are in Methods, Analysis of\n#   electrophysiological features, and Example_loadParams.m.\n# - Area comparisons (Methods, Statistical analysis; Table 1 legend): two-sided Wilcoxon rank-sum\n#   test, rank-biserial effect size, Benjamini-Hochberg correction. The family corrected together\n#   is the three cell types of one feature: this reproduces every corrected p-value of\n#   Supplementary Table 1 from its raw p-values (e.g. tau 0.132, 0.225, 0.710 give 0.338, 0.338,\n#   0.710).\n# - Cells for area comparisons: layers I to III only, 450 cells (Results, Features of e-types,\n#   paragraph 1), each with its majority e-type label (Figure 3E legend).\n#\n# Details the paper and code leave open, named in the claims that use them:\n# - Input resistance. Table 1 says \"R in\"; the Figure 2 legend calls Rin the input resistance at\n#   steady state (RinSS); the rheobase model uses RinHD (highest deflection). Readings: RinSS,\n#   RinHD (both from getRin.m).\n# - Burst index. Methods and Supplementary Table 2: 1 minus the first ISI over the mean of the\n#   remaining ISIs of the hero sweep. MATFX getAPTrainParams.m halves the first ISI\n#   (1 - (ISI1/2)/mean(ISI2..n)). The Methods come first; the code's is a variant.\n# - Hero sweep. Supplementary Table 2: the sweep closest to 65% of the sweep with maximal rate.\n#   MATFX LPsummary.m: among passing suprathreshold sweeps up to the one with maximal rate, the\n#   sweep whose rate is closest to 0.65 times the range of rates (or, when the rheobase rate is\n#   below 10, closest to half the maximum after subtracting the minimum), with fallbacks. The code\n#   is followed as the implementation of the Supplementary Table 2 wording.\n# - \"adap. index\" (Table 1) or \"adaptation ratio\" (Results). Readings: (a) AdaRatB1BLast, the\n#   spike count of the last non-empty of 13 bins over that of the first bin, summed over sweeps\n#   up to the one of maximal rate (Supplementary Table 2 \"adaptation ratio (last bin)\",\n#   LPsummary.m); (b) AdaIdx, the adaptation index of the hero sweep without the first ISI\n#   (getAPTrainParams.m), which matches \"captures changes beyond the first interspike interval\".\n#\n# Not made into claims: Supplementary Table 5 (two-way ANOVAs of sag ratio and Rin with a factor\n# \"Species\" and cell type) is cited nowhere in the text, and what its \"Species\" factor holds is\n# not said. Table 1 prints the LPFC FSI latency as 14.3 [11.8; 19.8], the same as V1;\n# Supplementary Table 1 gives 34.16 [22.44; 42.46]; the latter is used.\nschema_version: 2\npaper: doi:10.1038/s41467-026-73734-5\nclaims:\n- id: etype-labels\n  kind: link\n  statement: Every cell of the dataset can be given the e-type (EXC, FSI or NFSI) and area the\n    paper assigned it, and the counts per e-type and area of layer I to III cells match those of\n    Supplementary Table 1.\n  source: Data availability; Supplementary Table 1 (n columns); Methods, UMAP and cross-species\n    classification\n  data: with_labels\n  criterion: Labels come from the paper's Source Data file, matched to the dataset's cells by\n    cell identifier. If the Source Data hold no identifier that matches, the labels are made by\n    re-running the classification as the Methods describe (29 features of Supplementary Table 2\n    marked as UMAP input, cells with more than 25% missing features excluded, probabilistic PCA to\n    16 components, a 3-component UMAP with 199 neighbours and minimum distance 0.25 built with the\n    AIBS mouse and human cells, a random forest with uniform priors trained on 1191 mouse cells\n    with SST, VIP and NGF at 2 to 1 ratio 2:2:1, 500 repetitions, majority label); the forest's\n    size and other settings are not given and are an assumption. Layer comes from the dataset's\n    histology. The link holds when the counts of layer I to III cells for the Rin row of\n    Supplementary Table 1 (EXC 94 LPFC and 99 V1, NFSI 128 and 91, FSI 22 and 16; 450 in all)\n    are each matched within 10%, and is partial when the total is within 10% but a group is not.\n- id: cohort-qc\n  statement: Of 535 neurons recorded in 51 marmosets, 483 passed quality control, 269 in LPFC\n    and 214 in V1.\n  source: Results, paragraph 1\n  quote: We recorded from 535 neurons in 51 marmosets. A total of 483 neurons passed\n    quality-control (90.3%), 269 in the LPFC (56%) and 214 in V1 (44%).\n  expected:\n  - quantity: neurons passing quality control\n    value: 483\n    tolerance: 48.3\n  - quantity: LPFC neurons passing quality control\n    value: 269\n    tolerance: 26.9\n  - quantity: V1 neurons passing quality control\n    value: 214\n    tolerance: 21.4\n  - quantity: animals\n    value: 51\n    tolerance: 5.1\n  criterion: Counted from the cells and subjects of the dataset and their recorded area. The\n    dataset may hold only cells that passed QC; the paper's QC (Methods, Analysis of\n    electrophysiological features; MATFX runPipeline.m) can be rerun as a variant.\n- id: cohort-subjects\n  statement: The 51 marmosets were 33 male and 18 female, with a median age of 5.08 years\n    (minimum 1.52, maximum 18.06).\n  source: Methods, Statement on animal research\n  quote: Data were collected from 51 (male: 33, female: 18) common marmosets (26 at Western\n    University + 25 at University of Göttingen) with a median age of 5.08 years (IQR 4.81, min\n    1.52, max 18.06)\n  expected:\n  - quantity: male animals\n    value: 33\n    tolerance: 3.3\n  - quantity: female animals\n    value: 18\n    tolerance: 1.8\n  - quantity: median age\n    value: 5.08\n    tolerance: 0.508\n    unit: years\n  criterion: From the dataset's subject metadata, one value per animal. Reproduced when the\n    counts and the median age are within tolerance.\n- id: fig2b-aspiny-two-clusters\n  statement: In the UMAP of electrophysiological features shared with AIBS mouse cells, spiny\n    marmoset cells lie with mouse EXC cells, and aspiny marmoset cells split into two clusters,\n    one near mouse FSI and one near mouse NFSI cells.\n  source: Results, paragraph 3; Figure 2A, B\n  quote: Clusters of aspiny and spiny marmoset cells showed a strong correspondence with the cell\n    type gradient observed in the mouse (Fig. 2B ). Aspiny cells segregated into two clusters,\n    each in proximity to a different mouse interneuron class (FSI and NFSI).\n  data: with_inputs\n  criterion: The 2-component UMAP of Methods (29 features, probabilistic PCA to 16 components,\n    199 neighbours, minimum distance 0.2) on the AIBS mouse and human cells and the marmoset\n    cells. Dendritic type from the dataset's histology; mouse classes from the Cre lines and\n    e-types of Supplementary Figure 1. Judged by nearest-class assignment, since the paper gives\n    no measure; this is an assumption. Reproduced when most spiny marmoset cells have mouse EXC\n    as the majority class of their 15 nearest mouse neighbours, and the aspiny marmoset cells\n    fall into two groups whose majority mouse classes are FSI and NFSI, each holding at least a\n    fifth of the aspiny cells. The neighbour count and the fifth are standard choices that the\n    paper does not fix.\n- id: fig3b-marmoset-umap-better\n  statement: For marmoset test cells, the classifier on UMAP features was more accurate than the\n    classifier on raw e-features (median 88.6% against 84.3% over 500 train and test splits).\n  source: Results, Classification of marmoset cell types, paragraph 1; Figure 3B\n  quote: the latter had a significantly better test accuracy in marmosets (signed rank test, 500\n    train-test splits, 88.6% vs. 84.3%, p < 0.0001)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 500 train-test splits\n  expected:\n  - quantity: median marmoset test accuracy, UMAP features\n    value: 88.6\n    tolerance: 8.86\n    unit: percent\n  - quantity: median marmoset test accuracy, raw e-features\n    value: 84.3\n    tolerance: 8.43\n    unit: percent\n  data: with_inputs\n  depends_on:\n  - etype-labels\n  criterion: The classification of Methods (see etype-labels) with AIBS data, 500 repetitions;\n    marmoset test sets of 70 morphologically identified cells (Figure 3C) with composition as in\n    Figure 3A (EXC drawn from spiny cells, FSI and NFSI with congruent morphology). The forest's\n    settings and the test set's exact composition are not given and are assumptions. Reproduced\n    when both medians are within tolerance and a signed-rank test over the 500 splits gives p <\n    0.0001 with UMAP higher.\n- id: fig3b-mouse-features-better\n  statement: For mouse test cells, the classifier on raw e-features was more accurate than the\n    classifier on UMAP features (median 94.0% against 88.7%).\n  source: Figure 3B legend\n  quote: Median test performance for mouse was 88.7% vs. 94.0% and for marmoset 88.6% vs. 84.3%\n    (UMAP vs. features). Asterisks mark significant differences (Wilcoxon signed-rank test;\n    pmouse = 2.2e-82\n  statistics:\n  - test: Wilcoxon signed-rank test\n    p: 2.2e-82\n    n: 500 train-test splits, mouse test sets of 150 cells\n  expected:\n  - quantity: median mouse test accuracy, UMAP features\n    value: 88.7\n    tolerance: 8.87\n    unit: percent\n  - quantity: median mouse test accuracy, raw e-features\n    value: 94.0\n    tolerance: 9.4\n    unit: percent\n  data: with_inputs\n  criterion: As fig3b-marmoset-umap-better, on the mouse test sets of 150 cells. Reproduced when\n    both medians are within tolerance and the signed-rank test gives p < 0.05 with raw features\n    higher. The paper's test uses no marmoset data beyond the shared UMAP embedding.\n- id: sfig4c-human-accuracy\n  statement: For human test cells the classifier was less accurate than for marmoset cells, with\n    the same median accuracy (76.5%) for UMAP and raw e-features and no significant difference.\n  source: Results, Classification of marmoset cell types, paragraph 1; Supplementary Figure 4C\n  quote: Test performance in human data was lower than in marmosets, but the same regardless of\n    whether raw e-features or UMAP features were used (76.5% for both; signed-rank test, p = 0.1)\n  statistics:\n  - test: signed-rank test\n    p: 0.1\n    n: 500 train-test splits\n  expected:\n  - quantity: median human test accuracy, UMAP and raw features\n    value: 76.5\n    tolerance: 7.65\n    unit: percent\n  data: with_inputs\n  criterion: As fig3b-marmoset-umap-better, on human test sets drawn from morphologically\n    identified AIBS human cells (Supplementary Figure 4A). Reproduced when both medians are within\n    tolerance, both are below the marmoset UMAP median, and the signed-rank test gives p >= 0.05.\n- id: fig3d-ppv\n  statement: In marmoset test data the classifier's positive predictive value was high for FSI\n    (98.3%) and EXC (97.2%) and lower for NFSI (72.0%).\n  source: Results, Classification of marmoset cell types, paragraph 2; Figure 3D\n  quote: All marmoset test classifications showed high positive predictive values for FSI and EXC\n    (see Figs. 3D , 98.3% and 97.2%). As expected, the predictive value for NFSI cells was lower\n    (72.0%)\n  expected:\n  - quantity: PPV for FSI\n    value: 98.3\n    tolerance: 9.83\n    unit: percent\n  - quantity: PPV for EXC\n    value: 97.2\n    tolerance: 9.72\n    unit: percent\n  - quantity: PPV for NFSI\n    value: 72.0\n    tolerance: 7.2\n    unit: percent\n  data: with_inputs\n  depends_on:\n  - fig3b-marmoset-umap-better\n  criterion: From the confusion matrix summed over the 500 marmoset test sets of the UMAP\n    classifier (Figure 3D shows totals). Reproduced when the three PPVs are within tolerance.\n- id: fig3e-dendritic-type-by-prediction\n  statement: Cells predicted FSI were all aspiny and cells predicted EXC were 99.0% spiny; 20.3%\n    (15 of 74) of predicted NFSI cells were sparsely spiny.\n  source: Results, Classification of marmoset cell types, paragraph 2; Figure 3E\n  quote: predicted FSI and EXC cells were 100% aspiny and 99.0% spiny, respectively, consistent\n    with anatomical criteria. Furthermore, 20.3% (15 out of 74) of NFS were (sparsely) spiny\n  expected:\n  - quantity: aspiny fraction of predicted FSI\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: spiny fraction of predicted EXC\n    value: 99.0\n    tolerance: 9.9\n    unit: percent\n  - quantity: spiny fraction of predicted NFSI\n    value: 20.3\n    tolerance: 2.03\n    unit: percent\n  - quantity: spiny predicted NFSI cells\n    value: 15\n    tolerance: 1.5\n  - quantity: predicted NFSI cells with dendritic type\n    value: 74\n    tolerance: 7.4\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Majority e-type per cell (Figure 3E legend) crossed with the dendritic type in the\n    dataset's histology, over marmoset cells with a dendritic type. The paper does not say\n    whether deeper-layer cells are included; readings are all classified cells and layer I to III\n    cells. Reproduced when, under one reading, the values are within tolerance.\n- id: layer-selection-450\n  statement: Removing cells from layers deeper than III left 450 cells for the cross-area\n    analysis.\n  source: Results, Features of e-types in areas V1 and LPFC, paragraph 1\n  quote: Since EXC and some NFSI cells can vary significantly across layers, we removed cells\n    from deeper layers ( > III). This resulted in 450 cells for cross-area analysis.\n  expected:\n    quantity: cells in layers I to III used for cross-area analysis\n    value: 450\n    tolerance: 45\n  criterion: Count from the dataset's histology layer. The starting set is not said; readings are\n    the 483 cells that passed QC and the 464 marmoset cells kept for the UMAP (Methods, UMAP and\n    cross-species classification). Cells with no layer recorded are counted both ways.\n    Reproduced when, under one reading, the count is within tolerance.\n- id: table1-feature-counts\n  statement: Of 13 e-features, EXC cells differed between LPFC and V1 in 8, FSI in 8 (7 shared\n    with EXC plus latency) and NFSI in 5; summed absolute rank-biserial correlations over the\n    significant features were 3.08 for EXC, 3.51 for FSI and 1.11 for NFSI.\n  source: Results, Features of e-types in areas V1 and LPFC, paragraph 1; Table 1; Supplementary\n    Table 1\n  quote: EXC cells significantly differed in 8 different features (R in , sag ratio, Rheo, AP\n    half-width, burst index, Adaptation index, Median instantaneous firing rate, and fl-slope)\n    ... Finally, NFSI neurons significantly differed in 5 features ... The biserial summed\n    absolute rank correlations were 3.51 for FSI and 3.08 for EXC ... showed a summed effect size\n    of 1.11\n  statistics:\n  - test: two-sided Wilcoxon rank-sum per feature\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n    n: 450 layer I to III cells (EXC 94 LPFC and 99 V1, NFSI 128 and 91, FSI 22 and 16, for Rin)\n  expected:\n  - quantity: EXC features differing\n    value: 8\n    tolerance: 0.8\n  - quantity: FSI features differing\n    value: 8\n    tolerance: 0.8\n  - quantity: NFSI features differing\n    value: 5\n    tolerance: 0.5\n  - quantity: EXC summed absolute rank-biserial correlation\n    value: 3.08\n    tolerance: 0.308\n  - quantity: FSI summed absolute rank-biserial correlation\n    value: 3.51\n    tolerance: 0.351\n  - quantity: NFSI summed absolute rank-biserial correlation\n    value: 1.11\n    tolerance: 0.111\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: The 13 features of Table 1 (how they were chosen as \"most discriminative\" is not\n    said; the list of Table 1 is used). Per feature and cell type, a two-sided rank-sum test of\n    LPFC against V1, Benjamini-Hochberg across the three cell types of the feature, significant\n    at corrected p < 0.05 (the family is inferred from Supplementary Table 1, see the opening\n    comment). The summed effect size is the sum of absolute rank-biserial correlations over the\n    significant features only; this reproduces 3.08, 3.51 and 1.11 from Supplementary Table 1.\n    Rin and the adaptation measure are open (opening comment); every reading is run. Reproduced\n    when, under one reading, the counts of significant features match exactly and the sums are\n    within tolerance; partially reproduced when the counts are each within one.\n- id: table1-exc-rin-rheobase\n  statement: LPFC EXC cells had lower input resistance (205.3 against 463.5 MOhm) and higher\n    rheobase (85 against 25 pA) than V1 EXC cells.\n  source: Results, Features of e-types, paragraph 2; Table 1; Figure 4A\n  quote: Compared to V1, LPFC EXC cells had a significantly lower R in (205.3 vs. 463.5 MΩ, adj.\n    p < 0.001) and higher rheobase (85 pA vs. 25 pA, adj. p < 0.001).\n  statistics:\n  - about: Rin, LPFC against V1\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.679\n    p: 1.6e-20\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: 0.593\n      high: 0.753\n    n: 94 LPFC and 99 V1 EXC cells\n  - about: rheobase, LPFC against V1\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.681\n    p: 1.1e-20\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.754\n      high: -0.599\n    n: 94 LPFC and 99 V1 EXC cells\n  expected:\n  - quantity: LPFC EXC median Rin\n    value: 205.3\n    tolerance: 20.53\n    unit: MOhm\n  - quantity: V1 EXC median Rin\n    value: 463.5\n    tolerance: 46.35\n    unit: MOhm\n  - quantity: LPFC EXC median rheobase\n    value: 85\n    tolerance: 8.5\n    unit: pA\n  - quantity: V1 EXC median rheobase\n    value: 25\n    tolerance: 2.5\n    unit: pA\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Layer I to III EXC cells; medians per area; two-sided rank-sum test with\n    Benjamini-Hochberg across the three cell types of the feature. Rin readings RinSS and RinHD\n    (opening comment). Reproduced when, under one Rin reading, the medians are within tolerance\n    and both corrected p < 0.05 in the stated direction.\n- id: table1-fsi-rin-rheobase\n  statement: LPFC FSI had higher input resistance (243.5 against 184.3 MOhm) and lower rheobase\n    (77.5 against 175 pA) than V1 FSI, the reverse of EXC cells.\n  source: Results, Features of e-types, paragraph 2; Table 1; Figure 4A\n  quote: By contrast, LPFC FSI had significantly higher R in (243.5 vs. 184.3 MΩ, adj. p = 0.037)\n    and lower rheobase (77.5 vs. 175 pA, adj. p = 0.031) than V1\n  statistics:\n  - about: Rin, LPFC against V1\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.345\n    p: 0.037\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.621\n      high: -0.049\n    n: 22 LPFC and 16 V1 FSI\n  - about: rheobase, LPFC against V1\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.383\n    p: 0.031\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: 0.066\n      high: 0.681\n    n: 22 LPFC and 16 V1 FSI\n  expected:\n  - quantity: LPFC FSI median Rin\n    value: 243.5\n    tolerance: 24.35\n    unit: MOhm\n  - quantity: V1 FSI median Rin\n    value: 184.3\n    tolerance: 18.43\n    unit: MOhm\n  - quantity: LPFC FSI median rheobase\n    value: 77.5\n    tolerance: 7.75\n    unit: pA\n  - quantity: V1 FSI median rheobase\n    value: 175\n    tolerance: 17.5\n    unit: pA\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: As table1-exc-rin-rheobase, for layer I to III FSI.\n- id: table1-nfsi-rin\n  statement: NFSI had higher input resistance in V1 than in LPFC (576.0 against 467.2 MOhm).\n  source: Results, Features of e-types, paragraph 4; Table 1; Figure 4A\n  quote: This group showed significantly higher R in in V1 relative to LPFC (Fig. 4A )\n  statistics:\n  - test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.220\n    p: 0.002\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: 0.097\n      high: 0.344\n    n: 128 LPFC and 91 V1 NFSI\n  expected:\n  - quantity: LPFC NFSI median Rin\n    value: 467.2\n    tolerance: 46.72\n    unit: MOhm\n  - quantity: V1 NFSI median Rin\n    value: 576.0\n    tolerance: 57.6\n    unit: MOhm\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: As table1-exc-rin-rheobase, for layer I to III NFSI and Rin only.\n- id: fig4c-exc-ap-width\n  statement: EXC action potentials were wider in LPFC than in V1 (half-width 0.92 against 0.80\n    ms).\n  source: Results, Features of e-types, paragraph 4; Figure 4C; Table 1\n  quote: The action potentials ( APs ) of EXC cells were wider in LPFC than in V1 (Fig. 4C , 0.92\n    vs. 0.8 ms, adj. p < 0.001).\n  statistics:\n  - test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.330\n    p: 1.5e-5\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.455\n      high: -0.195\n    n: 94 LPFC and 99 V1 EXC cells\n  expected:\n  - quantity: LPFC EXC median AP half-width\n    value: 0.92\n    tolerance: 0.092\n    unit: ms\n  - quantity: V1 EXC median AP half-width\n    value: 0.80\n    tolerance: 0.08\n    unit: ms\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: AP half-width of the first AP of the rheobase sweep (Supplementary Table 2,\n    LPsummary.m). Reproduced when the medians are within tolerance and corrected p < 0.05 with\n    LPFC wider.\n- id: fig4f-fsi-ap-width\n  statement: FSI in LPFC had broader action potentials than in V1 (0.34 against 0.27 ms).\n  source: Results, Features of e-types, paragraph 6; Figure 4F; Table 1\n  quote: Similar to EXC, FSI in LPFC had significantly broader APs than in V1 (0.34 ms vs. 0.27\n    ms, adj. p = 0.001)\n  statistics:\n  - test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.555\n    p: 0.001\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.756\n      high: -0.315\n    n: 22 LPFC and 16 V1 FSI\n  expected:\n  - quantity: LPFC FSI median AP half-width\n    value: 0.34\n    tolerance: 0.034\n    unit: ms\n  - quantity: V1 FSI median AP half-width\n    value: 0.27\n    tolerance: 0.027\n    unit: ms\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: As fig4c-exc-ap-width, for layer I to III FSI.\n- id: fig4f-nfsi-ap-width-no-difference\n  statement: NFSI showed no difference in AP half-width between areas (0.60 LPFC against 0.64 ms\n    V1).\n  source: Results, Features of e-types, paragraph 6; Figure 4F; Table 1\n  quote: whereas NFSI did not show differences between areas (see Fig. 4F and Tab. 1 )\n  statistics:\n  - test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.110\n    p: 0.105\n    corrected: Benjamini-Hochberg\n    n: 128 LPFC and 91 V1 NFSI\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: A claim of absence, judged on the paper's test, a two-sided rank-sum test of LPFC\n    against V1 NFSI AP half-width, Benjamini-Hochberg across the three cell types, at 0.05.\n    Reproduced when the corrected p >= 0.05; not reproduced when below. The medians and\n    rank-biserial correlation are reported either way.\n- id: fig4b-exc-length-rin\n  statement: In reconstructed EXC cells, total dendritic length was inversely correlated with\n    input resistance (Kendall's tau -0.715, n = 23).\n  source: Results, Features of e-types, paragraph 2; Figure 4B\n  quote: cell size quantified by total dendritic length was inversely correlated with input\n    resistance for EXC (Kendall's tau, − 0.715, adj. p < 0.001, n = 23) (Fig. 4B )\n  statistics:\n  - test: two-tailed Kendall's tau\n    statistic: tau = -0.715\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 reconstructed EXC cells\n  expected:\n    quantity: Kendall's tau, total dendritic length against Rin, EXC\n    value: -0.715\n    tolerance: 0.0715\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: EXC cells with a reconstruction in the dataset (SWC) and an Rin value; total\n    dendritic length as apical plus basal length of the reconstruction (the paper used\n    Neurolucida Explorer). Which 23 of the 31 reconstructed EXC cells were used is not said;\n    readings are all reconstructed EXC cells with Rin, and those in layers I to III. Rin\n    readings RinSS and RinHD. The family of the \"adj. p\" is not said; uncorrected and\n    Benjamini-Hochberg over the Figure 4 correlations are both shown. Reproduced when, under one\n    reading, tau is within tolerance and p < 0.001.\n- id: fig4e-exc-surface-correlations\n  statement: In reconstructed EXC cells, dendritic surface correlated positively with AP\n    half-width (tau 0.519) and with membrane capacitance (tau 0.502).\n  source: Results, Features of e-types, paragraph 4; Figure 4E\n  quote: Dendritic surface positively correlated with AP half-width (particularly in LPFC,\n    Kendall's tau, 0.519, adj. p < 0.001, n = 23, Fig. 4E upper panel). The larger dendritic\n    surface area of EXC cells was also associated with higher membrane capacitance ... (Kendall's\n    tau, 0.502, adj. p < 0.001, n = 23, Fig. 4E lower panel)\n  statistics:\n  - about: dendritic surface against AP half-width\n    test: two-tailed Kendall's tau\n    statistic: tau = 0.519\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 reconstructed EXC cells\n  - about: dendritic surface against membrane capacitance\n    test: two-tailed Kendall's tau\n    statistic: tau = 0.502\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 reconstructed EXC cells\n  expected:\n  - quantity: Kendall's tau, dendritic surface against AP half-width\n    value: 0.519\n    tolerance: 0.0519\n  - quantity: Kendall's tau, dendritic surface against capacitance\n    value: 0.502\n    tolerance: 0.0502\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Dendritic surface from the SWC reconstruction (sum over segments of the lateral\n    surface of a frustum from node radii; Neurolucida's own computation is not given, an\n    assumption). Capacitance is tau over Rin (\"determined by the time constant and R in\"), with\n    Rin readings RinSS and RinHD. Cell set readings as fig4b-exc-length-rin. Reproduced when,\n    under one reading, both taus are within tolerance and p < 0.001.\n- id: fig4d-ap-width-mixed-model\n  statement: A linear mixed model of EXC AP half-width on log capacitance and cortical area,\n    with amplifier as a random effect, found significant effects of log capacitance (beta 0.118),\n    area (beta -0.354 for V1) and their interaction (beta -0.109).\n  source: Results, Features of e-types, paragraph 5; Figure 4D; Supplementary Table 4\n  quote: Both fixed effects were significant for log(C m ) (β = 0.118 SE = 0.029, t(186) = 4.020\n    p < 0.001) and cortical area (β = − 0.354, SE = 0.111, t(186) = − 3.21, p = 0.002), as well\n    as their interaction ( β = − 0.109, SE = 0.045, t(186) = − 2.431, p = 0.0160.\n  statistics:\n  - about: log capacitance\n    test: linear mixed model, t test of coefficient\n    statistic: t(186) = 4.020\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.0601\n      high: 0.1758\n    n: 190 EXC cells, 9 amplifier levels\n  - about: cortical area (V1)\n    test: linear mixed model, t test of coefficient\n    statistic: t(186) = -3.21\n    p: 0.002\n    ci:\n      level: 0.95\n      low: -0.5725\n      high: -0.1363\n    n: 190 EXC cells, 9 amplifier levels\n  - about: interaction of area and log capacitance\n    test: linear mixed model, t test of coefficient\n    statistic: t(186) = -2.431\n    p: 0.0160\n    ci:\n      level: 0.95\n      low: -0.1981\n      high: -0.0206\n    n: 190 EXC cells, 9 amplifier levels\n  expected:\n  - quantity: log capacitance coefficient\n    value: 0.118\n    tolerance: 0.0118\n  - quantity: V1 area coefficient\n    value: -0.354\n    tolerance: 0.0354\n  - quantity: interaction coefficient\n    value: -0.109\n    tolerance: 0.0109\n  - quantity: observations\n    value: 190\n    tolerance: 19\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Formula from Supplementary Table 4, AP half-width ~ 1 + corticalArea *\n    log(capacitance) + (1 | AmpIdx), LPFC as reference, fitted by maximum likelihood (the table\n    reports log likelihood 80.019 and deviance -160.04). Capacitance is tau over Rin (Results,\n    paragraph 4), Rin readings RinSS and RinHD; the log base is not said, readings natural and\n    base 10. The amplifier index has 9 levels in the paper; the dataset's device metadata is\n    used, and if it holds fewer levels the fit is run on what it holds, which is recorded as a\n    deviation. The coefficient tolerance of 10% is used since the paper's confidence intervals\n    are wider. Reproduced when, under one reading, the three coefficients are within tolerance\n    and their p-values are below 0.001, 0.05 and 0.05.\n- id: fig4h-fsi-rin-ap-width\n  statement: FSI with higher input resistance had broader action potentials (Kendall's tau\n    0.450, n = 38).\n  source: Results, Features of e-types, paragraph 6; Figure 4H\n  quote: Interestingly, FSI with high R in had broader APs (Kendall's tau, 0.450, adj. p < 0.001,\n    n = 38, Fig. 4H )\n  statistics:\n  - test: two-tailed Kendall's tau\n    statistic: tau = 0.450\n    p: 0.001\n    p_relation: \"<\"\n    n: 38 FSI\n  expected:\n    quantity: Kendall's tau, Rin against AP half-width, FSI\n    value: 0.450\n    tolerance: 0.045\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Layer I to III FSI of both areas pooled (22 plus 16 = 38). Rin readings RinSS and\n    RinHD. Reproduced when, under one reading, tau is within tolerance and p < 0.001.\n- id: fig4g-nfsi-rin-ap-width-no-correlation\n  statement: NFSI showed no significant correlation between AP half-width and input resistance.\n  source: Results, Features of e-types, paragraph 6; Figure 4G\n  quote: NFSI showed no significant correlation between AP half-width and R in .\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: A claim of absence, on the paper's test, the two-tailed Kendall's tau of the Figure\n    4G legend, over layer I to III NFSI of both areas, at 0.05. Reproduced when p >= 0.05, not\n    reproduced when below; tau and p are reported either way. Spearman's rho, which the Methods\n    prescribe for n >= 30, is shown as a variant. Rin readings RinSS and RinHD; the claim holds\n    if the test finds no effect under the reading used for the other Rin claims that match.\n- id: table1-sag-ratio-v1-higher\n  statement: Sag ratio was higher in V1 than in LPFC for all three e-types (EXC 1.22 against\n    1.13, NFSI 1.4 against 1.3, FSI 1.13 against 1.1).\n  source: Results, Features of e-types, paragraph 7; Table 1\n  quote: We compared sag ratio across cell types and found that V1 neurons showed an increase\n    relative to LPFC (LPFC 1.13, 1.3, 1.1 vs. V1 1.22, 1.4, 1.13, ranksum test p < 0.001, p <\n    0.009, p < 0.03, for EXC, NFSI, and FSI, respectively)\n  statistics:\n  - about: EXC\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.339\n    p: 9.6e-6\n    corrected: Benjamini-Hochberg\n    n: 91 LPFC and 99 V1 EXC cells\n  - about: NFSI\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.188\n    p: 0.009\n    corrected: Benjamini-Hochberg\n    n: 126 LPFC and 91 V1 NFSI\n  - about: FSI\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.365\n    p: 0.030\n    corrected: Benjamini-Hochberg\n    n: 22 LPFC and 15 V1 FSI\n  expected:\n  - quantity: LPFC EXC median sag ratio\n    value: 1.13\n    tolerance: 0.113\n  - quantity: V1 EXC median sag ratio\n    value: 1.22\n    tolerance: 0.122\n  - quantity: LPFC NFSI median sag ratio\n    value: 1.3\n    tolerance: 0.13\n  - quantity: V1 NFSI median sag ratio\n    value: 1.4\n    tolerance: 0.14\n  - quantity: LPFC FSI median sag ratio\n    value: 1.1\n    tolerance: 0.11\n  - quantity: V1 FSI median sag ratio\n    value: 1.13\n    tolerance: 0.113\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Sag ratio at the sag sweep (Supplementary Table 2; subThresFeatures.m and\n    LPsummary.m). The 10% tolerance is wider than the area differences, so the test decides.\n    Reproduced when all three corrected p < 0.05 with V1 higher; partially reproduced for two of\n    three.\n- id: fig5a-burst-index\n  statement: EXC and FSI had higher burst indices in LPFC than in V1 (EXC 0.740 against 0.643;\n    FSI 0.433 against 0.330), while NFSI did not differ.\n  source: Results, Differences in burst firing and adaptation, paragraph 1; Figure 5A; Table 1\n  quote: Both EXC and FSI showed significantly higher burst indices in LPFC than in V1 (EXC 0.740\n    vs. 0.643, adj. p 0.0178; FSI 0.433 vs. 0.330, adj. p 0.007). NFSI did not show significant\n    differences between areas.\n  statistics:\n  - about: EXC\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.204\n    p: 0.0178\n    corrected: Benjamini-Hochberg\n    n: 70 LPFC and 84 V1 EXC cells\n  - about: FSI\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.501\n    p: 0.007\n    corrected: Benjamini-Hochberg\n    n: 22 LPFC and 16 V1 FSI\n  - about: NFSI\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.018\n    p: 0.809\n    corrected: Benjamini-Hochberg\n    n: 119 LPFC and 69 V1 NFSI\n  expected:\n  - quantity: LPFC EXC median burst index\n    value: 0.740\n    tolerance: 0.074\n  - quantity: V1 EXC median burst index\n    value: 0.643\n    tolerance: 0.0643\n  - quantity: LPFC FSI median burst index\n    value: 0.433\n    tolerance: 0.0433\n  - quantity: V1 FSI median burst index\n    value: 0.330\n    tolerance: 0.033\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Burst index of the hero sweep as the Methods define it (1 minus the first ISI over\n    the mean of the remaining ISIs); the MATFX formula, which halves the first ISI, is a variant.\n    Hero sweep as in MATFX LPsummary.m (opening comment). Reproduced when the EXC and FSI medians\n    are within tolerance with corrected p < 0.05 and LPFC higher, and the NFSI test (a claim of\n    absence on the same test) gives corrected p >= 0.05. Partially reproduced when the EXC and\n    FSI tests hold but a median is out of tolerance or the NFSI test differs.\n- id: fig5b-adaptation\n  statement: Adaptation was higher in LPFC than V1 for EXC (0.775 against 0.67), higher in V1\n    than LPFC for FSI (0.585 against 0.46), and did not differ for NFSI.\n  source: Results, Differences in burst firing and adaptation, paragraph 1; Figure 5B; Table 1\n  quote: This was the case for EXC neurons; adaptation ratios in LPFC were higher than in V1.\n    However, this relationship was inverted in FSI neurons; adaptation ratios were significantly\n    higher in V1 than in LPFC (0.46 vs. 0.585, adj. p = 0.012). Again, we found no differences\n    between areas for NFSI.\n  statistics:\n  - about: EXC\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.214\n    p: 0.009\n    corrected: Benjamini-Hochberg\n    n: 94 LPFC and 99 V1 EXC cells\n  - about: FSI\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.440\n    p: 0.012\n    corrected: Benjamini-Hochberg\n    n: 22 LPFC and 16 V1 FSI\n  - about: NFSI\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = 0.099\n    p: 0.142\n    corrected: Benjamini-Hochberg\n    n: 128 LPFC and 91 V1 NFSI\n  expected:\n  - quantity: LPFC EXC median adaptation\n    value: 0.775\n    tolerance: 0.0775\n  - quantity: V1 EXC median adaptation\n    value: 0.67\n    tolerance: 0.067\n  - quantity: LPFC FSI median adaptation\n    value: 0.46\n    tolerance: 0.046\n  - quantity: V1 FSI median adaptation\n    value: 0.585\n    tolerance: 0.0585\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: The adaptation measure is open; readings (a) AdaRatB1BLast and (b) the hero-sweep\n    AdaIdx (opening comment). Reproduced when, under one reading, the four medians are within\n    tolerance, the EXC and FSI tests give corrected p < 0.05 in the stated directions, and the\n    NFSI test gives corrected p >= 0.05.\n- id: fig5d-burst-adaptation-correlation\n  statement: Burst index and adaptation ratio correlated in V1 EXC cells (rho 0.566, n = 84) but\n    not in LPFC EXC cells (rho 0.072, n = 70); in FSI neither area showed a significant\n    correlation (LPFC tau 0.305, n = 22; V1 tau 0.118, n = 14).\n  source: Results, Differences in burst firing and adaptation, paragraph 2; Figure 5D\n  quote: For EXC neurons there was no significant correlation in LPFC (Spearman's rho = 0.072, p\n    < 0.5576, n = 70) but interestingly, there was a significant correlation in V1 (Spearman's\n    rho = 0.566, p < 0.001, n = 84) (Fig. 5D ). In FSI the pattern of correlations was inverted\n    between areas (LPFC Kendall's tau = 0.305, p = 0.0514, n = 22, V1 Kendall's tau = 0.118, p =\n    0.558, n = 14).\n  statistics:\n  - about: EXC, LPFC\n    test: Spearman's rho\n    statistic: rho = 0.072\n    p: 0.5576\n    n: 70 LPFC EXC cells\n  - about: EXC, V1\n    test: Spearman's rho\n    statistic: rho = 0.566\n    p: 0.001\n    p_relation: \"<\"\n    n: 84 V1 EXC cells\n  - about: FSI, LPFC\n    test: Kendall's tau\n    statistic: tau = 0.305\n    p: 0.0514\n    n: 22 LPFC FSI\n  - about: FSI, V1\n    test: Kendall's tau\n    statistic: tau = 0.118\n    p: 0.558\n    n: 14 V1 FSI\n  expected:\n  - quantity: Spearman's rho, V1 EXC\n    value: 0.566\n    tolerance: 0.0566\n  - quantity: Spearman's rho, LPFC EXC\n    value: 0.072\n    tolerance: 0.0072\n  - quantity: Kendall's tau, LPFC FSI\n    value: 0.305\n    tolerance: 0.0305\n  - quantity: Kendall's tau, V1 FSI\n    value: 0.118\n    tolerance: 0.0118\n  data: with_labels\n  depends_on:\n  - fig5a-burst-index\n  - fig5b-adaptation\n  criterion: Per area, layer I to III cells with both values. Burst index and adaptation readings\n    as in fig5a-burst-index and fig5b-adaptation. The main finding is the V1 EXC correlation (p <\n    0.001, rho within tolerance) with the LPFC EXC correlation not significant (p >= 0.05). The\n    10% tolerances on the small correlations (0.072, 0.118) are tighter than sampling allows and\n    are reported but not used to judge. Reproduced when, under one reading, the EXC pattern holds\n    and both FSI correlations have p >= 0.05; partially reproduced when only the EXC pattern\n    holds.\n- id: fig5c-lpfc-fsi-rheobase-bursts\n  statement: Three of 22 LPFC FSI fired bursts of multiple action potentials at rheobase, a\n    pattern seen only in LPFC.\n  source: Results, Differences in burst firing and adaptation, paragraph 3; Figure 5C, E\n  quote: The significant increase in burst index for LPFC FSI was accompanied by the\n    area-specific occurrence of 3 out of 22 cells responding with bursts of multiple APs at\n    rheobase level\n  expected:\n    quantity: LPFC FSI bursting at rheobase\n    value: 3\n    tolerance: 0.3\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: The paper gives no rule for a burst at rheobase. Readings (a) a rheobase sweep\n    (LPsummary.m) with two or more APs whose first ISI is shorter than the mean of the remaining\n    ISIs, or (b) a rheobase sweep with two or more APs. Reproduced when, under one reading, 3 of\n    the layer I to III LPFC FSI qualify and no V1 FSI does.\n- id: fsi-burst-latency-ahp\n  statement: FSI with higher burst indices had longer latency to the first action potential (rho\n    0.456) and a more depolarized afterhyperpolarization trough (rho 0.413).\n  source: Results, Differences in burst firing and adaptation, paragraph 3; Figure 5E\n  quote: FSI with more prominent burst indices had a higher latency of the first action potential\n    (Spearman's rho = 0.456, adj. p = 0.0106, n = 38). They also showed a more depolarized trough\n    at the afterhyperpolarization (Spearman's rho = 0.413, adj. p = 0.0167, n = 38).\n  statistics:\n  - about: burst index against latency\n    test: Spearman's rho\n    statistic: rho = 0.456\n    p: 0.0106\n    n: 38 FSI\n  - about: burst index against AHP trough\n    test: Spearman's rho\n    statistic: rho = 0.413\n    p: 0.0167\n    n: 38 FSI\n  expected:\n  - quantity: Spearman's rho, burst index against latency\n    value: 0.456\n    tolerance: 0.0456\n  - quantity: Spearman's rho, burst index against AHP trough\n    value: 0.413\n    tolerance: 0.0413\n  data: with_labels\n  depends_on:\n  - fig5a-burst-index\n  criterion: Layer I to III FSI of both areas. Latency is the rheobase latency of Table 1\n    (Supplementary Table 2); the hero-sweep latency is a variant. The AHP trough is not\n    specified; readings are the fast trough and the slow trough of the first rheobase AP\n    (Supplementary Table 2). The family of the \"adj. p\" is not said; uncorrected p is also shown.\n    Reproduced when, under one reading, both rho are within tolerance and p < 0.05.\n- id: fig5f-rheobase-model-fit\n  statement: A linear model of rheobase on (threshold minus resting potential) divided by input\n    resistance fitted well in EXC (adjusted R2 0.774) and FSI (0.798).\n  source: Results, Differences in burst firing and adaptation, paragraph 4; Methods, Statistical\n    analysis\n  quote: It provides a reasonable goodness-of-fit (EXC adj. R 2 = 0.774, p < 0.001; FSI adj. R 2 =\n    0.798, p < 0.001).\n  statistics:\n  - about: EXC model\n    test: linear regression F test\n    p: 0.001\n    p_relation: \"<\"\n  - about: FSI model\n    test: linear regression F test\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: adjusted R2, EXC\n    value: 0.774\n    tolerance: 0.0774\n  - quantity: adjusted R2, FSI\n    value: 0.798\n    tolerance: 0.0798\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Per cell type, ordinary least squares Rheo = b0 + b1 * (dV / RinHD), with dV the\n    rheobase AP threshold minus RMP (Methods, Statistical analysis; RinHD as named there).\n    Units are not given (pA, mV, MOhm, which only rescale b1). Cells are the layer I to III cells\n    of both areas. Reproduced when both adjusted R2 are within tolerance with p < 0.001.\n- id: fig5f-residual-burst-correlation\n  statement: Rheobase residuals from the passive model correlated negatively with burst index in\n    FSI (rho -0.462) and positively in EXC (rho 0.352).\n  source: Results, Differences in burst firing and adaptation, paragraph 5; Figure 5F\n  quote: We found a significant negative correlation between rheobase residuals and burst index\n    (Spearman's rho = − 0.462, p < 0.008, see Fig. 5F left) in FSI. The opposite was the case for\n    EXC, where a higher burst index was associated with a weaker but robust positive correlation\n    (Spearman's rho = 0.352, p < 0.001\n  statistics:\n  - about: FSI\n    test: two-tailed Spearman's rho\n    statistic: rho = -0.462\n    p: 0.008\n    p_relation: \"<\"\n  - about: EXC\n    test: two-tailed Spearman's rho\n    statistic: rho = 0.352\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Spearman's rho, residuals against burst index, FSI\n    value: -0.462\n    tolerance: 0.0462\n  - quantity: Spearman's rho, residuals against burst index, EXC\n    value: 0.352\n    tolerance: 0.0352\n  data: with_labels\n  depends_on:\n  - fig5f-rheobase-model-fit\n  - fig5a-burst-index\n  criterion: Residuals of the model of fig5f-rheobase-model-fit, per cell type, against burst\n    index (readings as fig5a-burst-index). Reproduced when, under one reading, both rho are within\n    tolerance with p below the stated bounds.\n- id: table1-other-area-differences\n  statement: Further area differences in Table 1 were lower median instantaneous firing rate and\n    lower fI-slope in LPFC EXC; lower median instantaneous rate and longer latency in LPFC FSI;\n    and in NFSI a more depolarized RMP and lower DFRP90 and DFRIQR in LPFC.\n  source: Table 1; Supplementary Table 1\n  inferred: Values and corrected p-values from Table 1 and Supplementary Table 1; the Results\n    list these features as significant without giving their values. The LPFC FSI latency is\n    taken from Supplementary Table 1, as Table 1 repeats the V1 value.\n  statistics:\n  - about: EXC median instantaneous rate\n    test: two-sided Wilcoxon rank-sum\n    p: 0.012\n    corrected: Benjamini-Hochberg\n    n: 84 LPFC and 94 V1 EXC cells\n  - about: EXC fI-slope\n    test: two-sided Wilcoxon rank-sum\n    p: 1.3e-7\n    corrected: Benjamini-Hochberg\n    n: 82 LPFC and 92 V1 EXC cells\n  - about: FSI median instantaneous rate\n    test: two-sided Wilcoxon rank-sum\n    p: 0.038\n    corrected: Benjamini-Hochberg\n    n: 22 LPFC and 16 V1 FSI\n  - about: FSI latency\n    test: two-sided Wilcoxon rank-sum\n    p: 0.003\n    corrected: Benjamini-Hochberg\n    n: 22 LPFC and 16 V1 FSI\n  - about: NFSI RMP\n    test: two-sided Wilcoxon rank-sum\n    p: 0.020\n    corrected: Benjamini-Hochberg\n    n: 128 LPFC and 91 V1 NFSI\n  - about: NFSI DFRP90\n    test: two-sided Wilcoxon rank-sum\n    p: 0.002\n    corrected: Benjamini-Hochberg\n    n: 124 LPFC and 88 V1 NFSI\n  - about: NFSI DFRIQR\n    test: two-sided Wilcoxon rank-sum\n    p: 9.2e-5\n    corrected: Benjamini-Hochberg\n    n: 124 LPFC and 88 V1 NFSI\n  expected:\n  - quantity: LPFC EXC median instantaneous rate\n    value: 19.5\n    tolerance: 1.95\n    unit: Hz\n  - quantity: V1 EXC median instantaneous rate\n    value: 22.3\n    tolerance: 2.23\n    unit: Hz\n  - quantity: LPFC EXC fI-slope\n    value: 0.06\n    tolerance: 0.006\n    unit: Hz/pA\n  - quantity: V1 EXC fI-slope\n    value: 0.12\n    tolerance: 0.012\n    unit: Hz/pA\n  - quantity: LPFC FSI median instantaneous rate\n    value: 113.0\n    tolerance: 11.3\n    unit: Hz\n  - quantity: V1 FSI median instantaneous rate\n    value: 127.6\n    tolerance: 12.76\n    unit: Hz\n  - quantity: LPFC FSI latency\n    value: 34.16\n    tolerance: 3.416\n    unit: ms\n  - quantity: V1 FSI latency\n    value: 14.3\n    tolerance: 1.43\n    unit: ms\n  - quantity: LPFC NFSI RMP\n    value: -65.2\n    tolerance: 6.52\n    unit: mV\n  - quantity: V1 NFSI RMP\n    value: -66.0\n    tolerance: 6.6\n    unit: mV\n  - quantity: LPFC NFSI DFRP90\n    value: 74.2\n    tolerance: 7.42\n    unit: Hz\n  - quantity: V1 NFSI DFRP90\n    value: 87.3\n    tolerance: 8.73\n    unit: Hz\n  - quantity: LPFC NFSI DFRIQR\n    value: 21.5\n    tolerance: 2.15\n    unit: Hz\n  - quantity: V1 NFSI DFRIQR\n    value: 28.6\n    tolerance: 2.86\n    unit: Hz\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Features as in Supplementary Table 2 and LPsummary.m. Each of the seven comparisons\n    holds when both medians are within tolerance and corrected p < 0.05 in the stated direction\n    (for RMP the 10% tolerance exceeds the difference, so the test decides). Reproduced when all\n    seven hold; partially reproduced when at least four do.\n- id: fig6b-exc-dendrite-length\n  statement: Reconstructed LPFC EXC cells had longer total apical (2979 against 1159 um) and\n    basal (2644 against 1489 um) dendrites than V1 EXC cells.\n  source: Results, Morphological features, paragraph 1; Figure 6B; Supplementary Table 3\n  quote: Total dendritic length was significantly greater in LPFC for both apical (2979 vs. 1159\n    µm, adj. p = 0.0010) and basal dendrites (2644 vs. 1489 µm, adj. p = 0.0023).\n  statistics:\n  - about: total apical length\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.648\n    p: 0.0010\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.800\n      high: -0.423\n    n: 20 LPFC and 11 V1 EXC cells\n  - about: total basal length\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.633\n    p: 0.0023\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.793\n      high: -0.408\n    n: 20 LPFC and 11 V1 EXC cells\n  expected:\n  - quantity: LPFC median total apical length\n    value: 2979\n    tolerance: 297.9\n    unit: um\n  - quantity: V1 median total apical length\n    value: 1159\n    tolerance: 115.9\n    unit: um\n  - quantity: LPFC median total basal length\n    value: 2644\n    tolerance: 264.4\n    unit: um\n  - quantity: V1 median total basal length\n    value: 1489\n    tolerance: 148.9\n    unit: um\n  data: dataset\n  criterion: Spiny pyramidal cells with SWC reconstructions in the dataset (EXC by morphology,\n    Methods, Histology), apical and basal dendrites as typed in the SWC, total length summed over\n    segments (Neurolucida Explorer in the paper). Two-sided rank-sum test, Benjamini-Hochberg\n    across the seven EXC features of Supplementary Table 3 (this family reproduces its corrected\n    p-values from the raw ones). Reproduced when the four medians are within tolerance and both\n    corrected p < 0.05 with LPFC longer.\n- id: fig6b-exc-dendrite-endings\n  statement: LPFC EXC cells had more dendritic endings than V1 EXC cells, apical (24.5 against 15)\n    and basal (24.5 against 18).\n  source: Results, Morphological features, paragraph 1; Figure 6B; Supplementary Table 3\n  quote: LPFC pyramidal cells also showed higher branching complexity, measured by the number of\n    dendritic endings, which were higher in apical (24.5 vs. 15, adj. p = 0.0010) and basal\n    dendrites (PFC = 24.5, V1 = 18, adj. p = 0.0282)\n  statistics:\n  - about: apical endings\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.680\n    p: 0.0010\n    corrected: Benjamini-Hochberg\n    n: 20 LPFC and 11 V1 EXC cells\n  - about: basal endings\n    test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.405\n    p: 0.0282\n    corrected: Benjamini-Hochberg\n    n: 20 LPFC and 11 V1 EXC cells\n  expected:\n  - quantity: LPFC median apical endings\n    value: 24.5\n    tolerance: 2.45\n  - quantity: V1 median apical endings\n    value: 15\n    tolerance: 1.5\n  - quantity: LPFC median basal endings\n    value: 24.5\n    tolerance: 2.45\n  - quantity: V1 median basal endings\n    value: 18\n    tolerance: 1.8\n  data: dataset\n  criterion: As fig6b-exc-dendrite-length, counting terminal points of apical and basal\n    dendrites.\n- id: fig6b-exc-soma-depth\n  statement: Reconstructed LPFC EXC somata lay deeper than V1 EXC somata (median 371 against\n    191 um).\n  source: Figure 6B legend; Supplementary Table 3\n  inferred: The difference is shown only in Figure 6B (pSoma = 0.016) and Supplementary Table 3;\n    no sentence of the Results states it.\n  statistics:\n  - test: two-sided Wilcoxon rank-sum\n    statistic: rank-biserial r = -0.494\n    p: 0.016\n    corrected: Benjamini-Hochberg\n    n: 18 LPFC and 9 V1 EXC cells\n  expected:\n  - quantity: LPFC median soma depth\n    value: 371.47\n    tolerance: 37.147\n    unit: um\n  - quantity: V1 median soma depth\n    value: 191.02\n    tolerance: 19.102\n    unit: um\n  data: dataset\n  criterion: Soma depth from the pia, from the dataset's histology or reconstruction; how it was\n    measured is not said. Test as fig6b-exc-dendrite-length. Reproduced when both medians are\n    within tolerance and corrected p < 0.05 with LPFC deeper.\n- id: fig6c-soma-depth-basal-length\n  statement: In EXC cells, normalized soma depth correlated with total basal length (tau 0.385)\n    but not with total apical length or with the number of apical or basal endings.\n  source: Results, Morphological features, paragraph 2; Figure 6C\n  quote: We found no significant correlation between the number of endings (apical τ = 0.192,\n    adj. p = 0.2320; basal τ = 0.143, adj. p = 0.3149) ... In contrast, the total basal length\n    showed a strong correlation (τ = 0.385, adj. p = 0.0179) ... Interestingly, this was not the\n    case for total apical length (τ = 0.254, adj. p = 0.1342).\n  statistics:\n  - about: total basal length\n    test: two-tailed Kendall's tau\n    statistic: tau = 0.385\n    p: 0.0179\n    corrected: Benjamini-Hochberg\n  - about: total apical length\n    test: two-tailed Kendall's tau\n    statistic: tau = 0.254\n    p: 0.1342\n    corrected: Benjamini-Hochberg\n  - about: apical endings\n    test: two-tailed Kendall's tau\n    statistic: tau = 0.192\n    p: 0.2320\n    corrected: Benjamini-Hochberg\n  - about: basal endings\n    test: two-tailed Kendall's tau\n    statistic: tau = 0.143\n    p: 0.3149\n    corrected: Benjamini-Hochberg\n  expected:\n    quantity: Kendall's tau, soma depth against total basal length\n    value: 0.385\n    tolerance: 0.0385\n  data: dataset\n  criterion: EXC cells of both areas pooled with soma depth (27 in Supplementary Table 3).\n    Normalized soma depth is not defined; readings are depth over cortical thickness and depth\n    over the depth of the layer III lower boundary, from the dataset's histology, and the raw\n    depth as a variant. Kendall's tau with Benjamini-Hochberg across the four correlations.\n    Reproduced when, under one reading, the basal length tau is within tolerance with corrected p\n    < 0.05 and the other three have corrected p >= 0.05 (the absence judged on this test).\n- id: fig6f-fsi-axon\n  statement: FSI axons were larger in LPFC than in V1, in total length (19743 against 12239 um)\n    and median path length (293.7 against 233.5 um).\n  source: Results, Morphological features, paragraph 3; Figure 6F; Supplementary Table 3\n  quote: FSI axons in LPFC were significantly larger than in V1, demonstrating divergence in both\n    total length (19743 vs. 12239 µm, adj. p = 0.0497) and median path length (293.7 vs. 233.5\n    µm, adj. p = 0.0277).\n  statistics:\n  - about: total axon length\n    test: two-sided Wilcoxon rank-sum, exact\n    statistic: rank-biserial r = -0.624\n    p: 0.0497\n    corrected: Benjamini-Hochberg\n    n: 9 LPFC and 4 V1 FSI\n  - about: median axon path length\n    test: two-sided Wilcoxon rank-sum, exact\n    statistic: rank-biserial r = -0.802\n    p: 0.0277\n    corrected: Benjamini-Hochberg\n    n: 9 LPFC and 4 V1 FSI\n  expected:\n  - quantity: LPFC median total axon length\n    value: 19743\n    tolerance: 1974.3\n    unit: um\n  - quantity: V1 median total axon length\n    value: 12239\n    tolerance: 1223.9\n    unit: um\n  - quantity: LPFC median of median axon path length\n    value: 293.7\n    tolerance: 29.37\n    unit: um\n  - quantity: V1 median of median axon path length\n    value: 233.5\n    tolerance: 23.35\n    unit: um\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: Reconstructed FSI (e-type label) with axon in the SWC. Median path length read as the\n    median over endings of the path distance from the soma (Neurolucida's definition is not\n    given; an assumption). Exact two-sided rank-sum (Supplementary Table 3 legend). The\n    Benjamini-Hochberg family for FSI is not settled by Supplementary Table 3; readings are the\n    three axon features and all six FSI features. Reproduced when, under one reading, the\n    medians are within tolerance and both corrected p < 0.05 with LPFC larger. With 4 V1 cells,\n    the exact test's smallest p limits what any reading can give; that is reported.\n- id: fig6e-fsi-dendrite-no-difference\n  statement: FSI dendrites did not differ between areas in total length (3695 against 3765 um),\n    median path length or number of endings.\n  source: Results, Morphological features, paragraph 3; Figure 6E; Supplementary Table 3\n  quote: In contrast, dendrites total length (3695 vs. 3765 µm, adj. p = 0.5245) and median path\n    length (LPFC 175.5, V1 126.8 µm, adj. p = 0.1385) were not significantly different across\n    areas. The number of dendritic endings (# endings) was also not significantly different\n    (22.5 vs. 32.5, adj. p = 0.0780).\n  statistics:\n  - about: total dendritic length\n    test: two-sided Wilcoxon rank-sum, exact\n    p: 0.5245\n    corrected: Benjamini-Hochberg\n    n: 10 LPFC and 4 V1 FSI\n  - about: median dendritic path length\n    test: two-sided Wilcoxon rank-sum, exact\n    p: 0.1385\n    corrected: Benjamini-Hochberg\n    n: 10 LPFC and 4 V1 FSI\n  - about: dendritic endings\n    test: two-sided Wilcoxon rank-sum, exact\n    p: 0.0780\n    corrected: Benjamini-Hochberg\n    n: 10 LPFC and 4 V1 FSI\n  data: with_labels\n  depends_on:\n  - etype-labels\n  criterion: A claim of absence, on the paper's test, the exact two-sided rank-sum with\n    Benjamini-Hochberg at 0.05, on reconstructed FSI. The family is not settled (readings the\n    three dendrite features and all six FSI features); the claim is reproduced when no\n    dendritic feature has corrected p < 0.05 under the reading that also matches fig6f-fsi-axon,\n    or under both when neither matches. Medians and effect sizes are reported either way.\n- id: sfig2-amplifier-ap-height\n  statement: Recordings with the HEKA amplifier gave higher AP amplitudes in aspiny cells than\n    those with the npi amplifier, while AP half-width showed no amplifier effect.\n  source: Methods, Effect of different acquisition systems on AP waveform; Supplementary Figure\n    2D, E\n  quote: Data recorded with the HEKA amplifier show significantly higher AP amplitudes in aspiny\n    cells than those recorded with the npi amplifier (Supplementary Fig. 2D, E ). ... AP width\n    was the only wave form parameter chosen as input, since it showed no significant effect\n    between the amplifier systems (Supplementary Fig. 2E ).\n  data: dataset\n  criterion: Aspiny LPFC cells by amplifier (Supplementary Figure 2D, HEKA 13 and npi 22 cells),\n    from the dataset's device metadata and histology. AP height (threshold to peak) and AP\n    half-width of the first rheobase AP (Supplementary Table 2). Supplementary Figure 2E judges by\n    the 95% confidence interval of an effect size; the effect size is not named, and the\n    rank-biserial correlation of the Methods is used (an assumption). Reproduced when the\n    interval for AP height in aspiny cells excludes zero with HEKA higher and the interval for\n    AP half-width includes zero.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/feyerabend-2026.yaml paper/10.1038-s41467-026-73734-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
import re
p='claims/feyerabend-2026.yaml'
s=open(p).read()
reps={
"""  quote: Data were collected from 51 (male: 33, female: 18) common marmosets (26 at Western
    University + 25 at University of Göttingen) with a median age of 5.08 years (IQR 4.81, min
    1.52, max 18.06)""":
"""  quote: "Data were collected from 51 (male: 33, female: 18) common marmosets (26 at Western
    University + 25 at University of Göttingen) with a median age of 5.08 years (IQR: 4.81, min:
    1.52, max 18.06)\"""",
"""  quote: We compared sag ratio across cell types and found that V1 neurons showed an increase
    relative to LPFC (LPFC 1.13, 1.3, 1.1 vs. V1 1.22, 1.4, 1.13, ranksum test p < 0.001, p <
    0.009, p < 0.03, for EXC, NFSI, and FSI, respectively)""":
"""  quote: "We compared sag ratio across cell types and found that V1 neurons showed an increase
    relative to LPFC (LPFC: 1.13, 1.3, 1.1 vs. V1: 1.22, 1.4, 1.13, ranksum test p < 0.001, p <
    0.009, p < 0.03, for EXC, NFSI, and FSI, respectively)\"""",
"""  quote: Both EXC and FSI showed significantly higher burst indices in LPFC than in V1 (EXC 0.740
    vs. 0.643, adj. p 0.0178; FSI 0.433 vs. 0.330, adj. p 0.007). NFSI did not show significant
    differences between areas.""":
"""  quote: "Both EXC and FSI showed significantly higher burst indices in LPFC than in V1 (EXC: 0.740
    vs. 0.643, adj. p: 0.0178; FSI: 0.433 vs. 0.330, adj. p: 0.007). NFSI did not show significant
    differences between areas.\"""",
"""    between areas (LPFC Kendall's tau = 0.305, p = 0.0514, n = 22, V1 Kendall's tau = 0.118, p =
    0.558, n = 14).""":
"""    between areas (LPFC: Kendall's tau = 0.305, p = 0.0514, n = 22, V1: Kendall's tau = 0.118, p =
    0.558, n = 14).\"""",
"""  quote: For EXC neurons there was no significant""":"""  quote: "For EXC neurons there was no significant""",
"""  quote: It provides a reasonable goodness-of-fit (EXC adj. R 2 = 0.774, p < 0.001; FSI adj. R 2 =
    0.798, p < 0.001).""":
"""  quote: "It provides a reasonable goodness-of-fit (EXC: adj. R 2 = 0.774, p < 0.001; FSI: adj. R 2 =
    0.798, p < 0.001).\"""",
"""  quote: We found no significant correlation between the number of endings (apical τ = 0.192,
    adj. p = 0.2320; basal τ = 0.143,""":
"""  quote: "We found no significant correlation between the number of endings (apical: τ = 0.192,
    adj. p = 0.2320; basal: τ = 0.143,""",
"""    case for total apical length (τ = 0.254, adj. p = 0.1342).""":"""    case for total apical length (τ = 0.254, adj. p = 0.1342).\"""",
"""    length (LPFC 175.5, V1 126.8 µm, adj. p = 0.1385) were not significantly different across
    areas. The number of dendritic endings (# endings) was also not significantly different
    (22.5 vs. 32.5, adj. p = 0.0780).""":
"""    length (LPFC: 175.5, V1: 126.8 µm, adj. p = 0.1385) were not significantly different across
    areas. The number of dendritic endings (# endings) was also not significantly different
    (22.5 vs. 32.5, adj. p = 0.0780).\"""",
"""  quote: In contrast, dendrites total length""":"""  quote: "In contrast, dendrites total length""",
"with SST, VIP and NGF at 2 to 1 ratio 2:2:1,":"with SST, VIP and NGF cells in the ratio 2 to 2 to 1,",
}
for a,b in reps.items():
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/feyerabend-2026.yaml paper/10.1038-s41467-026-73734-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/feyerabend-2026.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/feyerabend-2026.yaml'));c=d['claims']
print(len(c),sum('quote' in x for x in c),sum('inferred' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c), sum(x.get('kind')=='link' for x in c))"; git status --short
```

```
38 35 2 28 38 32 1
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
?? claims/feyerabend-2026.yaml
?? scripts
```

**Agent**

I wrote `claims/feyerabend-2026.yaml`, and the quote checker passes it: 38 claims, 35 quotes, 83 statistical values, 0 problems. Nothing is committed.

**Text read**
- The published version, open access through Europe PMC (PMC13402634): main text, figure legends, Table 1 and Methods.
- The Supplementary Information PDF: Supplementary Figures 1 to 6 and Supplementary Tables 1 to 5.
- The Source Data file, Reporting Summary and peer review file were not in `paper/`, so I did not read them.
- Code: MATFX (github.com/mfeyerab/MATFX), main branch at commit b825115; the dev branch (c7f4f0e) uses the same formulas. It does the quality control and computes the electrophysiological features. The paper links no code for the PPCA/UMAP, the random-forest classifier, the statistics or the morphology analysis.

**Claims**
- 38 in all: 37 findings and 1 link claim (`etype-labels`, which matches each cell to its EXC/FSI/NFSI label).
- 35 have quotes; 2 are marked `inferred` (the other Table 1 differences, and the EXC soma depth).
- 28 carry statistics, 32 have expected values, and all 38 have a criterion.
- 6 claims need the Allen Institute mouse and human data (`with_inputs`): the UMAP and the classifier claims. Most claims comparing V1 and LPFC need the per-cell type labels (`with_labels`), which come from the Source Data file or from re-running the classifier. 5 claims use the dataset alone: the cohort counts, the excitatory-cell morphology and the amplifier effect.
- One correction is fixed from the tables: Benjamini-Hochberg is applied across the three cell types of each feature. This reproduces every corrected p-value in Supplementary Table 1. The summed effect sizes (3.08, 3.51 and 1.11) are sums over the significant features only.

**Details the paper leaves open, with the readings named**
- **Input resistance:** steady-state (Figure 2 legend) or highest-deflection (used in the rheobase model).
- **Burst index:** the Methods use 1 − first ISI / mean of the remaining ISIs. The code halves the first ISI; that is listed as a variant.
- **Hero sweep:** Supplementary Table 2 says "closest to 65% of the sweep with max firing rate". The code's rule is followed as its implementation.
- **Adaptation ("adap. index" in Table 1, "adaptation ratio" in Results):** either last-bin over first-bin spike counts (AdaRatB1BLast), or the hero-sweep adaptation index without the first ISI (AdaIdx).
- **Starting set for the 450 layer I to III cells:** the 483 cells that passed QC, or the 464 kept for the UMAP.
- **Cell sets for the correlations:** which 23 excitatory cells; which cells for Figure 3E.
- **Log base for capacitance** in the mixed model: natural or base 10.
- **Normalized soma depth:** over cortical thickness or over the layer III boundary.
- **AHP trough:** fast or slow trough.
- **Burst at rheobase:** two or more APs with a short first ISI, or simply two or more APs.
- **Correction family for the FSI morphology tests:** the three dendrite or axon features, or all six.
- **Not given at all, so treated as assumptions:** the random forest settings, the effect size used in Supplementary Figure 2E, and Neurolucida's definitions of surface and path length.

**Missing or inconsistent in the paper**
- The Source Data file holds the per-cell labels, and it was not available. If it has no cell identifiers that match the dataset, the labels must be rebuilt with the classifier, whose code is not published.
- Table 1 prints the LPFC FSI latency as the same value as V1 (14.3); I used 34.16 from Supplementary Table 1.
- Supplementary Table 5 (two-way ANOVAs with a "Species" factor) is cited nowhere and its factor is not explained, so I made no claim from it.

## End of run

21 turns, 6 minutes, $2.23 at API prices, result: success.
