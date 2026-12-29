# nardo-2022 · claims · run 48189035017

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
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
cat claims/fouke-2025.yaml; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-s22134886.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/nardo-2022.yaml 2>/dev/null; grep -rl "semg" --include=*.yaml . 2>/dev/null | grep -v "^./claims" | head; sed -n 1,80p tools/claims_check.py
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3390/s22134886
title: Muscle Co-Contraction Detection in the Time–Frequency Domain
datasets:
- archive: physionet
  id: semg
  relation: primary
./papers/manifest.yaml
./papers/match/physionet-semg.yaml
./papers/datasets/nardo-2022.yaml
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/physionet-semg.yaml; python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"; ls claims/ | head -0; grep -l "archive: physionet" claims/*.yaml | head -3
```

```
# Whether each paper PhysioNet:semg names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: physionet
  id: semg
date: '2026-12-08'
papers:
- doi: 10.3390/s22134886
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names PhysioNet:semg and no other dataset.
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1))"; head -40 claims/sqalli-2022.yaml; grep -n -i "semg\|physionet" docs/archives.md | head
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
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -A12 "id: semg" --include=*.yaml . | grep -v "^./claims\|papers/match\|papers/datasets" | head -40
```

```
--
```

**Agent calls Bash**

```bash
grep -rln "semg" --exclude-dir=.git --exclude-dir=claims . | head;
```

```
grep: ./.zprofile: Permission denied
grep: ./.bashrc: Permission denied
grep: ./.bash_profile: Permission denied
grep: ./.mcp.json: Permission denied
grep: ./.ripgreprc: Permission denied
grep: ./.zshrc: Permission denied
grep: ./.idea: Permission denied
grep: ./.vscode: Permission denied
grep: ./.gitconfig: Permission denied
grep: ./scripts: Permission denied
grep: ./.profile: Permission denied
./papers/manifest.yaml
./papers/match/physionet-semg.yaml
./papers/datasets/nardo-2022.yaml
./paper/10.3390-s22134886.txt
./targets/physionet.json
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'semg' in json.dumps(t) and '\"semg\"' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"
```

```
{
 "id": "semg",
 "name": "Surface electromyographic signals collected during long-lasting ground walking of young able-bodied subjects",
 "url": "https://physionet.org/content/semg/1.0.1/",
 "doi": "10.13026/grdj-qx06",
 "published_version": "1.0.1",
 "core_doi": "10.13026/9q7v-6016",
 "versions": [
  "1.0.0",
  "1.0.1"
 ],
 "version_dois": [
  "10.13026/9q7v-6016",
  "10.13026/bwvb-ht51",
  "10.13026/grdj-qx06"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2024-01-09",
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B2 -A6 "simulat" claims/*.yaml | grep -i -A3 "data:\|not in the dataset\|cannot test" | head -40
```

```
claims/andrews-2024.yaml-174-  data: elsewhere
claims/andrews-2024.yaml-175-  where: GitHub braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b9248288fa1e52b,
claims/andrews-2024.yaml:176:    Simulation directory (model code, rerun)
claims/andrews-2024.yaml:177:  criterion: Run Simulation/simulation.py as published (NEST 3.4, NESTML, 1000 granule and 12
--
claims/bianchi-2022.yaml-236-  data: elsewhere
claims/bianchi-2022.yaml:237:  where: A simulation; the reduced model is not in ModelDB 266900 (version 18), the paper's only
claims/bianchi-2022.yaml-238-    model deposit, and its conductances are not given.
claims/bianchi-2022.yaml-239-- id: fig4a-shift-11mv-initial-dbl
--
claims/bianchi-2022.yaml-249-  data: elsewhere
claims/bianchi-2022.yaml:250:  where: A simulation; the conventional and shifted models of Figure 4A are not in ModelDB 266900
claims/bianchi-2022.yaml-251-    (version 18). The experimental 0.3 nA trace of cell 203030003_R is there.
claims/bianchi-2022.yaml-252-- id: fig4b-nap-increases-excitability
--
claims/bianchi-2022.yaml-262-  data: elsewhere
claims/bianchi-2022.yaml:263:  where: A simulation; the Nap model is described in Document S1, section 2 (which says "used
claims/bianchi-2022.yaml:264:    for Fig.5", while the main text places the Nap simulation in Fig. 4 B), and is not in
claims/bianchi-2022.yaml-265-    ModelDB 266900 (version 18).
--
[... 20 more lines not kept]
```

**Agent**

The paper is the open-access version of record (Europe PMC JATS). It has no supplement and links no code. I'm writing the claims now.

**Agent calls Write**

```json
{
 "file_path": "claims/nardo-2022.yaml",
 "content": "# Claims for Di Nardo, Morbidoni, Fioretti and Strazza (2022), Sensors 22(13), 4886,\n# doi:10.3390/s22134886, on PhysioNet semg.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC9269699, JATS\n# flattened to paper/10.3390-s22134886.txt). Main text, Materials and Methods, Results,\n# Discussion, figure legends, Table 1 (time delay on simulated signals) and Table 2 (SNR per\n# subject). The paper has no supplement. No PDF was supplied, so Figures 1 to 10 were not seen,\n# only their legends and the sentences that cite them; the per-subject values of Figures 7 to 10\n# (bar plots) are therefore not available as numbers, and no claim rests on reading them.\n#\n# Code read: the paper links no code, and the Data Availability Statement names only the\n# PhysioNet dataset. Every method below is from the Methods, the legends and the tables.\n#\n# Data the paper used. (1) Simulated sEMG (Methods 2.2), generated by the authors and not\n# deposited: band-limited (80 to 120 Hz) zero-mean Gaussian noise truncated in time to model\n# one muscle's activity, plus independent Gaussian background noise; fs = 1000 Hz, 1 s windows;\n# four SNR levels (5, 10, 15, 20 dB); pairs of such signals whose overlap is the ground-truth\n# co-contraction. (2) Walking data (Methods 2.3) of 30 healthy young adults from the Movement\n# Analysis Lab, Universita Politecnica delle Marche, taken from PhysioNet semg (version 1.0.0,\n# accessed 30 May 2022). About 5 min of barefoot level walking on an eight-shaped path at\n# natural speed; sEMG of tibialis anterior (TA) and gastrocnemius lateralis (GL) of each leg,\n# 2000 Hz, 12 bit; footswitches under heel and first and fifth metatarsal heads, giving the\n# phases heel contact (H), flat foot (F), push off (P) and swing (S), from which strides (heel\n# strike to heel strike) are cut; 16,315 strides in all. The PhysioNet record (title \"Surface\n# electromyographic signals collected during long-lasting ground walking of young able-bodied\n# subjects\", version 1.0.1 listed) describes 31 subjects, ten leg muscles (GL, TA, RF, Ham, VL\n# per leg), footswitch and electrogoniometer signals. The paper uses only TA and GL and the\n# footswitches.\n#\n# Method as the paper states it (Methods 2.1 and 2.3). sEMG band-pass filtered 20 to 450 Hz;\n# wavelet denoising with the Daubechies order 4 wavelet, \"factorization in 6 levels\", and the\n# soft Donoho threshold, the signal reconstructed from the thresholded coefficients; CWT with\n# db4 as mother wavelet, computed separately in each stride; scalogram |W|^2 per muscle;\n# coscalogram W_TA times the conjugate of W_GL; co-contraction onset and offset in a stride\n# are the start and end of the time interval in which the coscalogram exceeds 1% of the\n# stride's cross-energy-density peak; the frequency content of a co-contraction is the\n# frequency range of the coscalogram in that interval, summarised by its maximum and minimum.\n# SNR = 10 log10(sigma_s^2 / sigma_n^2). Reference for the walking data is the double-threshold\n# detector of Bonato et al. (DT) applied to the denoised TA and GL, the co-contraction being\n# the overlap of the two activation intervals in the same stride. Statistics (Methods 2.4):\n# Shapiro-Wilk for normality; for normal data the two-tailed non-paired Student's t-test (two\n# groups) or ANOVA (several); otherwise Mann-Whitney (two) or Kruskal-Wallis (several); alpha\n# 0.05; no correction for multiple comparisons is stated.\n#\n# Details the paper leaves open, with the readings named in the criteria:\n#   - Subjects. The paper uses 30 subjects; the dataset describes 31. Which one is left out,\n#     and how the paper's subject numbers 1 to 30 map to the dataset's records, is not said.\n#     Readings: (a) the 30 records of version 1.0.0 if it holds 30; (b) records in numeric\n#     order with the one the author cannot place shown both ways; the per-subject claim also\n#     tries matching subjects by their Table 2 values.\n#   - Leg. Each leg has TA and GL, but Table 2 gives one SNR per muscle per subject.\n#     Readings: (a) right leg; (b) left leg; (c) both legs, values averaged per subject.\n#   - Band-pass filter type and order (20 to 450 Hz) are not given. Standard choice, a\n#     zero-phase fourth-order Butterworth, stated as an assumption.\n#   - Denoising. \"CWT denoising\" with db4, 6 levels and the soft Donoho threshold. Readings:\n#     (a) a 6-level db4 discrete wavelet decomposition with the soft universal threshold\n#     sigma sqrt(2 ln N), sigma from the median absolute deviation of the finest detail\n#     coefficients over 0.6745, applied to all detail levels (as MATLAB wden with sqtwolog,\n#     s, sln); (b) the same with the noise level estimated per level (mln); (c) thresholding\n#     of CWT coefficients and inverse CWT.\n#   - CWT scales and the scale-to-frequency mapping are not given. Standard choice, scales\n#     covering 20 to 450 Hz at 2000 Hz, pseudo-frequency = db4 centre frequency times fs\n#     over scale (as MATLAB scal2frq).\n#   - Coscalogram threshold. \"surpassed 1% of the cross-energy-density peak in the selected\n#     stride\". Readings: (a) at each time, the sum over scales of the absolute coscalogram\n#     exceeds 1% of its stride maximum; (b) any time-frequency point whose absolute\n#     coscalogram exceeds 1% of the stride's peak absolute value; (c) as (b) on the signed\n#     value. Each contiguous run above threshold is one co-contraction.\n#   - Frequency content. Maximum and minimum frequency of the time-frequency points above\n#     the 1% threshold within the co-contraction interval (reading a), or of the scales whose\n#     coscalogram in the interval exceeds 1% of the interval's own peak (reading b).\n#   - SNR estimation. The paper does not say how sigma_s and sigma_n are separated.\n#     Readings: (a) sigma_s from samples inside DT-detected activations and sigma_n from\n#     samples outside them, over the whole recording; (b) the same per stride, averaged;\n#     (c) sigma_n from the lowest-energy 10% of 50 ms windows as a variant.\n#   - DT parameters (window m, threshold r0, minimum activation length) are not given; the\n#     paper cites Bonato et al. (its ref. 36). Standard choice, Bonato's settings (false alarm\n#     probability 0.05, m and r0 set from the measured noise variance and SNR, activations\n#     shorter than 30 ms discarded), stated as an assumption.\n#   - Grouping co-contractions across strides into the \"average co-contraction intervals\" of\n#     Figure 7 and the per-co-contraction bars of Figures 9 and 10 is not described. Readings:\n#     (a) group by gait phase (stance or swing, from the footswitches) and order within the\n#     phase; (b) cluster onsets in percent of gait cycle.\n#   - Simulation. The number of signals per SNR, the range of sigma and alpha, the band-pass\n#     filter order and how the two muscles' activations overlap are not given; the author\n#     states those used.\nschema_version: 2\npaper: doi:10.3390/s22134886\nclaims:\n- id: sim-detection-accuracy\n  statement: On simulated sEMG pairs at every SNR (5, 10, 15, 20 dB) the CWT approach detects\n    every simulated co-contraction interval and no false ones (recall and precision 100%).\n  source: Results, 3.1 Simulation Study, paragraph 2\n  quote: The accuracy in predicting the co-contraction onsets and offsets in the whole dataset of\n    the simulated sEMG signals was 100%. This means that the proposed CWT approach was able to\n    identify all the simulated co-contraction intervals (recall = 100%) and that no false\n    positives were detected (precision = 100%)\n  data: elsewhere\n  where: A simulation; the signals are generated as Methods 2.2 describes and were not\n    deposited, and no code is linked.\n  expected:\n  - quantity: recall over all simulated co-contractions\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: precision over all simulated co-contractions\n    value: 100\n    tolerance: 10\n    unit: percent\n  criterion: Signals generated as Methods 2.2 says (80 to 120 Hz band-limited Gaussian noise,\n    truncated, plus independent Gaussian background noise, fs 1000 Hz, 1 s), two per pair with\n    overlapping activations, at each of the four SNRs; processed by the method of Methods 2.1\n    under each threshold reading named in the header. A detected interval is a true positive\n    when it overlaps the ground-truth overlap interval. Recall and precision computed per SNR\n    and pooled; reproduced when pooled values are within tolerance under one reading.\n- id: sim-ae-5db-higher\n  statement: On simulated signals the absolute error of co-contraction onset and offset at 5 dB\n    SNR is significantly higher than at 10, 15 and 20 dB.\n  source: Results, 3.1 Simulation Study, paragraph 2; Figure 4 legend\n  quote: The AE values computed for SNR = 5 dB were significantly higher ( p < 0.05) than all the\n    AE values computed in the other three SNR conditions for the detection of both the onset and\n    offset instants of the co-contraction\n  statistics:\n  - test: Student's t-test or Mann-Whitney test, chosen by Shapiro-Wilk (Methods 2.4)\n    p: 0.05\n    p_relation: \"<\"\n  data: elsewhere\n  where: A simulation; the signals are generated as Methods 2.2 describes and were not\n    deposited, and no code is linked.\n  depends_on:\n  - sim-detection-accuracy\n  criterion: AE is the absolute time difference between detected and ground-truth onset (and\n    offset), per simulated pair (Methods 2.2). Per Methods 2.4, each 5 dB distribution is\n    compared with each of the 10, 15 and 20 dB distributions by the two-tailed non-paired\n    t-test when both pass Shapiro-Wilk, otherwise Mann-Whitney. Reproduced when all six\n    comparisons (three SNRs, onset and offset) give p < 0.05 with the 5 dB AE higher;\n    partially reproduced when at least three do.\n- id: sim-ae-decreases-with-snr\n  statement: The absolute error of the simulated co-contraction onset and offset decreases as SNR\n    rises from 5 to 20 dB.\n  source: Results, 3.1 Simulation Study, paragraph 2; Figure 4, upper panel\n  quote: The AE values decreased with an increase in the SNR from 5 to 20 dB\n  data: elsewhere\n  where: A simulation; the signals are generated as Methods 2.2 describes and were not\n    deposited, and no code is linked.\n  depends_on:\n  - sim-detection-accuracy\n  criterion: The paper gives no test for the trend; Figure 4 shows mean, SD, median and\n    quartiles per SNR. Reproduced when the mean AE and the median AE each fall at every step\n    from 5 to 10 to 15 to 20 dB, for both onset and offset; partially reproduced when the AE at\n    20 dB is below that at 5 dB for both but a step rises.\n- id: sim-ae-stable-above-5db\n  statement: For SNR above 5 dB the CWT detection error of onset and offset does not change\n    significantly.\n  source: Discussion, paragraph 4; Figure 4\n  quote: A statistical analysis showed that, for SNR values >5 dB, the performance of the CWT\n    approach in the detection of both onset and offset instants did not significantly change\n  data: elsewhere\n  where: A simulation; the signals are generated as Methods 2.2 describes and were not\n    deposited, and no code is linked.\n  depends_on:\n  - sim-detection-accuracy\n  criterion: A claim of absence, judged on the paper's test (Methods 2.4) of the AE at 10, 15\n    and 20 dB, one-way ANOVA when all three pass Shapiro-Wilk, otherwise Kruskal-Wallis, alpha\n    0.05, separately for onset and offset. Reproduced when neither test is significant; not\n    reproduced when either is. The group medians are reported either way.\n- id: sim-td-within-5ms\n  statement: The mean and median time delay of simulated co-contraction onset and offset lie\n    within plus or minus 5 ms at every SNR, so the estimates are not biased.\n  source: Results, 3.1 Simulation Study, paragraph 2; Table 1; Figure 4, lower panel\n  quote: The mean and median TD values for both the onset and offset fell in the [−5 ms; 5 ms]\n    range for all the SNR values\n  data: elsewhere\n  where: A simulation; the signals are generated as Methods 2.2 describes and were not\n    deposited, and no code is linked.\n  depends_on:\n  - sim-detection-accuracy\n  criterion: TD is the signed detected minus ground-truth time (negative when early), per\n    simulated pair. Reproduced when all 16 values (mean and median, onset and offset, four\n    SNRs) lie in the range from -5 to 5 ms widened by 10% (-5.5 to 5.5 ms); partially\n    reproduced when at least 12 do.\n- id: table1-td-values\n  statement: Mean time delay and its SD per SNR, onset 0.52 (14.6), 0.96 (6.9), 0.10 (6.4),\n    -1.16 (4.3) ms and offset -1.80 (7.9), 0.76 (4.3), 0.52 (4.0), 0.20 (2.5) ms at 5, 10, 15\n    and 20 dB; the SD falls as SNR rises.\n  source: Table 1\n  inferred: Numbers from Table 1; no sentence of the text states them.\n  data: elsewhere\n  where: A simulation; the signals are generated as Methods 2.2 describes and were not\n    deposited, and no code is linked.\n  depends_on:\n  - sim-detection-accuracy\n  expected:\n  - quantity: mean TD onset, 5 dB\n    value: 0.52\n    tolerance: 14.6\n    unit: ms\n  - quantity: mean TD onset, 10 dB\n    value: 0.96\n    tolerance: 6.9\n    unit: ms\n  - quantity: mean TD onset, 15 dB\n    value: 0.10\n    tolerance: 6.4\n    unit: ms\n  - quantity: mean TD onset, 20 dB\n    value: -1.16\n    tolerance: 4.3\n    unit: ms\n  - quantity: mean TD offset, 5 dB\n    value: -1.80\n    tolerance: 7.9\n    unit: ms\n  - quantity: mean TD offset, 10 dB\n    value: 0.76\n    tolerance: 4.3\n    unit: ms\n  - quantity: mean TD offset, 15 dB\n    value: 0.52\n    tolerance: 4.0\n    unit: ms\n  - quantity: mean TD offset, 20 dB\n    value: 0.20\n    tolerance: 2.5\n    unit: ms\n  - quantity: SD of TD onset, 5 dB\n    value: 14.6\n    tolerance: 1.46\n    unit: ms\n  - quantity: SD of TD onset, 10 dB\n    value: 6.9\n    tolerance: 0.69\n    unit: ms\n  - quantity: SD of TD onset, 15 dB\n    value: 6.4\n    tolerance: 0.64\n    unit: ms\n  - quantity: SD of TD onset, 20 dB\n    value: 4.3\n    tolerance: 0.43\n    unit: ms\n  - quantity: SD of TD offset, 5 dB\n    value: 7.9\n    tolerance: 0.79\n    unit: ms\n  - quantity: SD of TD offset, 10 dB\n    value: 4.3\n    tolerance: 0.43\n    unit: ms\n  - quantity: SD of TD offset, 15 dB\n    value: 4.0\n    tolerance: 0.4\n    unit: ms\n  - quantity: SD of TD offset, 20 dB\n    value: 2.5\n    tolerance: 0.25\n    unit: ms\n  criterion: Means are given the reported SD as tolerance (the paper's stated spread); SDs the\n    default 10%. The SDs depend on the simulation settings the paper leaves open (header), so\n    reproduced when all eight means are within tolerance and the SD falls from 5 to 20 dB for\n    onset and for offset; partially reproduced when the means hold and the SDs do not.\n- id: snr-denoising-improves\n  statement: Wavelet denoising raises the SNR of every walking sEMG signal, and the denoised SNR\n    distributions differ significantly from the raw ones for both TA and GL.\n  source: Results, 3.2 Experimental Study, paragraph 2; Table 2 footnote\n  quote: An increase in the SNR value after the denoising procedure was reported in each single\n    signal. An SNR improvement ( p < 0.05) was detected for both the TA and the GL\n  statistics:\n  - test: Student's t-test or Mann-Whitney test, chosen by Shapiro-Wilk (Methods 2.4)\n    p: 0.05\n    p_relation: \"<\"\n    n: 30 subjects, TA and GL\n  criterion: SNR per subject and muscle before and after denoising, under each SNR, leg and\n    denoising reading of the header. Per Methods 2.4, raw against denoised per muscle by the\n    two-tailed non-paired t-test when both pass Shapiro-Wilk, otherwise Mann-Whitney; a paired\n    test is shown as a variant. Reproduced when, under one reading, the SNR rises in all 60\n    signals and both tests give p < 0.05 with denoised higher; partially reproduced when the\n    tests hold and at most three signals do not rise.\n- id: table2-snr-summary\n  statement: Across the 30 subjects the SNR rises from 14.5 (SD 7.0) to 19.5 (SD 8.0) dB for TA\n    and from 14.0 (SD 5.5) to 18.7 (SD 7.1) dB for GL, an average improvement of 34.5% and\n    33.6%, with denoised SNR ranging from 4.3 to 39.1 dB.\n  source: Discussion, paragraph 5; Table 2, bottom rows\n  quote: the denoising procedure allowed a significant improvement ( p < 0.05) in the average SNR\n    of 34.5% for TA and 33.6% for GL ( Table 2 ), leading to an average increase in the SNR from\n    14.5 ± 7.0 dB to 19.5 ± 8.0 dB for TA, and from 14.0 ± 5.5 dB to 18.7 ± 7.1 dB for GL\n  depends_on:\n  - snr-denoising-improves\n  expected:\n  - quantity: TA raw SNR, mean\n    value: 14.5\n    tolerance: 1.45\n    unit: dB\n  - quantity: TA denoised SNR, mean\n    value: 19.5\n    tolerance: 1.95\n    unit: dB\n  - quantity: GL raw SNR, mean\n    value: 14.0\n    tolerance: 1.4\n    unit: dB\n  - quantity: GL denoised SNR, mean\n    value: 18.7\n    tolerance: 1.87\n    unit: dB\n  - quantity: TA raw SNR, SD\n    value: 7.0\n    tolerance: 0.7\n    unit: dB\n  - quantity: TA denoised SNR, SD\n    value: 8.0\n    tolerance: 0.8\n    unit: dB\n  - quantity: GL raw SNR, SD\n    value: 5.5\n    tolerance: 0.55\n    unit: dB\n  - quantity: GL denoised SNR, SD\n    value: 7.1\n    tolerance: 0.71\n    unit: dB\n  - quantity: TA raw SNR, median\n    value: 13.8\n    tolerance: 1.38\n    unit: dB\n  - quantity: TA denoised SNR, median\n    value: 18.9\n    tolerance: 1.89\n    unit: dB\n  - quantity: GL raw SNR, median\n    value: 14.4\n    tolerance: 1.44\n    unit: dB\n  - quantity: GL denoised SNR, median\n    value: 18.4\n    tolerance: 1.84\n    unit: dB\n  - quantity: TA mean SNR improvement\n    value: 34.5\n    tolerance: 3.45\n    unit: percent\n  - quantity: GL mean SNR improvement\n    value: 33.6\n    tolerance: 3.36\n    unit: percent\n  criterion: Means, SDs and medians over subjects per column of Table 2. The SD here describes\n    subjects, not the uncertainty of the mean, so the default 10% is used for all. The\n    improvement is read as (mean denoised minus mean raw) over mean raw, which gives 34.5% and\n    33.6% from the table's own means. The denoised range (4.3 to 39.1 dB) holds inside 3.87 to\n    43.0 dB. Reproduced when, under one reading of the header (SNR estimation, leg,\n    denoising), all four means and both improvements are within tolerance; partially\n    reproduced when at least half of the listed values are.\n- id: table2-per-subject-snr\n  statement: Table 2 lists each subject's raw and denoised SNR for TA and GL (for example\n    subject 1, TA 8.9 to 17.7 dB and GL 13.1 to 39.1 dB; subject 10, TA 2.4 to 4.3 dB).\n  source: Table 2\n  inferred: Per-subject numbers from Table 2; no sentence of the text states them.\n  depends_on:\n  - snr-denoising-improves\n  criterion: For each of the 30 subjects and four columns, the value computed under the\n    readings of the header. Subjects are matched to records by (a) number, the paper's\n    subject k as the dataset's k-th record of the 30 used, or (b) the one-to-one matching of\n    raw TA and GL SNR that minimises total difference, shown as a variant. Reproduced when, under\n    one reading, at least 24 of 30 subjects have all four values within 10%; partially\n    reproduced for 15 to 23. These cut-offs are set here, as the paper gives none.\n- id: stride-count\n  statement: The walking data of the thirty subjects comprise 16,315 strides, with at least 100\n    co-contraction bursts per subject.\n  source: Results, 3.2 Experimental Study, paragraph 4\n  quote: in the experimental sEMG signals from thirty subjects, including a total of 16,315\n    strides, resulting in at least 100 co-contraction bursts per subject\n  expected:\n  - quantity: total strides, 30 subjects\n    value: 16315\n    tolerance: 1632\n  - quantity: minimum co-contraction bursts per subject\n    value: 100\n    tolerance: 10\n  criterion: A stride runs from one heel strike to the next, from the footswitch signal\n    reduced to H, F, P, S (Methods 2.3). Counted per leg, and for both legs; the paper does\n    not say which (header). Reproduced when, under one leg reading, the stride total is within\n    tolerance and every subject has at least 90 co-contractions by CWT.\n- id: fig8-cwt-dt-population\n  statement: Averaged over the population, the onset and offset of the early-stance\n    co-contraction found by CWT do not differ significantly from those found by the DT\n    reference.\n  source: Results, 3.2 Experimental Study, paragraph 4; Figure 8\n  quote: No significant differences were identified between the average values over the whole\n    population, achieved by the two approaches for the co-contraction onset and offset\n  depends_on:\n  - stride-count\n  criterion: A claim of absence. Onset and offset in ms from the preceding heel strike\n    (Figure 8 legend), of the co-contraction in early stance (read as the first co-contraction\n    of the stride with onset in the stance phase H or F; the paper does not define it\n    further), CWT against DT as Methods 2.3 describes, averaged per subject. The paper's test\n    (Methods 2.4) on the 30 subject means, two-tailed non-paired t-test when both pass\n    Shapiro-Wilk, otherwise Mann-Whitney, alpha 0.05, separately for onset and offset.\n    Reproduced when neither is significant; not reproduced when either is. The mean\n    differences are reported either way.\n- id: fig8-cwt-dt-each-subject\n  statement: In every single subject the early-stance co-contraction onset and offset by CWT do\n    not differ significantly from those by DT.\n  source: Results, 3.2 Experimental Study, paragraph 4; Figure 8; Discussion, paragraph 5\n  quote: Furthermore, no significant difference was detected in each single subject ( p > 0.05,\n    Figure 8 )\n  statistics:\n  - test: Student's t-test or Mann-Whitney test, chosen by Shapiro-Wilk (Methods 2.4)\n    p: 0.05\n    p_relation: \">\"\n    n: 30 subjects, strides per subject\n  depends_on:\n  - fig8-cwt-dt-population\n  criterion: A claim of absence. Per subject, CWT against DT stride values of early-stance\n    onset and of offset, with the paper's test as in fig8-cwt-dt-population, alpha 0.05,\n    uncorrected as the paper states none. Reproduced when none of the 60 tests is significant;\n    not reproduced when any is. The number significant, and the number after Bonferroni\n    correction as a variant, are reported.\n- id: same-number-of-intervals\n  statement: CWT and DT identify the same number of co-contraction intervals in the whole\n    walking dataset.\n  source: Discussion, paragraph 5\n  quote: the two approaches (CWT and DT) identified the same number of co-contraction intervals in\n    the whole experimental sEMG dataset\n  depends_on:\n  - stride-count\n  criterion: Co-contraction intervals counted over all strides of all subjects by CWT (each\n    contiguous run above the 1% threshold) and by DT (each overlap of TA and GL activations).\n    Reproduced when the counts are equal under one reading of the header; partially\n    reproduced when they differ by less than 10% (the protocol's default tolerance); not\n    reproduced otherwise.\n- id: fig7-early-stance-late-swing\n  statement: Co-contraction of TA and GL occurs in early stance, during weight acceptance, and in\n    late swing, with a high occurrence rate in late swing, as reported in earlier studies of\n    ankle co-contraction.\n  source: Figure 7; Discussion, paragraph 5\n  quote: the occurrence of co-contraction in early stance, during weight acceptance, and in the\n    final swing were detected both in [ 19 ] and in the current analysis ... The high occurrence\n    rate during the late swing ( Figure 7 ) is also in agreement with the results reported in [\n    19 ]\n  depends_on:\n  - stride-count\n  criterion: CWT co-contractions per stride, placed in phases from the footswitches (Methods\n    2.3), early stance as the heel contact phase H, mid stance as F, push off as P, early\n    swing and late swing as the first and second halves of S. The paper gives no measure;\n    this split is set here. Occurrence rate per phase is the share of strides with a\n    co-contraction overlapping it, per subject, then averaged. Reproduced when early stance\n    and late swing are the two phases with the highest mean occurrence rate; partially\n    reproduced when one of them is.\n- id: fig9-max-frequency-swing-higher\n  statement: The maximum frequency of co-contraction varies widely between subjects and within\n    strides, and is higher in swing than in stance, both on average and at its peak.\n  source: Figure 9; Discussion, paragraph 6\n  quote: The figure highlights a wide variability in the frequency maximum between the subjects\n    and within the strides. In particular, co-contraction seems to assume higher average and\n    peak values of frequency in swing, compared to stance\n  depends_on:\n  - fig7-early-stance-late-swing\n  criterion: Per subject and co-contraction (grouped by the readings of the header), the mean\n    over strides of the maximum frequency of the coscalogram in the co-contraction interval\n    (Results 3.2, paragraph 5). The paper reports no test. Reproduced when, under one reading,\n    the mean over swing bars exceeds the mean over stance bars and the largest swing bar\n    exceeds the largest stance bar; partially reproduced when one of the two holds. The\n    range of bars across subjects is reported for the variability.\n- id: fig10-min-frequency-variable-in-stance\n  statement: The minimum frequency of co-contraction also varies, mainly in the stance phase.\n  source: Figure 10; Discussion, paragraph 6\n  quote: Minimum frequency variability was also detected, mainly during the stance phase (\n    Figure 10 )\n  depends_on:\n  - fig7-early-stance-late-swing\n  criterion: Bars computed as for the maximum frequency, from the minimum frequency. The paper\n    reports no test. Reproduced when, under one reading, the SD across stance bars exceeds the\n    SD across swing bars.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/nardo-2022.yaml paper/10.3390-s22134886.txt; grep -n -i "rather\|—" claims/nardo-2022.yaml; grep -nE "^ +[^#].*: .*: " claims/nardo-2022.yaml | grep -v "^\s*-\? *quantity" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE "^    [^ -].*: " claims/nardo-2022.yaml | head
```

```
105:    value: 100
106:    tolerance: 10
107:    unit: percent
109:    value: 100
110:    tolerance: 10
111:    unit: percent
127:    p: 0.05
128:    p_relation: "<"
197:    value: 0.52
198:    tolerance: 14.6
```

**Agent calls Bash**

```bash
grep -nE "^    [^ -].*: " claims/nardo-2022.yaml | grep -vE "^[0-9]+:    (value|tolerance|unit|p|p_relation|test|n|about|quantity): "
```

```
(Bash completed with no output)
```

**Agent**

I've written `claims/nardo-2022.yaml`, and the quote checker reports 16 claims, 14 quotes and 0 problems. Nothing was committed.

**Text read:** the version of record, open access from Europe PMC (PMC9269699, JATS flattened to text). That covers the main text, Methods, Results, Discussion, figure legends and Tables 1 and 2. The paper has no supplement and links no code. No PDF was supplied, so I saw only the legends of Figures 1 to 10, not the figures. No claim rests on numbers read from them.

**Claims:** 16 in all.
- **Quotes:** 14 claims have one. The other 2 have an `inferred` note: the Table 1 time-delay values and the Table 2 per-subject SNR values, which no sentence states.
- **Statistics:** 4 claims carry them, each a bound at 0.05: the 5 dB absolute error higher than at other SNRs, the SNR improvement from denoising, no CWT vs DT difference in any subject, and the 0.05 bound inside the Table 2 summary quote.
- **Criteria:** all 16 have one.
- **Simulation claims:** 6 test the simulated signals. They are marked `data: elsewhere` because the simulated signals were never deposited and must be regenerated from Methods 2.2.
- **Walking-data claims:** 10 test the PhysioNet recordings. They cover:
  - SNR improvement and the Table 2 summary and per-subject values
  - the 16,315 stride count
  - CWT vs DT agreement for the whole population and for each subject (both claims of absence, judged on the paper's own test)
  - CWT and DT finding the same number of intervals
  - co-contraction in early stance and late swing (Figure 7)
  - maximum frequency higher in swing (Figure 9)
  - minimum frequency varying more in stance (Figure 10)

**Details the paper leaves open, with the readings named:**
- **Subjects:** the paper uses 30 and the dataset describes 31, with no subject mapping. Readings: the 30 records of version 1.0.0, or records in number order; matching by the Table 2 values is a variant.
- **Leg:** the paper does not say which leg's TA and GL it used. Readings: right, left, or both averaged.
- **Denoising:** readings are a 6-level db4 discrete transform with a soft universal threshold and one noise estimate, the same with a noise estimate per level, or thresholding the CWT and inverting it.
- **Coscalogram 1% threshold:** readings are the absolute coscalogram summed over scales, any single absolute time-frequency point, or the signed value.
- **Frequency content:** readings are points above the stride-level threshold, or 1% of the peak within the interval.
- **SNR noise estimate:** readings are inside vs outside the DT activations over the whole signal, or per stride. Taking noise from the lowest-energy windows is a variant.
- **Grouping co-contractions across strides (Figures 7, 9, 10):** readings are by gait phase and order within it, or by clustering onsets.
- **Early stance (Figure 8):** read as the first co-contraction of the stride with onset in the heel-contact or flat-foot phase.
- **Standard choices stated as assumptions:** the 20 to 450 Hz filter type and order, the CWT scales and scale-to-frequency mapping, and the DT detector's parameters (the paper names the method but gives no settings).
- **Simulation settings left to the author:** the number of signals, the ranges of σ and α, the filter order and how the two activations overlap.

Some cut-offs are set in the file because the paper gives none, and each criterion says so: the per-subject agreement thresholds, the gait-phase split for occurrence rate, and the swing vs stance frequency comparisons (the paper reports no test for those).

**Missing from the paper:** no code and no simulated data, so the 6 simulation claims depend on regenerating the signals from the text. The per-subject values in Figures 7 to 10 exist only as bar plots I did not see. The DT parameters are not given.

## End of run

17 turns, 3 minutes, $1.18 at API prices, result: success.
