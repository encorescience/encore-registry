# decramer-2019 · claims-check · run 52141333483

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt claims/decramer-2019.yaml; python tools/claims_check.py claims/decramer-2019.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/decramer-2019.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen & Theys (2019),
2	# PLoS Biology, "Single-cell selectivity and functional architecture of human lateral occipital
3	# complex". Data in DRYAD:qd4vd71.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
6	#
7	# Text read: the version of record, full text from PubMed Central (PMC6759181, JATS flattened),
8	# with its Methods and the legends of S1 to S4 Fig, which are the whole supplement. The formula
9	# for d' was also read in the publisher's XML, and Figures 2, 3, 5, 6, 7, 8 and 9 were viewed on
10	# the publisher's site for axes and conventions only. No expected value was measured from a figure.
11	#
12	# Code: the paper links to none. It says only "custom-written Matlab (MathWorks, MA) software",
13	# with SPM12, FieldTrip and Plexon Offline Sorter 4. So every choice the text omits stays open.
14	#
15	# Data the paper used: two patients with refractory epilepsy, each with one 96-channel Utah array
16	# (4 x 4 mm, 400 micron spacing). Patient 1, 28-year-old female, right LOC, MNI 55, -71, 1;
17	# patient 2, 44-year-old male, left LOC, MNI -55, -77, 6.
18	#   - LOC localizer: 20 shapes, 20 line drawings and scrambled versions of each, 8.5 degrees,
19	#     200 ms fixation, 500 ms stimulus, 100 ms interval. Patient 1, 2 sessions, 174 channels;
20	#     patient 2, 285 channels (sessions not stated).
[... 1526 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 32500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +32501 paper/*.txt | head -c 32500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -h -A12 "^checks" claims/*.yaml | head -40; ls papers/datasets/decramer-2019.yaml && cat papers/datasets/decramer-2019.yaml
```

```
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added a contradiction the list lacked. The Results (paragraph 6) call 16 s the shortest run of all sessions, while the code's comment gives fixed distances from 525 cm, which take 10.7 to 15 s at the paper's speeds.
  - cells-analysed, criterion. It named readings for three open details but not which of them the later claims use. They are now run under every combination, and where outcomes differ the combination closest to the paper's 444 and 235 cells decides, as an assumption. The rule is marked as the registry's.
  - figs1-fit-metric and figs1-pvalue-metric, statement. The Results say the proportions were maintained, and the criterion already required the two majorities, but the statement gave only the dependence. The majorities were added.
  - figs1-fit-metric, criterion. Added what the published author response says of the threshold (0.5 on the ratio, only part of the cells classified, no overlap between classes). The criterion had called the paper silent on overlap. The deciding reading is unchanged.
  - figs1-peak-based, criterion. "The same cells are used" is in neither the paper nor the code. AnalyzePopulation.m applies its filters anew to the peak-based results, so its filter on the mean onset acts on the mean peak time. The criterion now says so.
  - fig3c-shuffle, criterion. Added how runs shorter than 16 s are treated (NeuronFiringTimeVsDistance.m stops at treadmill stop), and how the combinations of readings give one outcome, which was not said.
  - Not settled, fig2-time-and-distance-cells. The paper sets no count for "some cells". Two of each kind is the number of examples in Figure 2, a low bar among 679 cells tested at p < 0.05, so a reproduced outcome is weak evidence.
--
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000280.txt",
 "limit": 420,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000280.txt",
 "offset": 421
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs && cd $TMPDIR/figs && for g in 002 003 005 006 007 008; do curl -sSL -m 60 -o g$g.png -w "%{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/plosbiology/article/figure/image?size=large&id=10.1371/journal.pbio.3000280.g$g"; done; file *
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR/figs
```

```
/tmp/claude-1001
g002.png
g003.png
g005.png
g006.png
g007.png
g008.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g002.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g003.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g005.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g006.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g007.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g008.png"
}
```

Result: no output.

## Prompt

[Image: original 2230x657, displayed at 2000x589. Multiply coordinates by 1.11 to map to original image.]

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re,textwrap,yaml
P='claims/decramer-2019.yaml'
t=open(P).read()
def W(s): return textwrap.fill(s,96,initial_indent='    ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
def field(cid,f,fn):
    global t
    i=t.index(f'- id: {cid}\n'); j=t.find('\n- id: ',i); j=len(t) if j<0 else j+1
    b=t[i:j]
    m=re.search(rf'^  {f}: >-\n((?:    .*\n)+)',b,re.M); assert m,(cid,f)
    old=' '.join(m[1].split()); new=fn(old); assert new!=old
    t=t[:i]+b[:m.start(1)]+W(new)+'\n'+b[m.end(1):]+t[j:]
def rep(a,b):
    def g(s):
        assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
    return g
C='criterion'
def sub(cid,a,b): field(cid,C,rep(a,b))
def before(cid,a,x): sub(cid,a,x+' '+a)

before('fig1-array-in-loc',"'In the hotspot'","The Methods name no normalization to MNI space, so the coordinates apply only to images in that space. The first-level model is not described; SPM12's defaults are a standard choice, and the notes say so.")
before('sua-selectivity-latency','Bins are 50 ms',"The Results call it 'the first bin with significant response differences'; the Methods' definition decides, and a permutation test per bin is shown as a variant.")
sub('fig4-example-neuron','the mean rates of the 5 best shapes lie',"the unit's mean response is higher for intact than for scrambled images, for shapes and for lines, and the mean rates of the 5 best stimuli lie")
before('fig4-example-neuron','Reproduced when',"The 5 stimuli may be shapes (Figure 4B) or lines (Figure 4D), and both are run.")

NORM="The 'best condition' of the divisor is not defined for single stimuli. Readings: (a) the best single stimulus, which the mean below 1 at rank 20 in Figures 5 and 6 favors; (b) the best of the four conditions (shapes, lines and their scrambled versions). The divisor may be the raw rate, as the Methods print it, or the net rate, and both are run."
A="its best condition at 50 to 300 ms (Methods, Spike rate analysis)."
for c in('fig5-sua-ranking','fig6ab-mua-ranking'): sub(c,A,A+' '+NORM)
before('fig6-shape-preference-clustered','A linear regression of',"Multi-unit rates are normalized as in fig5-sua-ranking, with its readings.")
sub('fig5-sua-ranking','Slopes differ when their 95% intervals do not overlap (Methods, Ranking).',"The Methods (Ranking) say only that a 95% confidence interval was used to determine differences between coefficients. Two separate intervals that do not overlap are required here, which is the stricter form; the interval of the difference of slopes is shown as a variant.")
field('fig5-sua-ranking','quote',lambda s:"shape selectivity was nonetheless robust ... No significant tuning was present for the corresponding scrambled controls (see Table 2 for linear regression slopes)")
PTS="The paper does not say which points were regressed, so this choice is an assumption."
sub('fig5-scrambled-no-tuning',"run on every channel's response at every rank.","run on every channel's response at every rank. "+PTS)
sub('fig5-scrambled-no-tuning',"is far from symmetric about its slope and looks misprinted, so it is not recorded as a statistic.","excludes zero as printed, but it is far from symmetric about its slope and looks misprinted, so it is not recorded as a statistic. Bounds of -0.0047 and 0.0029 would be centered on the printed slope; that is a guess, not the paper's text.")
sub('fig6cd-scrambled-no-tuning',"over the channels preferring intact stimuli.","over the channels preferring intact stimuli. "+PTS)
sub('fig6cd-scrambled-no-tuning',"is shown as a variant.","is shown as a variant. The notes say whether the slopes and intervals match Table 2, since a result equal to the table is not reproduced by this rule because of the paper's own disagreement.")
sub('fig6cd-high-gamma-range',"Tolerance 1 rank,","Read by eye, Figure 6D has a ratio near 2.6 in patient 2, below the printed 3 to 4, so a miss there may be the paper's own inconsistency; the notes give the curve. Tolerance 1 rank,")
before('high-gamma-scrambling-clustered','The levels of the position',"Neighbors without a recorded channel are left out, a case the paper does not address.")
field('fig6-shape-preference-clustered',C,lambda s:s+" Table 2 also gives neighbor slopes for lines (multi-unit -0.0006 and 0.0007, high-gamma 0.0312 and 0.0305, patients 1 and 2); they are shown as a variant, as the text speaks of intact shapes.")
NET="Single-unit responses are net of baseline, as the scale of Figure 7A shows."
for c in('fig7a-rf-size','rf-bilateral-units','fig7-average-rf-bilateral'): before(c,"The RF test's presentation",NET)
sub('fig7-average-rf-bilateral',"is open, and both are run; on normalized power almost any map passes.","is not stated in the text. Figure 7B settles it for normalized power, since every position it marks as above 50% lies on a scale of about 1.2 to 1.7 (patient 1) and 1.5 to 2 (patient 2); power less 1 is a variant. On normalized power almost any map passes, and the notes say so. For the single units, Figure 7A does not mark the foveal position of the average map as above 50%, only the midline position just below it and two ipsilateral ones, though the text says the RF included the fovea. Readings for 'included the fovea' at the single-unit level: (a) the foveal position is above 50%; (b) the foveal position or a midline position next to it is.")
sub('fig7-average-rf-bilateral',"the foveal position and at least one ipsilateral position exceed 50% of the maximum of the average single-unit map,","the average single-unit map includes the fovea and has at least one ipsilateral position above 50% of its maximum,")
for c in('high-gamma-3d-selective','fig8d-example-channel','fig9-3d-preference-clustered'):
    sub(c,"Readings: (a) 0 to 900 ms, the 1,000 ms presentation less the discarded last 100 ms; (b) 50 to 300 ms, the window given for spikes.","Readings: (a) 0 to 700 ms, the part of the presentation Figure 8D shows; (b) 0 to 900 ms, the 1,000 ms presentation less a discarded last 100 ms; (c) 50 to 300 ms, the window given for spikes. The Methods (LFP analysis) say trials were at most 1 s long, which speaks against (b).")
before('fig8c-example-neuron','Bins are 50 ms',"Response onset is the Methods' latency of sua-response-latency, on the preferred surface; the peak is the bin with the highest mean rate. Both are taken from the mean over depths or at each depth, as the paper does not say, and both are run.")
for c in('fig8c-3d-selective-units','fig8c-mua-convex','high-gamma-3d-selective'):
    sub(c,"0.05 is used, as in every other test of the paper.","0.05 is used, as in the paper's other tests of single units and channels.")
sub('stereo-behavior',"so their trials are pooled.","so pooling their trials is inferred; the paper does not say it.")
def h(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
h('''#     scrambled shapes in patient 1 excludes zero.
''','''#     scrambled shapes in patient 1 excludes zero, as does the one for scrambled lines.
#   - Table 2, neighbors, lines, patient 2: the MUA slope (0.0007) is not the center of its
#     interval (-0.0116 to 0.0256), which would be 0.007.
#   - The average single-unit RF "included the fovea", yet Figure 7A does not mark the foveal
#     position as above 50% of the maximum.
#   - High-gamma for the best shape is "3 to 4 times" that for the worst, yet Figure 6D shows a
#     ratio of about 2.6 in patient 2 (read by eye).
''')
h('''which the paper shows without stating a finding.
''','''which the paper shows without stating a finding. The same holds for
# the average high-gamma response of the 3D-selective sites (S3 Fig), and for the repeat of the
# population analyses on two halves of the data (Methods, LFP analysis), whose result is not given.
''')
ch='''Header. Added three contradictions the list lacked (Table 2, neighbor slope for lines in patient 2; the fovea in Figure 7A; the ratio in Figure 6D), the second high-gamma interval that excludes zero, and two things not written as claims (S3 Fig and the split-half check).
fig1-array-in-loc, criterion. Added that the Methods give no MNI normalization and no first-level model, both unnamed before.
sua-selectivity-latency, criterion. Added the Results' other wording of the latency (first bin with a significant difference) as a variant. The Methods' definition still decides.
fig4-example-neuron, criterion. The statement says intact exceeds scrambled, but the criterion did not test it; added. The 5 best stimuli may be shapes or lines (Figure 4B and 4D); both are run.
fig5-sua-ranking, quote. The old quote described the method, not the finding. Replaced by the sentences that state it.
fig5-sua-ranking, fig6ab-mua-ranking, fig6-shape-preference-clustered, criterion. The divisor of the normalization was given as settled. The Methods do not say what the best condition is for single stimuli, or whether the net rate is meant, and the slopes depend on it. Readings named.
fig5-sua-ranking, criterion. Non-overlap of intervals was cited to the Methods, which say only that a 95% confidence interval was used. Now marked as the stricter form.
fig5-scrambled-no-tuning and fig6cd-scrambled-no-tuning, criterion. The points regressed are open in the paper, so the choice is marked as an assumption. The first now says that the interval printed for scrambled lines excludes zero. The second asks the notes to compare with Table 2.
high-gamma-scrambling-clustered, criterion. Added how neighbors without a recorded channel are treated.
fig6-shape-preference-clustered, criterion. Added Table 2's neighbor slopes for lines as a variant; they were not mentioned.
fig7a-rf-size, rf-bilateral-units, fig7-average-rf-bilateral, criterion. Added that single-unit responses are net of baseline (scale of Figure 7A), which was not said.
fig7-average-rf-bilateral, criterion. It required the foveal position of the average single-unit map to exceed 50%, which the paper's own Figure 7A does not show. A second reading of 'included the fovea' was added. The 50% level for high-gamma was called open, but Figure 7B settles it for normalized power.
high-gamma-3d-selective, fig8d-example-channel, fig9-3d-preference-clustered, criterion. The window of 0 to 900 ms conflicts with trials of at most 1 s (Methods, LFP analysis) and with Figure 8D, which ends near 700 ms. Added 0 to 700 ms as the first reading.
fig8c-example-neuron, criterion. Onset and peak had no definition; added.
fig8c-3d-selective-units, fig8c-mua-convex, high-gamma-3d-selective, criterion. 'Every other test of the paper' uses 0.05 was wrong, as the broad-band test uses 0.01. Reworded.
stereo-behavior, criterion. Pooling the two patients is an inference from the single printed F, and is now called one.
fig6cd-high-gamma-range, criterion. Added a note that Figure 6D shows a ratio near 2.6 in patient 2.
Not settled, fig6cd-high-gamma-range. Read by eye, no listed reading clearly gives rank 15 in patient 2 on the curve of Figure 6D. The printed values and all readings stay, including counting from the most effective shape, which the single-unit paragraph does not support.
Not settled, fig6cd-scrambled-no-tuning. Data that match Table 2 exactly would be not reproduced for patient 1, since the paper's sentence and table disagree. The rule for claims of absence was kept.
Not settled, 3d-latencies. The paper prints 275 and 225 ms for one latency. Both are accepted, which makes the test lenient.
Not settled, example units (fig2a, fig4, fig8c, fig8d). The paper identifies none of them, so these claims can be tested only if the dataset names them.'''
t=t.rstrip('\n')+'\nchecks:\n- date: 2026-12-27\n  kind: agent\n  model: "claude-opus-5-6"\n  ready: true\n  changes:\n'
for l in ch.split('\n'):
    assert ': ' not in l,l
    t+=textwrap.fill(l,97,initial_indent='  - >-\n    ',subsequent_indent='    ',break_on_hyphens=False)+'\n'
open(P,'w').write(t)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/decramer-2019.yaml paper/*.txt; git diff --stat; git status --short | head; grep -nE "—|–|\brather\b" claims/decramer-2019.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/decramer-2019.yaml'));print(d['checks'][0]['date'],len(d['checks'][0]['changes']),d['checks'][0]['changes'][0][:80])"; git diff | grep '^[-+]' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
P='claims/decramer-2019.yaml';t=open(P).read()
a="No expected value was measured from a figure.\n"
assert t.count(a)==1
t=t.replace(a,a+"# The check of 2026-12-27 viewed Figures 2, 3, 5, 6, 7 and 8 again, and read by eye the marks of\n# Figure 7A and the ratio in Figure 6D that are noted below; neither is an expected value.\n")
open(P,'w').write(t)
E
python tools/claims_check.py claims/decramer-2019.yaml paper/*.txt; rm -r $TMPDIR/figs $TMPDIR/fix.py; git diff --name-only
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/decramer-2019.yaml: 41 claims, 41 quotes, 56 statistical values, 0 problems`

**Result:** the file is ready for an attempt (`ready: true`). I found no wrong expected value, statistic or claim statement, and every main finding has a claim. All claims come from this paper. The corrections are to criteria, one quote and the header.

I also viewed Figures 2, 3, 5, 6, 7 and 8 on the publisher's site to check what the file says about axes. I did not open the dataset.

## Changes by claim
- **Header:**
  - Added three contradictions within the paper: a neighbor slope in Table 2, the fovea in Figure 7A, and the ratio in Figure 6D.
  - Noted that a second high-gamma interval excludes zero.
  - Listed two items not written as claims: S3 Fig and the split-half check.
- **`fig1-array-in-loc`:** the Methods give no MNI normalization or first-level model; now stated.
- **`sua-selectivity-latency`:** the Results' different wording of the latency is now a variant. The Methods' definition still decides.
- **`fig4-example-neuron`:** the criterion now tests intact against scrambled, as the statement says. The 5 best stimuli may be shapes or lines.
- **`fig5-sua-ranking`:**
  - Replaced a quote that described the method, not the finding.
  - Non-overlapping intervals are no longer attributed to the Methods.
- **`fig5-sua-ranking`, `fig6ab-mua-ranking`, `fig6-shape-preference-clustered`:** what the normalization divides by is open and affects the slopes, so its readings are now named. The last claim also gains Table 2's neighbor slopes for lines, as a variant.
- **`fig5-scrambled-no-tuning`, `fig6cd-scrambled-no-tuning`:** the choice of points regressed is marked as an assumption.
- **`fig6cd-high-gamma-range`:** added a note on the ratio in Figure 6D.
- **`high-gamma-scrambling-clustered`:** neighbors with no recorded channel are left out, a case the paper does not address.
- **`fig7a-rf-size`, `rf-bilateral-units`, `fig7-average-rf-bilateral`:** single-unit responses are net of baseline, as Figure 7A's scale shows.
- **`fig7-average-rf-bilateral`:**
  - The criterion required a foveal response above 50% that the paper's own Figure 7A does not show, so I added a second reading.
  - Figure 7B settles the high-gamma level as normalized power.
- **`high-gamma-3d-selective`, `fig8d-example-channel`, `fig9-3d-preference-clustered`:** added a 0 to 700 ms window as the first reading. The 0 to 900 ms window conflicts with Figure 8D and with trials of at most 1 s.
- **`fig8c-example-neuron`:** onset and peak are now defined.
- **`fig8c-3d-selective-units`, `fig8c-mua-convex`, `high-gamma-3d-selective`:** corrected the statement that every other test in the paper uses 0.05.
- **`stereo-behavior`:** pooling the two patients is now called an inference.

## Still open
- **`fig6cd-high-gamma-range`:** by eye, Figure 6D gives a ratio near 2.6 in patient 2, not 3 to 4, and no listed reading clearly gives rank 15 there. The reading that counts from the most effective shape has little support in the text, but I kept it.
- **`fig6cd-scrambled-no-tuning`:** the paper's sentence and its Table 2 disagree for patient 1. Data that match the table exactly would count as not reproduced.
- **`3d-latencies`:** the paper prints both 275 and 225 ms for one latency. Accepting both makes this test lenient.
- **Example units** (`fig2a-example-neuron`, `fig4-example-neuron`, `fig8c-example-neuron`, `fig8d-example-channel`): these can be tested only if the dataset names them.

## End of run

20 turns, 3 minutes, $1.63 at API prices, result: success.
