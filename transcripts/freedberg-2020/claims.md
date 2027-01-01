# freedberg-2020 · claims · run 52884223675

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
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000; ls -la paper claims tools; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 28000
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

**Agent calls Bash**

```bash
ls -la paper claims tools | head -80; wc paper/*; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0216185.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/freedberg-2020.yaml; ls docs papers | head -30; ls -t claims | head -3; head -c 7000 claims/alagapan-2016.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0216185
title: Identifying site- and stimulation-specific TMS-evoked EEG potentials using a quantitative cosine
  similarity metric
datasets:
- archive: openneuro
  id: ds001849
  relation: primary
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p; cd $TMPDIR/p; curl -sL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6957143/fullTextXML" -o a.xml; ls -la; grep -o '<custom-meta.*</custom-meta>' a.xml | head -c 2500; grep -oiE '.{200}(supplementary-material|openneuro|github|osf\.io).{300}' a.xml | head -20; grep -o 'xlink:href="[^"]*g00[0-9]*"' a.xml
for i in 1 2 4 5 6; do curl -sL -m 60 "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0216185.g00$i" -o g$i.png; done; file g*
```

Result: the fetched text is not kept.

**Agent**

The full text and Methods are present. The per-comparison windows appear only in the figures, so I'm reading those next and checking for a code or data link.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/p/g6.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd $TMPDIR/p; pwd; head -c 600 a.xml; curl -sL -m 60 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0216185&type=manuscript" -o m.xml; ls -la m.xml; grep -n -iE 'supplementary-material|openneuro|github|osf\.io|data-avail|correction|related-article' m.xml | cut -c1-900 | head -20
```

Result: the fetched text is not kept.

**Agent**

The publisher's XML shows no supplement and no code link, only the ds001849 data statement. I'm now reading the figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g5.png"
}
```

Result: no output.

## Prompt

[Image: original 3296x1696, displayed at 2000x1029. Multiply coordinates by 1.65 to map to original image.]

Result: no output.

**Message**

[Image: original 2400x1610, displayed at 2000x1342. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g1.png"
}
```

Result: no output.

**Message**

[Image: original 3650x2084, displayed at 2000x1142. Multiply coordinates by 1.82 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g4.png"
}
```

Result: no output.

**Message**

