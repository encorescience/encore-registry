# kepecs-2008 · claims · run 51038655068

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools docs | head -80; wc paper/*.txt; grep -n '^#' docs/protocol.md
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

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
sed -n 1,560p paper/10.1038-nature07200.txt; ls -la paper; cat papers/datasets/kepecs-2008.yaml; ls claims/kep*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 561,1130p paper/10.1038-nature07200.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1131,1700p paper/10.1038-nature07200.txt; cat paper/ofc-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^.\{0,7\}$' paper/10.1038-nature07200.txt | awk 'length>25' > $TMPDIR/p.txt; wc $TMPDIR/p.txt; sed -n 60,260p $TMPDIR/p.txt | head -c 28000
```

**Agent calls Bash**

```bash
sed -n 260,480p $TMPDIR/p.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

```
results: first, we defined a mechanism for computing confidence in
simple decision models and showed that this produced a close fit to a
non-trivial pattern of neural and behavioural data; second, we ruled
out alternative models for the data, principally ones based on learning. Confidence estimates based on internal decision variables provide useful information that is not readily gained by observing the
past relationships between externally observable stimulus, response
and outcome variables. Intuitively, this is possible because the
observable result of a decision, the choice, is only a partial distillation
of the information entering the internal decision process. Computing
decision confidence essentially requires calculating how ‘close a call’
was the choice or how well the evidence was in agreement. When
decision ‘noise’ arises from sources internal to the brain, this process
is inherently subjective (accessible only to the subject). More formally, decision confidence can be expressed as the variance measured
across the set of decision variables contributing to a single trial (see
Supplementary Information). Two different classes of decision
model yielded very similar results, suggesting a degree of generality
to our description. Nevertheless, it will be important to examine the
properties of other methods for estimating confidence.
A variety of results suggests that a keyfunction of OFCis to generate
reward predictions based on stimulus–reward associations7–10. Our
data support and extend this idea by showing that OFC neurons signal
[... 201 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature07200.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature07200.supp.pdf",
 "pages": "5-8,11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n -i "github\|http\|code avail\|software" paper/10.1038-nature07200.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text, Methods and supplement are all here, and the paper links no code. I'll check the supplement figures and the schema before writing.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 80,200p tools/claims_check.py; python -c "
import fitz,os
d=fitz.open('paper/10.1038-nature07200.supp.pdf')
for i in (4,5,6,7,10): d[i].get_pixmap(dpi=90).save(os.environ['TMPDIR']+f'/s{i+1}.png')
"; echo $TMPDIR; ls $TMPDIR; which mutool gs convert
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/=== page 6/,/=== page 1 ===/p' paper/10.1038-nature07200.txt | sed -n 95,420p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Supplementary\|SUPPLEMENTARY" paper/10.1038-nature07200.txt | tail -25; grep -n "^=== " paper/10.1038-nature07200.txt; sed -n 1085,1135p paper/10.1038-nature07200.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I'll try to render the supplement's figure pages, since a few claims rest on figures alone.

**Agent calls Bash**

```bash
python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pymupdf 2>&1 | tail -3; $TMPDIR/v/bin/python -I -c "
import fitz,os
d=fitz.open('paper/10.1038-nature07200.supp.pdf')
for i in (4,6,7): d[i].get_pixmap(dpi=100).save(os.environ['TMPDIR']+f'/s{i+1}.png')
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('schemas/claims.schema.json'))
p=d['properties']['claims']['items']['properties']
for k in ('data','where','datasets'): print(k,p.get(k))
print(d['properties']['claims']['items'].get('allOf'),d['properties'].get('checks'))
E
grep -l "^dataset:" claims/*.yaml | wc -l; ls claims/*.yaml | wc -l
grep -il "simulat" claims/*.yaml | head -20
grep -h -i -B12 "no data\b\|uses no recorded\|simulation alone\|from simulation" claims/*.yaml | grep -i "data:\|simulat\|no data" | head -20
grep -n "crcns" claims/asari-2009.yaml | head; sed -n 1,30p claims/asari-2009.yaml
```

```
data {'description': "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.", 'enum': ['dataset', 'with_labels', 'with_inputs', 'elsewhere']}
where {'description': "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.", 'type': 'string', 'minLength': 1}
datasets {'description': 'Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.', 'type': 'array', 'items': {'type': 'string'}, 'minItems': 1}
[{'not': {'required': ['quote', 'inferred']}}, {'if': {'properties': {'kind': {'const': 'link'}}, 'required': ['kind']}, 'then': {'not': {'required': ['inferred']}}}, {'if': {'properties': {'data': {'const': 'elsewhere'}}, 'required': ['data']}, 'then': {'required': ['where']}}] {'description': 'Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.', 'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['date', 'kind', 'ready'], 'properties': {'date': {'type': 'string', 'format': 'date'}, 'kind': {'enum': ['agent', 'person']}, 'model': {'type': 'string'}, 'by': {'type': 'string'}, 'ready': {'type': 'boolean'}, 'changes': {'type': 'array', 'items': {'type': 'string', 'minLength': 1}}}}}
228
500
claims/aksenov-2026.yaml
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/athalye-2023.yaml
claims/belal-2026.yaml
claims/bezaire-2016.yaml
claims/bianchi-2022.yaml
claims/bierlich-2024.yaml
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1065,1088p paper/10.1038-nature07200.txt; grep -h "where:.*no data" -A2 claims/*.yaml | head; cat >claims/kepecs-2008.yaml <<'EOF'
# Claims for Kepecs, Uchida, Zariwala & Mainen (2008), "Neural correlates, computation and
# behavioural impact of decision confidence", Nature 455:227-231, on CRCNS ofc-2.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on CRCNS (paper/ofc-2.data-description.txt) was read.
#
# Text read: the version of record (main text, Methods Summary, full online Methods) and its
# Supplementary Information (text and Supplementary Figures 1 to 8), as a PyMuPDF extraction, with
# both PDFs. The extraction prints "<" as "," and "=" as "5" and garbles Greek letters; these were
# read from the PDF pages, and quotes are cut around them. Figures 1 to 5 and Supplementary Figures
# 2, 4 and 5 were seen as images; the other supplementary figures were read from their legends.
#
# Code read: none. The paper links no analysis code; it says the analysis was done in Matlab.
#
# Data the paper used.
# - Recording task. Male Long-Evans rats; behaviour across three rats (Figure 1d). Six tetrodes in
#   the left orbitofrontal cortex, single units cut by hand in MClust, 563 neurons. Mixtures of
#   caproic acid (A) and 1-hexanol (B) at 4 to 6 ratios per session (100/0, 68/32, 56/44, 44/56,
#   32/68, 0/100, as % A / % B), interleaved. 317 of the 563 neurons have 56/44 and 44/56 trials.
#   Odour starts 0.2 to 0.5 s after entry to the central port; the rat then enters a left or right
#   choice port; water on correct trials after a random delay, uniform in each session, with its
#   earliest time 0.3 to 1 s (Figure 2a legend; the Methods say 0.3 to 0.8 s) and its latest 0.8 to
#   2 s (Methods, 1 to 2 s); no feedback on errors. Variables needed: spike times, times of entry to
#   and exit from the ports, time of the water valve, mixture ratio, choice side, outcome.
# - Named example units: N1-040709-6.2 (Figures 3a,b and 4e,f; Supplementary Figures 2a and 5a) and
#   N49-050719-2.3 (Supplementary Figure 4a). The name has the form rat, date, tetrode and cluster.
# - Reinitiation task. Four rats, behaviour only (Figure 5): reward delay 2 to 8 s, error tone at
#   8 s, mixtures 95/5, 80/20, 53/47, 51/49 and their mirror images. The dataset description lists
#   recording sessions of three rats and does not mention this task.
# - Simulations of two decision models (Figure 4b-d; Supplementary Figures 6 and 7), no data.
#
# SHARED METHODS, cited by name in the criteria. Where a choice is open, the readings the paper
# allows are listed and the first is the primary one. Readings are varied one at a time from the
# primary set; the rule for several readings (docs/protocol.md, Reader, step 3) applies.
# - RATE. The firing rate of a trial in the first 0.4 s after entry to the choice port, or in the
#   whole anticipation period when that is shorter (Methods, Behavioural task; Figure 2a legend).
#   The period "ends at the first possible time of reward delivery" of the session (Figure 2a
#   legend). How that time was obtained is not said; it is taken as the shortest delay from entry to
#   water valve opening over the session's rewarded trials. Spikes during or after the valve opening
#   are excluded (Methods Summary). OPEN, trials on which the rat leaves the port before the window
#   ends: (a) count spikes up to the exit and divide by the time spent in the port, after "while rats
#   remained at one of the choice ports" (Methods Summary) and the exit rule of the Figure 3 legend;
#   (b) use the full window on every trial; (c) drop those trials.
# - OP. Outcome preference index, 2 x (ROC area - 0.5), from the RATE distributions of correct and
#   error trials, positive when the neuron fires more on correct trials (Methods Summary). OS, the
#   outcome selectivity index, is |OP| (Methods, Outcome selectivity analysis).
# - PERM. Trial order pseudo-randomly shuffled 200 times to give a P value, significant at P < 0.05
#   (Methods Summary). OPEN, the tails: (a) two-sided, the fraction of shuffles whose |index| is at
#   least the observed one; (b) one-sided in the direction of the observed index.
# - POPULATION. The paper gives no rule by which the 563 neurons were included, and no minimum
#   number of error trials except for Supplementary Figure 3c. Every neuron counts in the
#   denominator; one whose index cannot be computed counts as not significant, and how many there
#   are is reported. The number of neurons in the dataset is reported against 563 and 317. Counts
#   are compared as fractions, so that a different number of neurons can be judged.
# - NORM. A neuron's tuning curve divided by its maximum over the conditions plotted ("maximum
#   normalized firing rate", Methods, Neural data collection and analysis). OPEN: the Figure 2 and
#   3 legends say "mean-normalized", so (a) divide by the maximum; (b) divide by the mean.
#
# Places where the paper disagrees with itself, for the author to know.
# - Side: the main text (paragraph 2) rewards the left port for A/B > 50/50; the Methods
#   (Behavioural task) reward the left port for A/B < 50/50. Figure 1c agrees with the main text.
# - Selection of the 120 and 66 neurons: the Results describe tuning to difficulty, the Methods and
#   the Figure 2 legend a test of correct against error trials. The test is called a "signed-rank"
#   test, which needs pairs, and correct and error trials are not paired.
# - Figure 2e,f: the legend gives e the neurons with higher rates on error trials and f those with
#   higher rates on correct trials; the panels and the Results have it the other way round (e, N =
#   66, high for easy stimuli; f, N = 120, high near the boundary).
# - Positive neurons for 56/44: 21/317 in the Results, 22/317 in the Figure 3 legend. The panel's
#   67/31(7) equals 46 + 21.
# - Supplementary Figure 4b's legend says the positive neurons fire more on error trials; the panel
#   and its title show more on correct trials.
# - Supplementary Figure 5a's legend names the neuron of "Figure 2a,b"; the Methods say Figure 3a,b,
#   and the unit's name agrees with the Methods.
# - The regression population is 133 neurons, but the comparison with the reduced model is on 116.
schema_version: 2
paper: doi:10.1038/nature07200
claims:
- id: fig1c-psychometric
  statement: A rat's choices between the two ports follow the mixture ratio, so that the share of
    left choices rises in a graded way from near none to nearly all as the share of odour A rises.
  source: Figure 1c
  quote: Performance of one rat discriminating between mixtures of caproic acid (A) and 1-hexanol
    (B) in a single session
  criterion: The paper names neither the rat nor the session. For every session with all six
    mixtures (0, 32, 44, 56, 68 and 100% A), the percentage of trials with a choice of the left port
    at each mixture. As the paper contradicts itself on which port goes with A (see the header), the
    port rewarded for more than 50% A stands for "left". Reproduced when at least one session has a
    percentage that rises at every step from 0 to 100% A, and the mean over sessions of each rat
    does too; partially reproduced when only single sessions do. Which port is rewarded for more than
    50% A is reported.
- id: fig1d-accuracy-by-difficulty
  statement: Across the three recorded rats, choice accuracy is highest for the pure odours and
    falls as the mixture approaches the 50/50 category boundary.
  source: Figure 1d; Results, paragraph 2
  quote: By varying the distance of the stimulus to the category boundary (50/50) we could vary the
    difficulty of the decision
  criterion: Per rat, the percentage of correct choices at each mixture, then the mean and s.e.m.
    across the three rats (Figure 1d legend). Whether a rat's value pools its trials or averages its
    sessions is not said; both are run. Reproduced when the mean across rats falls at each step from
    0 to 32 to 44% A and from 100 to 68 to 56% A. The values read from the panel, for comparison only,
    are about 98, 80, 64, 72, 88 and 97% at 0, 32, 44, 56, 68 and 100% A.
- id: fig2bcd-example-neuron
  statement: An example neuron fires more after more difficult decisions during the anticipation of
    the outcome, and so fires more for the stimuli with lower choice accuracy.
  source: Figure 2b, 2c and 2d; Results, paragraph 3
  quote: Figure 2b, c shows the activity of a neuron that fired more intensely following more difficult
    decisions. By replotting the same data as a function of the choice accuracy associated with each
    stimulus type, it can be seen that this neuron fired more vigorously when the likelihood of an
    upcoming reward was lower (Fig. 2d)
  expected:
  - quantity: accuracy in the neuron's session, 100/0 and 0/100 pooled
    value: 98
    tolerance: 0.5
    unit: "%"
  - quantity: accuracy in the neuron's session, 68/32 and 32/68 pooled
    value: 92
    tolerance: 0.5
    unit: "%"
  - quantity: accuracy in the neuron's session, 56/44 and 44/56 pooled
    value: 68
    tolerance: 0.5
    unit: "%"
  criterion: The paper does not name this unit. Its session is looked for as one with a first possible
    reward at 0.3 s (Figure 2c legend, a 0.3 s window) and the three accuracies above, printed in
    Figure 2b as whole percentages (so the tolerance is rounding). In that session a neuron matches
    when its mean rate in the 0.3 s after choice port entry, over all trials of a stimulus, is higher
    at 44 and 56% A than at each of 0, 32, 68 and 100% A. Reproduced when a session and a neuron in it
    match and the mean rate falls with accuracy across the six stimuli (negative rank correlation).
    Values read from Figure 2c, to identify the neuron only, are about 13, 14, 17, 17, 14 and 12
    spikes/s at 0, 32, 44, 56, 68 and 100% A. If no session matches, the example is not identified and
    the claim cannot be decided.
- id: fig2ef-difficulty-counts
  statement: 120 of 563 neurons fire more for stimuli closer to the category boundary, and a smaller
    number, 66 of 563, fire more for easy stimuli.
  source: Results, paragraph 3; Figure 2e and 2f
  quote: A large fraction of OFC neurons, like this example, fired more intensely for stimuli closer to
    the category boundary (120/563 ... A smaller fraction (66/563) showed the opposite tuning, firing
    at a higher intensity for easy stimuli, those far from the category boundary
  expected:
  - quantity: fraction of neurons firing more for difficult stimuli (120/563)
    value: 0.213
    tolerance: 0.0213
  - quantity: fraction of neurons firing more for easy stimuli (66/563)
    value: 0.117
    tolerance: 0.0117
  criterion: RATE, a Wilcoxon test at P < 0.05 per neuron, and the significant neurons split by which
    mean rate is higher. The readings of what is tested are (a) correct against error trials, all
    stimuli pooled, higher on error trials giving the 120 and higher on correct trials the 66 (Methods,
    Neural data collection and analysis, and the Figure 2 legend); (b) difficult against easy trials,
    as the Results describe the finding, with difficult the mixtures and easy the pure odours, the
    split used for the difficulty index in the Methods (Outcome selectivity analysis). The test is
    named a signed-rank test, but neither comparison is of paired trials, so the unpaired Wilcoxon
    rank-sum test is used. Reproduced when both fractions are within tolerance under one reading;
    partially reproduced when only one is, or when neither is but the first group is the larger.
- id: fig2ef-tuning-curves
  statement: The neurons selected for higher rates on error trials have a tuning curve that peaks near
    the category boundary, and those selected for higher rates on correct trials one that is lowest
    there.
  source: Figure 2e and 2f; Methods, Neural data collection and analysis, paragraph 2
  quote: Neurons with significant ... firing rate differences were separated into two populations based
    on whether their mean firing rate was higher for correct or error trials. We then plotted the
    maximum normalized firing rate averaged for each neural population as a function of stimulus mixture
    ratio
  depends_on:
  - fig2ef-difficulty-counts
  criterion: The two groups of fig2ef-difficulty-counts under its reading (a), which is the Methods'
    selection. Each neuron's mean RATE per mixture, NORM, averaged over the group's neurons. Which
    trials enter a curve is not said, so (a) all trials of a mixture; (b) correct trials only.
    Reproduced when, for the group firing more on error trials, the mean at both 44 and 56% A is above
    the means at 0, 32, 68 and 100% A, and for the other group it is below them; partially reproduced
    when one group shows its pattern. The legend and the panels assign the groups to e and f in
    opposite ways (see the header); the direction tested is that of the Results and the panels.
- id: fig3ab-example-neuron
  statement: An example neuron (N1-040709-6.2) fires more on error than on correct trials of the same
    mixtures while the outcome is still unknown to the rat.
  source: Figure 3a and 3b; Results, paragraph 4
  quote: Figure 3a, b shows an example of a neuron that tended to fire more when the rat had committed an
    error than when it was correct, despite the fact that the outcome was not yet revealed to the
    subject
  criterion: Unit N1-040709-6.2, named in Supplementary Figure 2a and said to be the unit of Figures
    3a,b and 4e,f. RATE on correct and error trials, separately for 44/56 with 56/44 and for 32/68 with
    68/32 (Figure 3 legend). Reproduced when the mean rate is higher on error trials for both pairs of
    mixtures and OP over all stimuli is negative and significant (PERM). The first possible reward
    time of its session is compared with the 0.5 s of the legend, as a check of the unit's identity. The
    legend's remark that the separation begins before choice port entry is reported, not judged.
- id: fig3e-selectivity-5644
  statement: For 56/44 and 44/56 mixtures, 46 of 317 neurons fire more on error trials and about 21 of
    317 fire more on correct trials before the outcome.
  source: Results, paragraphs 4 and 5; Figure 3e
  quote: a large fraction of neurons fired at a higher rate in incorrect trials ('error trials') compared
    to correct trials within a given stimulus type (46/317 neurons for 56/44 mixtures ... A second,
    smaller population of neurons (21/317 for 56/44 mixtures
  expected:
  - quantity: fraction of neurons with significant negative OP, 56/44 with 44/56 (46/317)
    value: 0.145
    tolerance: 0.0145
  - quantity: fraction of neurons with significant positive OP, 56/44 with 44/56 (21/317)
    value: 0.066
    tolerance: 0.0066
  criterion: OP from RATE over the 56/44 and 44/56 trials pooled, as the Figure 3e title has them, in
    every neuron recorded with those mixtures; PERM; POPULATION. Reproduced when both fractions are
    within tolerance under one reading; for the positive neurons the legend's 22/317 (0.069) is an
    equal reading of the reported number. Partially reproduced when one fraction is within tolerance,
    or neither is but negative neurons outnumber positive ones.
- id: fig3f-selectivity-6832
  statement: For 68/32 and 32/68 mixtures, 86 of 563 neurons fire more on error trials and 50 of 563 fire
    more on correct trials before the outcome.
  source: Results, paragraphs 4 and 5; Figure 3f
  quote: a large fraction of neurons fired at a higher rate in incorrect trials ('error trials') compared
    to correct trials within a given stimulus type (46/317 neurons for 56/44 mixtures and 86/563 for
    68/32 mixtures ... A second, smaller population of neurons (21/317 for 56/44 mixtures and 50/563 for
    68/32 mixtures
  expected:
  - quantity: fraction of neurons with significant negative OP, 68/32 with 32/68 (86/563)
    value: 0.153
    tolerance: 0.0153
  - quantity: fraction of neurons with significant positive OP, 68/32 with 32/68 (50/563)
    value: 0.089
    tolerance: 0.0089
  criterion: As fig3e-selectivity-5644, with the 68/32 and 32/68 trials pooled and all neurons in the
    denominator. Reproduced when both fractions are within tolerance under one reading; partially
    reproduced when one is, or neither is but negative neurons outnumber positive ones.
- id: fig3cd-larger-difference-easier
  statement: In the negative outcome selective populations, the difference in firing between error and
    correct trials is larger for the easier 68/32 mixtures than for the 56/44 mixtures.
  source: Results, paragraph 5; Figure 3c and 3d
  quote: Interestingly, for easier stimuli the difference in firing rates between correct and error trials
    was larger (Fig. 3; Supplementary Fig. 3d)
  depends_on:
  - fig3e-selectivity-5644
  - fig3f-selectivity-6832
  criterion: The negative neurons of fig3e-selectivity-5644 (N = 46 in the panel) for 56/44 with 44/56,
    and those of fig3f-selectivity-6832 (N = 86) for 68/32 with 32/68 (Figure 3c,d). Each neuron's rate
    on error and on correct trials, normalized and averaged over the group. The normalization is only
    called "mean-normalized" in the legend, so NORM with both readings, over a neuron's error and
    correct rates for the pair of mixtures. The curves are averaged over the RATE window, so that the
    PSTH's unstated smoothing does not enter. Reproduced when the group mean of error minus correct is
    larger for 68/32 than for 56/44 in all readings of NORM. That error exceeds correct in each group
    follows from the selection and is not evidence. The test free of this is suppfig3d-easier-stronger.
- id: fig4bcd-confidence-model
  statement: A model that compares a noisy stimulus sample with a noisy boundary sample gives a graded
    choice function, an accuracy that falls as its uncertainty rises, and opposing V-shaped curves of
    uncertainty for correct and error choices, with the difference growing as the stimulus gets easier.
  source: Figure 4b, 4c and 4d; Results, paragraphs 7 and 8
  quote: "(1) for correct choices, ... decreases with distance from the category boundary; (2) for a given
    stimulus, error trials are associated with higher ... than correct trials; (3) the difference in ...
    for error and correct trials increases as the stimulus becomes easier"
  data: elsewhere
  where: no data; a simulation of the model of the Methods, Confidence model, with the paper's
    parameters
  criterion: Simulated as in the Methods (Confidence model). Stimulus sample s = log([A]/[B]) plus
    Gaussian noise of s.d. 0.5, boundary sample b = Gaussian noise of s.d. 0.5 about 0, choice by s < b
    or s >= b, d = |s - b|, confidence tanh(d), uncertainty 1 - tanh(d). The base of the logarithm is
    not given, so natural and base 10 are both run; the number of trials is a standard choice, large
    enough for errors at each stimulus used. The ratio is undefined at 0 and 100% A and the paper does
    not say what was done, so mixtures from 20 to 80% A are used. Reproduced when, over stimuli on each
    side of 50% A, (1) mean uncertainty on correct trials falls with distance from 50%, (2) it is higher
    on error than on correct trials at each stimulus, (3) error minus correct grows with distance, and
    accuracy falls across bins of uncertainty from near 100% to near 50% (Figure 4c).
- id: suppfig7-model-robust
  statement: The model's pattern of confidence for correct and error choices holds for different amounts
    of noise and does not depend on how the noise is shared between stimulus and boundary, nor on the
    transform of the distance.
  source: Results, paragraph 8; Supplementary Figure 7
  quote: on the relative contributions of stimulus versus memory noise or on the precise choice of the
    transform function, f (Supplementary Fig. 7)
  data: elsewhere
  where: no data; a simulation of the model of the Methods, Confidence model, with the paper's
    parameters
  depends_on:
  - fig4bcd-confidence-model
  criterion: The simulation of fig4bcd-confidence-model with total noise, the root of the summed
    variances, of 0.1, 0.5 and 1 (the inset of Supplementary Figure 7), and with the unscaled distance d
    = |s - b| in place of tanh(d) (Supplementary Figure 7b). The split of a given total noise between
    stimulus and boundary is set equal, all stimulus and all boundary, the extremes the claim allows.
    Reproduced when, for each noise level with errors at two or more distances from 50%, mean d on correct
    trials rises with distance, is higher on correct than on error trials at each stimulus, and correct
    minus error grows with distance, and when the three splits give the same means within simulation error.
- id: suppfig6-race-model
  statement: A race model of evidence accumulation, with confidence taken from the distance between the
    two decision variables when a decision is reached, gives the same opposing V-shaped pattern for
    correct and error choices.
  source: Supplementary Figure 6e; Supplementary Information, race model, pages 1 and 2; Results,
    paragraph 8
  quote: This qualitative pattern—the opposing V-shaped curves for correct and error choices—was robust
    to different choices of parameters
  data: elsewhere
  where: no data; a simulation of the race model of the Supplementary Information with its parameters
  criterion: Simulated as the Supplementary Information gives it (page 1). In each trial evidence is a
    sequence of independent Gaussian samples with mean drawn from U(-0.2, 0.2) and s.d. 1, evidence for
    and against summed separately, until one sum reaches 100, with a time step of 1. Confidence is the
    distance between the two sums at that time, and its calibrated form. The calibration is printed as
    2/(1 + exp(c x distance/threshold)) with c = 1/3, which falls with distance from 1, while the text
    says it runs from 0 at chance to 1; the pattern is therefore judged on the distance over the threshold,
    which any increasing calibration keeps in order, and the printed form is shown. Reproduced when mean
    confidence on correct trials rises with |mean stimulus|, is lower on error than on correct trials at
    each stimulus bin, and correct minus error grows with |mean stimulus|, and accuracy rises with
    confidence (Supplementary Figure 6d). Stimulus bins are a plotting choice.
- id: fig4e-example-pattern
  statement: The example neuron (N1-040709-6.2) shows the model's pattern of uncertainty. On correct trials
    it fires more near the category boundary, it fires more on error than on correct trials of a stimulus,
    and the difference is larger for easier stimuli.
  source: Figure 4e; Results, paragraph 9
  quote: individual OFC neurons showed the predicted dependence on the distance of the stimulus to the
    category boundary as well as the predicted difference between correct and error trials (Fig. 4e)
  criterion: Unit N1-040709-6.2 (Supplementary Figure 2a). Mean RATE by mixture for correct trials (0 to
    100% A) and error trials (32, 44, 56 and 68% A, the points of the panel). Reproduced when (1) the
    correct mean over 44 and 56% A is above those over 32 and 68% A and over 0 and 100% A, in that order,
    (2) the error mean is above the correct mean at each of the four mixtures, and (3) error minus correct
    is larger over 32 and 68% A than over 44 and 56% A. Partially reproduced when two of the three hold.
    The three parts are the model's predictions as the Results list them (paragraph 8).
- id: fig4f-example-accuracy
  statement: For the example neuron, the chance that the choice was correct falls as its firing rate
    rises, to near 50% at the highest rates.
  source: Figure 4f; Results, paragraph 9
  quote: the probability of correct trial outcome varied with the firing rate of individual neurons (Fig.
    4f)
  criterion: Unit N1-040709-6.2. Trials of all stimuli binned by RATE, mean accuracy per bin with binomial
    standard error (Figure 4 legend). The bins are not given; the panel has about five over 0 to 27
    spikes/s, so equal-width bins of five in number are used, with four and eight as variants.
    Reproduced when accuracy falls from the lowest to the highest bin with a negative rank correlation
    between RATE and outcome over trials at P < 0.05, and 50% lies within two standard errors of the
    accuracy of the highest bin. The panel's end values, read by eye for comparison, are about 97 and 50%.
- id: suppfig2a-example-beyond-stimulus
  statement: For the example neuron, accuracy for a given stimulus is lower on trials with high firing rates
    than on trials with low firing rates.
  source: Supplementary Figure 2a; Results, paragraph 4
  quote: The same phenomenon could also be seen as a difference in the average behavioural accuracy when the
    neuron was firing at high compared to low rates (see Supplementary Fig. 2a)
  criterion: Unit N1-040709-6.2. Trials with at least one spike in the RATE window are assigned to low or high
    by whether the spike count is below or above the median (Supplementary Figure 2 legend). Not said is
    where trials at the median go (dropped; low; high) and whether the median is over all trials or within a
    stimulus; each is run. Reproduced when accuracy is lower on high than on low trials at each of 32, 44, 56
    and 68% A.
- id: suppfig2b-population-beyond-stimulus
  statement: Across the negative outcome selective neurons, accuracy for a given stimulus is lower on trials
    with high firing rates than on trials with low rates, so firing predicts accuracy beyond the stimulus.
  source: Supplementary Figure 2b
  quote: Average behavioural accuracy as a function of stimulus and rate for the negative outcome selective
    neuron population (Fig 4.g,h)
  depends_on:
  - fig4g-negative-count
  criterion: The neurons of fig4g-negative-count, each split as in suppfig2a-example-beyond-stimulus with the
    same readings, and accuracy averaged over neurons per mixture. Reproduced when the mean accuracy is lower
    for high than for low rates at each of 32, 44, 56 and 68% A by more than the larger s.e.m. across neurons
    (the panel's error bars). The neurons were selected for lower rates on correct trials, so some
    difference is expected from the selection.
- id: fig4g-negative-count
  statement: With all stimuli pooled, 133 of 563 neurons are negative outcome selective, firing more before
    errors than before correct outcomes.
  source: Results, paragraph 9; Figure 4g
  quote: A similar pattern held at the population level (Fig. 4g, 133/563 negatively-tuned neurons
  expected:
    quantity: fraction of neurons with significant negative OP, all stimuli pooled (133/563)
    value: 0.236
    tolerance: 0.0236
  criterion: OP from RATE over the trials of all stimuli of the session pooled (Figure 4g legend); PERM;
    POPULATION. Reproduced when the fraction is within tolerance under one reading.
- id: fig4g-population-pattern
  statement: The negative outcome selective population shows the pattern of the model's uncertainty. Its mean
    rate on correct trials is higher near the boundary than for pure odours, it is higher on error than on
    correct trials of each mixture, and the difference is larger for easier mixtures.
  source: Figure 4g; Results, paragraph 9
  quote: The dependence of OFC neuronal activity on stimulus type and trial outcome closely matched the
    predictions of confidence estimates derived from decision models (Fig. 4e–h)
  depends_on:
  - fig4g-negative-count
  criterion: The neurons of fig4g-negative-count. Each neuron's mean RATE by mixture and outcome, correct at 0
    to 100% A and error at 32, 44, 56 and 68% A as in the panel, NORM over these conditions, averaged over
    neurons. How a neuron without error trials at a mixture enters is not said; it is left out of that point.
    Reproduced when (1) the correct mean over 44 and 56% A is above that over 0 and 100% A, (2) the error mean
    is above the correct mean at each of the four mixtures, and (3) error minus correct is larger over 32 and
    68% A than over 44 and 56% A. Partially reproduced when (1) and (2) hold without (3), or (2) and (3)
    without (1). Part (2) is favoured by the selection; (1) and (3) are not implied by it.
- id: fig4h-accuracy-by-rate
  statement: Across the negative outcome selective neurons, choice accuracy falls as the normalized firing rate
    rises, and the highest rates go with accuracy near chance and not with certain error.
  source: Figure 4h; Results, paragraph 9
  quote: This analysis also showed that the highest firing rates were associated with near chance performance (50%
    reward probability)
  depends_on:
  - fig4g-negative-count
  criterion: The neurons of fig4g-negative-count. Per neuron, trials of all stimuli binned by RATE, mean accuracy
    per bin, the rate axis scaled to a maximum of 1, and curves averaged over neurons (Figure 4h legend). The
    number of bins is not given; ten equal bins are a standard choice, with five and fifteen as variants.
    Reproduced when the mean accuracy has a negative rank correlation with rate across bins at P < 0.05, and
    in the highest bin it is closer to 50% than to 100% and not below 50% by more than its s.e.m. Partially
    reproduced when only the fall holds. The panel, read by eye for comparison, falls from about 90 to about
    60%.
- id: methods-top-rates-chance
  statement: In all but one of the 133 negative outcome selective neurons, the trials with the highest 5% of
    firing rates have an accuracy at chance level, so the neurons do not signal errors as such.
  source: Methods, Interpretation of negative outcome selectivity
  quote: In all but one negative outcome selective neuron (1/133), the highest firing rates (top 5% of trials) were
    associated with chance level performance (within the 95% confidence interval)
  expected:
    quantity: fraction of negative outcome selective neurons with top-5% accuracy at chance level (132/133)
    value: 0.992
    tolerance: 0.015
  depends_on:
  - fig4g-negative-count
  criterion: The neurons of fig4g-negative-count. Per neuron, the accuracy on the 5% of trials, all stimuli
    pooled, with the highest RATE. The tolerance is two neurons of 133, as 10% would accept 13 exceptions
    to a claim of one. The readings of "within the 95% confidence interval" are (a) 50% lies inside the
    binomial 95% interval of the observed accuracy; (b) the accuracy lies inside the binomial 95% range of a
    50% chance process with that number of trials; (c) the accuracy is not significantly below 50%, which is
    what the argument needs, as an observer who switches choices gains only then. Trials tied at the cut are
    not covered; they are (i) all included or (ii) drawn at random to make 5%. Reproduced when the fraction
    is within tolerance under one reading. The number of trials per neuron in the top 5% is reported, as few
    trials make the interval wide.
- id: positive-count
  statement: With all stimuli pooled, 105 of 563 neurons are positive outcome selective, firing more before
    correct outcomes than before errors.
  source: Results, paragraph 9; Supplementary Figure 4
  quote: The opposite patterns held for the positive outcome selective OFC population (105/563 neurons for all stimuli
    pooled
  expected:
    quantity: fraction of neurons with significant positive OP, all stimuli pooled (105/563)
    value: 0.187
    tolerance: 0.0187
  criterion: As fig4g-negative-count, counting the neurons with a significant positive OP. Reproduced when the
    fraction is within tolerance under one reading.
- id: suppfig4a-example-positive-neuron
  statement: An example neuron (N49-050719-2.3) fires more on correct than on error trials before the outcome.
  source: Supplementary Figure 4a
  quote: Activity of an example neuron showing positive outcome selectivity
  criterion: Unit N49-050719-2.3, named in the panel. RATE on correct and error trials, separately for 56/44 with
    44/56 and for 68/32 with 32/68. Reproduced when the mean rate is higher on correct trials for both pairs
    and OP over all stimuli is positive and significant (PERM). In the panel the curves part mostly after
    0.4 s, so the same measures over the session's whole anticipation period (1.3 s by the legend) are the
    second reading. That 1.3 s is compared with the session's first reward time as a check of identity.
- id: suppfig4c-positive-pattern
  statement: The positive outcome selective population shows the opposite pattern. Its mean rate on correct trials
    is lower near the category boundary than for pure odours, and it is lower on error than on correct trials
    of each mixture.
  source: Supplementary Figure 4c; Results, paragraph 9
  quote: Population tuning curves for firing rate during the initial 0.4 s outcome anticipation period as a function
    of stimulus type and outcome for the same population as in (b)
  depends_on:
  - positive-count
  criterion: The neurons of positive-count, with the curves made as in fig4g-population-pattern (the legend says
    only that individual curves were normalized). Reproduced when (1) the correct mean over 44 and 56% A is
    below that over 0 and 100% A, (2) the error mean is below the correct mean at each of 32, 44, 56 and
    68% A, and (3) correct minus error is larger over 32 and 68% A than over 44 and 56% A, the opposite of
    the three parts for negative neurons. Partially reproduced when (2) holds with one of the others.
- id: suppfig4d-positive-accuracy
  statement: Across the positive outcome selective neurons, choice accuracy rises with the normalized firing rate.
  source: Supplementary Figure 4d
  quote: Mean accuracy as a function of the firing rate for the same neural population as in b
  depends_on:
  - positive-count
  criterion: As fig4h-accuracy-by-rate, for the neurons of positive-count, with the same bins. Reproduced when the
    mean accuracy has a positive rank correlation with rate across bins at P < 0.05. The panel, read by eye for
    comparison, rises from about 77 to about 95%.
- id: suppfig3c-concordant-sides
  statement: The direction of outcome preference is the same for the two sides. Of the 19 neurons significant for both
    32/68 and 68/32 mixtures, 16 have the same sign, and the preference values are correlated across sides (r2
    = 0.66).
  source: Methods, Outcome selectivity analysis, paragraph 2; Supplementary Figure 3c
  quote: 85% (16/19) of neurons had concordant outcome preference values, and the preference values were
    significantly correlated across sides
  statistics:
  - about: OP for 32/68 against OP for 68/32
    test: correlation
    statistic: r2 = 0.66
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: fraction of neurons significant for both mixtures with the same sign of OP
    value: 0.85
    tolerance: 0.085
  - quantity: r2 of OP for 32/68 against OP for 68/32
    value: 0.66
    tolerance: 0.066
  criterion: Neurons with more than 5 error trials for each of 32/68 and 68/32 (310 of 563 in the paper), of which
    those with significant OP over all stimuli are kept (116), and of these the ones with significant OP for both
    mixtures taken separately (19); OP from RATE, PERM (Methods, Outcome selectivity analysis). The fraction with
    the same sign is taken over the last group. The neurons in the correlation are not said, so (a) the last
    group (19); (b) all neurons of Supplementary Figure 3c, significant with stimuli pooled (116). The type of
    correlation is not named; Pearson's is used, as r2 is reported. Reproduced when the fraction is within
    tolerance and, under one reading, r2 is within tolerance with a positive correlation at P < 0.05; partially
    reproduced when most neurons have the same sign and the correlation is positive at P < 0.05 but a value is
    outside. The three group sizes are reported against 310, 116 and 19.
- id: suppfig3d-easier-stronger
  statement: Outcome selectivity is stronger for easier mixtures. Of the 23 neurons significant for both the 32/68 and
    the 44/56 pairs of mixtures, 21 (91%) have the higher selectivity index for the easier pair.
  source: Methods, Outcome selectivity analysis, paragraph 2; Supplementary Figure 3d
  quote: For 91% (21/23) of these neurons, outcome selectivity was stronger for easier stimuli (Supplementary Fig. 3d)
  expected:
    quantity: fraction of neurons significant for both pairs with OS larger for 32/68 with 68/32
    value: 0.91
    tolerance: 0.091
  criterion: Neurons with 56/44 trials (317 in the paper), of which those with significant OP over all stimuli are kept
    (131), and of these the ones significant both for 32/68 with 68/32 pooled and for 44/56 with 56/44 pooled
    (23); OP from RATE, OS = |OP|, PERM (Methods, Outcome selectivity analysis; Supplementary Figure 3 legend).
    Reproduced when the fraction with OS larger for the easier pair is within tolerance under one reading;
    partially reproduced when it is outside but above one half by a binomial test at P < 0.05, a test the paper
    does not report. The three group sizes are reported against 317, 131 and 23.
- id: suppfig8-difficulty-outcome-correlation
  statement: Across all 563 neurons without preselection, selectivity for outcome and selectivity for stimulus difficulty
    are correlated (correlation coefficient 0.75).
  source: Methods, Outcome selectivity analysis, paragraph 3; Supplementary Figure 8
  quote: The selectivity measures were correlated ... across the entire population. This analysis shows that across the
    population without any preselection there is a good correlation between outcome preference (selectivity for
    correct/error choices) and stimulus difficulty preference
  statistics:
  - about: difficulty index against outcome preference
    test: correlation
    statistic: CC = 0.75
    p: 0.05
    p_relation: "<"
    n: 563 neurons
  expected:
    quantity: correlation of the difficulty index with outcome preference
    value: 0.75
    tolerance: 0.075
  criterion: Per neuron, OP over correct and error trials of the 32/68, 44/56, 56/44 and 68/32 mixtures, and the
    difficulty index DI, the same ROC index between correct trials of those mixtures and correct trials of 0/100
    and 100/0 (Methods, Outcome selectivity analysis, paragraph 3), both from RATE. The sign of DI is not given; it is
    taken positive for higher rates on easy trials, the sign that makes a confidence signal give the positive
    correlation reported. The type of correlation is not named, so (a) Pearson; (b) Spearman. Reproduced when
    it is within tolerance with P < 0.05 under one reading; partially reproduced when it is positive with P <
    0.05 but outside. Both indices share the correct trials of the mixtures, which alone produces some positive
    correlation; its size under shuffled outcome labels is reported.
- id: suppfig8-selectivity-counts
  statement: Of 563 neurons, 83 are significant for both outcome preference and difficulty, 85 for outcome preference
    alone, 105 for difficulty alone and 290 for neither.
  source: Methods, Outcome selectivity analysis, paragraph 3; Supplementary Figure 8
  quote: Out of 563 neurons, 83 were significant for both measures, 85 for OP alone, 105 for DI alone and 290 were not
    significant
  expected:
  - quantity: fraction significant for both OP and DI (83/563)
    value: 0.147
    tolerance: 0.0147
  - quantity: fraction significant for OP alone (85/563)
    value: 0.151
    tolerance: 0.0151
  - quantity: fraction significant for DI alone (105/563)
    value: 0.187
    tolerance: 0.0187
  - quantity: fraction significant for neither (290/563)
    value: 0.515
    tolerance: 0.0515
  criterion: OP and DI as in suppfig8-difficulty-outcome-correlation, each with PERM (200 shuffles, Methods); POPULATION.
    Reproduced when all four fractions are within tolerance under one reading; partially reproduced when two or
    three are.
- id: suppfig5a-example-history
  statement: In a regression of the example neuron's rate on stimulus difficulty, choice side and the outcomes of the
    current and past three trials, the current outcome has significant coefficients for both sides, the previous
    outcome has much smaller significant ones, and earlier outcomes have none.
  source: Methods, Multiple linear regression analysis, paragraph 4; Supplementary Figure 5a
  quote: This neuron had significant selectivity for the upcoming outcome, ... for both choice sides, as well as for the
    previous outcome, ... to a much smaller degree, while the influence of past outcomes, ... was not significant
  statistics:
  - about: coefficients of the current and the previous outcome, each side, against 0
    test: permutation test
    p: 0.05
    p_relation: "<"
  criterion: Unit N1-040709-6.2 (Supplementary Figure 5a). RATE of each trial regressed by least squares with a
    singular value decomposition on S (stimulus difficulty), C (choice side), the outcome at lags 0 to 3
    separately for the left and right port, and a constant. Each coefficient is tested by shuffling the trial
    order of its variable 1,000 times, P < 0.05 (Methods, Multiple linear regression analysis). The outcome terms
    enter with a minus sign, so higher rates before errors give positive coefficients. The coding of the
    variables is not given. For the outcomes, "separated according to the side where the reward was received",
    (a) 1 for a rewarded trial on that side, 0 otherwise; (b) 1 for a rewarded and -1 for an unrewarded choice of
    that side, 0 for the other side. For S, "assumed to be learned through long-term experience with a given
    stimulus", (i) the distance of the mixture from 50% A; (ii) the mean accuracy for the stimulus. The test is
    two-sided, a standard choice. Whether past trials are the previous valid trials or all initiated trials is not
    said; trials with a choice are used, with all trials as a variant. Reproduced when, under one reading, both
    lag 0 coefficients and both lag 1 coefficients are significant, all lag 2 and 3 coefficients are not, and
    each lag 1 coefficient is less than half its side's lag 0 one; partially reproduced when the lag 0
    coefficients are significant and larger than all others. Read by eye for comparison, the panel has about
    5.4 and 7.0 at lag 0 and 1.5 and 1.1 at lag 1.
- id: suppfig5b-history-counts
  statement: Of the 133 negative outcome selective neurons, 121 have a significant coefficient for the current outcome and
    70 for the previous outcome on at least one side, and only four for all three past trials.
  source: Methods, Multiple linear regression analysis, paragraph 5; Supplementary Figure 5b
  quote: Overall, 121 neurons had significant ... coefficients for the current outcome and 70 neurons had significant ...
    coefficients for the outcome of the previous trial for at least one side. Only four neurons carried past outcome
    information for at least one side for all three trials back
  expected:
  - quantity: fraction with a significant current-outcome coefficient on at least one side (121/133)
    value: 0.910
    tolerance: 0.091
  - quantity: fraction with a significant previous-outcome coefficient on at least one side (70/133)
    value: 0.526
    tolerance: 0.0526
  - quantity: fraction with a significant coefficient on at least one side at each of lags 1, 2 and 3 (4/133)
    value: 0.030
    tolerance: 0.015
  depends_on:
  - fig4g-negative-count
  criterion: The regression of suppfig5a-example-history, with the same readings, for each neuron of
    fig4g-negative-count. The tolerance of the last fraction is two neurons of 133, as 10% would be less than one
    neuron. Reproduced when the three fractions are within tolerance under one reading; partially reproduced when
    more neurons are significant for the current than for the previous outcome, and fewer than 10% at all three
    past lags, but a value is outside.
- id: suppfig5b-history-weights
  statement: Among significant coefficients of the negative outcome selective neurons, those for past outcomes are on
    average only about half those for the current outcome.
  source: Methods, Multiple linear regression analysis, paragraph 5; Supplementary Figure 5b
  quote: even when past trial outcomes had significant coefficients the average value of their weights was only half those
    for the current trial
  expected:
    quantity: mean significant previous-outcome coefficient over mean significant current-outcome coefficient
    value: 0.5
    tolerance: 0.1
  depends_on:
  - suppfig5b-history-counts
  criterion: From the fits of suppfig5b-history-counts, the mean over neurons of the significant coefficients only
    (Supplementary Figure 5 legend), for each side and lag. Signed or absolute values are not specified; both are
    run. "Past trial outcomes" can mean (a) the previous trial, lag 1; (b) lags 1 to 3 pooled. The ratio is the mean
    over both sides at the past lags divided by the mean over both sides at lag 0. The tolerance is wider than 10%
    because "half" is a rounded word and the paper's own circles, read by eye, give about 0.56 for lag 1.
    Reproduced when the ratio is within tolerance under one reading; partially reproduced when it is outside but
    below 1.
- id: history-model-comparison
  statement: Adding the outcomes of the past three trials to the regression significantly lowers the prediction error in only
    12 of 116 neurons, and the reduction is small, less than 3% on average.
  source: Methods, Multiple linear regression analysis, paragraph 6
  quote: This analysis showed that for only 12 of 116 neurons did the inclusion of past outcome information, ...
    significantly reduce the prediction error ... Moreover, the reduction in error was small, with an average ... improvement
    for the full compared to the reduced (current-trial-only) model
  expected:
    quantity: fraction of neurons whose prediction error is significantly reduced by past outcomes (12/116)
    value: 0.103
    tolerance: 0.017
  depends_on:
  - fig4g-negative-count
  criterion: The regression of suppfig5a-example-history, with the same readings of its variables, as the full model, against
    the model without the outcomes at lags 1 to 3. Prediction errors are not corrected for the number of
    parameters (Methods), so they are the errors on the fitted trials. Which 116 neurons were used is not said;
    (a) all neurons of fig4g-negative-count; (b) the 116 neurons significant over all stimuli with more than 5 error
    trials for each of 32/68 and 68/32 (suppfig3c-concordant-sides), the only other group of that size in the
    paper. The error measure is not named; (i) mean squared error, the criterion of the fit; (ii) mean absolute
    error. The permutation test is not described; (1) the past outcomes' trial order is shuffled, as for the
    coefficients, and the full model refitted, 1,000 times; (2) the two models' errors are swapped at random within
    trials. The tolerance is two neurons of 116, as 10% is about one neuron. Reproduced when, under one reading, the
    fraction is within tolerance and the mean reduction in error over neurons is below 3%; partially reproduced
    when only the reduction is below 3%, or the fraction is outside tolerance but below 0.2.
- id: fig5c-reinitiation-pattern
  statement: In a task with long reward delays, rats abort and restart uncertain trials more often. The probability of
    reinitiation follows the model's uncertainty, highest near the boundary on correct trials, higher after errors
    than after correct choices, and with a larger difference for easier stimuli.
  source: Figure 5b and 5c; Results, paragraph 10
  quote: Indeed, we found that rats preferentially aborted uncertain trials. Like the neural responses in OFC, these
    response patterns closely agreed with the predictions of the decision confidence model
  criterion: Behaviour of the four rats of the reinitiation task. A reinitiation is an exit from the choice port after the 2 s
    mandatory wait and before water or tone, followed by entry to the odour port within 2 s (Methods, Reinitiation
    task). Its probability per rat for each mixture (5, 20, 47, 49, 51, 53, 80 and 95% A) and outcome, averaged over
    rats (Figure 5c). Which trials form the denominator is not said, so (a) all trials with a choice; (b) trials on
    which the rat was still waiting at 2 s. Reproduced when (1) on correct trials the mean over 47 to 53% A is above
    that over 5, 20, 80 and 95% A, (2) over 5, 20, 80 and 95% A the mean is higher after errors than after correct
    choices, and (3) error minus correct is larger over 5, 20, 80 and 95% A than over 47 to 53% A.
- id: reinitiation-task-accuracy
  statement: In the reinitiation task, rats are correct on 92% of trials with easy mixtures and on 55% of trials with
    difficult mixtures.
  source: Methods, Reinitiation task
  quote: "The stimulus ensemble consisted of 75% easy (95/5, 80/20 mixtures: 92 ... accuracy, s.e.m across rats) and 25%
    difficult (53/47, 51/49 mixtures: 55"
  expected:
  - quantity: accuracy, 95/5 and 80/20 mixtures, mean over rats
    value: 92
    tolerance: 4
    unit: "%"
  - quantity: accuracy, 53/47 and 51/49 mixtures, mean over rats
    value: 55
    tolerance: 2
    unit: "%"
  criterion: Accuracy per rat over the trials of each group of mixtures with their mirror images, averaged over the four
    rats. The tolerances are the paper's s.e.m. across rats. Whether aborted trials count is not said; both ways are run.
    Reproduced when both values are within tolerance under one reading.
EOF
python tools/claims_check.py claims/kepecs-2008.yaml paper/10.1038-nature07200.txt; grep -nP "—|rather" claims/kepecs-2008.yaml; git status --short
python -c "
import yaml;c=yaml.safe_load(open('claims/kepecs-2008.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')]);print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python -I -W ignore -c "
import pymupdf,os
d=pymupdf.open('paper/10.1038-nature07200.supp.pdf')
d[0].get_pixmap(dpi=110,clip=pymupdf.Rect(0,330,612,560)).save(os.environ['TMPDIR']+'/s1.png')
for i,n in((5,'s6'),(9,'s10'),(10,'s11')): d[i].get_pixmap(dpi=80).save(os.environ['TMPDIR']+f'/{n}.png')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s6.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s11.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat >$TMPDIR/fix.py <<'EOF'
p='claims/kepecs-2008.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r('''Figures 1 to 5 and Supplementary Figures
# 2, 4 and 5 were seen as images; the other supplementary figures were read from their legends.''','''Figures 1 to 5, Supplementary Figures 2,
# 3, 4, 5, 7 and 8 and the race model's equations were seen as images; Supplementary Figures 1 and 6
# were read from their legends.''')
r('''tended to fire more when the rat had committed an
    error than when''','''tended to fire more when the rat had ...
    committed an error than when''')
r('''The base of the logarithm is
    not given, so natural and base 10 are both run; the number''','''The Methods do
    not give the base of the logarithm; it is natural, as the unscaled confidence of Supplementary Figure
    7b reaches about 3.6 near the pure odours, which base 10 cannot give. The number''')
r('''quote: This qualitative pattern—the opposing V-shaped curves for correct and error choices—was robust
    to''','''quote: This qualitative pattern ... the opposing V-shaped curves for correct and error choices ... was
    robust to''')
r('''In each trial evidence is a
    sequence of independent Gaussian samples with mean drawn from U(-0.2, 0.2) and s.d. 1, evidence for
    and against summed separately, until one sum reaches 100, with a time step of 1.''','''In each trial the
    stimulus is a sequence of independent Gaussian samples with mean drawn from U(-0.2, 0.2) and s.d. 1, one
    per time step of 1. Positive samples are added to the evidence for, and the size of negative samples to
    the evidence against, until one sum reaches 100.''')
r('''so (a) Pearson; (b) Spearman. Reproduced''','''so (a) Pearson; (b) Spearman. It is taken over
    all neurons, as the sentence says; the value over the neurons significant for both indices is shown as a
    variant. Reproduced''')
open(p,'w').write(t)
EOF
python $TMPDIR/fix.py
python tools/claims_check.py claims/kepecs-2008.yaml paper/10.1038-nature07200.txt; grep -nP "—|rather" claims/kepecs-2008.yaml
python -c "
import yaml
for c in yaml.safe_load(open('claims/kepecs-2008.yaml'))['claims']:
  if c['id'] in('suppfig6-race-model','fig4bcd-confidence-model','fig3ab-example-neuron'): print(c['quote'],'|',c['criterion'],'\n')"; rm -rf $TMPDIR/v $TMPDIR/*.png $TMPDIR/p.txt $TMPDIR/fix.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The cleanup `rm` at the end got the whole command blocked, so the edits weren't applied. I'll apply them without any deletion; the scratch files can stay in the temp folder.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/kepecs-2008.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r('''Figures 1 to 5 and Supplementary Figures
# 2, 4 and 5 were seen as images; the other supplementary figures were read from their legends.''','''Figures 1 to 5, Supplementary Figures 2,
# 3, 4, 5, 7 and 8 and the race model's equations were seen as images; Supplementary Figures 1 and 6
# were read from their legends.''')
r('''tended to fire more when the rat had committed an
    error than when''','''tended to fire more when the rat had ...
    committed an error than when''')
r('''The base of the logarithm is
    not given, so natural and base 10 are both run; the number''','''The Methods do
    not give the base of the logarithm; it is natural, as the unscaled confidence of Supplementary Figure
    7b reaches about 3.6 near the pure odours, which base 10 cannot give. The number''')
r('''quote: This qualitative pattern—the opposing V-shaped curves for correct and error choices—was robust
    to''','''quote: This qualitative pattern ... the opposing V-shaped curves for correct and error choices ... was
    robust to''')
r('''In each trial evidence is a
    sequence of independent Gaussian samples with mean drawn from U(-0.2, 0.2) and s.d. 1, evidence for
    and against summed separately, until one sum reaches 100, with a time step of 1.''','''In each trial the
    stimulus is a sequence of independent Gaussian samples with mean drawn from U(-0.2, 0.2) and s.d. 1, one
    per time step of 1. Positive samples are added to the evidence for, and the size of negative samples to
    the evidence against, until one sum reaches 100.''')
r('''so (a) Pearson; (b) Spearman. Reproduced''','''so (a) Pearson; (b) Spearman. It is taken over
    all neurons, as the sentence says; the value over the neurons significant for both indices is shown as a
    variant. Reproduced''')
open(p,'w').write(t)
EOF
python tools/claims_check.py claims/kepecs-2008.yaml paper/10.1038-nature07200.txt; grep -nP "—|rather" claims/kepecs-2008.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kepecs-2008.yaml` with 34 claims. The quote checker finds 0 problems, and nothing was committed or pushed.

**Text read:** the version of record (main text, Methods Summary, full online Methods) and the Supplementary Information (text, Supplementary Figures 1 to 8), nothing missing. I read Supplementary Figures 1 and 6 from their legends only. The paper links no code. I did not look at the dataset's data, only its CRCNS description.

**Counts**

| Item | Claims |
|---|---|
| Quote | 34 |
| Criterion | 34 |
| Expected values | 15 |
| Statistics | 3 |

Most of the P < 0.05 values only select or count neurons, so I left them out of `statistics`. Three claims are simulations with no data (`elsewhere`).

**Details the paper leaves open, with the readings named**
- **Leaving the port early:** count spikes up to the exit, use the full window, or drop the trial.
- **Permutation test:** two-sided or one-sided.
- **Normalization and tuning curves:** divide by the maximum or the mean; use all trials or correct trials only.
- **The 120 and 66 of 563 neurons:** correct against error trials (Methods) or difficult against easy (Results). The "signed-rank" test needs paired trials, so the criterion uses the rank-sum test.
- **Correlations:** which neurons enter the side-to-side r² (19 or 116), and Pearson or Spearman for the difficulty index.
- **Top 5% of firing rates:** three readings of "within the 95% confidence interval", two for ties.
- **Low and high rate split:** where trials at the median go, and whether the median is taken per stimulus.
- **Regression:** coding of outcome and difficulty, which past trials count, signed or absolute weights, and which past trials "half" covers.
- **Full against reduced model:** which 116 neurons, the error measure, and the permutation scheme.
- **Behaviour:** pooling within a rat, the denominator for reinitiation, and whether aborted trials count towards accuracy.
- **Bin counts and first reward time:** standard choices, with bin variants listed.

**Where the paper contradicts itself (listed in the file header)**
- Which port is rewarded for odour A.
- The Figure 2e,f legend against its panels.
- 21 or 22 positive neurons out of 317.
- The legends of Supplementary Figures 4b and 5a.
- 133 or 116 neurons in the regression.
- The printed race-model calibration falls where the text says it rises.

**Missing for some claims**
- The Figure 2 example neuron is not named; the criterion looks for it by its session's accuracies.
- The paper gives no rule for including the 563 neurons.
- The dataset description does not mention the reinitiation task, so its two claims may lack data.

One command was blocked because it ended with a file deletion. I redid its edits without the deletion, so some scratch files remain in the temp folder, outside the repository.

## End of run

28 turns, 5 minutes, $2.08 at API prices, result: success.
