# erb-2018 · claims · run 49483869246

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools
```

```
<persisted-output>
Output too large (57.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/40496db4-e7f0-4212-8305-7f8abcefbd4d/tool-results/bha2rvw6b.txt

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

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper claims tools
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 512 more lines not kept]
```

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
cat claims/fouke-2025.yaml; head -30 paper/10.1093-cercor-bhy243.txt; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhy243.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhy243.txt",
 "offset": 983,
 "limit": 860
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text and supplement are present; no code is linked. Now checking the dataset record and a format example for EBRAINS.

**Agent calls Bash**

```bash
cat papers/datasets/erb-2018.yaml 2>/dev/null; grep -rl "ebrains" claims/*.yaml | head -3; grep -rn "1CC5-0BE\|1cc5-0be" --include=*.yaml --include=*.json -il . 2>/dev/null | grep -v "^./transcripts" | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/cercor/bhy243
title: Homology and Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex
datasets:
- archive: ebrains
  id: 1cc5-0be
  relation: primary
claims/nagelhus-2023.yaml
claims/reichmann-2022.yaml
./targets/ebrains_choices.yaml
./targets/ebrains.json
./papers/match/ebrains-1cc5-0be.yaml
./papers/manifest.yaml
./papers/datasets/erb-2018.yaml
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-1cc5-0be.yaml; python -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  s=json.dumps(t)
  if '1cc5-0be' in s.lower(): print(json.dumps(t,indent=1)[:3000])
"; head -20 claims/nagelhus-2023.yaml
```

```
# Whether each paper EBRAINS:1cc5-0be names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 1cc5-0be
date: '2026-12-15'
papers:
- doi: 10.1093/cercor/bhy243
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset holds the macaque fMRI of the paper's three monkeys (M1 to M3), so the monkey maps and decoding can be tested on it. The human 7 T data the paper compares against come from Santoro et al. 2014 and 2017 and are not in this dataset, so the cross-species comparisons cannot be reproduced from it alone.
  evidence:
  - source: Materials and Methods, Subjects
    quote: Three adult rhesus monkeys participated in the experiment
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A4 "^dataset:" claims/nagelhus-2023.yaml claims/reichmann-2022.yaml; grep -n "data: elsewhere" -B2 -A6 claims/*.yaml | head -40; sed -n 1,60p tools/claims_check.py
```

```
claims/nagelhus-2023.yaml:136:dataset:
claims/nagelhus-2023.yaml-137-  archive: ebrains
claims/nagelhus-2023.yaml-138-  id: Q0FG-1X8
claims/nagelhus-2023.yaml-139-  doi: 10.25493/Q0FG-1X8
claims/nagelhus-2023.yaml-140-paper: doi:10.1016/j.neuron.2023.04.008
claims/adams-2017.yaml-289-    not taking Levodopa, and with at least 500 keystrokes) was used to validate the accuracy of
claims/adams-2017.yaml-290-    the ML predictions
claims/adams-2017.yaml:291:  data: elsewhere
claims/adams-2017.yaml-292-  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
claims/adams-2017.yaml-293-  expected:
claims/adams-2017.yaml-294-  - quantity: Group B participants
claims/adams-2017.yaml-295-    value: 50
claims/adams-2017.yaml-296-    tolerance: 5
claims/adams-2017.yaml-297-  - quantity: Group B PD participants
--
claims/aimon-2019.yaml-65-    and from 6 to 35 μm axially for 20x 1.0 NA objective and varying from 2 to 7 μm laterally and
claims/aimon-2019.yaml-66-    from 4 to 22 μm axially for 40x 0.8 NA objective
claims/aimon-2019.yaml:67:  data: elsewhere
claims/aimon-2019.yaml-68-  where: The bead widths are in the paper's S1 Data (sheet Figure S2; under paper/ as the .s037.xlsx
claims/aimon-2019.yaml-69-    supplement); the paper deposits no bead recordings in CRCNS fly-1.
[... 85 more lines not kept]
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
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:11000])"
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

**Agent**

The full text, Methods and supplement legends are all present. The paper links no analysis code. Next I'm writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/erb-2018.yaml",
 "content": "# Claims for Erb, Armendariz, De Martino, Goebel, Vanduffel & Formisano (2019), \"Homology and\n# Specificity of Natural Sound-Encoding in Human and Monkey Auditory Cortex\", Cerebral Cortex 29(9),\n# 3636-3650 (doi:10.1093/cercor/bhy243), tested on EBRAINS dataset 10.25493/1CC5-0BE.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read: the version of record, from the PDF supplied by a person, as extracted to\n# paper/10.1093-cercor-bhy243.txt: main text, Materials and Methods, figure legends, and the\n# supplement (bhy243_supplementary_material.pdf, the figures and legends of Supplementary Figures\n# S1 to S8). The supplement holds figures and legends only; it adds no methods or statistics.\n#\n# Code: the paper links no analysis code. It names the software used: BrainVoyager QX and\n# BrainVoyager 20 (preprocessing, cortex-based alignment, surface maps), the NSL Tools package\n# (http://www.isr.umd.edu/Labs/NSL/Software.htm) and \"customized Matlab code\" (not provided) for the\n# sound features, and GLMdenoise (Kay et al. 2013) for denoising. No repository was read.\n#\n# Data the paper used. Macaque: three adult rhesus monkeys (M1 to M3; 2 females; 6 to 8 years),\n# awake, passive fixation, contrast-agent (MION) fMRI at 3 T with implanted 8-channel coils, TR 2600\n# ms, TA 1200 ms, TE 30 ms, 33 slices, 0.75 mm isotropic voxels, sounds in the 1400 ms silent gap.\n# Runs collected over 4 days (M1 60, M2 80, M3 57; about 10 min each); runs with too much movement\n# were discarded; in M2 the 20 runs with the lowest t-values to sounds were excluded, leaving 60.\n# Stimuli: 168 natural sounds (speech and vocal sounds, animal cries including 5 monkey calls, music,\n# tool and environmental sounds), 1000 ms, 16 kHz, RMS-equalized; 144 train sounds (a set of 6 train\n# runs, each sound 3 times per set) and 24 test sounds (a set of 2 test runs, each sound 6 times per\n# set); zero trials 6% (train) and 5% (test). Anatomy: T1-weighted MPRAGE at 0.4 mm, 12 to 15 volumes\n# averaged per session, acquired before coil implantation. Measured variables: the functional\n# volumes, sound onsets and identities, and the anatomy. Human: 7 T fMRI of the same stimuli and\n# paradigm from Santoro et al. 2014 (maps, Figs 1C, 2D, 2E) and Santoro et al. 2017 (5 subjects,\n# 10 hemispheres, reanalyzed here with the macaque sound decomposition, Fig. 3B, Figs S6B, S8).\n#\n# The EBRAINS dataset is described as holding \"fMRI nifti files for three monkey subjects\". The human\n# data are not in it, and the paper names no archive for them: claims on human data alone are\n# data: elsewhere, and the cross-species comparisons are data: with_inputs. The stimulus sounds, from\n# which every sound feature is computed, are the paper's own deposit at Dryad\n# (dx.doi.org/10.5061/dryad.np4hs, Methods, Stimuli and Experimental Procedure); every macaque claim\n# needs them, so those claims are data: with_inputs as well. The author pins both.\n#\n# Common method (Materials and Methods unless stated). Preprocessing: slice scan-time correction\n# (sinc), 3D motion correction, high-pass filter of 5 (M1), 10 (M2) or 15 (M3) cycles per time course,\n# manual coregistration to the anatomy. Responses: a voxel-wise GLM with one predictor per sound,\n# with the HRF estimated by deconvolution of all sounds as one condition for M1 and a canonical HRF\n# for M2 and M3, its sign inverted for MION; GLMdenoise noise regressors for M1 only. Voxels kept:\n# t > 3 (M1) or t > 1 (M2, M3) for all sounds against baseline, inside an anatomically defined mask of\n# auditory core and belt. Sound features (Chi et al. 2005 model, NSL Tools): 128 log-spaced filters\n# over 180 to 7040 Hz (Q10dB = 3), hair-cell band-pass, midbrain derivative, half-wave rectification\n# and 4 ms integration, then 2D modulation filters, magnitude averaged over time and over upward and\n# downward directions. Encoding features: spectral modulation 0.5, 1, 2, 4 cyc/oct, temporal\n# modulation 1, 3, 9, 27 Hz, frequency 232 to 5746 Hz in 8 constant-octave bands (128 features); the\n# tonotopy model uses the 128-channel spectrogram averaged over time. Encoding: z-scored features and\n# responses, kernel ridge regression per voxel with lambda chosen by generalized cross-validation over\n# 32 values from 10^0.5 to 10^11 (log step 0.33), repeated 5 times leaving 10 random training sounds\n# out, coefficients averaged. Identification: predicted test patterns correlated with all measured\n# test patterns, score m = 1 - (rank - 1)/(Ntest - 1), mean over test sounds; null from 200\n# permutations of the stimulus labels, the same for all voxels, lambda fixed. Preferred features:\n# argmax of the marginal sums of the coefficients (CF, CTM, CSM). Decoding features: 7 spectral\n# modulations (0.3, 0.5, 0.7, 1.1, 1.7, 2.6, 4 cyc/oct) x 12 temporal modulations (1, 1.5, 2.4, 3.7,\n# 5.7, 8.8, 13.6, 21, 32.5, 50.3, 77.7, 120 Hz) x 60 frequencies = 5040 features. Decoding: per\n# feature, kernel ridge regression of the feature on the multivoxel pattern with a bias, lambda by\n# generalized cross-validation over 42 values from 10^4.4 to 10^8.5 (log step 0.1), trained on train\n# runs, tested on test runs; accuracy is Pearson's r between decoded and actual feature over test\n# sounds; Fisher z for statistics; per-feature null from 500 label permutations. Marginal profiles\n# average the MTF over the other two dimensions; ROIs CM/CL, A1 and R/RT from the reversals of each\n# monkey's tonotopic map. Post hoc tests compare pooled bins with a Wilcoxon signed-rank test across\n# hemispheres; species comparisons use 2-way ANOVAs (species x bin).\n#\n# Details the paper leaves open, with the readings it allows (referred to as O1 to O12 below).\n# O1 Per-sound responses. The paper does not say whether betas are estimated once over all train (or\n#   test) runs or per run or per set of runs and averaged; \"the features' predictions from the test\n#   sets were concatenated\" suggests several test sets. Readings: (a) one beta per sound over all\n#   train runs and one over all test runs; (b) one beta per sound per set of runs (6 train or 2 test\n#   runs), training on all train sets and concatenating predictions over test sets.\n# O2 HRF. The deconvolution length for M1 and the canonical HRF for M2 and M3 are not given. Standard\n#   choices: a deconvolution over the 2 to 4 TR interstimulus interval plus a few TRs (state the lags),\n#   and the BrainVoyager two-gamma HRF with default parameters. These may shift accuracies slightly.\n# O3 Run selection. The movement criterion for discarding runs is not given. Readings: (a) the runs as\n#   deposited, if the dataset holds only the analysed runs; (b) a stated motion threshold. For M2 the\n#   20 runs with the lowest t inside a bilateral auditory mask are dropped as the Methods say.\n# O4 Auditory core and belt mask. Not given or cited. Readings: (a) a mask in the dataset, if any; (b) a\n#   mask of the superior temporal plane drawn on each anatomy, with the drawing stated. This can change\n#   the outcome and is recorded as an assumption.\n# O5 ROIs. CM/CL, A1, R/RT are drawn from each monkey's tonotopic reversals (Fig. 1B, Fig. S3, Fig. S7A);\n#   the borders are judged by eye. Readings: (a) ROIs in the dataset, if any; (b) ROIs drawn from the\n#   reproduced CF maps at the reversals, stated with figures.\n# O6 The 60 decoding frequencies. How the 128 channels become 60 is not said. Readings: (a) 60\n#   constant-octave bands over 180 to 7040 Hz, averaging channels as in the encoding (Santoro et al.\n#   2014); (b) every second or so channel, subsampled to 60 log-spaced centres. The 8 low (0.3 to\n#   0.5 kHz), mid (0.7 to 1 kHz) and high (2.1 to 3.2 kHz) bins of the post hoc tests are then the 8\n#   frequencies nearest each range.\n# O7 Unit and summary of whole-cortex decoding. The Methods test \"across all hemispheres\"; the Fig.\n#   S6 legend gives the macaque profile as \"the median of the three monkeys\", the Results and Methods\n#   give group profiles as means. Readings: per hemisphere decoders over all kept voxels, the group\n#   profile as (a) the mean or (b) the median over hemispheres (or monkeys).\n# O8 Whole-cortex temporal profile. The Methods define the rate bins separately below and above 2 kHz;\n#   the whole-cortex result (Fig. S6A) does not say which frequencies enter. Readings: (a) the marginal\n#   over all 60 frequencies; (b) over frequencies below 2 kHz only.\n# O9 Fisher z. Correlations are Fisher-transformed \"and pooled\"; whether before or after averaging into\n#   marginal profiles is open. Readings: (a) average r, then transform; (b) transform, then average.\n# O10 Pairing of the signed-rank tests. The paper gives no n. The reported z values fit pairs formed\n#   by hemisphere and matched bin: for the macaque temporal tests, 6 hemispheres x 3 rate pairs = 18\n#   pairs, whose largest possible z is 3.72, the CM/CL value; for the human tests 10 x 3 = 30; for\n#   spectral scales 6 x 2 = 12; for frequency 6 x 8 = 48. Bins are paired in ascending order (2.4 with\n#   32.5, 3.7 with 50.3, 5.7 with 77.7 Hz; 1 with 50.3, 1.5 with 77.7, 2.4 with 120 Hz; 0.3 with 2.6,\n#   0.5 with 4 cyc/oct). This reading is taken from the reported statistics, not stated in the paper.\n# O11 The 2-way ANOVAs. The paper reports F[1,95] and F[1,255]: 16 hemispheres (6 macaque, 10 human)\n#   x 6 rate bins = 96 values and x 16 frequency bins = 256 values, so the reported df equals N - 1,\n#   not the error df N - 4. Read as an ordinary between-groups ANOVA on hemisphere x bin values; type\n#   II and type III sums of squares are both shown.\n# O12 Map correlations and topography. The voxel correlations of CF, CTM and CSM are per monkey, over\n#   kept voxels of both hemispheres (reading a) or over surface vertices after projection (reading b).\n#   The topography claims are judged by eye in the paper (no test); the criteria below fix a measure.\n#\n# Not in the paper: the acquisition of the T2-weighted images used for the myelin maps (Fig. S4)\n# is not described; only T1-weighted acquisition is.\nschema_version: 2\npaper: doi:10.1093/cercor/bhy243\nclaims:\n- id: fig1a-modulation-model-above-chance\n  statement: >-\n    The sound identification accuracy of the frequency-specific modulation model on held-out test\n    sounds is above chance in each monkey (P < 0.005 for M1, P = 0.04 for M2 and M3, permutation test).\n  source: Results, Single-Voxel MTFs, paragraph 3; Figure 1A\n  quote: >-\n    The sound identification accuracy of the modulation model was significantly higher than chance\n    for each individual monkey (Fig. 1A, P < 0.005 for monkey M1, P = 0.04 for M2 and M3;\n    permutation test)\n  statistics:\n  - about: M1\n    test: permutation test\n    p: 0.005\n    p_relation: \"<\"\n  - about: M2 and M3\n    test: permutation test\n    p: 0.04\n  data: with_inputs\n  criterion: >-\n    Encoding and identification as the Methods give them (opening comment), under readings O1 to\n    O4. The p-value is the fraction of 200 label permutations (the same permutation for all voxels,\n    lambda fixed at its unpermuted value) with accuracy at or above the observed one. The paper gives\n    accuracies per hemisphere (Fig. 1A) and p per monkey; readings for the per-monkey test are (a)\n    identification over the kept voxels of both hemispheres together, (b) the mean of the two\n    hemispheres' accuracies against the same mean under each permutation. Reproduced when, under one\n    reading, p < 0.05 in all three monkeys; partially reproduced in two.\n- id: fig1a-tonotopy-model-above-chance\n  statement: >-\n    The tonotopy model identifies test sounds above chance in M1 (P = 0.02) and M3 (P < 0.005), with a\n    trend in M2 (P = 0.07).\n  source: Results, Single-Voxel MTFs, paragraph 3; Figure 1A\n  quote: >-\n    The tonotopy model performed significantly above chance for monkeys M1 (P = 0.02) and M3\n    (P < 0.005) and showed a trend for performance above chance for monkey M2 (P = 0.07; permutation\n    test)\n  statistics:\n  - about: M1\n    test: permutation test\n    p: 0.02\n  - about: M3\n    test: permutation test\n    p: 0.005\n    p_relation: \"<\"\n  - about: M2\n    test: permutation test\n    p: 0.07\n  data: with_inputs\n  criterion: >-\n    As fig1a-modulation-model-above-chance, with the 128-channel time-averaged spectrogram as features\n    (Methods, Extraction of the Sounds' Frequency Content). Reproduced when, under one reading, p < 0.05\n    in M1 and M3; the M2 value is reported.\n- id: fig1a-modulation-beats-tonotopy\n  statement: >-\n    Across the 6 hemispheres the modulation model identifies sounds better than the tonotopy model\n    (median 0.56, range 0.52 to 0.69, against 0.54, range 0.47 to 0.68; z = 2.21, P = 0.028).\n  source: Results, Single-Voxel MTFs, paragraph 3; Figure 1A\n  quote: >-\n    The modulation model (median [range] = 0.56 [0.52 0.69]) had significantly higher sound\n    identification accuracies than the tonotopy model (median [range] = 0.54 [0.47 0.68]; z = 2.21;\n    P = 0.028)\n  statistics:\n  - test: 2-tailed Wilcoxon signed-rank test\n    statistic: z = 2.21\n    p: 0.028\n    n: 6 hemispheres of 3 monkeys\n  data: with_inputs\n  depends_on:\n  - fig1a-modulation-model-above-chance\n  - fig1a-tonotopy-model-above-chance\n  expected:\n  - quantity: median identification accuracy, modulation model\n    value: 0.56\n    tolerance: 0.056\n  - quantity: median identification accuracy, tonotopy model\n    value: 0.54\n    tolerance: 0.054\n  criterion: >-\n    Accuracies per hemisphere (identification over that hemisphere's kept voxels), under O1 to O4.\n    A two-tailed Wilcoxon signed-rank test (normal approximation, as the reported z implies) over the\n    6 hemispheres. With 6 pairs, z = 2.21 is the largest possible value, so the paper's result means\n    the modulation model was higher in every hemisphere. Reproduced when the modulation model is\n    higher in all 6 hemispheres (p about 0.03), both medians are within tolerance, and the ranges\n    fall within 0.52 to 0.69 and 0.47 to 0.68 widened by 10% of each bound; partially reproduced\n    when the model is higher in 5 of 6 or the medians miss tolerance.\n- id: fig1b-mirror-symmetric-tonotopy\n  statement: >-\n    Best-frequency maps show the mirror-symmetric tonotopic pattern with several reversals of the\n    frequency gradient along the anterior-posterior axis in all 3 monkeys, a high-to-low gradient in\n    A1 running anterolaterally to a low-frequency A1/R border, a high-frequency R/RT border anterior to\n    it and a high-frequency region posterior to A1.\n  source: Results, Preferred Feature Maps, paragraphs 2 and 3; Figure 1B; Figure S3\n  quote: >-\n    Maps of best frequency confirmed the presence of the typical mirror-symmetric tonotopic pattern\n    with multiple reversals of the frequency gradient along the anterior-posterior axis in all 3\n    monkeys\n  data: with_inputs\n  criterion: >-\n    CF per kept voxel as the argmax of the frequency marginal of the encoding coefficients (Methods,\n    Topographic Maps of Feature Preference). The paper judges the maps by eye. Measure fixed here, a\n    standard choice: per hemisphere, the median log CF of kept voxels in bins of the anterior-posterior\n    coordinate along the superior temporal plane (readings 1.5 mm and 3 mm bins). Reproduced when, in\n    each monkey, the profile in at least one hemisphere shows a high-low-high sequence (two reversals)\n    with the low-frequency minimum between the posterior and anterior high-frequency regions;\n    partially reproduced in two monkeys. Figures of the individual maps are shown.\n- id: fig1b-posterior-low-frequency-area\n  statement: >-\n    An additional low-frequency area lies at the posteromedial end of the lateral fissure in 2 of\n    the 3 monkeys.\n  source: Results, Preferred Feature Maps, paragraph 3; Figure 1B; Figure S3\n  quote: >-\n    We observed an additional low frequency area at the posteromedial end of the lateral fissure in\n    2 monkeys\n  data: with_inputs\n  depends_on:\n  - fig1b-mirror-symmetric-tonotopy\n  criterion: >-\n    On the CF profiles of fig1b-mirror-symmetric-tonotopy, a further low-CF minimum posterior to the\n    posterior high-frequency region, in the medial part of the plane. Reproduced when it is present\n    in 2 monkeys; partially reproduced in 1 or 3. Judged on the profiles and shown on the maps.\n- id: figs4-myelin-a1\n  statement: >-\n    The highest myelin content, estimated as the T1w/T2w ratio, lies in the posterior lateral sulcus\n    at the high-to-low frequency gradient that presumably delineates A1.\n  source: Results, Preferred Feature Maps, paragraph 4; Supplementary Figure S4\n  quote: >-\n    The highest myelin content was indeed localized in the posterior region of the lateral sulcus at\n    the high-to-low frequency gradient presumably delineating A1\n  data: dataset\n  depends_on:\n  - fig1b-mirror-symmetric-tonotopy\n  criterion: >-\n    The T1w/T2w ratio per voxel (Glasser and Van Essen 2011), thresholded at 85% of its maximum within\n    an auditory cortex mask (Fig. S4 legend). The paper does not describe the T2-weighted acquisition;\n    the claim needs T2-weighted images in the dataset. Reproduced when the supra-threshold voxels fall\n    mainly (more than half) within the A1 ROI (O5) in the posterior lateral sulcus.\n- id: fig2b-temporal-modulation-topography\n  statement: >-\n    Preferences for fast temporal modulations (high CTM) cluster in posterior auditory cortex, with\n    maxima at the high-frequency part of A1 in both hemispheres, and preferences for slow temporal\n    modulations lie in anterior-lateral regions; individual maps vary more than the group map.\n  source: Results, Preferred Feature Maps, paragraph 5; Figure 2B; Figure S5A\n  quote: >-\n    preferences for high temporal modulations (high CTM, purple) consistently clustered in the\n    posterior auditory cortex with maxima at the high frequency part of the putative primary field\n    A1 in both hemispheres. Preference for low temporal modulations (low CTM, yellow) was located in\n    anterior-lateral auditory regions\n  data: with_inputs\n  criterion: >-\n    CTM per kept voxel as the argmax of the temporal marginal (1, 3, 9, 27 Hz). The paper judges the\n    group map by eye. Readings for a measure, fixed here as standard choices: (a) per hemisphere, the\n    Spearman correlation of CTM with the anterior-posterior coordinate (expected sign, higher CTM\n    posterior); (b) median CTM in CM/CL against R/RT (O5). Reproduced when, under one reading, the\n    direction holds in the median over the 3 monkeys and in at least 2 monkeys; partially reproduced\n    when it holds in the median only. Group maps by cortex-based alignment need BrainVoyager; if not\n    available, individual results only are shown and that is recorded.\n- id: fig2c-spectral-modulation-topography\n  statement: >-\n    Coarse spectral modulations (low CSM) are preferred in posterior-medial auditory regions and fine\n    spectral modulations (high CSM) in anterior-lateral regions.\n  source: Results, Preferred Feature Maps, paragraph 5; Figure 2C; Figure S5B\n  quote: >-\n    best-spectral-modulation maps indicated that coarse spectral information (low CSM, yellow) was\n    preferably encoded in posterior-medial auditory regions, as opposed to fine spectral information\n    (high CSM, purple) in anterior-lateral auditory regions\n  data: with_inputs\n  criterion: >-\n    CSM per kept voxel as the argmax of the spectral marginal (0.5, 1, 2, 4 cyc/oct). Readings as for\n    fig2b-temporal-modulation-topography, with the expected sign reversed (higher CSM anterior), and\n    for reading (a) also the medial-lateral coordinate (higher CSM lateral). Reproduced under the same\n    rule.\n- id: ctm-csm-negative-correlation\n  statement: >-\n    Voxels' characteristic spectral and temporal modulations correlate negatively in all 3 monkeys\n    (Fisher-transformed Spearman correlation, median -0.12, range -0.11 to -0.15, P < 0.001).\n  source: Results, Preferred Feature Maps, paragraph 6\n  quote: >-\n    we found a negative correlation between voxels' characteristic spectral and temporal modulation\n    for all 3 monkeys (Fisher-transformed Spearman's rank correlation coefficient: median [range] =\n    -0.12 [-0.11 -0.15], P < 0.001)\n  statistics:\n  - test: Spearman's rank correlation, Fisher-transformed\n    statistic: median rho = -0.12\n    p: 0.001\n    p_relation: \"<\"\n    n: voxels of each of 3 monkeys\n  data: with_inputs\n  expected:\n  - quantity: median over monkeys of Fisher-transformed Spearman rho, CTM against CSM\n    value: -0.12\n    tolerance: 0.012\n  criterion: >-\n    Per monkey, Spearman's rho between CTM and CSM over kept voxels (O12, readings a and b), Fisher\n    transformed. Reproduced when, under one reading, all three values are negative with p < 0.001,\n    each lies within -0.099 to -0.165 (the range widened by 10% of each bound) and the median is\n    within tolerance; partially reproduced when all three are negative and significant but outside\n    those values.\n- id: cf-ctm-positive-correlation\n  statement: >-\n    Characteristic frequency and characteristic temporal modulation correlate positively, so low\n    temporal modulations tend to be preferred in low-frequency regions (median 0.19, range 0.18 to\n    0.26, P < 0.001).\n  source: Results, Preferred Feature Maps, paragraph 6\n  quote: >-\n    sensitivity for low temporal modulations tended to be observed in low frequency regions of\n    auditory cortex (Fisher-transformed Spearman's rank correlation coefficient: median [range] =\n    0.19 [0.18 0.26], P < 0.001\n  statistics:\n  - test: Spearman's rank correlation, Fisher-transformed\n    statistic: median rho = 0.19\n    p: 0.001\n    p_relation: \"<\"\n    n: voxels of each of 3 monkeys\n  data: with_inputs\n  expected:\n  - quantity: median over monkeys of Fisher-transformed Spearman rho, CF against CTM\n    value: 0.19\n    tolerance: 0.019\n  criterion: >-\n    As ctm-csm-negative-correlation, for CF against CTM, with all three values positive and within\n    0.162 to 0.286.\n- id: cf-csm-negative-correlation\n  statement: >-\n    Characteristic frequency and characteristic spectral modulation correlate negatively, so coarse\n    spectral modulations tend to be preferred in high-frequency regions (median -0.38, range -0.29 to\n    -0.44, P < 0.001).\n  source: Results, Preferred Feature Maps, paragraph 6\n  quote: >-\n    sensitivity to low spectral modulations in high frequency regions (Fisher-transformed Spearman's\n    rank correlation coefficient: median [range] = -0.38 [-0.29 -0.44], P < 0.001)\n  statistics:\n  - test: Spearman's rank correlation, Fisher-transformed\n    statistic: median rho = -0.38\n    p: 0.001\n    p_relation: \"<\"\n    n: voxels of each of 3 monkeys\n  data: with_inputs\n  expected:\n  - quantity: median over monkeys of Fisher-transformed Spearman rho, CF against CSM\n    value: -0.38\n    tolerance: 0.038\n  criterion: >-\n    As ctm-csm-negative-correlation, for CF against CSM, with all three values negative and within\n    -0.261 to -0.484.\n- id: maps-homologous-to-human\n  statement: >-\n    The macaque best-frequency and best-modulation maps match the topography of the human maps\n    obtained with the same stimuli (high-low-high tonotopy, fast temporal and coarse spectral\n    modulations posterior, slow temporal and fine spectral anterior).\n  source: Results, Preferred Feature Maps, paragraphs 4 and 5; Figures 1C, 2D and 2E\n  quote: >-\n    On a qualitative level, best-modulation maps confirmed the systematic organization of fMRI\n    responses to temporal and spectral modulations consistent with the topographic representation\n    observed previously in human data (Fig. 2D,E)\n  data: with_inputs\n  depends_on:\n  - fig1b-mirror-symmetric-tonotopy\n  - fig2b-temporal-modulation-topography\n  - fig2c-spectral-modulation-topography\n  criterion: >-\n    The human maps are those of Santoro et al. 2014 (doi:10.1371/journal.pcbi.1003412), reproduced as\n    figures; the paper compares them qualitatively. Reproduced when the three macaque claims it\n    depends on are reproduced and their directions are those the paper reports for humans (Results,\n    Preferred Feature Maps, paragraph 4, for tonotopy; Discussion, paragraph 3, for the posterior-to-\n    anterior high-to-low rate gradient); partially reproduced when one of the three is not.\n- id: figs6a-macaque-temporal-highpass\n  statement: >-\n    Decoding from the whole macaque auditory cortex is most accurate for temporal modulations above\n    30 Hz, peaking at 77.5 Hz, with a trough at low rates and a local minimum at 3.7 Hz; accuracies at\n    32.5 to 77.5 Hz exceed those at 2.4 to 5.7 Hz (z = 3.07, P = 0.002).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 1; Supplementary Figure S6A, left\n  quote: >-\n    decoding accuracies for temporal modulations were highest at rates >30 Hz, peaking at 77.5 Hz in\n    the macaque (Supplemental Fig. S6A, left). The profile showed a trough at low modulation rates\n    with a local minimum at 3.7 Hz. Post hoc analyses of the marginal MTF for temporal modulations\n    confirmed that decoding accuracies at 32.5-77.5 Hz were significantly higher than accuracies at\n    2.4-5.7 Hz (z = 3.07, P = 0.002, Wilcoxon signed-rank test)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    statistic: z = 3.07\n    p: 0.002\n    n: all macaque hemispheres (6), pooled over 3 rates\n  data: with_inputs\n  expected:\n  - quantity: temporal modulation rate of the peak of the group marginal profile\n    value: 77.7\n    tolerance: 0\n    unit: Hz\n  - quantity: temporal modulation rate of the local minimum\n    value: 3.7\n    tolerance: 0\n    unit: Hz\n  - quantity: Wilcoxon z, 32.5 to 77.7 Hz against 2.4 to 5.7 Hz\n    value: 3.07\n    tolerance: 0.31\n  criterion: >-\n    Decoding as the Methods give it, per hemisphere over all kept voxels, under O1 to O4, O6, O7, O8\n    and O9; the 77.5 Hz of the text is the 77.7 Hz bin of the Methods. The test pairs bins by\n    hemisphere (O10, 18 pairs). The peak and the minimum are rate bins of the grid, so their\n    tolerance is the bin itself. Reproduced when, under one reading, the peak is at 77.7 Hz (or the\n    group profile is highest above 30 Hz with the peak in an adjacent bin, then partially), the\n    minimum below 10 Hz is at 3.7 Hz, and the test gives p < 0.05 in the stated direction; z within\n    tolerance is reported.\n- id: figs6b-human-temporal-peak\n  statement: >-\n    In human auditory cortex the temporal modulation decoding profile peaks at 3.7 Hz and accuracies\n    at 2.4 to 5.7 Hz exceed those at 32.5 to 77.5 Hz (z = 4.7, P < 0.001).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 1; Supplementary Figure S6B, left\n  quote: >-\n    in the human auditory cortex, the decoding profile for temporal modulations peaked at 3.7 Hz.\n    Accuracies at low modulation rates (2.4-5.7 Hz) were significantly higher than at high rates\n    (32.5-77.5 Hz; z = 4.7, P < 0.001, Wilcoxon signed-rank test\n  statistics:\n  - test: Wilcoxon signed-rank test\n    statistic: z = 4.7\n    p: 0.001\n    p_relation: \"<\"\n    n: 10 human hemispheres of 5 subjects\n  data: elsewhere\n  where: >-\n    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114), reanalyzed with the macaque\n    decomposition; the paper names no archive for it.\n  expected:\n  - quantity: temporal modulation rate of the peak of the human profile\n    value: 3.7\n    tolerance: 0\n    unit: Hz\n  - quantity: Wilcoxon z, 2.4 to 5.7 Hz against 32.5 to 77.7 Hz\n    value: 4.7\n    tolerance: 0.47\n  criterion: >-\n    As figs6b-macaque-temporal-highpass on the human data (O10, 30 pairs). Reproduced when the peak\n    is at 3.7 Hz and the test gives p < 0.001 with low rates higher.\n- id: species-rate-interaction-whole-cortex\n  statement: >-\n    Species (human, macaque) and modulation rate (2.4 to 5.7 Hz against 32.5 to 77.5 Hz) interact on\n    whole-cortex decoding accuracy (F[1,95] = 10.53, P = 0.001).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 1\n  quote: >-\n    A 2-way ANOVA confirmed a significant interaction of species (human, macaque) and modulation rate\n    (pooled at rates of 2.4-5.7 Hz and 32.5-77.5 Hz) on accuracy (F[1, 95] = 10.53, P = 0.001)\n  statistics:\n  - test: 2-way ANOVA, species x modulation rate interaction\n    statistic: F[1, 95] = 10.53\n    p: 0.001\n  data: with_inputs\n  depends_on:\n  - figs6a-macaque-temporal-highpass\n  - figs6b-human-temporal-peak\n  expected:\n  - quantity: F of the species x rate interaction\n    value: 10.53\n    tolerance: 1.05\n  criterion: >-\n    Human data as in figs6b-human-temporal-peak (Santoro et al. 2017, no archive named). An ANOVA as\n    O11 on hemisphere x rate-bin values (6 macaque and 10 human hemispheres, 3 low and 3 high bins),\n    under the readings of figs6a-macaque-temporal-highpass. Reproduced when the interaction has\n    p < 0.05 with macaques relatively better at high rates and humans at low rates; F within\n    tolerance is reported.\n- id: fig3a-macaque-roi-low-frequency-temporal\n  statement: >-\n    In all three macaque ROIs, for frequencies below 2 kHz, temporal modulation decoding is highest at\n    32.5 to 77.5 Hz and lowest at 2.4 to 5.7 Hz (CM/CL z = 3.72, P < 0.001; A1 z = 2.68, P = 0.007;\n    R/RT z = 3.07, P = 0.002).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 2; Figure 3A, red profiles\n  quote: >-\n    Post hoc analyses confirmed that decoding accuracies at 32.5-77.5 Hz were significantly higher\n    than accuracies at 2.4-5.7 Hz in all 3 macaque ROIs (CM/CL: z = 3.72, P < 0.001; A1: z = 2.68,\n    P = 0.007; R/RT: z = 3.07, P = 0.002; Wilcoxon signed-rank test)\n  statistics:\n  - about: CM/CL\n    test: Wilcoxon signed-rank test\n    statistic: z = 3.72\n    p: 0.001\n    p_relation: \"<\"\n  - about: A1\n    test: Wilcoxon signed-rank test\n    statistic: z = 2.68\n    p: 0.007\n  - about: R/RT\n    test: Wilcoxon signed-rank test\n    statistic: z = 3.07\n    p: 0.002\n  data: with_inputs\n  expected:\n  - quantity: Wilcoxon z, CM/CL\n    value: 3.72\n    tolerance: 0.37\n  - quantity: Wilcoxon z, A1\n    value: 2.68\n    tolerance: 0.27\n  - quantity: Wilcoxon z, R/RT\n    value: 3.07\n    tolerance: 0.31\n  criterion: >-\n    Decoders per ROI (O5) and hemisphere, the temporal marginal averaged over spectral scales and\n    over the decoding frequencies below 2 kHz, under O1 to O4, O6, O7 and O9; the test pairs bins by\n    hemisphere (O10, 18 pairs). Reproduced when, under one reading, the test gives p < 0.05 with the\n    high rates higher in all three ROIs; partially reproduced in two.\n- id: fig3b-human-roi-low-frequency-temporal\n  statement: >-\n    In human PT, HG and PP, for frequencies below 2 kHz, the temporal profile peaks at 3.7 Hz and is\n    lowest above 21 Hz (2.4 to 5.7 Hz against 32.5 to 77.5 Hz, z = 3 to 4.6, P < 0.005 in all ROIs).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 2; Figure 3B, red profiles\n  quote: >-\n    in humans, the profile for temporal modulations at frequencies <2 kHz peaked at 3.7 Hz and was\n    lowest at high rates >21 Hz in PT, HG, and PP\n  statistics:\n  - test: Wilcoxon signed-rank test\n    statistic: z = [3-4.6]\n    p: 0.005\n    p_relation: \"<\"\n    n: 10 human hemispheres per ROI\n  data: elsewhere\n  where: >-\n    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114), with its anatomical ROIs HG,\n    PP and PT (Kim et al. 2000); the paper names no archive for it.\n  criterion: >-\n    As fig3a-macaque-roi-low-frequency-temporal on the human ROIs (O10, 30 pairs). Reproduced when\n    each ROI's profile peaks at 3.7 Hz and the test gives p < 0.005 with low rates higher, z between\n    2.7 and 5.06 (the range 3 to 4.6 widened by 10% of each bound).\n- id: fig3-macaque-human-temporal-profiles-anticorrelated\n  statement: >-\n    For frequencies below 2 kHz the temporal rate profile of each macaque ROI correlates negatively\n    with that of the corresponding human ROI (CM/CL-PT rho = -0.59, P = 0.05; A1-HG rho = -0.73,\n    P = 0.009; R/RT-PP rho = -0.85, P < 0.001).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 2; Figure 3\n  quote: >-\n    The temporal rate profile in macaque ROIs correlated negatively with the profile in all\n    corresponding ROIs on the human temporal plane (Spearman's rho over the 12 modulation rates:\n    CM/CL-PT: -0.59, P = 0.05; A1-HG: -0.73, P = 0.009; R/RT-PP: -0.85, P < 0.001)\n  statistics:\n  - about: CM/CL against PT\n    test: Spearman's rho over the 12 modulation rates\n    statistic: rho = -0.59\n    p: 0.05\n  - about: A1 against HG\n    test: Spearman's rho over the 12 modulation rates\n    statistic: rho = -0.73\n    p: 0.009\n  - about: R/RT against PP\n    test: Spearman's rho over the 12 modulation rates\n    statistic: rho = -0.85\n    p: 0.001\n    p_relation: \"<\"\n  data: with_inputs\n  depends_on:\n  - fig3a-macaque-roi-low-frequency-temporal\n  - fig3b-human-roi-low-frequency-temporal\n  expected:\n  - quantity: Spearman rho, CM/CL against PT\n    value: -0.59\n    tolerance: 0.059\n  - quantity: Spearman rho, A1 against HG\n    value: -0.73\n    tolerance: 0.073\n  - quantity: Spearman rho, R/RT against PP\n    value: -0.85\n    tolerance: 0.085\n  criterion: >-\n    Spearman's rho over the 12 rates between the group profiles (below 2 kHz, Fig. 3 red profiles),\n    group as mean or median over hemispheres (O7). Reproduced when, under one reading, all three\n    rho are negative and within tolerance; partially reproduced when all three are negative but one or\n    more miss tolerance.\n- id: fig3-species-rate-interaction-rois\n  statement: >-\n    In every pair of corresponding human and macaque ROIs, species and modulation rate (2.4 to 5.7 Hz\n    against 32.5 to 77.5 Hz) interact on decoding accuracy (CM/CL-PT F = 12.23, P = 0.001; A1-HG\n    F = 4.41, P = 0.038; R/RT-PP F = 20.46, P < 0.001), so tuning to the 3 to 5 Hz speech timescale is\n    characteristic of humans and not of monkeys.\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 2; Figure 3\n  quote: >-\n    Comparisons between corresponding human and macaque ROIs using 2-way ANOVAs confirmed a\n    significant interaction of species (human, macaque) and modulation rate (low [2.4-5.7 Hz] or high\n    [32.5-77.5 Hz] rates) on decoding accuracy in all corresponding ROIs\n  statistics:\n  - about: CM/CL against PT\n    test: 2-way ANOVA, species x rate interaction\n    statistic: F[1,95] = 12.23\n    p: 0.001\n  - about: A1 against HG\n    test: 2-way ANOVA, species x rate interaction\n    statistic: F[1,95] = 4,41\n    p: 0.038\n  - about: R/RT against PP\n    test: 2-way ANOVA, species x rate interaction\n    statistic: F(1,95) = 20.46\n    p: 0.001\n    p_relation: \"<\"\n  data: with_inputs\n  depends_on:\n  - fig3a-macaque-roi-low-frequency-temporal\n  - fig3b-human-roi-low-frequency-temporal\n  expected:\n  - quantity: F of the interaction, CM/CL against PT\n    value: 12.23\n    tolerance: 1.22\n  - quantity: F of the interaction, A1 against HG\n    value: 4.41\n    tolerance: 0.44\n  - quantity: F of the interaction, R/RT against PP\n    value: 20.46\n    tolerance: 2.05\n  criterion: >-\n    Per ROI pair, an ANOVA as O11 on hemisphere x rate-bin values below 2 kHz (6 macaque, 10 human\n    hemispheres; 3 low and 3 high bins). The A1-HG value is printed \"4,41\" and read as 4.41.\n    Reproduced when, under one reading, the interaction has p < 0.05 in all three pairs with humans\n    relatively better at low rates; partially reproduced in two.\n- id: fig3-species-main-effect\n  statement: >-\n    Humans have overall higher decoding accuracies than monkeys, a main effect of species in all ROI\n    pairs (F[1,95] = 51.58 to 65.03, P < 0.001).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 4\n  quote: >-\n    ANOVAs also showed a significant main effect of species in all ROIs (F[1,95] = [51.58-65.03],\n    P < 0.001), indicating that humans had overall higher decoding accuracies than monkeys\n  statistics:\n  - test: 2-way ANOVA, main effect of species\n    statistic: F[1,95] = [51.58-65.03]\n    p: 0.001\n    p_relation: \"<\"\n  data: with_inputs\n  depends_on:\n  - fig3-species-rate-interaction-rois\n  criterion: >-\n    The ANOVAs of fig3-species-rate-interaction-rois. Reproduced when, in all three pairs, the\n    species effect has p < 0.001 with humans higher and F within 46.4 to 71.5 (the range widened by\n    10% of each bound); partially reproduced when it is significant with humans higher but F falls\n    outside.\n- id: human-speech-removed-control\n  statement: >-\n    Removing speech sounds leaves the human decoding results largely unchanged; the temporal profile\n    still peaks near 3 Hz in all human ROIs (correlation with the original profile HG 0.99, PT 0.99,\n    PP 0.98).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 3\n  quote: >-\n    When removing speech sounds from the analysis, decoding results remained largely unchanged and\n    the peak of the MTF profile for temporal modulations at ~3 Hz was still observed in all human ROIs\n    (Pearson's r with the original marginal MTF: HG = 0.99, PT = 0.99, PP = 0.98, Santoro et al. 2017)\n  data: elsewhere\n  where: >-\n    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114); the result is cited from that\n    paper and the paper names no archive for the data.\n  expected:\n  - quantity: Pearson r with the original profile, HG\n    value: 0.99\n    tolerance: 0.099\n  - quantity: Pearson r with the original profile, PT\n    value: 0.99\n    tolerance: 0.099\n  - quantity: Pearson r with the original profile, PP\n    value: 0.98\n    tolerance: 0.098\n  criterion: >-\n    Decoders retrained without the speech and vocal sounds (Fig. S1B reduced set); the procedure is\n    Santoro et al. 2017's, not described here. Reproduced when the three r are within tolerance and\n    each ROI's profile still peaks at 2.4 to 3.7 Hz.\n- id: fig3-high-frequency-highpass-macaque\n  statement: >-\n    For frequencies above 2 kHz the temporal profile is high-pass in the macaque; accuracies at 1 to\n    2.4 Hz are lower than at 50 to 120 Hz in CM/CL (z = -3.382, P < 0.001) and A1 (z = -2.80,\n    P = 0.005).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 5; Figure 3A, blue profiles\n  quote: >-\n    Decoding accuracies at low temporal modulations of 1-2.4 Hz were significantly lower than\n    accuracies at high temporal modulations of 50-120 Hz in monkey CM/CL (z = -3.382, P < 0.001) and\n    A1(z = -2.80, P = 0.005)\n  statistics:\n  - about: CM/CL\n    test: Wilcoxon signed-rank test\n    statistic: z = -3.382\n    p: 0.001\n    p_relation: \"<\"\n  - about: A1\n    test: Wilcoxon signed-rank test\n    statistic: z = -2.80\n    p: 0.005\n  data: with_inputs\n  expected:\n  - quantity: Wilcoxon z, CM/CL\n    value: -3.382\n    tolerance: 0.338\n  - quantity: Wilcoxon z, A1\n    value: -2.8\n    tolerance: 0.28\n  criterion: >-\n    As fig3a-macaque-roi-low-frequency-temporal, on the frequencies above 2 kHz, comparing 1, 1.5,\n    2.4 Hz with 50.3, 77.7, 120 Hz (O10, 18 pairs). Reproduced when p < 0.05 with high rates higher in\n    CM/CL and A1; R/RT, for which the paper reports no test, is shown.\n- id: fig3-high-frequency-highpass-human\n  statement: >-\n    For frequencies above 2 kHz the human temporal profile is also high-pass, with accuracies at 1 to\n    2.4 Hz lower than at 50 to 120 Hz in PT (z = -4.6), HG (z = -4.58) and PP (z = -3.14).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 5; Figure 3B, blue profiles\n  quote: >-\n    all human ROIs (PT: z = -4.6, P < 0.001, HG: -4.58, P < 0.001, PP: z = -3.14, P = 0.002,\n    Wilcoxon signed-rank test)\n  statistics:\n  - about: PT\n    test: Wilcoxon signed-rank test\n    statistic: z = -4.6\n    p: 0.001\n    p_relation: \"<\"\n  - about: HG\n    test: Wilcoxon signed-rank test\n    statistic: z = -4.58\n    p: 0.001\n    p_relation: \"<\"\n  - about: PP\n    test: Wilcoxon signed-rank test\n    statistic: z = -3.14\n    p: 0.002\n  data: elsewhere\n  where: >-\n    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114); the paper names no archive\n    for it.\n  expected:\n  - quantity: Wilcoxon z, PT\n    value: -4.6\n    tolerance: 0.46\n  - quantity: Wilcoxon z, HG\n    value: -4.58\n    tolerance: 0.46\n  - quantity: Wilcoxon z, PP\n    value: -3.14\n    tolerance: 0.31\n  criterion: >-\n    As fig3-high-frequency-highpass-macaque on the human ROIs (O10, 30 pairs). Reproduced when p < 0.05\n    with high rates higher in all three ROIs.\n- id: fig3-high-frequency-profiles-correlated\n  statement: >-\n    Above 2 kHz the macaque temporal profiles correlate positively with those of the corresponding\n    human ROIs (CM/CL-PT rho = 0.93, P < 0.001; A1-HG rho = 0.8, P = 0.003).\n  source: Results, Multivoxel Marginal Profiles for Temporal Modulation, paragraph 5; Figure 3, blue profiles\n  quote: >-\n    The profiles in the macaque ROIs correlated positively with the profiles in the corresponding\n    human ROIs for the pairs CM/CL-PT (Spearman's rho = 0.93, P < 0.001) and A1-HG (Spearman's rho =\n    0.8, P = 0.003)\n  statistics:\n  - about: CM/CL against PT\n    test: Spearman's rho\n    statistic: rho = 0.93\n    p: 0.001\n    p_relation: \"<\"\n  - about: A1 against HG\n    test: Spearman's rho\n    statistic: rho = 0.8\n    p: 0.003\n  data: with_inputs\n  depends_on:\n  - fig3-high-frequency-highpass-macaque\n  - fig3-high-frequency-highpass-human\n  expected:\n  - quantity: Spearman rho, CM/CL against PT, above 2 kHz\n    value: 0.93\n    tolerance: 0.093\n  - quantity: Spearman rho, A1 against HG, above 2 kHz\n    value: 0.8\n    tolerance: 0.08\n  criterion: >-\n    As fig3-macaque-human-temporal-profiles-anticorrelated, on the profiles above 2 kHz. Reproduced\n    when both rho are positive with p < 0.05 and within tolerance; partially reproduced when positive\n    and significant but outside tolerance. The R/RT-PP value, which the paper does not report, is\n    shown.\n- id: fig3-caudal-faster-modulations\n  statement: >-\n    The caudal fields CM/CL have higher decoding accuracies for fast temporal modulations than the\n    rostral fields, consistent with a posterior-to-anterior high-to-low rate gradient.\n  source: Discussion, Homologies in Natural Sound-Encoding, paragraph 2; Figure 3A\n  quote: >-\n    although the general pattern of profiles was similar in caudal and rostral areas, the caudal\n    fields CM/CL had higher decoding accuracies for fast temporal modulations (Fig. 3A)\n  data: with_inputs\n  depends_on:\n  - fig3a-macaque-roi-low-frequency-temporal\n  criterion: >-\n    The paper reports no test. Measure fixed here: per hemisphere, the mean accuracy of the fast bins\n    used in the post hoc tests (32.5 to 77.7 Hz below 2 kHz; 50.3 to 120 Hz above 2 kHz), CM/CL against\n    R/RT. Reproduced when the group profile of CM/CL is higher than R/RT in both frequency ranges and\n    CM/CL is higher in at least 4 of 6 hemispheres; a Wilcoxon signed-rank test over hemisphere x bin\n    pairs is shown as a variant.\n- id: figs6a-spectral-lowpass\n  statement: >-\n    For the whole macaque auditory cortex the spectral modulation profile is low-pass; accuracies at\n    0.3 to 0.5 cyc/oct exceed those at 2.6 to 4 cyc/oct (z = 1.96, P = 0.05), as in humans.\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 1; Supplementary Figure S6A, middle\n  quote: >-\n    For the whole macaque auditory cortex, the profile for spectral modulations was low-pass\n    (Supplemental Fig. S6A, middle panel). Decoding accuracies at low spectral scales (0.3-0.5\n    cyc/oct) were significantly higher than accuracies at high spectral scales (2.6-4 cyc/oct;\n    Supplemental Fig. S6A, middle panel) according to a Wilcoxon signed-rank test (z = 1.96, P = 0.05)\n  statistics:\n  - test: Wilcoxon signed-rank test\n    statistic: z = 1.96\n    p: 0.05\n    n: all macaque hemispheres (6)\n  data: with_inputs\n  expected:\n  - quantity: Wilcoxon z, 0.3 to 0.5 against 2.6 to 4 cyc/oct\n    value: 1.96\n    tolerance: 0.2\n  criterion: >-\n    Whole-cortex decoding as in figs6a-macaque-temporal-highpass; the spectral marginal over all\n    rates and frequencies; bins 0.3 and 0.5 against 2.6 and 4 cyc/oct (the Methods print 2.7 to 4; the\n    grid has 2.6), paired by hemisphere (O10, 12 pairs). The paper reports P = 0.05 as significant.\n    Reproduced when the low scales are higher and p is at most 0.05; partially reproduced when they\n    are higher in the group profile with p up to 0.1.\n- id: figs8a-spectral-a1-only\n  statement: >-\n    In the macaque the low-pass spectral result is driven by A1; only in A1, not CM/CL or R/RT, are\n    accuracies at 0.3 to 0.5 cyc/oct higher than at 2.6 to 4 cyc/oct (z = 2.2, P = 0.03).\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 2; Supplementary Figure S8A\n  quote: >-\n    In macaques, this result was driven by voxels in A1: Only in A1, but not CM/CL and R/RT, decoding\n    accuracies at low spectral modulations (0.3-0.5 cyc/oct) were significantly higher than accuracies\n    at high spectral modulations (2.6-4 cyc/oct; Supplemental Fig. S8A; z = 2.2, P = 0.03)\n  statistics:\n  - about: A1\n    test: Wilcoxon signed-rank test\n    statistic: z = 2.2\n    p: 0.03\n  data: with_inputs\n  expected:\n  - quantity: Wilcoxon z, A1\n    value: 2.2\n    tolerance: 0.22\n  criterion: >-\n    Per ROI, the spectral marginal and the test of figs6a-spectral-lowpass. Fig. S8A shows profiles\n    split below and above 2 kHz, the text gives one test per ROI; readings (a) all frequencies, (b)\n    below 2 kHz, (c) above 2 kHz. Reproduced when, under one reading, A1 gives p < 0.05 with low\n    scales higher and neither CM/CL nor R/RT does; partially reproduced when A1 is significant and one\n    other ROI is too.\n- id: figs8a-human-spectral-lowpass\n  statement: >-\n    In human PT, HG and PP accuracies at low spectral modulations exceed those at high spectral\n    modulations (z = 2.87 to 3.85, P < 0.005).\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 2; Supplementary Figure S8A\n  quote: >-\n    similar to human PT, HG, and PP (z = [2.87-3.85]; P < 0.005, Wilcoxon signed-rank test\n  statistics:\n  - test: Wilcoxon signed-rank test\n    statistic: z = [2.87-3.85]\n    p: 0.005\n    p_relation: \"<\"\n    n: 10 human hemispheres per ROI\n  data: elsewhere\n  where: >-\n    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114); the paper names no archive\n    for it.\n  criterion: >-\n    As figs8a-spectral-a1-only on the human ROIs (20 pairs). Reproduced when all three ROIs give\n    p < 0.005 with low scales higher and z within 2.58 to 4.24 (the range widened by 10% of each\n    bound).\n- id: spectral-no-species-interaction\n  statement: There is no significant interaction of species and spectral modulation (high, low).\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 2\n  quote: We did not find a significant interaction of species and spectral modulation (high, low)\n  data: with_inputs\n  depends_on:\n  - figs8a-spectral-a1-only\n  - figs8a-human-spectral-lowpass\n  criterion: >-\n    A claim of absence. The paper does not name the test; the only species comparison test in its\n    Methods is the 2-way ANOVA (species x bin) of the corresponding ROI pairs, read as O11 on\n    hemisphere x scale-bin values (0.3, 0.5 against 2.6, 4 cyc/oct), at p < 0.05, for CM/CL-PT, A1-HG\n    and R/RT-PP. Reproduced when no pair shows a significant interaction; not reproduced when any\n    does. F and p for each pair are reported, and the whole-cortex ANOVA as a variant.\n- id: accuracy-follows-stimulus-energy\n  statement: >-\n    The macaque spectral modulation accuracy profile correlates positively with the stimuli's\n    acoustic energy (rho = 0.89, P = 0.01), while the temporal modulation (rho = -0.65, P = 0.02)\n    and frequency profiles (rho = -0.48, P < 0.001) correlate negatively with it.\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 3; Supplementary Figure S1\n  quote: >-\n    the median accuracy profile in the whole macaque auditory cortex correlated positively with the\n    acoustic energy in the stimuli (Spearman's rho over the 7 spectral scales = 0.89, P = 0.01)\n  statistics:\n  - about: spectral modulation\n    test: Spearman's rho over the 7 spectral scales\n    statistic: rho = 0.89\n    p: 0.01\n  - about: temporal modulation\n    test: Spearman's rho over the 12 modulation rates\n    statistic: rho = -0.65\n    p: 0.02\n  - about: frequency\n    test: Spearman's rho over the 60 frequencies\n    statistic: rho = -0.48\n    p: 0.001\n    p_relation: \"<\"\n  data: with_inputs\n  expected:\n  - quantity: Spearman rho, spectral accuracy profile against stimulus energy\n    value: 0.89\n    tolerance: 0.089\n  - quantity: Spearman rho, temporal accuracy profile against stimulus energy\n    value: -0.65\n    tolerance: 0.065\n  - quantity: Spearman rho, frequency accuracy profile against stimulus energy\n    value: -0.48\n    tolerance: 0.048\n  criterion: >-\n    The accuracy profile is the \"median accuracy profile\" of the whole cortex (Fig. S6A, median of the\n    three monkeys; reading of O7 b, with the mean as a variant); the stimulus energy is the marginal\n    profile of the median energy over all 168 sounds of the decoding features (Fig. S1B, complete set;\n    readings all sounds or the 144 train sounds). Reproduced when, under one reading, the three rho\n    have the reported signs with p < 0.05 and are within tolerance; partially reproduced when the\n    signs and significance hold but a value misses tolerance.\n- id: figs6a-frequency-trough\n  statement: >-\n    The whole-cortex macaque frequency profile is highest above 2 kHz and lowest at mid frequencies;\n    accuracies at 0.7 to 1 kHz are lower than at 2.1 to 3.2 kHz (z = -4.2, P < 0.001) and at 0.3 to\n    0.5 kHz (z = -3.91, P < 0.001).\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 4; Supplementary Figure S6A, right\n  quote: >-\n    Post hoc analyses of the frequency profile in the whole macaque auditory cortex confirmed that\n    decoding accuracies at mid frequencies (0.7-1 kHz) were significantly lower than accuracies at high\n    frequencies (2.1-3.2 kHz; z = -4.2, P < 0.001, Wilcoxon signed-rank test) and accuracies at low\n    frequencies (0.3-0.5 kHz; z = -3.91, P < 0.001)\n  statistics:\n  - about: mid against high frequencies\n    test: Wilcoxon signed-rank test\n    statistic: z = -4.2\n    p: 0.001\n    p_relation: \"<\"\n  - about: mid against low frequencies\n    test: Wilcoxon signed-rank test\n    statistic: z = -3.91\n    p: 0.001\n    p_relation: \"<\"\n  data: with_inputs\n  expected:\n  - quantity: Wilcoxon z, mid against high\n    value: -4.2\n    tolerance: 0.42\n  - quantity: Wilcoxon z, mid against low\n    value: -3.91\n    tolerance: 0.39\n  criterion: >-\n    Whole-cortex decoding as in figs6a-macaque-temporal-highpass; the frequency marginal over rates and\n    scales; 8 frequency bins in each range (O6), paired by hemisphere and bin order (O10, 48 pairs).\n    Reproduced when, under one reading, both tests give p < 0.001 with mid frequencies lower;\n    partially reproduced when one does, or both at p < 0.05 only.\n- id: figs8b-roi-frequency-trough\n  statement: >-\n    In every macaque ROI accuracies at 2.1 to 3.2 kHz exceed those at 0.7 to 1 kHz (z = 4.62 to 4.77,\n    P < 0.001), and accuracies at 0.3 to 0.5 kHz exceed mid frequencies in CM/CL (z = 2.78, P = 0.005)\n    and R/RT (z = 4.03, P = 0.001).\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 5; Supplementary Figure S8B\n  quote: >-\n    In all macaque ROIs, decoding accuracies at high frequencies (2.1-3.2 kHz) were significantly\n    higher than in mid the frequency range (0.7-1 kHz, z = [4.62-4.77], P < 0.001, Wilcoxon\n    signed-rank test). Decoding accuracies at low frequencies (0.3-0.5 kHz) were also higher than in\n    the mid frequency range in CM/CL (z = 2.78, P = 0.005) and R/RT (z = 4.03, P = 0.001)\n  statistics:\n  - about: high against mid, all three ROIs\n    test: Wilcoxon signed-rank test\n    statistic: z = [4.62-4.77]\n    p: 0.001\n    p_relation: \"<\"\n  - about: low against mid, CM/CL\n    test: Wilcoxon signed-rank test\n    statistic: z = 2.78\n    p: 0.005\n  - about: low against mid, R/RT\n    test: Wilcoxon signed-rank test\n    statistic: z = 4.03\n    p: 0.001\n  data: with_inputs\n  expected:\n  - quantity: Wilcoxon z, low against mid, CM/CL\n    value: 2.78\n    tolerance: 0.28\n  - quantity: Wilcoxon z, low against mid, R/RT\n    value: 4.03\n    tolerance: 0.4\n  criterion: >-\n    As figs6a-frequency-trough per ROI. Reproduced when, under one reading, high exceeds mid with\n    p < 0.001 and z within 4.16 to 5.25 (the range widened by 10% of each bound) in all three ROIs, and\n    low exceeds mid with p < 0.05 in CM/CL and R/RT; partially reproduced when the high-against-mid\n    tests hold and one low-against-mid test does not. The A1 low-against-mid test, not reported, is\n    shown.\n- id: figs8b-human-frequency-profile\n  statement: >-\n    In human PT, PP and HG accuracies at high frequencies (z = 3.05 to 6.59, P < 0.005) and at low\n    frequencies (z = 4.24 to 5.42, P < 0.001) exceed those at mid frequencies.\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 5; Supplementary Figure S8B\n  quote: >-\n    Post hoc analyses of the human spectral profile in PT, PP and HG confirmed that decoding accuracies\n    at high frequencies were significantly higher than accuracies at mid frequencies (z = [3.05-6.59],\n    P < 0.005, Wilcoxon signed-rank test). Accuracies at low frequencies were also significantly higher\n    than at mid frequencies (z = [4.24-5.42], P < 0.001\n  statistics:\n  - about: high against mid\n    test: Wilcoxon signed-rank test\n    statistic: z = [3.05-6.59]\n    p: 0.005\n    p_relation: \"<\"\n  - about: low against mid\n    test: Wilcoxon signed-rank test\n    statistic: z = [4.24-5.42]\n    p: 0.001\n    p_relation: \"<\"\n  data: elsewhere\n  where: >-\n    Human 7 T fMRI of Santoro et al. 2017 (doi:10.1073/pnas.1617622114); the paper names no archive\n    for it.\n  criterion: >-\n    As figs8b-roi-frequency-trough on the human ROIs (80 pairs). Reproduced when both comparisons are\n    significant at the reported levels in all three ROIs, with z within 2.75 to 7.25 and 3.82 to 5.96.\n- id: species-frequency-interaction\n  statement: >-\n    Species and frequency (0.3 to 0.5 kHz against 2.1 to 3.2 kHz) interact on decoding accuracy in all\n    ROI pairs (CM/CL-PT F = 11.81, P < 0.001; A1-HG F = 11.61, P < 0.001; R/RT-PP F = 4.95, P = 0.03),\n    macaques decoding high frequencies better and low frequencies worse than humans.\n  source: Results, Multivoxel Marginal Profiles for Spectral Modulation and Frequency, paragraph 5; Supplementary Figure S8B\n  quote: >-\n    We observed a significant interaction of species (macaque, human) and frequency (low [0.3-0.5 kHz]\n    or high [2.1-3.2 kHz]) on decoding accuracy in all corresponding ROIs ... where macaques had better\n    decoding accuracies for high frequencies and poorer accuracies for low frequencies compared with\n    humans\n  statistics:\n  - about: CM/CL against PT\n    test: 2-way ANOVA, species x frequency interaction\n    statistic: F[1, 255] = 11.81\n    p: 0.001\n    p_relation: \"<\"\n  - about: A1 against HG\n    test: 2-way ANOVA, species x frequency interaction\n    statistic: F[1, 255] = 11.61\n    p: 0.001\n    p_relation: \"<\"\n  - about: R/RT against PP\n    test: 2-way ANOVA, species x frequency interaction\n    statistic: F[1255] = 4.95\n    p: 0.03\n  data: with_inputs\n  depends_on:\n  - figs8b-roi-frequency-trough\n  - figs8b-human-frequency-profile\n  expected:\n  - quantity: F of the interaction, CM/CL against PT\n    value: 11.81\n    tolerance: 1.18\n  - quantity: F of the interaction, A1 against HG\n    value: 11.61\n    tolerance: 1.16\n  - quantity: F of the interaction, R/RT against PP\n    value: 4.95\n    tolerance: 0.5\n  criterion: >-\n    Per ROI pair, an ANOVA as O11 on hemisphere x frequency-bin values (8 low and 8 high bins, O6; 6\n    macaque and 10 human hemispheres, 256 values). Reproduced when, under one reading, the interaction\n    has p < 0.05 in all three pairs with the stated direction; partially reproduced in two.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/As figs6b-macaque-temporal-highpass/As figs6a-macaque-temporal-highpass/' claims/erb-2018.yaml; grep -n "—\|rather" claims/erb-2018.yaml; python tools/claims_check.py claims/erb-2018.yaml paper/10.1093-cercor-bhy243.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
p='erb-2018.yaml';s=open(p).read()
s=s.replace("""    for all 3 monkeys (Fisher-transformed Spearman's rank correlation coefficient: median [range] =
    -0.12""","""    for all 3 monkeys (Fishertransformed Spearman's rank correlation coefficient: median [range] =
    -0.12""")
s=s.replace("""    sensitivity for low temporal modulations tended to be observed in low frequency regions of
    auditory cortex (Fisher""","""    sensitivity for low temporal modulations tended ... to be observed in low frequency regions of
    auditory cortex (Fisher""")
s=s.replace("""where macaques had better
    decoding accuracies for high frequencies""","""where macaques had better
    decoding ... accuracies for high frequencies""")
open(p,'w').write(s)
EOF
cd .. && python tools/claims_check.py claims/erb-2018.yaml paper/10.1093-cercor-bhy243.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -c "^  criterion:" claims/erb-2018.yaml; grep -c "^  statistics:" claims/erb-2018.yaml; grep "^  data:" claims/erb-2018.yaml | sort | uniq -c; git status --short
```

```
34
25
      1   data: dataset
      6   data: elsewhere
     27   data: with_inputs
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
?? claims/erb-2018.yaml
?? scripts
```

**Agent**

I wrote `claims/erb-2018.yaml`. It has 34 claims, and the quote checker passes with no problems.

**Text read:** the version of record (Cerebral Cortex 29(9):3636–3650), extracted from the PDF. That covers the main text, the Materials and Methods, the figure legends and the supplement. The supplement only has the figures and legends for S1 to S8; it adds no methods or statistics. The paper links no analysis code. It names the software it used (BrainVoyager, NSL Tools, its own unpublished Matlab code, GLMdenoise), so no repository was read.

**Counts:**
- All 34 claims have quotes; none needed `inferred`.
- 25 claims record statistics (46 values in all), and all 34 have a criterion.
- Data: 27 are `with_inputs`. The macaque claims need the stimulus sounds, which the paper deposited at Dryad (dx.doi.org/10.5061/dryad.np4hs). The cross-species claims also need the human data. 6 are `elsewhere` (human data only, from Santoro et al. 2014 and 2017; the paper names no archive for them). 1 is `dataset` (the myelin maps).

**Details the paper leaves open, and the readings named (O1 to O12 in the opening comment):**
- **O1, response estimates per sound:** one estimate per sound over all train runs (and one over all test runs), or one per set of runs with the test predictions joined up.
- **O2, the haemodynamic response model:** the paper gives no deconvolution length for M1 and no model for M2 and M3. Standard choices are used and stated.
- **O3, discarded runs:** the movement rule is not given. Either use the runs as deposited, or apply a stated threshold.
- **O4, the core and belt mask:** neither given nor cited. Either a mask in the dataset, or one drawn by hand and stated.
- **O5, the regions CM/CL, A1 and R/RT:** drawn by eye at the reversals of the frequency maps. Either regions in the dataset, or regions drawn from the reproduced maps.
- **O6, the 60 decoding frequencies:** the paper doesn't say how 128 channels become 60. Either constant-octave bands or subsampled channels.
- **O7, the group profile:** the main text says mean, the S6 legend says median. Both readings are kept.
- **O8, the whole-cortex rate profile:** either all frequencies or below 2 kHz only.
- **O9, Fisher transform:** applied either before or after averaging into profiles.
- **O10, pairing in the signed-rank tests:** the paper gives no sample size. I took the pairs to be hemisphere by matched bin (18 pairs per macaque region). This is worked out from the reported z values, not stated in the paper: the CM/CL value of 3.72 is the largest z possible with 18 pairs.
- **O11, the 2-way ANOVAs:** the reported degrees of freedom (95 and 255) equal the number of values minus one. They are read as ordinary ANOVAs on hemisphere-by-bin values, with type II and type III sums of squares both shown.
- **O12, map correlations:** computed over voxels or over surface points. The topography claims were judged by eye in the paper, so their criteria set a measure (correlation with the anterior–posterior position, or CM/CL against R/RT), stated as a choice made here.
- **Smaller points:**
  - The absence claim for the spectral interaction names no test. The species-by-bin ANOVA is used.
  - The rate-energy correlation can use all 168 sounds or the 144 training sounds.
  - S8A shows profiles split at 2 kHz, but the text gives one test per region. Three readings are named.

**Missing from the paper:**
- The myelin claim (Fig. S4) needs T2-weighted images, but the Methods describe only the T1-weighted acquisition.
- No archive is given for the human data of Santoro et al. 2014 and 2017, which 6 claims rest on alone and every cross-species claim needs.
- The paper's own Matlab code for the sound features is not provided.

## End of run

16 turns, 5 minutes, $1.94 at API prices, result: success.
