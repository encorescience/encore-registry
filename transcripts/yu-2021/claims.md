# yu-2021 · claims · run 51896921826

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 215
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
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls -la tools | head -60; wc paper/*.txt; ls claims | grep -i yu; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22743-7.txt",
 "limit": 200,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-021-22743-7.txt",
 "offset": 201,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | head -20; cat papers/datasets/yu-2021.yaml; grep -rn -A25 "14150336" papers targets 2>/dev/null | head -80
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml

papers/datasets:
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -m3 -E "supplement[a-z]* .{0,60}(not (stored|under|available|supplied|among|in paper|provided|read)|missing|absent)" claims/*.yaml | cut -c1-260 | head -40; echo ----; grep -rn -i "supplement" docs/pipeline.md docs/paper-first.md .github/workflows/papers.yml tools/get_papers.sh | cut -c1-330 | head -40
```

```
claims/aimon-2019.yaml:10:# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/aksenov-2026.yaml:593:  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
claims/allen-2026.yaml:965:  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
claims/arbabi-2023.yaml:14:# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
claims/arsenault-2019.yaml:611:  - Open, figure panels (Figs. 2 to 5, Supplementary Figs. 2 and 4) were not read as images, so the cluster locations shown there were not checked.
claims/asari-2009.yaml:687:  source: Methods, Stimulus design, paragraph 2 (Supplemental Figure S1A and S1B, not read)
claims/asari-2009.yaml:690:  criterion: The supplement was not supplied, so its figure and any numbers are not known. From
claims/asari-2009.yaml:717:  - Open. The online supplement (Supplemental Figures S1 to S10) was not supplied; figs1-silence-probe is written from the Methods alone and its measure and numbers are unknown. The main findings rest on the main text and do not need
claims/azimi-2020.yaml:8:# only supplementary file is the transparent reporting form, which was not read. The paper links no
claims/baden-2016.yaml:1009:  - Open. The Supplementary Information was not supplied, so SI Data 1 and 2, SI Tables 1 and 2 and the SI Discussion were not checked for details the criteria name as open.
claims/bonnevie-2013.yaml:9:# garbles. Supplementary Videos 1 and 2 (illustrations of the model) were not supplied; no claim
claims/boran-2019.yaml:15:# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
claims/bressan-2026.yaml:145:  criterion: How the FFT spectra were formed is in Supplementary Figure S5, not read. Readings
claims/bressan-2026.yaml:381:  criterion: A claim
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,/^## References/p' paper/*22743-7.txt | grep -v '^$' | grep -oE "[^.]{0,160}Supplementary (Fig|Figs|Note|Table|Materials)[^A-Z]{0,60}" | sort -u | cut -c1-260 | head -70; echo; grep -n -i -oE ".{120}(normaliz|baseline).{120}" paper/*22743-7.txt | sort -u -t: -k2 | cut -c1-300 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://api.figshare.com/v2/articles/14150336 | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin)
print(d['title'],d['version'],d['doi'],d.get('defined_type_name'))
print(re.sub('<[^>]+>',' ',d['description']))
print(d.get('tags'),d.get('references'))"
```

**Agent calls Bash**

```bash
sed -n '680,725p' claims/asari-2009.yaml; sed -n '1,40p' claims/chu-2014.yaml; tail -25 claims/chu-2014.yaml; tail -15 claims/huszar-2026.yaml
```

Result: the fetched text is not kept.

```
significance measure finds a significant period ending at least 3.6 s after probe onset (4 s
    less 10%) for the matched probe; not testable when no cell matches.

- id: figs1-silence-probe
  statement: A subset of cells showed significant context dependence soon after the onset of the
    intersequence silences, but the response power attributable to the preceding stimulus alone
    faded within about 1 s after the stimulus ended.
  source: Methods, Stimulus design, paragraph 2 (Supplemental Figure S1A and S1B, not read)
  quote: even though a subset of cells showed significant contextdependence effects soon after the
    onset of intersequence intervals (Supplemental Fig. S1A)
  criterion: The supplement was not supplied, so its figure and any numbers are not known. From
    the Methods alone, the significance measure applied with the intersequence silence as the
    probe and the preceding fragment as the context, over the natural sound current-clamp cells.
    The second part concerns power, not significance. During a silence all stimulus-related
    power (Eq. 17, population average over silence probes) is attributable to the preceding
    stimulus, which is the main reading; the context-dependent power (Eq. 19) is a variant.
    Reproduced when at least one cell has a significant period starting within 0.5 s of the
    silence onset (this file's reading of "soon after"), and the power falls below 10% of its
    value at silence onset by 1.1 s (1 s plus 10%). The Methods give "within ~1 s" for the power
    (garbled sign read as about).
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import math
def sf(x,k=4): # chi2 sf even df
    return math.exp(-x/2)*(1+x/2)
for x in (14.45,4.34,6.58,6.32,42.02,6.16,1.99,8.39,70.61,7.84): print(x,sf(x))
print('dB',20*math.log10(79/148), 'x0.81 ratio', 79/148*.81)
for I in (1.05,10.55,52.74,105.48,158.22): print(I,2*3*I*10/1515*27e-9)
print('MI',.079/math.sqrt(.5),'ISPTP mW/cm2',79e3**2/(1028*1515)/10)
print('dT brain', 2*0.03*0.15822*0.067/3.6,'skull',2*3.45/8.686*0.15822*0.067/1.606)"
```

```
14.45 0.005989054634010817
4.34 0.3619430456073517
6.58 0.15981901390976583
6.32 0.17649108289492738
42.02 1.652315503299487e-08
6.16 0.18751376712810036
1.99 0.7375982718653977
8.39 0.07829250709055287
70.61 1.6873289484558195e-14
7.84 0.09761818614230182
dB -5.45269248209032 x0.81 ratio 0.43236486486486486
1.05 1.1227722772277229e-09
10.55 1.1281188118811881e-08
52.74 5.639524752475248e-08
105.48 1.1279049504950496e-07
158.22 1.691857425742574e-07
MI 0.1117228714274745 ISPTP mW/cm2 400.7268431123268
dT brain 0.000176679 skull 0.005243483523248788
```

**Agent**

The printed chi-squared and p-values all fit a five-group Kruskal-Wallis with 4 degrees of freedom. That supports treating each unit under each PRF as an independent value. Writing the file now.

**Agent calls Bash**

```bash
cat > claims/yu-2021.yaml <<'EOF'
# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
# no figure was seen, and values shown only in panels are not recorded.
# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
# Code: the paper's Code availability places its code for the normalized spike rate in the same
# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
# data, which a reader may not open, so the code was NOT read. Other code is on request only.
# The title and description of the record on Figshare (version 2) were read. They describe
# sorted units of 10 rats under isoflurane, five PRFs, in three conditions, tFUS at S1, SSHK 100%
# and SSHK 43%. That is the experiment of Figure 5.
#
# Data the paper used. Extracellular recordings, 32-channel single-shank arrays, left S1, 20 kHz
# (Smartbox) or 24 kHz (TDT). Ultrasound 500 kHz, 67 ms per trial (UD), one trial per 2.5 s (some with
# 10% jitter), at PRF 30, 300, 1500, 3000 and 4500 Hz.
# - Figures 3b to 3g and 4. N = 9 male Wistar rats, ketamine/xylazine, tone burst 200 us (Table 1).
#   tFUS 199 units (146 RSU, 53 FSU), SFLP sham 179 (110, 69), SSKF sham 311 (192, 119).
# - Figure 5 (and 3a). N = 10 rats, isoflurane, Table 1. tFUS 592 units (245 RSU, 347 FSU), SSHK 100%
#   386 (192, 194), SSHK 43% 525 (225, 300), also SSHK 28% and 13% (supplement).
# - Figure 6. Seven rats, isoflurane, constant 60% duty cycle (Table 2). tFUS 417 units (174 RSU, 243
#   FSU), SSKF 248 (120, 128).
# - Figure 7. Transgenic mice, isoflurane, PRF 30 and 300 Hz. PV N = 53 (3 mice), CaMKIIa N = 50 (2 mice).
# RSU is regular-spiking (presumably excitatory), FSU fast-spiking (presumably inhibitory).
# SFLP is a flipped transducer, SSKF is ultrasound at the front of the skull, SSHK at the electrode shank.
#
# Methods shared by the criteria, cited there as M1 to M7.
#
# M1. Response window. The spike rate is taken "during the sonication period (i.e., UD) of 67 ms"
#   (Results, Rat somatosensory cortex, paragraph 4), from ultrasound onset, over all trials.
#
# M2. Normalized rate (Figures 5 and 6). The rates were "normalized to the trail-specific
#   baseline" ("trail" is printed so; Discussion, Study limitation, paragraph 1). OPEN: neither the
#   formula nor the baseline window is given. The paper's own code for this step is in the deposit, and
#   when it fixes the formula or the window it settles them and is the main result. Where it does
#   not, the readings are:
#   Window: (w1) the 50 ms before onset, the only pre-stimulus window the paper names ("the time bin
#   of [-0.05, 0] s", Results, Rat somatosensory cortex, paragraph 3); (w2) the 67 ms before onset,
#   as long as the UD; (w3) the whole pre-stimulus part of the trial as deposited.
#   Formula: (f1) the unit's rate in the UD over trials divided by its baseline rate over the same
#   trials; (f2) the ratio taken in each trial, then averaged over trials, which is closer to the
#   word "trial-specific" but is undefined in trials without baseline spikes; (f3) the relative
#   change, (rate - baseline) / baseline, which gives the same ranks and the same ANOVA F for
#   interactions as f1 and so cannot change a test. With no guidance from the code, the main reading
#   is w1 with f1, as an assumption. Units with a baseline of zero have no ratio; the paper does not
#   say what was done with them, they are left out and counted.
#   For Figure 4 the rates are not normalized (spikes/s), as normalized rates are first named for Figure 5.
#
# M3. IP and AHP. IP is the duration "from onset to the re-crossing of baseline", AHP "from the end of
#   the IP to its re-crossing of baseline" (Results, Rat somatosensory cortex, paragraph 1), on the
#   unit's mean spike waveform (same section, paragraph 2, "mean spike waveform IP"). OPEN: how onset
#   and the baseline are found. Readings: (a) durations as deposited, when the deposit or its code
#   gives them; (b) onset as the last baseline crossing before the first main deflection, baseline
#   zero; (c) the same with the baseline as the mean of the first samples of the waveform.
#
# M4. Cell classes. k-means on the IP and AHP durations, in MATLAB (Results, Rat somatosensory cortex,
#   paragraph 4; Methods, MUA and LFP data processing), two clusters; the cluster with the longer IP
#   and/or AHP is the RSU (Figure 4a legend). Each ultrasound condition (tFUS, each sham) has its own
#   cluster analysis (Figure 4 legend, "the cluster analysis for another identified 179 single
#   units"). OPEN: scaling, distance and starts. MATLAB's default (squared Euclidean, unscaled) is the
#   main reading, z-scored durations the other. The seed is a standard choice, with at least 20
#   starts and the lowest sum of distances kept. When the deposit gives class labels, those are used.
#
# M5. Unit of analysis. Each unit under each PRF gives one value, and the five PRFs are independent
#   groups. The paper does not say this in words. It is read from the unpaired tests (Kruskal-Wallis,
#   two-sample Wilcoxon), from the printed p-values, which fit a chi-squared with 4 degrees of
#   freedom, and from the group sizes, 31 of the 146 RSUs being at PRF 3000 Hz (Figure 4h) and
#   28 + 25 = 53 PV neurons being split over two PRFs (Figure 7). So the printed unit counts are
#   totals over the five PRFs. No minimum rate or other unit selection is stated.
#
# M6. Tests, in R. Kruskal-Wallis over the five PRFs, significant at p < 0.05. The paper states no
#   level for it; 0.05 is read from its calling p = 0.006 and p = 0.042 significant and p = 0.078
#   not. Post hoc one-tailed two-sample Wilcoxon tests over the 10 pairs of PRFs with Bonferroni
#   correction. The legends star p < 0.005, which is 0.05/10, so the printed p-values are read as
#   uncorrected and judged at 0.005. The tail is not stated; the main reading is a higher rate at the
#   higher PRF ("significantly increase their firing rates", Results, paragraph 5), unless a claim says otherwise.
#
# M7. ANOVA. Two-way ANOVA on the unit values with cell type (or another named factor), PRF level as a
#   factor with five levels ("levels of PRF"), and their interaction. OPEN: the type of the sums of
#   squares, which matters for main effects because the groups are unbalanced, and not for the
#   highest-order interaction. Readings for main effects: (a) type I, the default of R's aov, in the
#   order the factors are named; (b) type II; (c) type III.
#
# For claims of absence the paper's test is judged on the main reading alone; the other readings of
# M2 to M4 are shown as variants. For the other claims each reading is run, as docs/protocol.md says.
schema_version: 2
paper: doi:10.1038/s41467-021-22743-7
claims:
- id: fig2-pressure-field
  statement: Behind a freshly excised rat skull the spatial-peak ultrasound pressure is 79 kPa, focused
    within 1 mm of the skull, against 148 kPa in free water, an insertion loss of about -5.5 dB.
  source: Results, Characterizing tFUS stimulation and setup, paragraph 3; Figure 2a to 2c; Methods,
    Quantify ultrasound-induced shank vibration
  quote: spatial-peak pressure (i.e., 79 kPa) was focused within 1 mm behind the skull (Fig. 2b ). The
    ultrasound field without the presence of cranial bone was scanned with a spatial-peak pressure
    of 148 kPa ... the acoustic pressure insertion loss of the 500 kHz tFUS due to the skull bone was
    −5.5 dB
  expected:
  - quantity: spatial-peak pressure behind the skull
    value: 79
    tolerance: 7.9
    unit: kPa
  - quantity: spatial-peak pressure in free water
    value: 148
    tolerance: 14.8
    unit: kPa
  - quantity: insertion loss of the skull
    value: -5.5
    tolerance: 0.55
    unit: dB
  criterion: From the hydrophone scans (Methods, Ultrasound pressure/intensity mapping), the maximum
    pressure with and without the skull, and 20 log10 of their ratio.
- id: fig2de-simulated-field
  statement: Simulations of the pressure field in the whole rat skull show the ultrasound concentrated at
    the targeted region, with lower-amplitude standing waves throughout the brain.
  source: Discussion, Controls for confounding effects, paragraph 3; Figure 2d and 2e
  quote: the ultrasound pressures were concentrated at the locally targeted region as expected using the
    angled incidence (Fig. 2 ), however, lower amplitude standing waves were still observed to be an
    extensive existence throughout the brain
  criterion: k-Wave simulation with the CT-derived skull and the parameters of Table 3 (Methods,
    Ultrasound pressure/intensity mapping). Reproduced when the maximum pressure inside the skull lies
    in the targeted S1 region and pressure of lower amplitude occurs outside it. The paper gives no
    number for the standing waves, so their amplitude relative to the peak is only reported.
- id: arf-range
  statement: The estimated acoustic radiation force in a 27 mm3 spatial-peak volume ranges from 10.9 nN to
    1.65 uN over the five PRF levels.
  source: Discussion, PRF possible mechanism of the functional neuron-type-specific effects, paragraph 1;
    Methods, Ultrasound-induced acoustic radiation force; Supplementary Table 1 (not read)
  quote: the ARF ranged from 10.9 nN to 1.65 µN corresponding to the five levels of PRF
  expected:
  - quantity: acoustic radiation force at PRF 30 Hz
    value: 10.9
    tolerance: 1.09
    unit: nN
  - quantity: acoustic radiation force at PRF 4500 Hz
    value: 1.65
    tolerance: 0.165
    unit: uN
  criterion: Arithmetic on the paper's printed parameters, not on recordings. Eq. 6 (2 x absorption x
    ISPTA / c) times 27 mm3, with absorption 3 Np/m, c 1515 m/s and ISPTA from Table 1, all as the
    Methods give them. The reader worked this out while reading and got about 1.12 nN and 0.169 uN, ten
    times below the printed values. The Methods give no other reading of the parameters (0.03 Np/cm in
    the section on temperature is the same absorption). Supplementary Table 1, which lists the values,
    was not supplied and should be looked at first.
- id: safety-low-mi-and-heating
  statement: The stimulation has a mechanical index below 0.15 and a calculated temperature rise below 0.1
    degrees C.
  source: Discussion, Ultrasound safety, paragraph 1; Methods, Ultrasound-induced temperature rise
  quote: led to negligible calculated temperature rises (< 0.1 °C) at the targeted brain area. In
    addition, the mechanical index (MI) used in these experiments was less than 0.15, given the low peak
    negative pressure (i.e., <100 kPa)
  criterion: Arithmetic on printed parameters. Temperature rise by Eqs. 4 and 5 with the constants of the
    Methods, the highest ISPTA of Table 1 and an exposure of 67 ms. The paper gives no formula for the
    mechanical index; the standard one, peak negative pressure in MPa over the square root of the
    frequency in MHz, is used with 79 kPa and 0.5 MHz. Reproduced when both are below the stated limits.
- id: fig3a-mua-time-locked
  statement: Multi-unit activity in S1 is time-locked to tFUS at PRF 1500 and 3000 Hz, and this
    time-locked activity is absent in the SFLP, SSKF and SSHK (100% and 43%) sham conditions.
  source: Results, Characterizing tFUS stimulation and setup, paragraph 4; Figure 3a
  quote: During tFUS stimulation, increased time-locked neuronal firing was observed in recorded MUA as
    compared to SFLP, SSKF and SSHK conditions
  criterion: The paper shows example traces of three trials from rats under isoflurane and gives no
    test. Its trace is multi-unit activity filtered from 244 Hz to 6 kHz (Methods, MUA and LFP data
    processing). The measure is the paper's PSTH of 50 ms bins with a 95% confidence interval (Figure 3
    legend), on all spikes of a recording. Reproduced when, at PRF 1500 and at 3000 Hz, a tFUS recording
    has the interval of the bin starting at onset above the pre-stimulus rate, and the sham recordings
    of the same animal and PRF do not. Applying the PSTH to multi-unit spikes is this file's choice, and
    an outcome rests on it. The number of recordings that show the pattern is reported.
- id: fig3cd-example-rsu
  statement: An example regular-spiking unit raises its spike rate during tFUS to 6.23 spikes/s at PRF 300 Hz
    and further, to 14.35 spikes/s, at PRF 3000 Hz.
  source: Results, Rat somatosensory cortex, paragraph 2; Figure 3b to 3d
  quote: we found a significant increase of spike rate (6.23 ± 1.10 spikes/s, Fig. 3c ) in a
    regular-spiking somatosensory cortical neuron ... and a further increased spiking rate (14.35 ± 1.65
    spikes/s, Fig. 3d ) was observed in response to the increased sonication temporal energy
  expected:
  - quantity: RSU spike rate in the stimulus bin, PRF 300 Hz
    value: 6.23
    tolerance: 1.1
    unit: spikes/s
  - quantity: RSU spike rate in the stimulus bin, PRF 3000 Hz
    value: 14.35
    tolerance: 1.65
    unit: spikes/s
  criterion: PSTH with 50 ms bins over 478 trials, mean with 95% confidence interval (Figure 3 legend).
    The tolerances are the paper's printed spreads. The unit is under ketamine/xylazine (Methods,
    Extracellular recordings) and is found by its mean IP of 0.85 ms and AHP of 1.8 ms (text) or 1.85 ms
    (legend). Which bin carries the rate is not said; readings are the first bin from onset and the
    highest bin that overlaps the 67 ms of ultrasound. An example cannot be tested on another unit; if
    this one is not in the data, the claim is not testable.
- id: fig3fg-example-fsu
  statement: An example fast-spiking unit does not change its spike rate significantly during tFUS, at PRF
    300 Hz (7.60 against 7.50 spikes/s before the stimulus) or at PRF 3000 Hz (6.50 spikes/s).
  source: Results, Rat somatosensory cortex, paragraph 3; Figure 3e to 3g
  quote: the firing rate (7.60 ± 1.20 spikes/s) was not significantly altered by the ultrasound stimulation
    (PRF = 300 Hz) comparing to pre-stimulus rates (e.g., 7.50 ± 1.20 spikes/s at the time bin of [−0.05,
    0] s). Interestingly, for FSUs, no significant changes in spike rates (6.50 ± 1.30 spikes/s) was
    observed even when ultrasound was administered at a PRF of 10 times higher
  expected:
  - quantity: FSU spike rate in the stimulus bin, PRF 300 Hz
    value: 7.6
    tolerance: 1.2
    unit: spikes/s
  - quantity: FSU spike rate at -0.05 to 0 s, PRF 300 Hz
    value: 7.5
    tolerance: 1.2
    unit: spikes/s
  - quantity: FSU spike rate in the stimulus bin, PRF 3000 Hz
    value: 6.5
    tolerance: 1.3
    unit: spikes/s
  criterion: As fig3cd-example-rsu, for the unit with mean IP 0.70 ms and AHP 0.65 ms (text) or 0.60 ms
    (legend). No test is named; the absence is judged by the PSTH's 95% confidence intervals of the
    stimulus bin and the bin from -0.05 to 0 s overlapping at both PRFs. If this unit is not in the
    data, the claim is not testable.
- id: supp4-rsu-bursting-peak
  statement: Another regular-spiking unit shows a bursting peak in response to tFUS at PRF 1500 Hz, and no
    such increase in the SFLP and SSKF conditions.
  source: Results, Rat somatosensory cortex, paragraph 2; Supplementary Fig. 4 (not read)
  quote: Using the PRF of 1500 Hz, a significant bursting peak, a type of non-Poissonian, tFUS-mediated
    response was shown in the time histogram ... In contrast, the SFLP and SSKF conditions did not
    exhibit such distinct spiking increase due to stimulation
  criterion: The supplement was not supplied, so the unit's features, trials and numbers are not known,
    and an example cannot be tested on another unit. From the main text alone, the measure is the PSTH
    and the return plot of the inter-spike intervals. Not testable unless the unit can be identified.
- id: supp5-fsu-spiking-pattern
  statement: The example fast-spiking unit fires with a shorter refractory period than the example
    regular-spiking unit, and tFUS possibly changes the pattern of its bursting without changing its rate.
  source: Results, Rat somatosensory cortex, paragraph 3; Supplementary Fig. 5b and 5c (not read)
  quote: The return plots (Supplementary Fig. 5b, c ) illustrated a fast-spiking behavior with a shorter
    refractory period than the RSU identified in Fig. 3b ... there was a possible trend of changing the
    spiking pattern of its bursting mode
  criterion: The supplement was not supplied, and the main text gives no number or test for either part.
    The refractory period can be compared only for the two example units of Figure 3, as the shortest
    inter-spike intervals in their return plots. The paper calls the second part a possible trend and
    names no measure of it, so it is not judged. Not testable if the units are not in the data.
- id: fig4a-unit-classes
  statement: Under ketamine/xylazine, k-means on spike durations separates the 199 units of the tFUS condition
    into 146 regular-spiking and 53 fast-spiking units.
  source: Results, Rat somatosensory cortex, paragraph 4; Figure 4a and 4c
  quote: In the tFUS group, 199 identified single units were separated into the two groups, with the RSU
    group containing 146 units
  expected:
  - quantity: RSUs, tFUS, ketamine/xylazine
    value: 146
    tolerance: 14.6
    unit: units
  - quantity: FSUs, tFUS, ketamine/xylazine
    value: 53
    tolerance: 5.3
    unit: units
  criterion: Classes by M3 and M4, counts as totals over the five PRFs (M5). Judged on the expected values.
- id: fig4b-rsu-prf-effect
  statement: Under ketamine/xylazine the firing rates of regular-spiking units during tFUS differ across the
    five PRF levels.
  source: Results, Rat somatosensory cortex, paragraph 5; Figure 4b
  quote: In the RSU group, we found PRF levels have a statistically significant effect on the neuron firing
    rates (Kruskal–Wallis chi-squared = 14.45, p = 0.006)
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 14.45
    p: 0.006
    n: 146 RSUs over five PRFs
  depends_on:
  - fig4a-unit-classes
  criterion: Rates in spikes/s during the UD (M1), one value per unit and PRF (M5), Kruskal-Wallis over the
    five PRFs (M6). Reproduced when p < 0.05. The chi-squared is reported beside the printed one.
- id: fig4b-rsu-posthoc
  statement: Under ketamine/xylazine regular-spiking units fire more at PRF 3000 and 4500 Hz than at 30 Hz.
  source: Results, Rat somatosensory cortex, paragraph 5; Figure 4b
  quote: the RSUs significantly increase their firing rates in response to PRFs at 3000 and 4500 Hz when both
    comparing to that induced by a low PRF at 30 Hz
  statistics:
  - about: RSU rate, PRF 30 Hz against 3000 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.003
    corrected: Bonferroni
  - about: RSU rate, PRF 30 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.0004
    corrected: Bonferroni
  depends_on:
  - fig4a-unit-classes
  criterion: Post hoc tests as in M6 on the values of fig4b-rsu-prf-effect. Reproduced when both pairs have p
    < 0.005 with the higher rate at the higher PRF; partially reproduced when one does. The other eight
    pairs are reported.
- id: fig4b-rsu-rate-rises-with-prf
  statement: The spike rate of regular-spiking units is positively correlated with the PRF.
  source: Results, Rat somatosensory cortex, paragraph 5; Figure 4b
  quote: the spiking rate increases also showed a positive correlation with the increasing PRFs
  depends_on:
  - fig4a-unit-classes
  criterion: The paper gives no coefficient or test. Open, with readings (a) Spearman and (b) Pearson
    correlation of the unit values of fig4b-rsu-prf-effect with PRF in Hz, and (c) Spearman correlation
    of the five group means with PRF. Reproduced when the coefficient is positive under a reading. Its
    p-value is reported and not required, as the paper claims none.
- id: fig4c-fsu-no-prf-effect
  statement: Under ketamine/xylazine the firing rates of fast-spiking units do not differ across PRF levels.
  source: Results, Rat somatosensory cortex, paragraph 5; Figure 4c
  quote: in the FSU group (Fig. 4c ), no significant difference between tFUS conditions can be found
    (Kruskal–Wallis chi-squared = 4.34, p > 0.3)
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 4.34
    p: 0.3
    p_relation: ">"
    n: 53 FSUs over five PRFs
  depends_on:
  - fig4a-unit-classes
  criterion: A claim of absence, judged on the paper's test, Kruskal-Wallis over the five PRFs on rates in
    spikes/s (M1, M5, M6). Reproduced when p is 0.05 or more, not reproduced when below. The group means
    are reported. The paper itself notes that this may be due to the small sample (Discussion, Study limitation).
- id: fig4c-fsu-higher-rate
  statement: Fast-spiking units have a higher mean spike rate during tFUS than regular-spiking units, under
    ketamine/xylazine.
  source: Figure 4c legend
  quote: was observed to have a higher mean spike rate than RSUs
  depends_on:
  - fig4a-unit-classes
  criterion: No test is reported. Reproduced when the mean rate during the UD (M1), over all unit and PRF
    values of the tFUS condition, is higher for FSUs than for RSUs. The means per PRF are reported.
- id: fsu-no-decrease-30-to-300
  statement: Fast-spiking units of rats do not lower their spike rate significantly when the PRF rises from 30 to
    300 Hz, unlike the PV neurons of mice.
  source: Discussion, PRF possible mechanism of the functional neuron-type-specific effects, paragraph 2
  quote: the fast-spiking units, presumably as inhibitory neurons, did not demonstrate a significant decrease
    of spiking rates when the PRF increased from 30 to 300 Hz ( p > 0.05)
  statistics:
  - about: FSU rate, PRF 30 Hz against 300 Hz
    p: 0.05
    p_relation: ">"
  depends_on:
  - fig4a-unit-classes
  criterion: A claim of absence. The sentence before it cites Figure 4b and 4c, so the units are the FSUs under
    ketamine/xylazine and the values are those of fig4c-fsu-no-prf-effect. The test is not named; the
    paper's test for a pair of PRFs, the one-tailed two-sample Wilcoxon (Figure 4 legend), is used for a
    lower rate at 300 Hz, as an assumption. Reproduced when p > 0.05.
- id: ketamine-two-way-anova
  statement: Under ketamine/xylazine the interaction of cell type and PRF is not significant, while PRF is a
    significant factor.
  source: Results, Rat somatosensory cortex, paragraph 5
  quote: Although this interaction was not statistically significant ( p > 0.5) when the rats were anesthetized
    with the ketamine and xylazine, the PRF was still deemed as a significant factor ( p = 0.042)
  statistics:
  - about: interaction of cell type and PRF
    test: two-way ANOVA
    p: 0.5
    p_relation: ">"
  - about: main effect of PRF
    test: two-way ANOVA
    p: 0.042
  depends_on:
  - fig4a-unit-classes
  criterion: Two-way ANOVA (M7) on the rates in spikes/s of fig4b-rsu-prf-effect and fig4c-fsu-no-prf-effect.
    The interaction, a claim of absence, holds when p is 0.05 or more. The effect of PRF holds when p <
    0.05, with the readings of M7 for the sums of squares. Reproduced when both hold, partially when one does.
- id: fig4de-sflp-no-prf-effect
  statement: With the transducer flipped (SFLP), the 110 regular-spiking units show no effect of PRF level.
  source: Results, Rat somatosensory cortex, paragraph 6; Figure 4d and 4e
  quote: the RSU group did not show significant differences among the five levels of sham ultrasound
    conditions, including the SFLP (Kruskal–Wallis chi-squared = 6.58, p > 0.15, Fig. 4e )
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 6.58
    p: 0.15
    p_relation: ">"
    n: 110 RSUs over five PRFs
  expected:
  - quantity: RSUs, SFLP
    value: 110
    tolerance: 11
    unit: units
  - quantity: FSUs, SFLP
    value: 69
    tolerance: 6.9
    unit: units
  criterion: A claim of absence. Classes from the condition's own k-means (M3, M4), rates in spikes/s (M1),
    Kruskal-Wallis over the five PRFs (M5, M6). Reproduced when p is 0.05 or more and not reproduced when
    below; the unit counts are compared with the expected values and reported, and do not decide it.
- id: fig4fg-sskf-no-prf-effect
  statement: With ultrasound at the front of the skull (SSKF), the 192 regular-spiking units show no effect of
    PRF level.
  source: Results, Rat somatosensory cortex, paragraph 6; Figure 4f and 4g
  quote: SSKF (Kruskal–Wallis chi-squared = 6.32, p > 0.15, Fig. 4g ) shams
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 6.32
    p: 0.15
    p_relation: ">"
    n: 192 RSUs over five PRFs
  expected:
  - quantity: RSUs, SSKF
    value: 192
    tolerance: 19.2
    unit: units
  - quantity: FSUs, SSKF
    value: 119
    tolerance: 11.9
    unit: units
  criterion: As fig4de-sflp-no-prf-effect, for the SSKF condition. Reproduced when p is 0.05 or more.
- id: fig4h-tfus-above-sham
  statement: At PRF 3000 Hz regular-spiking units fire more during tFUS than during the SFLP and the SSKF shams.
  source: Results, Rat somatosensory cortex, paragraph 6; Figure 4h
  quote: significant increase of spiking rates was found in the tFUS vs. SFLP and SSKF at this PRF as well
    (Fig. 4h , tFUS vs. SFLP
  statistics:
  - about: RSU rate at PRF 3000 Hz, tFUS against SFLP
    test: two-tail Wilcoxon
    p: 0.033
    n: 31 tFUS and 15 SFLP units
  - about: RSU rate at PRF 3000 Hz, tFUS against SSKF
    test: two-tail Wilcoxon
    p: 0.048
    n: 31 tFUS and 32 SSKF units
  depends_on:
  - fig4a-unit-classes
  criterion: Two-tailed two-sample Wilcoxon tests (Figure 4h legend, group sizes unequal and so unpaired) on
    the RSU rates in spikes/s during the UD at PRF 3000 Hz, at p < 0.05 without correction, as the legend
    names none. Reproduced when both are significant with tFUS higher, partially when one is.
- id: fig5ab-unit-classes
  statement: Under isoflurane, k-means on spike durations separates the 592 units of the tFUS condition into 245
    regular-spiking and 347 fast-spiking units.
  source: Figure 5a and 5b legend; Results, Rat somatosensory cortex, paragraph 7
  quote: The comparison for identified 592 single units across different PRF conditions under direct tFUS
    stimulation condition with isoflurane anesthesia. 245 RSUs and 347 FSUs were separated
  expected:
  - quantity: RSUs, tFUS, isoflurane
    value: 245
    tolerance: 24.5
    unit: units
  - quantity: FSUs, tFUS, isoflurane
    value: 347
    tolerance: 34.7
    unit: units
  criterion: Classes by M3 and M4, counts as totals over the five PRFs (M5). Judged on the expected values,
    under each reading of M3 and M4.
- id: fig5a-rsu-prf-effect
  statement: Under isoflurane the normalized spike rates of regular-spiking units during tFUS differ across the
    five PRF levels.
  source: Results, Rat somatosensory cortex, paragraph 7; Figure 5a
  quote: For 245 identified RSUs, they demonstrated a significant difference in response to the five levels of PRF
    with normalized spiking rates (Fig. 5a , Kruskal–Wallis chi-squared = 42.02, p = 1.65 × 10 −8 )
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 42.02
    p: 1.65e-08
    n: 245 RSUs over five PRFs
  depends_on:
  - fig5ab-unit-classes
  criterion: Normalized rates (M1, M2), one value per unit and PRF (M5), Kruskal-Wallis over the five PRFs
    (M6). Reproduced when p < 0.05. The chi-squared is reported beside the printed one for each reading of
    M2 to M4.
- id: fig5a-rsu-posthoc
  statement: Under isoflurane regular-spiking units respond more at every higher PRF than at 30 Hz, and more at 4500
    Hz than at 300 and 1500 Hz.
  source: Figure 5a legend; direction from Discussion, The selectivity between functional neuronal populations by
    tuning PRF, paragraph 2
  quote: post hoc one-tail two-sample Wilcoxon tests with Bonferroni correction for multiple comparisons (PRF 30 Hz
    vs. PRF 300 Hz ... The RSUs (presumably excitatory neurons) exhibited higher spike rates when stimulated
    with high PRF, thus high duty cycle
  statistics:
  - about: RSU normalized rate, PRF 30 Hz against 300 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.000842
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 1500 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.00176
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 3000 Hz
    test: one-tail two-sample Wilcoxon
    p: 4.84e-05
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 8.36e-09
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 300 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 8.43e-06
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 1500 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.00125
    corrected: Bonferroni
  depends_on:
  - fig5ab-unit-classes
  criterion: Post hoc tests as in M6 on the values of fig5a-rsu-prf-effect. Reproduced when the six pairs have p <
    0.005 with the higher rate at the higher PRF. Partially reproduced when at least three of the six do,
    including 30 against 4500 Hz (the limit of three is this file's, the paper gives none). The four pairs
    the legend does not list are reported.
- id: fig5b-fsu-no-prf-effect
  statement: Under isoflurane the normalized spike rates of fast-spiking units do not differ across PRF levels.
  source: Results, Rat somatosensory cortex, paragraph 7; Figure 5b
  quote: the clustered 347 FSUs were not sensitive to the PRF change (Kruskal–Wallis chi-squared = 6.16, p = 0.19,
    Fig. 5b )
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 6.16
    p: 0.19
    n: 347 FSUs over five PRFs
  depends_on:
  - fig5ab-unit-classes
  criterion: A claim of absence, judged on the paper's test, Kruskal-Wallis over the five PRFs on normalized rates
    (M1, M2, M5, M6), on the main reading. Reproduced when p is 0.05 or more, not reproduced when below. The
    group means and the other readings are reported.
- id: fig5c-interaction
  statement: Under isoflurane cell type and PRF level interact in their effect on the normalized spike rate.
  source: Results, Rat somatosensory cortex, paragraph 7; Figure 5c
  quote: a much significant interaction ( p = 4.09 × 10 −7 ) between the cell type and the PRF levels was observed in
    a two-way ANOVA model (Fig. 5c )
  statistics:
  - about: interaction of cell type and PRF
    test: two-way ANOVA
    p: 4.09e-07
    n: 245 RSUs and 347 FSUs
  depends_on:
  - fig5ab-unit-classes
  criterion: Two-way ANOVA (M7) on the values of fig5a-rsu-prf-effect and fig5b-fsu-no-prf-effect. Reproduced when
    the interaction has p < 0.05. An interaction does not depend on the type of the sums of squares.
- id: three-way-anova-anesthesia
  statement: Cell type, PRF level and anesthesia method (ketamine/xylazine or isoflurane) interact in their effect on
    the normalized spike rate.
  source: Results, Rat somatosensory cortex, paragraph 7
  quote: the three-way interaction among cell type, PRF levels, and anesthesia method (i.e., using ketamine/xylazine
    cocktail with normalizing the data presented in Fig. 4a–c or isoflurane with the normalized data presented in
    Fig. 5a–b ) is statistically significant ( p = 3.37 × 10 −9 )
  statistics:
  - about: interaction of cell type, PRF and anesthesia
    test: three-way ANOVA
    p: 3.37e-09
    n: 199 units under ketamine/xylazine and 592 under isoflurane
  depends_on:
  - fig4a-unit-classes
  - fig5ab-unit-classes
  criterion: Three-way ANOVA with all interactions on normalized rates (M1, M2, M5), the units of Figure 4a to 4c
    normalized in the same way as those of Figure 5. Reproduced when the three-way interaction has p < 0.05.
    It needs the recordings under both anesthetics.
- id: supp6i-rsu-prf-and-anesthesia
  statement: The spike rate of regular-spiking units depends on both the PRF level and the anesthesia method.
  source: Results, Rat somatosensory cortex, paragraph 7; Supplementary Fig. 6i (not read)
  quote: Significant effects of the PRF ( p = 1.97 × 10 −6 ) and the anesthesia method ( p = 0.0069) were found
  statistics:
  - about: main effect of PRF, RSUs
    test: two-way ANOVA
    p: 1.97e-06
  - about: main effect of anesthesia method, RSUs
    test: two-way ANOVA
    p: 0.0069
  depends_on:
  - fig4a-unit-classes
  - fig5ab-unit-classes
  criterion: Two-way ANOVA of PRF and anesthesia (M7) on the RSU values of three-way-anova-anesthesia, with the
    readings of M7 for the sums of squares. The figure was not supplied; that the rates are normalized is read
    from the sentences before. Reproduced when both main effects have p < 0.05, partially when one does. It
    needs the recordings under both anesthetics.
- id: fig5eg-sshk-unit-classes
  statement: The units recorded with ultrasound at the electrode shank separate into 192 regular-spiking and 194
    fast-spiking units at 100% power, and 225 and 300 at 43%.
  source: Figure 5e to 5h legend
  quote: The comparison for identified 386 single units across different PRF conditions under direct 100% power
    delivered at electrode shank stimulation condition. 192 RSUs and 194 FSUs were separated ... 225 RSUs and 300
    FSUs were identified and separated
  expected:
  - quantity: RSUs, SSHK 100%
    value: 192
    tolerance: 19.2
    unit: units
  - quantity: FSUs, SSHK 100%
    value: 194
    tolerance: 19.4
    unit: units
  - quantity: RSUs, SSHK 43%
    value: 225
    tolerance: 22.5
    unit: units
  - quantity: FSUs, SSHK 43%
    value: 300
    tolerance: 30
    unit: units
  criterion: Classes by M3 and M4, a cluster analysis for each SSHK level, counts as totals over the five PRFs (M5).
    Judged on the expected values, under each reading of M3 and M4.
- id: fig5e-sshk100-rsu-no-effect
  statement: With ultrasound at full power on the electrode shank, regular-spiking units show no effect of PRF level.
  source: Results, Rat somatosensory cortex, paragraph 8; Figure 5e
  quote: the 100% SSHK conditions (see details of SSHK levels in Methods) did not show significant spiking rate change
    for RSUs and FSUs (Kruskal–Wallis chi-squared = 1.99, p = 0.74, in Fig. 5e
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 1.99
    p: 0.74
    n: 192 RSUs over five PRFs
  depends_on:
  - fig5eg-sshk-unit-classes
  criterion: A claim of absence, judged on the paper's test, Kruskal-Wallis over the five PRFs on normalized rates
    (Figure 5e to 5h legend; M1, M2, M5, M6), on the main reading. Reproduced when p is 0.05 or more, not
    reproduced when below. The group means and the other readings are reported.
- id: fig5f-sshk100-fsu-no-effect
  statement: With ultrasound at full power on the electrode shank, fast-spiking units show no significant effect of PRF
    level.
  source: Results, Rat somatosensory cortex, paragraph 8; Figure 5f
  quote: did not show significant spiking rate change for RSUs and FSUs ... Kruskal–Wallis chi-squared = 8.39, p =
    0.078, in Fig. 5f
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 8.39
    p: 0.078
    n: 194 FSUs over five PRFs
  depends_on:
  - fig5eg-sshk-unit-classes
  criterion: As fig5e-sshk100-rsu-no-effect, for the FSUs. Reproduced when p is 0.05 or more.
- id: fig5gh-sshk43-no-effect
  statement: With ultrasound at 43% on the electrode shank, the level meant to match the vibration of the electrode tip
    under tFUS, neither regular-spiking nor fast-spiking units show an effect of PRF level.
  source: Results, Rat somatosensory cortex, paragraph 8; Figure 5g and 5h
  quote: No significant effect was observed in both RSUs and FSUs for all SSHK conditions through statistics by
    Kruskal–Wallis H -test
  depends_on:
  - fig5eg-sshk-unit-classes
  criterion: As fig5e-sshk100-rsu-no-effect, for the 225 RSUs and the 300 FSUs of the 43% level, each with its own
    test. The text prints no chi-squared or p-value for these panels. Reproduced when both have p of 0.05 or
    more, partially reproduced when one does.
- id: supp6eh-sshk28-13-no-effect
  statement: With ultrasound at 28% and 13% on the electrode shank, neither cell type shows an effect of PRF level.
  source: Results, Rat somatosensory cortex, paragraph 8; Supplementary Fig. 6e to 6h (not read)
  quote: 28% SSHK (Supplementary Fig. 6e, f ) and 13% SSHK (Supplementary Fig. 6g, h ) were further administered, but
    none of these conditions led the RSUs or FSUs to exhibit significant selectiveness on PRFs
  criterion: As fig5gh-sshk43-no-effect, for the levels 28% and 13%, with a cluster analysis for each level. The
    supplement was not supplied, so counts and p-values are not known. Reproduced when all four tests have p of
    0.05 or more, partially reproduced when two or three do.
- id: supp6ad-firing-only-with-tfus
  statement: Firing rises in time with the ultrasound only when tFUS is directed at the recorded neurons, not when it is
    directed at the electrode shank.
  source: Discussion, Controls for confounding effects, paragraph 2; Supplementary Fig. 6a to 6d (not read)
  quote: the increased neuronal firing aligned to tFUS stimulation was only observed when tFUS is directed at the
    recording neuron population
  depends_on:
  - fig5ab-unit-classes
  - fig5eg-sshk-unit-classes
  criterion: The supplement was not supplied, so the units, the PRFs and any test in the figure are not known. From
    the main text, the measure is the PSTH with 50 ms bins and a 95% confidence interval (Figure 3 legend).
    Open, with readings (a) example units, the RSU and FSU with the strongest response in each condition; (b) the
    PSTH averaged over all units of a class, over the five PRFs. Reproduced when, under one reading, the
    interval of the first bin from onset lies above the mean pre-stimulus rate for RSUs in the tFUS condition,
    and does not for SSHK 100% or SSHK 43%. The rule and both readings are this file's, so an outcome rests on
    an assumption.
- id: fig6b-rsu-prf-effect-constant-dc
  statement: At a constant 60% duty cycle the normalized spike rates of regular-spiking units still differ across the five
    PRF levels.
  source: Results, Functional neuron-type-specific responses to PRF in constant duty cycle, paragraph 2; Figure 6b
  quote: different PRFs resulted in significantly different spiking rates of RSUs with Bonferroni correction for multiple
    comparisons (Fig. 6b , Kruskal–Wallis chi-squared = 70.61, p = 1.69 × 10 −14 )
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 70.61
    p: 1.69e-14
    n: 174 RSUs over five PRFs
  expected:
  - quantity: RSUs, tFUS, constant duty cycle
    value: 174
    tolerance: 17.4
    unit: units
  - quantity: FSUs, tFUS, constant duty cycle
    value: 243
    tolerance: 24.3
    unit: units
  criterion: The stimuli of Table 2. Classes by M3 and M4, normalized rates (M1, M2), Kruskal-Wallis (M5, M6).
    Reproduced when p < 0.05; the unit counts are compared with the expected values and reported, and do not
    decide it.
- id: fig6b-rsu-posthoc-constant-dc
  statement: At a constant duty cycle the response of regular-spiking units at PRF 30 Hz differs from that at every
    higher PRF, and those at 300 against 4500, 1500 against 3000 and 1500 against 4500 Hz differ too.
  source: Figure 6b legend
  quote: post hoc one-tail two-sample Wilcoxon tests with Bonferroni correction for multiple comparisons (PRF 30 Hz vs. PRF
    300 Hz ... PRF 1500 Hz vs. PRF 3000 Hz ... PRF 1500 Hz vs. PRF 4500 Hz
  statistics:
  - about: RSU normalized rate, PRF 30 Hz against 300 Hz
    test: one-tail two-sample Wilcoxon
    p: 4.52e-05
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 1500 Hz
    test: one-tail two-sample Wilcoxon
    p: 5.76e-11
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 3000 Hz
    test: one-tail two-sample Wilcoxon
    p: 4.18e-09
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 2.86e-08
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 300 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.00105
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 1500 Hz against 3000 Hz
    test: one-tail two-sample Wilcoxon
    p: 9.3e-05
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 1500 Hz against 4500 Hz
    test: one-tail two-sample Wilcoxon
    p: 7.92e-07
    corrected: Bonferroni
  depends_on:
  - fig6b-rsu-prf-effect-constant-dc
  criterion: Post hoc tests as in M6 on the values of fig6b-rsu-prf-effect-constant-dc. The text does not say which PRF
    of a pair is higher, and the figure was not supplied, so each pair is tested in both directions and the
    direction is reported and compared with Figure 6b if it can be seen. Reproduced when all seven pairs have p <
    0.005 in one direction. Partially reproduced when at least four do (this file's limit).
- id: fig6c-fsu-no-prf-effect-constant-dc
  statement: At a constant 60% duty cycle the normalized spike rates of fast-spiking units do not differ across PRF levels.
  source: Results, Functional neuron-type-specific responses to PRF in constant duty cycle, paragraph 2; Figure 6c
  quote: not significantly changing the spiking rate of FSUs (Fig. 6c , Kruskal–Wallis chi-squared = 7.84, p > 0.09)
  statistics:
  - test: Kruskal-Wallis
    statistic: chi-squared = 7.84
    p: 0.09
    p_relation: ">"
    n: 243 FSUs over five PRFs
  criterion: A claim of absence, as fig5b-fsu-no-prf-effect, on the stimuli of Table 2 with classes by M3 and M4.
    Reproduced when p is 0.05 or more.
- id: fig6d-interaction-constant-dc
  statement: At a constant duty cycle cell type and PRF level interact in their effect on the normalized spike rate.
  source: Results, Functional neuron-type-specific responses to PRF in constant duty cycle, paragraph 2; Figure 6d
  quote: the two-way ANOVA presented a significant interaction between the cell type and PRF ( p = 4.51 × 10 −10 )
  statistics:
  - about: interaction of cell type and PRF
    test: two-way ANOVA
    p: 4.51e-10
    n: 174 RSUs and 243 FSUs
  criterion: Two-way ANOVA (M7) on the values of fig6b-rsu-prf-effect-constant-dc and
    fig6c-fsu-no-prf-effect-constant-dc. Reproduced when the interaction has p < 0.05.
- id: fig6ef-sskf-no-effect-constant-dc
  statement: At a constant duty cycle neither cell type responds to PRF level in the SSKF sham.
  source: Results, Functional neuron-type-specific responses to PRF in constant duty cycle, paragraph 2; Figure 6e and 6f
  quote: RSUs and FSUs showed homogeneous lack of response to the SSKF conditions. 120 RSUs, 128 FSUs. No significant
    effect of the ultrasound conditions was observed through statistics by Kruskal–Wallis two-sided H -test
  expected:
  - quantity: RSUs, SSKF, constant duty cycle
    value: 120
    tolerance: 12
    unit: units
  - quantity: FSUs, SSKF, constant duty cycle
    value: 128
    tolerance: 12.8
    unit: units
  criterion: A claim of absence, on the paper's test, Kruskal-Wallis over the five PRFs for each class (M1 to M6). The
    legend does not say if these rates are normalized; normalized rates, as in the rest of Figure 6, are the
    main reading and spikes/s the variant. No p-value is printed. Reproduced when both have p of 0.05 or more,
    partially when one does. The unit counts are reported and do not decide it.
- id: tbd-comparison-rsu
  statement: Across the constant tone-burst (Figure 5) and constant duty cycle (Figure 6) experiments, the normalized rate of
    regular-spiking units depends on PRF and on whether the tone-burst duration is constant, without an interaction.
  source: Results, Functional neuron-type-specific responses to PRF in constant duty cycle, paragraph 3
  quote: In the RSU group, we found a statistically significant different normalized spiking rate effected by both PRF
    levels ( p < 0.001) and by whether TBD was held constant or not ( p < 0.001), though the interaction between
    these two factors was not significant
  statistics:
  - about: main effect of PRF, RSUs
    test: two-way ANOVA
    p: 0.001
    p_relation: "<"
    n: 245 RSUs (Figure 5) and 174 RSUs (Figure 6)
  - about: main effect of constant tone-burst duration, RSUs
    test: two-way ANOVA
    p: 0.001
    p_relation: "<"
    n: 245 RSUs (Figure 5) and 174 RSUs (Figure 6)
  depends_on:
  - fig5ab-unit-classes
  - fig6b-rsu-prf-effect-constant-dc
  criterion: Two-way ANOVA of PRF and experiment (M7) on the RSU values of Figures 5a and 6b, with the readings of M7 for
    the main effects. Reproduced when both main effects have p < 0.05 and the interaction has p of 0.05 or
    more; partially reproduced when two of the three hold. It needs the recordings of both experiments.
- id: tbd-comparison-fsu
  statement: In the same comparison the normalized rate of fast-spiking units does not depend on PRF, depends on whether the
    tone-burst duration is constant, and shows a marginal interaction.
  source: Results, Functional neuron-type-specific responses to PRF in constant duty cycle, paragraph 3
  quote: for the FSU group, we did not observe significantly different normalized spiking rate effected by the PRF level ( p >
    0.20) and observed a significant effect by whether TBD was held constant or not ( p = 7.62 × 10 −6 ); the
    interaction between the PRF and TBD was marginally significant ( p = 0.05)
  statistics:
  - about: main effect of PRF, FSUs
    test: two-way ANOVA
    p: 0.2
    p_relation: ">"
    n: 347 FSUs (Figure 5) and 243 FSUs (Figure 6)
  - about: main effect of constant tone-burst duration, FSUs
    test: two-way ANOVA
    p: 7.62e-06
    n: 347 FSUs (Figure 5) and 243 FSUs (Figure 6)
  - about: interaction of PRF and constant tone-burst duration, FSUs
    test: two-way ANOVA
    p: 0.05
    n: 347 FSUs (Figure 5) and 243 FSUs (Figure 6)
  depends_on:
  - fig5ab-unit-classes
  - fig6c-fsu-no-prf-effect-constant-dc
  criterion: As tbd-comparison-rsu, on the FSU values of Figures 5b and 6c. Reproduced when PRF has p of 0.05 or more and the
    experiment has p < 0.05; partially reproduced when one holds. The interaction is reported and does not
    decide, as the paper calls it marginal.
- id: fig7c-pv-camkii-waveforms
  statement: Optotagged PV neurons and CaMKII-alpha neurons of mice differ in the duration of both the initial phase and the
    afterhyperpolarization of their spikes, as fast-spiking and regular-spiking units do.
  source: Results, Optotagging in mice, paragraph 2; Figure 7c
  quote: Between PV and CaMKII-alpha neurons, we observed significant differences in the action potential waveforms regarding
    the IP and AHP phase durations, validating our method for separating neuron population in rats
  statistics:
  - about: IP duration, PV against CaMKIIa
    test: one-tail Wilcoxon
    p: 6.0e-05
    n: 53 PV and 50 CaMKIIa neurons
  - about: AHP duration, PV against CaMKIIa
    test: one-tail Wilcoxon
    p: 3.0e-12
    n: 53 PV and 50 CaMKIIa neurons
  criterion: IP and AHP as in M3, for neurons whose rate rises above the 99% confidence interval of spontaneous firing within
    10 ms of the light pulse (Methods, Stimulation at S1 in optogenetic mice). One-tailed two-sample Wilcoxon
    tests at p < 0.05. The tail is not stated; shorter durations in PV neurons is read from the FSU definition
    and the example units (0.55 and 0.85 ms against 0.60 and 1.10 ms, Figure 7b legend). Reproduced when both
    are shorter in PV neurons with p < 0.05, partially when one is.
- id: fig7d-pv-prefer-30hz
  statement: PV neurons of mice have higher spike rates during tFUS at PRF 30 Hz than at 300 Hz.
  source: Results, Optotagging in mice, paragraph 2; Figure 7d
  quote: In PV neurons, spike rates were higher under tFUS stimulation at PRF of 30 Hz (Fig. 7d , p < 0.001)
  statistics:
  - about: PV spike rate, PRF 30 Hz against 300 Hz
    test: two-tail Wilcoxon
    p: 0.0002
    n: 28 neurons at 30 Hz and 25 at 300 Hz
  criterion: Two-tailed two-sample Wilcoxon test (Figure 7d legend, unequal groups) on the spike rate during the UD (M1) of
    optotagged PV neurons. The text says spike rates and not normalized rates, so spikes/s is used. Reproduced
    when p < 0.05 with the higher rate at 30 Hz.
- id: fig7e-camkii-prefer-300hz
  statement: CaMKII-alpha neurons of mice have higher spike rates during tFUS at PRF 300 Hz than at 30 Hz.
  source: Results, Optotagging in mice, paragraph 2; Figure 7e
  quote: in CaMKII-alpha neurons, significantly higher spike rates were observed during tFUS stimulation at PRF of 300 Hz
  statistics:
  - about: CaMKIIa spike rate, PRF 30 Hz against 300 Hz
    test: two-tail Wilcoxon
    p: 0.016
    n: 27 neurons at 30 Hz and 15 at 300 Hz
  criterion: As fig7d-pv-prefer-30hz, for CaMKIIa neurons. Reproduced when p < 0.05 with the higher rate at 300 Hz. The paper
    disagrees with itself in two places. The Results print p < 0.01 and the legend p = 0.016, and the legend's
    value is recorded. The two groups add up to 42 neurons where Figure 7c has 50, with no reason given.
- id: supp2-a1-not-activated
  statement: tFUS at S1 does not activate the primary auditory cortex, which shows the spatial specificity of the response.
  source: Results, Characterizing tFUS stimulation and setup, paragraph 4; Discussion, Controls for confounding effects,
    paragraph 3; Supplementary Fig. 2a to 2c (not read)
  quote: we did not observe significant activations at auditory cortex (Supplementary Fig. 2a–c ) when the low-intensity tFUS was
    targeted at S1
  criterion: The supplement was not supplied, so the signal, the test and the sample are not known. The claim needs recordings
    from A1 during tFUS at S1. The main text names no test, so no rule is fixed here; without the figure the
    claim is underspecified.
- id: supp2d-supp3-lfp-is-neural
  statement: tFUS evokes a time-locked local field potential in S1 that the authors take to be a neural response and not an
    artifact, supported by recordings before and after euthanasia.
  source: Results, Characterizing tFUS stimulation and setup, paragraph 4; Supplementary Figs. 2d and 3 (not read)
  quote: all tFUS aligned activations, such as the aforementioned MUA (Fig. 3a ) and LFP (Supplementary Fig. 3 ), observed at the
    electrodes were deemed to be direct neural responses to the ultrasound energy depositions
  criterion: The supplement was not supplied, so the numbers and any test are not known. The LFP is band-passed from 1 to 244 Hz
    and averaged over trials locked to ultrasound onset (Methods, MUA and LFP data processing). The claim needs
    LFP recordings of the same animal before and after euthanasia. The main text names no test, so without the
    figures the claim is underspecified.
- id: supp8-faster-recovery
  statement: Rats given tFUS at S1 (PRF 1500 Hz) recover from anesthesia faster than rats in sham conditions.
  source: Discussion, Controls for confounding effects, paragraph 1; Supplementary Fig. 8 and Supplementary Note 1 (not read)
  quote: rats with tFUS stimulation directly at S1 (PRF = 1500 Hz) recovered from anesthesia significantly faster than rats during
    sham conditions
  criterion: The supplement was not supplied, so the recovery times, the sample and the test are not known. The claim needs
    recovery times for tFUS and each sham group. The main text says only that the difference is significant, so
    without the supplement the claim is underspecified.
- id: supp9-10-deafened-animals
  statement: Local activation of S1 by tFUS, seen in the local field potential, remains in chemically deafened rats and
    genetically deafened mice, so it does not depend on hearing.
  source: Discussion, Controls for confounding effects, paragraphs 1 and 3; Supplementary Figs. 9 and 10 and Supplementary Note 2
    (not read)
  quote: In both chemically deafened and genetically deafened rodents, local activations were observed through the LFP when tFUS was
    directed at S1
  criterion: The supplement was not supplied, so the numbers, the sample and the test are not known, though the abstract names
    this result. The LFP is band-passed from 1 to 244 Hz and averaged over trials locked to ultrasound onset
    (Methods, MUA and LFP data processing). The claim needs LFP recordings of deafened animals. The main text
    names no test, so without the supplement the claim is underspecified.
- id: supp12-no-tissue-damage
  statement: Histology right after stimulation shows no neuronal damage, hemorrhage or inflammation at the stimulated site.
  source: Discussion, Ultrasound safety, paragraph 1; Supplementary Fig. 12 (not read)
  quote: hematoxylin and eosin stains gathered immediately after stimulation at S1 showed no evidence of neuronal damage, local
    hemorrhage or inflammatory response at the stimulation site
  criterion: Judged by eye on H&E sections of 5 to 10 microns (Methods, Histology). It needs the section images. The paper gives
    no score or count.
EOF
python tools/claims_check.py claims/yu-2021.yaml paper/10.1038-s41467-021-22743-7.txt
grep -nE '—|\brather\b' claims/yu-2021.yaml; git status --short
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/yu-2021.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[ (k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')],sum(len(x.get('statistics',[])) for x in c))
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The one flagged value is correct: the legend prints it as "9.30 × 10 −5", a trailing-zero form the checker doesn't recognise. I'll note that in the header and give one clipped quote its subject.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/yu-2021.yaml';s=open(p).read()
a='  quote: was observed to have a higher mean spike rate than RSUs\n'
assert s.count(a)==1
s=s.replace(a,'  quote: The FSU group ... was observed to have a higher mean spike rate than RSUs\n')
b='# The title and description of the record'
assert s.count(b)==1
s=s.replace(b,'''# The quote checker does not find p = 9.3e-05 (Figure 6b, PRF 1500 against 3000 Hz), as the paper
# prints it "9.30 x 10-5"; confirmed by reading.
'''+b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/yu-2021.yaml paper/10.1038-s41467-021-22743-7.txt; grep -n -o "PRF 3000 Hz: p = 9.30 × 10 −5" paper/*22743-7.txt | head -1
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/yu-2021.yaml` with 48 claims, but the paper's supplement was not supplied and I could not read its code. The checker passes the schema and finds every quote. Its one remaining flag is p = 9.3e-05, which the paper prints as "9.30 × 10 −5"; I confirmed it by reading.

## Text read
- **Read:** the version of record (PMC8097024), including main text, Methods, tables and legends.
- **Not supplied:** the Supplementary Information, Source Data, Reporting Summary, peer review file and PDF. I saw no figures.
- **Code not read:** the paper's normalization code is in the same Figshare zip as the data, which I may not open.
- **Why I did not stop:** Figures 2 to 7 have their tests, sample sizes and Methods in the main text. The 9 claims with ids starting `supp` rest on single sentences of the main text. **If you read the stop rule more strictly, hold this file until the supplement is supplied.**

## Claims
| | Claims |
|---|---|
| With a quote | 48 |
| With statistics | 25 (44 entries) |
| With a criterion | 48 |
| With expected values | 11 |

The archive describes the data as 10 rats under isoflurane, with ultrasound at S1 and at the electrode shank at 100% and 43%. That is the Figure 5 experiment.

## Details left open
- **Normalized rate (Figures 5 and 6):** the paper says only "trail-specific baseline" (sic).
  - Windows: 50 ms before onset, 67 ms before onset, or the whole pre-stimulus period.
  - Formulas: ratio over all trials, ratio per trial, or relative change.
  - The deposited code settles this if it fixes the choice.
- **Spike durations:** as deposited, or measured from onset with the baseline at zero or at the mean of the first samples.
- **k-means:** unscaled durations (the MATLAB default) or z-scored.
- **ANOVA main effects:** type I, II or III sums of squares. The highest-order interactions are unaffected.
- **Correlation of rate with PRF (pulse repetition frequency):** Spearman or Pearson on units, or Spearman on group means.
- **Example-unit rates (Figure 3):** first bin from onset, or highest bin during the ultrasound.
- **Shank control PSTHs (Supplementary Fig. 6a to 6d):** example units or class averages.
- **Figure 6e and 6f rates:** normalized as the main reading, spikes/s as the variant.
- **Figure 6b pairs:** the text gives no direction, so both are tested.
- **Inferred from the printed numbers:** units at each PRF are independent groups, and post hoc p-values are uncorrected and judged at 0.005.

## Inconsistencies in the paper
- **Radiation force:** the printed range is ten times what the paper's own formula and parameters give.
- **Figure 7e:** the Results say p < 0.01, but the legend says p = 0.016.
- **CaMKIIa neurons:** the two groups add up to 42, where Figure 7c has 50.

## Missing for specific claims
- **Supplement:** the claims on auditory cortex, field potentials, recovery from anesthesia and deafened animals have no test or numbers in the main text. They are marked underspecified. The deafened-animal result is named in the abstract, so the supplement is worth getting.
- **Figure 5g and 5h:** no p-values are printed in the text.

## End of run

18 turns, 5 minutes, $1.80 at API prices, result: success.
