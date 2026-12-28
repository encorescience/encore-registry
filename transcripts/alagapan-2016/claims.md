# alagapan-2016 · claims · run 52043482161

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt; grep -rl -i "45811\|alagapan" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^## Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000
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
ls -la paper; wc paper/*; head -c 1500 paper/*.txt; cat schemas/claims.schema.json; git log --stat -3 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.1002424.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets 2>/dev/null | grep -i "alag\|45811\|^papers\|example" ; cat papers/datasets/alagapan* 2>/dev/null; ls; ls claims | head -5; ls claims | wc -l
```

```
papers:
papers/datasets:
alagapan-2016.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pbio.1002424
title: Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is State-Dependent
datasets:
- archive: zenodo
  id: '45811'
  relation: primary
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
[... 26 more lines not kept]
```

**Agent**

The text is complete except for the equations, which the flattening dropped. I'll check whether the open-access JATS has them, and read only the archive's title and description.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 https://zenodo.org/api/records/45811 | jq '{t:.metadata.title,d:.metadata.description,v:.metadata.version,date:.metadata.publication_date}' ; curl -sSL -m 60 -o p.xml -w '%{http_code}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4811434/fullTextXML; grep -o '<disp-formula.\{0,3000\}' p.xml | head -c 14000; grep -o '<graphic[^>]*>' p.xml; grep -o 'github[^<" ]*' p.xml | head
```

**Agent calls Bash**

```bash
cd  sed -n '/^### 1. Establish/,/^### 2. Check/p' docs/protocol.md; head -60 claims/alasfour-2024.yaml
```

Result: the fetched text is not kept.

```
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
[... 200 more lines not kept]
```

**Agent**

The description is allowed reading, and it defines the variables. Next I'll fetch the paper's own figures and supplementary figures, since the text has only their legends.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs; cd $TMPDIR/figs; B=https://journals.plos.org/plosbiology/article
for g in g001 g002 g004; do curl -sSL -m 50 -o $g.png -w "$g %{http_code} %{size_download}\n" "$B/figure/image?size=large&id=10.1371/journal.pbio.1002424.$g" & done
for s in s001 s003 s004 s005; do curl -sSL -m 50 -o $s.tif -w "$s %{http_code} %{size_download}\n" "$B/file?type=supplementary&id=10.1371/journal.pbio.1002424.$s" & done
wait; file *; grep -o '<supplementary-material.\{0,400\}' ../p.xml | grep -o 'id="[^"]*"\|href="[^"]*"'; python3 -c "import PIL;print(PIL.__version__)"; which convert ffmpeg
```

```
Exit code 1
g001 200 979825
s005 200 107834
s004 200 1598868
g002 200 888656
s001 200 202940
s003 200 2194196
g004 200 619841
g001.png: PNG image data, 2037 x 1542, 8-bit/color RGB, non-interlaced
g002.png: PNG image data, 2182 x 1456, 8-bit/color RGB, non-interlaced
g004.png: PNG image data, 2957 x 1459, 8-bit/color RGB, non-interlaced
s001.tif: TIFF image data, little-endian, direntries=18, width=1004, height=1151, bps=2900, compression=LZW, PhotometricInterpretation=RGB, name=C:\Users\Frohlich Lab\Dropbox (Frohlich Lab)\OurPapers\004_ECOGResonance\ReadyForSubmission_PLoSBiology\FinalProductionFigures\, orientation=upper-left
s003.tif: TIFF image data, little-endian, direntries=18, width=2306, height=2775, bps=27868, compression=LZW, PhotometricInterpretation=RGB, name=C:\Users\Frohlich Lab\Dropbox (Frohlich Lab)\OurPapers\004_ECOGResonance\ReadyForSubmission_PLoSBiology\FinalProductionFigures\, orientation=upper-left
s004.tif: TIFF image data, little-endian, direntries=18, width=2207, height=1269, bps=22556, compression=LZW, PhotometricInterpretation=RGB, name=C:\Users\Frohlich Lab\Dropbox (Frohlich Lab)\OurPapers\004_ECOGResonance\ReadyForSubmission_PLoSBiology\FinalProductionFigures\, orientation=upper-left
s005.tif: TIFF image data, little-endian, direntries=18, width=1014, height=1019, bps=38882, compression=LZW, PhotometricInterpretation=RGB, name=C:\Users\Frohlich Lab\Dropbox (Frohlich Lab)\OurPapers\004_ECOGResonance\ReadyForSubmission_PLoSBiology\FinalProductionFigures\, orientation=upper-left
id="pbio.1002424.s001"
id="pbio.1002424.s002"
id="pbio.1002424.s003"
id="pbio.1002424.s004"
id="pbio.1002424.s005"
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/figs; ls -d $PWD; python3 -m venv ../v && timeout 50 ../v/bin/pip -q install pillow 2>&1 | tail -2; ../v/bin/python -c "
from PIL import Image
for s in ['s001','s003','s004','s005']: Image.open(s+'.tif').convert('RGB').save(s+'.png')"; ls
```

```
/tmp/claude-1001/figs
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
g001.png
g002.png
g004.png
s001.png
s001.tif
s003.png
s003.tif
s004.png
s004.tif
s005.png
s005.tif
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g004.png"
}
```

Result: no output.

## Prompt

[Image: original 2957x1459, displayed at 2000x987. Multiply coordinates by 1.48 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g001.png"
}
```

Result: no output.

**Message**

[Image: original 2037x1542, displayed at 2000x1514. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g002.png"
}
```

Result: no output.

**Message**

[Image: original 2182x1456, displayed at 2000x1335. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/s005.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/s001.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/s004.png"
}
```

Result: no output.

Result: no output.

**Message**

[Image: original 2207x1269, displayed at 2000x1150. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/s003.png"
}
```

Result: no output.

**Message**

[Image: original 2306x2775, displayed at 1662x2000. Multiply coordinates by 1.39 to map to original image.]

**Agent**

Figures and legends are read. One last look, at the end of the model equations and the text around them.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import re
t=open('p.xml',encoding='utf8').read()
for i in ['e004']:
    s=t.index('id="pbio.1002424.'+i); print(re.sub(r'<[^>]+>','',t[s:t.index('</disp-formula>',s)]))
s=t.index('For each of those components'); print(re.sub(r'<[^>]+>','',t[s:s+3500]))
E
cd - >/dev/null; grep -c . protocol.lock; ls docs | head -40
```

```
id="pbio.1002424.e004">τeV˙e(t)=aVe(t)+Ge→e+Gi→e+F1+F2+Ibias+Itask+2Dξe(t)+S(t)τiV˙ι(t)=aVi(t)+Ge→i+Gi→i+2Dξi(t)+S(t)
For each of those components, W
nm = (ρN)−1⋅1, W
1 = (ρN)−1⋅1, and W
2 = (ρN)−1⋅1 represented sparse synaptic connectivity matrices with connection probability ρ. Feedback delays, representing conduction latencies to and from sub-cortical and other cortical areas, were given by D
1 and D
2, respectively. These were adjusted to fit the spectral features expressed by the experimental data. Task-dependent input to the excitatory units was scaled as a function of the condition: it was minimal in the eyes-closed condition, intermediate for the eyes-open state, and maximal in the task-engaged state. The stimulation S is applied to all neurons, defined as a biphasic pulse train with frequency of 10 Hz, intensity S for 200 μs and -S for another 200 μs, and then set to zero until the next cycle. Numerical integration was performed using a Euler-Maruyama scheme with time step of dt = 1 ms. Spectral analysis was performed over a synthetic ECoG signal defined by the network-wide potential average, i.e., ECoG = N
−1 ∑N[V
e + V
i]. The parameter values used in the model are listed in Table 2.Table 2Model parameters.SymbolValueDefinition
ρ
0.8Connection probability
τ
e
10.0 msExcitatory synaptic time constant
τ
i
6.6 msInhibitory synaptic time constant
a
-1.5Membrane leak constant
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/alagapan-2016.yaml <<'E'
# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
# figure are marked as such and are approximate.
#
# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
# It links only the Zenodo record, of which the title and description alone were read, not the file.
#
# Data the paper used. Three patients with epilepsy (all female, right-handed) with subdural grids,
# recorded at 800 Hz (Table 1; Methods, ECoG Data Collection).
#   P001, age 21, eyes-closed and task-engaged (visual working memory), 14 stimulation pairs, 28
#     stimulations, 1 per pair per condition; 24 right parietal electrodes, four noisy electrodes
#     excluded somewhere in the montage.
#   P005, age 30, eyes-closed and eyes-open, 4 pairs, 18 stimulations, 2 per pair per condition
#     (which would make 16; the paper does not explain the difference); 12 left parietal electrodes.
#   P008, age 23, eyes-closed and eyes-open, 5 pairs, 20 stimulations, 2 per pair per condition; 6
#     left and 4 right parietal electrodes.
# Stimulation was 5 s of 2 mA biphasic pulses (200 us per phase) at 10 Hz through adjacent
# electrodes. Measured variables: power spectra per trial, electrode and epoch, modulation indices,
# and electrode distance from the stimulation site. The paper also has two simulated data sets, the
# static summation model (Figure 1) and the network model (Figure 2).
# The archive's description says the record holds electrode distances (trial x electrode), spectra
# (trial x frequency x channel x epoch) per participant and state, modulation indices, and the
# time series and spectra of both models. It says the first array of the eyes-open spectra is
# P001's task-engaged data. It names no raw ECoG.
#
# Methods fixed by the paper, cited in the criteria as M1 to M6.
# M1 Epochs. 5 s before, 5 s during and 5 s after stimulation (Results, paragraph on the
#    intracranial experiments; Methods, Data Analysis).
# M2 Spectra. Artifacts removed by template matching, line noise notched, common average
#    reference, Morlet wavelets at 0.1 Hz steps from 0.5 to 20 Hz (Methods, Data Analysis).
# M3 Modulation index. MI = (S2 - S1) / (S2 + S1), with S the average power in the band, epoch 1
#    before stimulation, epoch 2 during or after it (Methods, Data Analysis, equation).
# M4 Bands. "A symmetric 3 Hz band" around the peak of the spectra for the endogenous frequency
#    and "a symmetric 2 Hz band" around 10 Hz for the stimulation frequency (Methods).
# M5 Tests. One-sample t test of the MI against 0 in each state; two-sample t test of the MI between
#    the two states (Methods, Statistics; Results). Threshold p < 0.05 (Figure 4B legend). Equal
#    variances are assumed, the default of the Matlab toolbox the paper names. The "+/-" values are
#    standard errors of the mean (Figure 4B legend).
# M6 Electrodes. Parietal electrodes only (Figure 3A legend), without the stimulating electrodes,
#    those over epileptogenic tissue and noisy ones (Methods, Data Analysis).
#
# Details the paper leaves open, with the readings it allows. The first of each is the main reading.
# O1 Unit of the t tests. No n is given. (a) every trial and electrode pair, since S5 Fig needs an MI
#    for each such pair; (b) electrodes, each averaged over trials; (c) trials, each averaged
#    over electrodes. In (b) and (c) the MI is averaged, as the paper speaks of mean MIs.
# O2 Endogenous peak. Only P001's is printed (7.1 Hz), and the spectrum it is taken from is not
#    said. (a) one peak per participant, the largest local maximum between 4 and 10 Hz of the
#    before-stimulation spectrum averaged over trials, electrodes and both states, as Figure 4A
#    shades one band per participant for both states; (b) the same, per state; (c) the centres of
#    the shaded bands, read off Figure 4A as about 7.8 Hz (P001), 6.3 Hz (P005) and 5.0 Hz (P008);
#    (d) for P001, the printed 7.1 Hz. The limits come from the text: "low frequency (<4 Hz)" in
#    the Introduction, and an endogenous peak below the 10 Hz stimulation.
# O3 Band width. (a) total width, so peak +/- 1.5 Hz and 10 +/- 1 Hz; (b) half width, so peak +/- 3 Hz
#    and 10 +/- 2 Hz; (c) the shading of Figure 4A, about +/- 0.6 Hz for both, read off the figure.
# O4 Two-sample or paired. The Results and Methods say two-sample t tests, the Figure 4B legend says
#    "a paired t test" for its asterisks. The Methods come first; the paired test is a variant.
# The combination of readings used must be the same for every number and test within a claim.
#
# Source of the MI. The criteria are judged on MIs computed from the spectra by M3. The paper's
# legend says the data of Figure 4 are deposited. MIs deposited ready-made are the paper's own
# output: they are tested the same way and shown, they can identify which reading the paper used,
# and a match on them alone gives at most partially reproduced.
#
# Tolerances. The printed standard error of each MI is its tolerance (the paper's own spread).
#
# Rule R, used by the MI claims. Reproduced when, under one combination of O1 to O3, every printed
# mean MI is within its tolerance and every test named in the claim falls on the paper's side of
# p = 0.05 with the paper's sign. Partially reproduced when, under one combination, every test
# does so but a mean MI is outside its tolerance. Not reproduced otherwise. Every combination is
# shown.
# Rule A, used by claims of absence. Judged on the main readings alone, O1(a), O2(a) and O3(a),
# with the paper's tests (M5). Reproduced when no test named finds an effect at p < 0.05, not
# reproduced when any does. The MIs and the other readings are reported either way.
#
# Points where the paper disagrees with itself.
#  - The P005 eyes-open MI after stimulation at 10 Hz is printed as 0.010 +/- 0.001 with p = 0.280. An
#    error of 0.001 would make p far smaller, and Figure 4B draws a bar of about 0.01.
#  - Figure 4B marks the P008 endogenous MI after stimulation with an asterisk (a difference between
#    states), while the Results say only the stimulation frequency was modulated then.
#  - The printed response function t.exp(-0.01t), t in ms, peaks at 100 ms. Figure 1B peaks at about
#    5 ms, which fits t.exp(-0.2t).
#  - The network model is integrated at dt = 1 ms, but its pulses last 200 us per phase. The number of
#    units N is not given.
#
# Not given claims. S3 Fig (one P001 trial) and S4 Fig (one unnamed P005 electrode) are examples of
# the findings in p001-peak-shift-during and p005-endogenous-during and p005-endogenous-after. The
# working-memory score (71% correct, 909.80 ms) describes the task.
#
# Outside data. None. No claim needs data from beyond the paper's own recordings and simulations.
schema_version: 2
paper: doi:10.1371/journal.pbio.1002424
claims:
- id: static-osc-strength-endogenous
  statement: In the static summation model, the stimulation-induced change in power at the endogenous
    (7 Hz) frequency depends non-monotonically on oscillation strength, rising to a maximum at an
    intermediate strength and then falling.
  source: Figure 1F, top (violet line); Results, paragraph on the three states in the static model
  quote: the strongest enhancement occurred for an intermediate level of oscillation strength
  criterion: From the peak powers before and during stimulation in the simulated grid of oscillation
    and stimulation strengths (Figure 1F). The measure is the change in power at the oscillation
    frequency in percent (Figure 1F axis and key), taken as (during - before) / before. Reproduced
    when the curve against oscillation strength has its maximum strictly inside the range simulated,
    and is lower at both ends than at the maximum. Open, the stimulation strength at which the curve
    is drawn. The readings are (a) about 2, where the two panels of Figure 1F agree with each
    other, read off the figure; (b) every simulated stimulation strength, holding for most of them.
    Open, the normalisation, which the paper does not define. The readings are (i) power before
    stimulation at the same frequency; (ii) total power of the spectrum, if the spectra are
    available; (iii) none, the raw difference.
- id: static-osc-strength-stimulation
  statement: In the static summation model, normalized power at the stimulation frequency (10 Hz)
    decreases as the oscillation gets stronger.
  source: Figure 1F, top (green line) and legend
  quote: The power at stimulation frequency (green line) decreases with increasing oscillation strength
    as stimulation effect is observed in a restricted range of phases.
  criterion: Power at 10 Hz during stimulation against oscillation strength, in the same grid (Figure
    1F). Reproduced when it never increases from one simulated strength to the next and is lower at
    the strongest oscillation than at the weakest. Partially reproduced when the Spearman
    correlation is negative but some steps increase. Open, the stimulation strength, with the readings
    (a) about 2, read off the figure, and (b) every simulated strength, holding for most of them.
    Open, what the power is normalized by, with the readings (i) power at the oscillation frequency
    before stimulation; (ii) total power of the spectrum, if available; (iii) none, raw power.
- id: static-stim-strength
  statement: In the static summation model, for a given oscillation strength, power at the stimulation
    frequency increases monotonically with stimulation strength, while power at the oscillation
    frequency increases at first and gains little beyond that.
  source: Figure 1F, bottom, and legend
  quote: As stimulation strength increases, the power at oscillation frequency increases until the
    strength relative to oscillation strength is high enough to cause increase in power at stimulation
    frequency. Beyond this, the increase in power at oscillation frequency is minimal, and power at
    stimulation frequency increases monotonically.
  criterion: The two measures of Figure 1F against stimulation strength, in the same grid. Reproduced
    when (1) power at 10 Hz during stimulation never decreases from one simulated strength to the
    next, and (2) the change in power at the oscillation frequency reaches its maximum before the
    strongest stimulation, or its rise over the upper half of the strengths is smaller than over the
    lower half. Partially reproduced when only one holds. Part (2) puts "minimal" as a comparison,
    since the paper gives no threshold; Figure 1F shows a peak near 2 followed by a decline. Open,
    the oscillation strength, with the readings (a) about 10, where the two panels of Figure 1F
    agree, read off the figure, and (b) every simulated strength, holding for most of them. Open,
    the normalisation, with the readings of static-osc-strength-endogenous and
    static-osc-strength-stimulation.
- id: static-state-dependence
  statement: In the static model, stimulation changes a strong (eyes-closed) oscillation minimally,
    enhances the endogenous oscillation at intermediate strength (eyes-open), and at the lowest
    strength (task-engaged) acts at all phases and raises power at the stimulation frequency.
  source: Figure 1E and legend; Results, paragraph on the three states in the static model
  quote: In the eyes-closed state, stimulation-induced changes are minimal. In the eyes-open state, the
    stimulation-induced change is still constrained by the endogenous frequency. In the task-engaged
    state, stimulation produces change at all phases resulting in entrainment.
  criterion: On the simulated series of the three states (Figure 1E), or, where the series are not
    available, the model rebuilt from the Results (7 Hz sine, response to a pulse every 100 ms added,
    and the sum kept only where it exceeds 0). Power at 7 and 10 Hz before and during
    stimulation. Reproduced when (1) the relative change in power at 7 Hz is smaller for eyes-closed
    than for eyes-open; (2) for eyes-open the added power at 7 Hz exceeds that at 10 Hz; and (3)
    power at 10 Hz relative to power at 7 Hz during stimulation is highest for task-engaged.
    Partially reproduced when two hold. These comparisons put the legend's words in numbers; the
    paper gives no threshold. Open, the strengths of the three states, which are not printed. The
    readings are (a) the deposited series; (b) oscillation amplitudes of about 4.6, 1.5 and 0.33
    times the response peak, read off Figure 1E. Open for a rebuilt model, the response function,
    with the readings t.exp(-0.2t), which fits Figure 1B, and t.exp(-0.01t) as printed.
- id: network-eyes-closed
  statement: In the network model, stimulation does not significantly alter the strong endogenous
    alpha-like oscillation of the eyes-closed state.
  source: Figure 2B (top trace) and 2C (left)
  quote: During the eyes-closed state (blue trace), a strong oscillation is observed in the alpha
    frequency range. Stimulation onset does not alter the dynamics significantly.
  criterion: On the network model's spectra before, during and after stimulation (Figure 2C), computed
    from the network-wide potential average (Methods, Computational Model). The paper runs no test on
    the model. Reproduced when the largest spectral peak stays the endogenous one in all three
    epochs, not one at 10 Hz, and the absolute modulation index (M3) at that peak, during and after
    stimulation, is smaller than the eyes-open one. Partially reproduced when only the first holds.
    Open, the band for the index, with the readings (a) the power at the peak itself, as Figure 2C
    shows narrow peaks; (b) the bands of O3 for the ECoG. The deposited simulation is used, as the
    Figure 2 legend says it is deposited; a new simulation is a variant, since N and the handling of
    200 us pulses at dt = 1 ms are not given.
- id: network-eyes-open
  statement: In the network model's eyes-open state, stimulation enhances power at both the endogenous
    and the stimulation frequency, and the enhanced oscillation persists after stimulation ends.
  source: Figure 2B (middle trace) and 2C (middle); Results, paragraph on the network model's findings
  quote: in the eyes-open condition, amplification of endogenous oscillations occurred due to
    stimulation-induced recruitment of cortico-cortical feedback, which, in turn, also mediated the
    sustained effect after termination of stimulation ... We found enhancement both at the endogenous
    frequency and at the stimulation frequency.
  criterion: On the spectra of network-eyes-closed, for eyes-open. Reproduced when power is higher than
    before stimulation at the endogenous peak during stimulation, at 10 Hz during stimulation, and at
    the endogenous peak after stimulation. Partially reproduced when the endogenous power is higher
    during and after but 10 Hz power is not higher during. The endogenous peak is the largest peak
    of the before-stimulation spectrum. The band has the readings of network-eyes-closed. The legend
    adds that the oscillation "then slowly decays"; the power in the first and second half of
    the after-stimulation epoch is reported, not judged.
- id: network-task-engaged
  statement: In the network model's task-engaged state there is no strong endogenous oscillation, and
    stimulation makes the network oscillate at the stimulation frequency, an effect that persists
    after stimulation.
  source: Figure 2B (bottom trace) and 2C (right)
  quote: In the task-engaged state (yellow trace), no strong oscillation is observed due to the external
    inputs that model task-related input. In this state, stimulation causes the network to oscillate
    at the stimulation frequency, which persists and decays in the epoch after stimulation.
  criterion: On the spectra of network-eyes-closed, for task-engaged. Reproduced when (1) the largest
    peak before stimulation is lower than in the other two states; (2) during stimulation the
    largest peak above 4 Hz lies within 1 Hz of 10 Hz (the stimulation band, M4), with more power than
    before; and (3) both hold in the epoch after stimulation. Partially reproduced when (1) and (2)
    hold and (3) does not. The limit of 4 Hz leaves out the slow peak near 0 Hz that Figure 2C shows
    during stimulation.
- id: network-no-thalamus
  statement: Without the thalamo-cortical loop the network model generates no endogenous alpha
    oscillation, and stimulation raises power at the stimulation frequency only while it lasts.
  source: S1A Fig
  quote: With thalamic interactions absent, no endogenous alpha oscillation was generated, and
    stimulation produced an increase in power at stimulation frequency in the eyes-open and
    task-engaged states without any outlasting effect.
  depends_on:
  - network-eyes-open
  criterion: Needs a simulation with the thalamo-cortical term F1 removed, taken as g1 = 0, with the
    equations and Table 2 values of the Methods, for the eyes-open and task-engaged inputs.
    Reproduced when, in both states, (1) the before-stimulation spectrum has no peak between 4 and
    15 Hz as high as the eyes-open endogenous peak of the full model; (2) power at 10 Hz is
    higher during than before stimulation; and (3) power at 10 Hz after stimulation is below that
    during stimulation and no more than twice that before. The factor of two stands for "without any
    outlasting effect", which the paper does not quantify, and the ratio is reported. Open, N, with
    any N large enough that the result does not change with it. Open, the 200 us pulse at dt = 1
    ms, with the readings (a) one step of S then one of -S; (b) a step of 0.1 ms with the pulse as
    printed. The full model must first show network-eyes-open under the same choices.
- id: network-no-cortico-cortical
  statement: Without the cortico-cortical loop the network model shows no outlasting effects. Eyes-open
    endogenous power rises during stimulation and returns to baseline afterwards, and task-engaged
    power at the stimulation frequency rises only during stimulation.
  source: S1B Fig
  quote: Spectral dynamics of the model with cortico-cortical interactions absent revealed a lack of
    outlasting stimulation effects. In the simulated eyes-open state, the power at the endogenous
    frequency increased during stimulation but returned to prestimulation levels in the epoch
    immediately after stimulation. In the task-engaged state, stimulation caused an increase in power
    at the stimulation frequency only during stimulation.
  depends_on:
  - network-eyes-open
  criterion: As network-no-thalamus, with the cortico-cortical term F2 removed (g2 = 0) and the same open
    details and readings. Reproduced when (1) eyes-open power at the endogenous peak is higher
    during than before stimulation, and after stimulation is closer to its level before than to its
    level during; and (2) the same holds for task-engaged power at 10 Hz. Partially reproduced when
    one of the two holds.
- id: artifact-suppression
  statement: Template matching removes the stimulation artifact, so that the peaks at 10 Hz and its
    harmonics disappear and the only exogenous spectral peak left is 60 Hz line noise.
  source: Figure 3C to 3F
  quote: Spectra of the same waveform after artifact suppression confirming the effectiveness of the
    algorithm. The only remaining exogenous peak is at 60 Hz, caused by electric line noise.
  criterion: Needs the raw ECoG at 800 Hz during stimulation. The algorithm of the Methods (Stimulation
    Artifact Removal) is applied and spectra are compared before and after it. Reproduced when peaks
    at the harmonics of 10 Hz (20 to 50 Hz) stand above the neighbouring frequencies before
    suppression and not after, and the 60 Hz peak remains. Shown in the paper for one
    representative electrode that it does not identify. Open, the width of the segment cut around
    each artifact, with the reading of 10 ms, the artifact duration the Methods give, and the
    detection threshold, for which the paper gives nothing.
- id: p001-stimulation-during
  statement: In P001, power at the stimulation frequency was enhanced during stimulation in both the
    eyes-closed and the task-engaged state.
  source: Results, paragraph on participant P001; Figure 4B, top right
  quote: "During stimulation, activity was enhanced at the stimulation frequency of 10 Hz (eyes closed:
    MI = 0.034 ± 0.011; p = 0.002; task: MI = 0.0414 ± 0.011; p <0.001; one sample t tests)"
  statistics:
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.002
  - about: task-engaged MI against 0
    test: one sample t test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean MI, eyes-closed, 10 Hz, during
    value: 0.034
    tolerance: 0.011
  - quantity: mean MI, task-engaged, 10 Hz, during
    value: 0.0414
    tolerance: 0.011
  criterion: Rule R, by M1 to M6. The tests are the two one-sample t tests, both MIs positive with p <
    0.05. Open details O1 and O3.
- id: p001-endogenous-during
  statement: In P001, power at the endogenous frequency did not change during stimulation in either
    state.
  source: Results, paragraph on participant P001; Figure 4B, top left
  quote: "but not at the endogenous frequency (eyes closed: MI = 0.011 ± 0.01; p = 0.275; task: MI =
    -0.0042 ± 0.013; p = 0.747)"
  statistics:
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.275
  - about: task-engaged MI against 0
    test: one sample t test
    p: 0.747
  expected:
  - quantity: mean MI, eyes-closed, endogenous, during
    value: 0.011
    tolerance: 0.01
  - quantity: mean MI, task-engaged, endogenous, during
    value: -0.0042
    tolerance: 0.013
  criterion: A claim of absence, judged by Rule A on the two one-sample t tests. Whether the means are
    within tolerance is reported and does not decide the outcome.
- id: p001-no-state-difference-during
  statement: In P001, modulation during stimulation did not differ between the eyes-closed and
    task-engaged states at either frequency.
  source: Results, paragraph on participant P001; Figure 4B, top
  quote: "We found no difference in power modulation as a function of state (endogenous frequency: p =
    0.354, stimulation frequency: p = 0.650)."
  statistics:
  - about: eyes-closed against task-engaged MI, endogenous frequency
    test: two sample t test
    p: 0.354
  - about: eyes-closed against task-engaged MI, stimulation frequency
    test: two sample t test
    p: 0.65
  criterion: A claim of absence, judged by Rule A on the two two-sample t tests (Methods, Statistics).
    The paired test of the Figure 4B legend is a variant (O4).
- id: p001-peak-shift-during
  statement: In P001, stimulation moved the oscillation frequency from the endogenous peak of 7.1 Hz
    toward 10 Hz, to a median peak of 9 Hz, in the task-engaged state only.
  source: Results, paragraph on participant P001; Figure 4A, left
  quote: in only the task-engaged state, there was an acceleration of oscillation frequency from the
    endogenous peak (7.1 Hz) toward 10 Hz with a median peak frequency at 9 Hz ( p = 0.010; Wilcoxon
    rank-sum test)
  statistics:
  - about: task-engaged peak frequency, during against before stimulation
    test: Wilcoxon rank-sum test
    p: 0.01
  expected:
  - quantity: endogenous peak frequency, task-engaged, before stimulation
    value: 7.1
    tolerance: 0.71
    unit: Hz
  - quantity: median peak frequency, task-engaged, during stimulation
    value: 9
    tolerance: 0.9
    unit: Hz
  criterion: The peak frequency of each spectrum before and during stimulation, compared by a Wilcoxon
    rank-sum test (Results). Reproduced when, under one combination of readings, both medians are
    within tolerance, the task-engaged test has p < 0.05 with the higher frequency during
    stimulation, and the eyes-closed test has p >= 0.05. Partially reproduced when the tests agree and
    a median does not, or when the task-engaged result holds and eyes-closed shifts too. Open, the
    unit, with the readings of O1, the spectra being averaged in (b) and (c). Open, the range searched
    for the peak, which the paper does not give. The readings are (i) 5.6 to 11 Hz, from the
    lower edge of the endogenous band to the upper edge of the stimulation band (M4); (ii) 4 to 20
    Hz, above the "low frequency (<4 Hz)" of the Introduction and up to the limit of Figure 4A. The
    peak is the largest local maximum in the range. Open, what 7.1 Hz is, with the readings (x) the
    median of the before-stimulation peaks; (y) the peak of their average spectrum. The 10% tolerance
    is used, as no spread is printed.
- id: p001-peak-shift-after
  statement: In P001's task-engaged state, the shift in peak frequency persisted after stimulation, at a
    median of 8.95 Hz.
  source: Results, paragraph on participant P001; Figure 4A, bottom left
  quote: The shift in peak frequency persisted at a median of 8.95 Hz ( p = 0.014) in the task-engaged
    state.
  statistics:
  - about: task-engaged peak frequency, after against before stimulation
    test: Wilcoxon rank-sum test
    p: 0.014
  expected:
    quantity: median peak frequency, task-engaged, after stimulation
    value: 8.95
    tolerance: 0.895
    unit: Hz
  criterion: As p001-peak-shift-during, with the after-stimulation epoch and the same open details and
    readings. The test is not named in this sentence and is taken to be the rank-sum test named for
    the shift during stimulation. Reproduced when the median is within tolerance and the test
    against before stimulation has p < 0.05 with the higher frequency after. Partially reproduced
    when only the test agrees.
- id: p001-endogenous-after
  statement: In P001 after stimulation, power at the endogenous frequency was enhanced in the
    eyes-closed state and decreased in the task-engaged state, a significant difference between
    states.
  source: Results, paragraph on participant P001; Figure 4B, bottom left
  quote: "we found state-dependent modulation of oscillation power (endogenous frequency: p < 0.001 ...
    After stimulation, the peak at the endogenous frequency was enhanced in the eyes-closed state (MI
    = 0.0279 ± 0.0117; p = 0.018) but decreased in the task-engaged state (MI = -0.031 ± 0.011; p =
    0.006)."
  statistics:
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.018
  - about: task-engaged MI against 0
    test: one sample t test
    p: 0.006
  - about: eyes-closed against task-engaged MI
    test: two sample t test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean MI, eyes-closed, endogenous, after
    value: 0.0279
    tolerance: 0.0117
  - quantity: mean MI, task-engaged, endogenous, after
    value: -0.031
    tolerance: 0.011
  criterion: Rule R, by M1 to M6. The tests are the two one-sample t tests, eyes-closed positive and
    task-engaged negative, each p < 0.05, and the two-sample t test between states, p < 0.05. Open
    details O1 to O3; the paired test is a variant (O4).
- id: p001-stimulation-after
  statement: In P001 after stimulation, power at the stimulation frequency was increased in the
    task-engaged state but not in the eyes-closed state, a significant difference between states.
  source: Results, paragraph on participant P001; Figure 4B, bottom right
  quote: "stimulation frequency: p = 0.022 ... the peak at the stimulation frequency was increased in
    the task-engaged state (MI = 0.030 ± 0.010; p = 0.002) but not in the eyes-closed state (MI =
    -0.0017 ± 0.010; p = 0.867)."
  statistics:
  - about: task-engaged MI against 0
    test: one sample t test
    p: 0.002
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.867
  - about: eyes-closed against task-engaged MI
    test: two sample t test
    p: 0.022
  expected:
  - quantity: mean MI, task-engaged, 10 Hz, after
    value: 0.030
    tolerance: 0.010
  - quantity: mean MI, eyes-closed, 10 Hz, after
    value: -0.0017
    tolerance: 0.010
  criterion: Rule R, by M1 to M6. The tests are task-engaged MI positive with p < 0.05, eyes-closed MI
    with p >= 0.05, and the two-sample t test between states with p < 0.05. Open details O1 and O3;
    the paired test is a variant (O4).
- id: p005-endogenous-during
  statement: In P005 during stimulation, power at the endogenous frequency was enhanced in the eyes-open
    state but not in the eyes-closed state, a significant difference between states.
  source: Results, paragraph on participant P005; Figure 4B, top left
  quote: "This enhancement was limited to the power at the endogenous frequency both during stimulation
    (eyes-open: MI = 0.034 ± 0.011; p = 0.002; eyes-closed: MI = -0.006 ± 0.016; p = 0.693; one sample
    t tests; difference: p = 0.04; two sample t test)"
  statistics:
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.002
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.693
  - about: eyes-open against eyes-closed MI
    test: two sample t test
    p: 0.04
  expected:
  - quantity: mean MI, eyes-open, endogenous, during
    value: 0.034
    tolerance: 0.011
  - quantity: mean MI, eyes-closed, endogenous, during
    value: -0.006
    tolerance: 0.016
  criterion: Rule R, by M1 to M6. The tests are eyes-open MI positive with p < 0.05, eyes-closed MI with
    p >= 0.05, and the two-sample t test between states with p < 0.05. Open details O1 to O3; the
    paired test is a variant (O4).
- id: p005-endogenous-after
  statement: In P005 after stimulation, power at the endogenous frequency was enhanced in the eyes-open
    state and reduced in the eyes-closed state, a significant difference between states.
  source: Results, paragraph on participant P005; Figure 4B, bottom left
  quote: "after stimulation (eyes-open: MI = 0.035 ± 0.012; p = 0.006; eyes-closed: MI = -0.071 ± 0.016;
    p < 0.001; difference: p < 0.001)."
  statistics:
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.006
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.001
    p_relation: "<"
  - about: eyes-open against eyes-closed MI
    test: two sample t test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean MI, eyes-open, endogenous, after
    value: 0.035
    tolerance: 0.012
  - quantity: mean MI, eyes-closed, endogenous, after
    value: -0.071
    tolerance: 0.016
  criterion: Rule R, by M1 to M6. The tests are eyes-open MI positive and eyes-closed MI negative, each
    with p < 0.05, and the two-sample t test between states with p < 0.05. Open details O1 to O3; the
    paired test is a variant (O4).
- id: p005-stimulation-during
  statement: In P005 during stimulation, power at the stimulation frequency decreased in both the
    eyes-open and the eyes-closed state.
  source: Results, paragraph on participant P005; Figure 4B, top right
  quote: "The power at the stimulation frequency either decreased or did not change both during
    stimulation (eyes-open: MI = -0.023 ± 0.010; p = 0.031; eyes-closed: MI = -0.031 ± 0.015; p =
    0.043)"
  statistics:
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.031
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.043
  expected:
  - quantity: mean MI, eyes-open, 10 Hz, during
    value: -0.023
    tolerance: 0.010
  - quantity: mean MI, eyes-closed, 10 Hz, during
    value: -0.031
    tolerance: 0.015
  criterion: Rule R, by M1 to M6. The tests are the two one-sample t tests, both MIs negative with p <
    0.05. Open details O1 and O3.
- id: p005-stimulation-after
  statement: In P005 after stimulation, power at the stimulation frequency did not change in the
    eyes-open state and decreased in the eyes-closed state.
  source: Results, paragraph on participant P005; Figure 4B, bottom right
  quote: "after stimulation (eyes-open: MI = 0.010 ± 0.001; p = 0.280; eyes-closed: MI = -0.048 ± 0.014;
    p < 0.001)."
  statistics:
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.28
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean MI, eyes-open, 10 Hz, after
    value: 0.010
    tolerance: 0.010
  - quantity: mean MI, eyes-closed, 10 Hz, after
    value: -0.048
    tolerance: 0.014
  criterion: Rule R, by M1 to M6. The tests are eyes-open MI with p >= 0.05 and eyes-closed MI negative
    with p < 0.05. The tolerance of the eyes-open MI is 0.010 and not the printed 0.001, because that
    error cannot give p = 0.280 and Figure 4B draws a bar of about 0.01. Figure 4B marks a
    significant difference between states here, with no p-value in the text; the two-sample t
    test is reported, not judged. Open details O1 and O3.
- id: p008-endogenous-during
  statement: In P008 during stimulation, power at the endogenous frequency increased in both states, with
    no difference between eyes-closed and eyes-open.
  source: Results, paragraph on participant P008; Figure 4B, top left
  quote: "During stimulation, the power increased at the endogenous frequency (eyes-closed state: MI =
    0.046 ± 0.014; p = 0.001; eyes-open state: MI = 0.041 ± 0.010; p < 0.001, one sample t tests;
    difference: p = 0.802; two sample t test)"
  statistics:
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.001
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.001
    p_relation: "<"
  - about: eyes-closed against eyes-open MI
    test: two sample t test
    p: 0.802
  expected:
  - quantity: mean MI, eyes-closed, endogenous, during
    value: 0.046
    tolerance: 0.014
  - quantity: mean MI, eyes-open, endogenous, during
    value: 0.041
    tolerance: 0.010
  criterion: Rule R, by M1 to M6. The tests are the two one-sample t tests, both MIs positive with p <
    0.05, and the two-sample t test between states with p >= 0.05. Open details O1 to O3; the paired
    test is a variant (O4).
- id: p008-stimulation-during
  statement: In P008 during stimulation, power at the stimulation frequency increased in both states,
    with no difference between eyes-closed and eyes-open.
  source: Results, paragraph on participant P008; Figure 4B, top right
  quote: "increased again at the stimulation frequency (eyes-closed state: MI = 0.083 ± 0.017; p < 0.001;
    eyes-open state: MI = 0.061 ± 0.020; p = 0.002; difference: p = 0.397)."
  statistics:
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.001
    p_relation: "<"
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.002
  - about: eyes-closed against eyes-open MI
    test: two sample t test
    p: 0.397
  expected:
  - quantity: mean MI, eyes-closed, 10 Hz, during
    value: 0.083
    tolerance: 0.017
  - quantity: mean MI, eyes-open, 10 Hz, during
    value: 0.061
    tolerance: 0.020
  criterion: Rule R, by M1 to M6. The tests are the two one-sample t tests, both MIs positive with p <
    0.05, and the two-sample t test between states with p >= 0.05. Open details O1 and O3; the paired
    test is a variant (O4).
- id: p008-stimulation-after
  statement: In P008 after stimulation, power at the stimulation frequency was increased in the
    eyes-closed state but not in the eyes-open state, a significant difference between states.
  source: Results, paragraph on participant P008; Figure 4B, bottom right
  quote: "After stimulation, there was only a significant modulation of the power at the stimulation
    frequency, which was state-dependent (eyes-closed state: MI = 0.043 ± 0.015; p = 0.005; eyes-open
    state: MI = -0.014 ± 0.013; p = 0.282, difference p = 0.005)."
  statistics:
  - about: eyes-closed MI against 0
    test: one sample t test
    p: 0.005
  - about: eyes-open MI against 0
    test: one sample t test
    p: 0.282
  - about: eyes-closed against eyes-open MI
    test: two sample t test
    p: 0.005
  expected:
  - quantity: mean MI, eyes-closed, 10 Hz, after
    value: 0.043
    tolerance: 0.015
  - quantity: mean MI, eyes-open, 10 Hz, after
    value: -0.014
    tolerance: 0.013
  criterion: Rule R, by M1 to M6. The tests are eyes-closed MI positive with p < 0.05, eyes-open MI with
    p >= 0.05, and the two-sample t test between states with p < 0.05. Open details O1 and O3; the
    paired test is a variant (O4).
- id: p008-endogenous-after
  statement: In P008 after stimulation, power at the endogenous frequency was not significantly
    modulated.
  source: Results, paragraph on participant P008; Figure 4B, bottom left
  quote: After stimulation, there was only a significant modulation of the power at the stimulation
    frequency
  criterion: A claim of absence, judged by Rule A on the one-sample t tests of the MI at the endogenous
    frequency in each state. The text prints no values for them. Figure 4B marks a significant
    difference between the states here (eyes-closed about -0.02, eyes-open about 0.015, read off the
    figure), which the sentence does not mention, so the two-sample t test is reported and does not
    decide the outcome.
- id: figs5-local-enhancement
  statement: During stimulation, enhancement at 10 Hz was local. The modulation index at the stimulation
    frequency was raised within 20 mm of the stimulation electrodes and unchanged further away.
  source: S5 Fig; Results, last paragraph
  quote: During stimulation, the power at stimulation frequency was enhanced very close to stimulation
    electrodes (<20 mm) while there was no change at longer distances (>20 mm).
  criterion: The MI at 10 Hz during stimulation (M3, M4, with the readings of O3) for every trial and
    electrode pair, against the distance from the stimulating to the recording electrode, pooled over
    the three participants ("across the participants", Results). The paper names no test for this
    figure; the one-sample t test of its Statistics section is used. Reproduced when the mean MI
    below 20 mm is positive with p < 0.05 and the MI above 20 mm has p >= 0.05. Partially reproduced
    when the first holds, the MI above 20 mm is significant, and it is smaller than below 20 mm by a
    two-sample t test at p < 0.05. Pairs at exactly 20 mm are in neither group, as the legend words
    it. Open, the states pooled, which the paper does not say. The readings are (a) both states of each
    participant; (b) eyes-closed only, the one state all three completed. The mean MI per 5 mm bin
    from 10 to 90 mm, as in S5 Fig, is shown. In the figure some bins beyond 20 mm (25, 40 and 45 mm)
    also have error bars above 0, and what the bars are is not said.
E
python tools/claims_check.py claims/alagapan-2016.yaml paper/10.1371-journal.pbio.1002424.txt; grep -n "—\|rather\|–" claims/alagapan-2016.yaml; git status --short; python -c "
import yaml;c=yaml.safe_load(open('claims/alagapan-2016.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/alagapan-2016.yaml`, and it passes the schema and quote checker with 0 problems.

**Text read**
- I read the version of record (PMC4811434): main text, Methods, tables, and the figure and S1 to S5 Fig legends.
- The supplied text drops the displayed equations, and there was no PDF. I read the equations from the Europe PMC version, and viewed Figs 1, 2 and 4 and S1, S3, S4 and S5 on the publisher's site.
- The paper links no code. On Zenodo I read only the title and description, which lists the deposited variables.

**Claims**
- There are 26 claims. All 26 have quotes and criteria, 14 have statistics and 13 have expected values.
- They cover the static model (4), the network model (5), artifact removal (1), P001 (7), P005 (4), P008 (4) and distance (1).

**Details the paper leaves open, with the readings named**

| Open detail | Readings |
|---|---|
| Unit of the t tests (no n given) | trial and electrode pairs; electrodes; trials |
| Endogenous peak | one per participant; one per state; centres of the Fig 4A shading; the printed 7.1 Hz for P001 |
| 3 Hz and 2 Hz bands | total width; half width; the narrower Fig 4A shading |
| P001 peak-frequency search | 5.6 to 11 Hz or 4 to 20 Hz; 7.1 Hz as the median of peaks or the peak of the mean spectrum |
| Static model | fixed strengths, normalisation, strengths of the three states, response function |
| Network model | band for the modulation index; 200 µs pulses at a 1 ms step; number of units (no value given) |
| Artifact removal | segment width read as 10 ms; no detection threshold given |
| S5 Fig | both states pooled or eyes-closed only; no test named, so the paper's one-sample t test is used |

Claims of absence are judged on the first reading only. Where the paper gives no threshold for the models, I turned its wording into comparisons, and the criteria say so.

**Inconsistencies in the paper, recorded in the file**
- **P005 error:** the eyes-open value after stimulation at 10 Hz is printed as 0.010 ± 0.001 with p = 0.280, which cannot both be right. I used a tolerance of 0.010, with the reason given.
- **Test type:** the Fig 4B legend says paired t test, while the text says one- and two-sample tests. The paired test is a variant.
- **P008:** Fig 4B marks an endogenous difference between states after stimulation that the text does not mention.
- **Response function:** the printed formula peaks at 100 ms, but Fig 1B peaks at about 5 ms.
- **P005 trial count:** Table 1 gives 18 stimulations, but its own design implies 16.

**Missing from the paper**
- There are no printed values for P008's endogenous modulation after stimulation.
- The archive description names no raw ECoG, which the artifact claim needs.
- It also does not mention the reduced-model simulations behind S1 Fig, so those two claims need a new simulation.

## End of run

25 turns, 7 minutes, $1.55 at API prices, result: success.
