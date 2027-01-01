# brandmeyer-2020 · claims-check · run 53143667981

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; python tools/claims_check.py claims/brandmeyer-2020.yaml paper/*.txt; grep -n "Reader" -A70 docs/protocol.md | head -150
```

**Agent calls Read**

```json
{
 "file_path": "claims/brandmeyer-2020.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Brandmeyer & Delorme (2020), Frontiers in Human Neuroscience 14:246, "Closed-Loop
2	# Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation",
3	# doi:10.3389/fnhum.2020.00246. Dataset OPENNEURO:ds004350.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC7344173, JATS flattened), in
8	# paper/10.3389-fnhum.2020.00246.txt: main text, Materials and Methods, Table 1 and the figure
9	# legends. The footnote of Table 1, lost in the flattening, was read in the JATS at Europe PMC. No PDF
10	# was supplied; Figures 5 to 8 were read as images at the publisher's site, because they print numbers
11	# and labels found nowhere in the text (p-values in Figure 7, the 30-45 Hz band in Figure 8). Values
12	# read off an image are marked so. The supplement is one video of a feedback block (Video_1.mov);
13	# no result rests on it and it was not viewed.
14	#
15	# Code read. https://github.com/arnodelorme/neurofeedbacklab, HEAD d15ae199 (2026-04-23), and the
16	# original experiment scripts at commit 92e9f350 (2017-03-25, src/neurofeedback_process.m and
17	# neurofeedback_setup.m). It holds the real-time acquisition and feedback program only. There is no
18	# code for the n-back, SART or local-global tasks, for the offline EEG processing or for any
19	# statistical test (the paper used Statistica, R and EEGLAB).
20	#
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 113,330p docs/protocol.md; git status --short; grep -ln "kind: agent" claims/*.yaml | head -3; grep -h -A12 "^checks:" claims/*.yaml | head -50
```

```
It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" paper/*.txt | sed -n 10,75p | cut -c1-9000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "" paper/*.txt | sed -n 76,215p | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "" paper/*.txt | sed -n 215,345p | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/f; cd $TMPDIR/f; curl -sS -m 60 -o j.xml "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7344173/fullTextXML"; wc -c j.xml; grep -o "<table-wrap-foot>.*</table-wrap-foot>" j.xml | head -c 1500; grep -o 'graphic[^>]*' j.xml | head -20; for i in 5 6 7 8; do curl -sSL -m 60 -A "Mozilla/5.0" -o g$i.jpg "https://www.frontiersin.org/files/Articles/530070/fnhum-14-00246-HTML/image_m/fnhum-14-00246-g00$i.jpg"; done; file *; head -7 paper/*.txt | cut -c1-200
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/f; head -c 300 g7.jpg; echo; curl -sSL -m 60 -A "Mozilla/5.0" -o a.html "https://www.frontiersin.org/articles/10.3389/fnhum.2020.00246/full"; wc -c a.html; grep -oE 'https?://[^" ]*g00[5-8][^" ]*' a.html | sort -u | head -20; curl -sSL -m 60 -A "Mozilla/5.0" -o p.html "https://pmc.ncbi.nlm.nih.gov/articles/PMC7344173/"; grep -oE 'https?://[^" ]*g00[5-8][^" ]*' p.html | sort -u | head
```

Result: the fetched text is not kept.

**Agent**

The text is read. Next I'm checking the numbers the file takes from Figures 5 to 8 against the images, and the feedback script it cites.

**Agent calls Bash**

```bash
cd $TMPDIR/f; B=https://cdn.ncbi.nlm.nih.gov/pmc/blobs/39b1/7344173
curl -sS -m 60 -A Mozilla/5.0 -o g5.jpg $B/5eca36ccd317/fnhum-14-00246-g005.jpg; curl -sS -m 60 -A Mozilla/5.0 -o g6.jpg $B/c82b046dbf8b/fnhum-14-00246-g006.jpg; curl -sS -m 60 -A Mozilla/5.0 -o g7.jpg $B/f8340305558c/fnhum-14-00246-g007.jpg; curl -sS -m 60 -A Mozilla/5.0 -o g8.jpg $B/293a0d8c3541/fnhum-14-00246-g008.jpg; file g*.jpg; pwd
curl -sS -m 60 -o proc.m https://raw.githubusercontent.com/arnodelorme/neurofeedbacklab/92e9f350/src/neurofeedback_process.m; curl -sS -m 60 -o setup.m https://raw.githubusercontent.com/arnodelorme/neurofeedbacklab/92e9f350/src/neurofeedback_setup.m; wc proc.m setup.m; grep -niE "fft|theta|freq|hamming|log|asr|filter|ref" proc.m setup.m | head -80
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g7.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g6.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g8.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/f; python3 -c "
from PIL import Image
Image.open('g8.jpg').crop((540,40,734,200)).resize((1164,960),3).save('z.png')"; sed -n 105,125p proc.m; sed -n 170,210p proc.m; grep -n "4–7\|3–7" paper/*.txt | cut -c1-20; tail -5 claims/adams-2017.yaml | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls $TMPDIR/f; python3 -c "
from scipy import stats as s
print(2*s.t.sf(2.42,6),2*s.t.sf(.99,6),2*s.t.sf((.85*6/.15)**.5,6), s.f.sf(8.6,1,242), s.f.sf(3.74,1,242))"
```

```
Exit code 1
a.html
g5.jpg
g6.jpg
g7.jpg
g8.jpg
j.xml
p.html
proc.m
setup.m
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy import stats as s
ModuleNotFoundError: No module named 'scipy'
```

**Agent**

The figure values and the script details in the file hold up. I'm now correcting what the paper contradicts or leaves out, including a headline finding that has no claim.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/brandmeyer-2020.yaml'
t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
r('''#    1 s windows with 75% overlap, 256 Hz, 0.5 Hz high-pass, average reference of the 8 channels, ASR
#    calibrated on the day's start baseline, Hamming taper, FFT, squared amplitude at 4, 5 and 6 Hz, log,
#    then mean over the three. Averaged over each block. The 2017 script''','''#    1 s windows with 75% overlap, 256 Hz, 0.5 Hz high-pass (minimum-phase FIR), average reference of the
#    8 channels, ASR calibrated on the day's start baseline (variance cutoff 5, blocks of 10 samples,
#    500 ms windows, 330 ms overlap), Hamming taper, FFT, squared amplitude at 4, 5 and 6 Hz, log
#    (10*log10, the dB of Results, paragraph 1), then mean over the three. Averaged over each block. The
#    online ASR state was not carried between chunks; the paper restored continuity offline by means it
#    does not describe. The Discussion gives the feedback band as 4-7 Hz, against the Methods. The 2017 script''')
r('''#    groups, on subject means. What the error bars show (SE or confidence interval) is not stated.
''','''#    groups, on subject means. What the error bars show (SE or confidence interval) is not stated.
#    The printed p-values do not fit (a) with one error term. The after-training group difference (about
#    0.012) has p = .04 while the larger change of the neurofeedback group (about 0.021) has p = .07.
''')
r('''#    (ii) linear power.
#
# Planned but not reported. The Methods describe repeated-measures ANOVAs of training amplitude and
# resting EEG, per-subject slopes compared by a one-tailed t-test, and a within-session block ANOVA.
# The Results give none of them, so they have no claim. The''','''#    (ii) linear power. The paper's theta measure is log power (M4), so (i) is the better supported.
#
# Planned but not reported. The Methods describe repeated-measures ANOVAs of training amplitude and
# resting EEG, per-subject slopes compared by a one-tailed t-test, and a within-session block ANOVA.
# The Results give none of them. Those on resting EEG and on blocks have no claim; the two that compare
# the groups' training courses serve as the test of training-theta-increase-vs-sham, a finding the
# Discussion states without a test. The''')
r('''  statement: Frontal midline theta power differed significantly between sessions, which in this
    paragraph are the six training blocks of a day.
''','''  statement: Frontal midline theta power differed significantly between sessions.
''')
r('''- id: fig5a-nf-theta-rises-over-days
''','''- id: training-theta-increase-vs-sham
  statement: Frontal midline theta activity increased significantly across training sessions 1 to 8 in the
    neurofeedback group as compared with the sham group.
  source: Discussion, paragraph 1
  quote: Participants in the neurofeedback group showed a significant increase in FMθ activity across
    sessions 1–8 as compared to active controls.
  criterion: The Results give no test of this comparison, only a correlation within each group (Figure 5A).
    The tests are those the Methods plan (Statistical Analyses, Training Effects on Frequency
    Amplitudes). Theta at Fz (M4) averaged over the six blocks of each day, as change from day 1 per
    participant (O9). Readings are (a) a regression line per participant over days 1 to 8, slopes compared
    by a one-tailed independent-samples t-test, neurofeedback above sham; (b) the group by session
    interaction of a repeated-measures ANOVA with session (1 to 8) and group, Greenhouse-Geisser corrected
    when sphericity is violated. Reproduced when one reading has p < 0.05 and the mean slope is positive in
    the neurofeedback group and larger than in the sham group.
- id: fig5a-nf-theta-rises-over-days
''')
r('''    fig5a-nf-theta-rises-over-days in the sham group, on percent change from day 1 (the legend's measure).
    Reproduced''','''    fig5a-nf-theta-rises-over-days in the sham group, on percent change from day 1 (the legend's measure)
    of log power (the paper's theta measure, M4). That the percentage is of log and not of linear power is
    an assumption (O9). Reproduced''')
r('''Under (a) within the group of 12 the count cannot be 3,
    as at most one of 12 values can lie 3 SD from their own mean.''','''Under (a) the count cannot be 3, as at most one of
    12 values, or two of the 24 of both groups, can lie 3 SD from their own mean.''')
r('''  criterion: The 64-channel training recordings of days 1 and 8, blocks concatenated, 256 Hz, electrodes
''','''  criterion: The 64-channel training recordings of days 1 and 8, blocks concatenated, filtered and cleaned
    as online (M4, "All neurofeedback data were filtered and pre-processed online"), 256 Hz, electrodes
''')
r('''    interaction of group with session, condition or response type, so accuracy did not change differently
    in the two groups.
''','''    interaction of group with session, condition or response type.
''')
t=t.rstrip('\n')+'''
checks:
- date: 2027-01-01
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the images of Figures 5 to 8 (PubMed Central), the Table 1 footnote (Europe
    PMC) and the 2017 feedback script. The four p-values the checker does not find (.004, .04, .07, .03) are
    printed in the image of Figure 7 and are recorded correctly.
  - training-theta-increase-vs-sham. Added. The Discussion (paragraph 1) states a significant increase across
    sessions 1 to 8 as compared to active controls, a main finding that had no claim. Its criterion uses the
    slope t-test and the ANOVA of the Methods. The header's note on planned tests was changed to match.
  - training-theta-session-difference, statement. It fixed "sessions" as the six blocks of a day, while the
    criterion accepts blocks or days. The quoted sentence does not say which, so the gloss was removed.
  - fig5a-sham-no-theta-trend, criterion, and header O9. Percent change was not said to be of log or of linear
    power, which left the deciding test open. Log power, the theta measure of the Methods, now decides, as an
    assumption.
  - nonresponders-quarter, criterion. The note that reading (a) cannot give 3 covered the group of 12 only. It
    holds for all 24 participants too.
  - fig6-nf-spectra-pre-post, criterion. Added the online filtering and cleaning that Neurofeedback Offline
    Data Processing says all neurofeedback data had.
  - table1-nback-correct-no-group-effect, statement. Removed "so accuracy did not change differently in the
    two groups", a conclusion the paper does not draw.
  - Header M4. Added the filter type, the ASR parameters, the scale of the log (dB, Results, paragraph 1), the
    offline repair of the ASR discontinuities, and the 4-7 Hz band the Discussion gives.
  - Header O3. Added that the p-values printed in Figure 7 do not fit contrasts with one error term.
  - Not settled, fig7-nback-rt-means. The test behind the p-values of Figure 7 is not named, and under O3 (a)
    all four may be impossible to match at once.
  - Not settled, training-theta-increase-vs-sham. The paper reports no statistic for it, and whether the
    authors meant a direct comparison or the two correlations of Figure 5A is not clear.
  - Not settled, nonresponders-quarter. The text (total power) and the legend of Figure 5 (daily scores) give
    different rules, and the rule of the text cannot give three participants.
  - Not settled, fig8-nf-gamma-increase-2back. The electrodes are read off a small map, and the epochs,
    spectral estimate and permutation statistic are not given in the paper.
  - Not settled, the training claims. The Data Availability Statement points to ds001787, not ds004350, and
    no public source of the training recordings is known from the paper.
'''
open(p,'w',encoding='utf8').write(t)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/brandmeyer-2020.yaml paper/*.txt; grep -niE "rather|—" claims/brandmeyer-2020.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/brandmeyer-2020.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']])"; git status --short claims; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `brandmeyer-2020` is ready for an attempt (`ready: true`). I made seven corrections, including one added claim, and left five points open.

**Checker result:** `claims/brandmeyer-2020.yaml: 23 claims, 21 quotes, 23 statistical values, 4 problems`

The four problems are the p-values of `fig7-nback-rt-means` (.004, .04, .07, .03). They are printed only in the image of Figure 7, and I confirmed them there. All quotes pass. I also checked the file against Figures 5 to 8 and the 2017 feedback script.

**Changes by claim**
- **`training-theta-increase-vs-sham` (added):** the Discussion says theta rose over sessions 1 to 8 compared with controls, and no claim covered this. Its criterion uses the slope t-test and the ANOVA planned in the Methods.
- **`training-theta-session-difference`:** the statement fixed "sessions" as the six blocks of a day, while the criterion also accepts days. I removed that gloss.
- **`fig5a-sham-no-theta-trend`:** percent change is now said to be of log power, marked as an assumption. Before, the deciding test was open.
- **`nonresponders-quarter`:** the note that the "total power" rule cannot give three participants now covers all 24 participants, not only the group of 12.
- **`fig6-nf-spectra-pre-post`:** I added the online filtering and cleaning step from the Methods.
- **`table1-nback-correct-no-group-effect`:** I removed a conclusion about accuracy that the paper does not draw.
- **Header:** the theta measure now has its filter type, artifact-rejection settings and dB scale. It also notes that the Discussion gives a different band (4-7 Hz), and that the Figure 7 p-values do not fit contrasts with a single error term.

**Still open**
- **Figure 7:** the test behind the p-values is not named. With one shared error term, all four may be impossible to match at once.
- **Added claim:** the paper reports no statistic for it, and may mean only the two correlations of Figure 5A.
- **Non-responders:** the text and the Figure 5 legend give different rules.
- **Figure 8:** the electrodes are read off a small map. The epochs, spectral estimate and permutation statistic are not given.
- **Training data:** the paper points to ds001787, not ds004350, and no public source for the training recordings is known. The training claims may turn out to be blocked.

## End of run

18 turns, 2 minutes, $1.04 at API prices, result: success.
