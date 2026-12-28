# pressler-2025 · claims · run 51778514188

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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## /{p=0} /^## .*[Rr]eader/{p=1} p' docs/protocol.md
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1198-25.2025.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls claims | grep -i press; ls papers/datasets | grep -i press; cat papers/datasets/pressler-2025.yaml; git log -3 --format='%ad %s'; sed -n 1,60p claims/bressan-2026.yaml
```

```
total 76
drwxr-xr-x  2 runner runner  4096 Dec 25 11:39 .
drwxr-xr-x 20 runner runner  4096 Dec 25 11:39 ..
-rw-r--r--  1 runner runner 66091 Dec 25 11:39 10.1523-jneurosci.1198-25.2025.txt
pressler-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1523/jneurosci.1198-25.2025
title: 'Early and Late Phases of Sensory-Evoked Olfactory Bulb Inhibition Are Mediated by Parallel Local
  Circuits: Attenuation of Fast Tufted Cell Axo-dendritic Inputs to Granule Cells by Adenosine A1 Receptors'
datasets:
- archive: dandi
  id: 001789
  relation: primary
Fri Dec 25 06:33:18 2026 -0500 Paper match for DANDI:001789: matched
# Claims for Bressan, Long, Jiang et al. (2026) on dandiset 001790.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: paper/10.1177-0271678x261492627.txt. It opens with the version of record's abstract
[... 55 more lines not kept]
```

**Agent**

The full text includes the Methods, and it cites no supplement. Next I'll check the linked code and the archive's title and description.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 60 https://api.dandiarchive.org/api/dandisets/001789/versions/draft/ | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
print(d.get('name'));print(d.get('description'));print(d.get('relatedResource'));print(d.get('version'))"
mkdir -p tor && cd tor && curl -sS -m 60 "https://api.github.com/repos/StrowbridgeLab/Toronado-Laser-Scanning/commits?per_page=1" | head -c 600; curl -sS -m 60 "https://api.github.com/repos/StrowbridgeLab/Toronado-Laser-Scanning/git/trees/HEAD?recursive=1" | grep '"path"' | head -120; curl -sS -m 60 https://api.github.com/orgs/StrowbridgeLab/repos | grep -E '"(full_name|description)"'
```

**Agent calls Bash**

```bash
sed -n 60,400p claims/bressan-2026.yaml; grep -ln "jerk\|EPSP" claims/*.yaml | head
```

Result: the fetched text is not kept.

