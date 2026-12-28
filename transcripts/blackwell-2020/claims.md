# blackwell-2020 · claims · run 51832895969

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt; head -30 paper/*.txt | cut -c1-600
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
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.51890.txt",
 "limit": 230,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; head -c 7000 claims/browe-2023.yaml; cat papers/datasets/blackwell-2020.yaml
```

```
total 96
drwxr-xr-x  2 runner runner  4096 Dec 25 19:20 .
drwxr-xr-x 20 runner runner  4096 Dec 25 19:20 ..
-rw-r--r--  1 runner runner 87978 Dec 25 19:20 10.7554-elife.51890.txt
# Claims for Browe, Peng, Nanduri Prabhakar, Garcia and co-authors (2023), eLife 12, e81978,
# "Gasotransmitter modulation of hypoglossal motoneuron activity", on Dryad
# doi:10.5061/dryad.44j0zpchc ("Numerical data from: Gasotransmitter modulation of hypoglossal
# motoneuron activity").
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, from Europe PMC (PMC9977277, open access JATS, flattened to
# text), with the Results, figure legends, Tables 1 and 2, Discussion and Methods. The figure
# supplements (Figure 4, figure supplement 1; Figure 8, figure supplement 1; Figure 9, figure
# supplement 1) are in the text as legends; the paper has no other supplement. The equation of
# the I/O ratio is garbled in the extracted text; its surrounding sentences survive.
#
# Code: the paper links none. Its Methods say statistics were run in Origin 8 Pro or Prism 6 and
# patch clamp analysis in pCLAMP10 (Methods, Statistical analyses; Electrophysiology).
#
[... 86 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.51890.txt",
 "offset": 230,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The Methods and figure-supplement legends are all in the text. The paper's only code is inside the Dryad deposit, which I'm not to open, so I'll fetch just the record's title and abstract.

**Agent calls Bash**

```bash
curl -sS -m 60 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1t61c80' | python3 -I -c "import json,sys; d=json.load(sys.stdin); print(d.get('title')); print(d.get('abstract')); print(d.get('versionNumber'), d.get('publicationDate'))"; git log --oneline | head -3; tail -40 claims/browe-2023.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/gen.py <<'EOF'
import yaml,sys
HEAD='''# Claims for Blackwell, Lesicko, Rao, De Biasi & Geffen (2020), eLife, "Auditory cortex shapes
# sound responses in the inferior colliculus", on Dryad doi:10.5061/dryad.1t61c80.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, from PubMed Central (PMC7062464, JATS XML flattened to text),
# with the Results, figure legends, Discussion, Methods and Table 1. The figure supplements (Figure
# 3, figure supplements 1 and 2; Figure 8, figure supplement 1) are in the text as legends; the
# text names no other supplement. No PDF was supplied, so no figure image was seen: anything drawn
# only in a figure (group sizes, non-significant p-values) is not recorded here. The sparseness
# equation is garbled in the text and is read as given under SPARSENESS below.
#
# Code: the Methods and Data availability say the spike data and code are both in the Dryad record.
# The paper links no other repository. Readers may not open the dataset's files, so the code was
# NOT read. Of the record, only the title, abstract, version number and date were seen. Where a
# detail below is called open, it is open in the paper's text; the deposited code may settle it. If
# it does, the author follows the code (docs/protocol.md, Reader, step 2) and shows the other
# readings as variants.
#
# Data the paper used. Extracellular spikes, single and multi-units pooled, on 32-channel silicon
# probes in the inferior colliculus (IC) or auditory cortex (AC) of head-fixed, passively listening
# mice, with laser over AC through bilateral cannulas (473 nm for ChR2, 532 nm for ArchT, 3 mW).
# Table 1, tone-responsive units (single, multi; awake, anesthetized):
#   Cdh23-ChR2 (direct feedback)   IC 191 (4, 187; 191 awake, 5 mice)
#   Cdh23-ArchT (direct feedback)  IC 205 (24, 181; 205 awake, 4 mice)
#   PV-ChR2    IC 223 (25, 198; 85 awake, 4 mice; 138 anesthetized, 12 mice)  AC 67 (3, 64; 14, 53)
#   PV-ArchT   IC 46 (6, 40; 46 awake, 4 mice)                                AC 59 (3, 56; 59 awake)
#   SST-ChR2   IC 105 (15, 90; 76 awake, 7 mice; 29 anesthetized, 8 mice)     AC 99 (9, 90; 49, 50)
#   SST-ArchT  IC 177 (16, 161; 140 awake, 4 mice; 37 anesthetized, 6 mice)   AC 159 (4, 155; 123, 36)
# Stimuli (Methods):
#   Laser alone, pulses of 1, 5, 25 and 250 ms (Results; not described in the Methods).
#   Clicks: trains of six 50 ms clicks, 50 ms apart, 70 dB SPL, 120 repeats, 450 ms between trains;
#     alternate trains with a 1 s laser starting 250 ms before the train.
#   Tones, feedback cohorts: 50 log-spaced frequencies, 3 to 70 kHz, 70 dB SPL, 50 ms, 450 ms
#     apart, 20 repeats; alternate tones with a 250 ms laser starting 100 ms before, 20 ms before or
#     8 ms after tone onset (laser onsets -100, -20, +8 ms).
#   Tones, PV and SST cohorts: 35 frequencies, 3 to 70 kHz, 8 intensities from 0 to 70 dB SPL, 10
#     repeats; alternate tones with a 250 ms laser at -100 ms.
#   Dynamic random chords (DRC): 20 ms chords, 50 frequencies, 5 to 40 kHz, 40 min in total.
#
# SHARED METHODS, cited by name in the criteria. All are from the Methods unless marked open.
#
# UNITS. For each unit, the 7 frequencies with the highest response (and the 3 highest amplitudes in
#   the PV and SST cohorts). Units whose evoked rate there (75 ms after tone onset) is less than 2
#   standard deviations above the spontaneous rate (50 ms before tone onset) without laser are
#   excluded. Single units and multi-units with < 1% of spikes at < 1 ms intervals are pooled, and
#   awake and anesthetized recordings are pooled. (Unit selection; Electrophysiological recordings)
#   Open: what the standard deviation is over. Readings (a) the spontaneous rate over those trials;
#   (b) the spontaneous rate over time bins of the trial-averaged response. The counts of Table 1
#   show which one the authors used.
# TOP7. Open: which trials rank the frequencies. Readings (a) laser OFF trials, the same 7 then used
#   for ON and OFF; (b) all trials, the same 7 used for both; (c) each condition's own 7.
#   "3 highest amplitudes" is read as the three loudest (50, 60, 70 dB SPL).
# SPONT. Mean rate before tone onset over the TOP7 trials, in a 20 ms window for the feedback
#   cohorts and a 50 ms window for the PV and SST cohorts.
# MAGNITUDE. Mean rate in the 75 ms after tone onset over the TOP7 trials, minus SPONT of the same
#   laser condition.
# OFF. Each laser onset is compared with the OFF trials interleaved with it (Methods, alternating
#   tones; the paper prints a different OFF mean for each onset).
# SPARSENESS. 1 - (sum(FR_i)/n)^2 / (sum(FR_i^2)/n), over the n frequencies, FR_i the tone-evoked
#   rate at frequency i (75 ms after onset). Open: readings (a) FR_i is the rate itself; (b) FR_i is
#   the rate minus the spontaneous rate. For the PV and SST cohorts the amplitudes are also open:
#   (i) the 3 highest, as for the other measures; (ii) all 8.
# SUBSETS. Units with a change of more than 1 standard deviation in MAGNITUDE or SPONT in the -100 ms
#   laser onset trials: magnitude decrease, magnitude increase, spontaneous increase, spontaneous
#   decrease. The -100 ms trials define the subsets for every onset. Open: what the standard
#   deviation is over. Readings (a) the unit's own OFF trials; (b) the ON minus OFF change over
#   all units of the cohort.
# TEST. Paired Wilcoxon signed-rank test over units, two-sided (the default of the standard MATLAB
#   routine the Methods name), laser ON against OFF, p < 0.05, no correction stated. Values are mean
#   +/- standard error over units.
#
# OUTCOMES, for every claim unless its criterion says otherwise.
# EFFECT. Reproduced when, under one reading, each comparison listed in the claim's statistics has
#   p < 0.05 in the stated direction and every expected value is within tolerance. Partially
#   reproduced when the tests and directions hold but a value is out of tolerance, or when they hold
#   for some of the comparisons only. Not reproduced otherwise.
# ABSENCE. Judged on the paper's TEST alone, with reading (a), and (i), of every shared method:
#   reproduced when no listed comparison has p < 0.05, not reproduced when any has. Mean changes are
#   given either way, and the other readings are shown as variants.
# Tolerances are the paper's standard errors where it prints them, otherwise 10% of the value.
'''
C=[]
def P(q,on,os,off,fs,u='Hz'):
    r=[]
    for l,v,s in(('laser ON',on,os),('laser OFF',off,fs)):
        d=dict(quantity=f'{q}, {l}',value=v,tolerance=s if s else round(abs(v)*.1,4))
        if u:d['unit']=u
        r.append(d)
    return r
def V(q,v,u=None,t=None):
    d=dict(quantity=q,value=v,tolerance=t if t else round(abs(v)*.1,5))
    if u:d['unit']=u
    return [d]
W='paired Wilcoxon signed-rank test'
def S(*a,n=None,test=W):
    r=[]
    for ab,p in a:
        d={}
        if ab:d['about']=ab
        d.update(test=test,p=p)
        if n:d['n']=n
        r.append(d)
    return r
def c(id,st,src,q,cr,stats=None,exp=None,dep=None):
    d=dict(id=id,statement=st,source=src,quote=q)
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    d['criterion']=cr
    if dep:d['depends_on']=dep
    C.append(d)
R1='Results, Activating direct cortico-collicular feedback modulates activity in the inferior colliculus'
R2='Results, Modulating inhibitory neuronal activity in AC does not affect collicular sound responses'
nC='191 units, 5 mice (Table 1, Cdh23-ChR2, IC)'

c('fig1d-opsin-expression-ic','Opsin-labelled cortico-collicular fibers and terminals are found across the IC, with the strongest fluorescence in medial portions of the central nucleus and lateral portions of the external nucleus.',
 'Figure 1D legend; '+R1+', paragraph 1',
 'Expression, as measured by fluorescence intensity (bottom), is strongest in medial portions of the central nucleus of the IC and lateral portions of the external nucleus of the IC.',
 'Judged on histology, the fluorescence intensity of the FLEX-opsin-tdTomato label across IC sections. The paper gives no number, no test and no method for the intensity profile. Spike data cannot test it. The Results later say the density of AC projections is higher in dorsal cortex (DCIC) than in central nucleus (CNIC), citing this panel; the legend does not say that.')

LA=('Units as in UNITS. The Methods do not describe the laser-alone recordings, so the windows are open. ON readings (a) the rate during the pulse; (b) the rate in one fixed window from laser onset for all durations, which must be stated. OFF readings (i) an equal window just before laser onset; (ii) an equal window in trials without laser. ')
c('fig2c-chr2-laser-alone-increase','Without sound, activating cortico-collicular neurons with ChR2 raises the mean firing rate of IC units, by a small amount, for laser pulses of 1, 5, 25 and 250 ms.',
 R1+', paragraph 2; Figure 2C, bottom panels',
 'activation of cortico-collicular neurons resulted, on average, in an increase in firing rate of IC neurons. This effect persisted at the 5 ms, 25 ms, and 250 ms laser duration',
 LA+'TEST at each duration, judged as EFFECT. The paper prints no p-value or means for 25 ms although it says the effect persisted there; 25 ms is tested in the same way, and if it alone fails the claim is partially reproduced. The printed 1 ms and 250 ms values are nearly identical, which may be a printing error; it is not corrected here.',
 S(('1 ms pulse',5.3e-4),('5 ms pulse',.0027),('250 ms pulse',.005)),
 P('mean rate, 1 ms pulse',5.6,.6,4.9,.5)+P('mean rate, 5 ms pulse',6.9,.7,4.8,.5)+P('mean rate, 250 ms pulse',5.6,.6,4.8,.5))
KS='one-sample Kolmogorov-Smirnov test against the standard normal distribution'
NORM='Methods, Statistical analyses, say the laser-alone data were normalized by mean and standard deviation and compared with the standard normal distribution by a Kolmogorov-Smirnov test. Open: which mean and standard deviation. Since the paper prints non-zero means of the normalized changes, they are not those of the changes themselves. Readings (a) each unit\'s own laser OFF mean and standard deviation over trials; (b) the mean and standard deviation of the OFF rates over units. Windows as in fig2c-chr2-laser-alone-increase. '
c('fig2c-chr2-change-not-normal','With ChR2 the distribution over IC units of the normalized change in firing (laser ON against OFF, no sound) is not normal at any pulse duration, and its mean lies well above its median.',
 'Figure 2C legend, top panels',
 'These distributions are not normally distributed (Kolmogorov-Smirnov test; 1 ms : p=3.07e-15, mean = 1.1 stdevs, median = 0.21 stdevs; 5 ms : p=4.4e-20',
 NORM+'Judged as EFFECT, the direction being mean above median at each duration.',
 S(('1 ms pulse',3.07e-15),('5 ms pulse',4.4e-20),('25 ms pulse',5.5e-17),('250 ms pulse',3.4e-12),test='Kolmogorov-Smirnov test'),
 sum([V(f'{k} normalized change, {d} ms pulse',v,'standard deviations') for d,m,md in((1,1.1,.21),(5,1.7,.19),(25,1.6,-.021),(250,.58,.101)) for k,v in(('mean',m),('median',md))],[]))
c('fig2d-archt-laser-alone-little-change','Without sound, suppressing cortico-collicular neurons with ArchT changes IC firing very little. The paired tests are significant at 25 and 250 ms, but the mean rates with and without laser are the same to 0.1 Hz.',
 R1+', paragraph 3; Figure 2D, bottom panels',
 'We tested the effect of suppressing AC-IC neurons on firing responses in IC and, surprisingly, we detected little difference in firing in IC neurons',
 LA+'The Figure 2D legend says ChR2; the Results say this is ArchT, which is followed. The claim is of a small change, not of a non-significant one, since the paper prints p < 0.05 at two durations. "Little" is not given a bound. It is read from the paper\'s own numbers as a mean ON minus OFF difference smaller in size than 0.7 Hz, the smallest laser-alone change the paper reports as an effect of ChR2 (Figure 2C, 1 ms). Reproduced when this holds at all four durations and the expected means are within tolerance under one reading; partially reproduced when it holds but a mean is out of tolerance; not reproduced otherwise. TEST results are shown for all four durations and do not decide the outcome.',
 S(('25 ms pulse',.039),('250 ms pulse',.02)),
 P('mean rate, 25 ms pulse',9.5,.7,9.5,.7)+P('mean rate, 250 ms pulse',9.5,.8,9.5,.8))
c('fig2d-archt-change-normal','With ArchT the distributions over IC units of the normalized change in firing (laser ON against OFF, no sound) are normal at all four pulse durations.',
 'Figure 2D legend, top panels','These distributions are normally distributed (Kolmogorov-Smirnov test).',
 NORM+'A claim of absence. Reproduced when the test gives p >= 0.05 at 1, 5, 25 and 250 ms under reading (a), not reproduced when any p < 0.05. The paper prints no p-value.')
CL='Units as in UNITS. Trains with laser against the alternating trains without (Methods, Clicks). '
CLW='The click window is open in the paper. Readings (a) from the first click\'s onset to the last click\'s end (0 to 550 ms); (b) the 50 ms of each click, averaged over the six; (c) the 75 ms after each click\'s onset, the window the Methods use for tones. Each is taken as (i) the rate itself, as the legend\'s "click-evoked firing rate" says, or (ii) minus the spontaneous rate. '
SPW='The window for spontaneous activity in click trials is open. It must lie between laser onset and the first click. Readings (a) all 250 ms of it; (b) the last 50 ms; (c) the last 20 ms, the last two being the Methods\' windows for tones. '
c('fig2e-chr2-click-response-decrease','Activating cortico-collicular feedback with ChR2 slightly decreases the click-evoked firing rate of IC units.',
 R1+', paragraph 4; Figure 2E, left','Activating feedback caused a small decrease in click-evoked response',
 CL+CLW+'TEST, judged as EFFECT.',S((None,.001)),P('click-evoked rate',10.4,1.2,10.7,1.1))
c('fig2e-chr2-click-spontaneous-increase','In the click recordings, activating feedback with ChR2 increases the spontaneous firing rate of IC units.',
 R1+', paragraph 4; Figure 2E, bottom','we observed an overall increase in spontaneous activity ( Figure 2E , bottom; p=0.0031, spont ON = 5 ± 0.87 Hz, spont OFF = 4.3 ± 0.92 Hz)',
 CL+SPW+'TEST, judged as EFFECT.',S((None,.0031)),P('spontaneous rate',5,.87,4.3,.92))
c('fig2f-archt-clicks-no-effect','Suppressing cortico-collicular feedback with ArchT does not change IC responses to clicks or spontaneous activity in the click recordings.',
 R1+', paragraph 5; Figure 2F','By contrast, suppressing cortico-collicular feedback using ArchT had no effect on IC click responses',
 CL+CLW+SPW+'TEST on the click-evoked rate and on the spontaneous rate, judged as ABSENCE with readings (a) and (i). The legend says no change in activity, with axes as in panel E, which include spontaneous activity. The paper prints no p-values.')

TN='UNITS, TOP7, OFF and TEST as in the opening comment. '
c('fig3a-chr2-spontaneous-increase','Activating cortico-collicular feedback with ChR2 increases spontaneous activity of IC units in the tone recordings, for laser onsets 100 ms and 20 ms before the tone.',
 R1+', paragraph 7; Figure 3A, left','We found that activating cortico-collicular feedback using ChR2 increased spontaneous activity of IC neurons',
 TN+'SPONT with the 20 ms window. Judged as EFFECT at -100 and -20 ms. At +8 ms the laser starts after the window, and the paper reports nothing; it is shown only.',
 S(('laser onset -100 ms',.022),('laser onset -20 ms',8.6e-6),n=nC),P('spontaneous rate, -100 ms',4.3,.47,3.6,.38)+P('spontaneous rate, -20 ms',5.6,.63,3.7,.47))
c('fig3a-chr2-magnitude-decrease','Activating feedback with ChR2 decreases the tone-evoked response magnitude of IC units (evoked minus spontaneous rate) at all three laser onsets.',
 R1+', paragraph 7; Figure 3A, right','overall the feedback decreased tone-evoked response magnitude in IC, which we defined as the difference between spontaneous and tone-evoked response, at all laser onsets',
 TN+'MAGNITUDE. Judged as EFFECT at the three onsets.',
 S(('laser onset -100 ms',3.2e-5),('laser onset -20 ms',1.4e-6),('laser onset +8 ms',.0034),n=nC),
 P('response magnitude, -100 ms',14.2,.98,15.5,1.04)+P('response magnitude, -20 ms',11.8,1.08,13.9,1.0)+P('response magnitude, +8 ms',13.03,1.03,13.7,1.03))
c('fig3b-archt-tones-no-effect','Suppressing feedback with ArchT changes neither spontaneous activity nor tone-evoked response magnitude in IC.',
 R1+', paragraph 7; Figure 3B','suppressing the feedback using ArchT had no effect on either spontaneous activity or tone-evoked response magnitude',
 TN+'SPONT (20 ms window) and MAGNITUDE in the Cdh23-ArchT cohort (205 units, Table 1) at the three laser onsets, judged as ABSENCE. The Figure 3B legend says ChR2; the Results say ArchT, which is followed. The paper prints no p-values.')
c('fig3s1-chr2-noise-correlations','Activating feedback with ChR2 has no effect on noise correlations between simultaneously recorded IC units, during tone responses or spontaneous activity.',
 R1+', paragraph 12; Figure 3, figure supplement 1','We found that activating cortico-collicular feedback using ChR2 had no effect on noise correlations during spontaneous activity or tone response',
 'Pairwise Pearson correlation of the spike counts of units recorded together, in the 20 ms before tone onset (spontaneous) and the 75 ms after it (tone response) (Methods, Noise correlation). The paper prints means and no test. TEST over pairs, the paper\'s test unless noted otherwise (Methods, Statistical analyses), is applied, and the claim is judged as ABSENCE on both measures. The size is part of the result, so the means are compared with those expected; when the tests find nothing but a mean is out of tolerance the claim is partially reproduced. Open are (1) how the tone\'s own effect is removed, with readings (a) counts correlated over all trials as the Methods literally say, (b) after subtracting each frequency\'s mean, (c) within frequency, then averaged; and (2) the laser onset, with readings each onset alone or the three pooled. The main reading for the test is (a) at -100 ms, the onset the paper uses to define unit changes; the means may match under any reading. The printed mean change for tones (-0.017) is not the difference of the printed means (-0.012).',
 None,V('mean noise correlation, tone response, laser OFF',.069)+V('mean noise correlation, tone response, laser ON',.057)+V('mean change, tone response',-.017)+V('mean noise correlation, spontaneous, laser OFF',.021)+V('mean noise correlation, spontaneous, laser ON',.012)+V('mean change, spontaneous',-.008))
c('fig3s2-ac-example-units','Recordings in AC show the laser acting on the cortex. An example AC unit has raised spontaneous and tone-evoked activity with ChR2 in the feedback neurons, and another has lowered activity with ArchT.',
 'Figure 3, figure supplement 2; Methods, Electrophysiological recordings','Example unit with increased spontaneous and tone-evoked activity in AC with activation of cortico-collicular feedback using ChR2 in AC averaged across all frequencies. ( B ) Example unit with decreased spontaneous and tone-evoked activity in AC with suppression of cortico-collicular feedback using ArchT in AC averaged across all frequencies.',
 'Two example units, with no number or test. For the AC units of the Cdh23-ChR2 and Cdh23-ArchT mice, rates averaged over all frequencies, before the tone and in the 75 ms after it, laser ON against OFF. Reproduced when the two example units can be identified and change in the stated directions. If they cannot be identified, the finding is not testable as printed, and the number of AC units of each cohort changing in each direction is reported. The paper does not name the units or give their laser onset.')

SB='SPARSENESS, SUBSETS, OFF and TEST as in the opening comment. '
c('fig4a-chr2-sparseness-decrease','Activating feedback with ChR2 decreases frequency selectivity (sparseness) in IC units whose response magnitude falls (laser onsets -20 and +8 ms) or whose spontaneous activity rises (all three onsets).',
 R1+', paragraph 8; Figure 4A','Activation of feedback using ChR2 decreased frequency selectivity in the subsets of IC units that exhibited a decrease in tone-evoked response magnitude or increase in spontaneous activity',
 SB+'Judged as EFFECT on the five comparisons printed. The paper prints nothing for magnitude decrease at -100 ms; it is shown only.',
 S(('magnitude decrease, -20 ms',.00031),('magnitude decrease, +8 ms',.00029),('spontaneous increase, -100 ms',.011),('spontaneous increase, -20 ms',.00018),('spontaneous increase, +8 ms',2.2e-6)),
 P('sparseness, magnitude decrease, -20 ms',.49,.027,.55,.025,None)+P('sparseness, magnitude decrease, +8 ms',.46,.027,.55,.024,None)+P('sparseness, spontaneous increase, -100 ms',.49,.032,.56,.031,None)+P('sparseness, spontaneous increase, -20 ms',.46,.034,.56,.029,None)+P('sparseness, spontaneous increase, +8 ms',.41,.032,.55,.029,None))
c('fig4a-chr2-sparseness-other-units','Activating feedback with ChR2 does not decrease frequency selectivity in IC units whose response magnitude rises or whose spontaneous activity falls.',
 R1+', paragraph 8','but not in units that exhibited an increase in tone-evoked response magnitude or decrease in spontaneous activity',
 SB+'Magnitude increase and spontaneous decrease subsets, each at the three laser onsets. Judged as ABSENCE of a decrease. Not reproduced when any comparison has p < 0.05 with lower sparseness under laser; a significant increase is reported and does not decide. The sentence cites Figure 4B, whose legend is about ArchT; the sentence itself is about ChR2, which is followed. No p-values are printed.')
c('fig4b-archt-sparseness-little-effect','Suppressing feedback with ArchT has little effect on frequency selectivity in IC. Three subsets change significantly at -100 ms, by 0.01 to 0.02 in sparseness.',
 'Figure 4B legend; '+R1+', paragraph 11','Suppressing feedback using ArchT has little effect on frequency selectivity in IC',
 SB+'The claim is of a small change, since the paper prints p < 0.05 for three subsets. The bound is the paper\'s own, "very small (<0.04%) change in sparseness" ('+'Results, paragraph 11). Taken literally as a percentage it contradicts the printed means (0.51 to 0.53 is 3.9%), so it is read as a proportion, 0.04 of the OFF value, which fits all three printed pairs. Reproduced when the mean sparseness of each of the three listed subsets at -100 ms changes by less than 0.04 of its OFF value and the expected means are within tolerance, under one reading; partially reproduced when the changes are that small but a mean is out of tolerance; not reproduced otherwise. All subsets, onsets and TEST results are shown.',
 S(('magnitude decrease, -100 ms',.011),('magnitude increase, -100 ms',.019),('spontaneous increase, -100 ms',.043)),
 P('sparseness, magnitude decrease, -100 ms',.53,.021,.51,.021,None)+P('sparseness, magnitude increase, -100 ms',.48,.021,.49,.021,None)+P('sparseness, spontaneous increase, -100 ms',.46,.029,.45,.029,None))

LOC='Recording sites are split by location, dorsal cortex (DCIC) at < 0.5 mm from the midline and central nucleus (CNIC) at about 1 mm lateral (Methods, Electrophysiological recordings); the authors\' own label of each site is used where there is one. The number of units in each is not in the text. The title of the Figure 5 legend swaps the panels; the panel descriptions and the Results agree and are followed. '
c('fig5a-dcic-spontaneous-increase','In DCIC, activating feedback with ChR2 increases spontaneous activity at laser onsets -100 and -20 ms.',
 R1+', paragraph 9; Figure 5A, left','activation of feedback increased spontaneous activity ( Figure 5A , left; −100 ms : p=0.0204, ON = 3.5 ± 0.5 Hz, OFF = 2.5 ± 0.3 Hz',
 LOC+TN+'SPONT with the 20 ms window. Judged as EFFECT.',S(('laser onset -100 ms',.0204),('laser onset -20 ms',2.8e-7)),P('DCIC spontaneous rate, -100 ms',3.5,.5,2.5,.3)+P('DCIC spontaneous rate, -20 ms',5.2,.7,2.3,.3))
c('fig5a-dcic-magnitude-decrease','In DCIC, activating feedback with ChR2 decreases tone-evoked response magnitude at laser onsets -100 and -20 ms.',
 R1+', paragraph 9; Figure 5A, right','decreased tone-evoked response magnitude ( Figure 5A , right, −100 ms : p=3.3e-6, ON = 14.8 ± 1.4 Hz, OFF = 16.5 ± 1.5 Hz',
 LOC+TN+'MAGNITUDE. Judged as EFFECT. The paper prints nothing for +8 ms; it is shown only.',S(('laser onset -100 ms',3.3e-6),('laser onset -20 ms',6.3e-7)),P('DCIC response magnitude, -100 ms',14.8,1.4,16.5,1.5)+P('DCIC response magnitude, -20 ms',11.8,1.6,14.7,1.4))
c('fig5b-cnic-little-change','In CNIC, activating feedback with ChR2 leaves spontaneous activity and tone-evoked response magnitude nearly unchanged. The one change reported is a small fall in magnitude at +8 ms.',
 'Figure 5B legend; '+R1+', paragraph 9','Little change in spontaneous activity or tone-evoked response magnitude (right; +8 ms: p=0.0027, ON = 13 ± 1.2 Hz, OFF = 13.6 ± 1.2 Hz) for cells in CNIC with activation of cortico-collicular feedback using ChR2.',
 LOC+TN+'SPONT and MAGNITUDE. Two parts. Absence, judged as ABSENCE, of a change in SPONT at -100 and -20 ms and in MAGNITUDE at -100 and -20 ms. Presence, judged as EFFECT, of the decrease in MAGNITUDE at +8 ms. Reproduced when both hold, partially reproduced when the absence part alone holds or a mean is out of tolerance, not reproduced when the absence part fails.',
 S(('response magnitude, laser onset +8 ms',.0027)),P('CNIC response magnitude, +8 ms',13,1.2,13.6,1.2))
c('fig5c-dcic-sparseness-decrease','In DCIC, activating feedback with ChR2 decreases sparseness in units with a magnitude decrease (-20 and +8 ms) and in units with a spontaneous increase (all three onsets).',
 R1+', paragraph 9; Figure 5C','activation of feedback decreased frequency selectivity ( Figure 5C ; mag decrease: −20 ms, p=6.3e-4, sparse ON = 0.46 ± 0.03, sparse OFF = 0.53 ± 0.03',
 LOC+SB+'Judged as EFFECT on the five comparisons printed; magnitude decrease at -100 ms is shown only.',
 S(('magnitude decrease, -20 ms',6.3e-4),('magnitude decrease, +8 ms',4.7e-5),('spontaneous increase, -100 ms',.0044),('spontaneous increase, -20 ms',.00013),('spontaneous increase, +8 ms',5.2e-6)),
 P('DCIC sparseness, magnitude decrease, -20 ms',.46,.03,.53,.03,None)+P('DCIC sparseness, magnitude decrease, +8 ms',.41,.03,.53,.03,None)+P('DCIC sparseness, spontaneous increase, -100 ms',.43,.04,.52,.04,None)+P('DCIC sparseness, spontaneous increase, -20 ms',.39,.04,.53,.04,None)+P('DCIC sparseness, spontaneous increase, +8 ms',.33,.03,.53,.04,None))
c('fig5d-cnic-sparseness-no-effect','In CNIC, activating feedback with ChR2 has no effect on frequency selectivity.',
 'Figure 5D legend; '+R1+', paragraph 9','Activating feedback has no effect on frequency selectivity of cells in CNIC.',
 LOC+SB+'Magnitude decrease and spontaneous increase subsets, those of panel C, at the three laser onsets. Judged as ABSENCE. No p-values are printed.')
c('fig5-matched-rates-below-40hz','The DCIC changes in response magnitude and spontaneous activity, and the CNIC decrease in magnitude at +8 ms, remain significant when only units with a spontaneous rate below 40 Hz without laser are used.',
 R1+', paragraph 9','we repeated the analysis comparing only units with spontaneous activity in the laser OFF condition less than 40 Hz. With these matched firing rates we still observed the same statistically significant effects',
 LOC+TN+'SPONT and MAGNITUDE, units with laser OFF SPONT < 40 Hz. In this sentence "mag decrease" and "spont increase" are read as the two effects of Figure 5A, not as the subsets, because the p-values are those of Figure 5A. Judged on the tests alone. Reproduced when all five have p < 0.05 in the stated direction, partially reproduced when some do. The means are recorded under expected but do not decide the outcome, since several cannot be squared with Figure 5A (DCIC spontaneous OFF at -20 ms is 4.9 Hz here and 2.3 Hz there, with the same p); which match is reported.',
 S(('DCIC magnitude, -100 ms',3.3e-6),('DCIC magnitude, -20 ms',6.3e-7),('DCIC spontaneous rate, -100 ms',.02),('DCIC spontaneous rate, -20 ms',2.8e-7),('CNIC magnitude, +8 ms',.0039)),
 P('DCIC response magnitude, -100 ms',14.8,0,16.6,0)+P('DCIC response magnitude, -20 ms',12.1,0,12.6,0)+P('DCIC spontaneous rate, -100 ms',3.5,0,2.5,0)+P('DCIC spontaneous rate, -20 ms',5.1,0,4.9,0)+P('CNIC response magnitude, +8 ms',11.7,0,12.6,0),
 ['fig5a-dcic-spontaneous-increase','fig5a-dcic-magnitude-decrease','fig5b-cnic-little-change'])

sl=[]
for k,g in(('slope',(('magnitude decrease',(.88,.92,.903)),('spontaneous increase',(.99,1.0,.94)))),('y-intercept',(('magnitude decrease',(.0086,.014,.022)),('spontaneous increase',(.014,.025,.037))))):
    for s,vs in g:
        for o,v in zip(('-100','-20','+8'),vs): sl+=V(f'median {k}, {s}, {o} ms',v)
c('fig6b-linear-fits','In IC units with a magnitude decrease or a spontaneous increase, linear fits of the frequency response with ChR2 activation against that without have median slopes at or below 1 and median y-intercepts above 0.',
 R1+', paragraph 11; Figure 6B','Over the population of IC neurons with decreased tone-evoked response magnitude and/or increased spontaneous activity, the median slopes and y-intercepts of ranked linear fits to frequency responses are less than 1 and above zero, respectively',
 'SUBSETS as in the opening comment. For each unit and laser onset, a linear regression over 50 points, one per frequency, each the mean rate over all repeats (Methods, Linear fits across frequencies), laser OFF on the x axis and ON on the y axis, so that a slope of 1 with a positive intercept is an equal added response (Results, paragraph 11). Open are (1) what "ranked" means, with readings (a) ON and OFF paired by frequency, the ranking only ordering the points, (b) ON and OFF each sorted by rate before pairing; and (2) the scale of the rates, since intercepts of 0.009 to 0.037 suggest normalized rates, with readings (i) both divided by the unit\'s maximum OFF rate, (ii) each divided by its own maximum, (iii) rates in Hz as the Methods say; and (3) the response window, read as the 75 ms after tone onset used elsewhere. The paper reports medians and no test. The text says slopes are less than 1, but one printed median is 1. Reproduced when, under one reading, all six median slopes are at most 1 (to two decimals), all six median intercepts are above 0 and all medians are within tolerance; partially reproduced when the signs hold but a value is out of tolerance; not reproduced otherwise.',None,sl)
c('fig6c-top7-tone-evoked-response','Averaged over the 7 most preferred frequencies, activating feedback with ChR2 changes the tone-evoked response of IC units slightly at laser onsets -100 and +8 ms. The paper calls this a decrease, but its printed means are higher with laser.',
 'Figure 6C legend; '+R1+', paragraphs 7 and 11','Activating feedback slightly decreased tone-evoked response, averaged across 7 most preferred frequencies ( −100 ms: p=0.018, ON = 19.01 ± 1.2 Hz, OFF = 18.5 ± 1.2 Hz; +8 ms: p=0.007, ON = 17.3 ± 1.2 Hz; OFF = 16.9 ± 1.2 Hz)',
 TN+'The rate in the 75 ms after tone onset over the TOP7 trials, without subtracting spontaneous activity. The direction is contradictory in the paper, words against numbers. Readings (a) the words are right and the printed ON and OFF values are exchanged; (b) the numbers are right and the response increases. Figure 3A supports (a), as its magnitude plus spontaneous rate at -100 ms gives 18.5 Hz ON and 19.1 Hz OFF. The units are also open. Readings (i) all units, which those sums fit; (ii) the magnitude decrease and spontaneous increase subsets of panel B. Judged as EFFECT at both onsets, in one direction, with the means compared as that reading assigns them. The outcome says which direction was found; a result under (b) contradicts the paper\'s stated conclusion and the notes must say so.',
 S(('laser onset -100 ms',.018),('laser onset +8 ms',.007)),P('tone-evoked rate as printed, -100 ms',19.01,1.2,18.5,1.2)+P('tone-evoked rate as printed, +8 ms',17.3,1.2,16.9,1.2))
c('fig6d-best-frequency-little-effect','Activating feedback with ChR2 has little effect on the best frequency of IC units. The one significant change is in the spontaneous increase subset at -100 ms.',
 'Figure 6D legend; Discussion, paragraph 2','Activating feedback had little effect on best frequency (spont increase: −100 ms , p=0.022).',
 'Best frequency is the frequency with the maximum response (Methods), taken from the 75 ms after tone onset, for laser ON and OFF. SUBSETS and TEST as in the opening comment. The subsets are those of panel B, magnitude decrease and spontaneous increase, as the legend\'s "spont increase" implies, at the three onsets. The paper reports one of the six comparisons as significant and still concludes little effect. Reproduced when the other five have p >= 0.05, not reproduced when any of them has p < 0.05; the sixth, and the size and direction of the shifts in octaves, are reported and do not decide. All units together are a variant.',
 S(('spontaneous increase, -100 ms',.022)))

ST='STRFs as in the Methods, STRF Analysis. The 250 ms laser ON chunks and the 250 ms laser OFF chunks just before laser onset are each concatenated, the DRC spectrogram is upsampled by nearest neighbor, the spike-triggered average is taken and averaged over the eight stimulus files. Pixels are z-scored against STRFs from scrambled spike trains (Stat4Ci toolbox) and kept when significant in more than 90 of 100 runs. Lobes in ON and OFF match when they overlap by 50% of the smaller lobe. Open, with no reading the text favors, are the upsampling factor, the length of the average before a spike and the Stat4Ci significance level; these must come from the code or be stated as assumptions. '
c('fig7-drc-rate-subsets','During dynamic random chords, activating feedback with ChR2 lowers the mean firing rate of one subset of IC units (N = 56) and raises that of another (N = 47).',
 R1+', paragraph 13','We found that a subset of IC units reduced their mean DRC-evoked firing rates (N = 56), whereas another subset of IC units increased their mean DRC-evoked firing rate when we activated cortico-collicular feedback (N = 47).',
 'Mean rate in the 250 ms laser ON chunks against the 250 ms OFF chunks just before laser onset (Methods, STRF Analysis). The rule for calling a unit increased or decreased is open. Readings (a) the sign of the change in mean rate; (b) a significant change by the paper\'s paired Wilcoxon signed-rank test over chunks, p < 0.05. Whether UNITS applies to the DRC recordings is also open; with and without it are both shown. The Results say the laser came every other second and the Methods every 1 s; the recorded laser times are used. Reproduced when both counts are within tolerance under one reading; partially reproduced when both subsets exist, each at least the size of the paper\'s smaller tolerance bound allows for one of the two counts; not reproduced otherwise.',
 None,V('units with decreased DRC rate',56,'units')+V('units with increased DRC rate',47,'units'))
C[-1]['criterion']=C[-1]['criterion'].replace('partially reproduced when both subsets exist, each at least the size of the paper\'s smaller tolerance bound allows for one of the two counts','partially reproduced when one of the two is')
c('fig7b-lobe-persistence','With feedback activation fewer STRF lobes persist in units whose DRC rate increases (42% of positive and 63% of negative lobes) than in units whose rate decreases (78% and 79%).',
 R1+', paragraph 13; Figure 7B','only 42% of positive lobes, and 63% of negative lobes persisted with the laser ( Figure 7B , left). ... with 78% and 79% of positive and negative lobes persisting, respectively',
 ST+'The denominator is open. Readings (a) lobes present with laser OFF, the plain sense of "persisted"; (b) all lobes present in either condition. Reproduced when all four percentages are within tolerance under one reading; partially reproduced when both percentages are lower in the increased subset but a value is out of tolerance; not reproduced otherwise. The paper reports no test.',
 None,V('positive lobes persisting, rate increased',42,'%')+V('negative lobes persisting, rate increased',63,'%')+V('positive lobes persisting, rate decreased',78,'%')+V('negative lobes persisting, rate decreased',79,'%'),['fig7-drc-rate-subsets'])
PAR='Temporal width, frequency width and size (pixels) of matched lobes, paired by lobe, ON against OFF, with TEST over lobes. How widths are measured is given only by citation (Schneider and Woolley 2010; Shechter and Depireux 2007; Woolley et al. 2006). '
c('fig7c-increased-units-positive-lobes-shrink','In units whose DRC rate increases with feedback activation, the positive STRF lobes that persist become narrower in time and frequency and smaller overall; negative lobes do not change.',
 R1+', paragraph 13; Figure 7C, left','for positive lobes, there was on average a decrease in temporal width (p=0.00098, ON = 0.0303 ± 0.0018 s, OFF = 0.037 ± 0.0023 s), frequency selectivity (p=0.00042, ON = 6.7 ± 1.1 Hz, OFF = 9.6 ± 1.8 Hz) and STRF size (p=0.00036, ON = 46.05 ± 6.9 pixels, OFF = 77.5 ± 12.04 pixels), whereas for negative lobes, we did not detect any changes',
 ST+PAR+'The Results call the second measure frequency selectivity and the legend frequency width; it is the width. Its unit is printed as Hz, which cannot fit chords spaced from 5 to 40 kHz, so the unit is open. Readings (a) frequency bins of the spectrogram; (b) as printed. Size in pixels depends on the upsampling. Two parts. The three decreases in positive lobes, judged as EFFECT, and the lack of change in the same three measures of negative lobes, judged as ABSENCE. Reproduced when both hold; partially reproduced when the three decreases are significant but a mean is out of tolerance or the negative lobes change, or when only some decreases hold; not reproduced otherwise.',
 S(('positive lobes, temporal width',.00098),('positive lobes, frequency width',.00042),('positive lobes, size',.00036)),
 P('temporal width, positive lobes',.0303,.0018,.037,.0023,'s')+P('frequency width, positive lobes',6.7,1.1,9.6,1.8,'Hz as printed')+P('STRF size, positive lobes',46.05,6.9,77.5,12.04,'pixels'),['fig7-drc-rate-subsets','fig7b-lobe-persistence'])
c('fig7c-decreased-units-temporal-width','In units whose DRC rate decreases with feedback activation, the only change in persisting STRF lobes is a small increase in temporal width, for positive and negative lobes.',
 R1+', paragraph 13; Figure 7C, right','For both positive lobes and negative lobes, the only difference was an increase in the temporal width when laser activated cortico-collicular feedback',
 ST+PAR+'Two parts. The increase in temporal width for both kinds of lobe, judged as EFFECT, and no change in frequency width or size for either, judged as ABSENCE. Reproduced when both hold; partially reproduced when at least one temporal width increase is significant but the rest does not all hold; not reproduced otherwise.',
 S(('positive lobes, temporal width',.026),('negative lobes, temporal width',.02)),P('temporal width, positive lobes',.034,.0025,.032,.0025,'s')+P('temporal width, negative lobes',.037,.0028,.032,.0024,'s'),['fig7-drc-rate-subsets','fig7b-lobe-persistence'])

IN='UNITS, TOP7 and TEST as in the opening comment, for the PV and SST tone stimulus with the laser at -100 ms. '
AB='SPONT (50 ms window) and MAGNITUDE, judged as ABSENCE. The paper prints no p-values. '
SPI='SPARSENESS and TEST as in the opening comment, laser at -100 ms. '
SUBQ='The units tested are open in the text. The legend of Figure 8E names a magnitude decrease subset, so the paper\'s test is read as run on each of the four SUBSETS; all units together are a variant. Judged as ABSENCE. No p-values are printed.'
PE='The paper calls these putative excitatory units but gives no rule for finding them. All tone-responsive AC units of the cohort are used, as Table 1 counts them; if the deposit labels putative excitatory units, that label is the second reading. '
def two(k,a,b,n): return S(('spontaneous activity',a),('response magnitude',b),n=n)
c('fig8b-pv-activation-ic-no-effect','Activating PV interneurons in AC has no effect on spontaneous activity or tone-evoked response magnitude in IC.',
 'Figure 8B legend; '+R2+', paragraph 1','Activating PVs had no effect on spontaneous activity or tone-evoked response magnitude in IC.',IN+'PV-ChR2, IC (223 units, Table 1). '+AB)
c('fig8c-pv-activation-ic-sparseness','Activating PV interneurons in AC has no effect on frequency selectivity in IC.',
 'Figure 8C legend; '+R2+', paragraph 1','Activating PVs had no effect on frequency selectivity in IC.','PV-ChR2, IC. '+SPI+SUBQ)
c('fig8d-pv-suppression-ic-no-effect','Suppressing PV interneurons in AC has no effect on spontaneous activity or tone-evoked response magnitude in IC.',
 'Figure 8D legend; '+R2+', paragraph 1','Suppressing PVs had no effect on spontaneous activity or tone-evoked response magnitude in IC.',IN+'PV-ArchT, IC (46 units, Table 1). '+AB)
c('fig8e-pv-suppression-ic-sparseness','Suppressing PV interneurons in AC has only weak effects on frequency selectivity in IC, an increase in sparseness in the units with a magnitude decrease.',
 'Figure 8E legend','Suppressing PVs had weak effects on frequency selectivity in IC (mag decrease: p=0.0068, ON = 0.57 ± 0.092, OFF = 0.5 ± 0.087).',
 'PV-ArchT, IC. '+SPI+'SUBSETS, of which the magnitude decrease subset is judged as EFFECT, an increase in sparseness. The other subsets, for which the legend prints nothing, are shown. The Results summarize the PV panels as no significant effect on frequency selectivity in IC; the legend, which gives the number, is followed.',
 S(('magnitude decrease subset',.0068)),P('sparseness, magnitude decrease',.57,.092,.5,.087,None))
c('fig8f-pv-activation-ac-suppression','Activating PV interneurons decreases spontaneous activity and tone-evoked response magnitude in AC.',
 R2+', paragraph 1; Figure 8F','in AC, activating PVs decreased spontaneous activity and tone-evoked response magnitude',
 IN+'PV-ChR2, AC. SPONT (50 ms window) and MAGNITUDE, judged as EFFECT.',two(0,2.2e-9,8.02e-7,'67 units (Table 1, PV-ChR2, AC)'),P('spontaneous rate',.88,.16,2.7,.34)+P('response magnitude',6.9,1.06,11.5,1.3))
c('fig8g-pv-activation-ac-sparseness','Activating PV interneurons increases frequency selectivity in AC units.',
 'Figure 8G legend; '+R2+', paragraph 1','Activating PVs increased frequency selectivity in putative excitatory units in AC (p=3.3e-12, ON = 0.59 ± 0.022, OFF = 0.42 ± 0.02).',
 'PV-ChR2, AC. '+SPI+PE+'Judged as EFFECT.',S((None,3.3e-12)),P('sparseness',.59,.022,.42,.02,None))
def layer(f,x,dep):
    a,s=('PVs','PV') if x=='pv' else ('SSTs','SST')
    c(f'{f}hk-{x}-all-layers',f'Activating and suppressing {s} interneurons changes the spontaneous activity of putative excitatory units across all layers of AC.',
     f'Figure {f[3]}H and {f[3]}K, legend; '+R2+(', paragraph 2'),f'Activating {a} affected putative excitatory units across all layers of AC. ... Suppressing {a} affected putative excitatory units across all layers of AC.',
     IN+PE+f'SPONT (50 ms window), laser ON minus OFF, per tetrode and in the legend\'s three groups, supragranular (tetrodes 1 to 3), granular (5 and 6) and infragranular (7 to 10), for {s}-ChR2 and {s}-ArchT. The paper reports no number and no test, so what counts as affected is open. Readings (a) the mean change in a group has the direction of the whole population (a decrease with ChR2, an increase with ArchT); (b) the change in a group is also significant by TEST. Reproduced when all six groups pass under (a), partially reproduced when all three groups pass for one opsin only, not reproduced otherwise; (b) is shown beside it. The legend counts 10 tetrodes while the Methods give 32 channels; the site numbering of the recordings is used.',None,None,dep)
layer('fig8','pv',['fig8f-pv-activation-ac-suppression','fig8i-pv-suppression-ac-spontaneous'])
c('fig8i-pv-suppression-ac-spontaneous','Suppressing PV interneurons increases spontaneous activity in AC but does not affect tone-evoked response magnitude.',
 'Figure 8I legend; '+R2+', paragraph 1','Suppressing PVs increased spontaneous activity (p=5.2e-5, ON = 4.08 ± 0.54 Hz, OFF = 3.06 ± 0.55 Hz) but did not affect tone-evoked response magnitude in AC.',
 IN+'PV-ArchT, AC. Two parts. SPONT (50 ms window) judged as EFFECT and MAGNITUDE judged as ABSENCE. Reproduced when both hold, partially reproduced when one does.',S(('spontaneous activity',5.2e-5),n='59 units (Table 1, PV-ArchT, AC)'),P('spontaneous rate',4.08,.54,3.06,.55))
c('fig8j-pv-suppression-ac-sparseness','Suppressing PV interneurons decreases frequency selectivity in AC.',
 'Figure 8J legend; '+R2+', paragraph 1','Suppressing PVs decreased frequency selectivity in AC (p=3.8e-5, ON = 0.34 ± 0.027, OFF = 0.41 ± 0.031).',
 'PV-ArchT, AC, all tone-responsive units. '+SPI+'Judged as EFFECT.',S((None,3.8e-5)),P('sparseness',.34,.027,.41,.031,None))
c('fig8s1-pv-activation-ic-by-state','Activating PV interneurons in AC has no effect on spontaneous activity in IC in either awake or anesthetized recordings.',
 'Figure 8, figure supplement 1, top','Activation of PV interneurons in AC had no effect on spontaneous activity in IC for either awake (N = 57 units, ON = 7.4 ± 1.4 Hz, OFF = 7.2 ± 1.3 Hz) or anesthetized (N = 138, ON = 10.5 ± 0.92 Hz, OFF = 10.6 ± 0.9 Hz) recordings.',
 IN+'PV-ChR2, IC, SPONT (50 ms window), awake and anesthetized units apart. Judged as ABSENCE. When neither test is significant but a mean is out of tolerance the claim is partially reproduced. The legend has 57 awake units and Table 1 has 85, with no reason given; all awake units passing UNITS are used, and if the deposit marks a set of 57 it is shown as the second reading.',
 None,P('IC spontaneous rate, awake',7.4,1.4,7.2,1.3)+P('IC spontaneous rate, anesthetized',10.5,.92,10.6,.9))
c('fig8s1-pv-activation-ac-by-state','Activating PV interneurons decreases spontaneous activity in AC in both awake and anesthetized recordings.',
 'Figure 8, figure supplement 1, bottom','Activation of PV interneurons in AC decreased spontaneous activity in AC for both awake (N = 14, p=8.5e-4, ON = 0.93 ± 0.24 Hz, OFF = 3.3 ± 0.87 Hz) and anesthetized (N = 53, p=2.2e-7, ON = 0.87 ± 0.19, OFF = 2.6 ± 0.36) recordings.',
 IN+'PV-ChR2, AC, SPONT (50 ms window), awake and anesthetized units apart. Judged as EFFECT.',
 S(('awake',8.5e-4),n='14 units')+S(('anesthetized',2.2e-7),n='53 units'),P('AC spontaneous rate, awake',.93,.24,3.3,.87)+P('AC spontaneous rate, anesthetized',.87,.19,2.6,.36))

c('fig9b-sst-activation-ic-no-effect','Activating SST interneurons in AC has no effect on spontaneous activity or tone-evoked response magnitude in IC.',
 'Figure 9B legend; '+R2+', paragraph 2','Activating SSTs had no effect on spontaneous activity or tone-evoked response magnitude in IC.',IN+'SST-ChR2, IC (105 units, Table 1). '+AB)
c('fig9c-sst-activation-ic-sparseness','Activating SST interneurons in AC has no effect on frequency selectivity in IC.',
 'Figure 9C legend; '+R2+', paragraph 2','Activating SSTs had no effect on frequency selectivity in IC.','SST-ChR2, IC. '+SPI+SUBQ)
c('fig9d-sst-suppression-ic-spontaneous','Suppressing SST interneurons in AC slightly increases spontaneous activity in IC but does not affect tone-evoked response magnitude.',
 'Figure 9D legend; '+R2+', paragraph 2','Suppressing SSTs increased spontaneous activity (p=0.029, ON = 6.9 ± 0.66 Hz, OFF = 6.7 ± 0.63 Hz) but did not affect tone-evoked response magnitude in IC.',
 IN+'SST-ArchT, IC. Two parts. SPONT (50 ms window) judged as EFFECT and MAGNITUDE judged as ABSENCE. Reproduced when both hold, partially reproduced when one does.',S(('spontaneous activity',.029),n='177 units (Table 1, SST-ArchT, IC)'),P('spontaneous rate',6.9,.66,6.7,.63))
c('fig9e-sst-suppression-ic-sparseness','Suppressing SST interneurons in AC has no effect on frequency selectivity in IC.',
 'Figure 9E legend; '+R2+', paragraph 2','Suppressing SSTs had no effect on frequency selectivity in IC.','SST-ArchT, IC. '+SPI+SUBQ)
c('fig9f-sst-activation-ac-suppression','Activating SST interneurons decreases spontaneous activity and tone-evoked response magnitude in AC.',
 R2+', paragraph 2; Figure 9F','activating SST interneurons decreased spontaneous activity and tone-evoked response magnitude in AC',
 IN+'SST-ChR2, AC. SPONT (50 ms window) and MAGNITUDE, judged as EFFECT.',two(0,1.4e-12,1.3e-15,'99 units (Table 1, SST-ChR2, AC)'),P('spontaneous rate',.97,.25,2.9,.37)+P('response magnitude',3.3,.59,11.4,1.2))
c('fig9g-sst-activation-ac-sparseness','Activating SST interneurons increases frequency selectivity in AC units.',
 'Figure 9G legend; '+R2+', paragraph 2','Activating SSTs increased frequency selectivity in putative excitatory units in AC (p=1.6e-13, ON = 0.69 ± 0.024, OFF = 0.47 ± 0.019).',
 'SST-ChR2, AC. '+SPI+PE+'Judged as EFFECT.',S((None,1.6e-13)),P('sparseness',.69,.024,.47,.019,None))
layer('fig9','sst',['fig9f-sst-activation-ac-suppression','fig9i-sst-suppression-ac-spontaneous'])
c('fig9i-sst-suppression-ac-spontaneous','Suppressing SST interneurons increases spontaneous activity in AC but does not affect tone-evoked response magnitude.',
 'Figure 9I legend; '+R2+', paragraph 2','Suppressing SSTs increased spontaneous activity (p=8.1e-4, ON = 3.6 ± 0.41 Hz, OFF = 2.2 ± 0.38 Hz) but did not affect tone-evoked response magnitude in AC.',
 IN+'SST-ArchT, AC. Two parts. SPONT (50 ms window) judged as EFFECT and MAGNITUDE judged as ABSENCE. Reproduced when both hold, partially reproduced when one does. The Results say suppressing SSTs "reduced" spontaneous activity, but print the same means, which rise; the legend and the numbers agree and are followed.',S(('spontaneous activity',8.1e-4),n='159 units (Table 1, SST-ArchT, AC)'),P('spontaneous rate',3.6,.41,2.2,.38))
c('fig9j-sst-suppression-ac-sparseness','Suppressing SST interneurons has no effect on frequency selectivity in AC.',
 'Figure 9J legend; '+R2+', paragraph 2','Suppressing SSTs had no effect on frequency selectivity in AC.','SST-ArchT, AC, all tone-responsive units, as in fig8j-pv-suppression-ac-sparseness. '+SPI+'Judged as ABSENCE. No p-value is printed.')

for d in C:
    for k in('statement','criterion','source'): 
        d[k]=d[k].strip(); assert ': ' not in d[k],(d['id'],k)
        assert '—' not in d[k] and 'rather' not in d[k],d['id']
class D(yaml.SafeDumper):
    def ignore_aliases(self,x):return True
    pass
class Q(str):pass
D.add_representer(Q,lambda s,x:s.represent_scalar('tag:yaml.org,2002:str',x,style='>'if': 'in x else None))
for d in C:d['quote']=Q(d['quote'])
open('claims/blackwell-2020.yaml','w').write(HEAD+yaml.dump(dict(schema_version=2,paper='doi:10.7554/elife.51890',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=96))
print(len(C),sum('quote'in d for d in C),sum('statistics'in d for d in C),sum('expected'in d for d in C),sum('criterion'in d for d in C))
EOF
python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/blackwell-2020.yaml paper/10.7554-elife.51890.txt; git status --short; grep -nE '—|rather' claims/blackwell-2020.yaml; sed -n 95,260p claims/blackwell-2020.yaml
awk 'NR>=23&&NR<=106&&length($0)>300&&!/^\(|Effects? of|Opsin expr/{print NR": "substr($0,1,70)}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i -e 's/paragraph 11/paragraph 10/g; s/paragraphs 7 and 11/paragraphs 7 and 10/g; s/paragraph 12/paragraph 11/g; s/paragraph 13/paragraph 12/g' -e "s/assert ': ' not in d\[k\],(d\['id'\],k)/i=d[k].find(': '); assert i<0,(d['id'],k,d[k][max(0,i-60):i+40])/" gen.py && cd - >/dev/null; python3 $TMPDIR/w/gen.py; grep -n 'paragraph 1[0-9]' $TMPDIR/w/gen.py | cut -c1-120
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/gen.py", line 325, in <module>
    d[k]=d[k].strip(); i=d[k].find(': '); assert i<0,(d['id'],k,d[k][max(0,i-60):i+40])
                                                 ^^^
AssertionError: ('fig2c-chr2-change-not-normal', 'criterion', 'ndard normal distribution by a Kolmogorov-Smirnov test. Open: which mean and standard deviation. Sin')
173: R1+', paragraph 11; Figure 3, figure supplement 1','We found that activating cortico-collicular feedback using ChR2
190: 'Figure 4B legend; '+R1+', paragraph 10','Suppressing feedback using ArchT has little effect on frequency selectivi
191: SB+'The claim is of a small change, since the paper prints p < 0.05 for three subsets. The bound is the paper\'s ow
226: R1+', paragraph 10; Figure 6B','Over the population of IC neurons with decreased tone-evoked response magnitude and
227: 'SUBSETS as in the opening comment. For each unit and laser onset, a linear regression over 50 points, one per freq
239: R1+', paragraph 12','We found that a subset of IC units reduced their mean DRC-evoked firing rates (N = 56), wherea
244: R1+', paragraph 12; Figure 7B','only 42% of positive lobes, and 63% of negative lobes persisted with the laser ( Fi
249: R1+', paragraph 12; Figure 7C, left','for positive lobes, there was on average a decrease in temporal width (p=0.00
254: R1+', paragraph 12; Figure 7C, right','For both positive lobes and negative lobes, the only difference was an incre
```

**Agent calls Bash**

```bash
sed -i 's/Kolmogorov-Smirnov test\. Open: which mean and standard deviation\./Kolmogorov-Smirnov test. Which mean and standard deviation is open./' $TMPDIR/w/gen.py; python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/blackwell-2020.yaml paper/10.7554-elife.51890.txt; grep -nE '—|rather' claims/blackwell-2020.yaml; sed -n 95,235p claims/blackwell-2020.yaml; grep -n -A45 'id: fig7-drc\|id: fig6c' claims/blackwell-2020.yaml; awk 'length>100' claims/blackwell-2020.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p.py <<'EOF'
import sys
f=sys.argv[1];s=open(f).read()
i=s.index("NORM='");j=s.index("\n",i)
s=s[:i]+"""NORM='Methods, Statistical analyses, say the laser-alone data were normalized by mean and standard deviation and compared with the standard normal distribution by a Kolmogorov-Smirnov test. Which mean and standard deviation is open. Readings (a) those of the changes over units, the literal sense of the Methods; (b) each unit\\'s own laser OFF mean and standard deviation over trials; (c) those of the OFF rates over units. Under (a) the mean would be 0, so the non-zero means and medians in the Figure 2C legend can only be compared under (b) or (c), while the test may have used any of the three. Windows as in fig2c-chr2-laser-alone-increase. '"""+s[j:]
a="Judged as EFFECT, the direction being mean above median at each duration."
assert a in s
s=s.replace(a,"Judged as EFFECT, the direction being mean above median at each duration, with the test under any one reading and the means and medians under (b) or (c).")
open(f,'w').write(s)
EOF
python3 $TMPDIR/w/p.py $TMPDIR/w/gen.py && python3 $TMPDIR/w/gen.py && python tools/claims_check.py claims/blackwell-2020.yaml paper/10.7554-elife.51890.txt; git diff --stat; ls claims/blackwell-2020.yaml; grep -c 'kind: link' claims/blackwell-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/blackwell-2020.yaml`. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from PubMed Central (PMC7062464): main text, Methods, Table 1 and the figure-supplement legends. The text names no other supplement.
- No PDF was supplied, so I saw no figure images.
- The analysis code is only inside the Dryad deposit. I did not open it, because readers may not look at the dataset's files. From the archive I read only the title, abstract, version number and date.

**Counts**
- There are 49 claims, all with a quote and a criterion.
- 28 claims have statistics (60 p-values), and 32 have expected values.
- One claim (Figure 1D, opsin expression) rests on histology, so spike data cannot test it.

**Details the paper leaves open** (readings are named in the file; the deposited code may settle some)

| Detail | Readings |
|---|---|
| Unit selection, "2 standard deviations" | over trials; over time bins |
| Which trials rank the top 7 frequencies | laser-off trials; all trials; each condition's own |
| Sparseness | raw rate or minus spontaneous rate; 3 loudest or all 8 intensities (PV and SST cohorts) |
| Subsets, "> 1 standard deviation" | the unit's own trials; over all units |
| Laser-alone windows | during the pulse or a fixed window; laser-off rate from before the pulse or from no-laser trials |
| Laser-alone normalization | the changes themselves; each unit's laser-off trials; laser-off rates over units |
| Click windows | three for the response, with or without subtracting spontaneous rate; three for spontaneous rate |
| Noise correlations | three ways of handling the tone's own effect; each laser onset or pooled |
| "Ranked" linear fits | paired by frequency or each sorted; three rate scales |
| Random chord stimulus | how units count as increased or decreased; which lobes form the denominator; the unit of frequency width |
| "Affected" across cortical layers | direction of the mean change; also significant |

These have no reading the text favors, so they must come from the code or be stated as assumptions:
- the upsampling factor for the receptive fields
- the length of the average before a spike
- the pixel significance level

The paper also gives no rule for "putative excitatory" units. The criteria use all tone-responsive cortical units, or the deposit's own label if it has one.

**Contradictions in the paper, noted in the criteria**
- **Figure 6C:** the text says the response decreased, but the printed means rise with laser. Figure 3A suggests the ON and OFF values were swapped. Both directions are named as readings.
- **Figure 9I:** the Results say "reduced", but the legend and the numbers show an increase, which I followed.
- **Figures 2D and 3B:** the legends say ChR2 where the Results say ArchT, which I followed.
- **"Little effect" with p < 0.05 (Figures 2D and 4B):** I judged these by effect size. The 0.7 Hz bound for Figure 2D is my inference from the paper's smallest reported ChR2 effect. For Figure 4B I read "<0.04%" as a proportion.
- **Below-40 Hz analysis:** several printed means disagree with Figure 5A, so only the tests decide that claim.
- **Awake units with PV activation:** the Figure 8 supplement gives 57, and Table 1 gives 85.

**Missing from the paper**
- statistics for the 25 ms ChR2 pulse, although the text says the effect persisted there
- p-values for most of the "no effect" findings
- the number of units in the dorsal cortex, central nucleus and sparseness subsets
- Methods for the laser-alone recordings

## End of run

13 turns, 5 minutes, $1.77 at API prices, result: success.