[Image: original 3942x2094, displayed at 2000x1062. Multiply coordinates by 1.97 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/p; sed -n 60,75p m.xml | head -c 300; grep -n -iE '<title>|mml:math' m.xml | cut -c1-1500 | head -40; python3 -c "import PIL,numpy;print('ok')"
```

```
Exit code 1
<given-names>Michael</given-names>
</name>
<role content-type="http://credit.casrai.org/">Data curation</role>
<role content-type="http://credit.casrai.org/">Formal analysis</role>
<role content-type="http://credit.casrai.org/">Investigation</role>
<role content-type="http://credit.casrai.org/">Proj202:<title>Introduction</title>
210:<title>Methods</title>
212:<title>Participants</title>
216:<title>MRI acquisition and TMS targeting</title>
220:<title>TMS, EMG, and EEG recording</title>
224:<title>Experimental design and recording</title>
228:<title>Data preprocessing</title>
234:<title>Group-averaged EEG voltage traces for active and sham M1, PPC, and DLPFC stimulation.</title>
243:<title>Group-averaged topographical distributions for active stimulation.</title>
250:<title>Similarity analysis</title>
256:<mml:math display="block" id="M1">
258:</mml:math>
274:<title>Statistical analyses of similarity measurements</title>
280:<title>Results</title>
[... 13 more lines not kept]
```

**Agent**

Figure 6 has no printed window times for most comparisons, so I'm measuring the shaded band edges from the pixels.

**Agent calls Bash**

```bash
cd $TMPDIR/p; cat > $TMPDIR/b.py <<'E'
import zlib,struct,sys
def load(fn):
    d=open(fn,'rb').read();p=8;z=b''
    while p<len(d):
        n,=struct.unpack('>I',d[p:p+4]);t=d[p+4:p+8]
        if t==b'IHDR':w,h=struct.unpack('>II',d[p+8:p+16])
        if t==b'IDAT':z+=d[p+8:p+8+n]
        p+=n+12
    r=zlib.decompress(z);s=w*3;prev=bytearray(s);rows=[]
    for y in range(h):
        o=y*(s+1);f=r[o];l=bytearray(r[o+1:o+1+s])
        for i in range(s):
            a=l[i-3] if i>2 else 0;b=prev[i];c=prev[i-3] if i>2 else 0
            if f==1:l[i]=(l[i]+a)&255
            elif f==2:l[i]=(l[i]+b)&255
            elif f==3:l[i]=(l[i]+(a+b)//2)&255
            elif f==4:
                q=a+b-c;pa,pb,pc=abs(q-a),abs(q-b),abs(q-c)
                l[i]=(l[i]+(a if pa<=pb and pa<=pc else b if pb<=pc else c))&255
        rows.append(l);prev=l
    return w,h,rows
def runs(v):
    o=[];st=None
    for i,x in enumerate(v+[0]):
        if x and st is None:st=i
        if not x and st is not None:o.append((st,i-1));st=None
    return o
for fn,ys in((sys.argv[1],[(130,660),(1000,1530)]),(sys.argv[2],[(90,460)])):
    w,h,R=load(fn)
    for (ya,yb) in ys:
        row=R[ya]
        sh=[1 if row[3*x+2]>235 and row[3*x]<225 else 0 for x in range(w)]
        dk=[1 if row[3*x]<90 else 0 for x in range(w)]
        ax=R[yb]
        print(fn,ya,'shade',runs(sh)); print(' dark',runs(dk)); 
        # horizontal axis line: longest dark runs
        best=[]
        for y in range(yb-60,yb+60):
            for a,b in runs([1 if R[y][3*x]<140 else 0 for x in range(w)]):
                if b-a>500:best.append((y,a,b))
        print(' axis',best)
E
python3 -I $TMPDIR/b.py g6.png g5.png
```

```
g6.png 130 shade [(323, 348), (391, 402), (425, 475), (537, 551), (564, 602), (1572, 1606), (1699, 1720), (2781, 2792), (2798, 2809), (2813, 2841), (2906, 2928), (2955, 2962)]
 dark [(161, 161), (282, 300), (1421, 1439), (2644, 2661)]
 axis [(672, 161, 893), (672, 1300, 2031), (672, 2522, 3254)]
g6.png 1000 shade [(349, 364), (391, 408), (415, 474), (525, 547), (563, 602), (620, 631), (1445, 1458), (1466, 1510), (1517, 1533), (1552, 1618), (1655, 1665), (1669, 1686), (1693, 1717), (1727, 1742), (1746, 1771), (2664, 2676), (2698, 2735), (2755, 2779), (2786, 2835), (2868, 2941)]
 dark [(7, 19), (52, 64), (161, 161), (282, 300), (1421, 1439), (2644, 2661)]
 axis [(1547, 161, 893), (1547, 1300, 2031), (1547, 2522, 3254)]
g5.png 90 shade [(211, 356), (358, 366), (1002, 1130), (1863, 1978), (1988, 1999)]
 dark [(204, 209), (995, 1000), (1855, 1860)]
 axis [(472, 910, 1422), (473, 1770, 2282)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > claims/freedberg-2020.yaml <<'E'
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
#
# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
#
# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
# single-pulse TMS (Magstim 200, 70 mm figure-of-eight coil) at resting motor threshold over left
# M1, left posterior parietal cortex (PPC, also "Parietal") and right dorsolateral prefrontal
# cortex (DLPFC). Six conditions per participant, 150 active and 50 sham pulses per site, one pulse
# every 5 s with 15% jitter, active before sham at each site, site order counterbalanced. Sham used
# a 3 cm cardboard spacer under the coil. EEG at 5000 Hz from 30 scalp electrodes, named in the
# Figure 1 legend. The data statement says all raw EEG files are in openneuro.org ds001849.
#
# Methods fixed by the paper, cited in the criteria as M1 to M6.
# M1 Preprocessing (Methods, Data preprocessing). Epochs -1.5 to +3 s around each pulse; -1 to +15 ms
#    removed and filled by cubic interpolation; down-sampled to 1000 Hz; channels with full-epoch
#    kurtosis above 5 removed (on average one per participant and condition, 0 to 3); whole-epoch
#    de-meaning; FastICA (symmetric, tanh) with automated rejection by tesa_compselect; 1-100 Hz
#    zero-phase Butterworth band-pass and 58-62 Hz band-stop; a second FastICA with components
#    rejected by hand by one author; baseline correction from -100 to -10 ms; average reference.
# M2 Hjorth transform of the data before the similarity analysis (Methods, Similarity analysis).
# M3 Similarity (Methods, Similarity analysis, equation 1). For each participant, an average of
#    50 randomly selected trials per condition; the point-to-point difference in each channel set to
#    +1 (increase) or -1 (decrease); at each ms the cosine between the two vectors of channels;
#    1000 random draws of trials, averaged. Within-condition repeatability uses two
#    non-overlapping sets of 50 active trials of one site. The six between-condition comparisons are
#    active M1-PPC, M1-DLPFC and PPC-DLPFC, and active-sham at M1, PPC and DLPFC.
# M4 Epochs compared (Methods, Statistical analyses). Baseline 1500 to 500 ms before the pulse,
#    response 15 to 1015 ms after it, one curve per participant.
# M5 Cluster test (Methods, Statistical analyses). A p-value at each time point; contiguous points
#    with p < 0.05 form a cluster, its size the summed p-values; 1000 permutations, each comparing two
#    random samples of twenty epochs drawn from the pooled baseline and response epochs and keeping
#    the largest cluster; clusters larger than 95% of these are kept.
# M6 Direction. Shaded epochs are those where similarity is "above chance" (Figure 6 legend), so only
#    clusters where the response exceeds baseline count.
#
# Details the paper leaves open, with the readings it allows. The first of each is the main reading.
# O1 Pointwise test. The paper does not name it. (a) a two-sample t test, since the permutations
#    compare two samples of twenty epochs drawn from a pool; (b) a paired t test, since the design is
#    called within-subjects; (c) and (d), the rank tests of the same two kinds. Two-sided is the
#    standard choice, with M6 applied after it.
# O2 Baseline value set against each response time point. (a) the baseline sample with the same
#    index, since both epochs last 1000 ms; (b) each participant's mean over the baseline epoch.
# O3 Hjorth neighbours. Not given. (a) for each electrode, its nearest four neighbours, equally
#    weighted (fewer at the edge of the cap); (b) a spherical-spline surface Laplacian.
# O4 Removed channels. The paper does not say if they were restored, but equation 1 runs over "the
#    total number of channels" and Figure 1 shows all 30. (a) spherical interpolation before the
#    average reference; (b) left out, with each comparison using the channels both conditions hold.
# O5 Second ICA round. The rejection was by eye and the rejected components are not reported.
#    (a) tesa_compselect with its default rules in both rounds; (b) the same with components
#    then reviewed by eye by the author, before any similarity is computed, with the list kept.
# O6 Windows searched for the last significant cluster. (a) the whole response epoch; (b) the first
#    500 ms, all that Figure 6 plots. For Figure 5, which plots to 1000 ms, (a) alone.
# Standard choices that should not change an outcome, to be stated as such. Filter order (4), the
# anti-aliasing filter, the number of ICA components kept (the rank of the data), the random
# seed, a zero difference counted as 0 and the 1 ms placement of a difference between two samples.
# If a participant has fewer than 50 usable sham trials, or fewer than 100 active, use all in
# equal numbers and say so. The paper reports no rejection of trials or participants.
# The same combination of O1 to O5 must be used for every number and test within a claim. Every
# combination run is shown. No claim's method needs a detail beyond these unless it says so.
#
# The "+/-" values on latencies are not defined. For repeatability, 381, 318 and 339 ms give a mean
# of 346 and a population standard deviation of 26, so they are spreads across comparisons. They
# are used as the tolerance of the mean they belong to. Other tolerances are 10%.
#
# Significant epochs read off Figure 6 (ms, approximate).
#   Active M1-PPC      33-54, 89-98, 116-158, 208-221, 230-262
#   Active M1-DLPFC    123-152, 228-246
#   Active PPC-DLPFC   113-122, 127-136, 139-163, 215-234, 255-262
#   M1 active-sham     54-67, 89-103, 108-157, 198-217, 230-262, 276-286
#   PPC active-sham    19-31, 36-73, 78-92, 107-162, 191-200, 203-218, 223-243, 251-264, 266-287
#   DLPFC active-sham  16-27, 44-75, 91-112, 116-157, 184-244
#
# Points where the paper disagrees with itself.
#  - Onset of the first epoch. The Results give about 30 ms for active-to-active and about 89 ms for
#    active-to-sham comparisons. In Figure 6 the mean first onset is about 90 ms for
#    active-to-active (33, 123, 113) and about 30 ms for active-to-sham (54, 19, 16). The sentence that
#    follows in the Results fits the figure. See fig6-first-onset-by-comparison-type.
#  - The Discussion says active M1 differed from active DLPFC until 112 ms. Figure 6 puts that onset
#    near 123 ms and shows 113 ms for PPC-DLPFC. See fig6-m1-dlpfc-dissimilar-until-112.
#  - The first common epoch, 126 to 152 ms, has a gap of about 3 ms near 137 ms in Figure 6 for
#    PPC-DLPFC. See fig6-common-epochs.
#  - The Conclusions say reproducibility decays monotonically. The curves in Figure 5 have local
#    peaks near 125 to 140 ms and 230 ms.
#
# Not claimed. Figure 2 (maps from two sets of 75 trials) is a display of consistency with no
# finding stated in the Results.
schema_version: 2
paper: doi:10.1371/journal.pone.0216185
claims:
- id: fig1-active-amplitude
  statement: Active TMS evokes group-level potentials at all three sites, with maximum
    peak-to-peak amplitudes across the scalp of 13.9 uV (M1), 12.9 uV (PPC) and 23.0 uV (DLPFC).
  source: Results, Group-level TEPs, paragraph 1; Figure 1
  quote: Active TMS produced significant cortical activation at the M1, PPC, and DLPFC sites, with
    maximum group-level peak-to-peak amplitudes across the scalp of 13.9 μV, 12.9 μV, and 23.0 μV,
    respectively
  expected:
  - quantity: maximum peak-to-peak amplitude, active M1
    value: 13.9
    tolerance: 1.39
    unit: uV
  - quantity: maximum peak-to-peak amplitude, active PPC
    value: 12.9
    tolerance: 1.29
    unit: uV
  - quantity: maximum peak-to-peak amplitude, active DLPFC
    value: 23.0
    tolerance: 2.3
    unit: uV
  criterion: Preprocessing as M1, all trials of each condition averaged per participant and then
    across participants (Methods, Data preprocessing, last sentences), without the Hjorth
    transform, which the Methods apply only before the similarity analysis. The paper does not
    define "peak-to-peak across the scalp". The readings are (a) the largest difference, over time
    points from 15 to 500 ms (the span Figure 1 plots), between the highest and lowest channel at
    the same time point, which the traces of Figure 1 agree with (about 8.3 and -5.6 uV near 170 ms
    for M1); (b) the largest single-channel difference between its maximum and minimum in that
    window. Reproduced when, under one reading, all three values are within tolerance; partially
    reproduced when one or two are. The paper names no test for "significant", so none is judged.
    Open details O4 and O5 apply.
- id: fig1-sham-lower-amplitude
  statement: Sham TMS also evokes potentials at all three sites, with lower amplitude than active
    TMS (M1 10.9 uV, PPC 12.5 uV, DLPFC 17.9 uV).
  source: Results, Group-level TEPs, paragraph 1; Figure 1
  quote: "Sham TMS also produced significant activation at all three sites but with lower amplitude than
    active stimulation (M1: 10.9 μV, PPC: 12.5 μV, DLPFC: 17.9 μV)"
  expected:
  - quantity: maximum peak-to-peak amplitude, sham M1
    value: 10.9
    tolerance: 1.09
    unit: uV
  - quantity: maximum peak-to-peak amplitude, sham PPC
    value: 12.5
    tolerance: 1.25
    unit: uV
  - quantity: maximum peak-to-peak amplitude, sham DLPFC
    value: 17.9
    tolerance: 1.79
    unit: uV
  criterion: Measured as in fig1-active-amplitude, with the same two readings. Reproduced when, under
    one reading, sham is lower than active at every site and all three sham values are within
    tolerance; partially reproduced when sham is lower at every site but a value is outside its
    tolerance. The paper reports no test of the difference.
- id: fig4-topographies-converge
  statement: Scalp maps of the six conditions differ between 15 and 60 ms, begin to converge between
    60 and 80 ms, and are highly similar from 100 ms to about 300 ms.
  source: Results, Group-level TEPs, paragraph 2; Figure 4
  quote: Qualitatively, TEPs differed spatially between 15 ms (end of interpolation) and 60 ms ( Fig 4
    ). Between 60 and 80 ms, spatial patterns began to converge across conditions. By 100 ms, the
    responses were highly similar and remained so until approximately 300 ms.
  criterion: The paper judges this by eye, on group-average maps scaled to the minimum and maximum
    of each time point (Figure 4 legend), and gives no measure. The outcome therefore rests on an
    assumption. The maps are made as in M1 at the times Figure 4 shows (20, 40, 60, 80, 100, 150,
    200, 300, 400 and 500 ms), and similarity is the mean over the 15 pairs of conditions of a
    measure that ignores amplitude, as the legend asks. The readings are (a) the Pearson
    correlation across channels; (b) the cosine between the signs of the average-referenced
    voltages. Reproduced when, under one reading, similarity at each of 100, 150 and 200 ms exceeds
    that at each of 20, 40 and 60 ms, and that at 80 ms exceeds the mean of 20, 40 and 60 ms;
    partially reproduced when only the first part holds. The value at 300 ms, where the paper says
    "approximately", is reported and not judged. The maps are shown.
- id: fig5-repeatability-peaks-early
  statement: Within-condition repeatability of the TEP is highest immediately after the pulse at all
    three sites and then decays to pre-stimulus values.
  source: Results, Within-condition repeatability of topographical patterns of activation, paragraph
    1; Figure 5, top
  quote: The within-condition repeatability of TEP waveforms was maximal immediately following the pulse
    for all stimulation sites and decayed to pre-stimulus values by 346 ± 26 ms after the TMS pulse
  criterion: Group mean of the participants' repeatability curves (M1 to M3) for each site, over the
    response epoch (M4). "Immediately" has no stated bound. It is read as the period the Discussion
    calls early responses, 15 to 80 ms. Reproduced when at all three sites the maximum of the curve
    falls there; partially reproduced at two sites. The latency of each maximum is reported (about 20
    ms read off Figure 5). When the decay ends is judged in fig5-repeatability-duration. Whether
    the decay is monotonic, as the Conclusions say, is reported and not judged. Open details O3
    to O5 apply.
- id: fig5-repeatability-duration
  statement: Repeatability is significantly above baseline from 15 ms, the end of the interpolated
    period, to 381 ms for M1, 318 ms for PPC and 339 ms for DLPFC active stimulation (mean 346 ms).
  source: Results, Within-condition repeatability of topographical patterns of activation, paragraph
    1; Figure 5, top
  quote: Significant differences from baseline started at 15 ms (the end of interpolation) and extended
    to 381 ms for M1, 318 ms for PPC, and 339 ms for DLPFC active stimulation
  statistics:
  - about: repeatability against pre-stimulus baseline, each site
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based, 1000 permutations
    n: 20 participants
  expected:
  - quantity: start of significant repeatability, each site
    value: 15
    tolerance: 1.5
    unit: ms
  - quantity: end of significant repeatability, M1
    value: 381
    tolerance: 38.1
    unit: ms
  - quantity: end of significant repeatability, PPC
    value: 318
    tolerance: 31.8
    unit: ms
  - quantity: end of significant repeatability, DLPFC
    value: 339
    tolerance: 33.9
    unit: ms
  - quantity: mean end of significant repeatability over the three sites
    value: 346
    tolerance: 26
    unit: ms
  criterion: Repeatability curves (M1 to M3) tested against baseline by M4 to M6. The start is the
    first point of the first significant cluster and the end the last point of the last one in
    the response epoch. Short gaps are allowed, as Figure 5 shows one for M1 near 357 ms and
    one for DLPFC from about 290 to 311 ms. Reproduced when, under one combination of O1 to O5, every
    expected value is within tolerance; partially reproduced when repeatability is significant
    from 15 ms at all three sites but an end is outside its tolerance. A reading of the end
    as that of the last cluster before the first gap longer than 25 ms (longer than the
    gaps Figure 5 bridges) is shown as a variant.
- id: fig5-repeatability-drop
  statement: Repeatability drops sharply at a mean of 136 ms after the pulse across the three sites.
  source: Results, Within-condition repeatability of topographical patterns of activation, paragraph
    1; Figure 5, top
  quote: A large drop in within-condition repeatability occurred at a mean of 136 ms after TMS for all
    three locations.
  expected:
    quantity: mean latency of the drop in repeatability over the three sites
    value: 136
    tolerance: 13.6
    unit: ms
  criterion: Group mean repeatability curves (M1 to M3). The paper does not say how the latency was
    taken or how large a drop is "large". The readings are (a) the start of the drop, the local
    maximum that precedes the largest fall of the curve between 80 and 250 ms, since the
    Discussion contrasts components before 136 ms with later ones; (b) the time of steepest
    fall in that window, with the slope taken over 20 ms. The window and the slope span are not
    in the paper and are standard choices made to hold the drop drawn in Figure 5 (peaks at
    about 125 to 140 ms, troughs at about 170 to 190 ms). Reproduced when, under one reading, the
    mean over sites is within tolerance and at every site mean repeatability from 15 ms to the drop
    exceeds that from the drop to the end of significance; partially reproduced when only the
    second part holds. Open details O3 to O5 apply.
- id: fig6-common-epochs
  statement: Two epochs of similarity above baseline are common to all six between-site and
    active-sham comparisons, at 126 to 152 ms and at 230 to 233 ms after the pulse.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: Two epochs of significantly increased similarity from baseline were common to all six
    between-site and between-stimulation comparisons ( Fig 6 ). The first was between 126 ms and 152
    ms, and the second was between 230 ms and 233 ms, after the TMS pulse.
  statistics:
  - about: similarity against pre-stimulus baseline, each of six comparisons
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based, 1000 permutations
    n: 20 participants
  expected:
  - quantity: start of the first common epoch
    value: 126
    tolerance: 12.6
    unit: ms
  - quantity: end of the first common epoch
    value: 152
    tolerance: 15.2
    unit: ms
  - quantity: start of the second common epoch
    value: 230
    tolerance: 23
    unit: ms
  - quantity: end of the second common epoch
    value: 233
    tolerance: 23.3
    unit: ms
  criterion: Similarity curves of the six comparisons (M1 to M3) tested by M4 to M6. A common epoch is
    a run of time points significant in all six. Gaps of up to 5 ms within a run are bridged,
    because the paper reports one epoch from 126 to 152 ms although Figure 6 shows a gap of about 3
    ms in it for PPC-DLPFC; the result without bridging is shown. Reproduced when, under one
    combination of O1 to O5, there are two common epochs and all four bounds are within
    tolerance; partially reproduced when a common epoch overlaps 126 to 152 ms but the rest does
    not hold. Not reproduced otherwise.
- id: fig6-rise-onsets
  statement: The increases in similarity that lead to the two common epochs start at 90 ms and 196 ms
    on average, the first matching the onset of the N100.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Discussion, paragraph
    1; Figure 6
  quote: Increases in similarity before these epochs started at 90 ± 14 ms and 196 ± 13 ms.
  expected:
  - quantity: mean onset of the increase before the first common epoch
    value: 90
    tolerance: 14
    unit: ms
  - quantity: mean onset of the increase before the second common epoch
    value: 196
    tolerance: 13
    unit: ms
  depends_on:
  - fig6-common-epochs
  criterion: Similarity curves and clusters as in fig6-common-epochs. The paper does not define the
    start of an increase. The readings are (a) for each comparison, the start of the first
    significant cluster that begins after 80 ms (first epoch) and after the end of the first common
    epoch (second epoch), averaged over the six; (b) the same with a cluster already under
    way at 80 ms also counted, as PPC active-sham begins one at about 78 ms in Figure 6; (c) the
    last local minimum of the group curve before the cluster that holds each common epoch,
    after a 5 ms moving average (a standard choice), averaged over the six. The onsets
    read off Figure 6 give means of about 102 and 204 ms under (a) and 97 and 204 ms under (b).
    Reproduced when, under one reading and one combination of O1 to O5, both means are within
    tolerance; partially reproduced when one is.
- id: fig6-early-similarity-by-comparison
  statement: Before 80 ms, similarity above baseline is present in four of the six comparisons and
    absent in the active M1-DLPFC and DLPFC-PPC comparisons.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: Significant between-condition similarity was present prior to 80 ms after the TMS pulse in all
    but the active M1-DLPFC and DLPFC-PPC comparisons.
  statistics:
  - about: similarity against pre-stimulus baseline before 80 ms, the four comparisons where it is
      present
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based, 1000 permutations
    n: 20 participants
  criterion: Clusters as in fig6-common-epochs, looking at time points from 15 to 80 ms. Reproduced
    when active M1-PPC and the three active-sham comparisons each have a significant point there
    and active M1-DLPFC and PPC-DLPFC have none. Partially reproduced when the two named
    comparisons have none but one of the other four has none as well. Not reproduced when either
    named comparison has one. The half about absence is judged on the paper's test with the main
    readings of O1 to O5; the other readings and the mean similarity from 15 to 80 ms of each
    comparison are reported.
- id: fig6-no-common-early-epoch
  statement: No epoch before 80 ms is significant in all six comparisons; on average two, and at most
    four, comparisons overlap there.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: no < 80 ms epochs were consistently identified across all comparisons, indicating site-specific
    patterns of activity ... Before 80 ms, an average of two, and a maximum of four, comparisons
    overlapped in their epochs of significant similarity.
  expected:
  - quantity: mean number of comparisons significant at once before 80 ms
    value: 2
    tolerance: 0.5
    unit: comparisons
  - quantity: maximum number of comparisons significant at once before 80 ms
    value: 4
    tolerance: 0.4
    unit: comparisons
  criterion: Clusters as in fig6-common-epochs. At each ms from 15 to 80 ms, the number of the six
    comparisons that are significant. The mean is printed as a whole number, so its tolerance is
    the rounding, 0.5. It can be read as (a) the mean over all time points from 15 to 80 ms or (b)
    the mean over those where at least one comparison is significant; Figure 6 gives about 1.9 and
    2.2. The finding that no epoch is common to all six is a claim of absence, judged on the
    main readings of O1 to O5. Reproduced when no time point has all six and both numbers are within
    tolerance under one reading; partially reproduced when no time point has all six but a
    number is outside its tolerance; not reproduced when any time point has all six.
- id: fig6-first-onset-by-comparison-type
  statement: The onset of the first significant epoch differs between active-to-active and
    active-to-sham comparisons, about 30 ms for one type and about 89 ms for the other. The text
    gives 30 ms to active-to-active; Figure 6 shows it for active-to-sham.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: the onset of the initial epoch of significance differed between active-to-active comparisons
    (approximately 30 ms post-pulse) and between active-to-sham comparisons (approximately 89 ms
    post pulse)
  expected:
  - quantity: mean onset of the first significant epoch, earlier type of comparison
    value: 30
    tolerance: 3
    unit: ms
  - quantity: mean onset of the first significant epoch, later type of comparison
    value: 89
    tolerance: 8.9
    unit: ms
  criterion: Clusters as in fig6-common-epochs. For each comparison, the start of its first
    significant cluster, averaged over the three of each type. The paper reports no test between the
    types. The readings are (a) active-to-sham at 30 ms and active-to-active at 89 ms, which is
    what Figure 6 shows (means of about 30 and 90 ms) and what the next sentence of the Results
    implies when it places the artifact between active and sham at the same site and not between
    locations; (b) the text as printed, active-to-active at 30 ms and active-to-sham at 89 ms.
    Reading (a) is the better supported. Reproduced when, under one reading and one combination of O1
    to O5, both means are within tolerance; partially reproduced when the order of the two
    types is that of (a) but a mean is outside its tolerance. The result states which reading it
    matches, and a match with (b) alone contradicts Figure 6 and is said to do so.
- id: fig6-similarity-decay
  statement: Similarity between conditions returns to baseline by 263 ms on average over the six
    comparisons.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: Overall, similarity between all conditions decayed to baseline values by 263 ± 18 ms
  expected:
    quantity: mean end of significant similarity over the six comparisons
    value: 263
    tolerance: 18
    unit: ms
  criterion: Clusters as in fig6-common-epochs. For each comparison the end of its last significant
    cluster, averaged over the six; the ends drawn in Figure 6 give about 265 ms with a spread of
    about 17 to 19 ms, so this is how the number was taken. Open detail O6 applies. Reproduced when
    the mean is within tolerance under one combination of O1 to O6.
- id: fig6-m1-ppc-early-similarity
  statement: Responses to active M1 and active PPC stimulation are similar from 30 to 54 ms.
  source: Discussion, paragraph 1; Figure 6, Active M1-PPC
  quote: TEPs from active M1 TMS were similar to active PPC TEPs from 30–54 ms
  statistics:
  - about: active M1-PPC similarity against pre-stimulus baseline
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster-based, 1000 permutations
    n: 20 participants
  expected:
  - quantity: start of the first significant epoch, active M1-PPC
    value: 30
    tolerance: 3
    unit: ms
  - quantity: end of the first significant epoch, active M1-PPC
    value: 54
    tolerance: 5.4
    unit: ms
  criterion: Clusters as in fig6-common-epochs, for active M1-PPC. Reproduced when, under one
    combination of O1 to O5, the first significant cluster has both bounds within tolerance;
    partially reproduced when a significant cluster overlaps 30 to 54 ms with a bound
    outside its tolerance.
- id: fig6-m1-dlpfc-dissimilar-until-112
  statement: Responses to active M1 and active DLPFC stimulation show no similarity above baseline
    until 112 ms after the pulse.
  source: Discussion, paragraph 1; Figure 6, Active M1-DLPFC
  quote: active M1 TEPs differed from active DLPFC TEPs until 112 ms after TMS
  expected:
    quantity: start of the first significant epoch, active M1-DLPFC
    value: 112
    tolerance: 11.2
    unit: ms
  criterion: Clusters as in fig6-common-epochs, for active M1-DLPFC. "Differed" is read as the absence
    of a significant cluster, since the paper tests only for similarity above baseline (M5, M6).
    Reproduced when, under one combination of O1 to O5, the first significant cluster starts
    within tolerance of 112 ms. Partially reproduced when there is none before 80 ms but the start is
    outside its tolerance. Figure 6 puts this start near 123 ms, at the edge of the tolerance, and
    shows about 113 ms for PPC-DLPFC, so the number may belong to that comparison; its start is
    reported beside this one and does not decide the outcome.
- id: hjorth-does-not-change-results
  statement: Applying the Hjorth transformation does not affect the results, which suggests that they
    are not caused by volume conduction.
  source: Discussion, paragraph 4
  quote: applying the Hjorth transformation to our data did not affect our results, suggesting that our
    findings are not likely caused by volume conduction
  depends_on:
  - fig5-repeatability-duration
  - fig6-common-epochs
  - fig6-early-similarity-by-comparison
  - fig6-no-common-early-epoch
  criterion: The paper shows no analysis without the transform and names no test or threshold for
    "did not affect". The claims this one depends on are run again with M2 left out and all else
    the same, under the main readings of O1, O2, O4 and O5 and both readings of O3 for the
    transformed data. Which results are meant is open, and is read as the outcomes of those four
    claims, which carry the paper's conclusions. Reproduced when each has the same outcome with and
    without the transform; partially reproduced when two or three do; not reproduced otherwise. The
    change in each epoch's bounds is reported. The outcome rests on this reading as an assumption.
- id: early-components-site-specific
  statement: Only TEP components before about 80 ms differ between stimulation sites and between active
    and sham TMS; later components are similar across conditions.
  source: Abstract; Conclusions, paragraph 1; Figure 6
  quote: our results show that early components best reflect site and condition-specific responses to
    cortical stimulation. In contrast, later responses become progressively more similar between
    stimulation conditions
  depends_on:
  - fig6-common-epochs
  - fig6-no-common-early-epoch
  criterion: This is the paper's conclusion from the epochs of Figure 6 and has no test of its own. It
    follows the paper's argument (Results, Between-site and between-stimulation similarity), that
    an epoch shared by all six comparisons marks a common artifact. Clusters as in
    fig6-common-epochs. Reproduced when no time point from 15 to 80 ms is significant in all six
    comparisons and at least one epoch after 80 ms is, under the main readings of O1 to O5;
    not reproduced otherwise. The other readings are shown. The 80 ms bound is the paper's.
E
python tools/claims_check.py claims/freedberg-2020.yaml paper/10.1371-journal.pone.0216185.txt; grep -nE '—|–' claims/freedberg-2020.yaml; grep -niw rather claims/freedberg-2020.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/freedberg-2020.yaml` with 16 claims. The quote checker finds every quote and value, with 0 problems. Nothing is committed.

**Text read**
- I read the version of record (PMC6957143, JATS): main text, Methods and legends.
- The publisher's XML lists no supplement, analysis code or correction. No PDF was supplied.
- I viewed Figures 1, 4, 5 and 6 on the publisher's site. I measured the shaded bands of Figures 5 and 6 in pixels, good to about 2 to 3 ms.

**Counts:** 16 claims, 16 with quotes, 4 with statistics (all the cluster test at p < 0.05) and 16 with criteria. Eleven have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Pointwise test inside the cluster test | two-sample t, paired t, or the rank version of each |
| Baseline value compared | same-index sample, or mean over the baseline epoch |
| Hjorth neighbours | nearest four electrodes, or spherical-spline Laplacian |
| Removed channels | interpolated, or left out |
| Second ICA round (by hand, not reported) | TESA defaults, or TESA defaults plus review by eye |
| Window for the last significant epoch | full response epoch, or the 500 ms plotted |
| "Peak-to-peak across the scalp" | range across channels at one time (fits Figure 1), or within one channel |
| Latency of the 136 ms drop | start of the drop, or steepest fall |
| Start of the rises at 90 and 196 ms | two cluster-onset readings, or the preceding local minimum |
| Average overlap before 80 ms | all time points, or only those with a significant comparison |

Two criteria rest on assumptions because the paper gives no measure: the similarity of the Figure 4 maps, and what "did not affect our results" covers for the Hjorth transform.

**Where the paper disagrees with itself**
- **First-epoch onsets:** the text gives 30 ms to active-active and 89 ms to active-sham comparisons. Figure 6 shows the reverse. Both readings are named, and the figure's is marked as better supported.
- **M1 against DLPFC, "until 112 ms":** Figure 6 shows about 123 ms for this pair and about 113 ms for PPC-DLPFC.
- **First common epoch (126 to 152 ms):** Figure 6 has a gap of about 3 ms in it for PPC-DLPFC. The criterion bridges gaps of up to 5 ms and also shows the result without bridging.

**Missing from the paper**
- The analysis code and the list of rejected ICA components.
- A table of significant epochs. The per-comparison times in the file are figure readings.
- A definition of the "±" values. The 346 ± 26 ms figure matches a population SD across sites, so I used these spreads as tolerances.

## End of run

23 turns, 3 minutes, $1.16 at API prices, result: success.
