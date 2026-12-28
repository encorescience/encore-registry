# prentice-2016 · claims · run 52221026279

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims/prentice* papers/datasets/prentice* 2>&1; cat papers/datasets/prentice-2016.yaml; cat tools/claims_check.py | head -60; sed -n 1,130p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 131,240p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 241,314p paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005148.txt",
 "limit": 240
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; which pdftotext pdftoppm; pdftotext -layout *.supp*.pdf - | wc; python -c "import pypdf" ; python -c "import fitz"; cd ..; sed -n '/^def main/,$p' tools/claims_check.py | head -80; grep -n -i 'github\|dryad\|code' paper/*.txt | cut -c1-300 | tail -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005148.supp-pcbi.1005148.s001.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement exists only as a PDF and there is no reader installed. I'll try a PDF library in a temporary directory.

**Agent calls Bash**

```bash
pip install -q --target "$TMPDIR/pdf" pymupdf 2>&1 | tail -3; cat > $TMPDIR/x.py <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/pdf')
import fitz
d=fitz.open(sys.argv[1]); print(len(d))
o=open(os.environ['TMPDIR']+'/supp.txt','w')
for i,p in enumerate(d):
    o.write(f'\n=== page {i+1}\n'+p.get_text()); p.get_pixmap(dpi=90).save(os.environ['TMPDIR']+f'/p{i+1}.png')
E
python -I $TMPDIR/x.py paper/*.pdf; wc $TMPDIR/supp.txt; echo $TMPDIR; head -c 28000 $TMPDIR/supp.txt
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
tail -c +27800 $TMPDIR/supp.txt; tail -4 paper/*.txt | cut -c1-600; grep -n -i 'dryad\|availab' paper/*.txt | cut -c1-200; sed -n 60,200p tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls WebFetch**

```json
{
 "url": "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005148",
 "prompt": "Quote verbatim the Data Availability statement, and every link to code or data repositories (GitHub, Dryad etc)."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://datadryad.org/dataset/doi:10.5061/dryad.1f1rc",
 "prompt": "Quote the dataset title, abstract/description, and any related works or code links. Do not list data contents."
}
```

**Agent calls WebSearch**

```json
{
 "query": "github Prentice Marre Ioffe Loback Tkačik Berry \"Error-Robust Modes of the Retinal Population Code\" code HMM tree TreeHMM"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -ln 'inferred' claims/*.yaml | wc -l; grep -l 'dryad' claims/*.yaml | head -3; head -30 $(grep -l 'archive: dryad' claims/*.yaml | head -1)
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
[... 367 more lines not kept]
```

**Agent calls WebFetch**

```json
{
 "url": "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005148",
 "prompt": "List verbatim any link to or mention of source code, software repositories, GitHub, or code availability. Also quote the supporting information entries.",
 "offset": 100000
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5695272/",
 "prompt": "Quote the correction text verbatim: what is corrected, which figures."
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p18.png"
}
```

Result: no output.

Result: no output.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
HEAD='''# Claims for Prentice, Marre, Ioffe, Loback, Tkacik & Berry (2016), PLoS Comput Biol 12(11)
# e1005148, on Dryad dataset doi:10.5061/dryad.1f1rc.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, from PubMed Central (PMC5113862, JATS XML flattened), main text
# and Methods, and the supplement (S1 Text, pcbi.1005148.s001.pdf, 18 pages, with Figures S1 to S4
# and Table 1), read from text extracted from its PDF and, for Figures S2 and S4, the page images.
# The main figures themselves were not available, only their legends, so nothing here is read off a
# main figure. A publisher correction exists (10.1371/journal.pcbi.1005855); a search summary says it
# concerns the size of four figures, and its text was not read.
#
# Code: the paper links none (Data Availability names only the Dryad deposit), the Dryad page lists
# none, and a web search found none. Every method below is from the Methods, legends or supplement.
#
# Data the paper used. Spike trains of larval tiger salamander retinal ganglion cells on a
# 252-electrode array, spike-sorted. Four recordings are described:
#   (1) natural movie, non-repeated, 152 cells (Figures 1 to 8, S1; 70 modes);
#   (2) natural movie, 60 s of non-repeated movie alternating with an identical 60 s clip, 170
#       cells, 73 repeats (Figure 11; 100 modes);
#   (3) dark bar in a random walk with a restoring force, 140 cells, 108 repeats (Figure 11; 30
#       modes). Methods give the repeat as 60 s, the Figure 11A legend as 10 s;
#   (4) binary white noise checkerboard, 40 x 40 checks of 55 um, updated every frame at 60 Hz, 155
#       cells (122 OFF, 33 ON), 69 repeats of 30 s (Figures 9 to 11; 50 modes).
# In (3) and (4) the repeats come at randomly chosen intervals within long non-repeated stimulation.
# Recordings last about 1 hour (Discussion). Claims on receptive fields and on the LN model also
# need the checkerboard sequence and its alignment to the spikes. The Dryad description says the
# deposit holds spike times for these stimuli.
#
# COMMON MODEL FIT, used by every claim that says "the common fit":
#   - Spikes in 20 ms bins, 1 when a cell fires at least once (Methods, Model specification).
#   - Hidden Markov model with M modes, a stationary M x M transition matrix, and for each mode a
#     tree-structured emission distribution over cells (Methods, Model specification).
#   - Baum-Welch; tree edges by Kruskal's maximum spanning tree on the pairwise mutual information
#     in each mode; start from uniform transitions, uniform initial distribution, no edges, and
#     mode means drawn uniformly from [0.45, 0.55] (Supplement 2.b). Edge regularization eta = 0.002
#     by Supplement Eq. 27 (Methods, Model fitting).
#   - Stationary mode weights w solve w(a) = sum over b of P(a|b) w(b). The stationary mixture of the
#     emission distributions with these weights gives word probabilities (Methods).
#   - The mode in each bin is the Viterbi path (Methods; Supplement 2.f).
#   - M is fixed at the number the paper gives for the recording (70, 100, 30 or 50), so that a claim
#     on the model's structure does not hang on the cross-validation.
# Details of the common fit that the paper leaves open, with the readings to run:
#   - Iterations. The supplement says "a fixed total number" and never gives it. Use a number at
#     which the training log-likelihood has levelled off, say which, and show the result at half
#     that number as well.
#   - Data fitted for the structural claims (Figures 1, 3, 4, 5 and 8). Either (A) the whole
#     non-repeated recording or (B) one 50% training half, as for Figures 6 and 7. A is listed first.
#   - Forming halves and folds. Methods say "non-overlapping splits", the Figure 6 legend "random
#     50% train-test splits". Either (A) contiguous blocks of time assigned at random, which keep the
#     order the HMM needs, or (B) single time bins assigned at random. Block length is not given.
#   - The random start. Not fixed by the paper; it takes the claim's seed.
'''
C=[]
def c(id,statement,source,quote=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    order=['inferred','statistics','data','depends_on','expected','criterion']
    for o in order:
        if o in k: d[o]=k.pop(o)
    assert not k,k
    C.append(d)
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
NM='recording (1), the 152-cell non-repeated natural movie'

c('fig1-synchronous-bouts','The population response to the non-repeated natural movie (152 cells) consists of rapidly fluctuating groups of about 10 neurons spiking together, interspersed with periods of relative quiescence.',
'Results, Decomposing the activity states, paragraph 1; Figure 1A and 1B',
'the retinal population response was characterized by rapidly fluctuating groups of ∼10 neurons spiking simultaneously, interspersed with periods of relative quiescence',
expected=[e('cells in the recording',152,0),e('neurons spiking together in a bout',10,5)],
criterion=f'In {NM}, the population spike count k per 20 ms bin (Figure 1 legend). The paper shows this on a 5 s example and gives no measure of a group, so this is open. Quiescence is taken as bins with no more than two cells spiking (the definition in Results, Collective modes are robust to noise, paragraph 3). The readings are (a) the median k over bins with k above 2; (b) the median over bouts (runs of bins with k above 2) of the peak k. Reproduced when one reading gives 5 to 15 and both quiescent bins and bouts occur throughout the recording. The tolerance is wide because the paper prints the number only as approximate. The fraction of quiescent bins is reported.')
c('fig1c-sharp-modes-at-high-count','Periods of high population spike count generally correspond to well-defined modes (posterior probability of one mode near 1), while the posterior is smeared across several modes when the population is more quiescent.',
'Figure 1C legend',
'periods of high population spike count ( k = ∑ i σ i ) generally corresponded to well-defined modes ( P of one mode near 1, with sharp temporal transitions between modes), while periods when P was smeared across several modes coincided with the population being more quiescent',
criterion=f'Common fit to {NM}, M = 70. The posterior of each mode in each bin given all the data (Figure 1 legend; Supplement Eq. 6); its maximum over modes is compared with k. The paper gives no test or cutoff for "high" or "near 1", so this is open. The readings are (a) the median maximum posterior in bins with k of 10 or more (the size of the groups in Results paragraph 1) against bins with k of 2 or less (the paper\'s definition of quiescence); (b) the same with bins of k above 2 against 2 or less. Reproduced when under both the high-count median is above 0.9 and the maximum posterior is lower in the quiescent bins. The silent bins are also shown apart, as the silent mode may be well defined.')
c('fig2d-number-of-modes','For the non-repeated natural movie, 70 modes maximize the 2-fold cross-validated likelihood, fewer than the 152 cells; the optimum is shallow, over roughly 30 to 100 modes.',
'Results, Decomposing the activity states, paragraph 6; Figure 2D and its legend',
'For the natural movie recording presented in Figs 1 – 8 , 70 modes optimized the cross-validated likelihood. We note that there were fewer modes than cells ( N = 152 cells in this data set)',
expected=[e('number of modes maximizing the cross-validated likelihood',70,40)],
criterion=f'In {NM}, the common fit for a range of M, with 2 folds and the test likelihood averaged over them (Methods, Model fitting). Reproduced when the maximum lies at an M from 30 to 100, the range the Figure 2 legend gives as equivalent, which is the reason for the tolerance, and below the number of cells. The grid of M is not given; it must reach well below 30 and above 152. The test likelihood is open between (a) the full HMM likelihood of the test sequence and (b) the likelihood under the stationary mixture, which the paper uses for Figure 6. Both are run, with both ways of forming the folds.')
c('fig3a-one-dominant-mode','One mode has a much higher probability than the others, the one with the highest emission probability for the all-silent state; the remaining modes have roughly similar probability.',
'Results, Qualitative structure of the model, paragraph 1; Figure 3A',
'There was one mode with significantly higher probability than the others; this corresponded to the mode with the highest emission probability for the all-silent state. The remaining modes had roughly similar probability to one another',
criterion=f'Common fit to {NM}, M = 70; mode weights w from the detailed balance equation (Methods). "Significantly" comes with no test and "roughly similar" with no measure, so both are open. Reproduced when the mode with the largest weight is the one with the highest emission probability for the all-silent word and its weight stands apart from the rest, read as (a) above the second-largest weight by a larger ratio than separates any other two modes adjacent in rank, or (b) at least twice the second-largest weight. Partially reproduced when the largest mode is the silent one but does not stand apart under either. The ratios, and the spread of the other weights, are reported.')
c('fig3b-active-modes-less-dense','Modes with higher average spike count pack response space less densely than low-activity modes.',
'Results, Qualitative structure of the model, paragraph 2; Figure 3B',
'Notably, the high-activity modes appeared to pack less densely than the low-activity modes',
criterion=f'Common fit to {NM}, M = 70. The paper shows this by eye in a two-dimensional multidimensional scaling of the mode mean vectors that approximately preserves Euclidean distance (Results, same paragraph), and gives no density measure, so the measure is open. Density is read from the Euclidean distance of each mode to its nearest other mode (a) in the two-dimensional MDS plane and (b) in the full space of mean vectors. Reproduced when the distance rises with the mode\'s average spike count (Spearman correlation above 0 at p < 0.05, a standard choice that is not the paper\'s) under both.')
c('fig3c-entropy-increases-with-count','The entropy of a mode\'s emission distribution increases with the mode\'s average population spike count.',
'Results, Qualitative structure of the model, paragraph 3; Figure 3C',
'This measure increased with the modes’ average population spike count ⟨ k ⟩, suggesting that the modes occupied an expanding region of response space at higher activity levels',
criterion=f'Common fit to {NM}, M = 70. Entropy of each mode from the formula in Methods, Entropy of emission distributions, in bits; average spike count is the sum of the mode\'s firing probabilities. The paper gives no test. Reproduced when the Spearman correlation over modes is positive at p < 0.05 (a standard choice, not the paper\'s).')
c('fig3c-capacity-grows-faster','The maximum possible entropy at a given spike count increases faster with spike count than the entropy per mode.',
'Results, Qualitative structure of the model, paragraph 3; Figure 3C and inset',
'Indeed, the total amount of response capacity increased faster than the entropy per mode ( Fig 3C , inset )',
criterion=f'Common fit to {NM}, M = 70. For each mode, the maximum entropy log2 of Gamma(N+1) / (Gamma(N-k+1) Gamma(k+1)) at its average spike count k (Methods, Entropy of emission distributions), divided by its emission entropy (Figure 3C inset). "Faster" has no test and can be read as (a) the ratio rising with k (Spearman correlation above 0 at p < 0.05, a standard choice) or (b) the difference, maximum minus mode entropy, rising with k. The inset supports (a), which decides if they differ; both are shown.')
c('fig4a-self-transition','The transition matrix is dominated by its diagonal; the median probability of staying in the same mode on the next 20 ms step is 0.70.',
'Results, Qualitative structure of the model, paragraph 5; Figure 4A',
'This matrix was dominated by the diagonal elements ... The median probability of remaining in the same mode on a subsequent time step was 0.70.',
expected=[e('median self-transition probability',0.70,0.07)],
criterion=f'Common fit to {NM}, M = 70; the median over modes of the diagonal of the fitted transition matrix. Reproduced when it is within tolerance. The number of modes whose diagonal element is the largest of their outgoing transitions is reported.')
c('fig4a-dwell-times','The average dwell time in a mode ranges from 20 ms to 77 ms across modes.',
'Results, Qualitative structure of the model, paragraph 5',
'The average dwell time spent in the same mode ranged from 20 ms to 77 ms.',
expected=[e('shortest average dwell time',20,2,'ms'),e('longest average dwell time',77,7.7,'ms')],
criterion=f'Common fit to {NM}, M = 70. The paper does not say how dwell time is computed. The readings are (a) 20 ms / (1 - p) with p the mode\'s fitted self-transition probability; (b) the mean length of the mode\'s runs in the Viterbi path. Reproduced when the smallest and largest over modes are both within tolerance under one reading, partially when one of the two is.')
c('fig4c-transition-entropy','The transition entropy is about 2 bits (about 4 accessible modes) for the full matrix and about 4 bits (about 16 modes) when the diagonal is removed and the rest renormalized.',
'Results, Qualitative structure of the model, paragraph 6; Figure 4C',
'This transition entropy had a value of ~2 bits, which implies that the number of accessible states was 2 H t r a n s ≈ 2 2 = 4 ( Fig 4C ). If we removed the diagonal transition element and renormalized the probabilities, we found a much higher number of accessible states, ~2 4 = 16',
expected=[e('transition entropy, full matrix',2,0.5,'bits'),e('transition entropy, off-diagonal elements renormalized',4,0.5,'bits')],
criterion=f'Common fit to {NM}, M = 70; entropy in bits of the outgoing transitions of each mode, with and without the diagonal (Methods, Transition entropy; the off-diagonal probabilities are divided so that each starting mode\'s sum to 1). The summary over modes is not named, so (a) the median and (b) the mean are read. Reproduced when both values are within tolerance under one reading. The tolerance is half a bit because the paper prints both values as approximate whole numbers.')
c('fig4c-no-strong-sequences','The transition entropy is roughly constant across modes, with no modes of exceptionally low value, so no strong sequences of modes are seen.',
'Results, Qualitative structure of the model, paragraph 6; Figure 4C',
'The transition entropy was roughly constant across different modes, and there were no modes with exceptionally low values.',
depends_on=['fig4c-transition-entropy'],
criterion=f'Common fit to {NM}, M = 70. A claim of absence for which the paper names no test or threshold, so "exceptionally low" is open. The readings, on the renormalized off-diagonal entropy that bears on sequences and on the full entropy as well, are (a) no mode below the lower box-plot outlier bound (first quartile minus 1.5 interquartile ranges, a standard choice); (b) no mode below 1 bit, that is with fewer than two accessible modes by the paper\'s own 2 to the power H. The range and the correlation with average spike count are reported.')
TH='A cell takes part in a mode when its firing probability in the mode divided by its average firing probability across all the modes is at least 3 (Results, same paragraph). The average across modes can be read as (a) the plain mean over the 70 modes or (b) the mean weighted by the mode weights; (a) is the literal reading and is listed first.'
c('fig5b-cells-per-mode','At a participation threshold of 3, the number of cells in a mode is highly skewed with an average of 13; the majority of modes have 10 or fewer cells and less than 30% have more than 20.',
'Results, Qualitative structure of the model, paragraph 7; Figure 5B',
'At a threshold of θ = 3, the number of cells participating in a given mode showed a highly skewed distribution with an average of 13. ... the majority of the modes had 10 or fewer cells participating, and less than 30% had more than 20 cells participating.',
expected=[e('average number of cells in a mode',13,1.3)],
criterion=f'Common fit to {NM}, M = 70. {TH} Reproduced when, under one reading, the average is within tolerance, more than half the modes have 10 or fewer cells, fewer than 30% have more than 20, and the skewness is positive. Partially reproduced when the shares and the skew hold but the average does not.')
c('fig5c-modes-per-cell','At a participation threshold of 3, the number of modes containing a given cell is roughly normally distributed around an average of 6.',
'Results, Qualitative structure of the model, paragraph 7; Figure 5C',
'the average number of modes containing a given cell had a roughly normal distribution around an average of 6',
expected=[e('average number of modes containing a cell',6,0.6)],
criterion=f'Common fit to {NM}, M = 70. {TH} Reproduced when the average is within tolerance under one reading. "Roughly normal" has no test in the paper; it is judged against the skewed distribution of cells per mode that the paper contrasts it with, so the skewness must be smaller in size than that of the cells per mode. The histogram is shown.')
SP='10 random 50% train-test splits, M = 70, log-likelihood on the test half as the sum over unique words of the empirical frequency times the natural log of the model probability, with the stationary distribution of the HMM (Results, The model accurately captures, paragraph 1; Figure 6 legend)'
c('fig6a-hmm-beats-k-pairwise','The HMM has a higher held-out log-likelihood than the K-pairwise maximum entropy model.',
'Figure 6A and its legend; Results, The model accurately captures the statistics, paragraph 1',
'The HMM outperformed the K-pairwise maximum entropy model.',
criterion=f'In {NM}, {SP}. The K-pairwise model constrains mean spike rates, pairwise correlations and the spike-count distribution, following the paper\'s reference 25; its fitting algorithm, stopping rule and normalization are not described in this paper, which leaves them open. Reproduced when the median over splits is higher for the HMM and the HMM is higher in every split; partially when only the medians differ so. The maximum entropy fit must be shown to match its constraints on the training half before it is compared.')
c('fig6b-hmm-matches-reliable-interactions','The HMM is as good as the reliable interactions model (count threshold 2) in reproducing the probabilities of words that occur at least twice.',
'Results, The model accurately captures the statistics, paragraph 2; Figure 6B',
'Our model was as good as the RI model (with a word-count threshold parameter n RI = 2 counts) in reproducing the probabilities of words appearing at least two times in the data',
criterion=f'In {NM}, {SP}, with the sum taken only over words occurring at least twice (Figure 6 legend). The legend has the RI model constrained on words occurring at least twice in the training set and the sum over words occurring at least twice "in the data"; the latter can be read as (a) the test half, (b) the training half, (c) the whole recording. The RI model follows the paper\'s reference 51 and is not described here. The paper gives no test of "as good as". Reproduced when, under one reading, the HMM\'s median over the 10 splits is not below the lowest value of the RI model over the same splits, or is above its median. The K-pairwise model on the same words is shown when it was fitted.')
R2='The coefficient of determination can be taken over (a) all pairs or triplets one by one or (b) the averages in adaptive bins of at least 100 pairs or triplets that Figure 7 plots, and as (i) the squared Pearson correlation or (ii) one minus residual over total variance about the line of equality; the text names the pairs themselves, so (a) is listed first. The triplet correlation is not defined; the readings are the third central moment divided by the three standard deviations, and the third central moment itself.'
c('fig7bc-moments-reproduced','The model reproduces held-out low-order statistics; the coefficient of determination between predicted and measured values is 0.95 for pairwise correlations and 0.80 for triplet correlations.',
'Results, The model accurately captures the statistics, paragraph 3; Figure 7A to 7C',
'the coefficient of determination between model-predicted and true pairwise correlation coefficients was r 2 = 0.95 for pairwise correlations and 0.80 for triplet correlations',
expected=[e('r2, pairwise correlations',0.95,0.095),e('r2, triplet correlations',0.80,0.08)],
criterion=f'In {NM}, common fit with M = 70 on half the data, predictions from the stationary distribution, measured values from the held-out half (Results, same paragraph; Figure 7 legend). {R2} Reproduced when both are within tolerance under one combination, partially when one is. Predicted against measured mean firing (Figure 7A) is shown.')
c('fig7-tree-improves-moments','The tree correlations in the emission distributions improve the predicted correlations over a model with independent emissions, which gives r2 of 0.92 for pairs and 0.74 for triplets.',
'Results, The model accurately captures the statistics, paragraph 3',
'The incorporation of tree-structured correlations into the emission distributions improved these values relative to a model with only independent emission probabilities; in the latter case the pairwise correlations had r 2 = 0.92, and the triplet correlations had r 2 = 0.74.',
depends_on=['fig7bc-moments-reproduced'],
expected=[e('r2, pairwise correlations, independent emissions',0.92,0.092),e('r2, triplet correlations, independent emissions',0.74,0.074)],
criterion='The same HMM without tree edges, fitted and tested on the same halves as fig7bc-moments-reproduced and measured in the same way. The number of modes of the independent model is not given; it is read as (a) 70, as in the full model, or (b) its own cross-validated optimum. Reproduced when both values are within tolerance and below those of the tree model on the same split; partially when both are below but one is out of tolerance. As the differences are small against the tolerance, the direction is needed for either outcome and is shown over several splits.')
c('fig7d-word-probabilities','The model accurately predicts the held-out probabilities of individual population words.',
'Results, The model accurately captures the statistics, paragraph 3; Figure 7D',
'the model accurately predicted probabilities of individual population words ( Fig 7D and 7E ) and the probability distribution of population spike count',
criterion=f'In {NM}, common fit with M = 70 on half the data. For words occurring at least 4 times in the held-out half, without the all-silent word (Figure 7D legend), the model\'s stationary probability is compared with the empirical frequency. "Accurately" has no number in the paper; the legend\'s references are equality and a 95% confidence interval whose construction is not given. It is read as (a) the binomial 95% interval of the test-half count, given the model probability, or (b) the 95% interval over synthetic data sampled from the model with the size of the test set (the parametric bootstrap of Figure 7E). Reproduced when, under one reading, most words (more than half) lie within the interval and log model probability and log frequency correlate positively with no systematic offset larger than a factor of 2. These cutoffs are not the paper\'s. The share inside the interval is reported.')
c('fig7f-spike-count-distribution','The model accurately predicts the held-out distribution of the population spike count, including its tail.',
'Figure 7F and its legend; Results, The model accurately captures the statistics, paragraph 3',
'Model prediction of population spike-count distribution P ( k ), where k = ∑ i σ i . Inset : same data as main panel, but with the y-axis log-scaled. Note the close match in the tail of the distribution',
criterion=f'In {NM}, common fit with M = 70 on half the data; P(k) from the stationary distribution, exactly or by sampling, against P(k) in the held-out half (Figure 7 legend). "Close match" has no measure in the paper. Reproduced when the predicted P(k) is within a factor of 2 of the measured one at every k seen at least 10 times in the test half (a cutoff that is not the paper\'s). The P(k) of cells shuffled independently is shown as a reference, as the paper calls P(k) a sensitive measure of high-order correlation.')
c('fig7e-low-count-words-underestimated','The model underestimates the probability of rare words and has a slight downward bias in second- and third-order moments, and the mismatch for low-count words is largely what sampling error gives.',
'Results, The model accurately captures the statistics, paragraph 4; Figure 7B, 7C and 7E',
'The consequent underestimation of such words’ probability ( Fig 7E ) translated into a slight downward bias in the predicted second- and third-order moments ( Fig 7B and 7C ). ... a parametric bootstrap analysis showed that the degree of mismatch between predicted probability and empirical frequency in the low-count words was largely consistent with sampling error',
depends_on=['fig7bc-moments-reproduced'],
criterion='With the fit of fig7bc-moments-reproduced. Three parts. (1) For words occurring once in the held-out half, the median model probability is below their empirical frequency. (2) The mean of predicted minus measured pairwise and triplet correlation is below 0. (3) Parametric bootstrap (Figure 7E legend), synthetic data sampled from the model, as many samples as the test set; the range of model probability at each word count in the synthetic data contains most (more than half) of the real words with fewer than 4 counts. The legend says "range of values" without a percentile, so the full range and the central 95% are both shown. Reproduced when all three hold, partially when two do.')
c('rare-words-share','Words occurring once make up 90% of the unique words observed and 38% of the probability mass.',
'Results, The model accurately captures the statistics, paragraph 4',
'words occurring once each accounted for 90% of the unique observed words, and 38% of the probability mass',
expected=[e('share of unique words that occur once',90,9,'%'),e('share of probability mass in words that occur once',38,3.8,'%')],
criterion=f'In {NM}, binary words in 20 ms bins. The data counted can be read as (a) the whole recording or (b) the 50% test half used for Figure 7. The mass is the share of time bins holding such words, over (i) all bins or (ii) all bins but the silent ones. Reproduced when both values are within tolerance under one combination.')
c('figs1-zipf','The frequency of unique words against their rank follows approximately a power law with exponent -0.99, close to Zipf\'s law.',
'Supplement 1.a, Figure S1 legend; Results, The model accurately captures the statistics, paragraph 4',
'The empirical frequency distribution of population words was highly skewed, and approximated a power law distribution (see Supporting Information File).',
statistics=[dict(about='power-law exponent',ci=dict(level=0.95,low=-1.0,high=-0.98))],
expected=[e('power-law exponent of frequency against rank',-0.99,0.099)],
criterion=f'In {NM}, words ranked by frequency, the silent state and words with fewer than 3 counts left out (Figure S1 legend). The fitting method is not given; the readings are (a) least squares on log frequency against log rank and (b) maximum likelihood for a discrete power law, converted to a rank exponent. Reproduced when the exponent is within tolerance under one reading. The tolerance is 10% and not the paper\'s interval of 0.01, which is the error of the fitted line on one set of points and not of the exponent; whether the value also falls in that interval is reported.')
LDA='Unique words assigned to each mode by the Viterbi path, without words within one bin of a transition; Fisher\'s linear discriminant for each pair of modes; d\' is the distance between the two means along it divided by the standard deviation (Results, Modes correspond to discriminable clusters, paragraph 2; Figure 8 legend). Open are the standard deviation, read as (a) the pooled within-mode one or (b) the root of the mean of the two variances, and what is done when the within-mode covariance is singular (cells silent in both modes, or fewer words than cells), read as (i) a pseudo-inverse or (ii) a small ridge, whose size is shown to matter or not. Modes with too few words for a discriminant are counted and named.'
c('fig8c-nearest-neighbour-dprime','Every mode is separated from its nearest neighbour by a d\' of at least 1.5, and many modes by more than 2.',
'Results, Modes correspond to discriminable clusters, paragraph 2; Figure 8C',
'the nearest-neighbor d ′ was at least 1.5 standard deviations for all modes, and above 2 standard deviations for many modes',
expected=[e('smallest nearest-neighbour d\' over modes',1.5,0.15)],
criterion=f'Common fit to {NM}, M = 70. {LDA} The value is a lower bound, so the tolerance applies on its lower side only. Reproduced when, under one combination, every mode\'s nearest-neighbour d\' is at least 1.35 and at least a quarter of the modes exceed 2 ("many" has no number in the paper, and this cutoff is not the paper\'s). Partially reproduced when at least 90% of modes reach 1.5.')
c('fig8c-dprime-increases-with-count','Nearest-neighbour discriminability increases slightly with the mode\'s average spike count.',
'Results, Modes correspond to discriminable clusters, paragraph 2; Figure 8C',
'The degree of discriminability also increased slightly with ⟨k⟩ .',
depends_on=['fig8c-nearest-neighbour-dprime'],
criterion='With the d\' of fig8c-nearest-neighbour-dprime, its correlation over modes with average population spike count. The paper gives no test. Reproduced when the Spearman correlation is positive at p < 0.05 (a standard choice, not the paper\'s); partially when positive but not significant.')
c('fig8d-all-pairs-dprime','The d\' between arbitrary pairs of modes is typically higher than to the nearest neighbour, 1.5 to 4.5.',
'Results, Modes correspond to discriminable clusters, paragraph 2; Figure 8D',
'd ′ between arbitrary mode pairs was typically higher: 1.5 − 4.5 standard deviations',
depends_on=['fig8c-nearest-neighbour-dprime'],
expected=[e('low end of d\' over mode pairs',1.5,0.15),e('high end of d\' over mode pairs',4.5,0.45)],
criterion='With the d\' of fig8c-nearest-neighbour-dprime, over all pairs of modes. "Typically" is read as (a) the central 95% of pairs, or (b) the central 90%, lying inside 1.35 to 4.95 (the range widened by 10% of each bound). Reproduced when that holds under one reading and the median over all pairs is above the median nearest-neighbour d\'.')
c('fig8-shuffled-modes-overlap','Modes made by randomly shuffling the assignment of time bins to modes have a clearly smaller d\' than the real modes.',
'Results, Modes correspond to discriminable clusters, paragraph 2; Figure 8C and 8D',
'We therefore repeated the same analysis after randomly shuffling the assignment of time bins to modes. These shuffled modes had robustly smaller d ′',
depends_on=['fig8c-nearest-neighbour-dprime'],
criterion='The analysis of fig8c-nearest-neighbour-dprime after shuffling. The text shuffles the assignment of time bins; the legend assigns words to modes at random, keeping the number of words in each mode. Both are run. "Robustly smaller" has no test in the paper; it is reproduced when, under both, the nearest-neighbour d\' and the all-pairs d\' of shuffled modes have medians below those of the real modes, and most (more than half) of the real modes\' nearest-neighbour values lie above the largest shuffled value. Partially reproduced when only the medians are lower. As d\' rises with few words per mode, the words per mode are reported for both.')
CV='10-fold cross-validation over a range of M; in each fold the log-likelihood less its maximum over M, averaged over folds; the best M is where this average is largest (Figure 9 legend). Whether the data are the non-repeated stimulation only or the whole recording is not said, and both are read where time allows, the whole recording first. The grid of M and the likelihood used (full HMM or stationary mixture) are open as in fig2d-number-of-modes.'
c('fig9-checkerboard-50-modes','The response to the white noise checkerboard (155 cells) is best described by 50 modes.',
'Results, Modes correspond to discriminable clusters, paragraph 3; Figure 9',
'with 50 modes being selected as optimally describing the real data ( Fig 9 , blue) but only 6 for the LN data',
expected=[e('best number of modes, real data',50,20)],
criterion=f'Recording (4), the common fit. {CV} Reproduced when the best M is 30 to 70. The tolerance is wider than 10% because the paper calls the optimum of this same procedure shallow, with a range of about 40% to either side of its best value or more (Figure 2 legend, 30 to 100 modes around 70). The width of the plateau within 1 standard deviation over folds is reported.')
c('fig9-ln-model-6-modes','Data simulated from linear-nonlinear models of the same cells, driven by the same checkerboard, are best described by only 6 modes, far fewer than the real data.',
'Results, Modes correspond to discriminable clusters, paragraph 3; Figure 9',
'There was a substantial difference between the two models, with 50 modes being selected as optimally describing the real data ( Fig 9 , blue) but only 6 for the LN data',
depends_on=['fig9-checkerboard-50-modes'],
expected=[e('best number of modes, LN data',6,3)],
criterion=f'Recording (4) with its stimulus. For each cell, an LN model with a logistic nonlinearity and Bernoulli spiking per bin; the filter is the spike-triggered average with all checks outside a 7 x 7 patch on the receptive field peak set to zero; gain and threshold by maximum likelihood (Methods, Linear-nonlinear modeling). Spikes are simulated independently across cells from the actual stimulus. {CV} The filter\'s length in time and how 60 Hz frames are matched to 20 ms bins are not given; use a length that covers the spike-triggered average (at least the 100 ms kernel width the Results cite) and say which. Reproduced when the best M is 3 to 9 and less than half that of the real data; partially when it is less than half but outside that range. The tolerance is wide because the optimum is shallow and small counts move by whole steps.')
c('fig9-shuffled-1-mode','When each cell\'s spike train is shuffled to remove all correlations, one mode fits best.',
'Results, Modes correspond to discriminable clusters, paragraph 4; Figure 9',
'The resulting shuffled data was best fit by just one mode',
expected=[e('best number of modes, shuffled data',1,0)],
criterion=f'Recording (4), each cell\'s binned spike train permuted in time independently of the others (Results, same paragraph). {CV} Whether single bins are permuted or trains are shifted is not said; "randomly shuffling each spike train" is read as a permutation of bins, which removes temporal correlation too. Reproduced when M = 1 has the highest average normalized test likelihood.')
RF='Recording (4) with its stimulus, common fit with M = 50. Mode receptive field as the average of the stimuli preceding bins in which the mode is active; spatial part by singular value decomposition over time; smoothing with a Gaussian of 1 check standard deviation, interpolation by 4, and restriction to the 29 x 29 interpolated region on the extremal point (Supplement 3). The number of stimulus frames averaged is not given (at least the 100 ms kernel width the Results cite), nor whether repeats are left out for this figure; the Figure 11 fit uses the non-repeated data only, which is listed first, then the whole recording.'
c('cell-types-off-on','The checkerboard recording has 122 OFF cells and 33 ON cells.',
'Results, Modes encode distinct stimulus features, paragraph 2',
'the high asymmetry of OFF- to ON-cells in our recording (122 OFF cells and 33 ON cells)',
expected=[e('OFF cells',122,12.2),e('ON cells',33,3.3)],
criterion='Recording (4) with its stimulus. The spike-triggered average of each cell (Results, same section, paragraph 1). The rule that sorts cells into ON and OFF is not given; it is read as the sign of (a) the extremal value of the spike-triggered average over space and time or (b) the temporal profile\'s largest peak at the receptive field centre, after the separable approximation. Reproduced when both counts are within tolerance under one reading.')
c('fig10-mode-types','Of the 50 checkerboard modes, 24 have intersection-type, 8 union-type, 3 oriented dipole and 14 independent receptive fields, and 1 is too noisy to classify.',
'Results, Modes encode distinct stimulus features, paragraphs 2, 4, 6 and 7; Figure 10; Supplement 3.a to 3.c and Table 1',
'Half the modes resembled the intersection of many individual ganglion cells’ receptive fields (24 modes; Fig 10A ). ... (8 modes, 6-OFF type, 2 ON-type; Fig 10B ) ... several modes had oriented dipole -type receptive fields (3 modes; Fig 10C ) ... (14 modes, not shown in Fig 10 ; see Supporting Information File for more details). In addition, 1 of our 50 modes had a spatial profile that was too noisy to analyze further.',
expected=[e('intersection modes',24,2.4),e('union modes',8,1),e('dipole modes',3,1),e('independent modes',14,1.4),e('noise modes',1,1)],
criterion=f'{RF} Noise modes have an extremum below 4.5 times the root mean squared error of the best of 100 unconstrained difference-of-Gaussians fits (Supplement 3.a.1). Dipoles have a ratio of second to first extremum of that fit below -0.4 (3.a.2). For the others, the radius is the semi-major axis of the 95% ellipse of the best of 100 single Gaussian fits, and it is compared with the average cell radius weighted by firing probability in the mode (Eqs. 37 and 38). Intersection modes are smaller, and union modes larger, by more than twice the radius\'s standard deviation from error propagation (Eqs. 39 to 43; the main text\'s counts are those of this threshold in Table 1). Reproduced when all five counts are within tolerance; partially when all three of intersection, union and dipole occur and intersection is the most common. Counts below 10 have a tolerance of 1, the smallest step. The supplement\'s text gives 7 union modes where its Table 1 and the main text give 8; 8 makes the total 50. The threshold of one standard deviation (33 intersection, 11 union, 2 independent) is shown as a variant.')
c('fig10-union-intersection-size','Union modes have receptive fields 16% larger, and intersection modes 19% smaller, than the average of their contributing cells (medians), both significant.',
'Results, Modes encode distinct stimulus features, paragraph 5; Figure S4C',
'For the union-type modes, the mode receptive field was 16% larger than the average cell receptive field, as a median value, and intersection-type modes were 19% smaller than cells. Both of these differences were statistically significant (p < 0.01, Wilcoxon signed-rank test).',
statistics=[dict(about='intersection modes, mode radius below weighted cell radius',test='left-tailed Wilcoxon signed-rank test',p=5.96e-8,n='24 modes'),
 dict(about='union modes, mode radius above weighted cell radius',test='right-tailed Wilcoxon signed-rank test',p=0.0039,n='8 modes (Table 1; the supplement text says 7)')],
depends_on=['fig10-mode-types'],
expected=[e('median excess of union mode radius over cell radius',16,1.6,'%'),e('median shortfall of intersection mode radius below cell radius',19,1.9,'%')],
criterion='With the radii and classes of fig10-mode-types at the threshold of two standard deviations. The median over modes of the mode radius over its weighted average cell radius, less 1, and one-sided Wilcoxon signed-rank tests of the pairs (Supplement 3.c). Reproduced when both medians are within tolerance and both tests give p < 0.01; partially when both tests do but a median is out. The classes are defined by the sign of this difference, so the tests alone say little; the notes should say so, and give the median ratio over all monopole modes.')
c('fig10-radii','The median receptive field radius is 165 um for union modes, 121 um for intersection modes, 138 um for independent modes and 143 um for cells.',
'Results, Modes encode distinct stimulus features, paragraph 5',
'The median radius of the union modes’ spatial receptive fields was 165 μm, whereas it was 121 μm for intersection modes, and 138 μm for independent modes (see below). For cells, the median radius was 143 μm.',
depends_on=['fig10-mode-types'],
expected=[e('median radius, union modes',165,16.5,'um'),e('median radius, intersection modes',121,12.1,'um'),e('median radius, independent modes',138,13.8,'um'),e('median radius, cells',143,14.3,'um')],
criterion='With the radii of fig10-mode-types, in checks times 55 um (Methods, Visual stimulation). Cells are smoothed, interpolated and fitted in the same way as modes (Supplement 3.b). Reproduced when all four medians are within tolerance; partially when the order union, cells, independent, intersection holds but a value is out.')
c('figs4-independent-modes-match-cells','Independent modes have receptive field sizes that do not differ from those expected from their constituent cells.',
'Results, Modes encode distinct stimulus features, paragraph 7; Supplement 3.c, Table 1 and Figure S4C',
'several of the modes had receptive fields that were not statistically different than expected from their constituent ganglion cells (14 modes',
statistics=[dict(test='two-sided Wilcoxon signed-rank test',p=0.14,n='14 modes')],
depends_on=['fig10-mode-types'],
criterion='A claim of absence, judged on the paper\'s test, a two-sided Wilcoxon signed-rank test of mode radius against weighted average cell radius over the modes classed as independent at two standard deviations (Supplement 3.c). Reproduced when p > 0.05, not reproduced otherwise. The median difference is given either way.')
c('fig10-mode-polarity','Intersection modes are predominantly OFF; union modes occur with both polarities, 6 OFF and 2 ON.',
'Results, Modes encode distinct stimulus features, paragraphs 2 and 4; Figure 10A and 10B',
'The intersection-type modes predominantly had an OFF response ... they occurred with both OFF- and ON-polarity (8 modes, 6-OFF type, 2 ON-type; Fig 10B )',
depends_on=['fig10-mode-types','cell-types-off-on'],
expected=[e('OFF union modes',6,1),e('ON union modes',2,1)],
criterion='The polarity of each mode of fig10-mode-types by the rule used for cells in cell-types-off-on. Reproduced when more than half the intersection modes are OFF and both union counts are within 1, the smallest step; partially when intersection modes are mostly OFF and union modes occur with both polarities but the counts differ.')
c('fig10c-dipole-modes','In the dipole modes, ON and OFF cells both have a high firing probability, and the two groups\' receptive fields form separate spatial regions with little overlap.',
'Results, Modes encode distinct stimulus features, paragraph 6; Figure 10C',
'In these modes, OFF-cells and ON-cells both had high mode-dependent spiking probability. The receptive fields of these OFF and ON subpopulations, however, formed distinct spatial regions with minimal overlap.',
depends_on=['fig10-mode-types','cell-types-off-on'],
criterion='For each dipole mode of fig10-mode-types. "High" firing probability and "minimal overlap" have no measure in the paper. A cell is active in the mode by the paper\'s participation threshold of 3 times its average over modes (Figure 5). Overlap is read as (a) the share of area common to the union of the active ON cells\' 1-standard-deviation ellipses and that of the active OFF cells (the contours Figure 10 draws) or (b) whether the distance between the mean centres of the two groups exceeds the mean distance of cells to their own group\'s centre. Reproduced when every dipole mode has active cells of both types and, under one reading, separated groups (a shared area below half the smaller region for (a)); partially when most do. These cutoffs are not the paper\'s.')
c('mode-temporal-profiles-slower','The temporal profiles of the mode-triggered averages resemble those of cells, mostly monophasic with some biphasic, but are slower.',
'Results, Modes encode distinct stimulus features, paragraph 8',
'The temporal profiles of the mode-triggered averages qualitatively resembled those of individual cells, with most having a monophasic and some a biphasic time course. Mode temporal profiles were slower than those of individual cells',
criterion=f'{RF} The temporal part of the same decomposition is compared with that of the cells. The paper gives no measure of "slower"; the readings are (a) time from the bin to the largest peak and (b) the full width at half maximum of that peak. Reproduced when under one reading the median over modes exceeds the median over cells (two-sided Mann-Whitney U test, p < 0.05, a standard choice) and it is not lower under the other. Monophasic and biphasic have no definition in the paper; the share of profiles whose second extremum, of opposite sign, exceeds 0.4 of the first (the ratio the supplement uses for space) is reported without deciding the outcome.')
IE='Model fitted to the non-repeated part and applied to the repeated part by the Viterbi path (Results, Collective modes are robust to noise, paragraph 2). For each mode, r(t) is the fraction of repeats on which it is active in bin t, and its efficiency is (output entropy minus noise entropy) / output entropy (Methods, Information efficiency). Modes never active in the repeats have no efficiency and are counted. Open is whether the path is found for each repeat alone or through the whole recording in order; the second is listed first, as each repeat follows other stimulation.'
c('fig11b-information-efficiency','The median information efficiency of modes over repeats is 0.57 for the natural movie, 0.60 for the moving bar and 0.44 for white noise, and is above 0.80 for some modes.',
'Results, Collective modes are robust to noise, paragraph 4; Figure 11B',
'This “information efficiency” measure had a median of 0.57 for the natural movie and 0.60 for the bar stimulus; moreover, it was above 0.80 for some modes. Information efficiency was lower for the less-structured white noise, with a median of 0.44',
expected=[e('median efficiency, natural movie',0.57,0.057),e('median efficiency, moving bar',0.60,0.06),e('median efficiency, white noise',0.44,0.044)],
criterion=f'Recordings (2), (3) and (4), common fit with M = 100, 30 and 50. {IE} Reproduced when all three medians are within tolerance and at least one mode, in the movie or the bar, exceeds 0.80; partially when white noise is lowest but a median is out of tolerance, or when one recording is missing and the others match.')
c('fig11-modes-exceed-cells','For the natural movie, modes are more informative than single cells, with a median efficiency of 0.57 against 0.41 and a best value of 0.81 against 0.68.',
'Results, Collective modes are robust to noise, paragraph 4',
'the information efficiency of modes exceeded that of individual cells. For the natural movie, the median efficiency of single cells was 0.41 (c.f. 0.57 for modes). The most efficient single cell reached 0.68, while the best mode had an efficiency of 0.81.',
depends_on=['fig11b-information-efficiency'],
expected=[e('median efficiency, single cells',0.41,0.041),e('best single cell',0.68,0.068),e('best mode',0.81,0.081),e('median efficiency, modes',0.57,0.057)],
criterion=f'Recording (2), 170 cells. {IE} For a cell, r(t) is the fraction of repeats on which it spikes in bin t. The paper reports no test. Reproduced when all four values are within tolerance; partially when the median and the best value are both higher for modes but a value is out.')
REP='The Figure 11 legend defines reproducibility as the fraction of the 73 repeats on which the word or mode occurs within 80 ms of an occurrence on a different repeat, averaged over all times at which it occurs at least once; the text as the fraction of repeats on which it is active at a time bin, given that it occurred within 80 ms on a different repeat. The readings are (a) for each occurrence, the fraction of the 73 repeats with the same word or mode within 80 ms, itself included; (b) the same over the other 72 repeats.'
c('fig11c-words-unreliable','The reproducibility of individual words falls with spike count and is at its minimum possible level by a count of 5.',
'Results, Collective modes are robust to noise, paragraph 5; Figure 11C',
'Individual words were highly variable, with reproducibility decreasing with k and dropping to its minimal possible level by k = 5',
criterion=f'Recording (2), 73 repeats, 20 ms words. {REP} All words with the same count k are averaged (legend). The minimum possible level is one occurrence, 1/73 under (a) and 0 under (b). Reproduced when, under one reading, the average falls from k = 1 to 5 and at k = 5 and above lies within 0.01 of the minimum (less than one further repeat in 73, a cutoff that is not the paper\'s). Partially reproduced when it falls with k but reaches that level only at a higher count.')
c('fig11c-modes-reliable','Mode reproducibility is substantially higher than that of words and increases slightly with activity level.',
'Results, Collective modes are robust to noise, paragraph 5; Figure 11C',
'mode reproducibility was substantially higher and increased slightly with activity level',
depends_on=['fig11c-words-unreliable'],
criterion=f'Recording (2), common fit with M = 100 and Viterbi modes. {REP} The activity level given to a mode\'s value is open. It is read as (i) the mode\'s average spike count, one point per mode, or (ii) the spike count in the bin; values are averaged in bins of it (legend). The bins are a standard choice. Reproduced when, under one combination, the mode average exceeds the word average in every bin of count from 1 up and rises with count (Spearman correlation above 0; the paper gives no test); partially when it is higher but does not rise. The silent mode is shown apart.')
c('fig11d-hamming-distance','The average Hamming distance between words at the same time on different repeats exceeds the spike count and increases with activity.',
'Results, Collective modes are robust to noise, paragraph 6; Figure 11D',
'population responses were quite noisy, with Hamming distance exceeding spike count k and increasing with activity level',
criterion='Recording (2), 73 repeats, 20 ms words. The Hamming distance between the words of all pairs of repeats at each time bin of the clip, averaged over pairs (Figure 11D legend). The spike count a pair is filed under is not given; it is read as (a) the mean of the two words\' counts, (b) the count of one word of the pair, each taken in turn, or (c) the count averaged over repeats at that time. Reproduced when, under one reading, the average distance rises with count and exceeds it over most of the observed range (more than half of the count values); partially when it rises but does not exceed the count. The range over which it exceeds the count is reported. Under (a) the distance cannot exceed twice the count.')
c('fig11a-reproducibility-drops','Mode reproducibility over repeats is generally high but drops during quiescence (no more than two cells spiking) and during transitions between modes.',
'Results, Collective modes are robust to noise, paragraph 3; Figure 11A',
'mode reproducibility tended to degrade during (i) periods of quiescence (time bins with no more than two cells spiking), and (ii) transitions between modes',
criterion='Recording (3), the moving bar, 140 cells, common fit with M = 30, 108 repeats. The paper shows this as an example raster of 10 s and gives no measure, so it is open. Reproducibility at a time bin is read as (a) the fraction of repeats in the most common mode of that bin or (b) the chance that two different repeats share a mode. A quiescent bin has a spike count averaged over repeats of 2 or less; a transition bin is one where the most common mode differs from that of the bin before or after. Reproduced when, under both, the average is lower in quiescent than in other bins and lower in transition than in other non-quiescent bins; partially when one of the two holds. As the silent mode can be common in quiescence, the result without bins whose most common mode is the silent one is shown.')
c('fig11e-shuffled-means','Modes with shuffled means are significantly less informative than the true modes, with a median information efficiency of 0.37.',
'Results, Collective modes are robust to noise, paragraph 7; Figure 11E',
'This control produced modes that were significantly less informative than the true modes identified by our model ( Fig 11E ), with a median information efficiency of 0.37.',
statistics=[dict(about='true modes against shuffled means',test='Mann-Whitney U test',p=0.001,p_relation='<')],
depends_on=['fig11b-information-efficiency'],
expected=[e('median efficiency, shuffled means',0.37,0.037)],
criterion=f'Recording (2), M = 100. An HMM with independent emissions is fitted, the cell labels of each mode\'s mean vector are permuted independently for each mode, and the transition matrix alone is fitted again with the means fixed (Methods, Shuffled means). {IE} The true modes are those of the full tree model. Reproduced when the median is within tolerance and a two-sided Mann-Whitney U test against the true modes gives p < 0.001 with the true modes higher; partially when the test holds but the median is out.')
c('fig11e-random-partition','Modes defined by a random partition of the words have very poor information efficiency, a median of 0.17, near the chance value of 0.14, and significantly below the true modes.',
'Results, Collective modes are robust to noise, paragraph 8; Figure 11E',
'We found that modes defined by random partition had very poor information efficiency, with a median of 0.17 ( Fig 11E ). The random partition modes in fact had a reproducibility near chance ... This chance value had a median of 0.14.',
statistics=[dict(about='true modes against random partition',test='Mann-Whitney U test',p=0.001,p_relation='<')],
depends_on=['fig11b-information-efficiency'],
expected=[e('median efficiency, random partition',0.17,0.017),e('median efficiency, chance',0.14,0.014)],
criterion=f'Recording (2), M = 100. Each mode starts with a capacity equal to its probability; words, from the most probable down, go to a random mode whose remaining capacity exceeds the word\'s probability, which is then subtracted; words that fit nowhere go to a random mode (Methods, Random partition). {IE} Chance is the efficiency of the original modes after permuting the time bins within each repeat (Results, same paragraph). Word probabilities are read as (a) empirical frequencies or (b) the model\'s stationary probabilities, over the repeated part or the whole recording. Reproduced when both medians are within tolerance under one reading and a two-sided Mann-Whitney U test against the true modes gives p < 0.001 with the true modes higher; partially when the test holds but a median is out.')
c('mode-entropy-rate','For the non-repeated natural movie with 70 modes, the sequence of modes carries 2.0 bits/s per neuron of entropy.',
'Discussion, Properties of the collective modes, paragraph 1',
'For our non-repeated natural movie stimulus, with 70 modes, the modes carry 2.0 bits/s per neuron of entropy.',
expected=[e('mode entropy per neuron',2.0,0.2,'bits/s')],
criterion=f'Common fit to {NM}, M = 70. The paper does not say how this is computed. The readings, each divided by 20 ms and by 152 cells, are (a) the entropy of the stationary mode weights; (b) the entropy rate of the fitted Markov chain, the transition entropy averaged with the mode weights; (c) the entropy of the modes\' frequencies in the Viterbi path. Reproduced when one is within tolerance. The comparison that follows in the paper (about 25% of a maximum entropy bound) rests on another dataset, that of its reference 25, and is not tested.')
c('figs2-modes-against-cells','The optimal number of modes grows approximately linearly with the number of cells, with a slope below one (0.63 modes per cell).',
'Supplement 1.b, Figure S2 and its legend',
inferred='The slope is the line printed in Figure S2 (y = 0.63*x + 88) and the statement is the figure\'s legend in the supplement; the main text only says that the optimal number of modes was less than the number of neurons.',
expected=[e('slope of modes against cells',0.63,0.063)],
criterion='Nested random subsets of 30, 40 and so on to 150 cells, the optimal number of modes of each by 2-fold cross-validation as in fig2d-number-of-modes, 10 repetitions, a straight line through the averages (Figure S2 legend). The recording is not named; the 152-cell natural movie is the first reading, as the legend refers to the main text\'s 2-fold procedure and goes up to 150 cells, then the other recordings with at least 150 cells. Reproduced when the slope is within tolerance; partially when it is above 0 and below 1. The figure disagrees with the text. It shows about six sizes from 34 to 115 cells and not 30 to 150, and about 163 modes at 115 cells, where the main text has 70 modes for 152 cells. The intercept is therefore not an expected value, and is reported.')
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
y=yaml.dump(dict(schema_version=2,paper='doi:10.1371/journal.pcbi.1005148',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=96)
open('claims/prentice-2016.yaml','w').write(HEAD+y)
E
python $TMPDIR/gen.py && python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt; python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt $TMPDIR/supp.txt
grep -n -i 'rather\|—' claims/prentice-2016.yaml; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/prentice-2016.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
for x in c:
  for k,v in x.items():
    if isinstance(v,str) and ': ' in v: print(x['id'],k)
E
git status --short; sed -n 55,80p claims/prentice-2016.yaml
```

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5695272/",
 "prompt": "Quote the correction text verbatim: what is corrected, which figures."
}
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent**

My dumper's indent override was wrong, so I'm removing it.

**Agent calls Bash**

```bash
python - <<'E'
import os,re
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
s=re.sub(r"class D\(yaml.SafeDumper\):\n.*\n","",s).replace("Dumper=D","Dumper=yaml.SafeDumper"); open(p,'w').write(s)
E
python $TMPDIR/gen.py && python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt; python tools/claims_check.py claims/prentice-2016.yaml paper/*.txt $TMPDIR/supp.txt
grep -n -i 'rather\|—' claims/prentice-2016.yaml; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/prentice-2016.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*(sum(k in x for x in c) for k in ('quote','statistics','criterion','expected')),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
for x in c:
  for k,v in x.items():
    if isinstance(v,str) and ': ' in v: print(x['id'],k)
E
sed -n 55,100p claims/prentice-2016.yaml; grep -n 'e-0\|low:\|high:' claims/prentice-2016.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/prentice-2016.yaml`: 47 claims, each with a criterion. All 46 quotes pass the checker.

**Text read**
- **Main text:** the version of record (PMC5113862), including the Methods and figure legends. No PDF of the main paper was supplied, so nothing is read off the main figures.
- **Supplement:** S1 Text, 18 pages, supplied only as a PDF. I extracted its text with a library installed in a temporary directory.
- **Code:** none. The paper and its Dryad page link none, and a web search found none.

**Counts**
- 46 claims have a quote. The other, `figs2-modes-against-cells`, is marked `inferred` because its slope appears only in Figure S2.
- 5 claims carry statistics and 27 have expected values.
- Checked against the main text alone, the checker lists three "confirm by reading" values: -0.98, 5.96e-08 and 0.0039. They are printed only in the supplement; with the supplement text added there are 0 problems.

**Left open by the paper, with the readings named**

| Detail | Readings |
|---|---|
| Baum-Welch iterations | "a fixed total number", never given: run to a plateau, and at half that number |
| Data behind the structural claims | whole recording, or one training half |
| Folds and halves | contiguous blocks, or single time bins |
| Likelihood used to choose the number of modes | full HMM, or stationary mixture; the grid of mode numbers is not given |
| Dwell time | from the self-transition probability, or from Viterbi runs |
| Participation average | plain mean over modes, or weighted |
| r² for moments | single pairs or binned; squared correlation or about equality; two triplet definitions |
| d′ | two standard deviations; pseudo-inverse or ridge for singular covariance |
| Word and mode reproducibility | the occurrence itself counted, or only the other repeats |
| Viterbi path on repeats | through the whole recording, or each repeat alone |
| Mode entropy rate | weight entropy, Markov entropy rate, or Viterbi frequencies |
| ON/OFF rule | two sign rules |
| Receptive-field averaging window and LN filter length | not given: at least 100 ms, to be stated |

Qualitative words such as "many", "slightly" and "close match" have no measure in the paper. Where I set a cutoff, most criteria say it is not the paper's. Some tolerances are wider than 10%, mainly for mode numbers (the paper calls the optimum shallow) and approximate values.

**Missing or inconsistent in the paper**
- The K-pairwise and reliable interactions models are described only by citation (refs 25 and 51), so the Figure 6 claims rest on methods outside the paper.
- Figure S2 shows about 163 modes at 115 cells, while the main text gives 70 modes for 152 cells. Its cell counts also differ from its own legend.
- Union modes number 8 in the main text and Table 1, but 7 in the supplement's prose. I used 8, which makes the total 50.
- The bar repeat is 60 s in the Methods and 10 s in the Figure 11A legend.
- A publisher correction exists (pcbi.1005855). I could not open it; a search summary says it only concerns the size of four figures.

The receptive-field and LN claims also need the checkerboard stimulus and its alignment to the spikes. I did not open the dataset's files, so the author must check that they are there.

## End of run

24 turns, 5 minutes, $1.95 at API prices, result: success.
