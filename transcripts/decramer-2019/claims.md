# decramer-2019 · claims · run 52136845246

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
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

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls claims targets* data* registry* 2>/dev/null | head -40; wc paper/*.txt; cat schemas/claims.schema.json; git grep -il "qd4vd71\|decramer" | head
```

**Agent calls Bash**

```bash
sed -n 45,175p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 111 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +46001 paper/*.txt; cat papers/datasets/decramer-2019.yaml papers/match/dryad-qd4vd71.yaml; sed -n 173,186p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "partial" docs/protocol.md | head -20; ls -t claims | head -3; cd claims; grep -L "^dataset:" *.yaml | head -5; f=$(grep -L "^dataset:" *.yaml | head -1); head -70 $f; cd ..; grep -n -B2 -A6 "qd4vd71" targets/dryad.json | cut -c1-1500 | head -40; grep -n -i "github\|osf\|code" paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p; cd $TMPDIR/p; curl -sSL -m 60 -o a.xml "https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3000280&type=manuscript"; ls -la; grep -o "<disp-formula.\{0,2500\}" a.xml | head -c 3000; for g in g005 g006; do curl -sSL -m 60 -o $g.png "https://journals.plos.org/plosbiology/article/figure/image?size=large&id=10.1371/journal.pbio.3000280.$g"; done; file *; sed -n 510,530p docs/protocol.md
```

Result: the fetched text is not kept.

**Agent**

The PLOS copy of the same article is reachable, so I can settle the garbled d′ formula and a few figure conventions.

**Agent calls Bash**

```bash
cd $TMPDIR/p; python3 -I - <<'E'
import re
t=open('a.xml',encoding='utf8').read()
for m in re.finditer(r'<disp-formula',t): print(re.sub(r'\s+',' ',t[m.start()-200:m.start()+1800])[:2000]); print('---')
i=t.find('pooled variance'); print(t[i-1500:i+100])
i=t.find('Applied ranking for scr_lines'); print(re.sub(r'<[^>]+>|\s+',' ',t[i-200:i+1800]))
E
pids=""
for g in 2 3 7 8 9; do curl -sSL -m 40 -o g00$g.png "https://journals.plos.org/plosbiology/article/figure/image?size=large&id=10.1371/journal.pbio.3000280.g00$g" & pids="$pids $!"; done
for s in 1 2 3; do curl -sSL -m 40 -o s$s.tif "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3000280.s00$s" & done; wait; file *; echo $PWD
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g005.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g006.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g002.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g003.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g007.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g008.png"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 2230x657, displayed at 2000x589. Multiply coordinates by 1.11 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g009.png"
}
```

Result: no output.

**Agent**

The figures settle three points the text leaves unclear: ranks run from least (1) to most effective (20), spike bins are plotted at their centres, and the RF grid is 5 by 5. Writing the file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import textwrap,sys
W="The spike count window for the tests is not stated. Readings: (a) 50 to 300 ms after onset, the window the Methods (Spike rate analysis) give for normalization; (b) the whole stimulus presentation, the window the Methods (RFs) give for the RF maps"
B="The baseline window for spikes is not stated. Readings: (a) the 200 ms fixation period before onset (Methods, LOC localizer; the time axis of Figure 2 starts at -200 ms); (b) the 100 ms before onset that the Methods (LFP analysis) use for the LFP"
PERM="permutation test as in the Methods (Spike rate analysis), trials redistributed over the conditions 1,000 times and the difference between two conditions compared with the actual one, at p < 0.05"
SIDE="Whether the test is one-sided or two-sided is not stated, and both are run"
RESP="Visually responsive means stimulus versus baseline at p < 0.05 by permutation test (Results, Receptive fields, for single units; Results, Effect of image scrambling, paragraph 3, for the LFP). For spikes in the localizer the stimuli entering this test are not stated. Readings: (a) intact shapes, as for the LFP; (b) all four conditions pooled"
POOL="Which intact stimuli are compared is open. Readings: (a) shapes and outlines pooled against both scrambled sets, as in the fMRI contrast; (b) shapes against scrambled shapes only"
DP="d' is the difference of the two mean responses over sigma (Methods, D-prime). Sigma is printed as a root of the summed variances 'over 2', and can be read as (a) the root of half the sum, or (b) half the root of the sum"
SE="The standard error is not defined further. Readings: (a) over trials; (b) over the baseline bins, for the baseline criterion"
BIN="Bins are 50 ms, not overlapping, and a latency is given as the bin centre, as the data points of Figure 2 are plotted (75, 125, 175 ms); the text does not say so, and the bin start and bins stepped by 25 ms (which would allow the printed median of 150 ms) are run as the other readings"
LTOL="Latencies have a tolerance of 25 ms, half of the 50 ms bin that limits their resolution."
CTOL="Counts have a tolerance of 10%, and of at least 1, because the permutation test is random and can move one borderline unit."
HG="High-gamma power is the 80 to 120 Hz power of a Morlet wavelet transform (spectrotemporal resolution 7) after a 50 Hz notch filter, with the first and last 100 ms of the trial discarded, divided per trial and frequency by the mean power in the 100 ms before onset, and with trials whose maximum LFP exceeds the 95th percentile removed (Methods, LFP analysis). Whether that percentile is taken per channel or over all channels is open, and both are run"
HW="The averaging window is not stated. Readings: (a) 0 to 400 ms, the part of the presentation left after the discarded 100 ms and shown in Figure 3; (b) 50 to 300 ms, the window given for spikes"
HW3="The averaging window is not stated. Readings: (a) 0 to 900 ms, the 1,000 ms presentation less the discarded last 100 ms; (b) 50 to 300 ms, the window given for spikes"
W3="The response window is not stated. Readings: (a) 50 to 300 ms after onset, the window given for normalization; (b) the whole 1,000 ms presentation"
NORM="Net spike rate is the rate less the mean baseline, divided by the channel's mean rate for its best condition at 50 to 300 ms (Methods, Spike rate analysis)"
REG="A linear regression of response on rank with its 95% confidence interval (Methods, Ranking). Rank 1 is the least and rank 20 the most effective stimulus, as plotted in Figures 5 and 6. The points regressed are not stated. Readings: (a) every channel's response at every rank; (b) the 20 means over channels. The slope is the same for both when no value is missing, the interval is not"
SAME="Ranking and response use the same trials, as the Methods describe no held-out trials, so an increasing curve for the ranked stimuli themselves is expected even without selectivity; the notes should say so"
SEL3="3D-structure selective means a main effect of stereo (convex against concave) and/or a significant stereo by position in depth interaction with no reversal in selectivity (Results, Three-dimensional structure selectivity, paragraph 2), in a two-way ANOVA with factors stereo and position in depth. The test's alpha is not printed there; 0.05 is used, as in every other test of the paper. 'No reversal' is not defined (the paper cites its reference 31). Readings: (a) the mean preference has the same sign at all three depths; (b) no depth has a significant preference opposite to the overall one"
POS="The neighbors of a channel are its 8 adjacent electrodes, or 5 at the edge (Methods, D-prime, paragraph 2), so the electrode map of the array is needed. The levels of the position factor are not stated. Readings: (a) the center electrode and each neighbor as separate levels; (b) the neighbors alone; (c) the center electrode against the mean of its neighbors"
ONE="Reproduced when, under one combination of these readings, every expected value is within tolerance"
def E(q,v,t=None,u=None): 
    return (q,v,round(abs(v)*.1,6) if t is None else t,u)
C=[]
def c(id,st,src,q=None,crit=None,exp=(),stats=(),dep=(),inf=None): C.append(locals().copy())
P={"p":0.05}
def S(**k): return k
c("fig1-array-in-loc","In both patients the microelectrode array lay inside the region that fMRI shows to respond more to intact than to scrambled objects (the lateral occipital complex), in the right hemisphere of patient 1 and the left of patient 2.",
"Results, paragraph 1; Figure 1A and 1B; Table 1",
"The fMRI results confirmed that the microelectrode arrays were indeed implanted in the hotspot of fMRI activations",
"SPM12 analysis as in the Methods (fMRI, Data analysis; LOC localizer), realignment, coregistration, 5 mm Gaussian smoothing, contrast [shapes + outlines] - [scrambled shapes + scrambled outlines] at p < 0.05, FWE corrected. Array position from the coregistered CT, or from the MNI coordinates of Table 1 (55, -71, 1 and -55, -77, 6). 'In the hotspot' has no numeric definition. Readings: (a) the voxel at the array is above threshold; (b) an above-threshold voxel lies within the 4 x 4 mm footprint of the array. Reproduced when one reading holds in both patients, partially reproduced when it holds in one. The distance to the nearest local maximum is reported and does not decide.")
c("fig2a-example-neuron","An example single neuron of patient 1 responds more to intact than to scrambled shapes (d' 0.72) and line drawings (d' 0.50), with a brisk, transient response whose response and selectivity latencies are both 125 ms.",
"Results, Effect of image scrambling, paragraph 1; Figure 2A",
"The example neuron in Fig 2A responded significantly more strongly to images of objects (both shapes and outlines) compared to scrambled controls (permutation test: p < 0.001, d′ = 0.72 for shapes and p = 0.002, d′ = 0.50 for line stimuli) ... this neuronal response was brisk and relatively transient (response and selectivity latency: 125 ms)",
f"The paper does not say which unit this is. The claim is tested only on a unit the dataset or its documentation names as this example; searching all units for the printed values would be circular and is shown only as a description. Test: {PERM}. {W}. {B}. {DP}. Latencies as in sua-response-latency and sua-selectivity-latency. {ONE} and both tests are significant. {LTOL}",
[E("d' of the example neuron, shapes",.72),E("d' of the example neuron, line stimuli",.5),E("response latency of the example neuron",125,25,"ms"),E("selectivity latency of the example neuron",125,25,"ms")],
[S(about="intact against scrambled shapes",test="permutation test",p=.001,p_relation="<"),S(about="intact against scrambled line stimuli",test="permutation test",p=.002)])
c("fig2b-responsive-units","Two sessions in patient 1 (174 channels) gave 42 visually responsive single units.",
"Results, Effect of image scrambling, paragraph 2; Figure 2B",
"We recorded neuronal responses to images of objects in patient 1 in 2 separate sessions (number of channels: 174) and detected 42 visually responsive single units",
f"{RESP}. {W}. {B}. {SIDE}. Units are those of the authors' offline sorting (Methods, Data collection), whose settings are not given. {ONE}.",
[E("channels recorded in patient 1, localizer",174),E("visually responsive single units, patient 1",42)])
c("fig2b-half-prefer-intact","Half of the visually responsive single units (21 of 42) respond more to intact than to scrambled objects, with a median d' of 0.35, and none prefers the scrambled controls.",
"Results, Effect of image scrambling, paragraph 2; Figure 2B",
"half of these neurons (21 of 42) responded significantly more strongly to intact than to scrambled images of objects (permutation test nonscrambled versus scrambled: p < 0.05; median d′ index: 0.35), and no single unit showed a significant preference for scrambled controls",
f"Among the units of fig2b-responsive-units, a {PERM}. {POOL}. {W}. {SIDE}. {DP}. Whether the median d' is over the 21 selective or all 42 units is open, and both are run. {ONE} and no unit has a significant preference for scrambled stimuli by the same test. Partially reproduced when units preferring intact stimuli outnumber those preferring scrambled ones but an expected value is missed or a unit prefers scrambled stimuli. {CTOL}",
[E("single units preferring intact stimuli",21),E("fraction of responsive single units preferring intact stimuli",.5),E("median d' of single units",.35)],dep=["fig2b-responsive-units"])
c("sua-response-latency","The scrambling-selective single units start to respond late, at a median of 150 ms after stimulus onset, the fastest (10th percentile) at 75 ms.",
"Results, Effect of image scrambling, paragraph 2",
"The median response latency of these 21 selective neurons (calculated on the responses to intact shapes and outlines) was 150 ms, whereas the fastest neurons (percentile 10) started to respond at 75 ms after stimulus onset",
f"Latency is the first of 2 consecutive 50 ms bins with a spike rate above the mean baseline plus 2 standard errors (Methods, Spike rate analysis), on responses to intact shapes and outlines. {BIN}. {SE}. {B}. {ONE}. {LTOL}",
[E("median response latency, selective single units",150,25,"ms"),E("10th percentile of response latency, selective single units",75,25,"ms")],dep=["fig2b-half-prefer-intact"])
c("sua-selectivity-latency","Single units begin to distinguish intact from scrambled images later than they begin to respond, at a median of 225 ms, and none does so before 75 ms.",
"Results, Effect of image scrambling, paragraph 2",
"the median selectivity latency (i.e., the first bin with significant response differences between intact and scrambled images) was much higher (225 ms), and no neuron started to discriminate between intact and scrambled stimuli before 75 ms",
f"Selectivity latency is the first of 2 consecutive 50 ms bins with a rate for the preferred condition above the mean rate for the nonpreferred condition plus 2 standard errors (Methods, Spike rate analysis). {BIN}. The standard error is taken over trials of the nonpreferred condition, or of the preferred one, as the text does not say which. {POOL}. Reproduced when, under one combination of these readings, the median is within tolerance, it exceeds the median response latency, and no unit's latency is below 75 ms. Partially reproduced when the median exceeds the response latency but another part fails. {LTOL}",
[E("median selectivity latency, selective single units",225,25,"ms")],dep=["fig2b-half-prefer-intact","sua-response-latency"])
c("fig2cd-mua-prefer-intact","More than half of the visually responsive multi-unit channels (46 of 83) prefer intact to scrambled shapes, 41 of 71 in patient 1 (median d' 0.45) and 5 of 12 in patient 2 (median d' 0.28).",
"Results, Effect of image scrambling, paragraph 2; Figure 2C and 2D",
"A large number (46 of 83) of the visually responsive channels preferred intact over scrambled shapes (41 of 71 for patient 1; 5 of 12 for patient 2; permutation test: p < 0.05; median d′: patient 1: 0.45, patient 2: 0.28)",
f"Multi-unit activity is every threshold crossing of the high-pass filtered signal, the trigger set at 95% of the signal's noise (Methods, Data collection). {RESP}. Preference by {PERM}. {POOL}. {W}. {B}. {SIDE}. {DP}. Whether the median d' is over selective or all responsive channels is open, and both are run. {ONE}. Partially reproduced when in both patients channels preferring intact shapes outnumber those preferring scrambled ones but an expected value is missed. {CTOL}",
[E("visually responsive multi-unit channels, patient 1",71),E("visually responsive multi-unit channels, patient 2",12),E("multi-unit channels preferring intact shapes, patient 1",41),E("multi-unit channels preferring intact shapes, patient 2",5,1),E("median d', multi-unit, patient 1",.45),E("median d', multi-unit, patient 2",.28)])
c("fig2cd-mua-average","The multi-unit response averaged over all visually responsive channels is greater for intact than for scrambled stimuli in both patients.",
"Results, Effect of image scrambling, paragraph 2; Figure 2C and 2D",
"the average multi-unit response of all visually responsive channels was greater for nonscrambled stimuli than for scrambled controls ( p < 0.001, permutation test, Fig 2C and 2D )",
f"{NORM}. Permutation test with 1,000 permutations (same section). What is permuted for the average is not stated. Readings: (a) trial labels within each channel, before averaging over channels; (b) condition labels of the channel means. {W}. {POOL}. Reproduced when, under one combination of readings, the intact mean is higher with p < 0.001 in each patient; partially reproduced when that holds in one patient, or in both only at p < 0.05.",
stats=[S(test="permutation test",p=.001,p_relation="<",n="71 multi-unit channels in patient 1 and 12 in patient 2")],dep=["fig2cd-mua-prefer-intact"])
c("mua-selectivity-latency","With images of objects, multi-unit activity becomes selective only 125 ms after stimulus onset.",
"Discussion, paragraph on similarities between human LOC and monkey ITC (the one beginning 'Overall')",
"When tested with images of objects, the MUA became selective only after 125 ms",
f"Selectivity latency as in sua-selectivity-latency (Methods, Spike rate analysis). The Results give no multi-unit latency, and the text does not say over what it is taken. Readings: (a) the latency of the average response of the selective channels; (b) the average of all visually responsive channels; (c) the median of the channels' own latencies; each over both patients and per patient. {BIN}. {ONE}. {LTOL}",
[E("multi-unit selectivity latency, intact against scrambled",125,25,"ms")],dep=["fig2cd-mua-prefer-intact"])
c("high-gamma-responsive","Nearly all channels show a significant high-gamma response to intact shapes, 164 of 174 in patient 1 and 269 of 285 in patient 2 (94% each).",
"Results, Effect of image scrambling, paragraph 3",
"virtually all channels responded significantly to visual stimulation (80–120 Hz, or high-gamma power, intact shapes versus prestimulus baseline; permutation test, p < 0.05; patient 1: n = 164/174 or 94%; patient 2: n = 269/285 or 94%)",
f"{HG}. Per channel, intact shapes against the prestimulus baseline by permutation test at p < 0.05. {HW}. {SIDE}. {ONE}.",
[E("channels recorded, patient 1",174),E("channels with a high-gamma response, patient 1",164),E("channels recorded, patient 2",285),E("channels with a high-gamma response, patient 2",269)])
c("fig3-broadband-response","On average the LFP shows a broad-band power increase after stimulus onset in all four conditions.",
"Results, Effect of image scrambling, paragraph 3; Figure 3",
"On average, we observed a broad-band response after stimulus onset in all 4 conditions (permutation test, p < 0.01, corrected for multiple comparisons, Fig 3 )",
"Time-frequency power as in the Methods (LFP analysis; see high-gamma-responsive), averaged over channels per patient and condition, over the frequencies Figure 3 shows (up to 120 Hz) and 0 to 400 ms. Permutation test against baseline at p < 0.01, corrected. The correction is not named. Readings: (a) Bonferroni; (b) false discovery rate; (c) a maximum-statistic permutation correction. 'Broad-band' has no definition. Readings: (a) a significant increase at some time in every frequency band of the spectrum below, and at, 80 to 120 Hz; (b) a significant increase of the power averaged over all frequencies. Reproduced when one combination holds in all four conditions of both patients; partially reproduced when it holds in some.",
stats=[S(test="permutation test",p=.01,p_relation="<",corrected="multiple comparisons, method not named")])
c("fig3-high-gamma-average","Average high-gamma power is stronger for intact shapes and outlines than for their scrambled controls.",
"Results, Effect of image scrambling, paragraph 3; Figure 3",
"the LFP response to intact shapes and outlines was significantly stronger than to scrambled controls, both at the level of the average high-gamma power and on the great majority of the individual channels (permutation test, p < 0.001",
f"{HG}. Permutation test, 1,000 permutations, on the power averaged over channels. {HW}. The unit permuted is not stated. Readings: (a) trial labels within channels; (b) condition labels of channel means. The channels averaged are not stated. Readings: (a) all recorded; (b) the visually responsive ones. Reproduced when, under one combination of readings, intact exceeds scrambled at p < 0.001 in both patients for shapes and for outlines; partially reproduced when only for some of these four comparisons.",
stats=[S(about="intact against scrambled, average high-gamma power",test="permutation test",p=.001,p_relation="<")])
c("high-gamma-channels-prefer-intact","On most individual channels high-gamma power is stronger for intact than for scrambled stimuli, 109 of 174 (63%) in patient 1 and 242 of 285 (85%) in patient 2.",
"Results, Effect of image scrambling, paragraph 3",
"on the great majority of the individual channels (permutation test, p < 0.001; patient 1: 109 /174 [63%] individual channels; patient 2: 242/285 [85%] individual channels)",
f"{HG}. Per channel, intact against scrambled by permutation test. {HW}. The threshold per channel is open, as 'p < 0.001' may describe the average or each channel. Readings: (a) p < 0.001; (b) p < 0.05, the paper's threshold for single channels elsewhere. {POOL}. {SIDE}. {ONE}. Partially reproduced when more than half of the channels in both patients prefer intact stimuli but a count is missed.",
[E("channels preferring intact stimuli in high-gamma, patient 1",109),E("channels preferring intact stimuli in high-gamma, patient 2",242)])
c("low-frequencies-less-selective","LFP power at lower frequencies distinguishes intact from scrambled shapes less reliably than high-gamma power.",
"Results, Effect of image scrambling, paragraph 3",
"As expected, the lower frequency bands discriminated less reliably between intact and scrambled shapes",
f"Power as in high-gamma-channels-prefer-intact, with the same test and readings, at frequencies below 80 Hz. The lower bands are not named. Readings: (a) all frequencies of Figure 3 below 80 Hz as one band; (b) each analysed frequency below 80 Hz on its own. 'Less reliably' has no measure. Readings: (a) a smaller share of channels with a significant difference; (b) a smaller median d'. Reproduced when, in both patients, high-gamma exceeds the lower band under (a), or most of the frequencies under (b), on one measure; partially reproduced when in one patient. The Methods exclude the lowest frequencies without giving the limit; the limit used is stated.",
dep=["high-gamma-channels-prefer-intact"])
c("shape-selective-sua-mua","Some of the scrambling-selective sites are also selective among individual shapes, 2 of 21 single units and 8 of 46 multi-unit sites.",
"Results, Shape selectivity and spatial clustering, paragraph 1",
"Both SUA (2/21) and MUA (8/46) recording sites were not only sensitive to image scrambling but could also be selective for individual shapes (one-way ANOVA with factor stimulus number p < 0.05)",
f"One-way ANOVA with factor stimulus number on single-trial responses at p < 0.05, over the units and channels that prefer intact stimuli. The stimuli entered are open. Readings: (a) the 20 intact shapes, as the text says for high-gamma; (b) the 20 line drawings; (c) either of the two significant. {W}. {ONE}. At this threshold about 1 of 21 and 2 of 46 are expected by chance; the notes give this. Counts have a tolerance of 1, because the set tested comes from a random permutation test that can move one borderline unit.",
[E("shape-selective single units (of 21)",2,1),E("shape-selective multi-unit sites (of 46)",8,1)],dep=["fig2b-half-prefer-intact","fig2cd-mua-prefer-intact"])
c("fig4-example-neuron","An example neuron prefers intact shapes and lines to their scrambled versions and distinguishes individual shapes; its 5 best stimuli evoke 10 to 20 spikes/s and its worst almost none. A second example behaves alike.",
"Results, Shape selectivity and spatial clustering, paragraph 1; Figure 4; S1 Fig",
"In this neuron, the 5 most effective stimuli elicited responses between 10 and 20 spikes/s, whereas the least effective stimuli evoked virtually no response",
f"The paper does not say which units these are. Tested only on a unit the dataset or its documentation names as the example of Figure 4; otherwise a unit found by its values is shown as a description. {W}. Whether the rates are raw or net of baseline is not stated, and both are run. Reproduced when, under one combination of readings, the mean rates of the 5 best shapes lie in 9 to 22 spikes/s (the reported range widened by 10% of each bound) and are above those of the 5 worst. 'Virtually no response' has no number; the rates of the 5 worst are reported.")
c("fig5-sua-ranking","Across the 21 scrambling-selective single units, responses rise with the rank of the intact shapes and lines, while the same ranking gives a much flatter curve for the scrambled versions.",
"Results, Shape selectivity and spatial clustering, paragraph 1; Figure 5; Table 2 (SUA)",
"we ranked the intact shapes based on the SUA responses (for all 21 channels with significant selectivity for image scrambling) and calculated the average SUA response to the ranked intact shapes and to the corresponding scrambled images",
f"{NORM}. {REG}. Slopes differ when their 95% intervals do not overlap (Methods, Ranking). {W}. {SAME}. Reproduced when, under one combination of readings, both slopes are within tolerance and each exceeds the slope of its scrambled control with intervals apart; partially reproduced when only the difference holds. Slope tolerances are the half-widths of the intervals in Table 2.",
[E("regression slope, SUA, shapes",.0404,.0067,"normalized response per rank"),E("regression slope, SUA, lines",.0443,.0064,"normalized response per rank")],
[S(about="slope, shapes",test="linear regression",ci=(.95,.0337,.047)),S(about="slope, ranking applied to scrambled shapes",test="linear regression",ci=(.95,-.0058,.0042)),S(about="slope, lines",test="linear regression",ci=(.95,.038,.0507))],["fig2b-half-prefer-intact"])
c("fig5-half-maximum-rank","Single-unit shape selectivity is robust, with the half-maximum response at rank 17 for shapes and 16 for lines, and the least preferred shapes suppress activity below baseline.",
"Results, Shape selectivity and spatial clustering, paragraph 1; Figure 5",
"shape selectivity was nonetheless robust, since the half-maximum response was measured for rank 17 (shapes) and 16 (lines), and the least-preferred shapes even evoked inhibitory responses",
f"From the average ranked curves of fig5-sua-ranking, rank 20 being the best stimulus (Figure 5). How the rank is read off is not stated. Readings: (a) the first rank at or above half of the response at rank 20; (b) the rank whose response is nearest to that half. {ONE} and the mean response at rank 1 is below zero for the shapes. Tolerance 1 rank, the resolution at which a discrete rank can be read.",
[E("half-maximum rank, SUA, shapes",17,1,"rank"),E("half-maximum rank, SUA, lines",16,1,"rank")],dep=["fig5-sua-ranking"])
c("fig5-scrambled-no-tuning","The ranking of the intact shapes and lines produces no significant tuning in the single-unit responses to the corresponding scrambled controls.",
"Results, Shape selectivity and spatial clustering, paragraph 1; Figure 5; Table 2 (SUA)",
"No significant tuning was present for the corresponding scrambled controls (see Table 2 for linear regression slopes)",
"A claim of absence, judged on the paper's test, the linear regression of the scrambled responses on the rank of the intact stimuli with its 95% confidence interval (Methods, Ranking), run on every channel's response at every rank. Reproduced when the interval of the slope includes zero for scrambled shapes and for scrambled lines; not reproduced when either excludes it. The slopes are reported either way (Table 2 prints -0.0008 and -0.0009). The interval Table 2 prints for scrambled lines (-0.289 to -0.0047) is far from symmetric about its slope and looks misprinted, so it is not recorded as a statistic. The regression on the 20 rank means is a variant.",
stats=[S(about="slope, ranking applied to scrambled shapes",test="linear regression",ci=(.95,-.0058,.0042))],dep=["fig5-sua-ranking"])
c("fig6ab-mua-ranking","Multi-unit responses in both patients show the same rank tuning for intact shapes and lines, and no comparable tuning for scrambled versions.",
"Results, Shape selectivity and spatial clustering, paragraph 1; Figure 6A and 6B; S2 Fig; Table 2 (MUA)",
"The results were highly similar for the MUA responses in both patients ( N = 46, Fig 6A and 6B and S2 Fig )",
f"As fig5-sua-ranking, over the multi-unit channels that prefer intact shapes (41 and 5). {NORM}. {REG}. {W}. {SAME}. Reproduced when, under one combination of readings, the four slopes are within tolerance and each exceeds its scrambled control's with 95% intervals apart; partially reproduced when only the difference holds in both patients. Slope tolerances are the half-widths of the intervals in Table 2. The slope and interval Table 2 prints for scrambled lines in patient 1 (0.1483, -0.0028 to -0.0056) contradict each other, so they are not used.",
[E("regression slope, MUA, shapes, patient 1",.049,.0042,"normalized response per rank"),E("regression slope, MUA, shapes, patient 2",.0623,.0062,"normalized response per rank"),E("regression slope, MUA, lines, patient 1",.0468,.0037,"normalized response per rank"),E("regression slope, MUA, lines, patient 2",.0469,.0037,"normalized response per rank")],
[S(about=a,test="linear regression",ci=(.95,l,h)) for a,l,h in [("slope, shapes, patient 1",.0448,.0531),("slope, scrambled shapes, patient 1",-.0064,.0011),("slope, shapes, patient 2",.0561,.0685),("slope, scrambled shapes, patient 2",-.0098,.0087),("slope, lines, patient 1",.0431,.0505),("slope, lines, patient 2",.0432,.0506),("slope, scrambled lines, patient 2",-.0047,.0194)]],["fig2cd-mua-prefer-intact"])
c("high-gamma-shape-selective","High-gamma responses are selective among individual intact shapes on 15 of 109 channels in patient 1 and 72 of 242 in patient 2.",
"Results, Shape selectivity and spatial clustering, paragraph 2; Figure 6C and 6D",
"The high-gamma responses to intact shapes were equally selective ( Fig 6C and 6D ; one-way ANOVA with factor stimulus number, for shapes: p < 0.05 in 15/109 for patient 1; 72/242 channels for patient 2)",
f"One-way ANOVA with factor stimulus number over the 20 intact shapes at p < 0.05, on the channels of high-gamma-channels-prefer-intact. {HG}. {HW}. {ONE}. The share expected by chance is 5%.",
[E("shape-selective high-gamma channels, patient 1 (of 109)",15),E("shape-selective high-gamma channels, patient 2 (of 242)",72)],dep=["high-gamma-channels-prefer-intact"])
CH="The channels entered are not stated. Readings: (a) those preferring intact stimuli (109 and 242), as for single units; (b) all visually responsive ones"
c("fig6cd-high-gamma-ranking","High-gamma power rises with the rank of the intact shapes and lines in both patients, far more steeply than for the scrambled versions given the same ranking.",
"Results, Shape selectivity and spatial clustering, paragraph 2; Figure 6C and 6D; S2 Fig; Table 2 (LFP)",
"The most effective intact shape elicited 3 to 4 times more high-gamma activity than the least-preferred shape ... and no significant tuning was present for the corresponding scrambled controls",
f"{HG}. {HW}. {CH}. {REG}. {SAME}. Reproduced when, under one combination of readings, the four slopes are within tolerance and each exceeds its scrambled control's with 95% intervals apart; partially reproduced when only the difference holds in both patients. Slope tolerances are the half-widths of the intervals in Table 2.",
[E("regression slope, high-gamma, shapes, patient 1",.1015,.0083,"normalized power per rank"),E("regression slope, high-gamma, shapes, patient 2",.0892,.0058,"normalized power per rank"),E("regression slope, high-gamma, lines, patient 1",.0974,.0107,"normalized power per rank"),E("regression slope, high-gamma, lines, patient 2",.0919,.0099,"normalized power per rank")],
[S(about=a,test="linear regression",ci=(.95,l,h)) for a,l,h in [("slope, shapes, patient 1",.0932,.1097),("slope, scrambled shapes, patient 1",-.0129,-.0026),("slope, shapes, patient 2",.0834,.095),("slope, scrambled shapes, patient 2",-.0027,.0031),("slope, lines, patient 1",.0867,.108),("slope, scrambled lines, patient 1",-.0094,-.0024),("slope, lines, patient 2",.082,.1018),("slope, scrambled lines, patient 2",-.0043,.0034)]],["high-gamma-channels-prefer-intact"])
c("fig6cd-high-gamma-range","The most effective intact shape evokes 3 to 4 times more high-gamma power than the least effective, and the half-maximum response falls at rank 15 in both patients.",
"Results, Shape selectivity and spatial clustering, paragraph 2; Figure 6C and 6D",
"The most effective intact shape elicited 3 to 4 times more high-gamma activity than the least-preferred shape (half-maximum response for rank 15 in both patients)",
"From the average ranked curves of fig6cd-high-gamma-ranking, with its readings. The ratio is the power at rank 20 over that at rank 1, and holds inside 2.7 to 4.4 (the reported range widened by 10% of each bound). 'Half-maximum' on power normalized to a baseline of 1 is open. Readings: (a) half of the power at rank 20; (b) halfway from the baseline of 1 to the power at rank 20; (c) halfway between ranks 1 and 20; each taken as the first rank at or above, or nearest to, that level. Ranks count from the least effective stimulus as in Figure 6; counting from the most effective is run as another reading. Reproduced when, under one combination of readings, ratio and rank hold in both patients; partially reproduced when only one of the two does, or only in one patient. Tolerance 1 rank, the resolution at which a discrete rank can be read.",
[E("half-maximum rank, high-gamma, shapes, patient 1",15,1,"rank"),E("half-maximum rank, high-gamma, shapes, patient 2",15,1,"rank")],dep=["fig6cd-high-gamma-ranking"])
c("fig6cd-scrambled-no-tuning","High-gamma power shows no significant tuning for the scrambled controls when they are ordered by the ranking of the intact shapes.",
"Results, Shape selectivity and spatial clustering, paragraph 2; Figure 6C and 6D; Table 2 (LFP)",
"no significant tuning was present for the corresponding scrambled controls",
"A claim of absence, judged on the paper's test, the linear regression of the scrambled-shape responses on the rank of the intact shapes with its 95% confidence interval (Methods, Ranking), on every channel's response at every rank, over the channels preferring intact stimuli. Reproduced when the slope's interval includes zero in both patients; not reproduced when either excludes it or lies above zero. The slopes are reported either way. In Table 2 itself the interval of patient 1 (-0.0129 to -0.0026) excludes zero on the negative side, so the paper's sentence and its table disagree on a strict reading; a slope that is not positive, which is what tuning in the direction of the ranking would need, is shown as a variant.",
stats=[S(about="slope, scrambled shapes, patient 1",test="linear regression",ci=(.95,-.0129,-.0026)),S(about="slope, scrambled shapes, patient 2",test="linear regression",ci=(.95,-.0027,.0031))],dep=["fig6cd-high-gamma-ranking"])
c("high-gamma-scrambling-clustered","Sensitivity to image scrambling differs between electrodes 400 microns apart. For most selective channels, high-gamma responses show a main effect of position among neighboring electrodes, or an interaction of position with scrambling.",
"Results, Shape selectivity and spatial clustering, paragraph 3; insets of Figure 6",
"In the large majority of the channels, the main effect of position (patient 1: N = 108/109; patient 2: N = 235/240) or the interaction between the factors scrambling and position (patient 1: N = 57/109; patient 2: N = 205/240) were significant",
f"Per selective channel, a two-way ANOVA of single-trial high-gamma responses with factors scrambling (scrambled, nonscrambled) and position, at p = 0.05 (Methods, D-prime, paragraph 2). {POS}. {HG}. {HW}. {ONE}. Partially reproduced when more than half of the channels in both patients have a main effect of position but a count is missed. The paper gives 240 channels for patient 2 here and 242 above, without explanation.",
[E("channels with a main effect of position, patient 1 (of 109)",108),E("channels with a main effect of position, patient 2 (of 240)",235),E("channels with a scrambling by position interaction, patient 1 (of 109)",57),E("channels with a scrambling by position interaction, patient 2 (of 240)",205)],dep=["high-gamma-channels-prefer-intact"])
c("mua-scrambling-clustered","Multi-unit activity shows the same local differences in sensitivity to image scrambling between neighboring electrodes.",
"Results, Shape selectivity and spatial clustering, paragraph 3; insets of Figure 6A and 6B",
"were significant (p < 0.05, highly similar results were found for MUA)",
f"The two-way ANOVA of high-gamma-scrambling-clustered on multi-unit responses of the channels that prefer intact shapes. {POS}. {W}. No numbers are given. Reproduced when, under one combination of readings, more than half of the channels in each patient have a main effect of position or an interaction at p < 0.05, the meaning of the 'large majority' the sentence refers to; partially reproduced when in one patient only.",dep=["fig2cd-mua-prefer-intact"])
c("fig6-shape-preference-clustered","Shape preference differs between an electrode and its neighbors 400 microns away. Ranking the neighbors' responses by the center electrode's preferences gives a much shallower slope than for the center electrode, for multi-unit activity and for high-gamma power.",
"Results, Shape selectivity and spatial clustering, paragraph 4; Figure 6 (green lines); Table 2 (neighbors)",
"The shape preference differed markedly between each center electrode and its neighbors ( Fig 6A–6D , see Table 2 ), indicating that the shape preference of human LOC neurons is clustered on a submillimeter scale",
f"For each center electrode, the intact shapes are ranked by its responses, the ranking is applied to each neighbor separately, and the neighbors' ranked responses are averaged (Methods, Ranking). Neighbors are the 8 adjacent electrodes, or 5 at the edge. {REG}. The text says 'each responsive channel', the ranking elsewhere uses selective channels; both are run. {W}; for high-gamma the windows of fig6cd-high-gamma-ranking. Reproduced when, under one combination of readings, the neighbor slope for shapes is below the center slope with 95% intervals apart for both signals in both patients and the four neighbor slopes are within tolerance; partially reproduced when the difference holds but a slope is missed. Tolerances are the half-widths of the intervals in Table 2. The center slope is raised by ranking and testing on the same trials, which the neighbor slope is not; a split of the trials is shown as a variant.",
[E("regression slope, neighbors, MUA, shapes, patient 1",.0072,.0029,"normalized response per rank"),E("regression slope, neighbors, MUA, shapes, patient 2",.0082,.0072,"normalized response per rank"),E("regression slope, neighbors, high-gamma, shapes, patient 1",.041,.0048,"normalized power per rank"),E("regression slope, neighbors, high-gamma, shapes, patient 2",.0285,.0025,"normalized power per rank")],
[S(about=a,test="linear regression",ci=(.95,l,h)) for a,l,h in [("slope, neighbors, MUA, patient 1",.0043,.0101),("slope, neighbors, MUA, patient 2",.001,.0153),("slope, neighbors, high-gamma, patient 1",.0362,.0458),("slope, neighbors, high-gamma, patient 2",.026,.0309)]],["fig6ab-mua-ranking","fig6cd-high-gamma-ranking"])
RF="Responses are averaged over the stimulus presentation for each of the 25 positions and filtered with a Gaussian of sigma 0.5 (Methods, RFs). The unit of sigma is not stated. Readings: (a) grid positions; (b) degrees, which leaves a grid this coarse nearly unchanged. The RF test's presentation time is not stated; the time in the data is used"
c("fig7a-rf-size","Receptive fields of LOC single neurons are large, 473 square degrees on average.",
"Results, Receptive fields; Figure 7A; Discussion, paragraph on RF properties",
"The 4 example neurons recorded in patient 1 ( Fig 7A ) clearly demonstrate that the RFs were relatively large (average surface area 473 degree 2 ) and covered both the ipsi- and the contralateral hemifield",
f"{RF}. RF size is the area of the interpolated map (50 x 30 degrees) with a response above 50% of the maximum (Methods, RFs). The interpolation method is not stated. Readings: (a) linear; (b) cubic; (c) nearest position. The neurons averaged are open. Readings: (a) the 4 examples, as the Results say, testable only if the dataset names them; (b) all visually responsive single units, as the Discussion's 'average RF size in LOC' allows. {ONE}.",
[E("average RF area, single units",473,None,"square degrees")])
c("rf-preferred-hemifield","Of 46 visually responsive single neurons, 24 respond maximally in the contralateral hemifield, 13 in the ipsilateral hemifield and 9 on the midline, 3 of these at the fovea.",
"Results, Receptive fields",
"Out of 46 visually responsive single neurons (stimulus versus baseline, p < 0.05, permutation test), 24 (52%) responded maximally in the contralateral hemifield, 13 (28%) in the ipsilateral hemifield, and 9 neurons responded maximally at the midline (3 of which were at the fovea)",
f"Contralateral is the left hemifield (right-hemisphere array). The grid is 5 by 5 with its middle column on the vertical midline and its center at the fovea (Figure 7). Responsive by permutation test at p < 0.05, stimulus against baseline. Readings: (a) all positions pooled; (b) the best position. {B}. {RF}. Whether the maximum is taken before or after the filter is open, and both are run. {ONE}. Partially reproduced when the contralateral count is the largest but a count is missed. {CTOL}",
[E("visually responsive single units, RF test",46),E("units with a contralateral maximum",24),E("units with an ipsilateral maximum",13,1.3),E("units with a midline maximum",9,1),E("units with a foveal maximum",3,1)])
c("rf-bilateral-units","Six single neurons respond in both hemifields at more than half of their maximal response.",
"Results, Receptive fields","Six neurons showed bilateral responses (i.e., >50% of the maximal response)",
f"Over the units of rf-preferred-hemifield. A unit is bilateral when at least one position in each hemifield, the midline column left out, has a response above 50% of its maximum. {RF}. Whether the filtered or unfiltered map is used is open, and both are run. {ONE}. {CTOL}",
[E("single units with bilateral responses",6,1)],dep=["rf-preferred-hemifield"])
c("fig7-average-rf-bilateral","The average receptive field includes the fovea and extends into both hemifields, for single units in patient 1 and for high-gamma power in both patients.",
"Results, Receptive fields; Figure 7A (rightmost panel) and 7B",
"The average RF (rightmost panel in Fig 7A ) at the single-neuron level included the fovea and the ipsilateral hemifield ... in both patients, the high-gamma RF contained the center of the visual field, and visual responses (at >50% of the maximum response) were present both contra- and ipsilaterally",
f"{RF}. Each channel's map is normalized to its maximum response (legend of Figure 7), then averaged over visually responsive channels. {HG}. Whether 50% of the maximum for high-gamma is taken on normalized power (baseline 1) or on power less 1 is open, and both are run; on normalized power almost any map passes. Reproduced when, under one combination of readings, the foveal position and at least one ipsilateral position exceed 50% of the maximum of the average single-unit map, and the foveal, one contralateral and one ipsilateral position exceed it in the high-gamma map of each patient; partially reproduced when some of the three maps do so.",dep=["rf-preferred-hemifield"])
c("fig8b-array-near-stereo-activation","In both patients the array lay close to the fMRI activation evoked by binocular disparity in the LOC.",
"Results, Three-dimensional structure selectivity, paragraph 1; Figure 8B",
"The fMRI results demonstrate that the microelectrode arrays, indicated by the white crosshair, were indeed implanted close to the hotspot of the disparity-related fMRI activations in the LOC",
"SPM12 analysis as in fig1-array-in-loc, contrast [curved stereo + flat stereo] - [curved control + flat control] at p < 0.05, FWE corrected (Methods, Stereo). 'Close to' has no numeric definition. Readings: (a) an above-threshold voxel within the 4 x 4 mm footprint of the array; (b) one within 5 mm, the smoothing kernel. Reproduced when one reading holds in both patients, partially reproduced when it holds in one. The distances to the nearest above-threshold voxel and local maximum are reported.")
c("fig8c-example-neuron","An example single neuron prefers convex to concave surfaces at all three positions in depth (average d' 0.73), starts to respond only 100 ms after onset and peaks after 250 ms.",
"Results, Three-dimensional structure selectivity, paragraph 2; Figure 8C (left)",
"preferred convex over concave shapes at all 3 positions in depth (average d′ = 0.73), indicating 3D structure (i.e., higher-order disparity) selectivity. Notice that this neuron did not start to respond until 100 ms after stimulus onset and reached its peak activity only after 250 ms",
f"The paper does not say which unit this is. Tested only on a unit the dataset or its documentation names as this example; otherwise a unit found by its values is shown as a description. {DP}. {W3}. {BIN}. {ONE} and convex exceeds concave at each depth. {LTOL}",
[E("d' averaged over depths, example neuron",.73),E("response onset, example neuron",100,25,"ms"),E("peak time, example neuron",250,25,"ms")])
c("fig8c-3d-selective-units","Of 39 visually responsive single neurons in the stereo test, 16 (41%) are selective for 3D structure, 8 of them preferring convex.",
"Results, Three-dimensional structure selectivity, paragraph 2; Figure 8C (middle)",
"In total, we recorded 39 visually responsive single neurons in this test, 16 (41%) of which showed 3D-structure selectivity (i.e., a main effect of stereo and/or a significant interaction between stereo and position in depth with no reversal in selectivity [ 31 ]). For these 16 selective neurons (8 preferring convex)",
f"{SEL3}. Responsive by permutation test of stimulus against baseline at p < 0.05, as the paper states for its other tests. {W3}. {B}. {ONE}. {CTOL}",
[E("visually responsive single units, stereo test",39),E("3D-structure-selective single units",16),E("selective single units preferring convex",8,1)])
c("fig8c-selectivity-across-depth","The 3D-structure-selective single units and multi-unit sites keep their preference at every position in depth.",
"Results, Three-dimensional structure selectivity, paragraph 2; Figure 8C (middle and right)",
"This population of LOC neurons preserved its selectivity at every position in depth, as did the MUA",
f"{NORM}. Average response of the selective units, and of the selective multi-unit sites, to the preferred and nonpreferred surface at each depth. No test is named for this sentence. Readings: (a) preferred exceeds nonpreferred in the mean at each depth, as Figure 8C shows; (b) it does so at p < 0.05 by the paper's permutation test. {W3}. The preferred surface is the one with the higher mean over the three depths. Reproduced when both readings hold at all three depths for both signals; partially reproduced when only (a) does, or only for one signal. The preference is defined on the same trials and the selection excludes reversals, so (a) is favored by construction; the notes say so.",dep=["fig8c-3d-selective-units","fig8c-mua-convex"])
c("fig8c-mua-convex","Of 21 multi-unit sites selective for 3D structure, 14 (67%) prefer convex surfaces.",
"Results, Three-dimensional structure selectivity, paragraph 2; Figure 8C (right)",
"as did the MUA ( N = 21 sites, right panel in Fig 8C ; 14 [67%] selective for convex)",
f"{SEL3}. {W3}. The panel is labeled patient 1, the text does not limit the sites to one patient. Readings: (a) patient 1; (b) both patients. {ONE}. {CTOL}",
[E("3D-structure-selective multi-unit sites",21),E("selective multi-unit sites preferring convex",14)])
c("3d-latencies","For stereo stimuli the population of single and multi-units responds at 125 ms and becomes selective for 3D structure only at 275 ms.",
"Results, Three-dimensional structure selectivity, paragraph 2; Discussion, paragraph beginning 'Overall'",
"the population (SUA and MUA combined) response latency (125 ms) and the latency of the 3D-structure selectivity (275 ms) were relatively long",
f"Latency definitions as in sua-response-latency and sua-selectivity-latency (Methods, Spike rate analysis), on the average normalized response of the selective single units and multi-unit sites combined. {BIN}. The standard error may be (a) over units and sites or (b) over trials. The response may be that to (a) the preferred surface or (b) all stimuli. The Discussion prints 225 ms for the same selectivity latency; a result within 25 ms of 275 or of 225 is accepted, and the notes say which. Reproduced when, under one combination of readings, both latencies hold; partially reproduced when only selectivity later than response holds. {LTOL} The comparison with monkey ITC rests on published values and is not tested.",
[E("population response latency, stereo test",125,25,"ms"),E("population 3D-structure selectivity latency",275,25,"ms")],dep=["fig8c-3d-selective-units","fig8c-mua-convex"])
c("high-gamma-3d-selective","High-gamma responses are selective for 3D structure on 15% of visually responsive channels in patient 1 (8 sites, 50%, preferring convex) and 20% in patient 2 (27 sites, 79%, preferring convex).",
"Results, Three-dimensional structure selectivity, paragraph 2; S3 Fig",
"both patients showed significant 3D-structure–selective high-gamma responses (15% of visually responsive channels in patient 1, 20% in patient 2, example channel in Fig 8D , average high-gamma selectivity of 3D-structure–selective sites is shown for both patients in S3 Fig ; in patient 1, 8 sites [50%] preferred convex, in patient 2, 27 sites [79%] preferred convex)",
f"{SEL3}. {HG}. {HW3}. Visually responsive by permutation test of high-gamma power against baseline at p < 0.05, as in high-gamma-responsive. The numbers of selective channels are not printed; the shares imply 16 and 34. {ONE}. Partially reproduced when more channels than the 5% expected by chance are selective in both patients but a value is missed. {CTOL}",
[E("3D-structure-selective channels, patient 1",15,None,"% of responsive channels"),E("3D-structure-selective channels, patient 2",20,None,"% of responsive channels"),E("selective channels preferring convex, patient 1",8,1),E("selective channels preferring convex, patient 2",27),E("share preferring convex, patient 1",50,None,"%"),E("share preferring convex, patient 2",79,None,"%")])
c("fig8d-example-channel","An example high-gamma channel of patient 2 is selective for convex surfaces at all three positions in depth.",
"Figure 8D and its legend","This site is selective for convex shapes across different positions in depth",
f"The paper does not say which channel this is. Tested only on a channel the dataset or its documentation names as this example. {HG}. {HW3}. Reproduced when high-gamma power is higher for convex than for concave at each depth and the channel is 3D-structure selective as in high-gamma-3d-selective.",dep=["high-gamma-3d-selective"])
c("stereo-behavior","Performance and reaction times do not differ between convex and concave surfaces, and both patients are more than 90% correct.",
"Results, Three-dimensional structure selectivity, paragraph 2; Methods, Stereo test",
"There was no difference in behavioral performance (percent correct), and the reaction times were similar for convex and concave shapes in both patients (one-way ANOVA with factor condition: F[5] = 1.07, p = 0.38)",
"A claim of absence, judged on the paper's test, a one-way ANOVA of reaction time with factor condition, whose 5 degrees of freedom are the 6 combinations of surface and depth. One F is printed for both patients, so their trials are pooled. Threshold p < 0.05, as elsewhere in the paper. Reproduced when the ANOVA is not significant and each patient is above 90% correct (Methods, Stereo test); not reproduced when the ANOVA is significant; partially reproduced when only the accuracy fails. Shown as variants are the ANOVA per patient, the direct comparison of convex with concave, and the same ANOVA on percent correct, for which the paper names no separate test. The reaction time is that of the button press after stimulus offset.",
stats=[S(about="reaction time over the 6 conditions",test="one-way ANOVA with factor condition",statistic="F[5] = 1.07",p=.38)])
c("fig9-3d-preference-clustered","High-gamma 3D-structure preference is local to individual electrodes. Among selective channels, 94% in patient 1 and 97% in patient 2 show a main effect of neighboring channel, and 2 and 5 channels an interaction with stereo.",
"Results, Three-dimensional structure selectivity, paragraph 3; Figure 9",
"A two-way ANOVA with factors neighboring channel and stereo (convex or concave) indicated a significant clustering of the 3D-structure preference in the large majority of selective channels (94% and 97% of stereo-selective neurons with a main effect of factor ‘neighboring channel’ in patients 1 and 2, respectively, and with 2 and 5 channels, respectively, showing an interaction between channel and stereo in these two patients)",
f"Per selective channel, a two-way ANOVA of single-trial high-gamma responses with factors neighboring channel and stereo, at p = 0.05 (Methods, D-prime, paragraph 2, for the same analysis of scrambling). {POS}. {HG}. {HW3}. {ONE}. Partially reproduced when more than half of the selective channels in both patients have the main effect but a value is missed. Interaction counts have a tolerance of 1, because the set of selective channels can differ by a borderline channel. A main effect of channel shows that response strength differs between electrodes; only the interaction shows that the preference does, and the notes say so.",
[E("selective channels with a main effect of neighboring channel, patient 1",94,None,"%"),E("selective channels with a main effect of neighboring channel, patient 2",97,None,"%"),E("selective channels with a channel by stereo interaction, patient 1",2,1),E("selective channels with a channel by stereo interaction, patient 2",5,1)],dep=["high-gamma-3d-selective"])
HEAD=open(sys.argv[1]).read()
o=[HEAD.rstrip()]
def blk(k,t,ind):
    o.append(f"{ind}{k}: >-"); o.extend(textwrap.wrap(t,96,initial_indent=ind+"  ",subsequent_indent=ind+"  ",break_on_hyphens=False,break_long_words=False))
def scal(v): return '"'+v.replace('"','\\"')+'"' if isinstance(v,str) else repr(v)
for x in C:
    o.append(f"- id: {x['id']}"); blk("statement",x['st'],"  "); blk("source",x['src'],"  "); blk("quote",x['q'],"  ")
    if x['stats']:
        o.append("  statistics:")
        for s in x['stats']:
            f=True
            for k in ("about","test","statistic","p","p_relation","corrected","n","ci"):
                if k not in s: continue
                pre="  - " if f else "    "; f=False
                if k=="ci": o.append(f"{pre}ci:"); o+= [f"      {a}: {b}" for a,b in zip(("level","low","high"),s[k])]
                else: o.append(f"{pre}{k}: {scal(s[k])}")
    if x['dep']: o.append("  depends_on:"); o+=[f"  - {d}" for d in x['dep']]
    if x['exp']:
        o.append("  expected:")
        for q,v,t,u in x['exp']:
            o+= [f"  - quantity: {scal(q)}",f"    value: {v}",f"    tolerance: {t}"]+([f"    unit: {scal(u)}"] if u else [])
    blk("criterion",x['crit'],"  ")
open(sys.argv[2],"w").write("\n".join(o)+"\n")
ids={x['id'] for x in C}; print("bad deps",[d for x in C for d in x['dep'] if d not in ids]); print(len(C),sum(bool(x['stats']) for x in C),sum(bool(x['exp']) for x in C))
E
cat > $TMPDIR/head.txt <<'E'
# Claims for Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen & Theys (2019),
# PLoS Biology, "Single-cell selectivity and functional architecture of human lateral occipital
# complex". Data in DRYAD:qd4vd71.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC6759181, JATS flattened),
# with its Methods and the legends of S1 to S4 Fig, which are the whole supplement. The formula
# for d' was also read in the publisher's XML, and Figures 2, 3, 5, 6, 7, 8 and 9 were viewed on
# the publisher's site for axes and conventions only. No expected value was measured from a figure.
#
# Code: the paper links to none. It says only "custom-written Matlab (MathWorks, MA) software",
# with SPM12, FieldTrip and Plexon Offline Sorter 4. So every choice the text omits stays open.
#
# Data the paper used: two patients with refractory epilepsy, each with one 96-channel Utah array
# (4 x 4 mm, 400 micron spacing). Patient 1, 28-year-old female, right LOC, MNI 55, -71, 1;
# patient 2, 44-year-old male, left LOC, MNI -55, -77, 6.
#   - LOC localizer: 20 shapes, 20 line drawings and scrambled versions of each, 8.5 degrees,
#     200 ms fixation, 500 ms stimulus, 100 ms interval. Patient 1, 2 sessions, 174 channels;
#     patient 2, 285 channels (sessions not stated).
#   - RF mapping: one intact shape at 25 positions (5 x 5) over 50 x 30 degrees.
#   - Stereo test: convex and concave surfaces at 3 positions in depth, 1,000 ms, categorized by
#     button press; "2 recording sessions", single units on 52 channels in patient 1.
#   - Signals: LFP at 1,000 Hz (low-pass 125 Hz), multi-unit spikes (both patients), sorted single
#     units (patient 1 only), electrode positions on the array, reaction times and accuracy.
#   - fMRI of both patients: LOC localizer and stereo localizer, 3 T, with anatomical MRI and CT.
#
# Where the paper contradicts itself or looks misprinted (details in the criteria):
#   - The 3D-structure selectivity latency is 275 ms in the Results and 225 ms in the Discussion.
#   - Patient 2 has 242 scrambling-selective high-gamma channels in one place and 240 in another.
#   - Table 2, scrambled lines, patient 1: the SUA interval (-0.289 to -0.0047) and the MUA slope
#     and interval (0.1483, -0.0028 to -0.0056) cannot be right as printed.
#   - "No significant tuning" for scrambled controls, yet Table 2's high-gamma interval for
#     scrambled shapes in patient 1 excludes zero.
#
# Not written as claims: the conclusion that this part of LOC sits high in the visual hierarchy and
# resembles monkey area TE, which compares these results with published monkey work; and the overlap
# of the two localizers (S4 Fig), which the paper shows without stating a finding.
schema_version: 2
paper: doi:10.1371/journal.pbio.3000280
claims:
E
grep -o '<surname>[^<]*' $TMPDIR/p/a.xml | head -8
python3 $TMPDIR/gen.py $TMPDIR/head.txt claims/decramer-2019.yaml && python tools/claims_check.py claims/decramer-2019.yaml paper/*.txt; grep -n "—\|[Rr]ather" claims/decramer-2019.yaml; git status --short; wc claims/decramer-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('claims/decramer-2019.yaml'))
for c in d['claims']:
    t=c['criterion']
    if re.search(r'\.\.|\. \.|,,|\. and ',t): print('PUNCT',c['id'])
for i in ('fig2a-example-neuron','fig2b-half-prefer-intact','rf-bilateral-units','3d-latencies'):
    print(i,'\n',[c for c in d['claims'] if c['id']==i][0]['criterion'],'\n')
E
sed -n 95,150p claims/decramer-2019.yaml
```

```
fig2a-example-neuron 
 The paper does not say which unit this is. The claim is tested only on a unit the dataset or its documentation names as this example; searching all units for the printed values would be circular and is shown only as a description. Test: permutation test as in the Methods (Spike rate analysis), trials redistributed over the conditions 1,000 times and the difference between two conditions compared with the actual one, at p < 0.05. The spike count window for the tests is not stated. Readings: (a) 50 to 300 ms after onset, the window the Methods (Spike rate analysis) give for normalization; (b) the whole stimulus presentation, the window the Methods (RFs) give for the RF maps. The baseline window for spikes is not stated. Readings: (a) the 200 ms fixation period before onset (Methods, LOC localizer; the time axis of Figure 2 starts at -200 ms); (b) the 100 ms before onset that the Methods (LFP analysis) use for the LFP. d' is the difference of the two mean responses over sigma (Methods, D-prime). Sigma is printed as a root of the summed variances 'over 2', and can be read as (a) the root of half the sum, or (b) half the root of the sum. Latencies as in sua-response-latency and sua-selectivity-latency. Reproduced when, under one combination of these readings, every expected value is within tolerance and both tests are significant. Latencies have a tolerance of 25 ms, half of the 50 ms bin that limits their resolution. 

fig2b-half-prefer-intact 
 Among the units of fig2b-responsive-units, a permutation test as in the Methods (Spike rate analysis), trials redistributed over the conditions 1,000 times and the difference between two conditions compared with the actual one, at p < 0.05. Which intact stimuli are compared is open. Readings: (a) shapes and outlines pooled against both scrambled sets, as in the fMRI contrast; (b) shapes against scrambled shapes only. The spike count window for the tests is not stated. Readings: (a) 50 to 300 ms after onset
[... 63 more lines not kept]
```

**Agent**

I wrote `claims/decramer-2019.yaml` with 41 claims, and the checker reports 0 problems. Nothing was committed, and I did not open the dataset's files.

**Text read**
- I read the version of record (PMC6759181 text) with its full Methods. The supplement is S1 to S4 Fig; I read the legends only.
- There was no PDF under `paper/`. I fetched the publisher's XML for the d′ formula and viewed Figures 2, 3 and 5 to 9 on the PLOS site. I used them for axes and conventions only; no expected value was measured from a figure.
- The paper links no analysis code, only "custom-written Matlab", so nothing settles what the Methods omit.

**Counts**

| | Claims |
|---|---|
| Total | 41 |
| With a quote | 41 (none inferred) |
| With statistics | 11 |
| With expected values | 27 |
| With a criterion | 41 |

**Details left open, with the readings named**
- **Spike window:** 50 to 300 ms, or the whole presentation.
- **High-gamma window:** 0 to 400 ms (0 to 900 ms for stereo), or 50 to 300 ms.
- **Spike baseline:** 200 ms or 100 ms before onset.
- **d′ sigma:** root of half the summed variances, or half the root of the sum.
- **Permutation tests:** one-sided or two-sided. For averages, trial labels or channel means are permuted.
- **Comparison set:** shapes and outlines pooled, or shapes only.
- **Responsive for spikes:** tested on intact shapes, or on all conditions.
- **High-gamma channel threshold:** p < 0.001 or p < 0.05.
- **LFP artifact cut:** 95th percentile per channel, or over all channels.
- **Latencies:** bin centre, bin start, or 25 ms steps. The standard error is over trials, bins or units, depending on the claim.
- **Ranking:** regression on every channel's response or on the 20 means. Several half-maximum definitions are named.
- **Position ANOVA:** three sets of factor levels.
- **3D structure:** two meanings of "no reversal in selectivity".
- **Receptive fields:** the unit of the Gaussian sigma, the interpolation method, and which neurons are averaged.
- **Terms with no definition:** "broad-band" and its correction, "lower frequency bands", "in the hotspot" and "close to the hotspot".

**Contradictions in the paper, noted in the file**
- 3D selectivity latency is 275 ms in the Results and 225 ms in the Discussion. Either is accepted.
- Patient 2 has 242 selective channels in one place and 240 in another.
- Two Table 2 entries for scrambled lines in patient 1 look misprinted and are not used.
- The paper reports "no significant tuning" for scrambled controls, but one Table 2 interval excludes zero.

**Missing from the paper**
- The example neurons (Figures 2A, 4, 7A and 8C) and the example channel (8D) are not identified. Claims resting only on them can be tested only if the dataset names them.
- The spike-sorting settings and the receptive-field presentation time are not given.
- There are no numbers for multi-unit clustering, and the counts of 3D-selective high-gamma channels appear only as percentages.

## End of run

22 turns, 7 minutes, $1.65 at API prices, result: success.