```
#   the main reading and (b) a variant. Whether the cone of influence is excluded is not stated;
#   all samples are kept (the cwt default output), and excluding it is a variant.
# - Response variables. dBFI = log(BFI_t / BFI_baseline) and dVOP = log(VOP_t / VOP_baseline),
#   t in Stim, 0min, 30min, natural log (the formula is garbled; the natural log is fixed by the
#   Results converting 0.26 to 30% and 0.32 to 38%).
# - Model 1. dBFI ~ Treatment * Timepoint + Sex + (1|ID). Model 2. dVOP ~ Treatment * Timepoint
#   + CraniotomyAge + Sex + (1|ID), CraniotomyAge in days after craniotomy. Model 3 (24 h). dVOP
#   ~ Treatment + (1|ID). The operator between Treatment and Timepoint is garbled; the full
#   interaction is read because the Results report a separate GENUS against Control difference
#   at each timepoint. Reference levels Control, 0min and Female (Figure 3B legend).
# - Tests. "LME model t-test", a t-test on estimated marginal means with Satterthwaite degrees of
#   freedom and Tukey adjustment for multiple comparisons, in R. The R packages are not named;
#   lme4/lmerTest with emmeans (REML fit, EMMs at the mean days after craniotomy and averaged
#   over sex) is the standard choice. A difference "compared to Baseline" is the test of a
#   treatment and timepoint EMM against zero; between timepoints or treatments, a pairwise
#   contrast. The family over which Tukey is applied is open; readings are (a) pairwise contrasts
#   among all six treatment and timepoint cells, (b) contrasts within each treatment or within
#   each timepoint. Whether the tests of an EMM against zero are adjusted is not stated (Tukey
#   applies to pairwise contrasts); readings are (i) unadjusted, the emmeans default, (ii)
#   Bonferroni over the EMMs of the model. 95% CIs as EMM +/- t* SE.
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
from scipy import stats as s
for n,t,d in [('1E',4.62,10),('1F',4.05,10),('1H',2.973,10),('1I',3.144,8),('2C',3.53,9),('4B',4.856,9),('4D',4.426,7),('4E',2.929,9),('4F',3.092,4),('5B',3.42,5),('5C',4.10,5),('5E',7.89,4),('7Ca',2.466,16),('7Cb',2.544,18),('7G',2.289,12),('8G',5.182,6),('8H',3.223,11),('8Hapv',6.022,5),('9C',4.983,5),('9D',3.080,5),('9F',4.205,5),('ado',3.84,3),('prel',4.671,8),('psb',3.360,6)]: print(n,2*s.t.sf(t,d))
from math import comb; print(2/comb(19,6)); r=.36;import math;t=r*math.sqrt(16/(1-r*r));print('8I',2*s.t.sf(t,16))
"
cd $TMPDIR; curl -sS -m 60 https://raw.githubusercontent.com/StrowbridgeLab/Toronado-Laser-Scanning/6f001938a147e090037465d99b8c0b2d0b98148e/ReadMe.md | head -c 2500
echo; curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH:%22Strowbridge%20BW%22%20AND%20(PUB_YEAR:2008%20OR%20PUB_YEAR:2010%20OR%20PUB_YEAR:2012%20OR%20PUB_YEAR:2020)&format=json&pageSize=30" | python3 -I -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('pmcid'),r['pubYear'],r['title'],r.get('isOpenAccess'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -c "
import math
def p2(t,d):
    c=math.gamma((d+1)/2)/math.sqrt(d*math.pi)/math.gamma(d/2);n=20000;h=t/n
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return 1-2*h/3*(f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n)))
for n,t,d in [('1E',4.62,10),('1F',4.05,10),('1H',2.973,10),('1I',3.144,8),('2C',3.53,9),('4B',4.856,9),('4D',4.426,7),('4E',2.929,9),('4F',3.092,4),('5B',3.42,5),('5C',4.10,5),('5E',7.89,4),('7Ca',2.466,16),('7Cb',2.544,18),('7G',2.289,12),('8G',5.182,6),('8H',3.223,11),('8Hapv',6.022,5),('9C',4.983,5),('9D',3.080,5),('9F',4.205,5),('ado',3.84,3),('prel',4.671,8),('psb',3.360,6),('8I',.36*math.sqrt(16/(1-.36**2)),16)]: print(n,'%.5f'%p2(t,d))
print(2/math.comb(19,6))"
cd $TMPDIR; for i in PMC7726531 PMC5546755 PMC2840722; do curl -sSL -m 60 -o $i.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/$i/fullTextXML"; curl -sSL -m 60 -A "Mozilla/5.0" -o $i.html "https://pmc.ncbi.nlm.nih.gov/articles/$i/"; wc -c $i.xml $i.html; done
for f in PMC*.xml PMC*.html; do echo "== $f"; python3 -I - $f <<'E'
import re,sys,html
t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',open(sys.argv[1],errors='replace').read())))
for m in re.finditer(r'jerk|initial slope|paired-pulse ratio|event detection|EPSPs were detected|failure',t): 
    print('-',t[max(0,m.start()-250):m.end()+350])
E
done | head -c 14000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/pressler-2025.yaml <<'EOF'
# Claims for Pressler & Strowbridge (2025), "Early and Late Phases of Sensory-Evoked Olfactory
# Bulb Inhibition Are Mediated by Parallel Local Circuits", on dandiset 001789.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1523-jneurosci.1198-25.2025.txt, the version of record (J Neurosci,
# doi:10.1523/jneurosci.1198-25.2025) from the PubMed Central web page, with Introduction,
# Materials and Methods, all figure legends, Results and Discussion. The text cites no supplement.
# No PDF was supplied, so the figures themselves were not seen; values shown only as bars or
# points in a figure are not given here. Two results are described as data not shown or without a
# figure. The dataset's data and files were not looked at, only its title and description, which
# say it is the dataset of this paper and do not list the experiments it holds.
#
# Code. The only code the paper links is the two-photon imaging control software
# (github.com/StrowbridgeLab/Toronado-Laser-Scanning, commit 6f00193). Its file list and part of
# its ReadMe were read: it operates the microscope and holds no electrophysiology analysis. The
# "custom Python programs" that detected EPSPs and computed the measures are not linked. The
# papers cited for the detection algorithm (Larimer and Strowbridge 2008, 2010; Hyde and
# Strowbridge 2012) were not read.
#
# Data the paper used. Horizontal and sagittal olfactory bulb slices (300 um) from Sprague Dawley
# rats of either sex, P14 to P21, recorded at 29 to 31 C. The number of rats is not given; n is
# cells. Whole-cell and cell-attached patch recordings from granule cells (GC), mitral cells (MC),
# middle tufted cells (mTC) and external tufted cells (eTC), low-pass filtered at 5 kHz, sampled
# at 10 kHz, not corrected for the junction potential. Drugs in the bath: adenosine 100 uM, the A1R
# agonist CCPA 50 nM, the A1R antagonist DPCPX 200 nM, preladenant (A2a) 200 nM, PSB-603 (A2b)
# 200 nM, APV 25 uM, DNQX 10 uM, gabazine 10 uM. Experiments by figure:
#   Fig 1  GC current clamp, glomerular layer stimulation (100 uA), CCPA (11 GCs), APV (9 GCs),
#          adenosine (4), adenosine + DPCPX (3).
#   Fig 2  MC (6) and mTC (5) voltage clamp, CsCl internal, 10 ms depolarizing step, CCPA, CCPA + APV.
#   Fig 3  EPSP slopes: 85 EPSPs of 6 MC/GC pairs taken from the authors' 2017 paper; spontaneous
#          EPSPs in intact GCs; glomerular stimulation of truncated GCs; two-photon guided
#          stimulation near GC proximal dendrites (13 LANDD EPSPs).
#   Fig 4  Spontaneous EPSPs in GCs, adenosine (10), CCPA (8), adenosine with antagonists.
#   Fig 5  Minimal stimulation of LANDD EPSPs in GCs, CCPA (6 focal, 5 glomerular, GCL examples).
#   Fig 6  Two-photon reconstructions of MC, mTC and eTC axons (14 MCs); step responses.
#   Fig 7  CCPA on membrane potential of MC, mTC, eTC, GC; cell-attached spikes to olfactory
#          sensory neuron (OSN) layer stimulation, CCPA in 6 eTCs.
#   Fig 8  Truncated MCs at +10 mV, Cs-methylsulfate internal, glomerular stimulation, CCPA, APV.
#   Fig 9  OSN layer stimulation, GC EPSPs (6) and truncated MC IPSCs (6), CCPA.
#
# Methods common to the claims, from Data analysis and statistics unless said otherwise.
# - Truncated GC: apical dendrite severed in the GCL before ramifying in the EPL. Truncated MC:
#   apical dendrite severed in the EPL before forming a tuft. All others are intact.
# - Initial slope: slope of the EPSP rise from 5 to 50% of the peak amplitude. LANDD (large
#   amplitude nondendrodendritic) EPSP: initial slope >= 750 mV/s; dendrodendritic, < 750 mV/s
#   (Figure 3A and 3B legends). How the slope between 5 and 50% is computed is open; readings are
#   (a) the straight line between the two crossings, (b) a linear regression on the samples between.
# - Early window 4 to 24 ms after the stimulus, late window 50 to 70 ms (Results, Adenosine
#   modulation of granule cell excitation, paragraphs 3 and 4; Figure 1 and 9 legends).
# - Summary values are mean +/- SEM over cells. t tests for normally distributed data,
#   Mann-Whitney U otherwise, SciPy 1.4.1. All tests are taken as two-sided, the SciPy default for
#   t tests. Recomputed from the printed T and df, the printed p-values are the two-sided ones,
#   except in fig1b-adenosine-peak (see there).
#
# Details the paper leaves open, with the readings used wherever a criterion names them.
# - SWEEPS. Which sweeps form each cell's control and drug averages. Readings (a) all sweeps the
#   record assigns to the condition, (b) only sweeps after the drug effect has settled, taken as
#   the last half of the condition's sweeps.
# - BASELINE. What an evoked response is measured from. Readings (a) the mean of the whole
#   recorded period before the stimulus, (b) the mean of the 10 ms before the stimulus. The 10 ms
#   is a choice made here.
# - TEST INPUT. Whether a paired t test was run on raw values or on percent of control. Readings
#   (a) paired t test of raw control and drug values, (b) one-sample t test of percent of control
#   against 100. Both have the printed degrees of freedom.
# - PERCENT. A mean effect given as percent of control. Readings (a) mean over cells of each
#   cell's ratio, (b) ratio of the means over cells.
# - DETECTION. Spontaneous EPSPs were found with an "up-jerk" algorithm and verified by eye. Its
#   filter and threshold are in the cited papers only. Readings (a) event times deposited with the
#   data, if any, (b) the up-jerk algorithm with the settings of the cited papers. No threshold may
#   be chosen by its effect on the result, and one setting serves both conditions of a cell. For
#   evoked IPSC counts the paper names no detector; the reading is the same algorithm applied to
#   outward currents.
# - SUCCESS. When a minimal stimulation trial counts as an EPSP. Readings (a) an evoked EPSP with
#   initial slope > 750 mV/s, (b) any evoked EPSP distinguishable from a failure.
# When readings give different outcomes, docs/protocol.md (Reader, step 3) says how to decide.
schema_version: 2
paper: doi:10.1523/jneurosci.1198-25.2025
claims:
- id: fig1a-gc-epsp-latency
  statement: Glomerular layer stimulation evokes depolarizations in granule cells with a long
    latency (3.49 ms on average), which the paper takes as a sign that they are disynaptic.
  source: Results, Adenosine modulation of granule cell excitation, paragraph 1; Figure 1A
  quote: we routinely observe rapid onset synaptic depolarizations (or inward currents under
    voltage-clamp conditions) in GCs that appear to be disynaptic because of their long latency
    (3.49 ± 0.26 ms, N = 9)
  expected:
    quantity: mean latency of glomerular-evoked GC responses
    value: 3.49
    tolerance: 0.26
    unit: ms
  criterion: Mean over GCs of the time from the glomerular stimulus to response onset. The
    tolerance is the paper's SEM. How onset was measured is open; readings are (a) the time of
    5% of the peak, the lower bound of the paper's slope measure, (b) the time at which the line
    through the 5 to 50% rise meets the baseline. Which 9 GCs were used is not said; the
    reading is all GCs with glomerular stimulation in control solution. Reproduced when the mean
    is within tolerance under one reading.
- id: fig1a-glutamate-block
  statement: The granule cell response to glomerular layer stimulation is abolished by ionotropic
    glutamate receptor antagonists (DNQX and APV).
  source: Figure 1A; Results, Adenosine modulation of granule cell excitation, paragraph 1
  quote: Excitatory responses to glomerular layer stimulation in a GC are abolished by ionotropic
    glutamate receptor antagonists (10 µM DNQX and 25 µM d-APV)
  criterion: The paper shows one example GC and gives no number or test. Average response in
    control and in DNQX + APV, measured from BASELINE. "Abolished" is given no threshold; the
    reading used here is that the peak of the average response in the antagonists, after the stimulus
    artifact, does not exceed the peak found in an equally long period before the stimulus.
    Reproduced when this holds in every GC recorded with both antagonists. The percent of control
    is reported.
- id: fig1b-adenosine-peak
  statement: Adenosine (100 uM) reduces the peak amplitude of glomerular-evoked granule cell EPSPs
    in all four cells tested, to 9.2% of control on average.
  source: Results, Adenosine modulation of granule cell excitation, paragraph 2; Figure 1B
  quote: reduced the peak amplitude of glomerular-layer GC EPSPs in four of four experiments ...
    The mean reduction in EPSP amplitude was to 9.2 ± 23.6% of control (N = 4; statistically
    different from control EPSP amplitudes
  statistics:
  - test: one population t test
    statistic: t = 3.84
    p: 0.015
    n: 4 GCs
  expected:
    quantity: GC EPSP peak amplitude in adenosine, percent of control
    value: 9.2
    tolerance: 23.6
    unit: "%"
  criterion: Peak amplitude from BASELINE of the average EPSP per GC and condition, as percent of
    control; one-sample t test against 100. The tolerance is the paper's SEM. The printed p of
    0.015 is the one-sided value for t = 3.84 with N = 4 (the two-sided value is 0.031), so both
    are reported and the claim is judged at p < 0.05 two-sided. Reproduced when all GCs show a
    reduction, the mean is within tolerance and the test is significant; partially reproduced when
    the test is significant and the mean is outside tolerance. SWEEPS and BASELINE readings are run.
- id: fig1b-dpcpx-occludes
  statement: The A1R antagonist DPCPX (200 nM), applied together with adenosine, prevents the
    attenuation of the evoked granule cell EPSP, which is restored to 116.3% of control.
  source: Results, Adenosine modulation of granule cell excitation, paragraph 2; Figure 1B
  quote: the attenuation was occluded when the A1R antagonist DPCPX (200 nM) was coapplied with
    adenosine (evoked GC EPSP restored to 116.3 ± 26.8% of control, N = 3
  expected:
    quantity: GC EPSP amplitude in adenosine + DPCPX, percent of control
    value: 116.3
    tolerance: 26.8
    unit: "%"
  criterion: Measure as in fig1b-adenosine-peak, in adenosine + DPCPX, as percent of the control
    before adenosine. The tolerance is the paper's SEM. Reproduced when the mean is within
    tolerance.
- id: fig1c-ccpa-peak
  statement: The selective A1R agonist CCPA (50 nM) reduces the peak amplitude of glomerular-evoked
    granule cell EPSPs to 46.9% of control.
  source: Results, Adenosine modulation of granule cell excitation, paragraph 2; Figure 1C
  quote: also reduced GC EPSP peak amplitude (to 46.9 ± 6.3% of control; N = 11; Fig. 1C)
  expected:
    quantity: GC EPSP peak amplitude in CCPA, percent of control
    value: 46.9
    tolerance: 6.3
    unit: "%"
  criterion: Peak amplitude from BASELINE of the average EPSP to glomerular stimuli per GC in
    control and CCPA, as percent of control, averaged over GCs. The tolerance is the paper's SEM.
    Reproduced when the mean is within tolerance under a SWEEPS and BASELINE reading; partially
    reproduced when the mean is below 100% and outside tolerance.
- id: fig1e-ccpa-initial-integral
  statement: CCPA reduces the initial integral (4 to 24 ms after the stimulus) of the
    glomerular-evoked granule cell EPSP by about half.
  source: Figure 1E; Results, Adenosine modulation of granule cell excitation, paragraph 3
  quote: computing both the initial EPSP integral from the response onset (4 ms) to the time of the
    maximal reduction by CCPA (24 ms; Fig. 1E) and the EPSP slope over the same time interval
    (Fig. 1F). In both tests, CCPA significantly reduced GC EPSP metrics by ∼50%
  statistics:
  - test: paired t test
    statistic: T = 4.62, df = 10
    p: 0.00095
    n: 11 GCs
  expected:
    quantity: reduction of the initial EPSP integral by CCPA
    value: 50
    tolerance: 10
    unit: "%"
  criterion: Integral from BASELINE of each GC's average EPSP from 4 to 24 ms after the stimulus,
    control against CCPA, 100 uA stimuli, with the t test under the TEST INPUT readings. The p-value is
    printed "p = 00095" in the text; T = 4.62 with df = 10 gives 0.00095. The tolerance is 10
    points because the paper gives one rounded figure for two measures and also writes "∼50%" for
    a fall to 43% of control (Figure 4D). Reproduced when p < 0.05 and the reduction (PERCENT
    readings) is within tolerance; partially reproduced when p < 0.05 with a reduction outside it.
- id: fig1f-ccpa-initial-slope
  statement: CCPA reduces the slope of the glomerular-evoked granule cell EPSP over 4 to 24 ms
    after the stimulus by about half.
  source: Figure 1F; Results, Adenosine modulation of granule cell excitation, paragraph 3
  quote: and the EPSP slope over the same time interval (Fig. 1F). In both tests, CCPA significantly
    reduced GC EPSP metrics by ∼50%
  statistics:
  - test: paired t test
    statistic: T = 4.05, df = 10
    p: 0.0023
    n: 11 GCs
  expected:
    quantity: reduction of the EPSP slope over 4 to 24 ms by CCPA
    value: 50
    tolerance: 10
    unit: "%"
  criterion: Slope of each GC's average EPSP over 4 to 24 ms (Figure 1F legend, "calculated over
    4–24 ms following the stimulus"). How the slope is computed is open; readings are (a) linear
    regression over the window, (b) the difference between its end points over 20 ms. Test,
    tolerance and outcomes as in fig1e-ccpa-initial-integral.
- id: fig1ef-apv-initial-unchanged
  statement: Blocking NMDARs with APV (25 uM) leaves the initial rising phase of the
    glomerular-evoked granule cell EPSP unaffected and reduces mainly its later phase.
  source: Figure 1D to 1F; Results, Adenosine modulation of granule cell excitation, paragraph 3
  quote: blockade of NMDARs with bath application of APV (25 µM) reduced primarily the later phase of
    GC EPSPs evoked by glomerular stimulation, leaving the initial rising phase of the EPSP
    unaffected
  criterion: A claim of absence. Initial integral and slope over 4 to 24 ms as in
    fig1e-ccpa-initial-integral and fig1f-ccpa-initial-slope, control against APV (9 GCs, Figure
    1D legend). No test or p-value is printed for APV; the paired t test the legend names for the
    same plots is used, at 0.05. Reproduced when neither measure differs; not reproduced when
    either does. The size of both changes is reported. The later phase is judged in
    fig1i-apv-attenuation-grows.
- id: fig1h-ccpa-attenuation-declines
  statement: The attenuation of the granule cell EPSP by CCPA is smaller 50 to 70 ms after the
    glomerular stimulus than at 4 to 24 ms.
  source: Figure 1H; Results, Adenosine modulation of granule cell excitation, paragraph 4
  quote: Activation of A1Rs with CCPA produced a time-varying attenuation of GC EPSPs with the degree
    of attenuation significantly less in the later time window than in the initial period
  statistics:
  - test: paired t test
    statistic: T = 2.973, df = 10
    p: 0.014
    n: 11 GCs
  criterion: Per GC, the mean amplitude from BASELINE of the average EPSP in each window (Results,
    paragraph 4, "comparing the mean amplitude of the EPSP response in two time windows"), and the
    attenuation by CCPA as percent of control in each window; paired t test of early against late
    attenuation. Reproduced when the late attenuation is smaller with p < 0.05.
- id: fig1i-apv-attenuation-grows
  statement: The attenuation of the granule cell EPSP by APV is larger 50 to 70 ms after the
    glomerular stimulus than at 4 to 24 ms, the opposite of CCPA.
  source: Figure 1I; Results, Adenosine modulation of granule cell excitation, paragraph 4
  quote: Blockade of NMDARs with APV also produced a time-varying attenuation of GC EPSPs but in the
    opposition direction with the degree of EPSP block increasing with time
  statistics:
  - test: paired t test
    statistic: T = 3.144, df = 8
    p: 0.014
    n: 9 GCs
  criterion: As fig1h-ccpa-attenuation-declines, for APV. Reproduced when the late attenuation is
    larger with p < 0.05.
- id: fig2c-ccpa-mc-no-change
  statement: CCPA does not change the integral of dendrodendritic self-inhibition evoked in mitral
    cells by a brief depolarizing step.
  source: Figure 2A and 2C; Results, Adenosine modulation of granule cell excitation, paragraph 5
  quote: measuring the response integral (Fig. 2C) which showed no significant change in IPSC
    integral following A1R activation with CCPA (p > 0.05, N = 6)
  statistics:
  - test: not named for this comparison
    p: 0.05
    p_relation: ">"
    n: 6 MCs
  criterion: A claim of absence. IPSC integral after a 10 ms depolarizing step in MCs (CsCl
    internal), control against CCPA. The test of CCPA against control is not named; the paper's
    test for the same cells before and after a drug is the paired t test (TEST INPUT readings).
    The integration window is not given; readings are (a) from the end of the step to the return
    to baseline, (b) from the end of the step to the end of the sweep. Reproduced when p >= 0.05;
    not reproduced otherwise. The percent change is reported.
- id: fig2c-apv-mc-reduces
  statement: Adding APV to CCPA strongly reduces dendrodendritic self-inhibition in mitral cells.
  source: Figure 2A and 2C; Results, Adenosine modulation of granule cell excitation, paragraph 5
  quote: while blockade of NMDARs with APV strongly reduced the self-inhibition recorded in the MC
  statistics:
  - about: CCPA against CCPA + APV
    test: unpaired t test
    statistic: T = 3.53, df = 9
    p: 0.0064
    n: six MCs in the legend; df = 9 implies 11 values in the two groups
  criterion: IPSC integral as in fig2c-ccpa-mc-no-change. The legend does not say which groups the
    test compares; the reading is percent of control in CCPA against percent of control in CCPA +
    APV, the two groups plotted. Unpaired t test. Reproduced when CCPA + APV is lower with
    p < 0.05.
- id: fig2-short-step-no-change
  statement: CCPA also does not reduce mitral cell dendrodendritic inhibition evoked by a shorter,
    5 ms step.
  source: Results, Adenosine modulation of granule cell excitation, paragraph 5 (data not shown)
  quote: We also verified that CCPA did not reduce MC dendrodendritic inhibition when a shorter
    depolarizing step was employed (5 ms duration; p > 0.05, N = 6; data not shown)
  statistics:
  - test: not named
    p: 0.05
    p_relation: ">"
    n: 6 MCs
  criterion: A claim of absence, judged as fig2c-ccpa-mc-no-change with the 5 ms step.
- id: fig2d-calcium-current-unchanged
  statement: Neither CCPA nor APV affects the calcium current triggered by the depolarizing step in
    mitral cells.
  source: Figure 2D; Results, Adenosine modulation of granule cell excitation, paragraph 5
  quote: Neither CCPA nor APV reduced the Ca 2+ response recorded during the voltage-clamp step
    (Fig. 2D), suggesting the depolarizing stimulus for MC glutamate release was not affected by
    either treatment
  criterion: A claim of absence for which the paper names no test, number or measure. Readings of
    the measure are (a) the peak and (b) the mean of the inward current during the step, after the
    capacitive transient. The paired t test the paper uses for drug effects within cells is
    applied to control against CCPA and control against CCPA + APV. Reproduced when no comparison
    has p < 0.05. Leak subtraction is not described; the result is shown with and without it.
- id: fig2e-ccpa-mtc-no-change
  statement: CCPA does not reduce dendrodendritic inhibition in middle tufted cells.
  source: Figure 2B and 2E; Results, Adenosine modulation of granule cell excitation, paragraph 5
  quote: The summary plot in Figure 2E shows that dendrodendritic inhibition was not reduced by CCPA
    in five middle tufted cells tested
  criterion: A claim of absence. IPSC integral as in fig2c-ccpa-mc-no-change, in mTCs. No p-value
    or test is printed for CCPA against control; the reading is the paired t test, as for
    MCs. Reproduced when CCPA does not lower the integral at p < 0.05. The percent change is
    reported.
- id: fig2e-apv-mtc-reduces
  statement: Adding APV to CCPA strongly reduces dendrodendritic inhibition in middle tufted cells.
  source: Figure 2B and 2E; Results, Adenosine modulation of granule cell excitation, paragraph 5
  quote: dendrodendritic inhibition was not reduced by CCPA in five middle tufted cells tested but
    was dramatically reduced by APV
  statistics:
  - about: CCPA against CCPA + APV
    test: Mann–Whitney U test
    p: 0.016
    n: 5 mTCs
  criterion: As fig2c-apv-mc-reduces, in mTCs, with the Mann-Whitney U test the legend names.
    Reproduced when CCPA + APV is lower with p < 0.05.
- id: fig3a-dendrodendritic-slopes
  statement: Dendrodendritic EPSPs evoked in granule cells by single mitral cell spikes have small
    initial slopes (mean 317 mV/s), 98.8% of them below 750 mV/s.
  source: Figure 3A; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 2
  quote: we found the initial 5–50% rising phase slopes were consistently small in dendrodendritic
    EPSPs (mean 317 ± 16 mV/s; N = 85; Fig. 3A) with 98.8% of these EPSPs having initial slopes
    <750 mV/s
  expected:
  - quantity: mean initial slope of dendrodendritic EPSPs
    value: 317
    tolerance: 31.7
    unit: mV/s
  - quantity: dendrodendritic EPSPs with initial slope below 750 mV/s
    value: 98.8
    tolerance: 1.2
    unit: "%"
  criterion: Initial slope of each of the 85 EPSPs from 6 monosynaptic MC/GC pairs. Tolerances are
    10% of the mean (wider than the SEM of 16, which is over EPSPs) and, for the percent, the
    distance to 100, one EPSP of 85. Reproduced when both are within tolerance. The recordings are
    from "the dataset published in Pressler and Strowbridge, 2017"; the paper gives no archive for
    them, so the claim can be tested only if the dandiset includes them. The legend says "> 99%"
    where the Results say 98.8%.
- id: fig3b-spontaneous-slopes
  statement: Most spontaneous EPSPs in granule cells have small initial slopes like dendrodendritic
    EPSPs, but most recordings also include some with slopes of 750 mV/s or more.
  source: Figure 3B; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 2
  quote: The majority of spontaneous EPSPs recorded in GCs also had small initial slopes ...
    However, most GC recordings included some spontaneous EPSPs with initial slopes larger than the
    population of dendrodendritic EPSPs
  criterion: Initial slopes of spontaneous EPSPs (DETECTION) in intact GCs in control solution.
    Reproduced when more than half of all EPSPs have slopes < 750 mV/s and more than half of the
    GCs have at least one EPSP >= 750 mV/s; partially reproduced when one of the two holds. "Most"
    is read as more than half.
- id: fig3b-slope-amplitude
  statement: Spontaneous EPSPs with large initial slopes also tend to have large peak amplitudes.
  source: Figure 3B; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 2
  quote: indicated that spontaneous EPSPs with large initial slopes also tended to have large peak
    amplitudes
  criterion: Events as in fig3b-spontaneous-slopes. The paper gives no measure or test. The reading
    is a comparison of the paper's two classes, the mean peak amplitude of EPSPs with slope
    >= 750 mV/s against those < 750 mV/s. Reproduced when the mean is higher for the large-slope
    class, both over all events pooled and in more than half of the GCs that have both classes;
    partially reproduced when only one of these holds.
- id: fig3c-truncated-gc-slopes
  statement: EPSPs evoked by glomerular stimulation in truncated granule cells, which lack
    dendrites in the external plexiform layer, have large initial slopes (mean 1015 mV/s), 90.3%
    of them above 750 mV/s.
  source: Figure 3C; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 3
  quote: (mean initial slope 1015 ± 65 mV/s; Fig. 3C; and see Pressler and Strowbridge, 2020). The
    majority of evoked EPSPs recorded under these conditions (90.3%) had initial slopes >750 mV/s
  expected:
  - quantity: mean initial slope of glomerular-evoked EPSPs in truncated GCs
    value: 1015
    tolerance: 101.5
    unit: mV/s
  - quantity: evoked EPSPs with initial slope above 750 mV/s
    value: 90.3
    tolerance: 9.03
    unit: "%"
  criterion: Initial slope of each evoked EPSP, failures left out. Tolerances are 10% (the SEM of
    65 is over an unstated number of EPSPs). The set of EPSPs is open; readings are (a) the EPSPs
    of one truncated GC (Figure 3C legend, "in a truncated GC"), each truncated GC being shown,
    (b) all EPSPs pooled over truncated GCs (Results, "very few of our glomerular stimulation
    experiments"), (c) one mean slope per GC. Reproduced when both values are within tolerance
    under one reading; partially reproduced when more than half of the EPSPs exceed 750 mV/s but
    a value is outside tolerance.
- id: fig3d-focal-example
  statement: In the example granule cell, two-photon guided stimulation near a basal dendrite
    evokes LANDD EPSPs of large amplitude (3.8 mV) and high initial slope (2,791 mV/s), with
    occasional failures and a paired-pulse ratio of 1.3.
  source: Figure 3D; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 4
  quote: evoked LANDD EPSPs had large amplitudes (mean 3.8 mV) and high initial slopes (2,791
    mV/s) ... showed a near neutral paired-pulse ratio (1.3)
  expected:
  - quantity: mean EPSP amplitude, example GC
    value: 3.8
    tolerance: 0.38
    unit: mV
  - quantity: initial slope, example GC
    value: 2791
    tolerance: 279
    unit: mV/s
  - quantity: paired-pulse ratio, example GC
    value: 1.3
    tolerance: 0.13
  criterion: The example cell is not identified in the text; every GC with two-photon guided
    stimulation is measured, and the claim is reproduced when one of them has all three values
    within tolerance and at least one failure. Amplitude and slope over successes; the
    paired-pulse ratio from the average trace (Figure 3D legend, "calculated from average
    traces"), second over first amplitude, with the second measured either (a) from the
    pre-stimulus baseline or (b) from the level just before the second pulse.
- id: fig3e-landd-slope-larger
  statement: LANDD EPSPs evoked by focal stimulation near granule cell proximal dendrites have much
    larger initial slopes (2,236 mV/s) than known dendrodendritic EPSPs.
  source: Figure 3E; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 4
  quote: had near neutral paired-pulse ratios (1.23 ± 0.065) and larger initial slopes (2,236 ± 417
    mV/s) than known dendrodendritic EPSPs
  statistics:
  - test: Mann–Whitney U test with independent samples
    statistic: U = 78.0
    p: 7.37e-05
    n: 13 LANDD EPSPs and 6 dendrodendritic EPSPs (MC/GC pairs)
  expected:
    quantity: mean initial slope of LANDD EPSPs, focal proximal stimulation
    value: 2236
    tolerance: 417
    unit: mV/s
  criterion: One initial slope per stimulation experiment and per MC/GC pair (Figure 3E, 13 and 6
    points); two-sided Mann-Whitney U test. The tolerance is the paper's SEM. U = 78 is 13 x 6,
    complete separation of the groups. Reproduced when the LANDD mean is within tolerance and it
    is higher with p < 0.05; partially reproduced when only the test holds. The pairs are from the
    2017 paper (see fig3a-dendrodendritic-slopes); without them only the LANDD mean can be tested.
- id: fig3e-landd-ppr
  statement: LANDD EPSPs evoked by focal stimulation near granule cell proximal dendrites have
    near-neutral paired-pulse ratios, 1.23 on average.
  source: Figure 3E; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 4
  quote: LANDD EPSPs evoked by two-photon guided minimal stimulation near proximal GC dendrites had
    near neutral paired-pulse ratios (1.23 ± 0.065)
  expected:
    quantity: mean paired-pulse ratio of LANDD EPSPs
    value: 1.23
    tolerance: 0.123
  criterion: Paired-pulse ratio as in fig3d-focal-example, averaged over the 13 experiments. The
    tolerance is 10%, wider than the SEM of 0.065, since the way the second response is measured is
    open. Reproduced when the mean is within tolerance under one reading.
- id: fig4b-adenosine-spontaneous-rate
  statement: Adenosine (100 uM) reversibly reduces the frequency of spontaneous EPSPs in granule
    cells.
  source: Figure 4B; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 6
  quote: Bath application of adenosine reduced the overall frequency of spontaneous GC EPSPs, an
    effect that reversed upon washout
  statistics:
  - test: paired t test
    statistic: T = 4.856, df = 9
    p: 0.0009
    n: 10 GCs
  criterion: Spontaneous EPSP rate per GC (DETECTION, SWEEPS) in control and adenosine; paired t
    test. Reproduced when the rate falls with p < 0.05 and the mean rate in washout is higher than
    in adenosine; partially reproduced when only the fall holds. No test of the washout is
    printed.
- id: fig4-adenosine-amplitude-ns
  statement: Adenosine does not significantly change the average amplitude of spontaneous granule
    cell EPSPs (1.2 to 1.0 mV).
  source: Results, Mechanism of A1R modulation of granule cell excitation, paragraph 6
  quote: adenosine slightly reduced the average EPSP amplitude (from 1.2 ± 0.09 to 1.0 ± 0.1 mV) but
    this change was not statistically significant
  statistics:
  - test: paired t test
    p: 0.05
    p_relation: ">"
    n: the same experiments as Figure 4B (10 GCs)
  expected:
  - quantity: mean spontaneous EPSP amplitude, control
    value: 1.2
    tolerance: 0.12
    unit: mV
  - quantity: mean spontaneous EPSP amplitude, adenosine
    value: 1.0
    tolerance: 0.1
    unit: mV
  criterion: A claim of absence. Mean peak amplitude of the EPSPs of fig4b-adenosine-spontaneous-rate
    per GC and condition, paired t test. Reproduced when p >= 0.05; not reproduced when p < 0.05.
    The two means are compared with the expected values and reported either way.
  depends_on:
  - fig4b-adenosine-spontaneous-rate
- id: fig4c-dpcpx-occludes
  statement: With the A1R antagonist DPCPX in the bath, adenosine no longer reduces the frequency of
    spontaneous granule cell EPSPs.
  source: Figure 4C; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 6
  quote: This large effect of adenosine on spontaneous EPSP frequency was occluded when the A1R
    antagonist DPCPX was included in the bathing solution
  statistics:
  - test: not named
    p: 0.5
    p_relation: ">"
  criterion: A claim of absence. Rate per GC as in fig4b-adenosine-spontaneous-rate, DPCPX against
    DPCPX + adenosine. The legend gives p > 0.5 without the test or n; the reading is the paired t
    test of the other panels of Figure 4. Reproduced when p >= 0.05; not reproduced otherwise.
- id: fig4-preladenant-no-occlusion
  statement: The A2a receptor antagonist preladenant does not prevent adenosine from reducing the
    frequency of spontaneous granule cell EPSPs (17.5 to 8.4 Hz).
  source: Results, Mechanism of A1R modulation of granule cell excitation, paragraph 6
  quote: the specific A2aR antagonist preladenant (200 nM) did not occlude the ability of adenosine to
    reduce spontaneous EPSP frequency (from 17.5 ± 3.1 Hz in preladenant to 8.4 ± 2.2 Hz in
    preladenant + ADO
  statistics:
  - test: paired t test
    statistic: T = 4.671, df = 8
    p: 0.0016
    n: 9 GCs (from df)
  expected:
  - quantity: spontaneous EPSP frequency, preladenant
    value: 17.5
    tolerance: 3.1
    unit: Hz
  - quantity: spontaneous EPSP frequency, preladenant + adenosine
    value: 8.4
    tolerance: 2.2
    unit: Hz
  criterion: Rate per GC as in fig4b-adenosine-spontaneous-rate, paired t test. Tolerances are the
    paper's SEMs. Reproduced when the rate falls with p < 0.05 and both means are within
    tolerance; partially reproduced when only the fall holds.
- id: fig4-psb603-no-occlusion
  statement: Adenosine still reduces the frequency of spontaneous granule cell EPSPs in the presence
    of the A2b receptor antagonist PSB-603 (21.4 to 10.5 Hz).
  source: Results, Mechanism of A1R modulation of granule cell excitation, paragraph 6
  quote: Adenosine also reduced spontaneous EPSP frequency in the presence of a specific A2bR
    antagonist, PSB-603 (from 21.4 ± 5.9 Hz in PSB-603 to 10.5 ± 4.6 Hz in PSB-603 + ADO
  statistics:
  - test: paired t test
    statistic: T = 3.360, df = 6
    p: 0.015
    n: 7 GCs (from df)
  expected:
  - quantity: spontaneous EPSP frequency, PSB-603
    value: 21.4
    tolerance: 5.9
    unit: Hz
  - quantity: spontaneous EPSP frequency, PSB-603 + adenosine
    value: 10.5
    tolerance: 4.6
    unit: Hz
  criterion: As fig4-preladenant-no-occlusion, for PSB-603.
- id: fig4d-ccpa-spontaneous-rate
  statement: CCPA (50 nM) reduces the frequency of spontaneous granule cell EPSPs to 43% of
    control.
  source: Figure 4D; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 6
  quote: The A1R agonist CCPA (50 nM) reduces spontaneous GC EPSP frequency to 43% of control levels
  statistics:
  - test: paired t test
    statistic: T = 4.426, df = 7
    p: 0.0031
    n: 8 GCs (from df)
  expected:
    quantity: spontaneous EPSP frequency in CCPA, percent of control
    value: 43
    tolerance: 4.3
    unit: "%"
  criterion: Rate per GC as in fig4b-adenosine-spontaneous-rate, control against CCPA, paired t
    test (TEST INPUT readings); percent under the PERCENT readings. Reproduced when the rate falls
    with p < 0.05 and the percent is within tolerance under one reading; partially reproduced when
    only the fall holds.
- id: fig4e-adenosine-prefers-landd
  statement: Adenosine reduces the frequency of spontaneous LANDD EPSPs more than that of
    spontaneous dendrodendritic EPSPs.
  source: Figure 4E; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 7
  quote: Adenosine preferentially reduces the frequency of spontaneous LANDD GC EPSPs (orange) more
    than dendrodendritic EPSPs (blue)
  statistics:
  - test: paired t test
    statistic: T = 2.929, df = 9
    p: 0.017
    n: 10 GCs (from df)
  criterion: Spontaneous EPSPs (DETECTION) split at an initial slope of 750 mV/s, in GCs with a
    basal LANDD frequency > 0.25 Hz (Data analysis and statistics, "Only GCs with detectable
    spontaneous LANDD EPSPs"). Per GC, the frequency of each class in adenosine as percent of
    control, and a paired t test between classes. The legend does not state what is compared;
    percent of control is the reading, because "more than" compares two reductions in classes of
    different basal rate. Reproduced when the LANDD percent is lower with p < 0.05. The legend
    marks this p = 0.017 with three asterisks; T and df agree with 0.017.
- id: fig4f-ccpa-prefers-landd
  statement: CCPA reduces the frequency of spontaneous LANDD EPSPs more than that of spontaneous
    dendrodendritic EPSPs.
  source: Figure 4F; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 7
  quote: CCPA also preferentially reduces the frequency of spontaneous LANDD GC EPSPs over
    dendrodendritic EPSPs
  statistics:
  - test: paired t test
    statistic: T = 3.092, df = 4
    p: 0.036
    n: 5 GCs (from df)
  criterion: As fig4e-adenosine-prefers-landd, for CCPA.
- id: fig5a-example-probability
  statement: In the example granule cell, CCPA lowers the probability of evoking a LANDD EPSP by
    focal stimulation near a basal dendrite from 88 to 29% without abolishing the response.
  source: Figure 5A; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 8
  quote: CCPA reduced LANDD EPSP probability from 88 to 29% without abolishing the response
  expected:
  - quantity: EPSP probability, control, example GC
    value: 88
    tolerance: 8.8
    unit: "%"
  - quantity: EPSP probability, CCPA, example GC
    value: 29
    tolerance: 2.9
    unit: "%"
  criterion: The example cell is not identified in the text. Probability is the percent of trials
    with an EPSP (SUCCESS, SWEEPS), for each GC with two-photon guided stimulation and CCPA.
    Reproduced when one GC has both values within tolerance.
- id: fig5b-ccpa-amplitude
  statement: CCPA reduces the average amplitude of LANDD EPSPs evoked by focal stimulation near
    granule cell dendrites.
  source: Figure 5B; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 8
  quote: Across all six experiments, activation of A1Rs reduced both mean EPSP amplitude (Fig. 5B)
    and EPSP probability (Fig. 5C)
  statistics:
  - test: paired t test
    statistic: T = 3.42, df = 5
    p: 0.019
    n: 6 GCs
  criterion: Per experiment, mean EPSP amplitude in control and CCPA, paired t test (TEST INPUT
    readings). Whether failures enter the mean is open; readings are (a) all trials, the amplitude
    of the average response, (b) successes only (SUCCESS). Reproduced when the amplitude falls
    with p < 0.05.
- id: fig5c-ccpa-probability
  statement: CCPA reduces the probability of LANDD EPSPs evoked by focal stimulation near granule
    cell dendrites, which the paper takes as a presynaptic action.
  source: Figure 5C; Results, Mechanism of A1R modulation of granule cell excitation, paragraph 8
  quote: Across all six experiments, activation of A1Rs reduced both mean EPSP amplitude (Fig. 5B)
    and EPSP probability (Fig. 5C), suggesting that adenosine modulates excitatory drive to GCs by
    presynaptically by reducing LANDD EPSP probability
  statistics:
  - test: paired t test
    statistic: T = 4.10, df = 5
    p: 0.0094
    n: 6 GCs
  criterion: Probability per experiment as in fig5a-example-probability, control against CCPA,
    paired t test. Reproduced when it falls with p < 0.05.
- id: fig5e-glomerular-probability
  statement: CCPA reduces the probability of unitary LANDD EPSPs evoked by weak glomerular
    stimulation in intact granule cells, from 73 to 25% on average.
  source: Figure 5D and 5E; Results, Mechanism of A1R modulation of granule cell excitation,
    paragraph 8
  quote: In all five of these experiments, CCPA reduced EPSP probability including the example shown
    in Figure 5D. Activation of A1Rs reduced the mean LANDD EPSP probability from 73 to 25%
  statistics:
  - test: paired t test
    statistic: T = 7.89, df = 4
    p: 0.0014
    n: 5 GCs
  expected:
  - quantity: mean LANDD EPSP probability, control
    value: 73
    tolerance: 7.3
    unit: "%"
  - quantity: mean LANDD EPSP probability, CCPA
    value: 25
    tolerance: 2.5
    unit: "%"
  criterion: Intact GCs in which weak glomerular stimuli evoked both failures and EPSPs with initial
    slopes > 750 mV/s and no dendrodendritic EPSPs (Results, paragraph 8). Probability as in
    fig5a-example-probability; paired t test. Reproduced when it falls in every GC, p < 0.05 and
    both means are within tolerance; partially reproduced when it falls with p < 0.05 and a mean is
    outside tolerance.
- id: fig5f-gcl-latency
  statement: LANDD EPSPs evoked by stimulation in the granule cell layer in truncated granule cells
    have a short latency (1.8 ms), which suggests they are monosynaptic.
  source: Results, Mechanism of A1R modulation of granule cell excitation, paragraph 9; Figure 5F
  quote: LANDD EPSPs evoked by GCL stim appeared to be monosynaptic based on their short latency
    (mean 1.8 ± 0.4 ms; N = 3)
  expected:
    quantity: mean latency of GCL-evoked LANDD EPSPs
    value: 1.8
    tolerance: 0.4
    unit: ms
  criterion: Mean over GCs of the latency of EPSP successes, onset under the readings of
    fig1a-gc-epsp-latency. The tolerance is the paper's SEM. Reproduced when within tolerance under
    one reading.
- id: fig5g-gcl-example-probability
  statement: In the example truncated granule cell, CCPA lowers the probability of LANDD EPSPs
    evoked by granule cell layer stimulation from 90 to 50%.
  source: Figure 5F and 5G; Results, Mechanism of A1R modulation of granule cell excitation,
    paragraph 9
  quote: activation of A1Rs with CCPA reduced LANDD EPSP probability, from 90 to 50% in the example
    shown in Figure 5G
  expected:
  - quantity: EPSP probability, control, example GC
    value: 90
    tolerance: 9
    unit: "%"
  - quantity: EPSP probability, CCPA, example GC
    value: 50
    tolerance: 5
    unit: "%"
  criterion: As fig5a-example-probability, for truncated GCs with GCL stimulation. Reproduced when
    one GC has both values within tolerance.
- id: fig6b-step-firing-patterns
  statement: Mitral and middle tufted cells answer a depolarizing step with intermittent clusters of
    spikes, while external tufted cells typically give only a short-latency burst.
  source: Figure 6B; Results, Which olfactory bulb principal cell axons contact proximal dendrites
    of local GCs?, paragraph 1
  quote: with both MCs and mTCs displaying intermittent clusters of APs ... while eTCs typically
    generate only a short-latency burst of spikes
  criterion: The paper shows one example per cell type and gives no measure, step size or
    definition of a cluster, so the claim is judged on the spike rasters of suprathreshold steps.
    Reproduced when most eTCs fire only near the start of the step and most MCs and mTCs also fire
    after pauses later in the step. "Near the start" is open; readings are the first quarter and
    the first half of the step.
- id: fig6c-collaterals
  statement: Tufted cells but not mitral cells form local axon collaterals in the granule cell
    layer; 13 of 14 mitral cells had none, while more than 80% of middle and external tufted cells
    had them.
  source: Figure 6A and 6C; Results, Which olfactory bulb principal cell axons contact proximal
    dendrites of local GCs?, paragraph 2
  quote: nearly all MC axons (13 of 14 MCs reconstructed) traversed through the GCL without forming
    any collateral branches ... >80% of tufted cell (mTC and eTC) reconstructions formed axon
    collaterals within the GCL
  expected:
    quantity: reconstructed MCs without axon collaterals, of 14
    value: 13
    tolerance: 1.3
  criterion: From two-photon reconstructions of dye-filled cells, the fraction of each type with at
    least one branch off the primary axon in the GCL (which here includes the inner plexiform
    layer, Results, paragraph 4). ">80%" can be read (a) for mTCs and eTCs each, (b) for both
    pooled. Reproduced when the MC count is within tolerance and the tufted fraction is above 80%
    under one reading.
- id: fig6d-axon-length
  statement: Middle tufted cells have about twice the total axon length in the granule cell layer of
    mitral or external tufted cells, whose lengths are similar.
  source: Figure 6D; Results, Which olfactory bulb principal cell axons contact proximal dendrites
    of local GCs?, paragraph 3
  quote: showed similar axon lengths for MCs and eTCs ... Middle tufted cells formed the largest
    axonal network within the GCL with approximately twice the total axon length of either MCs or
    eTCs
  statistics:
  - about: one of mTC against MC or mTC against eTC; the text does not say which
    test: Mann–Whitney U test
    statistic: U = 52.0
    p: 0.00094
  - about: the other of the two comparisons
    test: Mann–Whitney U test
    statistic: U = 21.0
    p: 0.041
  expected:
  - quantity: ratio of total axon length, mTC over MC
    value: 2
    tolerance: 0.5
  - quantity: ratio of total axon length, mTC over eTC
    value: 2
    tolerance: 0.5
  criterion: Total length of primary axon and collaterals per cell. Mann-Whitney U tests of mTC
    against MC and mTC against eTC. The tolerance is 0.5 because "approximately twice" is rounded
    to a whole number; ratios of means. Reproduced when mTCs are longer with p < 0.05 in both and
    both ratios are within tolerance; partially reproduced when only the tests hold. MC against
    eTC is reported with the same test; the paper prints none for it.
- id: fig6e-long-mc-axons
  statement: Even mitral cells whose axons run more than 250 um through the granule cell layer
    rarely form collaterals, so short axons do not explain the lack of collaterals.
  source: Figure 6E; Results, Which olfactory bulb principal cell axons contact proximal dendrites
    of local GCs?, paragraph 3
  quote: This analysis indicates that even MCs whose axons span >250 µm through the GCL rarely form
    any axon collaterals
  depends_on:
  - fig6c-collaterals
  criterion: Among reconstructed MCs with a primary axon longer than 250 um, the number with a total
    collateral length (secondary, tertiary and further branches summed) above zero. Reproduced
    when at least one MC qualifies and at most one has collaterals, as only one of all 14 MCs did.
- id: fig7c-etc-hyperpolarized
  statement: CCPA hyperpolarizes external tufted cells by 5.0 mV on average, a significant change
    from the resting potential.
  source: Figure 7B and 7C; Results, Functional effects of adenosine modulation, paragraph 1
  quote: External tufted cells, however, hyperpolarized by 5.0 mV on average (Fig. 7B, red trace;
    Fig. 7C, red bar), a change that was statistically significant from control RMP
  expected:
    quantity: change in resting membrane potential of eTCs in CCPA
    value: -5.0
    tolerance: 0.5
    unit: mV
  criterion: Current clamp with DNQX, APV and gabazine. Per cell, membrane potential in CCPA minus
    control, paired t test (the test the Results name for the other two types; no p is printed for eTCs
    against control). When in CCPA the potential is read is open; readings are (a) the mean over
    the CCPA period after the change has settled, its last half, (b) the most negative
    1 s average in CCPA, a duration chosen here. Reproduced when the mean is within tolerance and
    p < 0.05; partially reproduced when only p < 0.05 with hyperpolarization holds.
- id: fig7c-etc-larger-than-mc-mtc
  statement: The hyperpolarization by CCPA is larger in external tufted cells than in mitral cells or
    middle tufted cells.
  source: Figure 7C; Results, Functional effects of adenosine modulation, paragraph 1
  quote: CCPA produced a larger hyperpolarization in eTCs than either MCs ... or mTCs
  depends_on:
  - fig7c-etc-hyperpolarized
  statistics:
  - about: eTC against MC
    test: paired t test as printed
    statistic: T = 2.466, df = 16
    p: 0.025
    n: 18 cells if unpaired (from df)
  - about: eTC against mTC
    test: paired t test as printed
    statistic: T = 2.544, df = 18
    p: 0.02
    n: 20 cells if unpaired (from df)
  criterion: Change per cell as in fig7c-etc-hyperpolarized. The legend says "both paired t tests",
    which cannot be run between different cells; the unpaired t test with pooled variance has the
    printed form of df (n1 + n2 - 2) and is used. Reproduced when eTCs hyperpolarize more with
    p < 0.05 in both comparisons; partially reproduced when in one.
- id: fig7c-mc-mtc-no-change
  statement: CCPA does not significantly change the resting potential of mitral cells (-1.1 mV) or
    middle tufted cells (-1.2 mV).
  source: Figure 7C; Results, Functional effects of adenosine modulation, paragraph 1
  quote: we found a slight hyperpolarization in MCs (−1.1 mV) and mTCs (−1.2 mV), though neither mean
    response was statistically significant
  statistics:
  - about: MCs and mTCs, each against control RMP
    test: paired t test
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence. Change per cell as in fig7c-etc-hyperpolarized, paired t test
    against control for each type. Reproduced when both have p >= 0.05; not reproduced when either
    is significant. The mean changes are compared with -1.1 and -1.2 mV and reported.
- id: fig7-gc-rmp-no-change
  statement: CCPA does not significantly change the resting potential of granule cells.
  source: Results, Functional effects of adenosine modulation, paragraph 1 (no figure)
  quote: We also tested CCPA on GCs and found no significant change in RMP (p > 0.05, N = 4
  statistics:
  - test: not named
    p: 0.05
    p_relation: ">"
    n: 4 GCs
  criterion: A claim of absence. As fig7c-mc-mtc-no-change for GCs, with fast synaptic transmission
    blocked. The test is not named here; the reading is the paired t test named for MCs and mTCs in
    the same paragraph.
- id: fig7d-step-firing-unchanged
  statement: CCPA does not alter the response of mitral cells to long suprathreshold current steps,
    nor diminish the burst responses of external tufted cells.
  source: Figure 7D; Results, Functional effects of adenosine modulation, paragraph 2
  quote: Activation of A1Rs did not alter the firing response to long depolarizing current steps in
    MCs (Fig. 7D, left panel; typical of seven experiments) ... The ∼5 mV somatic hyperpolarization
    produced by CCPA did not diminish these responses
  criterion: A claim of absence with no test, measure or number. The measure is open; the reading is
    the number of spikes per step at the same current, control against CCPA, per cell, with the
    paper's paired t test for drug effects within cells. Reproduced when neither MCs nor eTCs
    differ at p < 0.05. The size of the change is reported, and for eTCs the peak of the burst
    depolarization too.
- id: fig7f-osn-latency
  statement: After olfactory sensory neuron stimulation external tufted cells spike first (about 3
    ms), then middle tufted cells (6 ms), and mitral cells much later (40 ms).
  source: Figure 7E and 7F; Results, Functional effects of adenosine modulation, paragraph 2
  quote: OSN stimulation triggered spikes within ∼3 ms on average in eTCs, versus 6 ms in mTCs and 40
    ms in MCs
  expected:
  - quantity: mean first spike latency, eTC
    value: 3
    tolerance: 0.5
    unit: ms
  - quantity: mean first spike latency, mTC
    value: 6
    tolerance: 0.6
    unit: ms
  - quantity: mean first spike latency, MC
    value: 40
    tolerance: 4
    unit: ms
  criterion: Cell-attached recordings in control solution. Per cell, the mean over trials of the
    latency from the OSN stimulus to the first spike, then the mean over cells of each type. Trials
    without a spike are left out, as they have no latency. How long after the stimulus a spike may
    fall is open; the reading is the recorded sweep. The eTC tolerance is half the last digit
    printed. Reproduced when all three means are within tolerance; partially reproduced when the
    order eTC < mTC < MC holds and a mean is outside tolerance.
- id: fig7g-osn-spike-count
  statement: The number of spikes within 30 ms of the olfactory sensory neuron stimulus differs
    between principal cell types in one tested comparison.
  source: Figure 7G legend
  quote: Plot of number of APs within 30 ms of the OSN stimulus in each of the olfactory bulb
    principal cell types
  statistics:
  - test: paired t test as printed
    statistic: T = 2.289, df = 12
    p: 0.041
    n: 14 cells if unpaired (from df)
  criterion: Spikes in the 30 ms after the stimulus, mean over trials per cell, cell-attached control
    recordings as in fig7f-osn-latency. The text does not say which two types the test compares.
    Readings are (a) MC against eTC, (b) MC against mTC, (c) mTC against eTC. The test is between
    different cells, so the unpaired t test with pooled variance is used, as in
    fig7c-etc-larger-than-mc-mtc. Reproduced when a comparison with 14 cells has p < 0.05;
    partially reproduced when a comparison with another number of cells has. All three are shown.
- id: fig7f-tufted-share-of-spikes
  statement: In the first 24 ms after sensory stimulation, 86.5% of the spikes recorded in principal
    cells came from tufted cells and 13.5% from mitral cells.
  source: Results, Functional effects of adenosine modulation, paragraph 2
  quote: came from tufted cells (86.5% of recorded spikes) versus only 13.5% from MCs
  expected:
    quantity: share of principal cell spikes in the first 24 ms from tufted cells
    value: 86.5
    tolerance: 8.65
    unit: "%"
  criterion: Cell-attached recordings of fig7f-osn-latency, control solution, spikes from 0 to 24 ms
    after the stimulus. How cells and trials are weighted is not said; readings are (a) all
    recorded spikes pooled, (b) the mean count per trial summed over cells, (c) the mean count per
    trial averaged within MC, mTC and eTC, then the tufted share of the three. Reproduced when the
    share is within tolerance under one reading; partially reproduced when it is above 50% only.
- id: fig7ij-ccpa-osn-spiking-unchanged
  statement: CCPA does not change the latency or the number of spikes evoked in external tufted cells
    by olfactory sensory neuron stimulation.
  source: Figure 7H to 7J; Results, Functional effects of adenosine modulation, paragraph 2
  quote: the membrane hyperpolarization elicited by CCPA in eTCs did not affect the latency to
    sensory-driven spike discharges (Fig. 7H–I) or the number of APs evoked in the first 30 ms
  statistics:
  - about: OSN discharge latency, control against CCPA
    test: paired t test
    p: 0.05
    p_relation: ">"
    n: 6 eTCs
  - about: number of APs within 30 ms, control against CCPA
    test: paired t test
    p: 0.05
    p_relation: ">"
    n: 6 eTCs
  criterion: A claim of absence. Latency as in fig7f-osn-latency and count as in
    fig7g-osn-spike-count, per eTC in control and CCPA, paired t tests. Reproduced when both have
    p >= 0.05; not reproduced when either is significant.
- id: fig8b-gabazine-block
  statement: The barrage of IPSCs evoked in mitral cells by glomerular stimulation is abolished by
    the GABA-A receptor blocker gabazine.
  source: Figure 8B; Results, Functional effects of adenosine modulation, paragraph 4
  quote: Blockade of GABA-A receptors with gabazine (10 µM) abolishes all inhibitory responses
    recorded at +10 mV in a MC
  criterion: The paper shows one example MC with no number or test. IPSCs (DETECTION) from 4 to 200
    ms after the stimulus, the span of the paper's early and late windows, in control and
    gabazine. "Abolishes" is given no threshold; the reading used here is that no IPSC is detected
    in gabazine in more than 5% of the control number. Reproduced when this holds in every MC with
    gabazine.
- id: fig8c-glutamate-block
  statement: Evoked inhibition in mitral cells is abolished or greatly reduced by blocking ionotropic
    glutamate receptors with DNQX and APV, while spontaneous IPSCs remain.
  source: Figure 8C; Results, Functional effects of adenosine modulation, paragraph 4
  quote: Blockade of ionotropic glutamate receptors with DNQX (10 µM) and APV (25 µM) abolishes
    evoked inhibitory responses but not spontaneous IPSCs in a different MC
  criterion: One example MC, no number or test. IPSC frequency 4 to 200 ms after the stimulus and
    before the stimulus, control against DNQX + APV. Reproduced when, in DNQX + APV, spontaneous
    IPSCs are still detected before the stimulus and the frequency after it does not exceed the
    frequency before it (no evoked response); partially reproduced when the evoked excess is
    reduced by more than half but remains, since the Results say "greatly reduced" where the legend
    says "abolishes".
- id: fig8g-ccpa-initial-ipsc
  statement: CCPA greatly reduces the initial IPSC (integral from 4 to 24 ms) evoked in truncated
    mitral cells by glomerular stimulation.
  source: Figure 8D, 8F and 8G; Results, Functional effects of adenosine modulation, paragraph 5
  quote: The initial inhibitory response following glomerular stimulation showed no significant
    difference following APV but a large and statistically significant reduction in CCPA
  statistics:
  - test: paired t test
    statistic: T = 5.182, df = 6
    p: 0.0021
    n: 7 truncated MCs
  criterion: Truncated MCs held at +10 mV. Integral from BASELINE of each MC's average current from 4
    to 24 ms after the stimulus, control against CCPA, paired t test (TEST INPUT and SWEEPS
    readings). Reproduced when it falls with p < 0.05. The percent of control is reported; the
    paper prints none.
- id: fig8g-apv-initial-ipsc-unchanged
  statement: APV does not significantly change the initial IPSC evoked in truncated mitral cells by
    glomerular stimulation.
  source: Figure 8E, 8F and 8G; Results, Functional effects of adenosine modulation, paragraph 5
  quote: The change in initial integral in APV was not significant (p > 0.05)
  statistics:
  - test: paired t test
    p: 0.05
    p_relation: ">"
    n: 6 truncated MCs
  criterion: A claim of absence. As fig8g-ccpa-initial-ipsc, control against APV. Reproduced when
    p >= 0.05; not reproduced otherwise. The size of the change is reported.
- id: fig8f-ccpa-sensitive-peak
  statement: The CCPA-sensitive part of the evoked inhibition in mitral cells peaks about 9 ms after
    glomerular stimulation.
  source: Figure 8F inset; Results, Functional effects of adenosine modulation, paragraph 5
  quote: reveals the kinetics of the CCPA-sensitive inhibitory response which peaked ∼9 ms following
    glomerular stimulation
  expected:
    quantity: time of the peak of the average CCPA-sensitive IPSC
    value: 9
    tolerance: 0.9
    unit: ms
  criterion: Average response of the 7 truncated MCs in control minus that in CCPA, and the time of
    its maximum after the stimulus artifact. Reproduced when within tolerance.
- id: fig8h-ccpa-late-frequency
  statement: CCPA reduces the frequency of later IPSCs evoked in truncated mitral cells only
    modestly, to 66% of control.
  source: Figure 8H; Results, Functional effects of adenosine modulation, paragraph 5
  quote: The later inhibitory response, assayed by measuring IPSC frequency between 24 and 200 ms
    following the stimulus, decreased modestly to 66% of control
  statistics:
  - test: paired t test
    statistic: T = 3.223, df = 11
    p: 0.0081
    n: 12 truncated MCs
  expected:
    quantity: late IPSC frequency in CCPA, percent of control
    value: 66
    tolerance: 6.6
    unit: "%"
  criterion: IPSC frequency (DETECTION) per truncated MC, control against CCPA, paired t test. The
    window differs within the paper; readings are (a) 24 to 200 ms (Results), (b) 4 to 24 ms
    (Figure 8H legend). The paper best supports (a), since the sentence is about the later
    response. Percent under the PERCENT readings. Reproduced when the frequency falls with
    p < 0.05 and the percent is within tolerance; partially reproduced when only the fall holds.
- id: fig8d-ccpa-late-variable
  statement: The effect of CCPA on later IPSCs varies between mitral cells, with about half of them
    showing minimal decrease or an increase in IPSC frequency.
  source: Figure 8D; Results, Functional effects of adenosine modulation, paragraph 5
  quote: The effect of CCPA on later spontaneous IPSCs was variable and ∼50% of MC recordings showed
    minimal decrease (or even an increase) in IPSC frequency within the time window we analyzed
  depends_on:
  - fig8h-ccpa-late-frequency
  expected:
    quantity: truncated MCs with minimal decrease or an increase in late IPSC frequency
    value: 50
    tolerance: 10
    unit: "%"
  criterion: Frequencies per MC of fig8h-ccpa-late-frequency. "Minimal decrease" is given no
    threshold; readings are a frequency in CCPA of at least (a) 90% and (b) 80% of control, both
    chosen here. The tolerance is 10 points because the paper rounds ("∼50%") and one of 12 MCs is
    8 points. Reproduced when the share is within tolerance under one reading.
- id: fig8-apv-late-frequency
  statement: APV reduces the frequency of later IPSCs evoked in truncated mitral cells to 36.3% of
    control, a larger and more uniform reduction than that by CCPA.
  source: Results, Functional effects of adenosine modulation, paragraph 5; Figure 8E
  quote: In contrast, APV caused a larger and more uniform reduction in IPSC frequency (to 36.3 ±
    10.6% of control
  depends_on:
  - fig8h-ccpa-late-frequency
  statistics:
  - test: not named; t = 6.022 with N = 6
    statistic: t = 6.022
    p: 0.0018
    n: 6 truncated MCs
  expected:
    quantity: late IPSC frequency in APV, percent of control
    value: 36.3
    tolerance: 10.6
    unit: "%"
  criterion: As fig8h-ccpa-late-frequency, control against APV, 24 to 200 ms. The test is one-sample
    on percent of control or paired on frequencies (TEST INPUT); (100 - 36.3) / 10.6 = 6.01 points
    to the first. The tolerance is the paper's SEM. "More uniform" is read as a smaller SD across
    MCs of the percent of control. Reproduced when the frequency falls with p < 0.05, the mean is
    within tolerance, and both the mean and the SD of the percent are below those for CCPA;
    partially reproduced when the fall holds with p < 0.05 but another part does not.
- id: fig8i-early-late-uncorrelated
  statement: The size of the initial IPSC and the frequency of later IPSCs are only weakly correlated
    across truncated mitral cells (R = 0.36), in line with two separate circuits.
  source: Figure 8I; Results, Functional effects of adenosine modulation, paragraph 5
  quote: we find little correlation (R = 0.36) between the initial IPSC response and the frequency of
    later IPSCs when tested over 18 truncated MCs under control conditions
  expected:
    quantity: Pearson's correlation, initial integral against later IPSC frequency
    value: 0.36
    tolerance: 0.036
  criterion: Per truncated MC in control solution, the 4 to 24 ms integral of
    fig8g-ccpa-initial-ipsc and the IPSC frequency of fig8h-ccpa-late-frequency (24 to 200 ms),
    Pearson's correlation. The paper gives no p-value. Reproduced when R is within tolerance;
    partially reproduced when R is outside it but not significant at p < 0.05 (R = 0.36 with 18
    cells is not significant).
- id: fig9c-osn-gc-integral
  statement: CCPA reduces the initial integral of granule cell EPSPs evoked by olfactory sensory
    neuron stimulation in all six cells, to 26% of control on average.
  source: Figure 9B and 9C; Results, Functional effects of adenosine modulation, paragraph 6
  quote: In six out of six experiments, CCPA reduced the initial EPSP integral ... CCPA decreased the
    average EPSP integral to 26% of control
  statistics:
  - test: paired t test
    statistic: T = 4.983, df = 5
    p: 0.0042
    n: 6 GCs
  expected:
    quantity: initial EPSP integral in CCPA, percent of control
    value: 26
    tolerance: 2.6
    unit: "%"
  criterion: OSN layer stimulation, integral 4 to 24 ms after the stimulus as in
    fig1e-ccpa-initial-integral (Results, paragraph 6, "measured 4–24 ms following stimulation"),
    paired t test (TEST INPUT readings), percent under the PERCENT readings. Reproduced when it
    falls in every GC, p < 0.05 and the percent is within tolerance; partially reproduced when it
    falls with p < 0.05 only.
- id: fig9d-osn-attenuation-declines
  statement: With sensory neuron stimulation too, the block of the granule cell EPSP by CCPA is
    smaller at 50 to 70 ms than at 4 to 24 ms after the stimulus.
  source: Figure 9D; Results, Functional effects of adenosine modulation, paragraph 6
  quote: the magnitude of EPSP block by CCPA decreased with time after the stimulus with
    significantly less block at 50–70 ms following the stimulus than during the initial response
  statistics:
  - test: paired t test
    statistic: T = 3.080, df = 5
    p: 0.027
    n: 6 GCs
  criterion: As fig1h-ccpa-attenuation-declines, for OSN layer stimulation.
- id: fig9f-osn-mc-initial-ipsc
  statement: CCPA strongly reduces the initial integral of the IPSC response evoked in truncated
    mitral cells by olfactory sensory neuron stimulation, to 17% of control.
  source: Figure 9E and 9F; Results, Functional effects of adenosine modulation, paragraph 6
  quote: found a strong attenuation of the initial phase of these inputs by CCPA (to 17% of control
  statistics:
  - test: paired t test
    statistic: T = 4.205, df = 5
    p: 0.0084
    n: 6 truncated MCs
  expected:
    quantity: initial IPSC integral in CCPA, percent of control
    value: 17
    tolerance: 1.7
    unit: "%"
  criterion: As fig8g-ccpa-initial-ipsc, for OSN layer stimulation. The window is not restated for
    these IPSCs; 4 to 24 ms is used, as in Figure 8G, with which the Results compare it. Percent
    under the PERCENT readings. Reproduced when the integral falls with p < 0.05 and the percent
    is within tolerance; partially reproduced when only the fall holds.
EOF
python tools/claims_check.py claims/pressler-2025.yaml paper/*.txt
python -c "
import yaml;c=yaml.safe_load(open('claims/pressler-2025.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],len({x['id'] for x in c}))
ids={x['id'] for x in c}
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"
grep -nE '—|\brather\b' claims/pressler-2025.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^#   the last half of the condition.s sweeps\.$/#   the last half of the condition'"'"'s sweeps, a split chosen here./' claims/pressler-2025.yaml
grep -n "split chosen here" claims/pressler-2025.yaml
curl -sS -m 60 https://api.crossref.org/works/10.1523/jneurosci.1198-25.2025 | python3 -I -c "
import json,sys;m=json.load(sys.stdin)['message'];print([a.get('family') for a in m['author']],m.get('published'))"
python tools/claims_check.py claims/pressler-2025.yaml paper/*.txt
```

