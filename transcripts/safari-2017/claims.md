# safari-2017 · claims · run 51917907311

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; cat schemas/claims.schema.json; ls -la paper claims
```

**Agent calls Bash**

```bash
wc paper/*; head -c 28000 paper/*.txt
```

```
<persisted-output>
Output too large (59.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9d12020-4563-49c3-bae9-60f8e5be0805/tool-results/b5t6a3yx9.txt

Preview (first 2KB):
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
[... 31 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 59,125p docs/protocol.md
```

```
### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 125,198p docs/protocol.md
```

```
treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
     when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
[... 53 more lines not kept]
```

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

**Agent calls Bash**

```bash
tail -c +27700 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +49700 paper/*.txt; ls targets* registry* 2>/dev/null | head; grep -rl 6739514 . --include=* 2>/dev/null | grep -v '^./.git/' | head; which pdftotext; pdftotext -layout paper/*.pdf $TMPDIR/s.txt && cat $TMPDIR/s.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^Whole-cell current-clamp recordings/,/^## Author Contrib/p' paper/*.txt; grep -n -i 'code avail\|data avail\|github\|matlab\|igor\|clampfit' paper/*.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/safari-2017.yaml papers/match/figshare-6739514.yaml; grep -n -A15 6739514 targets/figshare.json papers/manifest.yaml | cut -c1-2500; ls claims | head -5; grep -L '^dataset:' claims/*.yaml | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-017-12958-4
title: Parvalbumin-expressing interneurons can act solo while somatostatin-expressing interneurons act
  in chorus in most cases on cortical pyramidal cells
datasets:
- archive: figshare
  id: '6739514'
  relation: primary
# Whether each paper Figshare:6739514 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: figshare
  id: '6739514'
date: '2026-12-26'
papers:
- doi: 10.1038/s41598-017-12958-4
  relation: given
  checks:
    text: true
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import fitz" ; python3 -c "import pypdf"; which pdftoppm mutool; ls ~/.cache 2>/dev/null
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
claude
claude-cli-nodejs
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-017-12958-4.supp.pdf",
 "pages": "3-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement's S2e/f numbers exist only in the figure, so I'm checking whether its images can be extracted.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/im; cat > $TMPDIR/x.py <<'E'
import re,zlib,sys
d=open(sys.argv[1],'rb').read(); o=sys.argv[2]
for m in re.finditer(rb'(\d+) 0 obj(.{0,1500}?)stream\r?\n',d,re.S):
    h=m[2]
    if b'/Image' not in h: continue
    e=d.find(b'endstream',m.end()); s=d[m.end():e]
    print(m[1],re.sub(rb'\s+',b' ',h)[:300],len(s))
    if b'DCTDecode' in h:
        if b'Flate' in h: s=zlib.decompress(s)
        open(f'{o}/{m[1].decode()}.jpg','wb').write(s)
    elif b'FlateDecode' in h:
        w=int(re.search(rb'/Width (\d+)',h)[1]);H=int(re.search(rb'/Height (\d+)',h)[1])
        try: r=zlib.decompress(s)
        except Exception as x: print(x);continue
        print('raw',w,H,len(r),len(r)/w/H)
E
python3 -I $TMPDIR/x.py paper/*.pdf $TMPDIR/im; ls -la $TMPDIR/im; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s/h=m\[2\]/h=m[2][m[2].rfind(b' obj')+1:]/; s/if b'\/Image' not in h/if b'\/Subtype\/Image' not in h/" x.py && cd - >/dev/null; sed -i 's/(.{0,1500}?)stream/((?:(?!endobj).){0,1500}?)stream/' $TMPDIR/x.py; python3 -I $TMPDIR/x.py paper/*.pdf $TMPDIR/im; ls -la $TMPDIR/im; python3 -c "import PIL"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/17.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/28.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/14.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
HEAD = """# Claims for Safari, Mirnajafi-Zadeh, Hioki & Tsumoto (2017), Scientific Reports 7,
# doi:10.1038/s41598-017-12958-4.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (pilot-20), Reader, steps 1 to 4.
#
# Text read: the version of record, full text with Methods and figure legends (PubMed Central
# JATS XML, PMC5630625), and its supplement (Supplementary Figures S1 to S5, text and the images
# of S1, S2 and S4 in the PDF). The main figures were not available as images, so nothing here is
# read from them beyond their legends.
#
# Code: the paper links none. The Methods name custom LabView acquisition, MATLAB (in vivo) and
# Igor 4.01 (slices), with no repository. No criterion below rests on code.
#
# Before writing, the reader also saw the registry's record that matched this paper to
# FIGSHARE:6739514 and quotes the archive's description (whole-cell recordings in vivo, mV, 20
# kHz), and one file name (Demo.zip) in the registry's listing. No data file was opened. The claims cover the
# paper's findings whether or not that dataset can test them.
#
# Data the paper used, as it reports them:
# - Mice of either sex: PV-ChR2-YFP, SOM-ChR2-YFP and VGAT-ChR2-YFP. In vivo at P45-70 under
#   urethane, primary visual cortex of the left hemisphere; slices (300 um, coronal, visual
#   cortex) at P25-35 from PV-ChR2-YFP and SOM-ChR2-YFP mice, recorded at 23-25 C with APV and
#   CNQX in the bath.
# - Paired whole-cell recordings in layer 2/3 of a YFP-positive interneuron (current clamp) and a
#   nearby pyramidal (Pyr) cell. IPSCs in voltage clamp at 0 mV with a Cs-based solution;
#   membrane potentials and spikes in current clamp with a K-gluconate solution. In vivo sampled
#   at 20 kHz, slices digitized at 10 kHz, both filtered at 2-5 kHz.
# - Unitary IPSCs (uIPSC): single interneuron spikes evoked by current steps (below 250 pA, 5 ms).
#   In vivo 8 PV-Pyr and 8 SOM-Pyr pairs; slices 15 PV-Pyr and 13 SOM-Pyr pairs.
# - Population IPSCs (pIPSC): 1 ms, 473 nm light. In vivo 12 PV, 11 SOM and 13 VGAT mouse Pyr
#   cells (18 mW/mm2, about 200 x 200 x 400 um); slices 15 PV and 13 SOM (LED, 20 mW/mm2).
# - Visual responses in vivo, current clamp: square-wave gratings moving in 12 directions (30
#   degree steps; 0.05 cycle/degree, 10-20 degree/s), 2 s before, 2 s during, 2 s after, 4-6 times
#   in shuffled order, before, during and after the interneuron was suppressed or activated by
#   injected current. 18 mice (4 PV-, 3 VGAT-, 11 SOM-ChR2-YFP) gave 18 pairs, namely 3 PV/FS and
#   5 SOM suppressed, 4 PV/FS and 6 SOM activated. Fast-spiking (FS) cells of VGAT-ChR2-YFP mice
#   are counted with PV cells.
#
# Exclusions the paper states, which apply to every claim. In vivo, series resistance above 25
# MOhm or changing by more than 20%. Slices, resting potential more positive than -50 mV, series
# resistance above 25 MOhm, or a 20% change in any of these.
#
# Tolerances are the paper's SEM where it gives one, otherwise 10% of the value; any other is
# explained in the criterion.
#
# Inconsistencies in the paper, kept as printed:
# - The Discussion says the slice pIPSCs of PV and SOM connections did not differ significantly,
#   but the slice means and SEMs in the Results are far apart for amplitude, rising slope and
#   charge (see fig5-pipsc-not-different).
# - The Methods give in vivo light as 1 ms pulses at 10 Hz for 2 s; Figure S1 shows pairs of pulses
#   500 ms apart at 0.16 Hz.
# - Trials per direction are 4-6 in the Methods and 15 responses per orientation in Figure 7c.
# - The mean charge for all GABAergic neurons is 87.4 pC in the Results and 87.5 pC in Figure S4.
# - Resting potentials are printed without a minus sign (70.2 and 66.6 mV).
"""
C=[]
def add(**k): C.append(k)
def ex(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
def st(p,n=None,about=None,test='unpaired t-test'):
    d={}
    if about: d['about']=about
    d.update(test=test,p=p,p_relation='<')
    if n: d['n']=n
    return d

MEAS={
'peak amplitude':'peak amplitude is measured from the baseline to the peak',
'rising slope':'rising slope is the slope of a line fitted from 10 to 90% of the rise after onset',
'decay tau':'decay tau comes from a single exponential fitted to the decay phase',
'total charge':'total charge is the integral of the current until the trace is completely back at baseline'}
OPEN={
'peak amplitude':'The baseline window is open; a short window just before the stimulus is a standard choice.',
'rising slope':'How the onset is detected is open; a line fitted by least squares to the samples between 10 and 90% of the peak is a standard choice.',
'decay tau':'The limits of the decay fit are open. The readings are (a) from the peak until the current is back at baseline and (b) from 90 to 10% of the peak on the falling phase; both are run.',
'total charge':'How the return to baseline is judged is open. The readings are (a) the first return of the averaged trace to the baseline mean and (b) its return to within the baseline noise (2 SD); both are run.'}
RULE='Where readings give different outcomes, the author adopts the one the paper best supports as an assumption.'
def crit(m,kind,p,d,npv,nsom,extra=''):
    s=''
    if kind=='u':
        s+=f'As in Methods, Recordings of uIPSCs, on the average of 15 to 30 consecutive responses to single presynaptic spikes, {MEAS[m]}. '
    else:
        s+=f'The Methods define the measures for uIPSCs only; the paper reports the same four for pIPSCs, so the same definition is used ({MEAS[m]}; Methods, Recordings of uIPSCs). '
    s+=OPEN[m]+' '
    if kind=='pv':
        s+=PULSE+' '
    if d:
        s+=(f'One value per Pyr cell, PV against SOM connections by unpaired t-test (figure legend). Reproduced when both means are within tolerance, the {d} group is higher and p < {p}; partially reproduced when the direction and p < 0.05 hold but a mean is outside its tolerance or p is not below {p}; not reproduced otherwise. ')
    s+=extra
    if m in('decay tau','total charge') or kind=='pv': s+=RULE
    return s.strip()
PULSE='Which light pulse is measured is open, as the Methods describe trains (10 Hz for 2 s) and Figure S1 pairs 500 ms apart. The readings are (a) the first pulse of each train or pair and (b) every pulse; the number of sweeps averaged is not given, and all are used.'

SEC1='Results, Difference in IPSCs between PV → Pyr and SOM → Pyr cell connections in vivo'
SEC2='Results, Activation of interneurons in a large area of the cortex in slice preparations'
SEC3='Results, Activation/suppression of single PV neurons modifies visual responses of Pyr cells'
SEC4='Results, No significant effect of changes in membrane potentials of interneurons on neighboring interneurons'

# ---- Fig 1
q1a='The mean peak amplitude of uIPSCs of 8 PV → Pyr cell pairs was 67.5 ± 7.0 (SEM) pA while that of another 8 SOM → Pyr cell pairs was 19.2 ± 4.0 pA'
q1b='The mean rising slope, decay tau and total charge of uIPSCs of the 8 PV → Pyr cell pairs were 18.5 ± 2.3 pA/ms, 24.1 ± 3.5 ms and 2.0 ± 0.1 pC, respectively while those of the 8 SOM → Pyr cell pairs were 1.4 ± 0.3 pA/ms, 54.5 ± 4.2 ms and 0.9 ± 0.2 pC'
n1='8 PV-Pyr and 8 SOM-Pyr pairs'
def u(id,m,pan,pv,pvt,so,sot,unit,q,n,p,sec,where,fig,extra=''):
    hi='PV' if pv>so else 'SOM'
    word={'peak amplitude':'a larger peak amplitude','rising slope':'a steeper rising slope','decay tau':'a faster decay','total charge':'a larger total charge'}[m]
    add(id=id,statement=f'{where}, uIPSCs evoked in Pyr cells by single PV neurons have {word} than those evoked by single SOM neurons (mean {pv} against {so} {unit}).',
        source=f'{sec}; Figure {fig}{pan}',quote=q,statistics=[st(p,n)],
        expected=[ex(f'mean uIPSC {m}, PV to Pyr',pv,pvt,unit),ex(f'mean uIPSC {m}, SOM to Pyr',so,sot,unit)],
        criterion=crit(m,'u',p,hi,0,0,extra))
s=SEC1+', paragraph 1'
u('fig1c-uipsc-amplitude-in-vivo','peak amplitude','c',67.5,7.0,19.2,4.0,'pA',q1a,n1,.001,s,'In vivo',1)
u('fig1d-uipsc-slope-in-vivo','rising slope','d',18.5,2.3,1.4,.3,'pA/ms',q1b,n1,.001,s,'In vivo',1)
u('fig1e-uipsc-decay-in-vivo','decay tau','e',24.1,3.5,54.5,4.2,'ms',q1b,n1,.001,s,'In vivo',1)
u('fig1f-uipsc-charge-in-vivo','total charge','f',2.0,.1,.9,.2,'pC',q1b,n1,.001,s,'In vivo',1)

def examples(id,where,sec,figs,q,vals):
    e=[]
    for cell,kind,v in vals:
        for (m,un),x in zip([('peak amplitude','pA'),('rising slope','pA/ms'),('decay tau','ms'),('total charge','pC')],v):
            e.append(ex(f'{m}, {kind} of the example {cell} to Pyr connection',x,round(x*.1,3),un))
    add(id=id,statement=f'In the example pairs {where}, a single PV neuron evokes a large, fast uIPSC and a single SOM neuron a very small one, while light on the whole population evokes a huge pIPSC in the same Pyr cells.',
        source=f'{sec}; {figs}',quote=q,expected=e,
        criterion='The values are those of the two example Pyr cells in the figure panels, measured as Methods, Recordings of uIPSCs, defines the four parameters. Tolerance is 10% of each value, as no spread is given for one cell. The paper gives no identifier for the cells, so they can be tested only if the data name them or a recording is matched to the panels. Reproduced when all sixteen values are within tolerance; partially reproduced when at least eight are and the uIPSC of the SOM pair is smaller than that of the PV pair; not reproduced otherwise.')
examples('fig1ab-2ab-example-pairs-in-vivo','in vivo',SEC1+', paragraphs 1 and 3','Figures 1a, 1b, 2a and 2b',
 'The peak amplitude, the rising slope, the decay tau and the total charge of currents were 84 pA, 27 pA/ms, 25 ms and 1.9 pC, respectively. On the other hand, action potentials of SOM interneurons induced very small uIPSCs in postsynaptic Pyr cells. In the pair shown in Fig. 1b the values were 14 pA, 0.6 pA/ms, 49.4 ms and 0.6 pC, respectively ... the peak amplitude, the rising slope, decay tau and total charge of the pIPSCs was 636 pA, 102 pA/ms, 42 ms and 31 pC, respectively ... the peak amplitude, rising slope, decay tau and total charge of currents were 520 pA, 67 pA/ms, 101 ms and 55 pC, respectively',
 [('PV','uIPSC',(84,27,25,1.9)),('SOM','uIPSC',(14,.6,49.4,.6)),('PV','pIPSC',(636,102,42,31)),('SOM','pIPSC',(520,67,101,55))])

# ---- S1, S2
add(id='figs1-light-selective-spikes',
 statement='A 1 ms blue laser pulse evokes phase-locked single spikes in every ChR2-expressing PV and SOM neuron tested (12 and 11) and none in ChR2-negative neurons (8 PV-negative, 7 SOM-negative and 11 GAD-positive ChR2-negative cells).',
 source=SEC1+', paragraph 2; Supplementary Figure S1',
 quote='phase-locked single action potentials were evoked by each emission in all of the 12 PV and 11 SOM neurons tested ... none of the 8 PV- or 7 SOM-negative neurons that were presumed to be interneurons on the basis of their soma shape generated action potentials in response to blue laser. Also we confirmed that none of the 11 GAD-positive but ChR2-negative cells showed action potentials to photoactivation',
 expected=[ex('PV neurons with a single spike to every pulse, of 12',12,0,'neurons'),ex('SOM neurons with a single spike to every pulse, of 11',11,0,'neurons'),ex('ChR2-negative cells with a light-evoked spike, of 26',0,0,'neurons')],
 criterion='Per neuron, spikes after each 1 ms pulse at 18 mW/mm2, the intensity the paper found optimal (Results, paragraph 2). A ChR2 neuron counts when each pulse evokes exactly one spike. The counts are "all" and "none", so the tolerance is zero. The spike threshold is open and is a standard choice, as spikes are far above it. The window after the pulse is also open; 10 ms is a standard choice, since the latencies in Figure S1l are all below 2 ms. Reproduced when every ChR2 neuron follows every pulse and no ChR2-negative cell spikes; partially reproduced when only one of the two holds.')
add(id='figs1l-light-spike-latency',
 statement='The spike latency from the onset of the laser pulse is short and shows no notable jitter, with means of 1.24 ms in PV and 1.58 ms in SOM neurons.',
 source='Supplementary Figure S1h, S1j and S1l; '+SEC1+', paragraph 2',
 quote='Latencies of 12 PV and 11 SOM neurons from the onset of laser pulse to the peak of action potentials. The means ± SEM are 1.24 ± 0.03 and 1.58 ± 0.03 ms for PV and SOM neurons, respectively',
 expected=[ex('mean latency, PV neurons',1.24,.03,'ms'),ex('mean latency, SOM neurons',1.58,.03,'ms')],
 criterion='Latency is the time from the onset of the laser pulse to the peak of the spike (Figure S1l legend), averaged over pulses for each neuron and then over 12 PV and 11 SOM neurons. The paper gives no measure or threshold for jitter, so the standard deviation of latency within each neuron is reported and does not decide the outcome. Whether both pulses of a pair are used is open; the readings are (a) all pulses and (b) the first of each pair. Reproduced when both means are within tolerance under either reading; partially reproduced when one is.')
add(id='figs2ef-chr2-expression-specific',
 statement='ChR2-YFP is expressed in almost all PV or SOM neurons of the respective mouse line and in almost no other cells.',
 source='Supplementary Figure S2e and S2f; Discussion, paragraph 6',
 quote='96–97% of ChR2-YFP expressing interneurons were immunoreactive for SOM, as shown in Supplementary Fig. S2',
 expected=[ex('YFP-positive cells that are PV-positive',98.1,.7,'%'),ex('PV-positive cells that are YFP-positive',96.1,.7,'%'),ex('YFP-positive cells that are SOM-positive',97.0,.9,'%'),ex('SOM-positive cells that are YFP-positive',95.9,1.2,'%')],
 criterion='The percentages are printed in the bars of Figure S2e and S2f, with counts 1425/1452, 1425/1482, 1146/1182 and 1146/1196. Neurons are counted across cortical layers in double-stained sections (Methods, Double immunofluorescence staining), 9 sections of three mice per line (Figure S2 legend). Whether the mean and SEM are over sections or mice is open; the readings are (a) sections, (b) mice and (c) the pooled counts. Reproduced when all four percentages are within tolerance under one reading; partially reproduced when two or three are.')

# ---- Fig 2
q2='the mean peak amplitude and rising slope of pIPSCs of the 11 SOM → Pyr connections (706 ± 65 pA and 102.6 ± 9.8 pA/ms, respectively) were not significantly different from those of the 12 PV → Pyr connections (632 ± 28 pA and 97.4 ± 7.3 pA/ms, respectively)'
s=SEC1+', paragraph 3; Figure 2'
def absn(m): return crit(m,'pv',.05,None,0,0,'One value per Pyr cell, 12 PV and 11 SOM connections, by unpaired t-test (Figure 2 legend) at 0.05, the weakest level the paper marks. A claim of absence, so it is reproduced when p is 0.05 or more and not reproduced when p < 0.05. The two means and their difference are reported either way, and whether they are within tolerance. ')
add(id='fig2c-pipsc-amplitude-in-vivo',statement='In vivo, the peak amplitude of pIPSCs evoked by light does not differ significantly between SOM and PV connections (mean 706 against 632 pA).',source=s+'c',quote=q2,
 expected=[ex('mean pIPSC peak amplitude, PV to Pyr',632,28,'pA'),ex('mean pIPSC peak amplitude, SOM to Pyr',706,65,'pA')],criterion=absn('peak amplitude'))
add(id='fig2d-pipsc-slope-in-vivo',statement='In vivo, the rising slope of pIPSCs evoked by light does not differ significantly between SOM and PV connections (mean 102.6 against 97.4 pA/ms).',source=s+'d',quote=q2,
 expected=[ex('mean pIPSC rising slope, PV to Pyr',97.4,7.3,'pA/ms'),ex('mean pIPSC rising slope, SOM to Pyr',102.6,9.8,'pA/ms')],criterion=absn('rising slope'))
n2='12 PV-Pyr and 11 SOM-Pyr connections'
add(id='fig2e-pipsc-decay-in-vivo',statement='In vivo, pIPSCs decay more slowly in SOM than in PV connections (mean decay tau 68.0 against 35.9 ms).',source=s+'e',
 quote='The mean decay tau of the pIPSCs of SOM → Pyr connections (68.0 ± 7.4 ms) was significantly ( p < 0.01, unpaired t -test) longer than that of the PV → Pyr connections (35.9 ± 2.7 ms)',
 statistics=[st(.01,n2)],expected=[ex('mean pIPSC decay tau, PV to Pyr',35.9,2.7,'ms'),ex('mean pIPSC decay tau, SOM to Pyr',68.0,7.4,'ms')],criterion=crit('decay tau','pv',.01,'SOM',0,0))
add(id='fig2f-pipsc-charge-in-vivo',statement='In vivo, pIPSCs carry more total charge in SOM than in PV connections (mean 53.1 against 30.9 pC).',source=s+'f',
 quote='the total charge of currents of the SOM → Pyr connections (53.1 ± 8.3 pC) was significantly ( p < 0.05, unpaired t -test) larger than that of the PV → Pyr connections (30.9 ± 2.3 pC)',
 statistics=[st(.05,n2)],expected=[ex('mean pIPSC total charge, PV to Pyr',30.9,2.3,'pC'),ex('mean pIPSC total charge, SOM to Pyr',53.1,8.3,'pC')],criterion=crit('total charge','pv',.05,'SOM',0,0))
add(id='pipsc-saturated',statement='The pIPSCs evoked in vivo are saturated, as light at about 60% of the maximal intensity evokes 95 to 100% of the maximal response in the 14 cells tested.',
 source=SEC1+', paragraph 3',quote='These pIPSCs seemed to be saturated because blue light at the slightly weaker intensity (until about 60% of the maximal) generated almost the same size of responses (around 95–100% of the maximal response) in 14 cells tested',
 expected=ex('pIPSC at about 60% of maximal light intensity, as a share of the maximal response',97.75,12.25,'%'),
 criterion='The tolerance is the reported range, 95 to 100%, widened by 10% of each bound (85.5 to 110%). The measure of response size is open; the readings are (a) peak amplitude and (b) total charge, the two sizes the paper reports for pIPSCs. Whether the range is over cells or of the mean is also open. Reproduced when, under one size measure, the mean over cells is within the widened range; the share of cells within it is reported too.')
add(id='figs3-ttx-blocks-pipsc',statement='Tetrodotoxin at 1 µM abolishes light-evoked pIPSCs in slices (mean peak amplitude 667 pA before and 5.75 pA after, 8 Pyr cells).',
 source='Supplementary Figure S3b; '+SEC1+', paragraph 3',
 quote='Peak amplitude of IPSCs of 8 Pyr cells before (control) and after the application of TTX (+TTX). The means ± SEM are 667 ± 33 and 5.75 ± 0.7 pA for Control and +TTX conditions, respectively',
 expected=[ex('mean pIPSC peak amplitude, control',667,33,'pA'),ex('mean pIPSC peak amplitude, with TTX',5.75,.7,'pA')],
 criterion='Peak amplitude from baseline (Methods, Recordings of uIPSCs) of the pIPSC to a 1 ms light pulse, per cell, before and after TTX. The paper reports no test. How a peak is taken once the response is gone is open; the readings are (a) the largest value after the pulse and (b) the value at the time of the control peak. Reproduced when both means are within tolerance under either reading; partially reproduced when the control mean is within tolerance and the TTX mean is below the 10 pA amplitude the paper says it could measure reliably (Discussion, paragraph 1).')

# ---- ratios
def ratio(id,fig,s,where,q,n,pv,pt,so,sot,dep,extra):
    add(id=id,statement=f'{where}, the ratio of pIPSC to uIPSC charge, an estimate of how many interneurons converge on a Pyr cell, is about 14 for PV neurons and several times larger for SOM neurons (mean {pv} against {so}).',
     source=s,quote=q,statistics=[st(.01,n)],depends_on=dep,
     expected=[ex('mean pIPSQ/uIPSQ, PV to Pyr',pv,pt),ex('mean pIPSQ/uIPSQ, SOM to Pyr',so,sot)],
     criterion='For each Pyr cell with both recordings, the total charge of its pIPSC divided by that of its uIPSC (Results, paragraph introducing the ratio), each the integral until the current is back at baseline (Methods, Recordings of uIPSCs), under the readings of the charge claims this one depends on. PV against SOM connections by unpaired t-test (figure legend). Reproduced when both means are within tolerance and the SOM ratio is higher at p < 0.01; partially reproduced when the SOM ratio is higher at p < 0.05 but a mean is outside its tolerance or p is not below 0.01; not reproduced otherwise. '+extra+' '+RULE)
ratio('fig3-charge-ratio-in-vivo',3,SEC1+', paragraph 4; Figure 3','In vivo',
 'The values of the 8 PV → Pyr connections were densely distributed near the mean of 14.2 ± 1.8, while those of the 8 SOM → Pyr connections were distributed in a scattered manner from 29 to 122 with the mean of 63.8 ± 11.4',n1,14.2,1.8,63.8,11.4,['fig1f-uipsc-charge-in-vivo','fig2f-pipsc-charge-in-vivo'],
 'The range of the SOM ratios (29 to 122 in the paper) is reported.')
add(id='figs4-pv-som-most-inhibition',statement='Light on all GABAergic neurons evokes pIPSCs whose mean charge is close to the sum of the PV and SOM means (87.4 against 84.0 pC, 96%), which suggests that other interneurons contribute little.',
 source=SEC1+', paragraph 5; Supplementary Figure S4',
 quote='The mean total charge of pIPSCs evoked by the activation of all GABAergic neurons was 87.4 ± 5.0 pC. The sum of the mean values of the PV- and SOM neuron-induced pIPSCs (53.1 + 30.9 = 84.0 pC) was 96% of that value',
 depends_on=['fig2f-pipsc-charge-in-vivo'],
 expected=[ex('mean pIPSC total charge, all GABAergic neurons (VGAT-ChR2-YFP mice)',87.4,5.0,'pC'),ex('sum of the PV and SOM mean charges over the mean for all GABAergic neurons',96,9.6,'%')],
 criterion='Mean total charge of pIPSCs over the 13 Pyr cells of VGAT-ChR2-YFP mice (Figure S4 legend), measured as in fig2f-pipsc-charge-in-vivo and under the same readings, and the sum of that claim\'s two means divided by it. Reproduced when both values are within tolerance; partially reproduced when one is. The supplement prints 87.5 pC for the same mean, which is inside the tolerance. '+RULE)

# ---- Fig 4-6
q4='The mean values of the peak amplitudes, rising slope, decay tau and total charge of currents were 155.1 ± 7.7 pA, 112.9 ± 6.2 pA/ms, 18.4 ± 1.4 ms and 3.17 ± 0.14 pC, respectively for the 15 PV → Pyr cell connections and 18.8 ± 1.9 pA, 7.3 ± 1.9 pA/ms, 27.3 ± 3.9 ms and 0.55 ± 0.07 pC, respectively for the 13 SOM → Pyr cell connections'
n4='15 PV-Pyr and 13 SOM-Pyr connections'
s=SEC2+', paragraph 1'
A='The Figure 4 legend gives three asterisks (p < 0.001) and one (p < 0.05) without saying which panel has which; the reported means and SEMs give '
a3=A+'p below 0.001 for this panel.  '.replace('  ',' ')
u('fig4c-uipsc-amplitude-slices','peak amplitude','c',155.1,7.7,18.8,1.9,'pA',q4,n4,.001,s,'In slices',4,a3)
u('fig4d-uipsc-slope-slices','rising slope','d',112.9,6.2,7.3,1.9,'pA/ms',q4,n4,.001,s,'In slices',4,a3)
u('fig4e-uipsc-decay-slices','decay tau','e',18.4,1.4,27.3,3.9,'ms',q4,n4,.05,s,'In slices',4,A+'a t near 2.1 for this panel only, so the single asterisk is read as its own. ')
u('fig4f-uipsc-charge-slices','total charge','f',3.17,.14,.55,.07,'pC',q4,n4,.001,s,'In slices',4,a3)
examples('fig4ab-5ab-example-pairs-slices','in slices',SEC2+', paragraphs 1 and 2','Figures 4a, 4b, 5a and 5b',
 'The peak amplitude, the rising slope, the decay tau and the total charge of currents of uIPSC shown in Fig. 4a were 182 pA, 106 pA/ms, 23.1 ms and 3.2 pC, respectively. The respective values of uIPSC shown in Fig. 4b were 19.9 pA, 2.6 pA/ms, 46.6 ms and 1.1 pC ... The peak amplitude, the rising slope, decay tau and total charge of the pIPSCs of the PV → Pyr cell connection was 916 pA, 169 pA/ms, 42 ms and 41 pC, respectively (Fig. 5a ). Those of the SOM → Pyr cell connection was 392 pA, 43 pA/ms, 69 ms and 34 pC, respectively',
 [('PV','uIPSC',(182,106,23.1,3.2)),('SOM','uIPSC',(19.9,2.6,46.6,1.1)),('PV','pIPSC',(916,169,42,41)),('SOM','pIPSC',(392,43,69,34))])
READ4='The four measures are those of Methods, Recordings of uIPSCs, which defines them for uIPSCs only. The limits of the decay fit are open, read as (a) from the peak to baseline and (b) from 90 to 10% of the peak; the end of the charge integral is open, read as (a) the first return to the baseline mean and (b) the return to within 2 SD of baseline noise. The number of sweeps averaged is not given, and all are used. '
add(id='fig5cf-pipsc-means-slices',statement='In slices, diffuse light evokes large pIPSCs in both connections, of a magnitude similar to those evoked by laser in vivo.',
 source=SEC2+', paragraph 2; Figure 5c to 5f',
 quote='It induced large pIPSCs of the similar magnitude in both connections to those induced by blue laser in the in vivo cortex ... The mean peak amplitude, rising slope, decay tau and total charge of pIPSCs were 913 ± 57 pA, 241 ± 18 pA/ms, 32.8 ± 5.6 ms and 36.7 ± 2.3 pC for the 15 PV → Pyr connections, respectively and 447 ± 47 pA, 86.6 ± 15.7 pA/ms, 43.1 ± 4.2 ms and 24.3 ± 2.0 pC, respectively for the 13 SOM → Pyr connections',
 expected=[ex(f'mean pIPSC {m} in slices, {c} to Pyr',v,t,un) for c,L in (('PV',((913,57),(241,18),(32.8,5.6),(36.7,2.3))),('SOM',((447,47),(86.6,15.7),(43.1,4.2),(24.3,2.0)))) for (m,un),(v,t) in zip([('peak amplitude','pA'),('rising slope','pA/ms'),('decay tau','ms'),('total charge','pC')],L)],
 criterion=READ4+'Reproduced when all eight means are within tolerance; partially reproduced when at least four are; not reproduced otherwise. The paper gives no test or threshold for "similar magnitude" to the in vivo pIPSCs, so the ratios of the slice means to the in vivo means are reported and do not decide the outcome. '+RULE)
add(id='fig5-pipsc-not-different',statement='In slices, the light-evoked pIPSCs of PV and SOM connections do not differ significantly from each other, although their uIPSCs do.',
 source='Discussion, paragraph 3; Figure 5c to 5f',
 quote='In spite of the notable differences in the four parameters of uIPSCs between PV → Pyr and SOM → Pyr cell connections, optically induced pIPSCs were not significantly different from each other in the slice preparations',
 criterion=READ4+'Each of the four, 15 PV against 13 SOM connections, by unpaired t-test, the test of the other figures and of Methods, Statistical analysis, at 0.05, the weakest level the paper marks. The paper prints no test for Figure 5. A claim of absence, so it is reproduced when none of the four differs at p < 0.05 and not reproduced when any does; the differences are reported either way. The means and SEMs in the Results (913 ± 57 against 447 ± 47 pA, for one) imply differences in amplitude, rising slope and charge, so the statement and the reported numbers disagree within the paper. '+RULE)
ratio('fig6-charge-ratio-slices',6,SEC2+', paragraph 2; Figure 6','In slices',
 'The mean ratio of the 15 PV → Pyr connections was 13.5 ± 0.7 while that of the 13 SOM → Pyr connections was 51.6 ± 7.6 (Fig. 6 ). These values were very close to those obtained in the in vivo preparations',n4,13.5,.7,51.6,7.6,['fig4f-uipsc-charge-slices','fig5cf-pipsc-means-slices'],
 'The paper gives no test for "very close" to the in vivo ratios; the two sets are reported side by side.')

# ---- Fig 7, 8
SPIKE='The response is the number of Pyr spikes during the 2 s of the grating or, when the Pyr cell does not spike to visual stimuli, the area of depolarization above the mean baseline of the pre-stimulus period (Methods, Evaluation of effects; 2 s before the stimulus, Methods, Visual stimulation). '
READ8='Which responses form the two samples is open. The readings are (a) every trial of all 12 directions, pooled, the closest to "the mean number of spikes"; (b) the trial average for each direction, 12 values per condition, as the Methods average depolarization by direction; and (c) as (a), but only for directions whose averaged control response passes the 2 SD rule by which the Methods call a cell visually responsive. '
TEST='Per pair, responses during the manipulation against those before it, by t-test when the values are normal by the Kolmogorov-Smirnov test and by Mann-Whitney U test when they are not (Figure 8c legend; Methods, Statistical analysis), unpaired as the Methods state, two-sided at 0.05, the weakest level the paper marks (sidedness and the level for this figure are not stated). The parameters of the normality test are open; a normal distribution with the sample mean and SD at 0.05 is a standard choice, and the other test is shown when it changes a pair. '
s8=SEC3+', paragraph 2; Figure 8c'
RULE8='The outcome is the one all readings give. Where they differ, the author adopts the one the paper best supports as an assumption and shows the others.'
add(id='fig7-pv-suppression-example',statement='In an example pair, suppressing a single PV neuron by hyperpolarizing current enhances the visual responses of its postsynaptic Pyr cell.',
 source=SEC3+', paragraph 1; Figure 7',
 quote='In response to this suppression of the presynaptic PV neuron, visual responses of the postsynaptic Pyr cell were enhanced (third row). This was confirmed in the raster plot of spikes of the Pyr cell (Fig. 7b ) and the tuning curve of visual responses',
 criterion='For the pair of Figure 7, the number of Pyr spikes in the 2 s of the grating per direction, mean ± SEM over trials, before and during suppression (Figure 7c legend; Methods, Visual stimulation). The legend counts 15 responses per orientation and the Methods 4 to 6 presentations of each of 12 directions, so the trials used are open; the readings are (a) each of the 12 directions apart and (b) opposite directions merged into 6 orientations, with every trial available. The paper prints no test for this pair; the per-pair test of Figure 8c is used (t-test, or Mann-Whitney U test when values are not normal), over all trials, at 0.05. Reproduced when the response summed over directions is higher during suppression with p < 0.05; partially reproduced when it is higher without reaching 0.05; not reproduced otherwise. The paper gives no identifier for the pair.')
add(id='fig8a-fs-activation-example',statement='In an example pair, activating a single fast-spiking (FS) neuron by depolarizing current suppresses the visual responses of its postsynaptic Pyr cell.',
 source=SEC3+', paragraph 2; Figure 8a and 8b',
 quote='Then we found that activation of a single presynaptic FS cell suppressed visual responses of a postsynaptic Pyr cell (Fig. 8a ). The monosynaptic connection of these cells was confirmed by generation of short-latency uIPSC of the Pyr cell following an action potential of the FS cell',
 criterion='For the pair of Figure 8a. '+SPIKE+'The paper prints no test for this pair; the per-pair test of Figure 8c is used (t-test, or Mann-Whitney U test when values are not normal), before against during activation, over all trials, at 0.05. Reproduced when the mean response is lower during activation with p < 0.05; partially reproduced when it is lower without reaching 0.05; not reproduced otherwise. The paper gives no identifier for the pair, and no latency for the uIPSC of Figure 8b, which is reported if it can be measured.')
def f8(id,stmt,q,typ,man,n,k,r,rt,note,direction):
    add(id=id,statement=stmt,source=s8,quote=q,
     expected=[ex(f'{typ} pairs with a significant change during {man}, of {n}',k,0,'pairs'),ex(f'mean ratio of response during {man} to control, {typ} pairs',r,rt)],
     criterion=SPIKE+READ8+TEST+'The ratio of a pair is its mean response during the manipulation over that before it (Figure 8c legend). '+note+' '+direction+' '+RULE8)
CNT='The count has zero tolerance, as 10% is less than one pair.'
Lq='The mean for the PV/FS → Pyr cell pairs was 1.8 ± 0.4 in the suppression experiment and 0.4 ± 0.01 for the activation experiment'
Sq='The mean for the SOM → Pyr cell pairs was 0.8 ± 0.1 in the suppression experiment and 0.9 ± 0.1 for the activation experiment'
f8('fig8c-pv-suppression','Suppressing single PV/FS neurons significantly enhances the visual responses of the postsynaptic Pyr cell in two of three pairs (mean ratio to control 1.8).',
 'In the suppression experiments the significant enhancement of visual responses was observed in two of the three PV/FS and Pyr cell pairs ... '+Lq,'PV/FS','suppression',3,2,1.8,.4,CNT,
 'Reproduced when exactly two pairs change significantly, both upward, and the mean ratio is within tolerance; partially reproduced when at least two pairs are significantly enhanced but either number is off; not reproduced otherwise.')
f8('fig8c-pv-activation','Activating single PV/FS neurons significantly changes the visual responses of the postsynaptic Pyr cell in all four pairs, reducing them to a mean of 0.4 of control.',
 'In the activation experiments, the significant change was obtained in all of the four PV/FS and Pyr cell pairs ... '+Lq,'PV/FS','activation',4,4,.4,.05,CNT+' The tolerance of the ratio is 0.05, the rounding of the printed 0.4, as the printed SEM (0.01) is finer than the mean.',
 'Reproduced when all four pairs change significantly and the mean ratio is within tolerance; partially reproduced when at least three change significantly with a mean ratio below 1; not reproduced otherwise.')
f8('fig8c-som-suppression','Suppressing single SOM neurons does not significantly change the visual responses of the postsynaptic Pyr cell in three of five pairs (mean ratio to control 0.8).',
 'the significant change was not observed in three of the five SOM and Pyr cell pairs ... '+Sq,'SOM','suppression',5,2,.8,.1,CNT+' Two pairs with a change is the complement of the three the paper reports without one.',
 'Reproduced when exactly two of the five pairs change significantly and the mean ratio is within tolerance; partially reproduced when at most two change but either number is off; not reproduced when three or more change.')
f8('fig8c-som-activation','Activating single SOM neurons significantly changes the visual responses of the postsynaptic Pyr cell in only one of six pairs (mean ratio to control 0.9).',
 'In the activation experiments, the significant change was obtained in all of the four PV/FS and Pyr cell pairs whereas in only one of the six SOM and Pyr cell pairs ... '+Sq,'SOM','activation',6,1,.9,.1,CNT,
 'Reproduced when exactly one of the six pairs changes significantly and the mean ratio is within tolerance; partially reproduced when at most two change but either number is off; not reproduced when three or more change.')
add(id='fig8-pv-solo-som-chorus',statement='Taken together, manipulating a single PV/FS neuron modifies the visual responses of the postsynaptic Pyr cell in most pairs (6 of 7), while manipulating a single SOM neuron has no significant effect in most (8 of 11).',
 source='Introduction, paragraph 2; '+s8,
 quote='The activation/inactivation of single PV neurons modified visual responses of postsynaptic Pyr cells in 6 of the 7 pairs whereas that of single SOM neurons did not induce such a modification in 8 of the 11 pairs',
 depends_on=['fig8c-pv-suppression','fig8c-pv-activation','fig8c-som-suppression','fig8c-som-activation'],
 expected=[ex('PV/FS pairs with a significant change, of 7',6,0,'pairs'),ex('SOM pairs without a significant change, of 11',8,0,'pairs')],
 criterion='The per-pair results of the four Figure 8c claims, summed over suppression and activation as the paper sums them, under the same readings. The counts have zero tolerance, as 10% is less than one pair. The paper reports no test between the two proportions. Reproduced when both counts match; partially reproduced when more than half of the PV/FS pairs change and more than half of the SOM pairs do not; not reproduced otherwise. '+RULE8)
add(id='figs5-no-effect-on-neighbor-pv',statement='Hyperpolarizing one PV neuron by current injection does not detectably change the membrane potential of a neighboring PV neuron (three pairs).',
 source=SEC4+', paragraph 1; Supplementary Figure S5',
 quote='No detectable change was observed in the neighboring PV cells during injection of currents (Supplementary Fig. S5 ). The same results were obtained in three pairs tested in the present study',
 criterion='Mean membrane potential of the uninjected cell during the injection (40 pA hyperpolarizing for 20 s in the example, Figure S5 legend) against that before it, in each of the three pairs. The paper names no test or threshold for "detectable". The readings are (a) within each pair, a change larger than 2 SD of the baseline signal, the paper\'s rule for a visual response (Methods, Evaluation of effects), and (b) over the pairs, a t-test or Mann-Whitney U test of before against during at 0.05 (Methods, Statistical analysis), which has little power with three pairs. A claim of absence, so it is reproduced when no change is found and not reproduced when one is; the size of the change is reported either way. The length of the baseline is open; the recording before the injection is a standard choice. '+RULE)
def rmp(id,where,src,q,v,t,n,filt):
    add(id=id,statement=f'The mean resting membrane potential of Pyr cells recorded {where} is {v} mV ({n} cells).',source=src,quote=q,
     expected=ex(f'mean resting membrane potential of Pyr cells {where}',v,t,'mV'),
     criterion=f'Mean over Pyr cells of the resting membrane potential, after the exclusions of the Methods ({filt}). The paper prints the value without a minus sign; it is read as negative. How the resting potential was measured, and whether it was corrected for the liquid junction potential, is not stated. The readings are (a) the potential at the start of the recording with no injected current and (b) the mean potential over periods with no stimulus, injected current or spikes, both uncorrected. The paper does not say which {n} cells these are. Reproduced when the mean is within tolerance under either reading; not reproduced otherwise.')
rmp('pyr-resting-potential-in-vivo','in vivo','Methods, In vivo electrophysiology, paragraph 2','The mean resting membrane potential of Pyr cells was 70.2 ± 1.8 mV (n = 16)',-70.2,1.8,16,'series resistance at most 25 MOhm and changing by no more than 20%')
rmp('pyr-resting-potential-slices','in slices','Methods, In slice electrophysiology','The mean resting membrane potentials of Pyr cells were 66.6 ± 1.3 mV (n = 28)',-66.6,1.3,28,'resting potential no more positive than -50 mV, series resistance at most 25 MOhm, neither changing by 20%')

order=['id','statement','source','quote','statistics','depends_on','expected','criterion']
doc=dict(schema_version=2,paper='doi:10.1038/s41598-017-12958-4',claims=[{k:c[k] for k in order if k in c} for c in C])
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
t=HEAD+yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=96)
open('claims/safari-2017.yaml','w').write(t)
import re
print(re.findall(r'(?i).*(?:—|\brather\b).*',t)); print([m for c in C for m in [c['criterion']] if ': ' in m][:3], [c['id'] for c in C if '  ' in c['criterion']])
E
python3 $TMPDIR/gen.py && python3 tools/claims_check.py claims/safari-2017.yaml paper/*.txt; head -c 200 claims/alonso-2020.yaml >/dev/null
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/safari-2017.yaml'));c=d['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')]);print(c[2]['criterion']);print(c[-1])
for i in('fig2f-pipsc-charge-in-vivo','fig4e-uipsc-decay-slices','fig8c-pv-suppression'): print([x['criterion'] for x in c if x['id']==i][0],'\n')
E
git status --short; grep -n "Then we activated\|^Because almost\|^In vitro\|^Recently it was\|^In spite of\|^Because the total\|^In the present study we did" paper/*.txt | cut -c1-60; sed -n '/^## Discussion/,/^## Methods/p' paper/*.txt | cut -c1-50
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/safari-2017.yaml` with 34 claims. The quote checker reports 34 quotes, 12 statistical values and 0 problems. Nothing is committed.

**Text read**
- I read the version of record in full (PMC5630625), including Methods, legends and Supplementary Figures S1 to S5.
- The numbers in Figure S2e and S2f exist only in the image, so I read them there.
- There is no PDF of the main paper, so Figures 1 to 8 were read from their legends and the Results only.
- The paper links no code.

**Exposure to the dataset**
- I opened no data files.
- I did see the registry's match record, which quotes the archive description, and one file name (`Demo.zip`). The opening comment says so.

**Counts**

| Claims | Quotes | Statistics | Expected values | Criteria |
|---|---|---|---|---|
| 34 | 34 | 12 | 30 | 34 |

**Details left open, with the readings named**
- **IPSC decay fit:** from the peak to baseline, or from 90 to 10% of the peak.
- **IPSC total charge:** ends at the first return to the baseline mean, or within 2 SD of baseline noise.
- **Population IPSCs in vivo:** the first light pulse or every pulse. The Methods describe 10 Hz trains, while Figure S1 shows pairs. The four measures are defined only for unitary IPSCs, so I applied the same definitions.
- **Light saturation:** peak amplitude or total charge.
- **Spike latency (S1l):** all pulses, or the first of each pair.
- **ChR2 expression (S2):** means over sections, over mice, or pooled counts.
- **Tetrodotoxin block (S3):** the largest value after the pulse, or the value at the time of the control peak.
- **Visual responses (Figure 8c):** all trials pooled, averages per direction, or visually responsive directions only. Sidedness, significance level and normality test settings are not stated, so standard choices are named.
- **Example pair (Figure 7):** 12 separate directions, or opposite directions merged.
- **Neighboring PV cells (S5):** no test is named. The readings are a 2 SD change within a pair, or a test across the three pairs.
- **Resting potential:** at the start of recording, or the mean over quiet periods.

**Missing or inconsistent in the paper**
- The Discussion says slice population IPSCs did not differ between PV and SOM connections. The Results means imply clear differences in amplitude, slope and charge. I kept the reported means and the "no difference" statement as separate claims.
- The Figure 4 legend does not say which panel has the single asterisk. I read it as decay, from the reported means and SEMs.
- Example cells and pairs have no identifiers, and no per-pair p-values are given for Figures 7 and 8.
- Trials per direction are given as 4 to 6 in the Methods and 15 per orientation in Figure 7.
- Resting potentials are printed without a minus sign, and I read them as negative.

## End of run

20 turns, 3 minutes, $1.35 at API prices, result: success.
