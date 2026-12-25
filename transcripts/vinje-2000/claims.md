# vinje-2000 · claims · run 51795985497

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
ls -la paper; wc paper/*.txt; ls schemas; cat schemas/claims.schema.json; ls claims | grep -iE 'vinje|pvc|gallant'; grep -rln 'pvc-4' --include=* . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-science.287.5456.1273.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/pvc-4.data-description.txt papers/match/crcns-pvc-4.yaml papers/datasets/vinje-2000.yaml; grep -n -A12 'vinje\|pvc-4' papers/manifest.yaml | head -40
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-science.287.5456.1273.pdf"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import fitz,os
d=fitz.open('paper/10.1126-science.287.5456.1273.pdf');p=d[1]
print(p.rect,os.environ['TMPDIR'])
w,h=p.rect.width,p.rect.height
p.get_pixmap(matrix=fitz.Matrix(5,5),clip=fitz.Rect(.36*w,.36*h,.65*w,.7*h)).save(os.environ['TMPDIR']+'/f2.png')
E
which pdftoppm; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,zlib,importlib.util as u
print([m for m in('pypdf','pdfplumber','pdfminer','PIL','numpy') if u.find_spec(m)])
b=open('paper/10.1126-science.287.5456.1273.pdf','rb').read()
for m in re.finditer(rb'stream\r?\n',b):
    try: s=zlib.decompressobj().decompress(b[m.end():])
    except Exception: continue
    if b' re' in s and (b'2xCRF' in s or b'CRF' in s): 
        i=s.find(b'2xCRF'); print(m.start(),len(s),i); 
        if i>0:
            print(s[max(0,i-7000):i+9000].decode('latin1'))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,zlib
b=open('paper/10.1126-science.287.5456.1273.pdf','rb').read()
for st in (89720,):
    m=re.compile(rb'stream\r?\n').match(b,st)
    s=zlib.decompressobj().decompress(b[m.end():]).decode('latin1')
    for k in ('xCRF','Sparseness','n = ','(47)','= 47'):
        print(k,[x.start() for x in re.finditer(re.escape(k),s)][:12])
    i=s.find('xCRF'); 
    # list fill-colour + re/path summary around the figure
    j=[x.start() for x in re.finditer('xCRF',s)]
    print(s[j[0]-3000:j[0]+3000] if j else s[:3000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,zlib
b=open('paper/10.1126-science.287.5456.1273.pdf','rb').read()
m=re.compile(rb'stream\r?\n').match(b,89720)
s=zlib.decompressobj().decompress(b[m.end():]).decode('latin1')
i=s.find('/GS3 gs')
col='?';path=[]
num=r'-?[\d.]+'
for off,l in enumerate(s.split('\n')):
    l=l.strip()
    if re.fullmatch(rf'({num} )+(g|k|rg|scn)|/\S+ gs',l): col=l
    elif l.endswith((' m',' l',' c')): path.append(tuple(map(float,l.split()[-3:-1])))
    elif l.endswith(' re'):
        x,y,w,h=map(float,l.split()[:4]); path+= [(x,y),(x+w,y+h)]
    elif l in('f','B','b','S','s','f*','b*','B*'):
        if path:
            X=[p[0] for p in path];Y=[p[1] for p in path]
            if 270<min(X)<445 and 170<min(Y)<480 and max(X)-min(X)>5: print(col,l,round(min(X),1),round(max(X),1),round(min(Y),1),round(max(Y),1),len(path))
        path=[]
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,zlib
b=open('paper/10.1126-science.287.5456.1273.pdf','rb').read()
m=re.compile(rb'stream\r?\n').match(b,89720)
s=zlib.decompressobj().decompress(b[m.end():]).decode('latin1')
num=r'-?[\d.]+';col='?';path=[]
B={2:376.1,3:319.6,4:263.1,1:432.6};T={}
for l in s.split('\n'):
    l=l.strip()
    if re.fullmatch(rf'({num} )+(g|k|rg|scn)',l): col=l
    elif l.endswith((' m',' l',' c')): path.append(tuple(map(float,l.split()[-3:-1])))
    elif l.endswith(' re'):
        x,y,w,h=map(float,l.split()[:4]); path+= [(x,y),(x+w,y+h)]
    elif l in('f','B','b','S','s','f*','b*','B*'):
        if path and l!='S':
            X=[p[0] for p in path];Y=[p[1] for p in path]
            for k,v in B.items():
                if abs(min(Y)-v)<.3 and 230<min(X)<400 and 10<max(X)-min(X)<16:
                    T.setdefault((k,col),[]).append((round(min(X),1),round((max(Y)-min(Y))/5.65,2)))
        path=[]
for k in sorted(T): print(k,sum(h for _,h in T[k]),T[k])
# separation-angle histograms: bar tops
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/vinje-2000.yaml <<'E'
# Claims for Vinje & Gallant (2000), "Sparse Coding and Decorrelation in Primary Visual Cortex
# During Natural Vision", Science 287, 1273-1276.
# Source: the version of record (PDF, text extracted from it), read in full. The Methods are the
# paper's numbered "References and Notes" (notes 9 to 24). The paper has no supplement and links
# no code or data, so no code was read. Figures 1 to 4 were read from the PDF. The counts of
# significant neurons in Figure 2 were read from the heights of its bars in the PDF's vector
# drawing; the bars of each panel add up to the n printed in it.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md. The reader had seen the description of the
# dataset on the archive (its readme), and none of its data.
#
# The data the paper used
# - Subjects: two awake, behaving macaques (Macaca mulatta); extracellular recordings of 61
#   well-isolated single V1 neurons (note 11). Fixation within 0.35 degrees. CRF diameters about
#   20 to 50 min of arc; manual estimates confirmed by reverse correlation in 38 of 61 (note 15).
# - Natural vision movies: gray-scale patches of a natural scene along a simulated scan path,
#   fixations drawn from a gaussian (mean 350 ms, SD 50 ms; note 9), 13.8-ms frames at 72 Hz,
#   5 to 10 s long, shown in 5-s segments on successive trials, sizes interleaved. Patches one,
#   two, three and four times the CRF diameter; Figure 2 prints n = 47, 39, 30 and 38 neurons.
# - Subsets: 36 cells for the frame-by-frame modulation; 12 neurons with a ring at the CRF
#   border; 11 neurons (17 episodes) with free viewing and matched movies; 22 neurons with
#   dynamic grating sequences (one and two times the CRF); 400 (CRF) and 241 (4x) neuron pairs
#   for the separation angles; 19 neurons with the compound grating (CRF grating plus nCRF probe).
# - Measured variables: spikes per movie frame, the PSTH over trials, and derived statistics.
#
# Terms: CRF, classical receptive field; nCRF, nonclassical receptive field; 1x to 4x, patch
# diameter as a multiple of the CRF diameter; S, the sparseness statistic.
#
# Tolerances are 10% of the reported value, as the paper gives no spread for any number.
# "P <= 0.001" in the paper is recorded as 0.001 with the relation "<", as the schema has no
# "<=". Note 13 gives the only test used in the paper, a randomization test with 1000 random
# permutations "of the relevant data"; it does not say what is permuted or whether tests are one
# or two sided. Each criterion names the permutations that text allows. The tests are run two
# sided with the direction required as well, a choice made here because the paper is silent.
schema_version: 2
paper: doi:10.1126/science.287.5456.1273
claims:
- id: fig1-example-neuron
  statement: In an example neuron, sparseness rises from 16% for a movie confined to the CRF to 53%
    for a movie four times the CRF diameter.
  source: Figure 1B and 1C, and the legend of Figure 1
  quote: The sparseness of these data is 16%, which implies a dense distribution of responses across
    the stimulus set. ... Stimulation of the nCRF increases sparseness to 53%.
  expected:
  - quantity: S of the example neuron, stimulus confined to the CRF
    value: 16
    tolerance: 1.6
    unit: "%"
  - quantity: S of the example neuron, stimulus four times the CRF diameter
    value: 53
    tolerance: 5.3
    unit: "%"
  criterion: S as in fig2-mean-sparseness, for the one neuron and movie of Figure 1 (20
    presentations of each size, about 5 s shown). The paper does not name the neuron. It can be
    tested only if the neuron can be identified by something other than its S values, such as the
    PSTHs drawn in Figure 1; a neuron picked because its two values match is not a test.
- id: fig2-mean-sparseness
  statement: The mean sparseness of single V1 neurons is 41%, 52%, 61% and 62% for natural vision
    movies one, two, three and four times the CRF diameter.
  source: Figure 2 and its legend
  quote: Mean sparseness values are 41%, 52%, 61%, and 62% for stimuli one, two, three, and four times
    the CRF diameter, respectively.
  expected:
  - quantity: mean S, 1x CRF
    value: 41
    tolerance: 4.1
    unit: "%"
  - quantity: mean S, 2x CRF
    value: 52
    tolerance: 5.2
    unit: "%"
  - quantity: mean S, 3x CRF
    value: 61
    tolerance: 6.1
    unit: "%"
  - quantity: mean S, 4x CRF
    value: 62
    tolerance: 6.2
    unit: "%"
  criterion: S = (1 - A) / (1 - 1/n), with A = (sum of r_i / n)^2 / (sum of r_i^2 / n), where r_i is
    the response to the ith 13.8-ms movie frame averaged across trials and n is the number of
    movie frames (page 1273, paragraph on Figure 1; note 12). The mean is over all neurons tested
    at that size (Figure 2, n = 47, 39, 30 and 38). Open in the paper is how a neuron shown more
    than one movie, or a movie in several 5-s segments (note 11), gets its one value. The readings
    are (a) one S over the frames of all its movies together, and (b) S per movie, averaged over
    the neuron's movies. Reproduced when all four means are within tolerance.
- id: sparseness-increases-with-size
  statement: The sparseness of single V1 neurons increases systematically and significantly as the
    natural vision movie grows beyond the CRF.
  source: Page 1273, paragraph beginning "Distributions of S across the sample"; Figure 2
  quote: As stimulus size increases, sparseness increases systematically
  statistics:
  - test: randomization test, 1000 permutations
    p: 0.01
    p_relation: "<"
    n: 47, 39, 30 and 38 neurons at one, two, three and four times the CRF diameter
  depends_on:
  - fig2-mean-sparseness
  criterion: S per neuron and size as in fig2-mean-sparseness. A randomization test with 1000
    permutations (note 13) at the paper's P < 0.01. The paper does not say which comparison the
    P-value belongs to or what is permuted. The readings are (a) each of 2x, 3x and 4x against
    1x, permuting size labels across the neurons' S values; (b) the same comparisons within the
    neurons tested at both sizes, exchanging the two values of a neuron; (c) one test of a rise of
    S over the four sizes, permuting size labels over all values, with the slope of S on size as
    the statistic. Reproduced when mean S is higher at 2x than at 1x and higher at 3x and 4x than
    at 2x, and the test is significant (for a and b, in all three comparisons).
- id: sparseness-saturates
  statement: Sparseness saturates when stimuli are three to four times the size of the CRF.
  source: Page 1273, paragraph beginning "Distributions of S across the sample"; Figure 2
  quote: The sparseness statistic saturates when stimuli are three to four times the size of the CRF
  depends_on:
  - fig2-mean-sparseness
  criterion: The paper gives no test of saturation; the statement rests on the means of Figure 2
    (41, 52, 61 and 62%), where the step from 3x to 4x is 1 point against 11 and 9 points for the
    steps before it. Judged on the same means, computed as in fig2-mean-sparseness. Reproduced
    when the change in mean S from 3x to 4x is smaller than both the rise from 1x to 2x and the
    rise from 2x to 3x. The means over only the neurons tested at both 3x and 4x are shown as a
    variant, since the sample differs between sizes.
- id: fig2-sshift
  statement: Relative to the largest shift possible, nCRF stimulation shifts the sparseness of
    single neurons by 18%, 32% and 36% on average for stimuli two, three and four times the CRF
    diameter.
  source: Legend of Figure 2
  quote: Average Sshift values are 18%, 32%, and 36% for stimuli two, three, and four times the CRF
    diameter, respectively.
  expected:
  - quantity: mean Sshift, 2x CRF
    value: 18
    tolerance: 1.8
    unit: "%"
  - quantity: mean Sshift, 3x CRF
    value: 32
    tolerance: 3.2
    unit: "%"
  - quantity: mean Sshift, 4x CRF
    value: 36
    tolerance: 3.6
    unit: "%"
  criterion: Sshift = (S_nCRF - S_CRF) / (1 - S_CRF) per neuron (legend of Figure 2), with S as in
    fig2-mean-sparseness and as a fraction, for each neuron tested at 1x and at the larger size.
    The average is the mean over neurons. The two readings of a neuron's S (all movies together, or
    per movie and averaged) carry over; under the second, Sshift is taken per movie and averaged.
    Reproduced when all three averages are within tolerance.
- id: fig2-individual-neurons
  statement: Most single neurons shift their sparseness significantly with nCRF stimulation, 25 of
    39 at two, 22 of 30 at three and 33 of 38 at four times the CRF diameter.
  source: Figure 2, black bars of the 2xCRF, 3xCRF and 4xCRF panels, and the legend
  quote: Neurons with statistically significant ... shifts are black and are stacked on top of those
    with insignificant shifts.
  expected:
  - quantity: neurons with a significant shift, 2x CRF (25 of 39)
    value: 64.1
    tolerance: 6.4
    unit: "%"
  - quantity: neurons with a significant shift, 3x CRF (22 of 30)
    value: 73.3
    tolerance: 7.3
    unit: "%"
  - quantity: neurons with a significant shift, 4x CRF (33 of 38)
    value: 86.8
    tolerance: 8.7
    unit: "%"
  criterion: The counts are read from the heights of the black and gray bars; the text states none.
    Per neuron, the shift in S from 1x to the larger size against a randomization test with 1000
    permutations (note 13) at P < 0.01 (legend of Figure 2). The paper does not say what is
    permuted within a neuron. The readings are (a) whole trials are reassigned at random between
    the two sizes and both S values recomputed, and (b) the two trial-averaged responses to each
    frame are exchanged at random between the sizes. The legend speaks of shifts, so shifts in
    either direction count, and the number of significant decreases is reported. Reproduced when
    all three percentages are within tolerance; partially reproduced when more than half of the
    neurons shift significantly at every size but a percentage is outside its tolerance.
- id: fixation-average-lowers-sparseness
  statement: Averaging the responses within each simulated fixation lowers sparseness
    significantly, to 23%, 34%, 42% and 45% for stimuli one to four times the CRF diameter, so
    transients and adaptation contribute to sparseness.
  source: Note 14; page 1273, paragraph beginning "The simulated saccades in our natural vision
    movies"
  quote: If responses are averaged within a fixation, sparseness declines from 41 to 23%, 52 to 34%,
    61 to 42%, and 62 to 45% for stimuli one, two, three, and four times the size of the CRF,
    respectively.
  statistics:
  - about: fixation-based against frame-based sparseness
    test: randomization test, 1000 permutations
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: mean S of fixation averages, 1x CRF
    value: 23
    tolerance: 2.3
    unit: "%"
  - quantity: mean S of fixation averages, 2x CRF
    value: 34
    tolerance: 3.4
    unit: "%"
  - quantity: mean S of fixation averages, 3x CRF
    value: 42
    tolerance: 4.2
    unit: "%"
  - quantity: mean S of fixation averages, 4x CRF
    value: 45
    tolerance: 4.5
    unit: "%"
  depends_on:
  - fig2-mean-sparseness
  criterion: S as in fig2-mean-sparseness, with r_i the mean response over the frames of the ith
    fixation and n the number of fixations (page 1273, "after averaging all responses within each
    fixation"). Fixations are the stationary periods of the simulated scan path between simulated
    saccades (note 9). Open in the paper is the delay between a fixation and its response. The
    readings are (a) no delay, and (b) a delay equal to the neuron's peak response latency, the
    only latency the paper uses (note 19, for gratings). Also open is where the frames of a
    saccade go, (i) left out or (ii) counted with the fixation they lead into. The test compares
    fixation-based with frame-based S at each size, permuting (a) labels across all values or (b)
    the two values within each neuron. Reproduced when the four means are within tolerance and the
    fixation-based S is lower at P < 0.05 at every size; partially reproduced when the decrease is
    significant at every size but a mean is outside its tolerance.
- id: fixation-average-still-increases
  statement: Sparseness computed on fixation averages still increases with nCRF stimulation, so
    transients and adaptation do not account for all of the nCRF effect.
  source: Page 1273, paragraph beginning "The simulated saccades in our natural vision movies"; note
    14
  quote: but sparseness still increases with increasing nCRF stimulation (14). Thus, transient
    responses and adaptation contribute to sparseness but do not account for all of the observed
    nCRF effects.
  depends_on:
  - fixation-average-lowers-sparseness
  criterion: The paper gives means and no test for this increase (23, 34, 42 and 45%). Judged on the
    means of fixation-average-lowers-sparseness, under each of its readings. Reproduced when mean
    fixation-based S rises at every step from 1x to 4x; partially reproduced when 2x, 3x and 4x
    all exceed 1x but a step between them does not rise. The randomization tests of
    sparseness-increases-with-size are run on these values and reported, without deciding the
    outcome.
- id: frames-modulated
  statement: Stimulation of the nCRF with movies four times the CRF diameter significantly modulates
    the response in 29% of all movie frames.
  source: Page 1273, paragraph beginning "We reanalyzed a subset of cells"
  quote: Twenty-nine percent of all the frames in this sample are significantly modulated
  expected:
    quantity: movie frames with a significantly different response at 4x and 1x CRF
    value: 29
    tolerance: 2.9
    unit: "%"
  criterion: For each neuron tested at 1x and 4x and each movie frame, the response at 4x against
    the response at 1x, by a randomization test with 1000 permutations (note 13) at P < 0.05
    (page 1273). The denominator is all frames of all cells pooled ("all the frames in this
    sample"). The paper does not say what is permuted; for a single frame, the only data are the
    trials, so trials are reassigned between the two sizes. No correction for multiple frames is
    mentioned, and none is applied. The paper used 36 cells without saying how the subset was
    chosen (38 have 4x data in Figure 2); all neurons with single trials at both sizes are used.
    Reproduced when the percentage is within tolerance.
- id: suppression-exceeds-excitation
  statement: Natural nCRF stimulation both suppresses and enhances the response, with suppressed
    frames outnumbering enhanced ones by about 4.5 to 1.
  source: Page 1273, paragraph beginning "We reanalyzed a subset of cells"
  quote: the ratio of suppression to excitation is about 4.5 to 1. ... Thus, natural nCRF stimulation
    appears to increase sparseness by both enhancing and suppressing specific epochs of the
    response.
  expected:
    quantity: ratio of suppression to excitation, 4x against 1x CRF
    value: 4.5
    tolerance: 0.45
  depends_on:
  - frames-modulated
  criterion: Over the significantly modulated frames of frames-modulated, a frame is suppressed when
    its response is lower at 4x than at 1x and enhanced when it is higher. The paper does not
    define the ratio. The readings are (a) the number of suppressed over the number of enhanced
    frames, pooled over cells, which the sentence it ends (a count of frames) best supports, and
    (b) the summed decrease in response over the summed increase, over the same frames. Reproduced
    when the ratio is within tolerance; partially reproduced when suppression exceeds excitation
    and both occur, but the ratio is outside the tolerance.
- id: excitation-at-onset
  statement: Enhancement by the nCRF is often concentrated in the transients after simulated
    saccades, whereas suppression reduces responses across the entire fixation.
  source: Page 1273, paragraph beginning "We reanalyzed a subset of cells"
  quote: Excitation is often concentrated in the onset transients that occur after simulated saccades,
    whereas suppression reduces responses across an entire fixation.
  depends_on:
  - frames-modulated
  - suppression-exceeds-excitation
  criterion: The paper gives no measure, window or test for this; it is a description. What the
    sentence fixes is the comparison, the position within the fixation of enhanced against
    suppressed frames. Judged by the time from the end of the preceding simulated saccade to each
    significantly enhanced and each significantly suppressed frame. Reproduced when the enhanced
    frames lie earlier in the fixation on average than the suppressed frames, by a randomization
    test (note 13, 1000 permutations of the enhanced and suppressed labels) at P < 0.05. The
    distribution of both over the fixation is shown. The measure is not the paper's, so the
    outcome rests on an assumption.
- id: ring-control
  statement: Adding a sharp ring at the CRF border to a movie four times the CRF diameter increases
    sparseness by 8% on average, so the patch border does not explain the nCRF effect and may
    inflate the sparseness of CRF-sized stimuli slightly.
  source: Page 1273, last paragraph, continued on page 1274
  quote: The addition of the CRF-diameter ring increases sparseness by an average of 8% ... relative to
    that observed without the ring.
  expected:
    quantity: increase in S with the ring, 4x CRF
    value: 8
    tolerance: 0.8
    unit: "%"
  criterion: S as in fig2-mean-sparseness for the same 4x movie with and without the ring, in each
    of the neurons tested with both (12 in the paper). No test is reported. The readings of the 8%
    are (a) the mean over neurons of (S_ring - S_no ring) / S_no ring, which "relative to" best
    supports, and (b) the mean difference in S, in percentage points. Reproduced when the increase
    is within tolerance.
- id: free-viewing-matches-movies
  statement: The sparseness of responses during free viewing of natural scenes is highly correlated
    with that during movies re-creating the same viewing episodes (r = 0.91), with a regression
    slope of 1.2, so free viewing is slightly more sparse.
  source: Page 1274, paragraph beginning "The data presented above were acquired"
  quote: Sparseness values obtained during free viewing and with natural vision movies are highly
    correlated ... However, the slope of the regression line is 1.2, which suggests that free
    viewing produces a slightly more sparse response than do natural vision movies simulating free
    viewing.
  expected:
  - quantity: correlation of S in free viewing with S for the matched movies
    value: 0.91
    tolerance: 0.091
  - quantity: slope of the regression line
    value: 1.2
    tolerance: 0.12
  criterion: One point per free-viewing episode (17 episodes in 11 neurons). S of the single spike
    train of the episode, against the mean over repetitions of the S of each single-repetition
    spike train of the movie that re-created it (note 18). The movies were three or four times the
    CRF and are combined (note 17). The correlation is taken as Pearson's r, the usual meaning of
    r with a regression line. The slope is read with free viewing on the ordinate, since a slope
    above 1 is said to mean that free viewing is more sparse. Whether the line has an intercept is
    not said; the readings are least squares (a) with an intercept and (b) through the origin.
    Reproduced when r and the slope are both within tolerance.
- id: gratings-as-sparse-as-movies
  statement: Sparseness obtained with dynamic grating sequences does not differ significantly from
    that obtained with natural vision movies, for stimuli one and two times the CRF, so the
    sparsening is not specific to natural stimuli.
  source: Page 1274, paragraph beginning "As a final control"
  quote: The sparseness values obtained with gratings and natural vision movies are not significantly
    different from each other
  criterion: A claim of absence, judged on the paper's test, the randomization test with 1000
    permutations used throughout (note 13). For gratings, S is computed from the mean responses
    across stimulus bins (10-degree orientation steps by 6 to 12 spatial frequency steps, averaged
    over phase) at the peak response latency, found by reverse correlation (note 19). For movies,
    S is as in fig2-mean-sparseness. Gratings are compared with movies at 1x and at 2x, over the
    neurons tested with gratings (22 in the paper), permuting the stimulus labels. Reproduced when
    neither size gives P < 0.05, the paper's more lenient threshold for sparseness; not reproduced
    when either does. The paper prints no P-value and names no threshold for this test, and does
    not say whether the comparison was paired or made per size; a test within neurons, one that
    pools the sizes, and the 0.01 threshold are shown as variants. The mean difference in S is
    given either way.
- id: population-kurtosis
  statement: The kurtosis of the population response distribution is 4.1 for movies confined to the
    CRF and increases significantly to 5.2, 8.7 and 10.2 for movies two, three and four times the
    CRF diameter, so nCRF stimulation makes the population response more sparse.
  source: Page 1275, paragraph beginning "RD kurtosis is 4.1"
  quote: RD kurtosis is 4.1 when stimuli are confined to the CRF, ... However, when stimuli are two,
    three, or four times the CRF diameter, kurtosis values increase significantly to 5.2, 8.7, and
    10.2, respectively
  statistics:
  - about: kurtosis at two, three and four times the CRF diameter against the CRF alone
    test: randomization test, 1000 permutations
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: kurtosis of the response distribution, 1x CRF
    value: 4.1
    tolerance: 0.41
  - quantity: kurtosis of the response distribution, 2x CRF
    value: 5.2
    tolerance: 0.52
  - quantity: kurtosis of the response distribution, 3x CRF
    value: 8.7
    tolerance: 0.87
  - quantity: kurtosis of the response distribution, 4x CRF
    value: 10.2
    tolerance: 1.02
  criterion: For each size, the responses (action potentials per movie frame) are pooled over all
    cells and all stimuli (page 1274), reflected about the origin to give a symmetric distribution
    of zero mean (note 21), and their kurtosis taken. The paper calls it "the fourth moment of
    this distribution about its mean value" and does not give the formula; a raw fourth moment
    would carry units, so it is read as standardized by the squared variance, (a) as it is
    (gaussian = 3) or (b) with 3 subtracted (gaussian = 0). Also open is the response pooled, (i)
    the response to each frame averaged across trials, as r_i of the sparseness statistic, or (ii)
    the count of each frame on each trial. No scaling of the cells' rates is mentioned, so none is
    applied. The randomization test (note 13) permutes size labels over (1) the pooled responses
    or (2) whole cells. Reproduced when, under one combination, the four values are within
    tolerance and each larger size exceeds 1x at P of 0.001 or less; partially reproduced when the
    increases are significant at all three sizes but a value is outside its tolerance.
- id: fig3-separation-angle
  statement: The nCRF decorrelates V1 neurons. The mean separation angle between the response
    vectors of neuron pairs rises from 51 degrees with movies confined to the CRF to 67 degrees
    with movies four times the CRF diameter.
  source: Figure 3 and its legend; page 1275, paragraph beginning "Figure 3 shows the distribution"
  quote: The mean separation angle is 51°, indicating substantial response similarity. ... The mean of
    this distribution is 67°, which is significantly larger than the mean of the distribution
    obtained from CRF stimulation alone
  statistics:
  - about: separation angles at four times the CRF diameter against the CRF alone
    test: randomization test, 1000 permutations
    p: 0.001
    p_relation: "<"
    n: 400 neuron pairs with CRF stimuli and 241 with stimuli four times the CRF diameter
  expected:
  - quantity: mean separation angle, 1x CRF
    value: 51
    tolerance: 5.1
    unit: degrees
  - quantity: mean separation angle, 4x CRF
    value: 67
    tolerance: 6.7
    unit: degrees
  criterion: For each pair of neurons recorded in separate sessions with movies made from the same
    scan path and natural scene (page 1275), cos(angle) = P1.P2 / (|P1| |P2|), with P1 and P2 the
    PSTH response vectors over the movie's frames (note 22), without subtracting the mean. The
    paper speaks of "randomly selected pairs" and does not say how they were drawn. The readings
    are (a) all eligible pairs and (b) a random draw of as many pairs as Figure 3 has (400 and
    241), when there are more. The randomization test (note 13) permutes the size labels (i) over
    pairs, as the distributions of pairs compared in Figure 3 imply, or (ii) over neurons, by
    exchanging a neuron's two responses. Reproduced when both means are within tolerance and the
    angle is larger at 4x at P of 0.001 or less; partially reproduced when the increase is
    significant but a mean is outside its tolerance.
- id: decorrelation-other-measures
  statement: The nCRF also decorrelates neuron pairs significantly when similarity is measured by the
    linear correlation coefficient or by Di Lorenzo's neural discrimination index.
  source: Note 23
  quote: For each neuron pair we also computed both the linear correlation coefficient and the neural
    discrimination index of Di Lorenzo. In both cases, nCRF stimulation leads to significant
    decorrelation
  statistics:
  - about: both measures, four times the CRF diameter against the CRF alone
    test: randomization test, 1000 permutations
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig3-separation-angle
  criterion: The pairs, response vectors, readings and randomization test of fig3-separation-angle,
    with (1) the linear (Pearson) correlation coefficient of the two PSTH vectors and (2) the
    neural discrimination index. The paper does not define the index and cites P. Di Lorenzo, J.
    Neurophysiol. 62, 823 (1989) for it; its formula must be taken from there. Reproduced when both
    measures show less similar responses at 4x than at 1x at P of 0.001 or less; partially
    reproduced when one does. If the index cannot be computed, the correlation coefficient alone
    is reported and the outcome is at most partial.
- id: decorrelation-identical-crf-size
  statement: The decorrelating effect of the nCRF remains significant when only neuron pairs with
    identical CRF sizes, and so identical stimuli, are used.
  source: Note 23
  quote: we also performed all similarity analyses on a data set restricted to neuron pairs with
    identical CRF sizes (and thus identical stimulation). Under these conditions the decorrelating
    effect of the nCRF remains significant
  statistics:
  - test: randomization test, 1000 permutations
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig3-separation-angle
  - decorrelation-other-measures
  criterion: The analyses of fig3-separation-angle and decorrelation-other-measures, on the pairs
    whose two neurons have the same CRF size and so saw the same movie. The paper does not give the
    number of such pairs. Reproduced when the separation angle is larger, and the other measures
    show less similarity, at 4x than at 1x at P of 0.001 or less; partially reproduced when this
    holds for the separation angle but not for every measure computed.
- id: fig4-diverse-ncrf-domains
  statement: The strength, sign and spatial distribution of nCRF domains vary widely across V1
    neurons; many have irregular domains and some a fairly uniform one.
  source: Page 1275, paragraph beginning "In a final experiment"; Figure 4B to 4D
  quote: The strength, sign, and spatial distribution of nCRF domains vary widely across cells ... Many
    cells have irregular nCRF domains (Fig. 4, B and C), although some have a fairly uniform
    structure (Fig. 4D).
  criterion: Per neuron tested with the compound grating (19 in the paper), the mean response as a
    function of the position of the probe grating in the annulus between one and two CRF diameters,
    by reverse correlation, collapsing over the probe's other parameters, against the mean
    response on interleaved trials with the conditioning grating alone (note 24; legend of Figure
    4). The paper gives no measure of strength or irregularity, no test, no counts, no number of
    probe positions and no latency for this analysis. What it fixes is the sign relative to the
    baseline and the shape over positions. Reproduced when the sample has both neurons suppressed
    and neurons enhanced by the probe on average over positions, and both neurons whose response
    varies with probe position and neurons where it does not, by the randomization test of note 13
    (probe positions permuted over frames) at P < 0.05. The latency is read as the peak response
    latency, as for the other grating sequences (note 19). The test of uniformity is not the
    paper's, so the outcome rests on an assumption.
- id: fig4-example-neurons
  statement: Of three example neurons, one is suppressed by nCRF stimulation, more at the sides than
    at the ends, one is enhanced, more at the sides than at the ends, and one is weakly and
    uniformly suppressed; in all three nCRF stimulation with natural vision movies significantly
    increases sparseness.
  source: Figure 4B to 4D and the legend
  quote: This cell is suppressed by nCRF stimulation; side suppression is larger than end suppression.
    ... A cell that is enhanced by nCRF stimulation; side enhancement is larger than end
    enhancement. ... A cell that is weakly and uniformly suppressed by nCRF stimulation. For all
    three neurons shown here, nCRF stimulation with natural vision movies significantly increases
    sparseness
  statistics:
  - about: sparseness with against without nCRF stimulation, each of the three neurons
    test: randomization test, 1000 permutations
    p: 0.01
    p_relation: "<"
    n: 3 neurons, each tested on its own
  depends_on:
  - fig2-individual-neurons
  criterion: The paper does not name the three neurons, so this can be tested only if they can be
    identified, for example by the profiles drawn in Figure 4. For those neurons, the profile over
    probe position as in fig4-diverse-ncrf-domains, with the ends along the preferred orientation
    and the sides across it (legend of Figure 4), and the test of a shift in S as in
    fig2-individual-neurons at P < 0.01. The size of the movie is not given; the readings are 2x,
    3x and 4x. Reproduced when the three profiles have the sign and the side and end order stated
    and S rises significantly in each neuron.
E
python tools/claims_check.py claims/vinje-2000.yaml paper/10.1126-science.287.5456.1273.txt
grep -niE '—|–|\brather\b' claims/vinje-2000.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/vinje-2000.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')]);i={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in i])"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/vinje-2000.yaml`: 20 claims, all with quotes. `claims_check.py` reports 0 problems. I did not commit it.

**Text read:** the version of record (*Science* 287, 1273–1276), in full. The Methods are the paper's numbered notes 9 to 24. The paper has no supplement and links no code. I also read the dataset's readme, but none of its data.

**Counts:** 20 quotes, 7 claims with statistics, 20 with criteria and 11 with expected values. All tolerances are 10%, because the paper gives no spread for any number.

**Read from a figure:** the text gives no counts of significant neurons for Fig. 2. I took them from the bar heights in the PDF: 25 of 39, 22 of 30 and 33 of 38. The bars add up to the printed n in each panel.

**Details the paper leaves open, with the readings named:**

| Detail | Readings |
|---|---|
| What the randomization tests permute | Size labels across neurons, exchange within neurons, or a trend over sizes; for one neuron, trials or frame responses; for pairs, pairs or neurons |
| One sparseness value for a neuron with several movies | All frames together, or per movie then averaged |
| Fixation averages | No delay or the peak response latency; saccade frames dropped or kept |
| Suppression to excitation ratio (4.5 to 1) | Frame counts, or summed response change |
| Ring effect (8%) | Relative change, or percentage points |
| Free-viewing regression | With an intercept, or through the origin |
| Kurtosis | With or without subtracting 3; trial-averaged responses or single-trial counts |
| Neuron pairs | All eligible pairs, or a random draw of 400 and 241 |
| Movie size for the Fig. 4 example neurons | 2x, 3x or 4x the classical receptive field |

One-sided or two-sided testing is never stated. I chose two-sided with the direction also required, and the file says so.

**Missing from the paper:**
- **Example neurons:** those in Figs. 1 and 4 are not named, so they can be tested only if identified independently.
- **Di Lorenzo's discrimination index:** it is cited but not defined. Without the formula, that claim is at most partially reproduced.
- **Gratings against movies:** no P-value, threshold or pairing is given. I judge it at 0.05 for each size, with the alternatives as variants.
- **No measure or test:** none is given for excitation at fixation onset or for the diversity of surround (nCRF) domains. Those two outcomes rest on a stated assumption. Saturation also has no test, so it is judged on the reported means.
- **Subset of 36 cells:** the paper does not say how it was chosen.

The schema has no "≤", so the paper's "P ≤ 0.001" is recorded as "<" and noted in the file's opening comment.

## End of run

17 turns, 3 minutes, $1.26 at API prices, result: success.
