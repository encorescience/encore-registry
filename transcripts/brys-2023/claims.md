# brys-2023 · claims · run 49879054912

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md | sed -n '/## Reader/,/^## [^R]/p'; ls paper/ claims/ tools/;
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l paper/*.txt; head -40 paper/*.txt; cat papers/datasets/brys-2023.yaml 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-023-05093-6.txt",
 "offset": 40,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n "=== page\|^Table S\|^Figure S\|##### " 10.1038-s42003-023-05093-6.txt | sed -n '1,200p'
```

```
315:##### Supplement: 42003_2023_5093_MOESM2_ESM.pdf (Supplementary Information; from the publisher's site, static-content.springer.com), extracted with PyMuPDF (dehyphenated, NFKC)
317:=== page 1 ===
334:=== page 2 ===
335:Table S1: Electrodes grouped on anatomical location 
568:=== page 3 ===
569:Table S2: Number of cells grouped on functional group and drug 
570:Table S3: Entrainment strength on psychedelics (mean kappa±SEM) 
571:Table S4: Electrodes grouped on functional group and animal 
761:=== page 4 ===
762:Table S5: List of experiments 
980:=== page 5 ===
981:Table S6: Behaviors assessed by scoring 
982:Table S7: Summary of spike shape features (mean±SEM μs) 
1079:=== page 6 ===
1080:Figure S1: Manually scored behaviors 
1230:=== page 7 ===
1231:Figure S2: Summary of manually scored behaviors 
1297:=== page 8 ===
1298:Figure S3: Firing rate responses to LSD, DOI, ketamine and PCP 
1367:=== page 9 ===
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '560,1000p' 10.1038-s42003-023-05093-6.txt | tr '\n' '|' | fold -w 4000
```

```
/bin/bash: line 1: cd: paper: No such file or directory
ventral posteromedial thalamic nucleus|Sensory thalamus|2|Rt|reticular thalamic nucleus|Sensory thalamus|1||=== page 3 ===|Table S2: Number of cells grouped on functional group and drug |Table S3: Entrainment strength on psychedelics (mean kappa±SEM) |Table S4: Electrodes grouped on functional group and animal |Table showing the number of wires in each functional group split on animals. Animals ER, ES, FA, FB and |FC were CT scanned. |Structure|PC|IN|X|Olfactory cortex|0.09 ± 0.04|0.05 ± 0.01|Orbitofrontal cortex|0.10 ± 0.02|0.04 ± 0.01|0.03 ± 0.01|Medial prefrontal cortex|0.15 ± 0.06|0.07 ± 0.02|0.08 ± 0.02|Temporal association area|0.24 ± 0.04|0.09 ± 0.02|0.17 ± 0.03|Sensorimotor cortex|0.06 ± 0.03|0.03 ± 0.00|Ventral striatum|0.27 ± 0.06|0.03 ± 0.01|0.24 ± 0.02|Integrative thalamus|0.11 ± 0.02|EA|EJ|EM|ER|ES|FA|FB|FC|FD|Animal|Olfactory cortex|Orbital cortex|Prefrontal cortex|Temporal association area|Sensorimotor cortex|Ventral striatum|Dorsal striatum|Integrative thalamus|Associative thalamus|Sensory thalamus|Location|Number of wires|0|0|19|23|0|22|0|23|0|10|0|0|17|0|21|0|24|0|16|0|0|14|20|0|17|0|16|0|16|8|6|8|0|0|5|0|0|14|8|2|10|0|15|1|9|1|2|7|6|0|12|25|12|0|3|1|1|0|23|21|12|1|3|11|6|6|1|26|19|0|0|25|3|2|1|2|0|0|18|24|28|12|12|8|16|0|0|39|33|31|5HT2A|NMDA|Amphetamine|Drug|Associative thalamus|Integrative thalamus|Olfactory cortex|Orbital cortex|Prefrontal cortex|Sensorimotor cortex|Dorsal striatum|Sensory thalamus|Temporal association area|Ventral striatum|Location|Number of cells|3|13|7|17|18|5|2|1|2|20|4|12|19|6|2|22|0|6|0|2|18|1|0|2|9|25|40|33|38|38||=== page 4 ===|Table S5: List of experiments |Animal Day Treatment Dose mg/kg|EA|0 ket|50|EA|2 ket|25|EA|6 ket|50|EA|9 ket|50|EA|13 LSD|0.3|EA|15 LSD|0.3|EA|27 amphet|4|EA|31 amphet|4|EA|49 ket|50|EA|76 LSD|0.3|EA|87 ket|50|EA|99 ket|50|EA|106 ket|50|EA|112 LSD|0.3|EJ|0 ket|50|EJ|7 LSD|0.3|EJ|10 LSD|0.3|EJ|14 ket|50|EJ|17 PCP|5|EJ|23 PCP|5|EJ|28 ket|50|EJ|
[... 1 more lines not kept]
```

**Agent**

Main text, Methods and supplement are all present. Reading the supplementary figure legends now.

**Agent calls Bash**

```bash
cd paper; for p in 1080 1231 1298 1368 1438 1639 1794 1891 1988 2098 2131; do sed -n "${p},$((p+12))p" 10.1038-s42003-023-05093-6.txt | tr '\n' ' ' | cut -c1-2500; echo; echo ----; done; sed -n '2242,2248p' 10.1038-s42003-023-05093-6.txt
```

```
Figure S1: Manually scored behaviors  Time evolution of behaviors scored on a  scale from 0 to 3 during 1 minute of  observation each 10 minutes. Scores  were interpolated in 5-minute steps and  averaged across recording sessions.  Lines show mean±SEM for LSD (red),  DOI (pink), ketamine (dark blue), PCP  (light blue) and amphetamine (grey).  Times are relative to injection.   -40 -20 0 

----
Figure S2: Summary of manually scored behaviors  Average changes in behavior for each condition (Base = baseline, 2A = LSD or DOI, NMDA = ketamine or  PCP, Am = amphetamine), scored on a scale from 0 to 3. Data was averaged over the periods [-35 -5]  minutes for baseline and [30 60] minutes for the other conditions (relative to injection). Bars show mean and  SEM, asterisks show significance at the p<0.05 (*), p<0.01 (**) and p<0.001 (***) levels (nested ANOVA).  Base 2A NMDA Am 0 2 Being still Base 2A NMDA Am 0 

----
Figure S3: Firing rate responses to LSD, DOI, ketamine and PCP  Standardized neuronal firing rate responses to LSD, DOI, ketamine and PCP. Each row shows the activity of  a single unit and rows are rank ordered according to the response during the drug period.   -30 -20 -10 Time [min] Unit (n=22) 10 20 30 40 50 

----
Figure S4: Classification of units into putative cell types  Scatter plots of waveform features (left column) and corresponding waveforms (right column). Three  features were used in the classification: peak width (FWHM), peak-to-valley time and valley width (FWHM;  not shown). Yellow = putative principal cell, blue = putative interneuron, grey = unclassified.    0   0.1 0.2 0.3 0   0.2 0.4 0.6 

----
Figure S5: Firing rate modulations for LSD, DOI, ketamine and PCP  A. Average standardized neuronal firing rate responses to LSD, DOI, ketamine and PCP for different cell  populations (PC=putative principal cells, IN=putative interneurons, X=unclassified cells). The response is  calculated as average z-scores during 30 to 60 minutes post drug injectio
[... 31 more lines not kept]
```

**Agent**

The analysis code is "available upon request"; only the HTR detector and CT tools are linked. Checking those repositories.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/NRC-Lund/htrdetector && git clone -q https://github.com/NRC-Lund/ct-tools; for r in htrdetector ct-tools; do echo "== $r"; git -C $r log -1 --format='%H %ad'; git -C $r ls-files | head -40; done
```

```
== htrdetector
fcd6395e58ecdc6fc53b98e0c38c48e6ca25ae93 Tue Oct 8 14:17:56 2024 +0200
+htrdetector/bandpass.m
+htrdetector/calculate_index.m
+htrdetector/estimate_g.m
+htrdetector/extract_detections.m
.gitignore
LICENSE
README.md
accelerometer_data.mat
demo.m
== ct-tools
b07d6458d7a7c8746c264b99c192dc1ac20c6aa9 Tue Sep 3 23:25:21 2024 +0200
+electroslice/Aligner.m
+electroslice/Bundle.m
+electroslice/Optimizer.m
+electroslice/Wire.m
+electroslice/electrode_fingerprint.m
.gitignore
Atlases/Paxinos_and_Watson_2007_The_Rat_Brain_6th_edition/atlas-landmarks.txt
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/htrdetector && cat README.md demo.m +htrdetector/*.m
```

```
# What is htrdetector?
This is an algorithm to detect the head-twitch response (HTR) or "wet dog shakes" in rodents using accelerometer signals. The HTR is commonly used in neuroscience research to investigate activation of the 5-HT2A receptor.

# Documentation
Please see the script [demo.m](https://github.com/NRC-Lund/htrdetector/blob/main/demo.m) for an example on how to use the detector. More information can be found in this [paper](https://www.nature.com/articles/s42003-023-05093-6).

# Dependencies
The algorithm is written in Matlab. It requires the Signal Processing Toolbox.

# Installation
Make sure that the folder `+htrdetector` is on the Matlab path.

# Reference
If you use this code in your project, please cite the [paper](https://www.nature.com/articles/s42003-023-05093-6).

# Bug reports and suggestions
Please use the [GitHub Issues page](https://github.com/NRC-Lund/htrdetector/issues) to report bugs and to make suggestions.

% Load accelerometer data:
L = load('accelerometer_data.mat');
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ril "mv16-7tc" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v "^./claims" | head; grep -n "kind:\|data:\|p_relation\|corrected\|inferred" claims/kroon-2019.yaml | head -30
```

```
./targets/ebrains_choices.yaml
./targets/ebrains.json
./transcripts/match/ebrains-mv16-7tc/paper-match-report.md
./transcripts/match/ebrains-mv16-7tc/paper-match.md
./papers/match/ebrains-mv16-7tc.yaml
./papers/manifest.yaml
./papers/datasets/brys-2023.yaml
80:    p_relation: "<"
84:    p_relation: "<"
117:    p_relation: "<"
137:    p_relation: "<"
227:    p_relation: "<"
271:  data: elsewhere
292:    p_relation: "<"
297:    p_relation: "<"
301:    p_relation: "<"
360:  data: elsewhere
387:  data: elsewhere
458:  data: elsewhere
525:    p_relation: "<"
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for x in (items.values() if isinstance(items,dict) else items):
  s=json.dumps(x)
  if 'MV16' in s.upper(): print(json.dumps(x,indent=1)[:3000])
"; sed -n '1,40p' claims/kroon-2019.yaml; tail -30 claims/kroon-2019.yaml; ls docs; grep -n "schema" docs/*.md | head
```

```
{
 "id": "mv16-7tc",
 "kg_id": "84180d1d-b639-4074-9bd2-768b69550656",
 "name": "Local field potentials and single unit activity during psychedelic treatment in awake rats",
 "url": "https://search.kg.ebrains.eu/instances/84180d1d-b639-4074-9bd2-768b69550656",
 "doi": "10.25493/MV16-7TC",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/MV16-7TC"
 ],
 "released": "2023-06-27",
 "license": "Creative Commons Attribution Non Commercial Share Alike 4.0 International",
 "description": "We have performed large-scale multi-structure recordings in freely behaving rats treated with 5-HT2AR psychedelics (LSD, DOI), NMDAR psychedelics (ketamine, PCP) or amphetamine. Local field potential (LFP) and single unit data was recorded from 9 rats with chronically implanted microwire electrodes in a total of 50 anatomical locations. The electrode positions were verified with CT in 5 of the animals. The dataset includes 18 LSD, 9 DOI, 27 ketamine, 7 PCP and 10 amphetamine recording sessions. In each recording session, a baseline of at least 30 minutes was recorded before drug injection. The electrophysiology data consists of raw LFP timeseries and spike-sorted unit activity (spike times) from 354 units. The data is split into a 30 minutes long baseline period and a 30 minutes long drug period (starting 30 minutes after drug injection).",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/permalinks/b7baf022-7a5c-484a-85d6-58f226775ea8",
 "asset_count": 10331,
 "size_gb": 117.0908,
 "data_standards": [
  "CSV",
  "MATLAB",
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '40,75p' claims/kroon-2019.yaml; cat docs/protocol.md | head -20; ls schemas; python3 -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])" 2>/dev/null
```

```
# constant before and after the experiment. Immunohistochemistry for somatostatin and mGluR1a was
# done on resected tissue from 3 patients and 3 autopsy controls.
#
# The dataset's description on EBRAINS ("Physiological data recording of interneurons from human
# temporal neocortex") says it holds recordings of L1 and L2/3 interneurons with current
# injections, to classify interneurons into subtypes. Whether it holds any DHPG recordings is the
# author's to find.
#
# Outside data. The GRM1 and GRM5 expression claims use the Allen Institute for Brain Science
# human single-nucleus RNA-seq data (celltypes.brain-map.org; Hodge et al., 2018), pooled into
# SST, PVALB, PAX6/LAMP5 and excitatory clusters by layer and plotted on a log CPM scale. The
# paper does not give the release it used.
#
# Details the paper leaves open, used in several criteria. (1) The Pre, DHPG and Post windows
# for spontaneous events and membrane potential: the Methods fix only the 5-min DHPG
# application, so the readings are (a) the last 5 min of baseline, the 5 min of DHPG and 5 min
# starting at the end of DHPG; (b) the same with Post taken as the last 5 min recorded. (2) How
# spontaneous events were detected (custom Matlab scripts, threshold not given); a standard
# template or threshold detector is used and its settings reported. (3) How rise and decay time
# are defined (10 to 90% rise and a single exponential decay are the standard reading; 20 to
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:4000])"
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
[... 82 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/brys-2023.yaml",
 "content": "# Claims for Brys, Barrientos, Ward, Wallander, Petersson & Halje (2023), Communications Biology\n# 6, 737, doi:10.1038/s42003-023-05093-6, tested on EBRAINS dataset MV16-7TC\n# (doi:10.25493/MV16-7TC).\n#\n# Provenance. Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-16, following docs/protocol.md, version pilot-20, Reader section.\n#\n# Text read. The version of record as open access JATS from Europe PMC (PMC10372079), flattened\n# to paper/10.1038-s42003-023-05093-6.txt: main text, figure legends, Methods, and the\n# Supplementary Information PDF (Tables S1 to S7, Figures S1 to S12, extracted as text). The\n# Description of Additional Supplementary Files says Supplementary Data 1 holds the source data\n# of the graphs; that file was not read. No PDF of the main article was available, so values\n# shown only in figures (the classes of Figure 3g, the matrix of Figure 5k) could not be read.\n# The flattened text drops the display equations of the Methods (the dB fractal measure and the\n# peak model); the Gaussian part of the model is given in the Figure S7 legend, and the rest is\n# named as open below. Table S2 (cells per structure and drug class) is garbled in the text.\n#\n# Code. The analysis code is not public (\"available upon reasonable request\", Code availability).\n# Two repositories are linked and were read. github.com/NRC-Lund/htrdetector at commit fcd6395\n# (2024-10-08, after publication) holds the head-twitch detector: the mediolateral acceleration\n# divided by g (the norm of the median acceleration vector), a forward and backward FIR bandpass\n# of 8 to 32 Hz of order fs/2 (100 at 200 Hz), the absolute value convolved with a Gaussian\n# window of fs/4 samples (Matlab gausswin, alpha 2.5, so sigma is about 49 ms at 200 Hz), and\n# peaks above 0.4 g at least 1 s apart. These match the Methods (Head-twitch response); the demo\n# script uses a threshold of 0.3, the paper 0.4, which is followed here. github.com/NRC-Lund/\n# ct-tools at commit b07d645 holds the electrode localisation from CT and atlas registration\n# (Paxinos and Watson 2007); it fixes no analysis choice used below.\n#\n# Data the paper used, as it reports them. Nine Sprague-Dawley rats (8 females, 1 male, 6 to 12\n# months; animals EA, EJ, EM, ER, ES, FA, FB, FC, FD in Table S5) with 128-wire tungsten arrays\n# targeting olfactory, orbitofrontal, sensorimotor and prefrontal cortices, hippocampus, ventral\n# striatum and mediodorsal thalamus bilaterally. Wire tips were located by CT in 5 animals (ER,\n# ES, FA, FB, FC) and otherwise from stereotaxic coordinates; 50 anatomical labels grouped into 10\n# functional groups (Table S1): olfactory cortex (which includes the olfactory bulb layers EPl,\n# Gl, GrO and Mi), orbitofrontal cortex, prefrontal cortex, temporal association area,\n# sensorimotor cortex, ventral striatum, dorsal striatum, integrative, associative and sensory\n# thalamus. Sessions in a round open field: about 60 min baseline, an i.p. injection of LSD 0.3\n# mg/kg (18 sessions), DOI 2 mg/kg (9), ketamine 25 or 50 mg/kg (27), PCP 5 mg/kg (7) or\n# amphetamine 4 mg/kg (10), then 60 to 120 min of recording (Table S5 lists all 71, with day and\n# dose). Analysis windows are -35 to -5 min (baseline) and 30 to 60 min (drug) from injection.\n# Recording on Neuralynx (LFP 0.1 to 300 Hz at 1017 Hz; spikes 600 to 9000 Hz at 32 kHz) or\n# OpenEphys with Intan RHD2132 boards (wideband at 30 kHz, LFP by 8th-order Butterworth low pass\n# at 500 Hz and downsampling to 2000 Hz; head accelerometers at 30 kHz). Video at 25 fps from\n# above. Measured: video-tracked position (distance, speed, time in centre), manual behaviour\n# scores (12 behaviours, 0 to 3, 1 min every 10 min; Table S6), head-twitch responses from the\n# accelerometers (OpenEphys sessions) or from video (Neuralynx sessions), spike-sorted units (365\n# units from 169 sites, each session's units treated as independent; putative principal cells,\n# interneurons and unclassified cells by fuzzy k-means on waveform features), and monopolar LFPs.\n#\n# The dataset's description on EBRAINS says it holds raw LFP and spike times of 354 units from\n# the same 9 rats and the same 71 sessions, cut into a 30-min baseline and a 30-min drug period\n# starting 30 min after injection. The paper reports 365 units. Whether the dataset holds the\n# video, the behaviour scores, the accelerometer signals, the unit waveforms and the electrode\n# labels is the author's to find.\n#\n# Outside data. None. The electrode labels come from the Paxinos and Watson (2007) atlas through\n# the CT registration; the claims use the labels, not the atlas.\n#\n# Details the paper leaves open, used in several criteria.\n# (1) Drug grouping. The Methods run \"a separate ANOVA ... for each drug\", but Figures 1c, 2g, 2h\n# and 3 pool LSD with DOI (5-HT2A) and ketamine with PCP (NMDA). Claims stated for the classes\n# are tested on the classes (a); per-drug tests (b) are a variant.\n# (2) The nested ANOVA. Matlab anovan with the factors the Methods list for each measure, Session\n# nested in Animal, Session and Animal random. An equivalent linear mixed model (random\n# intercepts for animal and session within animal) is the reading where anovan is not\n# available; both are acceptable and the one used is reported.\n# (3) The dB fractal measure and peak model. The text drops both equations. The legend of Figure\n# 3 says dB fractal are \"decibels normalized to the fractal noise background\", read as\n# 10*log10(S(f)/S_fractal(f)). The Figure S7 legend gives the peak term a1*exp(-((f-a2)/a3)^2);\n# a4 and a5, bounded at -1 to 1 and -10 to 10, are read as a linear background a4*f + a5. IRASA\n# resampling factors are not given; the standard set of the IRASA paper (1.1 to 1.9 in steps of\n# 0.05, median of geometric means) is used as a standard choice.\n# (4) HFO detection thresholds. The Methods call R2 > 0.2, 2 < a1 < 100 dB, 90 < a2 < 170 Hz,\n# 1 < a3 < 20 Hz, -1 < a4 < 1 and -10 < a5 < 10 \"typical conditions\", so they may have varied;\n# those values are used. A detection is per 8-s window and per structure (spectra of the bipolar\n# pairs of a structure averaged); whether a structure is taken per hemisphere (the ANOVA has a\n# Hemisphere factor) or across both is open, readings (a) per hemisphere, (b) both pooled.\n# (5) The fit is fed spectra over an unstated frequency range; the 90 to 170 Hz limit on a2 is\n# taken to need a fit range that covers it, and 60 to 250 Hz is used as a standard choice.\nschema_version: 2\npaper: doi:10.1038/s42003-023-05093-6\nclaims:\n- id: fig1c-nmda-hyperlocomotion-ataxia\n  statement: NMDA antagonists (ketamine, PCP) induce hyperlocomotion and ataxia.\n  source: Results, No single behavior was specific to both classes of psychedelics, paragraph 2;\n    Figure 1c\n  quote: As previously reported, the NMDA antagonists induced hyperlocomotion and ataxia\n  statistics:\n  - test: nested ANOVA\n    p: 0.001\n    p_relation: \"<\"\n  criterion: Following the Methods (Video tracking, Behavioral scoring, Statistics and\n    reproducibility). Distance travelled (sum of the 1-s centroid speed series over 30 min),\n    speed, and the ataxia score (mean of the head-sway, unstableness, falling over, lying down and\n    crawling scores) are averaged over -35 to -5 min (baseline) and 30 to 60 min (drug). Each is\n    compared baseline against drug with a nested ANOVA (State, Session nested in Animal, Session\n    and Animal random). Reproduced when, for the NMDA class, distance or speed and the ataxia\n    score are both higher on drug with p < 0.001; partially reproduced when both are higher with\n    p < 0.05 only, or one with p < 0.001. Grouping as in open detail (1); reading (b) runs\n    ketamine and PCP separately.\n- id: fig1c-5ht2a-head-twitch\n  statement: 5-HT2A agonists (LSD, DOI) induce head-twitch responses.\n  source: Results, No single behavior was specific to both classes of psychedelics, paragraph 2;\n    Figure 1c\n  quote: 5-HT2A agonists induced head-twitch responses\n  statistics:\n  - test: nested ANOVA\n    p: 0.001\n    p_relation: \"<\"\n  criterion: Head-twitch responses per minute, from the accelerometer detector of the Methods\n    and htrdetector (mediolateral acceleration in g, downsampled to 200 Hz, 8 to 32 Hz FIR of\n    order 100 forwards and backwards, absolute value convolved with a Gaussian window of sigma 50\n    ms, peaks above 0.4 g at least 1 s apart), in baseline and drug windows. Neuralynx sessions\n    were scored manually from video in the paper; if no manual counts are available they are\n    left out and this is reported. Reproduced when the nested ANOVA (as in\n    fig1c-nmda-hyperlocomotion-ataxia) finds a higher rate on 5-HT2A drugs with p < 0.001;\n    partially reproduced with p < 0.05 only.\n- id: fig1c-amphetamine-hyperlocomotion-stereotypy\n  statement: Amphetamine induces hyperlocomotion and stereotypy.\n  source: Results, No single behavior was specific to both classes of psychedelics, paragraph 2;\n    Figure 1c\n  quote: amphetamine induced hyperlocomotion and stereotypy\n  statistics:\n  - test: nested ANOVA\n    p: 0.001\n    p_relation: \"<\"\n  criterion: As fig1c-nmda-hyperlocomotion-ataxia, with the stereotypy score (mean of the\n    sniffing upwards, sniffing downwards and moving backwards scores) in place of ataxia.\n    Reproduced when distance or speed and the stereotypy score are both higher on amphetamine with\n    p < 0.001; partially reproduced when both are higher with p < 0.05 only, or one with p <\n    0.001.\n- id: fig1-no-shared-psychedelic-behavior\n  statement: No behaviour was similarly altered by both 5-HT2A agonists and NMDA antagonists.\n  source: Results, No single behavior was specific to both classes of psychedelics, paragraph 2;\n    Figures 1c, S2\n  quote: we could confirm several drug-specific behaviors but found no evidence for a behavior\n    that was similarly altered by both 5-HT2A agonists and NMDA antagonists\n  depends_on:\n  - fig1c-nmda-hyperlocomotion-ataxia\n  - fig1c-5ht2a-head-twitch\n  criterion: A claim of absence, judged on the paper's test, the nested ANOVA against baseline at\n    alpha 0.05 (Statistics and reproducibility), run per class as Figures 1c and S2 show, on the\n    six measures of Figure 1c and the twelve scored behaviours of Figure S2. Reproduced when no\n    measure changes significantly in the same direction for both the 5-HT2A and the NMDA class;\n    not reproduced when any does. The measures that change in one class, and their effect sizes,\n    are reported either way; the per-drug tests are a variant.\n- id: fig2-fraction-modulated-units\n  statement: Across all structures, 5-HT2A agonists inhibited 65% and excited 8% of units, NMDA\n    antagonists inhibited 40% and excited 40%, and amphetamine inhibited 32% and excited 46%.\n  source: Results, Firing rate modulations were similar for NMDAR psychedelics and amphetamine,\n    but not for 5-HT2AR psychedelics, paragraph 1; Figures 2d to 2f\n  quote: 65% were inhibited and only 8% were excited with 5-HT2A agonists, while a more balanced\n    response was found for the NMDA antagonists (40% were inhibited and 40% were excited at the p\n    < 0.01 level; Figs. 2 d, e). As a comparison, in response to amphetamine, 32% were inhibited\n    and 46% were excited\n  expected:\n  - quantity: fraction of units inhibited, 5-HT2A\n    value: 65\n    tolerance: 6.5\n    unit: percent\n  - quantity: fraction of units excited, 5-HT2A\n    value: 8\n    tolerance: 0.8\n    unit: percent\n  - quantity: fraction of units inhibited, NMDA\n    value: 40\n    tolerance: 4\n    unit: percent\n  - quantity: fraction of units excited, NMDA\n    value: 40\n    tolerance: 4\n    unit: percent\n  - quantity: fraction of units inhibited, amphetamine\n    value: 32\n    tolerance: 3.2\n    unit: percent\n  - quantity: fraction of units excited, amphetamine\n    value: 46\n    tolerance: 4.6\n    unit: percent\n  criterion: Following the Methods (Statistics and reproducibility), each unit's spike counts in\n    10-s bins in the drug window (30 to 60 min) are compared with its baseline bins (-35 to -5\n    min) with a Wilcoxon rank sum test at alpha 0.01; a modulated unit is inhibited when its drug\n    median is lower, excited when higher. Denominator is all units recorded in sessions of that\n    class, each session's units counted separately. Reproduced when all six fractions are within\n    tolerance; partially reproduced when the ordering holds (5-HT2A inhibited far above excited,\n    NMDA balanced within 10 points, amphetamine excited above inhibited) but some fraction is out\n    of tolerance.\n- id: fig2g-5ht2a-inhibition-each-structure\n  statement: For 5-HT2A agonists the dominating effect in each of the seven analysed structures\n    was inhibition, in net standardized rate and in the number of up and down modulated cells.\n  source: Results, Firing rate modulations were similar for NMDAR psychedelics and amphetamine,\n    but not for 5-HT2AR psychedelics, paragraph 3; Figures 2g, 2h, left\n  quote: For the 5-HT2A agonists the dominating effect on firing rates was inhibition in each of\n    these structures, both in terms of net standardized rates and number of significantly up/down\n    modulated cells\n  statistics:\n  - about: standardized population rate against baseline\n    test: nested ANOVA\n    p: 0.05\n    p_relation: \"<\"\n  - about: number of modulated cells against chance\n    test: binomial test\n    p: 0.05\n    p_relation: \"<\"\n  criterion: The seven structures are the functional groups with at least 4 cells in both 5-HT2A\n    and NMDA experiments (olfactory, orbitofrontal, medial prefrontal cortex, temporal association\n    area, sensorimotor cortex, ventral striatum, integrative thalamus; Results paragraph 2 and\n    Table S1). Standardized rate is (bin rate minus baseline mean) over baseline SD in 10-s bins,\n    averaged over 30 to 60 min (Spike train analysis, Figure 2g legend); modulated cells as in\n    fig2-fraction-modulated-units. Whether \"each of these structures\" means each structure with\n    all its cells pooled (a) or each cell-type population in each structure (b, as Figure 2g and\n    2h plot) is open. Reproduced when under (a) every structure has a negative mean standardized\n    rate and more down- than up-modulated cells, or under (b) every population does except at\n    most one; partially reproduced when this holds in all but one structure under (a) or in more\n    than half the populations under (b). The nested ANOVA (State, Session, Animal, Time and\n    Neuron as in the Methods) and the binomial tests are reported for each population.\n- id: fig2g-nmda-in-excited-pc-inhibited\n  statement: For NMDA antagonists, in net standardized rate, putative interneurons were excited\n    and putative principal cells inhibited in most structures.\n  source: Results, Firing rate modulations were similar for NMDAR psychedelics and amphetamine,\n    but not for 5-HT2AR psychedelics, paragraph 3; Figure 2g, middle\n  quote: in terms of net standardized rates, we observed that INs were excited and PCs were\n    inhibited in most structures\n  criterion: Cell classes by fuzzy k-means (two clusters) on valley width, peak width (both FWHM)\n    and peak-to-valley time, membership above 0.75, others unclassified (Spike sorting); whether\n    the features are standardized before clustering is not stated, and both are run. Mean\n    standardized rate (30 to 60 min) per class and structure, in the six structures where cells\n    were classified (all but thalamus). Reproduced when IN mean is positive in more than half the\n    structures with INs and PC mean is negative in more than half the structures with PCs. The\n    Figure 2i legend states the opposite pattern (IN inhibition, PC excitation) for NMDA and\n    amphetamine; the Results say IN excitation and PC inhibition three times (paragraphs 3, 4\n    and 5), and this claim follows the Results. Which pattern the data show is reported.\n- id: fig2-thalamus-psychedelic-vs-amphetamine\n  statement: Only integrative thalamus differed between psychedelics and amphetamine in firing\n    rate modulation, with a modest reduction in the psychedelic state (z = -0.3) against an\n    increase on amphetamine (z = 1.6).\n  source: Results, Firing rate modulations were similar for NMDAR psychedelics and amphetamine,\n    but not for 5-HT2AR psychedelics, paragraph 4\n  quote: Only neurons in integrative thalamus showed a significant difference in this comparison,\n    with a modest reduction of −0.3 (z-scored) in the psychedelic state compared to an increase of\n    1.6 in the amphetamine state ( p < 0.05)\n  statistics:\n  - test: not named; the Methods give a nested ANOVA for population rates\n    p: 0.05\n    p_relation: \"<\"\n  expected:\n  - quantity: mean standardized rate in integrative thalamus, psychedelics\n    value: -0.3\n    tolerance: 0.05\n    unit: z\n  - quantity: mean standardized rate in integrative thalamus, amphetamine\n    value: 1.6\n    tolerance: 0.16\n    unit: z\n  criterion: Psychedelics are all LSD, DOI, ketamine and PCP sessions. The tolerance on -0.3 is\n    half its last printed digit, as 10% (0.03) is below the printed precision. The test is not\n    named; readings (a) the nested ANOVA of the Methods with State levels psychedelic and\n    amphetamine and Session nested in Animal and State (as the Methods give for drug comparisons\n    of HFOs), on standardized rates of the drug window; (b) a Wilcoxon rank sum on per-neuron mean\n    standardized rates. Reproduced when both values are within tolerance and, under one reading,\n    integrative thalamus has p < 0.05 and none of the other six structures does; partially\n    reproduced when thalamus is significant with values out of tolerance, or another structure is\n    also significant.\n- id: fig2i-bhattacharyya-distances\n  statement: In the plane of IN against PC modulation per structure, 5-HT2A and NMDA were the\n    most dissimilar clusters (Bhattacharyya distance 6.6), NMDA and amphetamine the most similar\n    (0.43), and 5-HT2A and amphetamine at 0.98.\n  source: Results, Firing rate modulations were similar for NMDAR psychedelics and amphetamine,\n    but not for 5-HT2AR psychedelics, paragraph 4; Figure 2i\n  quote: 5HT2A-NMDA was the most dissimilar pair with a distance of 6.6, while NMDA-amphetamine was\n    the most similar pair with a distance of 0.43. The distance for the 5HT2A-amphetamine pair was\n    0.98\n  depends_on:\n  - fig2g-nmda-in-excited-pc-inhibited\n  expected:\n  - quantity: Bhattacharyya distance, 5-HT2A and NMDA\n    value: 6.6\n    tolerance: 0.66\n  - quantity: Bhattacharyya distance, NMDA and amphetamine\n    value: 0.43\n    tolerance: 0.043\n  - quantity: Bhattacharyya distance, 5-HT2A and amphetamine\n    value: 0.98\n    tolerance: 0.098\n  criterion: Each point is one structure's (PC mean standardized rate, IN mean standardized rate)\n    for one drug class, as in Figure 2i. How a cluster is summarized is not stated; the reading\n    is the closed form for two bivariate normal distributions with each cluster's sample mean\n    and covariance (the usual form for continuous clusters, ref. 42). Reproduced when all three\n    are within tolerance; partially reproduced when the order (5-HT2A and NMDA largest, NMDA and\n    amphetamine smallest) holds with values out of tolerance.\n- id: fig3-hfo-increase-psychedelics-not-amphetamine\n  statement: Both 5-HT2A agonists and NMDA antagonists increased HFOs around 150 Hz in amplitude\n    and in detection rate, while amphetamine did not cause HFOs.\n  source: Results, Both classes of psychedelics induced a similar pattern of high-frequency\n    oscillations, paragraph 1; Figures 3e, 3f, S6, S8\n  quote: both 5-HT2A agonists and NMDA antagonists consistently caused strong increases in HFOs\n    around 150 Hz ... HFOs increased both in terms of their amplitude (Fig. 3e and Fig. S6 ) and\n    their prevalence (as measured by the detection rate\n  statistics:\n  - about: detection rate against baseline, per drug and structure\n    test: nested ANOVA\n    p: 0.05\n    p_relation: \"<\"\n  criterion: Bipolar LFPs from all pairs of electrodes in a structure, IRASA spectra in 8-s\n    windows with 50% overlap, in dB fractal, averaged per structure and fitted by the peak model\n    with the detection limits of open details (3) to (5). Amplitude is the fitted a1; detection\n    rate is the fraction of windows with a detection. Each is compared with baseline by the\n    nested ANOVA of the Methods (State, Session, Animal, Hemisphere, Structure). Reproduced when,\n    pooled over structures, amplitude and detection rate rise significantly (p < 0.05) for both\n    5-HT2A and NMDA, and amphetamine's detection rate does not rise significantly; partially\n    reproduced when this holds for detection rate only.\n- id: fig3-amphetamine-gamma\n  statement: Amphetamine increased broad gamma activity (30 to 80 Hz) without causing HFOs.\n  source: Results, Both classes of psychedelics induced a similar pattern of high-frequency\n    oscillations, paragraph 1; Figure 3e\n  quote: In contrast, amphetamine increased broad gamma activity (30–80 Hz) without causing HFOs\n  criterion: The paper reports no test. From the Figure 3e legend, spectra of bipolar LFPs in dB\n    fractal averaged over time and sessions, with bootstrapped 95% confidence intervals\n    (resampling sessions). Reproduced when the amphetamine spectrum's interval lies above the\n    baseline spectrum's over most (more than half) of 30 to 80 Hz, and amphetamine's HFO\n    detection rate is not significantly above baseline (fig3-hfo-increase-psychedelics-not-amphetamine).\n- id: figs8-no-difference-between-psychedelics\n  statement: None of the pairwise comparisons of HFO detection rate between LSD, DOI, ketamine\n    and PCP were significant.\n  source: Figure S8B legend\n  quote: None of the pairwise comparisons between LSD, DOI, ketamine and PCP were significant\n  criterion: A claim of absence, judged on the paper's test, the nested ANOVA for drug\n    comparisons in the Methods (State with the two drugs as levels, Session nested in Animal and\n    State, with Hemisphere and Structure), alpha 0.05, on detection rates in the drug window, for\n    the six pairs of drugs in each structure of Figure S8B. Reproduced when no pair differs\n    significantly in any structure; not reproduced otherwise. Effect sizes are reported.\n- id: fig3g-identical-prevalence-pattern\n  statement: According to the prevalence classes, 5-HT2A agonists and NMDA antagonists increased\n    HFO prevalence in an identical pattern across structures, while the pattern for amphetamine\n    was very similar to baseline.\n  source: Results, Both classes of psychedelics induced a similar pattern of high-frequency\n    oscillations, paragraph 2; Figures 3g, S9\n  quote: According to this classification, 5-HT2A agonists and NMDA antagonists increased HFO\n    prevalence in an identical pattern, while the pattern for the non-psychedelic compound\n    amphetamine was very similar to the baseline pattern\n  depends_on:\n  - fig3-hfo-increase-psychedelics-not-amphetamine\n  criterion: Per structure and condition, the detection rate of each session; classes as defined\n    in the Results and Figure S9 legend (persistent when more than 90% detection in at least 33% of\n    sessions; prevalent when more than 50% in at least 33%; absent when the rate exceeds 5% in no\n    more than 5% of sessions; occasional otherwise). The Results write \"more than 33%\" and \"less\n    than 5%\"; both bounds are run. Reproduced when the 5-HT2A and NMDA classes agree in every\n    structure and the amphetamine classes agree with baseline in all but at most two of the ten\n    structures; partially reproduced when 5-HT2A and NMDA differ in one structure.\n- id: intro-hfo-structures\n  statement: Aberrant HFOs were consistently and specifically present during the psychedelic\n    state in ventral striatum and in medial prefrontal, orbitofrontal and olfactory cortices.\n  source: Introduction, paragraph 5; Figure 3g; Figure 5i legend\n  quote: found that aberrant HFOs were consistently and specifically present during the\n    psychedelic state in ventral striatum and in medial prefrontal, orbitofrontal and olfactory\n    cortices\n  depends_on:\n  - fig3g-identical-prevalence-pattern\n  criterion: With the classes of fig3g-identical-prevalence-pattern, reproduced when ventral\n    striatum, medial prefrontal, orbitofrontal and olfactory cortex are persistent or prevalent\n    under both 5-HT2A and NMDA, and none of them is persistent or prevalent at baseline or under\n    amphetamine. The Figure 5i legend also names dorsal striatum among the structures with\n    prevalent HFOs; its class is reported.\n- id: hfo-frequency-5ht2a-lower\n  statement: HFO frequency was significantly lower for 5-HT2A agonists than for NMDA antagonists\n    (127 against 143 Hz), and lower than that of the sporadic baseline HFOs (137 Hz).\n  source: Results, Both classes of psychedelics induced a similar pattern of high-frequency\n    oscillations, paragraph 3\n  quote: It was significantly lower for 5-HT2A agonists compared to NMDA antagonists (127±10 Hz\n    and 143±13 Hz, respectively; p = 0.0027). For 5-HT2A agonists, the oscillation frequency was\n    also significantly reduced compared to the frequency of the sporadic HFOs that occurred during\n    baseline at 137±13 Hz ( p = 0.0140)\n  statistics:\n  - about: 5-HT2A against NMDA\n    test: nested ANOVA\n    p: 0.0027\n  - about: 5-HT2A against baseline\n    test: nested ANOVA\n    p: 0.014\n  expected:\n  - quantity: HFO frequency, 5-HT2A\n    value: 127\n    tolerance: 10\n    unit: Hz\n  - quantity: HFO frequency, NMDA\n    value: 143\n    tolerance: 13\n    unit: Hz\n  - quantity: HFO frequency, baseline\n    value: 137\n    tolerance: 13\n    unit: Hz\n  criterion: Frequency is the fitted a2 of windows with a detection (open details 3 to 5);\n    tolerances are the paper's stated spread. The test is named in the Methods (Statistics, HFO\n    amplitude and frequency), the nested ANOVA with Session, Animal, Hemisphere and Structure.\n    What a sample is is open, readings (a) each detected window, (b) the median per session,\n    structure and hemisphere. Reproduced when, under one reading, the three means are within\n    tolerance and both comparisons give p < 0.05 in the stated direction; partially reproduced\n    when only the 5-HT2A against NMDA comparison holds.\n- id: fig4-entrained-fraction\n  statement: Spike entrainment to the HFO was common, with 37% of cells entrained during the\n    psychedelic state and 28% during baseline.\n  source: Results, Entrainment of neuronal spiking and HFOs, paragraph 1\n  quote: Entrainment to the HFO was common, with 37% of cells showing entrainment during the\n    psychedelic state (28% during baseline; entrainment was defined as p < 0.001 with a Rayleigh\n    test)\n  expected:\n  - quantity: fraction of cells entrained, psychedelic state\n    value: 37\n    tolerance: 3.7\n    unit: percent\n  - quantity: fraction of cells entrained, baseline\n    value: 28\n    tolerance: 2.8\n    unit: percent\n  criterion: Spike phases from the bandpassed LFP of the other electrodes of the neuron's\n    structure, its own electrode excluded (Spike train analysis); Rayleigh test at alpha 0.001.\n    Open, the band, readings (a) 110 to 190 Hz (Figure 4d and 4f legends) and (b) plus or minus 5\n    Hz around the recording's median HFO frequency, FIR of order 64 with filtfilt (Methods,\n    Instantaneous phase and amplitude). Open, how several electrodes give one phase per spike,\n    readings (i) the circular mean of their phases, (ii) the phase of their mean LFP, (iii) all\n    electrode phases pooled. Psychedelic state is all 5-HT2A and NMDA sessions; baseline is their\n    baseline windows (and, as a variant, all sessions' baselines). Denominator is all units with\n    at least one other electrode in their structure. Reproduced when both fractions are within\n    tolerance under one reading.\n- id: fig4g-preferred-phase\n  statement: Entrained neurons preferred phases about 2 radians before the HFO trough in\n    principal cells, interneurons and unclassified cells.\n  source: Results, Entrainment of neuronal spiking and HFOs, paragraph 3; Figure 4g\n  quote: Histograms of the preferred phase angle showed a clear preference for phases ~2 radians\n    before the HFO trough in PCs, INs and unclassified cells\n  statistics:\n  - about: PC\n    test: Rayleigh test\n    p: 0.002\n  - about: IN\n    test: Rayleigh test\n    p: 0.017\n  - about: X\n    test: Rayleigh test\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - fig4-entrained-fraction\n  expected:\n    quantity: preferred phase before the HFO trough, circular mean over neurons\n    value: 2\n    tolerance: 0.5\n    unit: rad\n  criterion: Preferred phase is the von Mises mean of each neuron's spike phases (circ_vmpar),\n    zero at the HFO trough. Included are neurons with kappa above 0.1 (Figure 4g legend); whether\n    they must also be entrained (Rayleigh p < 0.001) is open, both are run, under the readings of\n    fig4-entrained-fraction. The tolerance of 0.5 rad is half the printed precision of \"~2\n    radians\". Reproduced when, under one reading, the Rayleigh test over preferred phases gives p\n    < 0.05 for each of PC, IN and X and each circular mean lies 1.5 to 2.5 rad before the trough;\n    partially reproduced when this holds for two of the three.\n- id: fig4g-kappa-increase\n  statement: Entrainment strength (mean kappa) rose modestly, by 17%, in the psychedelic state\n    compared with baseline.\n  source: Results, Entrainment of neuronal spiking and HFOs, paragraph 3; Figure 4g legend\n  quote: there was only a modest increase of 17% in the entrainment strength (mean kappa) during\n    the psychedelic state compared to baseline ( p = 0.034, nested ANOVA)\n  statistics:\n  - test: nested ANOVA\n    p: 0.034\n  depends_on:\n  - fig4-entrained-fraction\n  expected:\n    quantity: increase in mean kappa, psychedelic state against baseline\n    value: 17\n    tolerance: 1.7\n    unit: percent\n  criterion: Kappa from circ_vmpar per neuron and state. The set of neurons is open, readings (a)\n    all units of 5-HT2A and NMDA sessions, (b) those with kappa above 0.1, (c) the entrained\n    ones; the factors of the nested ANOVA are not given for this test, and those for population\n    rates (State, Session nested in Animal, Neuron) are used. Reproduced when, under one reading,\n    the increase is within tolerance and p < 0.05; partially reproduced when the increase is\n    significant and out of tolerance.\n- id: fig4g-kappa-no-class-difference\n  statement: Entrainment strength did not differ between the 5-HT2A and NMDA conditions.\n  source: Results, Entrainment of neuronal spiking and HFOs, paragraph 3; Figure 4g legend\n  quote: We found no significant difference between the 5-HT2A and NMDA conditions in terms of\n    entrainment strength ( p = 0.53, nested ANOVA)\n  statistics:\n  - test: nested ANOVA\n    p: 0.53\n  depends_on:\n  - fig4g-kappa-increase\n  criterion: A claim of absence, judged on the paper's test, the nested ANOVA with State levels\n    5-HT2A and NMDA and Session nested in Animal and State (Methods), alpha 0.05, on drug-window\n    kappa, with the neuron set of the reading used in fig4g-kappa-increase. Reproduced when p is\n    0.05 or above; not reproduced otherwise. The difference in mean kappa is reported.\n- id: table-s3-vstr-taa-pc-kappa\n  statement: Principal cells of ventral striatum were the most strongly entrained (mean kappa\n    0.27), and principal cells of the temporal association area were also strongly entrained\n    (0.24).\n  source: Results, Entrainment of neuronal spiking and HFOs, paragraph 4; Table S3\n  quote: The PC population of ventral striatum had the strongest entrainment with a mean kappa of\n    0.27. Surprisingly, PCs in the temporal association area were also strongly entrained (kappa =\n    0.24)\n  depends_on:\n  - fig4-entrained-fraction\n  - fig2g-nmda-in-excited-pc-inhibited\n  expected:\n  - quantity: mean kappa, ventral striatum PCs, psychedelic state\n    value: 0.27\n    tolerance: 0.06\n  - quantity: mean kappa, temporal association area PCs, psychedelic state\n    value: 0.24\n    tolerance: 0.04\n  criterion: Tolerances are the SEMs of Table S3. Mean kappa per structure and cell class over all\n    units of 5-HT2A and NMDA sessions, under the readings of fig4-entrained-fraction. Reproduced\n    when both are within tolerance and ventral striatum PCs have the highest mean kappa of the\n    populations in Table S3; partially reproduced when both are within tolerance only.\n- id: fig5b-spindle-length\n  statement: HFO amplitude autocorrelograms had a single smooth peak with a full width at half\n    maximum of about 50 ms, consistent with spindles of about 50 ms.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 2; Figure 5b\n  quote: The autocorrelograms of the instantaneous amplitudes were consistent with a typical\n    spindle length of about 50 ms (the autocorrelation function had a smooth peak with FWHM =\n    50±18 ms\n  expected:\n    quantity: FWHM of the amplitude autocorrelogram\n    value: 50\n    tolerance: 18\n    unit: ms\n  criterion: Instantaneous amplitude from monopolar LFPs bandpassed plus or minus 5 Hz around the\n    recording's median HFO frequency (64-order FIR, filtfilt, Hilbert); autocorrelation in 60-s\n    windows averaged over windows, channels with median amplitude above 15 uV during the drug\n    window of 5-HT2A and NMDA sessions (Methods, Instantaneous phase and amplitude). Whether the\n    mean is removed before correlation is not stated; the correlation coefficient (mean removed)\n    is used as a standard choice. Reproduced when the mean FWHM over channels is within\n    tolerance.\n- id: fig5c-amplitude-correlation-within-between\n  statement: HFO amplitude was more strongly correlated within structures than between them\n    (median 0.82 against 0.40).\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 2; Figure 5c\n  quote: Cross-correlograms of the instantaneous amplitudes confirmed that the amplitude\n    modulation was generally more strongly correlated within structures than between structures\n    (median correlation coefficient 0.82±0.10 and 0.40±0.15, respectively; p < 0.001, Wilcoxon\n    rank sum\n  statistics:\n  - test: Wilcoxon rank sum\n    p: 0.001\n    p_relation: \"<\"\n    n: 1032 channel pairs\n  expected:\n  - quantity: median peak amplitude cross-correlation, within structures\n    value: 0.82\n    tolerance: 0.1\n  - quantity: median peak amplitude cross-correlation, between structures\n    value: 0.4\n    tolerance: 0.15\n  criterion: Peak of the amplitude cross-correlogram per electrode pair (60-s windows averaged),\n    drug windows of 5-HT2A and NMDA sessions; tolerances are the stated spread. Which channels\n    have \"clear HFOs\" is open, readings (a) median amplitude above 15 uV, as for the\n    autocorrelations, (b) above 5 uV, as for the phase analysis. The unit compared is open,\n    readings (i) electrode pairs (n = 1032 in the Figure 5c legend), (ii) structure combinations\n    averaged (the dots of Figure 5c). Reproduced when, under one reading, both medians are within\n    tolerance and the rank sum test gives p < 0.001.\n- id: fig5c-strong-between-structure-pairs\n  statement: Some structure pairs showed amplitude co-modulation as strong as within structures\n    (above 0.7), namely among olfactory cortex, ventral striatum and orbitofrontal cortex, and\n    between medial prefrontal cortex and ventral striatum.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 2; Figure 5c\n  quote: These strong amplitude correlations were found between olfactory cortex, ventral\n    striatum and orbitofrontal cortex, as well as between medial prefrontal cortex and ventral\n    striatum\n  depends_on:\n  - fig5c-amplitude-correlation-within-between\n  criterion: Mean peak cross-correlation per pair of structures, as the dots of Figure 5c, under\n    the readings of fig5c-amplitude-correlation-within-between. Reproduced when the pairs above\n    0.7 include OC with vStr, OC with OFC, vStr with OFC and mPFC with vStr; partially reproduced\n    when at least two of these four are above 0.7. Other pairs above 0.7 are reported.\n- id: fig5d-frequency-comodulation\n  statement: HFO frequency was very similar in different structures at the same time, despite\n    large variation between individuals and conditions.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 3; Figure 5d\n  quote: The oscillation frequency was remarkably similar in different brain structures when\n    comparing simultaneous oscillations at different sites, despite large variations between\n    individuals and between conditions\n  depends_on:\n  - fig3-hfo-increase-psychedelics-not-amphetamine\n  criterion: The paper gives no number. Pairs of a2 values from two structures in the same 8-s\n    window, where both detect an HFO, in 5-HT2A and NMDA drug windows (Figure 5d legend). This\n    file's reading of the contrast the sentence makes - reproduced when the median absolute\n    difference of simultaneous frequencies is less than half the median absolute difference of\n    the same structure pairs' frequencies drawn from different sessions.\n- id: fig5f-near-zero-phase\n  statement: In electrode pairs with detectable HFOs, 86% had a non-random phase difference\n    (kappa above 1, against 71% at baseline), the median kappa rose by 47% from baseline, and 95%\n    of the phase-locked pairs had an absolute phase difference below pi/4.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 3; Figures 5f, S11\n  quote: most pairs had a non-random phase difference (86% with kappa>1, compared to 71% on\n    baseline; the median kappa increased by 47% compared to baseline, p < 0.001, Wilcoxon signed\n    rank), and 95 % of those pairs had an absolute phase difference smaller than pi/4\n  statistics:\n  - about: kappa, drug against baseline\n    test: Wilcoxon signed rank\n    p: 0.001\n    p_relation: \"<\"\n    n: 6237 electrode pairs\n  expected:\n  - quantity: pairs with kappa above 1, psychedelic state\n    value: 86\n    tolerance: 8.6\n    unit: percent\n  - quantity: pairs with kappa above 1, baseline\n    value: 71\n    tolerance: 7.1\n    unit: percent\n  - quantity: increase in median kappa from baseline\n    value: 47\n    tolerance: 4.7\n    unit: percent\n  - quantity: phase-locked pairs with absolute phase difference below pi/4\n    value: 95\n    tolerance: 9.5\n    unit: percent\n  criterion: Instantaneous phase from monopolar LFPs bandpassed plus or minus 5 Hz around the\n    recording's median HFO frequency; per electrode pair, the circular mean of the phase\n    difference (circ_mean) and kappa of the von Mises distribution (Methods). Pairs are all pairs\n    of electrodes in a 5-HT2A or NMDA session with median HFO amplitude above 5 uV (n = 6237),\n    drug window; the same pairs at baseline for the signed rank test. Whether the amplitude\n    criterion applies to both electrodes (a) or to the pair's mean (b) is open. Reproduced when\n    all four values are within tolerance and p < 0.001 under one reading.\n- id: fig5f-phase-inversion\n  statement: About 2% of phase-locked electrode pairs were phase inverted, found in several\n    structures including olfactory bulb, olfactory cortex, orbitofrontal cortex, medial\n    prefrontal cortex and ventral striatum, indicating local HFO generators.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 4; Figures 5f, 5h\n  quote: Such inversions were indeed found in about 2% of intrastructural electrode pairs (defined\n    as an absolute phase difference larger than 3π/4 and κ > 1 ; see the red group in Fig. 5f )\n    and in several structures\n  depends_on:\n  - fig5f-near-zero-phase\n  expected:\n    quantity: inverted pairs\n    value: 2\n    tolerance: 0.5\n    unit: percent\n  criterion: Inverted means absolute mean phase difference above 3pi/4 and kappa above 1\n    (Methods). The tolerance is half the last printed digit, as 10% (0.2 points) is below the\n    printed precision. The denominator is open, readings (a) intrastructural pairs (Results),\n    (b) all pairs with kappa above 1 (Figure 5f legend). Reproduced when, under one reading, the\n    fraction is within tolerance and inverted pairs occur in at least three of the five named\n    structures (olfactory bulb by the labels EPl, Gl, GrO, Mi of Table S1).\n- id: fig5g-ob-phase-lags-small\n  statement: Relative to the olfactory bulb, HFO phase deviated little from zero in all\n    structures (0.001 to 0.45 rad), corresponding to delays under 1 ms.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 3; Figure 5g\n  quote: When we compared the phase of the olfactory bulb to different structures, we saw small\n    deviations from zero in all structures (ranging from 0.001 to 0.45 radians, corresponding to\n    temporal delays of <1 ms\n  statistics:\n  - about: median phase difference against zero, per structure\n    test: Wilcoxon signed rank\n    p: 0.05\n    p_relation: \"<\"\n    n: 1686 electrode pairs\n  depends_on:\n  - fig5f-near-zero-phase\n  expected:\n  - quantity: smallest absolute median phase difference to olfactory bulb across structures\n    value: 0.001\n    tolerance: 0.0001\n    unit: rad\n  - quantity: largest absolute median phase difference to olfactory bulb across structures\n    value: 0.45\n    tolerance: 0.045\n    unit: rad\n  criterion: Pairs of one olfactory bulb electrode (labels EPl, Gl, GrO, Mi) with an electrode in\n    OC, vStr, dStr, OFC or mPFC (Figure 5g), mean phase difference per pair, positive when the\n    structure leads; median per structure. The Methods exclude pairs with resultant length below\n    0.5 from averages, while Figure 5g plots all pairs (n = 1686); both are run. The claim holds\n    (reproduced) when every structure's absolute median lies in the reported range widened by 10%\n    of each bound (0.0009 to 0.495 rad) and its delay, phase over 2 pi times the HFO frequency, is\n    under 1 ms. Partially reproduced when all delays are under 1 ms but a median falls outside the\n    range. Which medians differ from zero (signed rank) is reported.\n- id: fig5i-granger-peak-shift\n  statement: The dominant Granger causality peak lay mostly in the low gamma band (around 40 Hz)\n    at baseline and mostly in the HFO band (around 150 Hz) in the psychedelic state.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 5; Figure 5i\n  quote: During baseline, the peak of the Granger causality was mostly in the low gamma band, while\n    it was mostly in the HFO band during the psychedelic state\n  criterion: Frequency-domain Granger causality between bipolar LFPs of different structures with\n    BSMART one_bi_ga, 500-ms windows, model order 5; highest peak by findpeaks with default\n    settings (Methods). Pairs from OC, OFC, mPFC, vStr and dStr with peak value above 0.2\n    (Figure 5i legend). The 500-ms windows are read as non-overlapping segments of the 30-min\n    window treated as trials, the use one_bi_ga is built for; this is a standard choice. Bands\n    from the Results, gamma 25 to 75 Hz and HFO the recording's HFO frequency plus or minus 10\n    Hz. Reproduced when at baseline more peaks fall in the gamma band than the HFO band, and in\n    the psychedelic state more fall in the HFO band than the gamma band.\n- id: fig5-granger-hfo-increase\n  statement: Mean Granger causality in the HFO band rose by 97% from baseline, while it did not\n    change significantly in the gamma band.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 5\n  quote: The mean Granger causality in the HFO band (HFO frequency ±10 Hz) increased by 97%\n    compared to baseline ( p < 0.001, Wilcoxon rank sum), while it was not significantly changed\n    in the gamma band (25–75 Hz; p = 0.34)\n  statistics:\n  - about: HFO band\n    test: Wilcoxon rank sum\n    p: 0.001\n    p_relation: \"<\"\n  - about: gamma band\n    test: Wilcoxon rank sum\n    p: 0.34\n  depends_on:\n  - fig5i-granger-peak-shift\n  expected:\n    quantity: increase in mean HFO-band Granger causality\n    value: 97\n    tolerance: 9.7\n    unit: percent\n  criterion: Granger spectra as in fig5i-granger-peak-shift, 5-HT2A and NMDA sessions, drug\n    against baseline windows. Open, the measure per pair, readings (a) the spectrum averaged over\n    the band, (b) the peak value within the band; open, the pairs, readings (i) all\n    between-structure bipolar pairs, (ii) the pairs of Figure 5i (prevalent HFO structures, peak\n    above 0.2). Reproduced when, under one reading, the HFO-band increase is within tolerance with\n    p < 0.001 and the gamma band shows no significant change (rank sum, alpha 0.05, the paper's\n    test for the absence); partially reproduced when the HFO increase is significant but out of\n    tolerance, with gamma unchanged.\n- id: fig5k-vstr-to-mpfc-strongest\n  statement: Granger causality in the HFO band was clearly strongest from ventral striatum to\n    medial prefrontal cortex.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 5; Figure 5k\n  quote: A structure-by-structure analysis revealed that the Granger causality was clearly\n    strongest from ventral striatum to mPFC\n  depends_on:\n  - fig5i-granger-peak-shift\n  criterion: For each directed pair of co-recorded structures with clear HFOs, the median of the\n    HFO-band Granger peak amplitude over all relevant bipolar pairs in the psychedelic state\n    (Methods, Granger causality; Figure 5k legend). Reproduced when vStr to mPFC has the highest\n    median; partially reproduced when it is second.\n- id: summary-hfo-network\n  statement: In the psychedelic state, olfactory bulb, olfactory cortex, ventral striatum,\n    orbitofrontal cortex and medial prefrontal cortex form a network tightly coupled in the HFO\n    band.\n  source: Results, Psychedelics-induced HFOs were phase-synchronized between ventral striatum and\n    several cortical areas, paragraph 6\n  quote: In the psychedelic state, we have identified a network consisting of the olfactory bulb,\n    the olfactory cortex, the ventral striatum, the orbitofrontal cortex and the medial prefrontal\n    cortex that are tightly coupled in the HFO band\n  depends_on:\n  - fig5f-near-zero-phase\n  - fig5g-ob-phase-lags-small\n  - fig5-granger-hfo-increase\n  - fig5k-vstr-to-mpfc-strongest\n  criterion: The summary rests on the claims it depends on. Reproduced when all are reproduced;\n    partially reproduced when fig5f-near-zero-phase and fig5g-ob-phase-lags-small are reproduced\n    and either Granger claim is not; not reproduced otherwise.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/brys-2023.yaml paper/10.1038-s42003-023-05093-6.txt; grep -n ": .*: \|—\|rather" claims/brys-2023.yaml | grep -v "^[0-9]*:#" | grep -v "^[0-9]*: *[a-z_]*: [\"0-9]" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('claims/brys-2023.yaml'));s=json.load(open('schemas/claims.schema.json'))
jsonschema.validate(d,s);print('ok',len(d['claims']),sum('criterion' in c for c in d['claims']),sum('statistics' in c for c in d['claims']),sum('expected' in c for c in d['claims']))
ids={c['id'] for c in d['claims']}
print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])"; git status --short
```

```
ok 31 31 14 14
[]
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
?? claims/brys-2023.yaml
?? scripts
```

**Agent**

I wrote `claims/brys-2023.yaml` with 31 claims. The quote checker reports 31 quotes and 0 problems, and the file validates against the claims schema. Nothing is committed.

**Text read**
- The version of record, from Europe PMC (PMC10372079): main text, figure legends and Methods.
- The Supplementary Information PDF as extracted text: Tables S1 to S7 and Figures S1 to S12.
- I did not read Supplementary Data 1 (source data). There is no PDF of the main article.

**Code**
- The analysis code is "available upon reasonable request", so it is not public.
- I read the two linked repositories. `NRC-Lund/htrdetector` at fcd6395 agrees with the Methods for head-twitch detection; its demo uses a threshold of 0.3, and I followed the paper's 0.4. `NRC-Lund/ct-tools` at b07d645 covers electrode localisation only and settles no analysis choice.

**Counts**
- 31 claims, all with quotes.
- 14 claims carry statistics (19 statistical values), 14 have expected values, and all 31 have criteria.
- Three are claims of absence: no behaviour shared by both drug classes, no difference in HFO detection rate between the four psychedelics (Figure S8B), and no difference in entrainment strength between the 5-HT2A and NMDA classes.
- All claims use the dataset; there is no outside data.

**Details left open, with the readings named**
- **Drug grouping:** tested per class as the figures show; per drug, as the Methods' "for each drug" says, is a variant.
- **Nested ANOVA:** Matlab anovan, or an equivalent mixed model.
- **Missing equations:** the text drops the dB fractal formula and the peak model. I read dB fractal as 10·log10(S/S_fractal), and the model as the Gaussian from the Figure S7 legend plus a linear background for a4 and a5. IRASA resampling factors and the fitting range are standard choices.
- **HFO detection:** the thresholds are called "typical", so they may have varied; I used the stated values. Detection per hemisphere or with both hemispheres pooled.
- **HFO frequency:** a sample is either one detected window or the median per session.
- **Spike phase:** the band is 110 to 190 Hz or ±5 Hz around the HFO frequency. One phase per spike from several electrodes by circular mean, mean LFP, or pooling.
- **Neuron sets:** for preferred phase and kappa, either all units, units with kappa above 0.1, or entrained units.
- **Amplitude cross-correlation:** "clear HFO" channels above 15 µV or above 5 µV; compared per electrode pair or per structure combination.
- **Phase analysis:** the 5 µV criterion applies to both electrodes or to the pair's mean. Pairs with r below 0.5 excluded or included. The denominator for phase inversions is intrastructural pairs or all pairs with κ above 1.
- **Granger causality:** band mean or peak value within the band; all pairs, or only the Figure 5i pairs.
- **Thalamus comparison:** the test is not named; nested ANOVA or Wilcoxon rank sum.
- **Bhattacharyya distance:** read as the closed form between two bivariate normals fitted to each cluster.
- **Cell classification:** features standardized or not.
- **Prevalence classes:** the Results and the Figure S9 legend give slightly different bounds ("more than 33%" against "at least 33%"; "less than 5%" against "no more than 5%"); both are run.

**Inconsistencies and gaps in the paper**
- The Figure 2i legend says NMDA and amphetamine give IN inhibition and PC excitation. The Results say the opposite three times. The claim follows the Results.
- The paper reports 365 units; the EBRAINS description says 354, and that the data are cut to 30-minute baseline and drug windows.
- Without the main-article PDF, I could not read the per-structure classes in Figure 3g or the values in Figure 5k.
- Table S2 is garbled in the extracted text, and no claim needed it.
- Nothing a claim required is missing.

## End of run

16 turns, 5 minutes, $1.68 at API prices, result: success.
