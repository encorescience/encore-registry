# beest-2019 · claims · run 50866700101

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls; ls paper; wc -l paper/*; grep -n "^#" docs/protocol.md | head -50
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
cd  cat claims/fouke-2025.yaml; ls claims | head;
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
[... 311 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 1003,
 "limit": 1000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 2003,
 "limit": 1130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 2003,
 "limit": 560
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "##### Supplement" paper/*.txt; sed -n 2563,2640p paper/10.2139-ssrn.3441090.txt | cut -c1-200; echo; cat papers/datasets/beest-2019.yaml; ls entries | grep -i vkv; ls targets | head; grep -ril "VKV1" targets queue papers 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat papers/match/ebrains-vkv1-x9c.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('datasets',d)
import sys
s=json.dumps(d)
i=s.lower().find('vkv1')
print(s[max(0,i-3000):i+500])
"; sed -n 3065,3130p paper/10.2139-ssrn.3441090.txt | cut -c1-160
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
s=json.dumps(d)
i=s.find('\"id\": \"vkv1-x9c\"')
j=s.find('\"files\"',i)
print(s[i:j+200])
"
```

```
"id": "vkv1-x9c", "kg_id": "1e311509-1dba-437b-b9bf-396ab6ccb553", "name": "Population and single cell receptive field maps from mouse visual cortex", "url": "https://search.kg.ebrains.eu/instances/1e311509-1dba-437b-b9bf-396ab6ccb553", "doi": "10.25493/VKV1-X9C", "published_version": "v1", "latest": true, "versions": ["10.25493/VKV1-X9C"], "released": "2021-04-16", "license": "Creative Commons Attribution Non Commercial 4.0 International", "description": "In this study we use population receptive-field (pRF) mapping techniques, which allow estimates to be made of aggregate receptive field sizes, to map the visual cortex of mice using wide-field calcium imaging. We include data relating the position of the pRF to its size across visual cortex. These maps show a region of mouse visual cortex in which pRFs are considerably smaller. We investigated the source of the smaller pRFs by recording receptive-fields from multi-units in the different layers of V1 using laminar electrodes and by using two-photon imaging to tile almost the entirety of V1 at the single-cell level. We also examine the relationship between RF position and size in the higher visual areas that surround V1 including LM, RL, AL, Am and PM.", "data_descriptor": "", "asset_count": 20, "size_gb": 0.4078, "data_standards": ["MATLAB", "MATLAB script", "no extension"], "files": [{"path": "Code", "size": 0, "etag": "d41d8cd98f00b204e9800998ecf8427e"}, {"path": "Code/FoceaPaper_Figure1_Createfigure.m", "size": 7961, "etag": "739d4baccfe31521222e445ac2adff33"}, {"path"
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/fattsmellf/Focea-pRF-Fits 2>&1 | tail -3; cd Focea-pRF-Fits 2>/dev/null && git log -1 --format='%H %ad' && find . -type f -not -path './.git/*' | head -50
```

```
af76819185656949417ef93cb73537abbe8f41c3 Wed Feb 17 12:00:35 2021 +0100
./README.md
./pRF_examplecode.m
./LICENSE
Shell cwd was reset to
```

**Agent**

Paper text is complete (Nature Communications version of record, Supplementary Information, peer review file, reporting summary). Reading the linked pRF code now.

**Agent calls Bash**

```bash
cd $TMPDIR/Focea-pRF-Fits && cat README.md && cat pRF_examplecode.m
```

```
# Focea-pRF-Fits
MATLAB code to fit wide-field pRF mapping data

This example code will load one session from a bilaterally imaged
clear-skull mouse. The evoked response (DeltaF/F) has been calculated for
the 800x800 pixel image.

This mouse was tested with 31 bar stimuli, the predicted responses to the
31 stimuli from the set of Gaussians used in the paper is loaded from the
file PredResp_WF31.

The pRF model is then fit to the data using linear regression, this takes
some time (~30 mins) due to the large number of Gaussians we take a number of steps to improve processing speed;
i)     We only fit every other pixek
ii)    The regression model is fit for all pixels simultaneously using lscov
iii)   The data is split into 12 slices and processed in parallel on a multi-core machine.
iv)    Only the minimum value of SS is stored and updated

Tested in MATAB 2019b, but should work in earlier versions that support
parallel processing.
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*claim*'):
    print(f); print(open(f).read()[:6000])
E
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/claims.schema.json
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
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s['$defs'],indent=1)[:4000])
print(list(s['properties'].keys()))
E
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
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  which pdftoppm mutool; python3 -c "import fitz;print(fitz.__doc__)"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz;print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.pdf",
 "pages": "5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/claims_check.py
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

[... 61 more lines not kept]
```

**Agent**

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/beest-2019.yaml",
 "content": "# Claims for van Beest, Mukherjee, Kirchberger et al. on EBRAINS dataset VKV1-X9C.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-21, protocol as stated in docs/protocol.md (version pilot-20).\n#\n# Text read: paper/10.2139-ssrn.3441090.txt. The registry names the SSRN preprint\n# (doi:10.2139/ssrn.3441090, \"A Fovea-Like Representation of Space in Mouse Visual Cortex\"),\n# but the text supplied is its version of record, \"Mouse visual cortex contains a region of\n# enhanced spatial resolution\", Nature Communications 12, 4029 (2021),\n# doi:10.1038/s41467-021-24311-5: main text, Methods, Supplementary Information\n# (Supplementary Figs. 1 to 8), the peer review file and the reporting summary. All claims are\n# read from the version of record. The PDF could not be rendered in this run, so figure\n# values are taken from the text layer of the PDF where it prints them.\n#\n# Code read: https://github.com/fattsmellf/Focea-pRF-Fits at commit\n# af76819185656949417ef93cb73537abbe8f41c3 (README.md and pRF_examplecode.m). It fits the\n# wide-field pRF model to one example session: every other pixel of the 800 x 800 image (a\n# 400 x 400 map), a regression without constant for each Gaussian (lscov), Gaussians whose\n# gain beta is negative set to infinite error, the Gaussian of least squared error kept,\n# FWHM = 2 sqrt(2 ln 2) sigma, and fit quality as Pearson's r between the prediction and the\n# 31 evoked responses. The Code Availability statement says the rest of the analysis code is\n# deposited with the data on EBRAINS; it was not read here, as it sits among the dataset's\n# files, so the author may read it and should follow it where these criteria name a detail as\n# open.\n#\n# Data the paper describes (Methods, Animals and the sections that follow):\n# - Wide-field calcium imaging through a cleared skull of 28 Thy1-GCaMP6f mice viewing 31\n#   (or 58, combined) checkerboard bar stimuli, 15 repeats, 20 Hz imaging. 11 mice imaged\n#   bilaterally (22 hemispheres; Fig. 1f, 1h, 1i, 1k, Supplementary Figs. 3 and 4) and 17\n#   unilaterally (Fig. 1e, 1j; Supplementary Fig. 2 shows 15). Measured variables are per-pixel\n#   pRF azimuth, elevation, FWHM size and model correlation; visual areas from field sign.\n# - Laminar electrophysiology (32-channel NeuroNexus probe) in V1 of 28 awake mice (17 of the\n#   unilaterally imaged ones plus 11 others), 89 penetrations, 1794 recording sites,\n#   multi-unit activity to sparse noise; per-site Gaussian RF centre and FWHM, r2 and BVI,\n#   and cortical layer (superficial, layer 4, deep).\n# - Two-photon imaging of layer 2 of V1 in three Thy1-GCaMP6f mice (M1 to M3) tiling most of\n#   V1, sparse noise; single-cell ROIs with RF fits and cortical positions, and RF maps from\n#   smoothed raw images (cells plus neuropil). Two-photon imaging of five higher visual areas\n#   (LM, AL, RL, AM, PM) in five mice.\n# - A go/no-go grating detection task in four mice (five trained, one excluded) at six\n#   positions and spatial frequencies 0.25 to 0.75 cycles/deg.\n# - Head and eye tracking in four freely moving C57Bl/6J mice in open field (43 recordings),\n#   social interaction (10), object tracking (38) and head-fixed (29) conditions, with IMU\n#   head pitch and roll, and top-view tracking in the object-tracking chamber.\n# The dataset's title and description name the wide-field pRF maps, the laminar\n# electrophysiology, the V1 two-photon tiling and the higher-area two-photon data. They do not\n# mention the behavioural acuity task or the eye tracking in freely moving mice, which the\n# Data Availability statement nonetheless places at the same DOI (\"All data\"); whether the\n# dataset holds them is the author's to find.\n#\n# Shared definitions, from the Methods (Wide-field pRF analysis, equation 7). The focea is\n# [azimuth 0 deg, elevation 20 deg]. r-eccentricity is\n# arctan(sqrt(tan(da)^2 + tan(de)^2 / cos(da)^2)), with da the pRF azimuth minus 0 and de the\n# elevation minus 20 deg (the text layer garbles the fraction; this is its reading, and the\n# author is to check it against the PDF). RF and pRF sizes are FWHM in degrees.\nschema_version: 2\npaper: doi:10.2139/ssrn.3441090\nclaims:\n- id: fig1b-prf-model-fit\n  statement: The Gaussian pRF model fits the wide-field responses to the 31 bar stimuli well;\n    for an example pixel the correlation between model and data is 0.99.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1; Figure 1b\n  quote: The pRF model provided an excellent fit to the average calcium signals obtained in\n    response to checkerboard mapping stimuli (Fig. 1b)\n  statistics:\n  - test: Pearson's correlation, H0 r = 0, two-tailed\n    statistic: r = 0.99\n    p: 0.001\n    p_relation: \"<\"\n    n: 31 bar stimuli, one example pixel\n  expected:\n  - quantity: Pearson's r between model and data, best example pixel\n    value: 0.99\n    tolerance: 0.099\n  criterion: The pRF fit as in the Methods (Wide-field pRF analysis) and the linked\n    pRF_examplecode.m. Gaussians with centres from -90 to 90 deg azimuth and -60 to 60 deg\n    elevation at 2 deg spacing and FWHM 20 to 120 deg in 2 deg steps, kept when the centre lies\n    in the stimulated region; predicted responses as the sum of Gaussian times bar aperture;\n    gain by regression without constant, negative gains excluded (code); least squared error\n    wins; fit quality as Pearson's r over the 31 responses. Which pixel is \"the example\" is not\n    fixed; the code plots the pixel of highest r. Reproduced when the highest-r V1 pixel of\n    some session has r of at least 0.891 and the median r of V1 pixels above the 0.75 map\n    threshold is reported.\n- id: fig1d-prf-size-range\n  statement: Wide-field pRF sizes range from about 40 deg to over 100 deg FWHM, much larger\n    than single-cell RFs.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1; Figure 1d\n  quote: The maps of pRF size (Fig. 1d) revealed pRFs with sizes of approximately 40° to over\n    100° of visual angle\n  expected:\n  - quantity: smallest pRF sizes (FWHM)\n    value: 40\n    tolerance: 4\n    unit: deg\n  - quantity: largest pRF sizes (FWHM), at least\n    value: 100\n    tolerance: 10\n    unit: deg\n  criterion: Pixels thresholded at Pearson's r 0.75 (Methods), per hemisphere. \"Approximately\n    40 to over 100\" is read as the range of the map, which the paper does not define by a\n    percentile. Readings named here are (a) the 1st and 99th percentile and (b) the 5th and\n    95th percentile of pRF size over thresholded pixels pooled across mice. Reproduced when,\n    under one reading, the low end is within 36 to 44 deg and the high end exceeds 90 deg.\n- id: fig1d-small-prf-region\n  statement: The pRF size maps show an organized gradient, with a distinct region of small\n    pRFs centred on the lateral border of V1 and extending into LM, AL and RL, in the cortex\n    representing the binocular zone in front of the mouse; it was seen in both hemispheres of\n    all imaged mice.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1; Figure 1d\n    and 1e legends\n  quote: A distinct region with smaller pRF sizes was surrounded by regions preferring larger\n    sizes (Fig. 1d). The region with small pRF sizes was centered on the lateral border of the\n    primary visual cortex (V1), but extended into neighboring areas including LM, AL, and RL\n  criterion: Per hemisphere, on the pRF size map thresholded at r 0.75 with area borders from\n    field sign (Methods, Field-sign analysis; threshold t = 0.3), the location of the\n    smallest-pRF region. The paper defines the region only visually; it is taken here as the\n    pixels in the lowest decile of pRF size within the hemisphere's thresholded map. Reproduced\n    when, in at least 90% of hemispheres, the centroid of that region lies within V1 or within\n    0.5 mm of V1's lateral border, and the region includes pixels of LM, AL or RL. The\n    decile and the 0.5 mm are choices of this file, not of the paper, and the author shows the\n    maps.\n- id: fig1fg-smallest-at-focea\n  statement: When V1 pRF sizes are binned by azimuth and elevation, pRFs are smallest at\n    azimuth 0 deg (straight ahead) and elevation 20 deg, and grow with distance from that\n    point (the focea).\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1; Figure 1f\n    and 1g\n  quote: pRFs were smallest at azimuths of 0° (i.e., directly in front of the mouse) and at an\n    elevation of 20° above the horizontal plane (Fig. 1f)\n  expected:\n  - quantity: azimuth of smallest binned pRF size\n    value: 0\n    tolerance: 10\n    unit: deg\n  - quantity: elevation of smallest binned pRF size\n    value: 20\n    tolerance: 10\n    unit: deg\n  criterion: V1 pixels of the 22 bilaterally imaged hemispheres (11 mice), thresholded at r\n    0.75, binned by azimuth and by elevation and pRF size averaged per bin, then averaged\n    across mice (Results paragraph 1; Fig. 1f legend). The bin width is not given for Fig. 1f;\n    the readings are 5 deg (the bin of Fig. 2c) and 10 deg. Tolerance of one 10 deg bin, as\n    the reported location is a bin and 10% of zero is undefined. Reproduced when, under one\n    reading, the azimuth bin of smallest mean size and the elevation bin of smallest mean\n    size are each within tolerance.\n- id: fig1hi-prf-size-linear-in-r-eccentricity\n  statement: pRF size in V1 is linearly related to r-eccentricity, the distance from the\n    focea; the linear model fits well (r2 above 0.9 in left and right V1) with an average slope\n    of 0.78 deg of pRF size per deg across 22 hemispheres.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1; Figure 1h\n    and 1i\n  quote: The surface was well-fit (r2 > 0.9 for left and right hemispheres of V1) by a linear\n    model (see Methods) in which the pRF size was proportional to the distance to the focea ...\n    with an average slope of 0.78\n  statistics:\n  - about: example hemisphere, slope against zero (Fig. 1h)\n    test: linear regression, H0 beta = 0, two-tailed\n    statistic: beta = 0.82\n    p: 0.001\n    p_relation: \"<\"\n    n: one hemisphere\n  expected:\n  - quantity: mean slope of pRF size on r-eccentricity over hemispheres\n    value: 0.78\n    tolerance: 0.078\n  - quantity: r2 of the linear model, left and right V1, at least\n    value: 0.9\n    tolerance: 0.09\n  criterion: Per V1 hemisphere (r 0.75 threshold), the model pRF FWHM = G * r-eccentricity + c\n    of Methods equation 6, G and c by Nelder-Mead minimisation (fminsearch) of squared errors\n    weighted by 1 / r-eccentricity (Methods). The mean of G over the 22 hemispheres must lie\n    within tolerance. Where the r2 is computed is open, and the readings are (a) on the binned\n    azimuth by elevation surface of Fig. 1g, averaged across mice, for left and for right V1;\n    (b) per pixel in each hemisphere, then averaged (Supplementary Fig. 3b gives 81% on\n    average for the focea model, which suggests reading (a) for the 0.9). Reproduced when the\n    slope is within tolerance and, under one reading, r2 exceeds 0.81 in both hemispheres;\n    partially reproduced when only the slope holds.\n- id: fig1-minimum-fit-location\n  statement: The minimum pRF size fits lie at azimuth -1 deg and elevation 20 deg in the left\n    hemisphere and at azimuth -1 deg and elevation 17 deg in the right.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1\n  quote: Minimum pRF size fits were obtained at [azimuth = −1°, elevation = 20°] in the left\n    hemisphere and [azimuth = −1°, elevation = 17°] in the right hemisphere\n  expected:\n  - quantity: left hemisphere, azimuth of minimum\n    value: -1\n    tolerance: 5\n    unit: deg\n  - quantity: left hemisphere, elevation of minimum\n    value: 20\n    tolerance: 5\n    unit: deg\n  - quantity: right hemisphere, azimuth of minimum\n    value: -1\n    tolerance: 5\n    unit: deg\n  - quantity: right hemisphere, elevation of minimum\n    value: 17\n    tolerance: 5\n    unit: deg\n  criterion: The Methods do not say how the minimum was fitted; equation 6 fixes the centre at\n    [0, 20]. Readings are (a) the model of equation 6 with the centre azimuth and elevation as\n    two more free parameters, fitted with the same weighted Nelder-Mead minimisation to the\n    pooled V1 pixels of each side; (b) the same per hemisphere, then the mean per side; (c) the\n    minimum of the across-mouse binned surface of Fig. 1g after linear interpolation.\n    Tolerance of 5 deg, as 10% of -1 deg is below the 2 deg grid of pRF centres; this is a\n    choice of this file. Reproduced when all four values are within tolerance under one\n    reading.\n- id: figs3a-higher-areas-larger-same-centre\n  statement: In LM, RL and PM, pRFs are larger than in V1, but the relationship of pRF size to\n    azimuth and elevation is qualitatively similar and the smallest pRFs are still centred\n    near [0, 20] deg.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1;\n    Supplementary Fig. 3a\n  quote: pRF sizes were larger in LM, RL, and PM than in V1, but the smallest pRFs were still\n    centered on approximately [0°, 20°]\n  criterion: Bilateral mice, areas from field sign (Methods). Per area, the mean pRF size over\n    thresholded pixels pooled per hemisphere, and the binned azimuth and elevation profiles\n    with the bin readings of fig1fg-smallest-at-focea. No test is reported. Reproduced when the\n    mean pRF size of each of LM, RL and PM exceeds that of V1 in a majority of hemispheres\n    (one-sided paired Wilcoxon signed-rank over hemispheres, p < 0.05, a choice of this file)\n    and each area's smallest binned size lies within 10 deg of azimuth 0 and elevation 20.\n- id: fig1jk-cmf-vertical-meridian\n  statement: Cortical magnification is highest near the vertical meridian (azimuth 0 deg) and\n    raised in binocular regions (azimuth below 30 deg), but there is no increase in cortical\n    magnification at 20 deg elevation, where pRFs are smallest.\n  source: Results, Wide-field imaging reveals a region with small pRFs, paragraph 1; Figure 1j\n    and 1k\n  quote: the cortical magnification factor (CMF) was higher close to the vertical meridian\n    (azimuth = 0°) but we did not observe an increase in the cortical magnification at an\n    elevation of 20°, the locus of the smallest pRF size (Fig. 1j, k)\n  criterion: The Methods do not say how CMF (mm2 per deg2) is computed from the wide-field\n    maps. Readings are (a) the cortical area of a pixel divided by the visual-field area its\n    neighbourhood spans, from the determinant of the Jacobian of the azimuth and elevation\n    maps; (b) the area of cortex per 5 deg by 5 deg bin of visual space divided by 25. Per\n    hemisphere, CMF binned by azimuth and by elevation. Reproduced when, under one reading,\n    the mean CMF in bins with absolute azimuth below 30 deg exceeds that of bins above 30 deg\n    in a majority of the 22 hemispheres and the azimuth bin of greatest CMF lies within 15 deg\n    of 0, while the elevation bin of greatest CMF is not within 10 deg of 20 deg in the\n    across-mouse average. The thresholds besides 30 deg are choices of this file.\n- id: figs3b-binocularity-poor-predictor\n  statement: Distance from the focea explains pRF size better than binocularity; the focea\n    model explains on average 81% of the variance and a binocular-only model 37%, and adding\n    binocularity to r-eccentricity adds nothing (82%).\n  source: Supplementary Fig. 3b; Results, Wide-field imaging reveals a region with small pRFs,\n    paragraph 1\n  quote: The focea model explained, on average, 81% of the variance of pRF size and the\n    binocular model 37% (paired t-test, t21 = 14.7, p << 0.001). A full model containing both\n    r-eccentricity and binocularity did not explain more variance than the model based on\n    distance from the focea alone (mean explained variance = 82%, likelihood ratio test,\n    p>0.05)\n  statistics:\n  - about: focea model against binocular model, explained variance\n    test: paired t-test\n    statistic: t21 = 14.7\n    p: 0.001\n    p_relation: \"<\"\n    n: 22 hemispheres\n  - about: full model against focea model\n    test: likelihood ratio test\n    p: 0.05\n    p_relation: \">\"\n    n: 22 hemispheres\n  expected:\n  - quantity: mean r2, focea model\n    value: 0.81\n    tolerance: 0.081\n  - quantity: mean r2, binocular model\n    value: 0.37\n    tolerance: 0.037\n  - quantity: mean r2, full model\n    value: 0.82\n    tolerance: 0.082\n  criterion: Per hemisphere, regressions of pRF size on r-eccentricity, on a 0/1 binocular\n    predictor, and on both. Binocular is azimuth within 15 deg of 0, the boundary the paper\n    uses for two-photon data (Results, Two-photon imaging, paragraph 1); the wide-field\n    figure uses no explicit boundary, and the Fig. 1k legend's 30 deg is named as a second\n    reading. Whether the regressions are on pixels or on the binned surface is open, the\n    readings being per pixel and per azimuth by elevation bin. Reproduced when, under one\n    reading, the three means are within tolerance, the paired t-test over 22 hemispheres has\n    p < 0.001 with the focea model higher, and the likelihood ratio test of full against focea\n    model is not significant at 0.05 (judged per hemisphere, in a majority, as the paper\n    does not say how it pooled them).\n- id: figs4-not-due-to-morphing\n  statement: The small pRFs at the focea are not an artefact of the spherical stimulus\n    correction; rotating the mouse 16.6 deg relative to the screen does not shift the\n    relationship between azimuth and pRF size, and slope and intercept do not differ.\n  source: Supplementary Fig. 4; Results, Wide-field imaging reveals a region with small pRFs,\n    paragraph 1\n  quote: The observed data did not show this relationship and the two data sets were\n    statistically indistinguishable (t-test on beta slope and intercept, p > 0.05)\n  statistics:\n  - test: t-test on beta slope and intercept\n    p: 0.05\n    p_relation: \">\"\n  criterion: A claim of absence, judged on the paper's test. The rotated sessions against the\n    standard sessions of the same mice; per session, the linear fit of pRF size on\n    r-eccentricity (equation 6), and a t-test on slope and on intercept between the two sets.\n    Whether paired or unpaired is not stated; the paper names a t-test only, taken here as\n    two-sample. Reproduced when neither slope nor intercept differs at p < 0.05; not\n    reproduced when either does. The effect sizes and a paired variant are reported.\n- id: fig2c-ephys-weak-slope\n  statement: Multi-unit RF size in V1 rises only weakly with r-eccentricity, much more\n    shallowly than wide-field pRF size, though significantly (beta 0.038, r2 0.009, p < 0.001;\n    1794 sites in 89 penetrations in 28 mice).\n  source: Results, The size of the spiking receptive fields of cells varies weakly with\n    eccentricity, paragraph 1; Figure 2c\n  quote: 'The slope of the regression of RF size on r-eccentricity was considerably shallower\n    than in the wide-field data, though due to the large size of the dataset it was still\n    significantly greater than zero (linear regression: β = 0.038; r2 = 0.009, p < 0.001)'\n  statistics:\n  - test: linear regression, H0 beta = 0, two-tailed\n    statistic: beta = 0.038, r2 = 0.009\n    p: 0.001\n    p_relation: \"<\"\n    n: 1794 recording sites, 89 penetrations, 28 mice\n  expected:\n  - quantity: slope of RF size on r-eccentricity\n    value: 0.038\n    tolerance: 0.0038\n  - quantity: r2\n    value: 0.009\n    tolerance: 0.0009\n  criterion: Per site, MUA averaged 50 to 400 ms after onset per check, a 2D Gaussian fitted,\n    sites kept when r2 > 0.33 and BVI < 1 (Methods, Electrophysiology). Whether 1794 counts\n    sites before or after these exclusions is open; the layer counts of Fig. 2d sum to 1792\n    and the ANCOVA has 1786 error degrees of freedom, so the 1794 is read as the analysed\n    sites. Ordinary least squares of FWHM on r-eccentricity over sites. Reproduced when the\n    slope is positive with p < 0.001 and within tolerance; partially reproduced when the slope\n    is positive and significant but outside tolerance and below 0.2, still far shallower than\n    the wide-field slope.\n- id: fig2c-rf-size-below-30\n  statement: Despite the slight increase with eccentricity, the average multi-unit RF size at\n    the larger eccentricities stays below 30 deg, so it cannot account for the wide-field\n    increase.\n  source: Results, The size of the spiking receptive fields of cells varies weakly with\n    eccentricity, paragraph 1; Figure 2c\n  quote: the average RF size at the larger eccentricities remained below 30°\n  depends_on:\n  - fig2c-ephys-weak-slope\n  criterion: Sites as in fig2c-ephys-weak-slope, binned by r-eccentricity in 5 deg bins (the\n    bin size of the Fig. 2c legend). \"Larger eccentricities\" is not defined; the readings are\n    (a) every bin above 30 deg r-eccentricity holding at least 10 sites and (b) the largest\n    three such bins. Reproduced when, under one reading, every bin mean is below 30 deg.\n- id: fig2d-layers-similar-slopes\n  statement: The slope of RF size on r-eccentricity is significant within each laminar\n    compartment (superficial, layer 4, deep) and does not differ significantly among them.\n  source: Figure 2d; Results, The size of the spiking receptive fields of cells varies weakly\n    with eccentricity, paragraph 1\n  quote: The slope of the relationship between r-eccentricity and RF size was significant in\n    the individual layers. The slope did not differ significantly across laminar compartments\n    (ANCOVA, F2,1786 = 3, p = 0.05)\n  statistics:\n  - about: layer by eccentricity interaction\n    test: ANCOVA\n    statistic: F(2, 1786) = 3\n    p: 0.05\n  depends_on:\n  - fig2c-ephys-weak-slope\n  criterion: Sites as in fig2c-ephys-weak-slope with their layer assignment (from the current\n    source density, Methods). The figure prints per-layer n of 1003, 337 and 452, slopes of\n    0.032, 0.094 and 0.057 and p of 0.02, below 0.001 and below 0.001, but which layer each\n    belongs to cannot be read from the text layer; the author reads them off the figure. The\n    slope part is reproduced when each layer's slope is positive with p < 0.05. The absence of\n    a difference is judged on the paper's ANCOVA (RF size on r-eccentricity, layer and their\n    interaction); as the paper's p of 0.05 sits on the threshold, the interaction is taken as\n    not different when p >= 0.05 and the F and p are reported either way. Reproduced when both\n    parts hold.\n- id: figs5a-2p-cell-rf-size-flat\n  statement: In the V1 two-photon data there is no obvious relationship between the RF size of\n    individual cells and their RF azimuth, elevation or r-eccentricity.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraph 1;\n    Supplementary Fig. 5a\n  quote: There was no obvious relationship between the azimuth, elevation, or r-eccentricity of\n    the individual cells’ RF and the RF size (Supplementary Fig. 5)\n  criterion: Cells of the three V1 mice with r2 > 0.33, BVI < 1 and a positive visual response\n    (Methods, Two-photon imaging). The paper reports no test. Per mouse, regressions of RF\n    FWHM on azimuth, elevation and r-eccentricity. Reproduced when the r-eccentricity slope\n    is not consistently positive across mice (not significantly positive at p < 0.05 in all\n    three) and its absolute value is below 0.2, the scale the paper calls small (Fig. 4h,\n    single-cell squares); the 0.2 is a choice of this file.\n- id: fig4c-cmf-azimuth-elevation\n  statement: In V1 two-photon data, magnification along azimuth varies by a factor of two,\n    from about 0.01 mm/deg in the periphery to 0.02 to 0.03 mm/deg in the binocular zone,\n    while along elevation it is roughly constant at about 0.04 mm/deg.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraph 1;\n    Figure 4c\n  quote: Magnification in the azimuth direction varied by a factor of two from approximately\n    0.01 mm/deg in the periphery to 0.02–0.03 mm/deg in the binocular zone (Fig. 4c),\n    confirming the findings from the wide-field data (Fig. 1k). In the elevation direction, CMF\n    was relatively constant with a value of ~0.04 mm/deg\n  expected:\n  - quantity: azimuth CMF in the periphery\n    value: 0.01\n    tolerance: 0.001\n    unit: mm/deg\n  - quantity: azimuth CMF in the binocular zone, lower bound of range\n    value: 0.02\n    tolerance: 0.002\n    unit: mm/deg\n  - quantity: azimuth CMF in the binocular zone, upper bound of range\n    value: 0.03\n    tolerance: 0.003\n    unit: mm/deg\n  - quantity: elevation CMF\n    value: 0.04\n    tolerance: 0.004\n    unit: mm/deg\n  criterion: Methods, Measurement of cortical magnification factor and RF scatter. Cortical\n    axes rotated so azimuth runs along x and elevation along y; the foceal representation\n    found with 100 um windows as the point whose mean RF lies closest to [0, 20]; cell-body\n    position against RF azimuth (elevation) fitted by robust least-absolute-residual\n    nonlinear regression with equation 13, which the text layer garbles as x = e^(log(va)/b);\n    the author checks its form in the PDF, the reading here being x = exp(log(a v) / b). CMF\n    is the difference of the fitted function at 5 deg steps (-60 to 20 deg azimuth, -30 to 30\n    deg elevation) divided by 5. The rotation method is not stated (readings are the\n    principal axis of the azimuth gradient, or of the elevation gradient). Mean across the\n    three mice. Reproduced when the azimuth CMF beyond 30 deg from 0 is within 0.009 to 0.011,\n    the CMF within 15 deg of 0 lies within 0.018 to 0.033, and the elevation CMF lies within\n    0.036 to 0.044 over most evaluation points; partially reproduced when the azimuth CMF is at\n    least 1.5 times higher in the binocular zone than in the periphery but the values fall\n    outside these bounds.\n- id: fig4e-scatter-increases-with-eccentricity\n  statement: Scatter of V1 single-cell RF positions around the magnification fit increases\n    with r-eccentricity, significantly in each of the three mice, so visual space is better\n    organized at the focea.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraph 1;\n    Figure 4d and 4e\n  quote: In all three mice, there was a significant linear relationship between RF scatter and\n    eccentricity (Bootstrap test, see Methods, all mice p < 0.01, Fig. 4e)\n  statistics:\n  - test: bootstrap test, one-tailed\n    p: 0.01\n    p_relation: \"<\"\n    n: three mice, each tested separately\n  depends_on:\n  - fig4c-cmf-azimuth-elevation\n  criterion: Per mouse, residuals (mm) of cell-body cortical distance from the foceal\n    representation against the equation 13 fit on RF r-eccentricity; the interquartile range\n    of the residuals per bin; a linear regression of IQR on bin centre; significance as the\n    proportion of null slopes, from scrambling the order of the residuals, at least as large\n    as the observed slope (Methods). The binning is stated two ways, and both are readings\n    (a) ten non-overlapping bins of 10% of cells each, centred on their mean r-eccentricity\n    (Methods); (b) 10 deg sliding windows between 0 and 50 deg (Results; Fig. 4d legend), the\n    step of the slide not given (1 deg here). The number of null draws is not given; 10000 is\n    a standard choice. Reproduced when the slope is positive with p < 0.01 in all three mice\n    under one reading; partially reproduced when that holds in two.\n- id: binocular-scatter-no-difference\n  statement: RF scatter does not differ between the monocular (azimuth beyond 15 deg) and\n    binocular (within 15 deg) regions of V1.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraph 1\n  quote: However, the distribution of the residuals was very similar in both regions (bootstrap\n    test, all three mice p > 0.05, see Methods)\n  statistics:\n  - test: bootstrap test on the difference in residual standard deviation\n    p: 0.05\n    p_relation: \">\"\n    n: three mice, each tested separately\n  depends_on:\n  - fig4c-cmf-azimuth-elevation\n  criterion: A claim of absence, judged on the paper's test (Methods). Per mouse, cells split\n    at |azimuth| 15 deg; the standard deviation of the residuals from the equation 13 fit in\n    the monocular group minus that in the binocular group; p as the proportion of differences\n    from scrambling the residual order that exceed the observed one, one-sided. Which fit's\n    residuals is not stated; the readings are the azimuth fit and the eccentricity fit, and\n    the author takes the azimuth fit, as the split is on azimuth, with the other as variant.\n    Reproduced when p > 0.05 in all three mice; not reproduced when p < 0.05 in any. The\n    differences are reported.\n- id: fig4h-scatter-analysis-slope\n  statement: pRFs built from single-cell RFs within cortical windows grow linearly with\n    r-eccentricity, the slope steepening with window size, significant in all three mice at\n    400 um radius, reaching about 0.25, below the wide-field 0.78.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraphs 1\n    and 2; Figure 4f to 4h\n  quote: The slope of the relationship became steeper with larger analysis windows (p < 0.05\n    for all three mice at window sizes of 400 μm radius; Fig. 4h) ... the slope of the\n    regression reached a value of ~0.25 for a window radius of 400 μm\n  statistics:\n  - test: t-test on the regression slope, two-tailed\n    p: 0.05\n    p_relation: \"<\"\n    n: three mice, 400 um windows, each tested separately\n  expected:\n  - quantity: slope of pRF size on r-eccentricity, 400 um windows\n    value: 0.25\n    tolerance: 0.025\n  depends_on:\n  - figs5a-2p-cell-rf-size-flat\n  criterion: Methods, Two-photon pRF analysis. Reliable cells only; windows of radius 50, 100,\n    200 and 400 um centred on each cell ROI; a circle of diameter equal to each cell's FWHM\n    placed at its RF centre, the convex hull of the circles, pRF diameter = 2 sqrt(area / pi);\n    pRF size regressed on r-eccentricity with the number of cells and its square root as\n    co-regressors. Open, with readings named here, are (a) the r-eccentricity of a window's pRF\n    as the centroid of the convex hull, (b) the mean RF centre of its cells, (c) the RF centre\n    of the cell it is centred on; and the minimum number of cells per window, read as at\n    least 3 (the fewest that bound a hull with area) or at least 2. Whether 0.25 is the mean\n    over mice or the example mouse (the text cites Fig. 4d; the Fig. 4g example prints beta\n    0.21) is open, and the mean over the three mice is taken. Reproduced when, under one\n    reading, the slope at 400 um is positive with p < 0.05 in all three mice, the mean slope is\n    within tolerance, and the mean slope increases from 50 to 400 um; partially reproduced\n    when the significance and the steepening hold but the mean is out of tolerance.\n- id: fig4i-cell-number-not-related\n  statement: The number of cells in an analysis window is not related to r-eccentricity, so\n    cell number does not drive the pRF size relationship.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraph 1;\n    Figure 4i\n  quote: Furthermore, there was no significant relationship between cell number and\n    eccentricity (p > 0.05, linear regression) (Fig. 4i)\n  statistics:\n  - test: linear regression, two-tailed\n    p: 0.05\n    p_relation: \">\"\n  depends_on:\n  - fig4h-scatter-analysis-slope\n  criterion: A claim of absence, judged on the paper's test, a linear regression of cells per\n    window on the window's r-eccentricity. Windows of 400 um radius, the size Fig. 4f and 4i\n    show (up to about 150 cells), per mouse, with the r-eccentricity reading adopted in\n    fig4h-scatter-analysis-slope. Reproduced when p > 0.05 in each mouse; not reproduced when\n    p < 0.05 in any. The slopes are reported.\n- id: fig5c-raw-image-slope-approaches-widefield\n  statement: pRFs built from RFs of raw image pixels (cell bodies plus neuropil) grow with\n    r-eccentricity more steeply than those from cell bodies, approaching the wide-field slope\n    at 400 um windows.\n  source: Results, Two-photon imaging reveals lower scatter of RFs in the focea, paragraph 3;\n    Figure 5b and 5c\n  quote: The slope of the relationship was larger than that for the cell body data and\n    approached the slope values for the wide-field data at 400 μm window sizes (Fig. 5c)\n  statistics:\n  - test: t-test on the regression slope, two-tailed\n    p: 0.05\n    p_relation: \"<\"\n    n: three mice\n  depends_on:\n  - fig4h-scatter-analysis-slope\n  criterion: Methods, Two-photon pRF analysis. Raw images smoothed with a 77 by 77 pixel\n    sliding mean, downsampled eightfold, RFs fitted per pixel with the same reliability\n    criteria, maps stitched with linear interpolation; windows of 50 to 400 um kept when at\n    least 75% of pixels hold data; pRF as the convex hull as for cells; the fraction of pixels\n    with data as co-regressor. Window placement on the map (every pixel, or a grid) is not\n    stated, and both are readings. The Fig. 5e summary is the mean over three mice at 400 um.\n    \"Approached\" is not given a bound; it is read here as within 0.39 to 1.17 (half to one and\n    a half times the wide-field 0.78), a choice of this file. Reproduced when, under one\n    reading, the raw-image slope at 400 um exceeds the cell-body slope in each mouse and its\n    mean lies in that band.\n- id: fig5d-raw-intercept-matches-widefield\n  statement: The intercept of the raw-image regression, the expected pRF size at the focea,\n    approaches the minimum wide-field pRF sizes (about 40 to 50 deg) only at 200 to 400 um\n    window radius, and at 400 um pRF sizes are similar to the wide-field ones.\n  source: Figure 5d legend; Results, Two-photon imaging reveals lower scatter of RFs in the\n    focea, paragraph 3\n  quote: This approached the minimum values observed in the wide-field data (approximately\n    40–50°) only at window sizes of 200–400 μm radius\n  expected:\n  - quantity: raw-image intercept at 400 um, range\n    value: 45\n    tolerance: 9.5\n    unit: deg\n  depends_on:\n  - fig5c-raw-image-slope-approaches-widefield\n  criterion: The intercept of the regression of fig5c-raw-image-slope-approaches-widefield per\n    window size, mean over mice. The 40 to 50 deg range widened by 10% of each bound gives 36\n    to 55 deg. Reproduced when the mean intercept lies in 36 to 55 deg at 200 or 400 um and\n    below 36 deg at 50 and 100 um.\n- id: figs6-neuropil-scatter-steeper\n  statement: Neuropil RF maps are less scattered than single-cell maps, but their scatter\n    rises more steeply with r-eccentricity, which accounts for the steeper raw-image pRF slope.\n  source: Supplementary Fig. 6; Results, Two-photon imaging reveals lower scatter of RFs in the\n    focea, paragraph 3\n  quote: while the neuropil maps were generally less scattered than the single-cell maps, the\n    relationship between scatter and r-eccentricity was steeper than for single cells\n    (Supplementary Fig. 6)\n  depends_on:\n  - fig5c-raw-image-slope-approaches-widefield\n  criterion: Supplementary Fig. 6a. Windows of 400 um radius on the single-cell and the\n    neuropil (raw image) data; per window the mean Euclidean distance of each cell's or\n    pixel's RF centre from the aggregate RF centre; regressed on the aggregate's\n    r-eccentricity per mouse. The aggregate centre is not defined; readings are the mean of\n    the RF centres and the centroid of the convex hull. Reproduced when, under one reading,\n    the neuropil slope exceeds the cell slope in all three mice and the mean neuropil scatter\n    is below the mean cell scatter in each mouse. The paper's response to reviewers says the\n    neuropil slopes were more than double; that ratio is reported but not required, as it is\n    not in the article.\n- id: fig6c-higher-area-rf-size\n  statement: In higher visual areas LM and AL, single-cell RF size increases with\n    r-eccentricity (LM beta 0.18, p < 0.001; AL beta 0.24, p < 0.01), while RF size in RL, AM\n    and PM shows no significant relationship.\n  source: Results, Functional significance of the focea, paragraph 1; Figure 6b and 6c\n  quote: 'The size of the RFs in areas LM (Fig. 6b) and AL increased with r-eccentricity with\n    slope values similar to that obtained using the scatter analysis on cell bodies in V1\n    (Fig. 4g, h) (LM: β = 0.18, p < 0.001. AL: β = 0.24, p < 0.01). RF sizes in areas RL, AM,\n    and PM, however, did not exhibit a significant relationship with eccentricity (all p >\n    0.05)'\n  statistics:\n  - about: LM slope\n    test: linear regression, H0 beta = 0, two-tailed\n    statistic: beta = 0.18\n    p: 0.001\n    p_relation: \"<\"\n    n: 959 LM cells\n  - about: AL slope\n    test: linear regression, H0 beta = 0, two-tailed\n    statistic: beta = 0.24\n    p: 0.01\n    p_relation: \"<\"\n  - about: RL, AM and PM slopes\n    test: linear regression, H0 beta = 0, two-tailed\n    p: 0.05\n    p_relation: \">\"\n    n: 505 RL cells; AM and PM not given\n  expected:\n  - quantity: LM slope of RF size on r-eccentricity\n    value: 0.18\n    tolerance: 0.018\n  - quantity: AL slope of RF size on r-eccentricity\n    value: 0.24\n    tolerance: 0.024\n  criterion: Cells meeting the reliability criteria (Methods, Two-photon imaging) in each\n    higher area of the five mice, area assignment from the wide-field field-sign maps\n    (Methods). Per area, ordinary least squares of RF FWHM on r-eccentricity over cells pooled\n    across mice (LM n = 959 suggests pooling); a model with mouse as a covariate is a second\n    reading. Reproduced when LM and AL slopes are within tolerance with p below 0.001 and 0.01\n    respectively, and RL, AM and PM slopes each have p > 0.05 (the absence part on the paper's\n    test as written); partially reproduced when LM and AL are significantly positive but\n    outside tolerance, or when one of RL, AM, PM is significant.\n- id: fig7-acuity-higher-at-focea\n  statement: Spatial frequency thresholds range from 0.4 to 0.65 cycles/deg, differ across\n    location in all four mice, and are higher at the focea (mean 0.56) than at the\n    inferior-central location (mean 0.47), significantly in each mouse.\n  source: Results, Functional significance of the focea, paragraph 2; Figure 7b and 7c;\n    Supplementary Fig. 7\n  quote: The acuity was higher at the focea (mean threshold = 0.56 cycs/deg) than at the\n    inferior-central position (mean threshold = 0.47 cycs/deg)\n  statistics:\n  - about: threshold differs across location\n    test: likelihood ratio test\n    p: 0.01\n    p_relation: \"<\"\n    n: four mice, each tested separately\n  - about: focea against inferior location\n    test: likelihood ratio test, two-tailed\n    p: 0.01\n    p_relation: \"<\"\n    n: four mice, each tested separately\n  expected:\n  - quantity: mean threshold at the focea\n    value: 0.56\n    tolerance: 0.056\n    unit: cycles/deg\n  - quantity: mean threshold at the inferior-central location\n    value: 0.47\n    tolerance: 0.047\n    unit: cycles/deg\n  - quantity: range of thresholds, low bound\n    value: 0.4\n    tolerance: 0.04\n    unit: cycles/deg\n  - quantity: range of thresholds, high bound\n    value: 0.65\n    tolerance: 0.065\n    unit: cycles/deg\n  criterion: Methods, Visual detection experiment. Per mouse, a logistic function of hit rate\n    on spatial frequency fitted by maximum likelihood (Palamedes), guess rate fixed at the\n    false-alarm rate, lapse rate shared across positions, threshold as the inflexion point.\n    The test compares a full model (thresholds free per position, common slope) with a\n    restricted one (common threshold), LR = -2 (logL restricted - logL full) against chi-square\n    with 1 degree of freedom, as the Methods state; for the across-location test the readings\n    are 1 df as written and df equal to the number of positions minus 1. The four lateral\n    positions are pooled (Fig. 7 legend); readings for pooling are pooling their trials into\n    one condition or averaging four fitted thresholds. Which sessions are pooled and whether\n    the false-alarm rate is per session or per mouse are not stated (per mouse here). Fig. 7a\n    prints 0.56, 0.46 and 0.43 for focea, lateral and inferior, read as the example mouse.\n    Reproduced when the means are within tolerance, every threshold lies within 0.36 to 0.715,\n    and both tests give p < 0.01 in all four mice; partially reproduced when the focea is\n    higher than inferior in all four mice but a value or a test falls short.\n- id: fig7c-focea-above-lateral\n  statement: Foveal acuity at the focea is also higher than at the lateral locations in three\n    of the four mice, a result the authors treat with caution.\n  source: Results, Functional significance of the focea, paragraph 2; Figure 7c\n  quote: Foceal acuity was also higher than at the lateral locations in three out of four mice\n    (Fig. 7c)\n  depends_on:\n  - fig7-acuity-higher-at-focea\n  expected:\n  - quantity: mice with focea threshold above lateral threshold\n    value: 3\n    tolerance: 0\n  criterion: Thresholds as in fig7-acuity-higher-at-focea, with its readings for pooling the\n    lateral positions. Reproduced when the focea threshold exceeds the lateral one in exactly\n    three of four mice under one reading.\n- id: fig8b-focea-in-binocular-zone\n  statement: In freely moving mice the foceal projection stays near azimuth 0 and falls in the\n    binocular zone 99.5% of the time.\n  source: Results, Eye movements in freely moving mice hold the focea in front of the animal,\n    paragraph 2; Figure 8b\n  quote: The azimuth position of the foceal projection was largely confined to azimuths close\n    to zero and the foceal projection fell in the binocular zone of freely moving mice 99.5%\n    of the time (Fig. 8b)\n  expected:\n  - quantity: fraction of time the foceal projection is in the binocular zone\n    value: 99.5\n    tolerance: 0.5\n    unit: percent\n  criterion: Methods, Eye and head tracking. Per eye, the focea in eye coordinates from the\n    average head-fixed eye position and the eye geometry model (eye axes at 60 deg azimuth and\n    30 deg elevation), combined with tracked eye position, IMU pitch and roll, and torsion\n    0.325 times pitch. Binocular zone as the overlap of the two eyes' 180 deg visual fields\n    (Fig. 8b legend). Which frames form the denominator is open, and the readings are (a) the\n    example mouse in the open field (Fig. 8b); (b) all mice and freely moving conditions\n    pooled; (c) the mean over mice. Tolerance 0.5 percentage points, as 10% of 99.5 would\n    allow values above 100 and lose meaning; this is a choice of this file. Reproduced when,\n    under one reading, the fraction is at least 99.0%.\n- id: fig8d-focea-elevation-stabilized\n  statement: Compensatory eye movements with torsion hold the foceal projection at about 10 to\n    20 deg elevation in all freely moving contexts (16.3, 15.9 and 17.0 deg in open field,\n    social interaction and object tracking); with the eyes fixed in the head it would lie\n    near 0 deg (0.8, 0.8, 0.3 deg), a significant difference in each context.\n  source: Results, Eye movements in freely moving mice hold the focea in front of the animal,\n    paragraphs 2 and 3; Figure 8c and 8d; Methods, Eye and head tracking in freely moving mice\n  quote: The fixed foceal projection had a different position than the unfixed projection in\n    all three behavior types (paired t-test, all p < 0.001)\n  statistics:\n  - test: paired t-test\n    p: 0.001\n    p_relation: \"<\"\n    n: four mice, three behaviour types tested separately\n  expected:\n  - quantity: focea elevation, open field\n    value: 16.3\n    tolerance: 2.6\n    unit: deg\n  - quantity: focea elevation, social interaction\n    value: 15.9\n    tolerance: 2.4\n    unit: deg\n  - quantity: focea elevation, object tracking\n    value: 17.0\n    tolerance: 3.2\n    unit: deg\n  - quantity: fixed-in-head elevation, open field\n    value: 0.8\n    tolerance: 0.8\n    unit: deg\n  - quantity: fixed-in-head elevation, social interaction\n    value: 0.8\n    tolerance: 0.8\n    unit: deg\n  - quantity: fixed-in-head elevation, object tracking\n    value: 0.3\n    tolerance: 1.3\n    unit: deg\n  criterion: Tolerances are the SEM the Methods give (Fig. 8d legend, mean and SEM across eyes\n    and mice). Focea directions as in fig8b-focea-in-binocular-zone, binned on a 1 deg\n    spherical grid (sphere 10 cm, vector 15 cm from the eye centre), elevation as the\n    circular mean of the marginal over azimuth (CircStat), after stratified sampling of pitch\n    and roll in 5 deg bins to equal frequencies across conditions (Methods). The random subset\n    of the stratification is a seed, a standard choice that should not change the outcome.\n    The control assumes the eyes fixed at their head-fixed average. What the paired t-test\n    pairs is open; readings are (a) eyes of all mice (8), (b) mice with eyes averaged (4),\n    (c) recordings. Reproduced when all six means are within tolerance and the paired test\n    gives p < 0.001 in each context under one reading; partially reproduced when the focea\n    means lie within 10 to 20 deg and the control means below 5 deg but a test or tolerance\n    fails.\n- id: fig8d-focea-elevation-less-variable\n  statement: Without compensatory eye movements, the elevation of the foceal projection would\n    vary considerably more, significantly in each behaviour type.\n  source: Results, Eye movements in freely moving mice hold the focea in front of the animal,\n    paragraph 3; Figure 8d bottom\n  quote: its variation was considerably larger than if the compensatory eye movements were\n    taken into account (Fig. 8d) (paired t-test, p < 0.001 for all three behavior types)\n  statistics:\n  - test: paired t-test\n    p: 0.001\n    p_relation: \"<\"\n    n: four mice, three behaviour types tested separately\n  depends_on:\n  - fig8d-focea-elevation-stabilized\n  criterion: Circular standard deviation of the elevation marginal (CircStat), focea against\n    fixed-in-head control, per context, with the pairing readings of\n    fig8d-focea-elevation-stabilized. Reproduced when the control SD exceeds the focea SD in\n    each context with paired p < 0.001 under one reading.\n- id: figs8-torsion-gain\n  statement: Eye torsion in head-fixed, passively tilted mice is roughly linear in head pitch,\n    with a gain of about 0.325 (correlations -0.48 and -0.53 in two mice), and changing the\n    gain by 33% changes the focea elevation by about 10%.\n  source: Methods, Eye and head tracking in freely moving mice, paragraphs 2 and 4;\n    Supplementary Fig. 8a and 8d\n  quote: we found that torsion in mice was approximately linearly related to head pitch with a\n    value of around 0.325 (Supplementary Fig. 8a) ... a change in torsion gain of 33% resulted\n    in a 10% change in focea elevation (Supplemental Fig. 8d)\n  statistics:\n  - about: mouse 1, torsion against pitch\n    test: Pearson correlation of raw data\n    statistic: r = -0.48\n    n: right eye of mouse 1\n    ci:\n      low: -0.48\n      high: -0.48\n  expected:\n  - quantity: torsion gain, magnitude\n    value: 0.325\n    tolerance: 0.0325\n  - quantity: Pearson r, mouse 1\n    value: -0.48\n    tolerance: 0.048\n  - quantity: Pearson r, mouse 2\n    value: -0.53\n    tolerance: 0.053\n  - quantity: change in focea elevation for a 33% change in gain\n    value: 10\n    tolerance: 1\n    unit: percent\n  criterion: Torsion against head pitch from the two passively tilted mice (right eye), a\n    linear fit; whether 0.325 is the mean of the two slopes or the slope of pooled data is\n    open, and both are readings. The 10% from rerunning fig8d-focea-elevation-stabilized with\n    gains 0.217 and 0.433, as the mean relative change over contexts. Reproduced when the gain\n    under one reading and both r values are within tolerance and the elevation change is\n    within tolerance.\n- id: fig8e-foe-near-focea\n  statement: During forward locomotion the focus of expansion of optic flow lies close to the\n    foceal projection of both eyes, and flow magnitude increases with r-eccentricity in all\n    four mice.\n  source: Results, Eye movements in freely moving mice hold the focea in front of the animal,\n    paragraph 4; Figure 8e; Supplementary Fig. 8e\n  quote: The FOE was close to the foceal projection of both eyes (Fig. 8e) and the magnitude of\n    optic flow increased with r-eccentricity in all four mice (p < 0.001, Wald test)\n  statistics:\n  - about: flow magnitude against r-eccentricity\n    test: Wald test\n    p: 0.001\n    p_relation: \"<\"\n    n: four mice, each tested separately\n  criterion: Methods, optical flow. Object-tracking task; frames with body speed > 10 cm/s and\n    absolute head minus body velocity < 1 cm/s; a 10 deg grid around each eye's mean focea\n    (plus or minus 50 deg azimuth, 40 deg elevation) projected into the chamber model; flow as\n    the change in azimuth and elevation of each grid ray's wall intersection between frames,\n    circular mean per grid point per mouse. The FOE is not defined operationally; it is read\n    here as the grid point of least mean flow magnitude, and \"close\" as within 20 deg (two grid\n    steps) of the focea, a choice of this file. The regression behind the Wald test is not\n    stated; readings are (a) mean flow magnitude per grid point on the point's r-eccentricity,\n    per mouse; (b) per frame and grid point flow magnitude on r-eccentricity, per mouse.\n    Reproduced when, under one reading, the slope is positive with p < 0.001 in all four mice\n    and the FOE lies within 20 deg of the focea for both eyes in the across-mouse field.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "  statistics:\n  - about: mouse 1, torsion against pitch\n    test: Pearson correlation of raw data\n    statistic: r = -0.48\n    n: right eye of mouse 1\n    ci:\n      low: -0.48\n      high: -0.48\n  expected:\n  - quantity: torsion gain, magnitude",
 "new_string": "  expected:\n  - quantity: torsion gain, magnitude"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/beest-2019.yaml",
 "old_string": "  statement: Foveal acuity at the focea is also higher",
 "new_string": "  statement: Acuity at the focea is also higher"
}
```

```
The file claims/beest-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/beest-2019.yaml paper/10.2139-ssrn.3441090.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='claims/beest-2019.yaml'
s=open(p).read()
a="""  quote: In all three mice, there was a significant linear relationship between RF scatter and
    eccentricity (Bootstrap test, see Methods, all mice p < 0.01, Fig. 4e)"""
b="""  quote: 'In all three mice, there was a significant linear relationship between RF scatter and
    eccentricity (Bootstrap test, see Methods, all mice: p < 0.01, Fig. 4e)'"""
assert a in s; s=s.replace(a,b)
a="""  quote: while the neuropil maps were generally less scattered than the single-cell maps, the
    relationship"""
b="""  quote: while the neuropil maps were generally less scattered than the single-cell ... maps, the
    relationship"""
assert a in s; s=s.replace(a,b)
a="""  quote: The fixed foceal projection"""
b="""  quote: The ... fixed foceal projection"""
assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/beest-2019.yaml paper/10.2139-ssrn.3441090.txt; grep -n "—\|rather" claims/beest-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml;d=yaml.safe_load(open('claims/beest-2019.yaml'))
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum(len(x.get('statistics',[])) for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
"; git status --short
```

```
30 30 16 20 30 16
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
?? claims/beest-2019.yaml
?? scripts
```

**Agent**

I wrote `claims/beest-2019.yaml`. The quote checker reports 30 claims, 30 quotes, 20 statistical values and 0 problems. Nothing is committed.

**Text read.** The registry names the SSRN preprint ("A Fovea-Like Representation of Space in Mouse Visual Cortex"). The text under `paper/` is its version of record instead: Nature Communications 12:4029 (2021), "Mouse visual cortex contains a region of enhanced spatial resolution". It has the main text, Methods, Supplementary Information (Supp. Figs 1 to 8), the peer review file and the reporting summary. All claims come from that version.

**Code read.** github.com/fattsmellf/Focea-pRF-Fits at commit af76819, which only covers the wide-field pRF fit for one example session. It settles two details: Gaussians with a negative gain are excluded, and fit quality is Pearson's r. The rest of the analysis code is deposited among the dataset's own files on EBRAINS, so I did not read it.

**Counts.**
- 30 claims, all with quotes.
- 16 claims record statistics (20 entries).
- 16 have expected values.
- All 30 have a criterion.
- 5 are claims of absence, each judged on the paper's own test: stimulus-morphing control, binocular against monocular scatter, cell number against eccentricity, RL/AM/PM slopes, and the layer ANCOVA.

**Details the paper leaves open, with the readings named:**
- **Fig 1f bin width:** 5° (the bin Fig 2c uses) or 10°.
- **Where r² > 0.9 is computed:** on the binned surface or per pixel. Supp. Fig 3b's 81% per hemisphere favours the binned surface.
- **How the minimum-size location was fitted:** focea centre as free parameters on pooled pixels, per hemisphere then averaged, or the minimum of the interpolated surface.
- **Wide-field CMF method:** Jacobian of the maps, or cortical area per visual-field bin.
- **Binocular boundary in Supp. Fig 3b:** 15° or 30°. Also whether the regressions are per pixel or per bin.
- **Scatter binning:** the Methods say ten 10%-of-cells bins, while the Results and legend say 10° sliding windows. Both are named.
- **Equation 13:** the text layer garbles it; the reading is x = exp(log(a·v)/b), and the author should check it in the PDF.
- **r-eccentricity of a window's pRF:** hull centroid, mean RF centre, or the centre cell's RF. Also the minimum cells per window (3 or 2), and whether 0.25 is the mean over mice or the example mouse.
- **Raw-image window placement:** every pixel or a grid.
- **Higher-area regressions:** cells pooled across mice, or with mouse as a covariate.
- **Behaviour:**
  - The across-location test: 1 degree of freedom as the Methods state, or positions minus 1.
  - Pooling the four lateral positions: pool their trials, or average four fitted thresholds.
  - Fig 7a prints 0.43 for the inferior location against the text's mean of 0.47; I read the figure value as the example mouse.
- **Eye tracking:**
  - The denominator for the 99.5% figure: example mouse, all mice pooled, or mean over mice.
  - What the paired t-tests pair: eyes, mice, or recordings.
  - The torsion gain: mean of two slopes or one pooled fit.
  - The FOE definition and the regression behind the Wald test.

Choices that cannot change an outcome are flagged as standard choices: the null-draw count and the stratification seed. A few thresholds were set by me because the paper gives none, and each criterion says so: "approached", "close", and the bounds of the small-pRF region.

**Missing or unreadable:**
- The PDF could not be rendered (pdftoppm is not installed). So the layer assignment of the Fig 2d per-layer slopes (n = 1003/337/452, β = 0.032/0.094/0.057) is left for the author to read off the figure.
- AL, AM and PM cell counts are not given in the paper.
- The dataset description covers the wide-field, electrophysiology and two-photon data, but not the acuity task or the freely-moving eye tracking. The Data Availability statement places "All data" at this DOI anyway, so I left those claims on the default (`data: dataset`) for the author to check.

## End of run

24 turns, 5 minutes, $1.98 at API prices, result: success.
