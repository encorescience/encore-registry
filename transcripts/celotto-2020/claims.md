# celotto-2020 · claims · run 49952870055

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-mps3010014.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-mps3010014.txt",
 "offset": 252
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -200; ls papers/datasets/ | grep -i celotto; cat papers/datasets/celotto-2020.yaml 2>/dev/null; ls tools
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
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ril "qfzk" --include=*.yaml --include=*.json --include=*.md . | grep -v "^./claims" | head; grep -n "http" paper/10.3390-mps3010014.txt | grep -iv "lens\|jax\|scikit\|scipy\|mathworks\|humanbrain" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    if 'qfzk' in json.dumps(t).lower(): print(json.dumps(t,indent=1)[:3000])
E
cat papers/match/ebrains-qfzk-fxs.yaml | head -40
```

```
{
 "id": "qfzk-fxs",
 "kg_id": "28e65cf1-ce13-4c12-92dc-743b0cb66862",
 "name": "Study of Slow Waves (SWs) propagation through wide-field calcium imaging of the right cortical hemisphere of GCaMP6f mice",
 "url": "https://search.kg.ebrains.eu/instances/28e65cf1-ce13-4c12-92dc-743b0cb66862",
 "doi": "10.25493/QFZK-FXS",
 "published_version": "v2",
 "latest": true,
 "versions": [
  "10.25493/QFZK-FXS",
  "10.25493/3E6Y-E8G"
 ],
 "released": "2021-11-25",
 "license": "Creative Commons Attribution Non Commercial No Derivatives 4.0 International",
 "description": "Slow waves (SWs) are spatio-temporal patterns of cortical activity that occur both during natural sleep and anesthesia and are preserved across species. Even though electrophysiological recordings have been largely used to characterize brain states, they are limited in spatial resolution and cannot target specific neuronal populations. Recently, large-scale optical imaging techniques coupled with functional indicators overcame these restrictions and will give new important insight on the SW phenomenon. Here we combined wide-field fluorescence microscopy and a transgenic mouse model expressing a calcium indicator (GCaMP6f) in excitatory neurons to study and model SW propagation. This dataset is used in the analytical workflow [\"Slow Wave Analysis Pipeline (SWAP)\"](https://wiki.ebrains.eu/bin/view/Collabs/slow-wave-analysis-pipeline).",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000036_m-SWA-WF-wide-regions-v2_pub/m-SWA-WF-wide-regions/DataDescriptor-v2 m_SWA-WF_wide_regions.pdf",
 "asset_count": 23,
 "size_gb": 0.2768,
 "data_standards": [
  "Excel",
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "kind:\|data: \|deviation\|open" claims/fouke-2025.yaml | head -30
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

[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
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
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:12000])"
```

```
`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
      "type": "string",
      "minLength": 1
     },
     "datasets": {
      "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
      "type": "array",
      "items": {
       "type": "string"
      },
      "minItems": 1
     }
    },
    "allOf": [
     {
      "not": {
       "required": [
        "quote",
        "inferred"
       ]
[... 186 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/celotto-2020.yaml",
 "content": "# Claims for Celotto, De Luca, Muratore et al. (2020), \"Analysis and Model of Cortical Slow\n# Waves Acquired with Optical Techniques\", Methods and Protocols 3(1) 14, doi:10.3390/mps3010014,\n# tested on EBRAINS:QFZK-FXS.\n#\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-17, protocol as stated in docs/protocol.md (version pilot-20). The reader has not seen\n# the dataset's data.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC7189682, JATS\n# flattened to paper/10.3390-mps3010014.txt). The paper has no supplement. No PDF was\n# available. The flattened text lacks the displayed equations 4 to 6 (the lognormal response\n# function, the rise-time condition on its mode, and the kernel with t_step); everything else,\n# including Table 1, is legible. The paper links no code: CaImanSWAP is described as released but\n# no repository is given, and WaveHunt is a MATLAB pipeline cited to its reference 29 without a\n# link. So no code was read, and every method below comes from the text.\n#\n# Data the paper used (Section 2.1). Two Thy1-GCaMP6f mice (C57BL/6J-Tg(Thy1GCaMP6f)GP5.17Dkim/J),\n# named Keta1 and Keta2, under ketamine (100 mg/kg) and xylazine (10 mg/kg), imaged by wide-field\n# fluorescence through the skull over one hemisphere right after surgery. Each mouse has eight\n# sets of 1000 frames of 100 x 100 pixels at 25 Hz (40 s per set, about 5 min per mouse); a pixel\n# is 50 um x 50 um and an image covers 5 mm x 5 mm. The measured variable is the GCaMP6f\n# fluorescence per pixel. The paper says the right hemisphere was exposed (Surgery) and that the\n# left hemisphere is visible in every image (Section 2.1, last paragraph); the dataset's title says\n# right hemisphere. The archive describes two folders, GCaMP6f_Ketamine I and II, which the\n# author is to match to Keta1 and Keta2. The paper does not say which of the eight sets its\n# single-set figures (Figures 5, 6, 7 to 10, 17, 18) show.\n#\n# Pipeline shared by the claims (Section 2.2 and Section 3.1 unless stated).\n#  1. Crop each set to the hemisphere and mask the black background, the mask edge found with\n#     skimage.measure.find_contours, pixels outside set to NaN; the same mask for all frames of a\n#     set. This step is manual in the paper.\n#  2. Subtract each pixel's mean over the set; average 2 x 2 blocks into macro-pixels (100 um).\n#  3. Spectrum: real Fourier transform per macro-pixel, averaged over macro-pixels per set.\n#  4. Band-pass 0.5 to 3 Hz with a sixth-order Butterworth filter from scipy. The Discussion says\n#     the Butterworth filter used introduces phase distortion and names bidirectional filtering as\n#     a possible improvement, so the paper's filter is a single forward pass.\n#  5. Normalize each macro-pixel by its maximum (F/Fmax).\n#  6. Minima: a frame lower than the frames before and after it. A parabola is fitted to the five\n#     frames centred on each minimum; its vertex time is the transition time and its quadratic\n#     coefficient is the excitability (unit t^-2 F/Fmax).\n#  7. WaveHunt splits transition times into waves. An initial maximum time lag between\n#     transitions of one wave is reduced by 25% per iteration until no wave contains a pixel twice\n#     (unicity); only waves recruiting at least 75% of the pixels are kept (global waves).\n#  8. Origin points: the first N = 30 pixels of each wave. Velocity: per pixel 1/|grad T| with\n#     central differences over the four neighbours at spacing d, only pixels with four valid\n#     neighbours, averaged per wave; a histogram over waves.\n#\n# Details the paper leaves open, with the readings it allows. The criteria refer to them by\n# number.\n#  O1 Filter order. \"6° order\" (Section 2.2) and \"6th order\" (Section 3.1). Readings (a)\n#     scipy.signal.butter with N = 6 and btype band (a band-pass of order 12), (b) N = 3 (a\n#     band-pass of order 6). Single forward pass in both; a zero-phase pass is a variant.\n#  O2 Normalization order. Section 2.2 normalizes after the filter; Section 3.1 normalizes\n#     before the spectrum and the filter. Readings (a) after, (b) before. Transition times do not\n#     depend on it; excitability values do.\n#  O3 Spectrum measure. \"mean of single pixels' RFT\". Readings (a) mean of the magnitude, (b)\n#     mean of the power. The peak frequency hardly depends on it.\n#  O4 Mask and macro-pixels. The contour level and crop are not given. A mask covering the visible\n#     cortex is the standard choice; Figure 5 gives counts for one set (5564 of 8000 pixels, 1391\n#     macro-pixels). For blocks that straddle the mask edge, readings (a) the mean of the\n#     non-NaN pixels, (b) only blocks with four valid pixels.\n#  O5 WaveHunt. The initial time lag is not given and the code is not linked. Readings (a) the\n#     wave period at the spectral peak (about 0.55 s), (b) 1 s, (c) the longest interval the\n#     0.5 Hz low cut allows (2 s). The 75% is read as 75% of the set's valid macro-pixels.\n#  O6 Velocity. d is the macro-pixel spacing, 100 um (Section 2.2 prints \"100 μs\", read as um).\n#     Pixels with zero gradient (infinite speed) are not mentioned; readings (a) left out, (b)\n#     waves with any such pixel left out. Waves are pooled over the eight sets of a mouse\n#     (reading a) or the mean over per-set means is taken (reading b). The \"±\" is read as the SD\n#     over waves.\n#  O7 Excitability scale. The printed means are 1.0 ± 0.6 × 10^-3 s^-2 (Keta1) and 1.5 ± 0.5 ×\n#     10^2 s^-2 (Keta2), called compatible, and the histograms are said to centre \"close to the\n#     unit\". The exponents cannot both be right. Readings (a) as printed; (b) both share one\n#     power of ten, with time in s, in frames (40 ms) or in ms, and with O2 (a) or (b). The\n#     histogram is over all minima (Section 2.2 says it can be built before WaveHunt; reading a)\n#     or over minima in global waves (reading b).\n#  O8 Orientation. Anterior, posterior and the named areas come from the atlas overlay of Figure\n#     1; the file orientation is for the author to establish from the data's documentation.\n#  O9 Toy Model (Section 2.3, Table 1). Equations 4 to 6 are missing from the text read. The\n#     kernel is read as a lognormal density in t/t_step with mu = 2.2 and sigma = 0.91, whose\n#     mode exp(mu - sigma^2) is about 3.9 steps (158 ms), inside the 150 to 200 ms rise time the\n#     paper requires; Figure 11 uses mu = 2.5 and sigma = 0.5, shown as a variant. The Down\n#     firing rate is not given, only the ratio Up/Down = 5; readings (a) 1 spike per neuron per\n#     second Down, (b) 5 spikes per second Down. Neurons per pixel are drawn from N(10, 2). A\n#     pixel is set Up at each experimental transition time and its neurons stay Up for 200 ms.\n#     The first second is discarded, the mean subtracted and the signal normalized to its\n#     maximum. The kernel length is not given; it decays to about zero after 1 s, so 2 s is the\n#     standard choice. The random seed is a standard choice; several seeds are run and reported.\n#     The set simulated is one 40 s set of Keta2 (Figure 17b is Figure 12b, of Keta2); which set\n#     is open, so all eight are run.\n#\n# No claim uses outside data. The literature speeds the paper compares with (its reference 31)\n# are not data of this paper and are not tested. The paper reports no statistical tests.\nschema_version: 2\npaper: doi:10.3390/mps3010014\nclaims:\n- id: fig5-mask-counts\n  statement: In the example set of Figure 5, cropping to the hemisphere leaves a 100 x 80 pixel\n    image in which 5564 of 8000 pixels lie inside the mask, giving 1391 macro-pixels.\n  source: Figure 5 legend, panels b and d\n  quote: only the left hemisphere has been selected (image size: 100 × 80 pixels) and a mask has\n    been created (specifically, 5564 out of 8000 original pixels were within the contour\n  expected:\n  - quantity: pixels inside the mask\n    value: 5564\n    tolerance: 556\n  - quantity: macro-pixels\n    value: 1391\n    tolerance: 139\n  criterion: Mask built as in pipeline step 1, macro-pixels as in step 2 and O4. The set shown is\n    not named, so every set of both mice is computed. Reproduced when, for at least one set, both\n    counts are within tolerance. The mask is drawn by hand in the paper (Section 2.2, Image\n    initialization), so this claim checks that the author's mask covers the same area; a\n    failure is reported as a difference of masks and the other claims proceed with the\n    author's mask.\n- id: fig12a-keta1-peak\n  statement: The mean frequency spectrum of Keta1 has its main peak at about 1.7 Hz, in the\n    delta band.\n  source: Section 3.3, paragraph 1; Figure 12a (also Figure 6)\n  quote: For the Keta1 mouse, the main peak in the frequency spectrum is found at f max ≃ 1.7 Hz\n  expected:\n    quantity: peak frequency of the mean spectrum, Keta1\n    value: 1.7\n    tolerance: 0.17\n    unit: Hz\n  criterion: Spectrum per pipeline step 3, of the background-subtracted macro-pixel signal (O2,\n    O3). Figure 6 shows one set of 1000 frames and the set is not named. Readings (a) any single\n    set of Keta1; (b) the spectrum averaged over the eight sets. Reproduced when the peak above\n    0.5 Hz is within tolerance under a reading; the peak of every set is reported.\n- id: fig12b-keta2-peak\n  statement: The mean frequency spectrum of Keta2 has its main peak at about 1.9 Hz, in the\n    delta band.\n  source: Section 3.3, paragraph 1; Figure 12b\n  quote: for the Keta2 mouse, the most intense frequency component is observed at f max ≃ 1.9 Hz\n  expected:\n    quantity: peak frequency of the mean spectrum, Keta2\n    value: 1.9\n    tolerance: 0.19\n    unit: Hz\n  criterion: As fig12a-keta1-peak, for Keta2.\n- id: fig12-spectra-similar\n  statement: Both mice show an oscillation in the delta band with spectral peaks at similar\n    frequencies.\n  source: Section 3.3, paragraph 1; Figure 12 legend\n  quote: Both samples present a peak at similar frequency values in the delta band\n  depends_on:\n  - fig12a-keta1-peak\n  - fig12b-keta2-peak\n  criterion: With the spectra of fig12a-keta1-peak and fig12b-keta2-peak, reproduced when both\n    peaks lie in the delta band (0.5 to 4 Hz, Section 1) and differ by no more than the\n    0.2 Hz the paper reports between them, widened by 10% of each peak (0.38 Hz). Under\n    reading (a) the eight per-set peaks of each mouse are compared by their medians.\n- id: sec31-low-frequency-band\n  statement: In both mice the spectral content above 3 Hz is small, so the activity of interest\n    lies in 0.5 to 3 Hz, below the upper edge of the delta band, which the authors attribute to\n    deep anesthesia.\n  source: Section 3.1, paragraph 1\n  quote: outside this passband, in the range ν high < ν < ν Nyq = 12.5 Hz ... the spectral\n    contribution appears small, thus associable with noise\n  criterion: Spectra as in fig12a-keta1-peak, per set and mouse. The paper judged this by eye and\n    gives no measure, so readings are named. Reproduced when, for both mice, (a) the mean\n    spectrum stays below half its peak at every frequency from 3 to 12.5 Hz, or (b) the power\n    from 3 to 12.5 Hz is less than the power from 0.5 to 3 Hz. Both readings are reported for\n    every set; the attribution to anesthesia depth is not tested.\n- id: fig10-collective-waves\n  statement: The transition times show a global, repeated, not stereotyped activity across\n    pixels, which WaveHunt splits into global waves.\n  source: Section 3.1, paragraphs 2 and 3; Figures 9 and 10\n  quote: Here, the presence of a collective and periodic, yet not stereotyped, activity stands\n    out.\n  criterion: Transition times per pipeline steps 1 to 6 (O1, O4); waves per step 7 (O5). The\n    paper gives no count of waves. Reproduced when global waves are found in every set of both\n    mice and the median interval between successive global waves lies between 0.3 s and 2 s,\n    the periods of the 0.5 to 3.3 Hz sub-band in which Section 2.2 says transitions are\n    detectable. The number of waves per set and the fraction of transition times in global\n    waves are reported under each O5 reading.\n- id: fig13-origin-frontal\n  statement: In both mice most waves start in the prefrontal cortex; Keta1 also has an origin\n    spot in the posterior cortex, near the retrosplenial area, and a wider spread of origins in\n    the frontal cortex.\n  source: Section 3.3, paragraph 2; Figure 13\n  quote: In both samples, in fact, there was a prevalence of waves that start from the prefrontal\n    cortex, although in Keta1 there was a spot of origin also in the posterior cortex\n  depends_on:\n  - fig10-collective-waves\n  criterion: Origin map as in Section 2.2 (Origin Points) and the Figure 13 legend, from the\n    first 30 pixels of each global wave, per pixel count divided by the number of waves, pooled\n    over the eight sets of each mouse. Anterior and posterior per O8. \"Prevalence\" is read as\n    more than half of all origin pixel entries lying in the anterior third of the hemisphere\n    along the anterior-posterior axis (reading a) or in the anterior half (reading b).\n    Reproduced when that holds in both mice and Keta1 also has a local maximum of the map in\n    the posterior medial third (retrosplenial); the wider frontal spread is reported as the\n    number of anterior pixels with nonzero counts in each mouse. Partially reproduced when the\n    frontal prevalence holds in both but the Keta1 posterior spot is absent. Run under each O5\n    reading.\n- id: fig14a-keta1-speed\n  statement: The mean wave propagation speed in Keta1 is 26 ± 8 mm/s.\n  source: Section 3.3, paragraph 3; Figure 14a\n  quote: For Keta1, the average propagation speed is 〈 v 〉 Keta 1 = 26 ± 8 mm/s\n  depends_on:\n  - fig10-collective-waves\n  expected:\n    quantity: mean over global waves of the per-wave average speed, Keta1\n    value: 26\n    tolerance: 8\n    unit: mm/s\n  criterion: Speed per pipeline step 8 and Equations 1 to 3, with O1, O5 and O6. Tolerance is\n    the paper's stated spread. Reproduced when the mean is within tolerance under a reading;\n    the SD over waves is reported next to the paper's 8 mm/s.\n- id: fig14b-keta2-speed\n  statement: The mean wave propagation speed in Keta2 is 30 ± 8 mm/s.\n  source: Section 3.3, paragraph 3; Figure 14b\n  quote: for Keta2, the average speed is 〈 v 〉 Keta 2 = 30 ± 8 mm/s\n  depends_on:\n  - fig10-collective-waves\n  expected:\n    quantity: mean over global waves of the per-wave average speed, Keta2\n    value: 30\n    tolerance: 8\n    unit: mm/s\n  criterion: As fig14a-keta1-speed, for Keta2.\n- id: fig14-speeds-consistent\n  statement: The mean wave speeds of the two mice are consistent with each other.\n  source: Section 3.3, paragraph 3\n  quote: Not only these results are consistent with each other\n  depends_on:\n  - fig14a-keta1-speed\n  - fig14b-keta2-speed\n  criterion: The paper calls 26 ± 8 and 30 ± 8 mm/s consistent, which is read as the two means\n    differing by less than the SD of either mouse. Reproduced when the difference of the two\n    means is smaller than the smaller of the two SDs over waves, under the same O5 and O6\n    reading for both. The agreement with the literature values the paper cites is not tested.\n- id: fig15-excitability-means\n  statement: The mean excitability is 1.0 ± 0.6 (× 10^-3 s^-2 as printed) in Keta1 and 1.5 ± 0.5\n    (× 10^2 s^-2 as printed) in Keta2, values the authors call compatible.\n  source: Section 3.3, paragraph 4; Figure 15\n  quote: For Keta1, the average excitability was ε Keta 1 = 1.0 ± 0.6 × 10 − 3 s − 2 , whereas for\n    Keta2 the average excitability was ε Keta 2 = 1.5 ± 0.5 × 10 2 s − 2 ; these two values are\n    compatible with each other\n  expected:\n  - quantity: mean excitability, Keta1, as printed\n    value: 0.001\n    tolerance: 0.0006\n    unit: s^-2 (F/Fmax)\n  - quantity: mean excitability, Keta2, as printed\n    value: 150\n    tolerance: 50\n    unit: s^-2 (F/Fmax)\n  criterion: Excitability per pipeline step 6, the mean over minima of the quadratic\n    coefficient, with O1, O2 and O7. Tolerances are the paper's stated spreads. The printed\n    exponents differ by five orders of magnitude while the text calls the values compatible and\n    near the unit, so the scale is read per O7. Reproduced when, under one reading of the time\n    unit and of O2, applied alike to both mice, the Keta1 mean is within 0.6 of 1.0 and the\n    Keta2 mean within 0.5 of 1.5 on a common power of ten (reading b), or both match as printed\n    (reading a). The compatibility is read as the two means differing by less than the sum of\n    their SDs. Every reading's values are reported.\n- id: fig15-excitability-skewed\n  statement: In both mice most pixels have excitability close to the unit, with an asymmetric\n    distribution that has a non-negligible tail of high excitability.\n  source: Section 3.3, paragraph 4; Figure 15\n  quote: The histograms also present a characteristic pattern with most of the neuronal\n    population sharing excitability close to the unit, but with an evident asymmetry that\n    denotes the presence of non-negligible high excitability tails.\n  depends_on:\n  - fig15-excitability-means\n  criterion: Distribution of excitability over minima as in fig15-excitability-means (O7 for the\n    set of minima). The asymmetry is read as positive sample skewness. Reproduced when the\n    skewness is positive in both mice and the median lies below the mean; the skewness, the\n    median and the 95th percentile are reported. \"Close to the unit\" rests on the scale of O7\n    and is judged under fig15-excitability-means.\n- id: fig16-excitability-map-central\n  statement: Both mice show a peak of mean excitability in the central part of the imaged\n    cortex.\n  source: Section 3.3, paragraph 5; Figure 16\n  quote: Both Keta1 and Keta2 showed a peak of excitability in the central part of the inspected\n    cortex.\n  depends_on:\n  - fig15-excitability-means\n  criterion: Map of the mean excitability per macro-pixel (Section 2.2, Excitability Map), pooled\n    over the eight sets of each mouse. \"Central part\" is read as the middle third of the\n    masked hemisphere along both image axes. Reproduced when, in both mice, (a) the pixel of\n    highest mean excitability, or (b) the centroid of the top decile of pixels, lies in that\n    region under either O7 set of minima. Orientation per O8 is not needed for this claim.\n- id: fig17-simulated-spectrum\n  statement: The mean frequency spectrum of the Toy Model signal, driven by the experimental\n    transition times of one 40 s set, agrees with the spectrum of the experimental data.\n  source: Section 3.4, paragraph 1; Figure 17\n  quote: the agreement between the average frequency spectrum of the experimental data and the\n    one obtained from the Toy Model is very good\n  depends_on:\n  - fig12b-keta2-peak\n  criterion: Toy Model per Section 2.3, Section 3.2 and Table 1, with O9, driven by the\n    transition times of a Keta2 set from pipeline steps 1 to 6; the simulated signal is then\n    passed through steps 2 and 3 (Section 3.2 says it goes through the same pipeline). The paper\n    gives no measure of agreement. Readings (a) the simulated peak frequency within 10% of the\n    experimental peak of the same set; (b) the Pearson correlation of the two mean spectra from\n    0.5 to 12.5 Hz above 0.9. Reproduced when (a) holds for the set or sets run, with (b)\n    reported; reproduced under (b) alone is recorded as partial. Run for each O9 reading and\n    every Keta2 set.\n- id: fig18-simulated-signal\n  statement: The simulated signal of a pixel agrees closely with the recorded signal, after a\n    shift of 2.93 ms found from their correlation function.\n  source: Section 3.4, paragraph 1; Figure 18\n  quote: the simulated signal shows a very convincing agreement with the one recorded in vivo\n    from the mouse's cortex (the signal produced by the simulation has been shifted by 2.93 ms\n    to obtain Figure 18 ; this value follows by calculating the correlation function between\n    the two signals\n  depends_on:\n  - fig17-simulated-spectrum\n  expected:\n    quantity: lag of the peak of the cross-correlation between simulated and recorded signal\n    value: 2.93\n    tolerance: 0.293\n    unit: ms\n  criterion: Simulation as in fig17-simulated-spectrum; both signals F/Fmax and filtered as in\n    pipeline steps 4 and 5. The pixel is not named, so the lag and the Pearson correlation at\n    that lag are computed for every pixel. A lag of 2.93 ms is below the 40 ms frame step, so\n    the lag is read as (a) the peak of the cross-correlation refined by a parabola through the\n    three samples around it, or (b) the peak of the cross-correlation of signals upsampled by\n    interpolation. Reproduced when the median lag over pixels is within tolerance under a\n    reading and the median correlation is positive; the distribution of lags and correlations\n    over pixels and seeds is reported, and \"very convincing\" is judged on it by the reader of\n    the notebook.\n- id: fig19b-simulated-speed\n  statement: The Toy Model signal analysed by the full pipeline gives a mean wave speed of\n    18 ± 6 mm/s, lower than Keta2 but compatible with it within one sigma.\n  source: Section 3.4, paragraph 1; Figure 19b\n  quote: the outcome of the Toy Model exhibited a different mean value, 〈 v 〉 = 18 ± 6 mm/s, with a\n    result nonetheless compatible with the average speed of Keta2 within 1 σ error\n  depends_on:\n  - fig17-simulated-spectrum\n  - fig14b-keta2-speed\n  expected:\n    quantity: mean wave speed of the simulated signal\n    value: 18\n    tolerance: 6\n    unit: mm/s\n  criterion: The simulated signal of fig17-simulated-spectrum through the full pipeline (steps 2\n    to 8; O1, O5, O6). Tolerance is the paper's stated spread. Reproduced when the mean is within\n    tolerance, is below the Keta2 mean of the same set, and differs from it by less than one SD\n    (read as the larger of the two SDs over waves).\n- id: fig19a-simulated-excitability-gaussian\n  statement: The excitability histogram of the simulated signal is closer to Gaussian than that\n    of Keta2.\n  source: Section 3.4, paragraph 1; Figure 19a\n  quote: whose shape appears more Gaussian if compared to the distribution obtained with Keta2\n    data\n  depends_on:\n  - fig17-simulated-spectrum\n  - fig15-excitability-skewed\n  criterion: Excitability distributions as in fig15-excitability-skewed for the simulated signal\n    and for the Keta2 set that drove it. Reproduced when the absolute skewness and the absolute\n    excess kurtosis of the simulated distribution are both smaller than those of Keta2; the\n    paper names no test, so a Kolmogorov-Smirnov distance to a fitted normal is reported as a\n    variant.\n- id: sim-excitability-map-random\n  statement: The excitability map of the simulated signal shows no spatial structure, only a\n    random pattern.\n  source: Section 3.4, paragraph 1\n  quote: we do not include the excitability map of simulated data because, as expected, it did\n    not present any spatial features\n  depends_on:\n  - fig17-simulated-spectrum\n  criterion: Map of mean excitability per macro-pixel for the simulated signal. The paper names\n    no measure; spatial structure is read as Moran's I of the map with the four nearest\n    neighbours, tested against 1000 random permutations of pixel values. A claim of absence\n    with no test in the paper, so it is judged on this reading. Reproduced when the simulated\n    map's Moran's I is not significant at p < 0.05; Moran's I of the Keta2 map is reported next\n    to it.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/celotto-2020.yaml paper/10.3390-mps3010014.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'E'
p='celotto-2020.yaml'
s=open(p).read()
s=s.replace("only the left hemisphere has been selected (image size: 100 × 80 pixels)","only the left hemisphere has been selected ... 100 × 80 pixels)")
open(p,'w').write(s)
E
grep -nv "^#" celotto-2020.yaml | grep -P "\S: .*: " ; cd .. && python tools/claims_check.py claims/celotto-2020.yaml paper/10.3390-mps3010014.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/celotto-2020.yaml; git status --short
```

```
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
?? claims/celotto-2020.yaml
?? scripts
```

**Agent**

I wrote `claims/celotto-2020.yaml`. The quote checker passes: 18 claims, 18 quotes, 0 problems.

**Text read:** the published version, open access from Europe PMC (PMC7189682, JATS converted to plain text). The paper has no supplement and there was no PDF. The paper links no code. It says the CaImanSWAP pipeline was released but gives no repository, and the WaveHunt step (MATLAB) is cited to its reference 29 without a link. So every method in the file comes from the text, and I read no code.

**Claims:** 18, all with quotes and none marked inferred. 9 have expected values; every claim has a criterion. There are no statistics entries because the paper reports no statistical tests.

The claims are:
- **Mask (1):** the pixel and macro-pixel counts in Figure 5.
- **Spectra (4):** spectral peaks of about 1.7 and 1.9 Hz, the two spectra being similar, and little content above 3 Hz.
- **Waves (1):** global waves that are collective and repeated.
- **Origins (1):** waves mostly start frontally, plus a posterior spot in Keta1.
- **Speeds (3):** 26 ± 8 and 30 ± 8 mm/s, and the two being consistent.
- **Excitability (3):** the two means, the skewed distribution, and a central peak in the map.
- **Toy Model (5):** spectrum agreement, the 2.93 ms shift and signal agreement, 18 ± 6 mm/s, a histogram closer to Gaussian, and no spatial structure in the simulated map.

The 26 ± 8, 30 ± 8 and 18 ± 6 mm/s and the two excitability means use the paper's ± spread as tolerance; the other numbers use 10%.

**Open details and the readings named (O1 to O9 in the opening comment):**
- **O1, filter order:** "6th order" Butterworth could mean scipy N=6 (a band-pass of order 12) or N=3. The paper implies a single forward pass; a zero-phase pass is a variant.
- **O2, normalisation order:** Section 2.2 divides by the maximum after filtering, Section 3.1 before.
- **O3, spectrum:** mean of the magnitude or of the power.
- **O4, mask:** the mask is drawn by hand and its contour level is not given. Macro-pixels on the mask edge either use their valid pixels or are dropped.
- **O5, WaveHunt:** the initial time lag is not given. Readings are about 0.55 s, 1 s or 2 s.
- **O6, velocity:** d is read as 100 µm (the paper prints "100 μs"). Pixels with zero gradient (infinite speed) are left out, or so are their waves. Waves are pooled over the eight sets, or per-set means are averaged.
- **O7, excitability scale:** the printed exponents (10^-3 for Keta1, 10^2 for Keta2) contradict the text, which calls the values compatible and "close to the unit". Readings are the values as printed, or both on one power of ten with time in s, frames or ms. The histogram uses all minima or only those in global waves.
- **O8, orientation:** anterior and posterior come only from the atlas overlay in Figure 1.
- **O9, Toy Model:** the Down firing rate is not given, only the Up/Down ratio of 5; readings are 1 or 5 spikes per second. Kernel length and random seed use standard choices. Which Keta2 set was simulated is not named, so all eight are run. Figure 11 uses kernel parameters μ=2.5, σ=0.5 instead of Table 1's 2.2 and 0.91; that is a variant.
- **Single-set figures:** the paper never says which of the eight sets Figures 5, 6, 17 and 18 show, nor which pixel Figure 18 uses.
- **No stated measure:** the paper gives no measure for "similar", "small", "prevalence", "central", "very good", "more Gaussian" or "no spatial features". For each, the criterion names readings.

**Missing from the paper:**
- **Lognormal kernel equations:** equations 4 to 6 are absent from the text I read. I read the kernel as a lognormal density in steps of 40 ms. Its peak falls at about 158 ms, inside the 150 to 200 ms rise time the paper requires.
- **Code:** neither pipeline's code is linked.
- **Hemisphere:** the paper says the right hemisphere was exposed but that the left is visible in every image; the dataset title says right. This is recorded in the opening comment for the author to resolve.

Nothing was committed.

## End of run

16 turns, 3 minutes, $1.13 at API prices, result: success.