Result: the fetched text is not kept.

**Agent**

I wrote `claims/pressler-2025.yaml` with 62 claims. It passes the schema and all 62 quotes match the text word for word. The checker still exits non-zero on one value, a misprint in the paper's text (below).

**Text read**
- I read the version of record from the PubMed Central web page: Methods, all figure legends, Results and Discussion. The text cites no supplement.
- No PDF was supplied, so I did not see the figures.
- The only linked code, Toronado-Laser-Scanning (commit 6f00193), runs the microscope. Going by its file list and part of its ReadMe, it contains no electrophysiology analysis.
- From the archive I read only the dataset's title and description.

**Counts**

| Claims | With a quote | With statistics | With expected values | With a criterion |
|---|---|---|---|---|
| 62 | 62 | 34 | 31 | 62 |

**The checker's one problem:** the Figure 1E p-value is printed "p = 00095". The printed T = 4.62 with df = 10 gives 0.00095, so I recorded that and noted it in the criterion.

**Details the paper leaves open, with the readings named**
- **Sweeps averaged per condition:** all sweeps, or the last half.
- **Response baseline:** the whole pre-stimulus period, or the 10 ms before the stimulus.
- **Paired t tests:** on raw values, or on percent of control.
- **Mean percent of control:** mean of the ratios, or ratio of the means.
- **Synaptic event detection:** deposited event times, or the "up-jerk" algorithm with the cited papers' settings. No detector is named for IPSCs.
- **Success in minimal stimulation:** slope above 750 mV/s, or any evoked EPSP.
- **Measures with no exact definition:** readings are given for the 5–50% slope, the 4–24 ms slope, response onset, the second paired-pulse amplitude and the self-inhibition integration window. The same goes for when resting potential is read in CCPA, and how spikes are pooled for the 86.5% share.
- **Thresholds I had to choose:** the paper gives none for "abolished", "minimal decrease" or "near the start of the step". Mine are marked in the file as readings or choices.

**Inconsistencies in the paper, noted in the claims**
- **Figure 8H window:** 24–200 ms in the Results, 4–24 ms in the legend. Both are readings, and the Results version is preferred.
- **Figures 7C and 7G:** called paired t tests, but they compare different cells. The degrees of freedom fit unpaired tests, which the criteria use.
- **Adenosine on evoked EPSPs:** the printed p = 0.015 is one-sided; the two-sided value is 0.031.
- **Figure 3A:** 98.8% in the Results, ">99%" in the legend.
- **Figures 6D and 7G:** the text does not say which cell types the p-values compare.

**Missing from the paper that claims needed**
- The analysis code, and the detector's filter and threshold. I tried to get two of the cited methods papers from PubMed Central, but no text came back.
- An archive for the 2017 paired recordings behind Figure 3A and part of 3E. Those can be tested only if the dataset includes them.
- The test, sample size or numbers behind several "no change" results: Figures 2D, 2E (CCPA), 4C and 7D.

## End of run

13 turns, 5 minutes, $1.69 at API prices, result: success.
