# lecca-2020 · claims · run 52072270721

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#",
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
cat schemas/claims.schema.json; ls -la paper; head -c 60000 paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +60001 paper/*.txt | head -c 90000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/872c9788-b7cd-49c0-8ded-f4fc590b6c5d/tool-results/bcwqeznxo.txt"
}
```

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 1009 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper papers/datasets/lecca* ; cat papers/datasets/lecca*; grep -n "^===\|STAR\|https\?:" paper/*.txt | head -80; awk 'length>1' paper/*.txt | wc
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; sed -n '1,120p' *.txt | awk 'length>590 && !/^Threat Exposure Promotes|^Divergent Habenular N|^Distinct LHb Neuronal E|^Identified LHb Neuronal C/'
```

```
Optimal selection of threat-driven defensive behaviors is paramount to an animal’s survival. The lateral habenula (LHb) is a key neuronal hub coordinating behavioral responses to aversive stimuli. Yet, how individual LHb neurons represent defensive behaviors in response to threats remains unknown. Here, we show that in mice, a visual threat promotes distinct defensive behaviors, namely runaway (escape) and action-locking (immobile-like). Fiber photometry of bulk LHb neuronal activity in behaving animals reveals an increase and a decrease in calcium signal time-locked with runaway and action-locking, respectively. Imaging single-cell calcium dynamics across distinct threat-driven behaviors identify independently active LHb neuronal clusters. These clusters participate during specific time epochs of defensive behaviors. Decoding analysis of this neuronal activity reveals that some LHb clusters either predict the upcoming selection of the defensive action or represent the selected action. Thus, heterogeneous neuronal clusters in LHb predict or reflect the selection of distinct threat-driven defensive behaviors.
When facing an external threat, animals select from a repertoire of innate behavioral responses, ranging from escape (runaway) to immobile-like (action-locking) strategies ( Evans et al., 2019 ). These behaviors ultimately increase individual survival, rely on the external environment, and can be adopted by the same animal ( Blanchard et al., 2011 , De Franceschi et al., 2016 , Eilam, 2005 ). The detection of a threat and the optimal selection of such threat-driven actions (i.e., runaway or action-locking) require the coordination of complex brain networks. The recent analysis of threat-driven escape behaviors unraveled the essential contribution of neuronal circuits, including the amygdala, the superior colliculus, the periaqueductal gray, the hypothalamus, or the midbrain. All of these are pivotal neuronal nodes for aversive processing ( Evans et al., 2018 , H
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '231,300p' *.txt | awk 'length>590'
```

```
/bin/bash: line 1: cd: paper: No such file or directory
Mice were tested for behavior in a looming visual stimulus test, as described elsewhere ( Yilmaz and Meister, 2013 ). Animals were placed in an open-top plexiglas box (58cm L × 38cm W × 32cm H). A triangular shaped nest (20 × 12 cm) was placed in one corner. Recordings were performed under illumination provided by the projector screen (52 cm × 30 cm; Dell) and an infrared light-emitting diode (LED) illuminator (Pinnacle Technology), both placed above the arena. In a separate set of experiments, the projector screen was placed inside the arena in a side (the far side respect to the nest) to provide the same looming stimulus from a frontal (non-threatening) perspective ( Zhou et al., 2019 ). Experiments were recorded at 60 frames per second with a near-IR GigE camera (acA1300-60 gmNIR, Basler) positioned in one side of the arena. Video recording, was controlled with Ethovision and synchronized with the photometric and endoscopic recordings using hardware-time signals controlled with a I/O box (Noldus). All the mice tested underwent a period of habituation to the fiber/camera spanning from 15-20 min session every day for 3 consecutive days. For the experiment, after 5-10 min of acclimatization, a visual stimulus (always delivered at 50% contrast), was randomly presented from the screen in the center of the arena while the mouse was actively exploring (independently by its position in the arena). A single stimulus consists in the repetition of 5 looming (single looming duration 0.5 s, inter-looming interval 0.5 s) ( Evans et al., 2018 ). Each mouse received from 7 to 20 trials with a minimum inter-trial interval of about 5 minutes. The video analysis of the behavior was performed offline.
A fully convolutional neural network was used to extract the shape of the mouse across the arena. Each video (1920 × 1088 @ 60 fps) was converted to a sequence of images (8-bit, 256 × 144 pixel). The training dataset was composed 
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=$(ls *.txt); sed -n '651,686p;820,852p;1045,1080p' $f; curl -s https://zenodo.org/api/records/7735944 | python3 -I -c "
import json,sys;m=json.load(sys.stdin)['metadata'];print({k:m.get(k) for k in('title','description','related_identifiers','keywords','publication_date')})"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.107752.supp-mmc6.pdf",
 "pages": "4-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.107752.supp-mmc1.pdf",
 "pages": "2-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pwd; python3 -c "import fitz" ; which pdftoppm; git status --short | head
```

```
paper
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
?? ../.bash_profile
?? ../.bashrc
?? ../.gitconfig
?? ../.idea
?? ../.mcp.json
?? ../.profile
?? ../.ripgreprc
?? ../.vscode
?? ../.zprofile
?? ../.zshrc
```

**Agent**

The text is complete (main text, Methods, Figures S1 to S4). I need a few figure axes to settle analysis windows, so I'm installing a PDF renderer in a temporary folder.

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pymupdf 2>&1 | tail -2
cat > $TMPDIR/r.py <<'E'
import fitz,sys,os
t=os.environ['TMPDIR']
for f,ps in (('supp-mmc6',(3,4,5,6)),('supp-mmc1',(1,2,4,6))):
    d=fitz.open('paper/10.1016-j.celrep.2020.107752.%s.pdf'%f)
    for p in ps: d[p].get_pixmap(dpi=150).save(f'{t}/{f}-{p+1}.png')
E
$TMPDIR/v/bin/python $TMPDIR/r.py; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc6-4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc6-5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc6-6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc6-7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc1-3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc1-7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp-mmc1-5.png"
}
```

Result: no output.

**Agent**

Figures confirm the windows and that 7 components were kept. Next, a consistency check on the paper's own printed counts and statistics, so ambiguities get named properly.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install scipy pyyaml 2>&1 | grep -v notice; cat > $TMPDIR/c.py <<'E'
import numpy as np
from scipy import stats as s
def chi(n,t):
    t=np.array(t)
    for c in (True,False):
        r=s.chi2_contingency(t,correction=c); print(n,'yates' if c else 'plain',round(r[0],2),r[2],'%.3g'%r[1])
chi('1D',[[4,7,8,10,11,9,3,4],[0,0,0,2,0,6,3,12]])
x=np.arange(3,11)/10;R=np.array([4,7,8,10,11,9,3,4]);A=np.array([0,0,0,2,0,6,3,12]);print('1D r',s.pearsonr(x,R/(R+A)))
chi('S1A',[[20,21],[36,2]]); chi('2D',[[30,12,3],[10,8,27]]); chi('S2D',[[6,4,18],[19,9,0]])
chi('GFP',[[10,4,1],[13,2,0],[7,6,2]]);chi('JAWS',[[3,2,10],[5,2,8],[2,4,9]]);chi('S4G',[[9,48],[83,108]])
t=np.array([.44,.12,2.54,1.20,.35,2.58,.78,1.94,6.62,5.03,4.16,4.20,2.07,-.19,2.25,4.33,3.13,8.66,2.99,4.43,3.27,-2.44,2.42,1.67])
n=np.array([26,30,22,33,28,35,29,45]*3)
P=np.array([.755,.907,.0299,.296,.797,.0263,.528,.0791,2.87e-7,4.07e-5,5.35e-4,3.39e-4,.0654,.443,.0454,1.89e-4,7.78e-3,1.18e-10,.0112,1.89e-4,5.67e-3,.984,.0322,.131])
for nm,df in (('n-1',n-1),('2n-2',2*n-2),('247',247)):
    for tn,p in (('two',2*s.t.sf(abs(t),df)),('one',s.t.sf(t,df))):
        q=s.false_discovery_control(p); print(nm,tn,np.array2string(q,precision=3)); print('  max log10 err',abs(np.log10(q/P)).max())
print(P)
t3=np.array([3.23,9.37,7.54])
for df in(247,494):
  for f in (1,2): print(df,f,s.false_discovery_control(f*s.t.sf(t3,df)))
r=-.208;print('S4B p',s.t.sf(abs(r)*np.sqrt(246/(1-r*r)),246)*2)
for a in [(1.631,.14,1.797,.34,56,23),(1.52,.14,9.58,2.37,56,23),(26.14,6.56,3.05,5,56,23),(1.45,.31,.75,.3,56,23),(.94,.3,.97,.2,51,18),(.53,.27,1.97,.42,26,25),(1.49,.64,.10,.23,8,18),(4.1,.56,3.3,.28,11,11),(1.19,.02,1,.012,11,11),(-.7558,.1,-.9987,.176,10,10),(.9204,.014,.9807,.007,10,10),(4.87,2.12,.191,2.96,21,12)]:
    m1,e1,m2,e2,a1,a2=a;print(a,s.ttest_ind_from_stats(m1,e1*a1**.5,a1,m2,e2*a2**.5,a2))
E
$TMPDIR/v/bin/python $TMPDIR/c.py; ls claims/*.yaml | wc -l; grep -L "^dataset:" claims/*.yaml | tail -3; grep -ln "Provenance\|written by an agent" claims/*.yaml | tail -2; head -40 $(grep -ln "written by an agent" claims/*.yaml | tail -1)
```

```
1D yates 31.68 7 4.66e-05
1D plain 31.68 7 4.66e-05
1D r PearsonRResult(statistic=np.float64(-0.8839159501197075), pvalue=np.float64(0.0035781534201790826))
S1A yates 18.02 1 2.19e-05
S1A plain 20.18 1 7.04e-06
2D yates 30.0 2 3.06e-07
2D plain 30.0 2 3.06e-07
S2D yates 26.68 2 1.61e-06
S2D plain 26.68 2 1.61e-06
GFP yates 5.8 4 0.215
GFP plain 5.8 4 0.215
JAWS yates 2.62 4 0.623
JAWS plain 2.62 4 0.623
S4G yates 13.24 1 0.000274
S4G plain 14.4 1 0.000148
n-1 two [7.585e-01 9.053e-01 3.702e-02 3.018e-01 7.953e-01 3.136e-02 5.303e-01
 8.302e-02 7.405e-06 1.867e-04 1.520e-03 7.961e-04 7.221e-02 8.874e-01
 5.199e-02 4.955e-04 1.176e-02 3.724e-08 1.675e-02 4.955e-04 8.805e-03
 3.702e-02 3.816e-02 1.360e-01]
  max log10 err 2.4991021619448293
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/lecca-2020.yaml <<'E'
# Claims for Lecca et al. (2020), "Heterogeneous Habenular Neuronal Ensembles during Selection
# of Defensive Behaviors", Cell Reports 31, 107752, on ZENODO:7735944.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC7296347, open access JATS,
# flattened), with its Results, figure legends, Discussion and STAR Methods; Document S1
# (Figures S1 to S4 and their legends); and Document S2 (the article PDF with the supplement).
# The pages with Figures 1 to 4 and S2 to S4 were viewed. Videos S1 to S4 were not.
#
# Code: the paper links no analysis code. Its availability statement says that "The dataset and
# code supporting the current study have not been yet deposited in a public repository". The key
# resources table links CNMF-E (github.com/zhoupc/cnmf_e, a general tool used on "a subset of
# data" as a comparison whose result is not reported) and gives "N/A" for the clustering
# algorithm of Namboodiri et al. (2019). No repository was read. The clustering follows
# Namboodiri et al. (2019), a separate paper that was not under paper/ and was not read.
#
# What the reader knew of the dataset: its title and description on Zenodo, which repeat the
# paper's title and summary. No file, file name or value was looked at.
#
# Data the paper used. C57BL/6J mice, both sexes, 10 to 18 weeks. Arena 58 x 38 cm with a
#   triangular nest in one corner. Looming stimulus of 5 s (five looms of 0.5 s, 0.5 s apart), 7
#   to 20 trials per mouse, at least about 5 min apart. Video at 60 frames/s.
# Behaviour and fibre photometry (Figures 1, 2B, S1, S2A to S2C, S2G, S2H): 11 mice, 56 runaway
#   and 23 action-locking trials; GCaMP6f in LHb, photon counts at 100 Hz. The two figures give
#   the same trial counts.
# Frontal against overhead looming (S2D to S2F): 5 mice, 28 trials of each kind.
# GFP photometry control (S2I, S2L): 5 mice, 21 runaway and 12 action-locking trials.
# Silencing (2C, 2D, S3E to S3H): 3 GFP and 3 Jaws mice, 15 looming trials each, 638 nm, 8 mW,
#   5 s. Jaws validation (S3A to S3D): 3 anaesthetised mice, 23 cells in the infected and 12 in
#   the not-infected hemisphere, 10 s light, 10 to 15 repetitions.
# Miniscope (Figures 3, 4, S4): 4 mice, 248 LHb neurons (52, 74, 27 and 95 per mouse, summed from
#   the legend of Figure S4F), 20 frames/s, traces extracted by PCA/ICA. The number of trials per
#   mouse is not given in total; the examples show 3 to 8 per behaviour.
#
# Shared methods, cited in the criteria by these names.
#   Z-score: traces are smoothed (0.1 s time constant) and each trial is z-scored to its own
#     baseline, the 3 s before the looming onset; averages run from 3 s before to 7 s after the
#     event (Quantification and Statistical Analysis, Analysis, paragraph 1).
#   Behavioural onset and offset: runaway onset is the peak of the first derivative of the speed
#     and its offset the entry into the nest; action-locking is immobility of at least 2 s,
#     scored by an observer and by a random forest classifier (Method Details). Where the dataset
#     gives the paper's onsets, offsets or trial labels, they are the paper's and are used.
#   Tests: two-sided, significant at p < 0.05; unpaired t test unless named otherwise
#     (Statistics).
#   AUC: "calculated for each trial considering all the curve reported in the relative figure"
#     (Statistics). Whether the curve includes the part before the event is open. Readings are
#     (a) the whole plotted window and (b) the part from the event to the end of the window.
#     The units are open too; z-score times seconds is taken, as it gives the size of the printed
#     values from the plotted traces.
#   RM one-way ANOVA: the effect of time over trials. The paper does not give the window, the
#     time bin or a sphericity correction. The printed degrees of freedom are read as error
#     degrees of freedom: they equal 70 x (trials - 1) in Figures 2B and S2L (71 time points) and
#     51 x (trials - 1) in Figure S2C (52 time points). The printed p-values are far larger than
#     uncorrected F tests with those degrees of freedom would give, so a Greenhouse-Geisser
#     correction, which Prism offers, is used. Window readings are (a) the whole plotted window
#     and (b) from the event to its end. The bins are the ones that give the printed number of
#     time points in the window.
#
# Tolerances: the printed SEM where the paper gives one, otherwise 10%. Counts of clusters are
# exact.
#
# Inconsistencies in the paper, found by arithmetic on its printed numbers:
#   - Figure S4B: the nine categories sum to 250 cells, while n is 248. Its r = -0.208 with n =
#     248 gives p = 0.001, and the legend prints p < 0.0001.
#   - Figure S4F: clusters 3 (mice 1 and 3) and 7 (mouse 3) have no cell in some mice, while the
#     Results say that clusters were represented in each animal.
#   - Figure 4C and 4D: every t is printed with 247 degrees of freedom, also for clusters of 22 to
#     45 cells. For all clusters but cluster 6 after the action, the printed p-values of Figure
#     4D follow from the printed t with 2n - 2 degrees of freedom, n the cells of the cluster
#     (two-sample test, two-sided, Benjamini-Hochberg over 24 tests), as the Methods describe.
#   - Figure S2E: 2250 is not a multiple of 24, so the overhead ANOVA's printed degrees of freedom
#     do not fit its 25 trials. Figure S2L: F = 3.347 with 12 trials gives a p below the printed
#     0.269 under any sphericity correction.
#   - The vectors are named differently in the Results, figures and Methods (rAAV2.5, rAAV2.1 and
#     rAAV/DJ for GCaMP6f), and speed is in pixels per second in the Methods and per frame in the
#     figures.
#
# Left out as methods: accuracy of the mouse tracking network and of the action-locking
# classifier.
schema_version: 2
paper: doi:10.1016/j.celrep.2020.107752
claims:
- id: fig1-runaway-predominates
  statement: The same looming stimulus evokes two defensive strategies in the same mice, runaway in
    most trials (56) and action-locking in a smaller fraction (23).
  source: Results, Opposing Behavioral Strategies in Response to a Visual Threat, paragraph 2; Figure
    1D legend
  quote: Mice predominantly adopted threat-driven high-speed runaway responses ... In a smaller
    fraction of trials, however, the same animals engaged in a looming-driven action-locking
  expected:
  - quantity: runaway trials (11 mice)
    value: 56
    tolerance: 5.6
    unit: trials
  - quantity: action-locking trials (11 mice)
    value: 23
    tolerance: 2.3
    unit: trials
  criterion: Trials are counted by the paper's labels (shared methods, Behavioural onset and offset).
    Reproduced when both counts are within tolerance and runaway trials outnumber action-locking
    trials. The number of mice that show both behaviours is reported; the legend of Figure S2 says
    that one of the 11 mice showed no action-locking.
- id: fig1c-speed-changes
  statement: Runaway comes with an abrupt increase in speed at the behavioural onset and
    action-locking with a decrease.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure 1C; values from the legends of
    Figures S2G and S2H (Looming on)
  quote: Both runaway and action-locking occurred along with an abrupt change in speed at the
    behavioral onset
  expected:
  - quantity: speed change in the first runaway trial of each mouse (11 mice)
    value: 4.1
    tolerance: 0.56
    unit: pixels/frame
  - quantity: speed change in the first action-locking trial of each mouse (10 mice)
    value: -0.7558
    tolerance: 0.1
    unit: pixels/frame
  criterion: The change in speed is the peak (runaway) or dip (action-locking) speed against the
    baseline speed of the 3 s before, for the first trial of each behaviour in each mouse (Analysis,
    paragraph 2). The sign is the one plotted, peak or dip minus baseline. Open is what the 3 s
    precede; the readings are (a) the looming onset and (b) the behavioural onset. Reproduced when
    both means are within tolerance under one reading; partially reproduced when only the signs
    hold. The paper reports no test of either change against zero.
- id: fig1d-distance-strategy
  statement: The strategy depends on the distance from the nest, with action-locking confined mostly
    to trials far from it (chi-square 31.68, 7 degrees of freedom).
  source: Results, Opposing Behavioral Strategies in Response to a Visual Threat, paragraph 2; Figure
    1D, bottom
  quote: Such opposite looming-driven behavioral strategies related to the distance from the nest
  statistics:
  - test: chi-square test
    statistic: X2(7) = 31.68
    p: 0.0001
    p_relation: "<"
    n: 56 runaway and 23 action-locking trials, 11 mice
  criterion: A chi-square test on the table of strategy by eight distance bins labelled 0.3 to 1.0,
    distances divided by the maximum distance (Figure 1D legend). Reproduced when p < 0.05 and the
    share of action-locking is higher in the bins 0.8 to 1.0 than in 0.3 to 0.7. The paper does not
    say when the distance is taken or how bins are cut. Readings for the time are (a) the looming
    onset and (b) the behavioural onset; for the bins, (c) distances rounded to the nearest 0.1 and
    (d) bins whose upper edge is the label. The printed counts per bin (runaway 4, 7, 8, 10, 11, 9,
    3, 4; action-locking 0, 0, 0, 2, 0, 6, 3, 12) are compared with the ones found.
- id: fig1d-distance-correlation
  statement: The probability of runaway falls and that of action-locking rises with the distance from
    the nest (r = -0.883 and 0.884).
  source: Figure 1D legend
  quote: "the correlation between the mouse-nest distance and the selected strategy (runaway: r =
    −0.883, R2 = 0.78, ∗∗p = 0.003; action-locking: r = 0.884, R2 = 0.78, ∗∗p = 0.003, Pearson
    correlation coefficient)"
  statistics:
  - about: runaway probability against distance
    test: Pearson correlation coefficient
    statistic: r = -0.883, R2 = 0.78
    p: 0.003
  - about: action-locking probability against distance
    test: Pearson correlation coefficient
    statistic: r = 0.884, R2 = 0.78
    p: 0.003
  expected:
  - quantity: Pearson r, runaway probability against distance
    value: -0.883
    tolerance: 0.088
  - quantity: Pearson r, action-locking probability against distance
    value: 0.884
    tolerance: 0.088
  depends_on:
  - fig1d-distance-strategy
  criterion: Pearson correlation over the eight distance bins between the bin label and the share of
    trials with each strategy; this reading gives the printed r from the printed counts. Bins as in
    fig1d-distance-strategy, under each of its readings. Reproduced when both r are within
    tolerance with p < 0.05.
- id: figs1a-shadow-strategy
  statement: Action-locking is more likely outside the area under the looming shadow (20 runaway
    against 21 action-locking trials) than under it (36 against 2).
  source: Results, Opposing Behavioral Strategies in Response to a Visual Threat, paragraph 2; Figure
    S1A
  quote: higher probability of action-locking occurred within the area outside the looming shadow
  statistics:
  - test: chi-square test
    statistic: X2(1) = 20.18
    p: 0.0001
    p_relation: "<"
    n: 56 runaway and 23 action-locking trials, 11 mice
  expected:
  - quantity: share of trials with action-locking outside the shadow (21 of 41)
    value: 0.512
    tolerance: 0.051
  - quantity: share of trials with action-locking under the shadow (2 of 38)
    value: 0.053
    tolerance: 0.005
  criterion: Zones I to VI are under the maximal looming shadow and VII and VIII outside it (Figure
    S1A legend). A chi-square test without continuity correction, which gives the printed value from
    the printed counts. Reproduced when p < 0.05 with a higher share of action-locking outside the
    shadow and both shares are within tolerance; partially reproduced when only the test and its
    direction hold. The borders of the zones are drawn in the figure and not given in numbers. If
    the dataset has no zone per trial, the zones are read from Figure S1A, which is an assumption.
    The time at which the zone is taken has the readings of fig1d-distance-strategy.
- id: fig1e-onset-similar
  statement: The time from looming onset to response does not differ between runaway and
    action-locking (1.631 against 1.797 s).
  source: Results, Opposing Behavioral Strategies in Response to a Visual Threat, paragraph 2; Figure
    1E, right
  quote: Multiple looming presentations revealed stable and comparable average onset time between
    runaway and action-locking responses
  statistics:
  - test: unpaired t test
    statistic: t(77) = 0.53
    p: 0.59
    n: 56 runaway and 23 action-locking trials
  expected:
  - quantity: mean runaway onset
    value: 1.631
    tolerance: 0.14
    unit: s
  - quantity: mean action-locking onset
    value: 1.797
    tolerance: 0.34
    unit: s
  criterion: A claim of absence, judged on the paper's unpaired two-sided t test over trials at p <
    0.05. Onsets are the behavioural onsets of the shared methods, measured from the looming onset.
    Reproduced when the test is not significant; not reproduced when it is. The difference and both
    means are reported against the expected values.
- id: fig1e-action-locking-lasts-longer
  statement: Action-locking lasts longer than runaway (9.58 against 1.52 s), up to tens of seconds.
  source: Results, Opposing Behavioral Strategies in Response to a Visual Threat, paragraph 2; Figure
    1E, right
  quote: yet different offset timing, with action-locking events lasting up to tens of seconds
  statistics:
  - test: unpaired t test
    statistic: t(77) = 5.29
    p: 0.0001
    p_relation: "<"
    n: 56 runaway and 23 action-locking trials
  expected:
  - quantity: mean runaway duration
    value: 1.52
    tolerance: 0.14
    unit: s
  - quantity: mean action-locking duration
    value: 9.58
    tolerance: 2.37
    unit: s
  criterion: Duration is offset minus onset (axis of Figure 1E), with the onsets and offsets of the
    shared methods. Reproduced when the unpaired t test over trials has p < 0.05 with action-locking
    longer and both means are within tolerance; partially reproduced when only the test and its
    direction hold.
- id: figs1bc-responses-stable
  statement: Onset and duration of runaway and of action-locking do not change between the first and
    the last such response of each mouse.
  source: Results, Opposing Behavioral Strategies in Response to a Visual Threat, paragraph 2; Figures
    S1B and S1C
  quote: Shadow projection modulate runaway and action locking responses that are stable in time
  statistics:
  - about: runaway onset, first against last trial
    test: paired t-test
    statistic: t(10) = 0.094
    p: 0.93
    n: 11 mice
  - about: runaway duration, first against last trial
    test: paired t-test
    statistic: t(10) = 0.794
    p: 0.44
    n: 11 mice
  - about: action-locking onset, first against last trial
    test: paired t-test
    statistic: t(8) = 0.561
    p: 0.59
    n: 9 mice
  - about: action-locking duration, first against last trial
    test: paired t-test
    statistic: t(8) = 1.50
    p: 0.17
    n: 9 mice
  criterion: A claim of absence, judged on the paper's four paired two-sided t tests over mice at p <
    0.05, comparing each mouse's first and last trial of the behaviour. Reproduced when none is
    significant; partially reproduced when one is; not reproduced when more are. That the 9 mice of
    the action-locking tests are those with at least two such trials is a reading, as the legend
    does not say how they were chosen. Mean differences are reported beside the printed means
    (runaway onset 1.52 and 1.56 s, duration 1.58 and 1.2 s; action-locking onset 1.71 and 1.44 s,
    duration 10.72 and 6.2 s).
- id: fig2b-runaway-increase
  statement: LHb bulk calcium signal rises around the onset of runaway.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure 2B, left
  quote: The onset of threat-driven runaway occurred along with a robust increase in Ca2+ fluorescence
    from LHb neurons
  statistics:
  - test: repeated measures one-way ANOVA
    statistic: F = 40.5, printed with 3,850
    p: 0.0001
    p_relation: "<"
    n: 56 runaway trials
  criterion: Photometry traces z-scored and aligned to the behavioural onset, 3 s before to 7 s after
    (shared methods, Z-score). Reproduced when the RM one-way ANOVA over time (shared methods, both
    window readings) has p < 0.05 and the mean z-score of the averaged trace in the 2 s after the
    onset is above its baseline of zero. The 2 s span is the one the Methods use for the runaway
    response of single cells (Analysis, paragraph 3).
- id: fig2b-action-locking-decrease
  statement: LHb bulk calcium signal falls as action-locking develops.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure 2B, left
  quote: In contrast, looming-driven action-locking developed together with a reduction in LHb
    fluorescence
  statistics:
  - test: repeated measures one-way ANOVA
    statistic: F = 3.122, printed with 1,540
    p: 0.033
    n: 23 action-locking trials
  criterion: Traces and ANOVA as in fig2b-runaway-increase, for action-locking trials. What the
    reduction is measured against is open, and Figure 2B shows a trace above baseline at the onset
    that falls below it some seconds later. Readings are (a) a fall from the level at the onset, the
    mean over 0 to 6 s being below the value at the onset, and (b) a fall below the baseline of
    zero in at least one of the three 2 s epochs after the onset that the Methods use for
    action-locking (Analysis, paragraph 3). Reproduced when the ANOVA has p < 0.05 and the
    reduction is found under one reading; partially reproduced when the reduction is found without
    a significant ANOVA.
- id: fig2b-auc-runaway-larger
  statement: The area under the calcium trace aligned to the behavioural onset is larger for runaway
    than for action-locking (26.14 against 3.05).
  source: Figure 2B, right, and legend
  quote: area under the curve (runaway versus action-locking, 26.14 ± 6.56 versus 3.05 ± 5.0; t77 =
    2.10, ∗p = 0.039, unpaired t test) for single trials aligned to the behavioral onset
  statistics:
  - test: unpaired t test
    statistic: t(77) = 2.10
    p: 0.039
    n: 56 runaway and 23 action-locking trials
  expected:
  - quantity: mean AUC, runaway
    value: 26.14
    tolerance: 6.56
    unit: z-score x s
  - quantity: mean AUC, action-locking
    value: 3.05
    tolerance: 5.0
    unit: z-score x s
  criterion: AUC per trial of the z-scored trace aligned to the behavioural onset. The window readings
    of the shared methods are (a) -3 to 7 s and (b) 0 to 7 s. Reproduced when, under one reading,
    the unpaired t test has p < 0.05 with runaway larger and both means are within tolerance;
    partially reproduced when only the test and its direction hold.
- id: figs2b-pre-onset-auc-similar
  statement: In the 0.5 s before the behavioural onset the LHb signal does not differ between runaway
    and action-locking (AUC 1.45 against 0.75).
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2B
  quote: The magnitude of this fluorescence increase was comparable between runaway and action-locking
    trials
  statistics:
  - test: unpaired t-test
    statistic: t(77) = 1.348
    p: 0.182
    n: 56 runaway and 23 action-locking trials
  expected:
  - quantity: mean AUC 0.5 s before onset, runaway
    value: 1.45
    tolerance: 0.31
    unit: z-score x s
  - quantity: mean AUC 0.5 s before onset, action-locking
    value: 0.75
    tolerance: 0.3
    unit: z-score x s
  criterion: A claim of absence, judged on the paper's unpaired two-sided t test over trials at p <
    0.05, of the AUC of the z-scored trace from -0.5 to 0 s from the behavioural onset (Figure S2B
    legend). Reproduced when it is not significant; not reproduced when it is. The means are
    reported against the expected values.
- id: figs2c-looming-increase
  statement: LHb signal rises time-locked with the looming onset, before the behaviour, in runaway and
    in action-locking trials.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2C
  quote: Notably, a significant shift in fluorescence emerged time-locked with the visual looming
    stimulus and before the behavior
  statistics:
  - about: runaway trials
    test: repeated measures one-way ANOVA
    statistic: F = 5.79, printed with 2550
    p: 0.008
    n: 51 trials
  - about: action-locking trials
    test: repeated measures one-way ANOVA
    statistic: F = 10.12, printed with 867
    p: 0.0003
    n: 18 trials
  criterion: Z-scored traces aligned to the looming onset, plotted from -0.5 to 0.5 s; trials with a
    behavioural onset under 0.5 s are discarded (note in the legend of Figure S2). For each
    behaviour, the RM one-way ANOVA over time (shared methods; windows (a) -0.5 to 0.5 s and (b) 0
    to 0.5 s). Reproduced when both have p < 0.05 and the mean z-score over 0 to 0.5 s is above
    zero in both; partially reproduced when that holds for one behaviour. The note on discarded
    trials stands after panel F; that it covers panel C is read from the smaller trial counts (51
    and 18, against 56 and 23).
- id: figs2c-looming-auc-similar
  statement: The looming-evoked rise in LHb signal is of similar size in runaway and action-locking
    trials (AUC 0.94 against 0.97).
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2C, boxplots
  quote: The magnitude of this fluorescence increase was comparable between runaway and action-locking
    trials
  statistics:
  - test: unpaired t-test
    statistic: t(67) = 0.066
    p: 0.94
    n: 51 runaway and 18 action-locking trials
  expected:
  - quantity: mean AUC at looming, runaway
    value: 0.94
    tolerance: 0.3
    unit: z-score x s
  - quantity: mean AUC at looming, action-locking
    value: 0.97
    tolerance: 0.2
    unit: z-score x s
  depends_on:
  - figs2c-looming-increase
  criterion: A claim of absence, judged on the paper's unpaired two-sided t test over trials at p <
    0.05, on the trials of figs2c-looming-increase. The AUC window is open as in the shared methods,
    (a) -0.5 to 0.5 s or (b) 0 to 0.5 s; (b) is taken for the verdict, as the axis reads "AUC,
    looming" and the looming starts at 0, and this is an assumption. Reproduced when the test is not
    significant; (a) is shown as a variant.
- id: figs2d-frontal-looming-fewer-reactions
  statement: A frontal looming stimulus mostly evokes no reaction (18 of 28 trials), while the
    overhead one always evokes runaway or action-locking (28 of 28).
  source: Figure S2D and legend
  quote: Bar graph reporting the probability of Runaway (R), Action locking (AL) or no reaction (NR) in
    response to the frontal or overhead looming
  statistics:
  - test: chi-square test
    statistic: X2(2) = 26.68
    p: 0.0001
    p_relation: "<"
    n: 28 frontal trials (6 runaway, 4 action-locking, 18 no reaction) and 28 overhead trials (19, 9,
      0), 5 mice
  expected:
  - quantity: share of frontal trials without reaction (18 of 28)
    value: 0.643
    tolerance: 0.064
  - quantity: number of overhead trials without reaction
    value: 0
    tolerance: 0
    unit: trials
  criterion: A chi-square test on the table of stimulus position by reaction (three classes).
    Reproduced when p < 0.05 and both expected values are met; partially reproduced when only the
    test holds with more trials without reaction for the frontal stimulus.
- id: figs2e-frontal-looming-no-response
  statement: LHb signal changes significantly at the onset of overhead looming and not at the onset of
    frontal looming.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2E
  quote: Signal magnitude was statistically larger only when the looming projection occurred above the
    animal (modeling a predator attack), but not from the frontal position
  statistics:
  - about: frontal looming
    test: repeated measures one-way ANOVA
    statistic: F = 0.671, printed with 1250
    p: 0.502
    n: 26 trials
  - about: overhead looming
    test: repeated measures one-way ANOVA
    statistic: F = 10.15, printed with 2250
    p: 0.0005
    n: 25 trials
  criterion: Traces, trial selection and ANOVA as in figs2c-looming-increase, for the 5 mice tested
    with both positions. Reproduced when the overhead ANOVA has p < 0.05 with a rise over 0 to 0.5 s
    and the frontal ANOVA does not; partially reproduced when the overhead one holds and the frontal
    one is significant too. The absence in the frontal trials is judged on the paper's ANOVA; its
    window is open (shared methods), and the verdict uses (a), the plotted -0.5 to 0.5 s, as an
    assumption, with (b) 0 to 0.5 s shown.
- id: figs2e-overhead-auc-larger
  statement: The looming-evoked LHb signal is larger for overhead than for frontal looming (AUC 1.97
    against 0.53).
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2E, boxplots
  quote: Boxplots reported the AUC for the same set of data (Flooming vs Olooming, 0.53 ± 0.27 vs 1.97±
    0.42; t49= 2.87, **p=0.0061 Unpaired t-test)
  statistics:
  - test: unpaired t-test
    statistic: t(49) = 2.87
    p: 0.0061
    n: 26 frontal and 25 overhead trials
  expected:
  - quantity: mean AUC, frontal looming
    value: 0.53
    tolerance: 0.27
    unit: z-score x s
  - quantity: mean AUC, overhead looming
    value: 1.97
    tolerance: 0.42
    unit: z-score x s
  depends_on:
  - figs2e-frontal-looming-no-response
  criterion: AUC per trial at the looming onset, with the window readings (a) -0.5 to 0.5 s and (b) 0
    to 0.5 s (shared methods). Reproduced when, under one reading, the unpaired t test has p < 0.05
    with overhead larger and both means are within tolerance; partially reproduced when only the
    test and its direction hold.
- id: figs2f-frontal-reaction-larger
  statement: Among frontal looming trials, the LHb signal is larger when the mouse reacts than when it
    does not (AUC 1.49 against 0.10).
  source: Figure S2F and legend
  quote: Reaction vs No reaction, 8 vs 18 trials; 1.49 ± 0.64 vs 0.10 ± 0.23; t24= 2.54, *p=0.017,
    Unpaired t-test
  statistics:
  - test: unpaired t-test
    statistic: t(24) = 2.54
    p: 0.017
    n: 8 trials with and 18 without reaction
  expected:
  - quantity: mean AUC, reaction
    value: 1.49
    tolerance: 0.64
    unit: z-score x s
  - quantity: mean AUC, no reaction
    value: 0.1
    tolerance: 0.23
    unit: z-score x s
  depends_on:
  - figs2e-frontal-looming-no-response
  criterion: The frontal trials of figs2e-frontal-looming-no-response, split into those with a runaway
    or action-locking and those without; AUC and its readings as in figs2e-overhead-auc-larger.
    Reproduced when, under one reading, the unpaired t test has p < 0.05 with reaction larger and
    both means are within tolerance; partially reproduced when only the test and its direction hold.
- id: figs2g-speed-increase-without-looming
  statement: For similar increases in speed, LHb signal rises during looming-evoked runaway and not
    during spontaneous movement (1.19 against 1.00 normalized photons).
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2G
  quote: speed changes outside the looming presentation did not coincide with fluorescence transients,
    supporting the idea that spontaneous locomotion does not engage LHb activity
  statistics:
  - about: increase in speed, looming on against off
    test: unpaired t-test
    statistic: t(20) = 1.28
    p: 0.21
    n: 11 and 11 episodes, one per mouse
  - about: LHb activity, looming on against off
    test: unpaired t-test
    statistic: t(20) = 7.35
    p: 0.0001
    p_relation: "<"
    n: 11 and 11 episodes, one per mouse
  expected:
  - quantity: normalized photons, looming on
    value: 1.19
    tolerance: 0.02
  - quantity: normalized photons, looming off
    value: 1.0
    tolerance: 0.012
  criterion: For each mouse, the first runaway and one episode outside looming with a comparable change
    in speed; speed change against the 3 s before, and photon change "with the same logic"
    (Analysis, paragraph 2). Reproduced when the unpaired t test on photons has p < 0.05 with
    looming larger, the one on speed has p of 0.05 or more, and both photon means are within
    tolerance; partially reproduced when only the tests hold. Open is the rule for choosing the
    off-looming episode. If the dataset marks the episodes, they are used; if not, the readings of
    "comparable" are (a) the episode whose speed change is nearest to that of the mouse's runaway and
    (b) the first with a change within 10% of it. Open too is the photon value taken; the readings,
    each divided by the mean of the 3 s before, are (c) the peak photon count and (d) the photon
    count at the time of the peak speed.
- id: figs2h-speed-decrease-without-looming
  statement: For similar decreases in speed, LHb signal falls more during looming-evoked action-locking
    than during spontaneous slowing (0.92 against 0.98 normalized photons).
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure S2H
  quote: speed changes outside the looming presentation did not coincide with fluorescence transients,
    supporting the idea that spontaneous locomotion does not engage LHb activity
  statistics:
  - about: decrease in speed, looming on against off
    test: unpaired t-test
    statistic: t(18) = 1.190
    p: 0.249
    n: 10 and 10 episodes, one per mouse
  - about: LHb activity, looming on against off
    test: unpaired t-test
    statistic: t(18) = 3.61
    p: 0.002
    n: 10 and 10 episodes, one per mouse
  expected:
  - quantity: normalized photons, looming on
    value: 0.9204
    tolerance: 0.014
  - quantity: normalized photons, looming off
    value: 0.9807
    tolerance: 0.007
  criterion: As figs2g-speed-increase-without-looming, with the first action-locking of each of the 10
    mice that showed one, the dip in place of the peak, and the same readings. Reproduced when the
    unpaired t test on photons has p < 0.05 with looming lower, the one on speed has p of 0.05 or
    more, and both photon means are within tolerance; partially reproduced when only the tests hold.
- id: figs2l-gfp-no-transients
  statement: In mice that express GFP only, the signal shows no change around runaway or
    action-locking.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figures S2I and S2L
  quote: no fluorescence transients occurred in animals injected only with a rAAV2.5-hSyn1-GFP supports
    the specificity of signal detection
  statistics:
  - about: runaway
    test: repeated measures one-way ANOVA
    statistic: F = 2, printed with 1400
    p: 0.074
    n: 21 trials, 5 mice
  - about: action-locking
    test: repeated measures one-way ANOVA
    statistic: F = 3.347, printed with 770
    p: 0.269
    n: 12 trials, 5 mice
  - about: AUC, runaway against action-locking
    test: unpaired t-test
    statistic: t(31) = 1.303
    p: 0.202
    n: 21 and 12 trials
  criterion: A claim of absence, judged on the paper's RM one-way ANOVA over time for each behaviour and
    the unpaired t test of the AUC, on traces aligned to the behavioural onset, at p < 0.05.
    Reproduced when none of the three is significant; partially reproduced when one is; not
    reproduced when more are. The window is open (shared methods); the verdict uses (a) the plotted
    -3 to 7 s, as an assumption, and (b) 0 to 7 s is shown. The printed AUC means are 4.87 (SEM
    2.12) and 0.191 (SEM 2.96).
- id: fig2d-silencing-impairs-defense
  statement: Silencing the LHb with Jaws during looming reduces defensive responses; mice fail to
    react in 27 of 45 trials, against 3 of 45 in GFP controls.
  source: Results, Threat Encoding in the LHb, paragraph 1; Figure 2D
  quote: Perturbing LHb activity (time-locked with looming) through the activation of the inhibitory
    opsin Jaws (rAAV2.8-hSyn-Jaws-GFP) impaired defensive strategies
  statistics:
  - test: chi-square test
    statistic: X2(2) = 30
    p: 0.0001
    p_relation: "<"
    n: 45 GFP trials (30 runaway, 12 action-locking, 3 no response) and 45 Jaws trials (10, 8, 27), 3
      mice each
  expected:
  - quantity: share of Jaws trials without response (27 of 45)
    value: 0.6
    tolerance: 0.06
  - quantity: share of GFP trials without response (3 of 45)
    value: 0.067
    tolerance: 0.007
  criterion: A chi-square test on the table of group by response (three classes) over trials.
    Reproduced when p < 0.05 and both shares are within tolerance; partially reproduced when only the
    test holds with more trials without response in the Jaws group.
- id: figs3cd-jaws-inhibits-firing
  statement: Red light lowers the firing of LHb neurons in the Jaws-infected hemisphere (4.51 to 3.2
    Hz) and not in the other hemisphere (6.12 to 6.16 Hz).
  source: Figures S3C and S3D
  quote: "Infected hemisphere: 4.51 ± 0.88 Hz vs 3.2 ± 0.93 Hz vs 4.72 ± 0.94 Hz; Bas vs light on: q22=
    2.98, *p=0.013; Not-infected hemisphere: 6.12 ± 1.84 Hz vs 6.16 ± 1.89 Hz vs 6.09 ± 1.83 Hz; Bas
    vs light on: q11= 0.23, p= 0.95"
  statistics:
  - about: z-scored response to light, infected against not infected (Figure S3C)
    test: two-way ANOVA, repeated measures
    statistic: F, printed with 29, = 5.61
    p: 0.0001
    p_relation: "<"
    n: 23 cells infected and 12 cells not infected, 3 mice
  - about: infected hemisphere, baseline against light on
    test: Dunnett's multiple comparisons test
    statistic: q(22) = 2.98
    p: 0.013
    corrected: Dunnett
    n: 23 cells
  - about: not-infected hemisphere, baseline against light on
    test: Dunnett's multiple comparisons test
    statistic: q(11) = 0.23
    p: 0.95
    corrected: Dunnett
    n: 12 cells
  expected:
  - quantity: infected hemisphere, baseline rate
    value: 4.51
    tolerance: 0.88
    unit: Hz
  - quantity: infected hemisphere, rate during light
    value: 3.2
    tolerance: 0.93
    unit: Hz
  - quantity: not-infected hemisphere, baseline rate
    value: 6.12
    tolerance: 1.84
    unit: Hz
  - quantity: not-infected hemisphere, rate during light
    value: 6.16
    tolerance: 1.89
    unit: Hz
  criterion: Rates per cell before, during and after 10 s of light over 10 to 15 repetitions (In vivo
    recordings), compared within cells with Dunnett's test against baseline. Reproduced when light
    against baseline has p < 0.05 with a lower rate in the infected hemisphere and is not
    significant in the other, and the means are within tolerance; partially reproduced when only the
    tests hold. The windows for baseline and after are not stated; the readings are (a) the 10 s
    before and after the light, as plotted in Figure S3B, and (b) for the baseline, the 2 to 3 min
    recorded before the light trials. The ANOVA of Figure S3C (1 s bins, -10 to 20 s) is reported
    with its interaction and its time effect, as 29 degrees of freedom fit both.
- id: figs3f-mice-consistent
  statement: The mix of responses to looming with light does not differ between the three mice of the
    GFP group, or between the three of the Jaws group.
  source: Figure S3F and legend
  quote: X24= 5.8; p= 0.214 ... X24= 2.622; p=0.623, Chi Square test
  statistics:
  - about: GFP mice
    test: chi-square test
    statistic: X2(4) = 5.8
    p: 0.214
    n: 3 mice, 15 trials each
  - about: Jaws mice
    test: chi-square test
    statistic: X2(4) = 2.622
    p: 0.623
    n: 3 mice, 15 trials each
  criterion: A claim of absence, judged on the paper's chi-square test on the table of mouse by response
    (three classes) in each group at p < 0.05. Reproduced when neither is significant; partially
    reproduced when one is; not reproduced when both are.
- id: figs3gh-light-no-effect-on-speed
  statement: Outside looming, the light does not change the speed of GFP or of Jaws mice.
  source: Figures S3G and S3H
  quote: the effect of 5s 638nm light activation on the speed of GFP LHb-injected mice ... during
    spontaneous locomotion ... 2.82 ± 0.2 vs 3.09 ± 0.21 pixel/frame; t14= 1.05, p= 0.31, paired
    t-test ... Same as (G) but for JAWS LHb-injected mice ... 3.29 ± 0.19 vs 3.44 ± 0.19 pixel/frame;
    t14= 0.45, p= 0.65, paired t-test
  statistics:
  - about: GFP mice, baseline against light on
    test: paired t-test
    statistic: t(14) = 1.05
    p: 0.31
    n: 15 trials, 3 mice
  - about: Jaws mice, baseline against light on
    test: paired t-test
    statistic: t(14) = 0.45
    p: 0.65
    n: 15 trials, 3 mice
  criterion: A claim of absence, judged on the paper's paired two-sided t test over trials at p < 0.05,
    of the mean speed in the 5 s before the light against that in the 5 s of light (legend).
    Reproduced when neither group shows a significant change; partially reproduced when one does; not
    reproduced when both do. The mean changes are reported.
- id: fig3a-neurons-imaged
  statement: The miniscope recordings hold 248 LHb neurons from 4 mice, 62 per mouse on average.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraphs 1 and 2
  quote: 62 ± 14.6 neurons per animal; nmice = 4 ... (n = 248 from n = 4 mice
  expected:
  - quantity: neurons in total
    value: 248
    tolerance: 24.8
    unit: neurons
  - quantity: mean neurons per mouse
    value: 62
    tolerance: 14.6
    unit: neurons
- id: figs4a-population-response
  statement: Averaged over the 248 neurons, calcium activity rises at runaway and goes the opposite way
    during action-locking.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 1; Figures 3B and S4A
  quote: LHb neurons exhibited diverse activity patterns, with sharp elevations in Ca2+ fluorescence
    during runaway. The response was in the opposite direction during action-locking trials
  criterion: Trial-averaged z-scored trace per neuron, aligned to the behavioural onset, then averaged
    over all neurons (Figure S4A legend; shared methods, Z-score). The paper reports no test, so the
    claim is judged on direction. Reproduced when the mean over the 2 s after the onset is above
    that over the 3 s before for runaway, and the mean over the 6 s after the onset is below that
    over the 3 s before for action-locking; partially reproduced when one of the two holds. The 2 s
    and 6 s spans are those of the Methods for single cells (Analysis, paragraph 3) and the 3 s
    those of the PSTH. The comparison with the 3 s before the behaviour is a reading of Figure S4A;
    the other reading, against the looming baseline of zero, is shown.
- id: figs4b-response-categories
  statement: Single LHb cells respond in varied combinations to the two behaviours; the largest group
    is excited in runaway and inhibited in action-locking (73 cells).
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure S4B, top
  quote: "Runaway/Action-locking: excited/inhibited=73, excited/non responsive=47, excited/excited=4,
    non responsive/inhibited=62, non responsive/non responsive=35, non responsive/excited=16,
    inhibited/inhibited=6, inhibited/non responsive=4, inhibited/excited=3"
  expected:
  - quantity: cells excited in runaway and inhibited in action-locking
    value: 73
    tolerance: 7.3
    unit: neurons
  - quantity: cells not responsive in runaway and inhibited in action-locking
    value: 62
    tolerance: 6.2
    unit: neurons
  - quantity: cells excited in runaway and not responsive in action-locking
    value: 47
    tolerance: 4.7
    unit: neurons
  - quantity: cells not responsive in either
    value: 35
    tolerance: 3.5
    unit: neurons
  criterion: A cell is excited or inhibited when its signal is above or below its baseline by 2 SD, in
    the 2 s after the onset for runaway and in at least one of three 2 s epochs for action-locking
    (Analysis, paragraph 3). Reproduced when excited/inhibited is the largest of the nine groups and
    the four expected counts are within tolerance; partially reproduced when only the first holds.
    The Methods leave open what SD is used on trial averages; the readings are (a) a threshold of 2
    on the mean of the per-trial z-scores and (b) the SD of the averaged trace over the 3 s before
    looming. They also leave open whether the signal is (c) the mean over the span or (d) its
    extreme value. A cell above the threshold in one action-locking epoch and below in another has
    no rule; such cells are counted and reported, first in the class of the larger absolute
    deviation, then in both. The printed groups sum to 250 with n = 248. The smaller groups are
    reported.
- id: figs4b-runaway-action-locking-correlation
  statement: Across cells, the mean responses to runaway and to action-locking are weakly and
    negatively correlated (r = -0.208).
  source: Figure S4B, bottom, and legend
  quote: Runaway vs Action-locking; ncells=248, r=-0.208; R2 =0.043; ***p=<0.0001, Pearson correlation
    coefficient
  statistics:
  - test: Pearson correlation
    statistic: r = -0.208, R2 = 0.043
    p: 0.0001
    p_relation: "<"
    n: 248 cells
  expected:
    quantity: Pearson r of the mean z-scores of 248 cells
    value: -0.208
    tolerance: 0.021
  criterion: Pearson correlation over cells of the average z-score after runaway onset with that after
    action-locking onset. The averaging window is not stated. Readings are (a) 2 s for runaway and 6
    s for action-locking, the spans of the Methods for single cells (Analysis, paragraph 3), (b) 0
    to 7 s for both, the plotted time after the onset, and (c) 0 to 2 s for both. Reproduced when r
    is within tolerance and p < 0.05 under one reading; partially reproduced when r is negative with
    p < 0.05 and out of tolerance.
- id: figs4c-single-trial-reliability
  statement: Single cells respond unreliably across trials; on average a cell is excited in 38% of
    runaway trials and inhibited in 33% of action-locking trials.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure S4C
  quote: the activity of single neurons during a given defensive strategy across trials was also
    variable
  expected:
  - quantity: mean reliability, excited in runaway trials
    value: 38.01
    tolerance: 1.3
    unit: "%"
  - quantity: mean reliability, inhibited in action-locking trials
    value: 32.71
    tolerance: 1.37
    unit: "%"
  criterion: For each cell, the percentage of its mouse's runaway trials in which it is excited, and of
    action-locking trials in which it is inhibited, averaged over 248 cells (Figure S4C legend).
    The rule for a response is that of figs4b-response-categories applied to single trials, with the
    action-locking epochs set by the duration of each response (Analysis, paragraph 4). Open is how
    a duration that is not a multiple of 2 s is cut; the readings are (a) only whole 2 s epochs and
    (b) a last shorter epoch as well. The signal in an epoch has readings (c) and (d) of
    figs4b-response-categories. Reproduced when both means are within tolerance under one
    combination; partially reproduced when one is.
- id: fig3c-eight-clusters
  statement: Unsupervised clustering of the trial-averaged responses of the 248 neurons to runaway and
    action-locking gives 8 clusters.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figures 3C, S4D and S4E
  quote: This analysis revealed 8 clusters of neurons based on their responses surrounding the
    behavioral onset
  expected:
    quantity: number of clusters
    value: 8
    tolerance: 0
  criterion: For each neuron, the average response from -0.5 to 7 s around the action for runaway and
    for action-locking, the two joined as features; PCA; spectral clustering of the component
    scores; the number of clusters that maximises the silhouette score (Clustering and decoding,
    paragraph 1). Seven components are kept, as Figure S4E shows seven (the Methods say only the
    bend of the scree plot). Reproduced when the silhouette score is highest at 8 clusters.
    The paper does not state the affinity of the spectral clustering, its parameters, the range of
    cluster numbers tried, or whether the silhouette is taken on the component scores. It cites
    Namboodiri et al. (2019) for the procedure. Readings for the affinity are the two usual graphs,
    (a) nearest neighbours and (b) a Gaussian kernel, with their parameters chosen by the same
    silhouette score. The range is 2 to at least 12, and the silhouette is on the component scores;
    both are assumptions. The seed is fixed and the result shown for several. The printed cluster
    sizes (26, 30, 22, 33, 28, 35, 29 and 45) are compared with the ones found. Cluster numbers are
    arbitrary. The claims that use them take the paper's labels if the dataset has them. If not,
    the 8-cluster solution is computed and each cluster matched one to one to a cluster of Figure
    3C by the average traces plotted there and by its size, which is an assumption.
- id: figs4f-clusters-in-every-mouse
  statement: Every cluster is represented in each of the four mice.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure S4F
  quote: Clusters were represented in each animal, supporting the strength of independent neuronal
    representations
  depends_on:
  - fig3c-eight-clusters
  criterion: Cells per cluster and mouse, with the clusters of fig3c-eight-clusters. Reproduced when all
    32 pairs of cluster and mouse have at least one cell; partially reproduced when every cluster has
    cells from at least two mice; not reproduced otherwise. The paper's own counts have three empty
    pairs (cluster 3 in mice 1 and 3, cluster 7 in mouse 3), so its legend does not bear out the
    sentence as written; the counts found are shown beside the printed ones.
- id: fig3c-clusters-1-5-follow-bulk
  statement: Clusters 1 to 5 resemble the bulk photometry signal, rising at runaway and falling at
    action-locking.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure 3C
  quote: The responses of clusters 1–5 qualitatively recapitulated fiber photometry Ca2+ dynamics
    time-locked to runaway and action-locking onset
  depends_on:
  - fig3c-eight-clusters
  criterion: Average z-scored trace over the neurons of each cluster, -3 to 7 s from the action, with
    samples before the looming onset left out (Clustering and decoding, paragraph 1). The paper
    gives no measure of the resemblance. It is judged on direction, in the epochs the paper defines
    (-3 to 0, 0 to 3 and 3 to 6 s). A cluster follows the bulk signal when its runaway mean over 0
    to 6 s is above that over -3 to 0 s and its action-locking mean over 0 to 6 s is below that over
    -3 to 0 s. Reproduced when all five do; partially reproduced when three or four do. This measure
    is an assumption.
- id: fig3c-clusters-7-8-weak
  statement: Clusters 7 and 8 are only weakly modulated during runaway and action-locking.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure 3C
  quote: Clusters 7 and 8 instead were weakly modulated during looming-triggered defensive responses
  depends_on:
  - fig3c-eight-clusters
  criterion: Traces as in fig3c-clusters-1-5-follow-bulk. The paper sets no limit for weak. The 2 SD
    limit of its single-cell classes (Analysis, paragraph 3) is used, as an assumption. Reproduced
    when the averaged traces of clusters 7 and 8 stay within 2 z-scores of the baseline from 0 to 7
    s in both behaviours, and their largest absolute values in runaway are below those of clusters 1
    to 5; partially reproduced when this holds for one of the two clusters.
- id: fig3c-clusters-3-6-pre-action
  statement: In clusters 3 and 6 the activity before the action already differs between trials that end
    in runaway and in action-locking.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure 3C
  quote: Clusters 3 and 6 stood out as their pre-action Ca2+ dynamics discriminated the upcoming
    behavior
  depends_on:
  - fig3c-eight-clusters
  criterion: Traces as in fig3c-clusters-1-5-follow-bulk. Figure 3C shows higher activity before
    action-locking than before runaway in both clusters. Reproduced when, in both, the mean over -3
    to 0 s is higher for action-locking and the two means differ by more than the sum of their
    standard errors over neurons (the bands of the figure do not overlap; the legend does not say
    what they are, and SEM is assumed); partially reproduced in one cluster only. The paper gives no
    test here. Its formal test is that of fig4d-clusters-3-6-predict. The same difference is shown
    for the other six clusters.
- id: figs4h-no-locomotion-response
  statement: The activity of the clusters does not follow spontaneous starts and stops of movement.
  source: Results, Heterogeneity of Habenular Neuronal Activity Emerges during Defensive Behaviors,
    paragraph 2; Figure S4H
  quote: LHb clusters activity was not influenced by spontaneous locomotion
  depends_on:
  - fig3c-eight-clusters
  criterion: Episodes of start and of stop of movement outside looming, 5 to 10 per mouse, 4 s wide
    with a 2 s offset, z-scored to the 2 s before the event, averaged per cell and then per cluster
    (Analysis, paragraph 2; Figure S4H). A claim of absence for which the paper names no test. The
    2 SD limit of its single-cell classes over a 2 s span (Analysis, paragraph 3) is used, as an
    assumption. Reproduced when the mean over 0 to 2 s is within 2 z-scores of zero for all 8
    clusters and both events; not reproduced when any is outside. Open is how the episodes were
    chosen, as no speed limit is given. They are used if the dataset marks them; without marked
    episodes the paper gives no rule for finding them.
- id: fig4c-decoding-all-neurons
  statement: Averaged over all neurons, the strategy of a trial can be decoded above chance from
    single-neuron activity before the action (-3 to 0 s), at it (0 to 3 s) and after it (3 to 6 s).
  source: Results, Decoding the Contribution of Habenular Clusters to Threat-Driven Behaviors, paragraph
    1; Figure 4C
  quote: We found that the average decoding accuracy across all recorded neurons was significant for
    each time epoch
  statistics:
  - about: -3 to 0 s
    test: two-sample t test, true against shuffled accuracies
    statistic: t(247) = 3.23
    p: 0.00267
    corrected: Benjamini-Hochberg
    n: 248 neurons
  - about: 0 to 3 s
    test: two-sample t test, true against shuffled accuracies
    statistic: t(247) = 9.37
    p: 1.56e-18
    corrected: Benjamini-Hochberg
    n: 248 neurons
  - about: 3 to 6 s
    test: two-sample t test, true against shuffled accuracies
    statistic: t(247) = 7.54
    p: 6.84e-13
    corrected: Benjamini-Hochberg
    n: 248 neurons
  criterion: For each neuron and epoch, a naive Bayes classifier of runaway against action-locking,
    trained on all trials but one and tested on that one, with three features (slope and y-intercept
    of a linear fit to the fluorescence, and its standard deviation, within the epoch). Chance is the
    mean accuracy over ten shuffles of trial identity. The true and shuffled accuracies of the
    neurons are compared with a two-sample t test, two-sided, Benjamini-Hochberg corrected over the
    three epochs (Clustering and decoding, paragraphs 2 and 3; Figure 4C legend). Reproduced when the
    mean accuracy is above chance with corrected p < 0.05 in all three epochs; partially reproduced
    in one or two. The accuracies above chance are plotted, near 0.04, 0.11 and 0.08, and not
    printed; they are reported against that reading of the figure.
    The printed 247 degrees of freedom would fit a test of the per-neuron differences against zero,
    which the Results also describe; the Methods' two-sample test gives the verdict and the paired
    test is a variant. Four details are open. The likelihood is taken as Gaussian, the usual one for
    continuous features, with class priors from the training trials; both are assumptions. The
    y-intercept has readings (a) at the action onset and (b) at the start of the epoch. Samples
    before the looming onset are missing in the first epoch, and trials with some missing are either
    (c) fitted on the samples left or (d) excluded. Seeds are fixed.
- id: fig4d-clusters-3-6-predict
  statement: Before the action (-3 to 0 s), only neurons of clusters 3 and 6 decode the upcoming
    strategy above chance.
  source: Results, Decoding the Contribution of Habenular Clusters to Threat-Driven Behaviors, paragraph
    1; Figure 4D
  quote: clusters 3 and 6 showed significant decoding (after correcting for multiple comparison) during
    the prediction of action epoch
  statistics:
  - about: cluster 3, -3 to 0 s
    test: two-sample t test, true against shuffled accuracies
    statistic: t = 2.54, printed with 247 degrees of freedom
    p: 0.0299
    corrected: Benjamini-Hochberg
    n: 22 neurons
  - about: cluster 6, -3 to 0 s
    test: two-sample t test, true against shuffled accuracies
    statistic: t = 2.58, printed with 247 degrees of freedom
    p: 0.0263
    corrected: Benjamini-Hochberg
    n: 35 neurons
  depends_on:
  - fig3c-eight-clusters
  - fig4c-decoding-all-neurons
  criterion: The accuracies of fig4c-decoding-all-neurons, with its readings, tested within each cluster
    and corrected by Benjamini-Hochberg over 8 clusters and 3 epochs (Figure 4D legend). Reproduced
    when, in the -3 to 0 s epoch, clusters 3 and 6 are above chance with corrected p < 0.05 and no
    other cluster is; partially reproduced when one of the two is, or when both are together with
    others. The test uses the neurons of the cluster, true against shuffled, with 2n - 2 degrees of
    freedom, which gives the printed p-values from the printed t for this epoch; the paired test is a
    variant.
- id: fig4d-other-clusters-after-action
  statement: After the action, all clusters but cluster 6 decode the strategy above chance in at least
    one epoch (clusters 1, 2, 3, 4, 7 and 8 at 0 to 3 s; clusters 1, 2, 3, 4, 5 and 7 at 3 to 6 s).
  source: Results, Decoding the Contribution of Habenular Clusters to Threat-Driven Behaviors, paragraph
    1; Figure 4D and legend
  quote: whereas other clusters (including cluster 3) showed significant decoding after the action
  statistics:
  - about: cluster 1, 0 to 3 s
    test: two-sample t test
    statistic: t = 6.62
    p: 2.87e-7
    corrected: Benjamini-Hochberg
    n: 26 neurons
  - about: cluster 2, 0 to 3 s
    test: two-sample t test
    statistic: t = 5.03
    p: 4.07e-5
    corrected: Benjamini-Hochberg
    n: 30 neurons
  - about: cluster 3, 0 to 3 s
    test: two-sample t test
    statistic: t = 4.16
    p: 5.35e-4
    corrected: Benjamini-Hochberg
    n: 22 neurons
  - about: cluster 4, 0 to 3 s
    test: two-sample t test
    statistic: t = 4.20
    p: 3.39e-4
    corrected: Benjamini-Hochberg
    n: 33 neurons
  - about: cluster 5, 0 to 3 s
    test: two-sample t test
    statistic: t = 2.07
    p: 0.0654
    corrected: Benjamini-Hochberg
    n: 28 neurons
  - about: cluster 6, 0 to 3 s
    test: two-sample t test
    statistic: t = -0.19
    p: 0.443
    corrected: Benjamini-Hochberg
    n: 35 neurons
  - about: cluster 7, 0 to 3 s
    test: two-sample t test
    statistic: t = 2.25
    p: 0.0454
    corrected: Benjamini-Hochberg
    n: 29 neurons
  - about: cluster 8, 0 to 3 s
    test: two-sample t test
    statistic: t = 4.33
    p: 1.89e-4
    corrected: Benjamini-Hochberg
    n: 45 neurons
  - about: cluster 1, 3 to 6 s
    test: two-sample t test
    statistic: t = 3.13
    p: 0.00778
    corrected: Benjamini-Hochberg
    n: 26 neurons
  - about: cluster 2, 3 to 6 s
    test: two-sample t test
    statistic: t = 8.66
    p: 1.18e-10
    corrected: Benjamini-Hochberg
    n: 30 neurons
  - about: cluster 3, 3 to 6 s
    test: two-sample t test
    statistic: t = 2.99
    p: 0.0112
    corrected: Benjamini-Hochberg
    n: 22 neurons
  - about: cluster 4, 3 to 6 s
    test: two-sample t test
    statistic: t = 4.43
    p: 1.89e-4
    corrected: Benjamini-Hochberg
    n: 33 neurons
  - about: cluster 5, 3 to 6 s
    test: two-sample t test
    statistic: t = 3.27
    p: 0.00567
    corrected: Benjamini-Hochberg
    n: 28 neurons
  - about: cluster 6, 3 to 6 s
    test: two-sample t test
    statistic: t = -2.44
    p: 0.984
    corrected: Benjamini-Hochberg
    n: 35 neurons
  - about: cluster 7, 3 to 6 s
    test: two-sample t test
    statistic: t = 2.42
    p: 0.0322
    corrected: Benjamini-Hochberg
    n: 29 neurons
  - about: cluster 8, 3 to 6 s
    test: two-sample t test
    statistic: t = 1.67
    p: 0.131
    corrected: Benjamini-Hochberg
    n: 45 neurons
  depends_on:
  - fig3c-eight-clusters
  - fig4c-decoding-all-neurons
  criterion: Tests as in fig4d-clusters-3-6-predict, for 0 to 3 and 3 to 6 s. Reproduced when clusters 1
    to 5, 7 and 8 are each above chance with corrected p < 0.05 in at least one of the two epochs and
    cluster 6 is above chance in neither; partially reproduced when cluster 3 and at least three of
    the other six are. The result for each cluster and epoch is shown beside the printed one. For
    cluster 6 the accuracy is at or below chance, and its printed p-values do not follow from a
    two-sided test; only "not above chance" is asked of it.
- id: figs4g-predictive-clusters-caudal
  statement: Neurons of the predictive clusters 3 and 6 lie more caudally in the LHb than those of the
    other clusters (48 of 57 caudal, against 108 of 191).
  source: Results, Decoding the Contribution of Habenular Clusters to Threat-Driven Behaviors, paragraph
    1; Figure S4G
  quote: the clusters related to prediction, clusters 3 and 6, were located caudally with respect to the
    rest of the clusters
  statistics:
  - test: chi-square test
    statistic: X2(1) = 14.4, z = 3.79
    p: 0.0001
    n: 57 neurons of clusters 3 and 6 and 191 of the other clusters
  expected:
  - quantity: share of neurons of clusters 3 and 6 that are caudal (48 of 57)
    value: 0.842
    tolerance: 0.084
  - quantity: share of neurons of the other clusters that are caudal (108 of 191)
    value: 0.565
    tolerance: 0.057
  depends_on:
  - fig3c-eight-clusters
  criterion: A chi-square test on the table of cluster group (3 and 6 against the rest) by position
    (rostral or caudal), without continuity correction, which gives the printed value from the
    printed counts. Reproduced when p < 0.05 with clusters 3 and 6 more caudal and both shares are
    within tolerance; partially reproduced when only the test and its direction hold. The line
    between rostral and caudal is not given. Readings are (a) the middle of the rostrocaudal extent
    of all cells pooled, as in the map of Figure S4G, and (b) the middle of the extent in each
    mouse. A split at the median is excluded, as 92 cells are rostral and 156 caudal.
E
python tools/claims_check.py claims/lecca-2020.yaml paper/*.txt; grep -nE "—|–|[Rr]ather" claims/lecca-2020.yaml; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/lecca-2020.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected','inferred')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/lecca-2020.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""    non responsive/inhibited=62, non responsive/non responsive=35, non responsive/excited=16,
    inhibited/inhibited=6""","""    ... non responsive/non responsive=35, non responsive/excited=16, inhibited/inhibited=6""")
r("""    S1B and S1C
  quote""","""    S1B and S1C (the quote is the title of Figure S1)
  quote""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/lecca-2020.yaml paper/*.txt; git status --short claims paper papers docs tools; awk 'length>104' claims/lecca-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lecca-2020.yaml` with 40 claims. It passes `tools/claims_check.py` with 0 problems, and nothing was committed.

**Text read**
- I read the version of record (Europe PMC, PMC7296347): main text and STAR Methods, Document S1 (Figures S1 to S4 with legends) and Document S2 (the article PDF).
- I viewed the pages with Figures 1 to 4 and S2 to S4. I did not view Videos S1 to S4.
- The paper links no analysis code. It says its data and code were not yet deposited. It links only CNMF-E, a general tool, which I did not read.
- For the dataset, I read only its title and description on Zenodo.

**Claims**

| | Claims |
|---|---|
| Total | 40 |
| With a quote | 40 |
| With statistics | 28 |
| With a criterion | 39 (`fig3a-neurons-imaged` rests on its expected values) |
| With expected values | 22 |

**Details the paper leaves open, with the readings named**
- **AUC window:** the whole plotted window, or from the event onward.
- **Repeated-measures ANOVA:** the same two windows. Greenhouse-Geisser correction is inferred from the printed p-values.
- **Action-locking "reduction":** a fall from the level at onset, or a fall below baseline.
- **Distance and zone of a trial:** taken at looming onset or at behavioural onset. Distance bins are rounded to 0.1 or have the label as upper edge. Zone borders are only drawn.
- **Speed and photon changes:** the 3 s baseline precedes looming or behaviour. The matched off-looming episode is the nearest in speed change or the first within 10%. The photon value is the peak, or the value at peak speed.
- **Jaws firing baseline:** the 10 s before the light, or the 2 to 3 min recording.
- **Single-cell classes:** the SD comes from single trials or the averaged trace, and the signal is a mean or an extreme. Leftover part-epochs are dropped or kept.
- **Runaway and action-locking correlation:** three averaging windows.
- **Clustering:** nearest-neighbour or Gaussian affinity. Seven components are kept, from Figure S4E. If the dataset has no cluster labels, clusters are matched to Figure 3C.
- **Decoding:** the intercept is at action onset or epoch start. Trials with missing samples are fitted on what is left or excluded. Gaussian likelihood and class priors are assumed.
- **Rostral/caudal line:** the middle of the pooled extent, or of each mouse's extent.
- **No test or limit given:** four cluster claims, "weak", "not influenced by locomotion", "recapitulated" and pre-action discrimination, use criteria marked as assumptions.

**Missing from the paper**
- The clustering procedure is cited to Namboodiri et al. (2019), which was not supplied. Its text or code could settle the clustering details.
- There is no rule for picking the spontaneous movement episodes of Figure S4H. That claim needs them marked in the dataset.

**Inconsistencies in the paper, recorded in the file header**
- **Figure S4B:** the categories sum to 250 cells, not 248, and the printed p does not fit its r.
- **Figure S4F:** three cluster and mouse pairs are empty, although the text says every cluster is in each animal.
- **Figure 4D:** the printed 247 degrees of freedom do not give the printed p-values. The Methods' two-sample test does, except for cluster 6 after the action.
- **Figures S2E and S2L:** one ANOVA in each has printed values that do not fit its trial count.

## End of run

25 turns, 5 minutes, $1.93 at API prices, result: success.
