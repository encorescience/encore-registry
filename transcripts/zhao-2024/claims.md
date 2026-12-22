# zhao-2024 · claims · run 51017911820

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json; head -30 paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000
```

```
## Reader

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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '17,75p' paper/*.txt | fold -s -w 1500 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers/datasets/ | grep -i zhao; cat papers/datasets/zhao-2024.yaml 2>/dev/null; sed -n '17,75p' paper/*.txt | fold -s -w 1500 | tail -c +29001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '76,244p' paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '76,244p' paper/*.txt | tail -c +29001 | head -c 29000; grep -n -i "supplement\|github\|code avail\|zenodo\|dryad" paper/*.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p web; for u in "https://www.nature.com/articles/s42003-024-06531-9" "https://www.nature.com/articles/s42003-024-06651-2" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11263694/fullTextXML" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m"; do f=web/$(echo $u|md5sum|cut -c1-6); echo "$u $f $(curl -sL -m 60 -w '%{http_code} %{size_download}' -o $f "$u")"; done
for f in web/*; do echo "== $f"; python3 -I - $f <<'E'
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)
t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
print(len(t))
for m in re.finditer(r'(?i)github|zenodo|data availab|code availab|correction to|dryad|supplementary (data|fig|mat)',t): print('..',t[max(0,m.start()-100):m.end()+350])
E
done | cut -c1-600 | head -90
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.nature.com/articles/s42003-024-06651-2",
 "prompt": "Return the full text of this correction verbatim."
}
```

```
https://www.nature.com/articles/s42003-024-06531-9 web/f93e40 200 525043
https://www.nature.com/articles/s42003-024-06651-2 web/d8d5ef 200 206378
https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11263694/fullTextXML web/8c70bc 200 172439
https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m web/723f34 200 11649
== web/723f34
11629
.. {"_links":{"self":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m"},"stash:versions":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/versions"},"stash:version":{"href":"/api/v2/versions/281305"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relatio
.. tasets/doi%3A10.5061%2Fdryad.sxksn039m"},"stash:versions":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/versions"},"stash:version":{"href":"/api/v2/versions/281305"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.sxksn039m"
.. sion":{"href":"/api/v2/versions/281305"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.sxksn039m","id":126768,"storageSize":505212,"relatedPublicationISSN":"2399-3642","title":"Mediodorsal thalamus and ventral pallidum contribute to s
.. pi/v2/datasets/doi%3A10.5061%2Fdryad.sxksn039m/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.sxksn039m","id":126768,"storageSize":505212,"relatedPublicationISSN":
[... 19 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/web; python3 -I -c "
import json,re,html
d=json.load(open('723f34'))
print(html.unescape(re.sub('<[^>]+>',' ',str(d.get('abstract')))));print(html.unescape(re.sub('<[^>]+>',' ',str(d.get('methods')))));print(d.get('usageNotes'),d['keywords'])
t=open('f93e40',errors='replace').read()
print(set(re.findall(r'[^\"]*MOESM[^\"]*',t)))
print(set(re.findall(r'//media.springernature.com/[^\" ]*Fig\d_HTML[^\" ?]*',t)))"
for i in 2 3 4 5 6 7; do curl -sL -m 60 -A "Mozilla/5.0" -o fig$i.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs42003-024-06531-9/MediaObjects/42003_2024_6531_Fig${i}_HTML.png"; file fig$i.png; done; pwd
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/web; curl -sL -m 60 -A "Mozilla/5.0" -o rs.pdf "https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-024-06531-9/MediaObjects/42003_2024_6531_MOESM1_ESM.pdf"; file rs.pdf; pdftotext -layout rs.pdf - | grep -v '^\s*$' | cut -c1-260 | head -150
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/fig2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/fig3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/fig4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/fig5.png"
}
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/fig6.png"
}
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/fig7.png"
}
```

Result: no output.

**Agent**

The Reporting Summary still needs reading, since it may state code availability.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/web/rs.pdf"
}
```

```
PDF file read: /tmp/claude-1001/web/rs.pdf (1.3MB)
```

**Agent calls Bash**

```bash
python3 -c "import pypdf" ; python3 -c "import fitz"; which mutool qpdf gs; ls claims | xargs -I{} grep -l "archive: dryad" claims/{} | head; head -60 claims/bellvila-2026.yaml; python3 - <<'E'
import re,html
t=open('/tmp/claude-1001/web/f93e40',errors='replace').read()
print(set(re.findall(r'<h[23][^>]*>([^<]*)</h',t)))
i=t.find('Data availability');print(i)
E
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
grep: claims/churchland-2010: Is a directory
grep: claims/fujimoto-2026: Is a directory
grep: claims/fujisawa-2008: Is a directory
grep: claims/gao-2025: Is a directory
grep: claims/gillon-2023: Is a directory
grep: claims/girardeau-2017: Is a directory
grep: claims/grosmark-2016: Is a directory
grep: claims/kauvar-2025: Is a directory
grep: claims/kim-2023: Is a directory
grep: claims/li-2015: Is a directory
grep: claims/li-2016: Is a directory
grep: claims/liu-2026: Is a directory
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/zhao-2024.yaml <<'EOF'
# Claims for Zhao et al. (2024), "Mediodorsal thalamus and ventral pallidum contribute to
# subcortical regulation of the default mode network", Communications Biology,
# doi:10.1038/s42003-024-06531-9.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md. No data or files of the dataset were
# looked at, only its title and description on the archive.
#
# Text read: the version of record as served by Europe PMC (PMC11263694, open access JATS), main
# text with Methods, figure legends and Tables 1 and 2. There is no PDF under paper/, so Figures 2
# to 7 were viewed as images on the publisher's page, for axes, marked pairs and panel labels. The
# only supplementary file is the Reporting Summary (MOESM1), also read there. The Correction of
# 8 August 2024 (doi:10.1038/s42003-024-06651-2) adds a grant number and changes no result.
#
# Code: none. The paper links no code; the Reporting Summary says only that all data were analysed
# with Matlab R2021b, and that the data are at doi:10.5061/dryad.sxksn039m. The one toolbox named
# with a role in the Granger analysis is MVGC, and in the circular statistics CircStat.
#
# Data the paper used. Three adult tree shrews (T. belangeri), numbered 1777, 1795 and 2172 in the
# figures, recorded in a 3 m3 home cage for 5 to 6 h per session; 15 sessions in all. (The
# Reporting Summary prints "N=4 (1 males;2 females)"; the paper says three animals throughout.)
#  - LFP from ventral pallidum (VP), anterior cingulate cortex (AC), mediodorsal thalamus (MD) and
#    primary visual cortex (V1), and a 3-d accelerometer (ACL), all digitised at 400 Hz with no
#    further filtering. V1 is available for two animals only (1777 and 2172 in Fig. 4b), 9 sessions.
#  - Video from one ceiling camera, downsampled to 2 fps; nose and neck positions and likelihoods
#    from DeepLabCut (DLC). DLC speed is the difference between nose positions on subsequent frames.
#  - Manual behaviour labels of the HMM epochs for five sessions from the three animals: curled-up
#    sleeping posture; quiet awake, eating/drinking, grooming, in or near nest box (the DMN set);
#    locomotion and exploration (the active set); some epochs are unclassified (Fig. 3a, c, d).
#
# Pipeline used by the criteria, with what the paper fixes and what it leaves open:
#  - States. Three-state hidden Markov model (HMM) per session with four output symbols (ACL/DLC
#    High/High, High/Low, Low/High, Low/Low), thresholds at each signal's median over the session,
#    maximum likelihood parameters, Viterbi state sequence (Methods, Hidden Markov model). State 1
#    is the one that emits mostly Lo/Lo (sleeping posture), state 2 mostly Hi/Lo (DMN), state 3
#    Hi/Hi and Lo/Hi (locomotion/exploration) (Results, Fig. 2b). In a symbol ACL comes first.
#  - OPEN, HMM-step: the time step of the HMM is not given. Readings: (a) 0.5 s, the video frame
#    interval (2 fps) and the LFP epoch length; (b) a longer bin of about 7 s, which the printed
#    numbers imply, since a dwell time of 398, 47 and 72 s with same-state probabilities of about
#    0.98, 0.85 and 0.90 (Fig. 2a) gives a step of 6 to 8 s if dwell time is step/(1 - p).
#  - OPEN, ACL-signal: how the three accelerometer axes become one signal, and how it is brought to
#    the HMM step, are not given. The text calls it information about "high-speed head motion
#    including vibrations". Readings: (a) the norm of the sample-to-sample change of the three
#    axes, averaged in each step; (b) the standard deviation in each step of the norm of the axes.
#  - OPEN, DLC-low-likelihood: whether frames with a low likelihood were dropped or interpolated is
#    not given. Readings: (a) all frames used as they are; (b) low-likelihood frames interpolated.
#  - Where the dataset holds the paper's own state sequence, sensor signals or labels, those are
#    the paper's choice and are used in place of the open readings.
#  - Band power. LFP cut into 0.5-s epochs, power spectrum by FFT, band power the mean of the
#    spectrum over 40-60 Hz (gamma) or 60-150 Hz (high gamma) (Methods, Preprocessing and spectral
#    analysis); delta is 0.5-4 Hz (Results). Figures 4 and 6 plot power in dB/Hz.
#  - OPEN, dB-order: where the logarithm is taken. Readings: (a) spectra averaged over the epochs
#    of a state, band mean taken, then converted to dB; (b) the spectrum in dB is averaged.
#  - OPEN, t-test-pairing: the "t tests" of Fig. 4 are not said to be paired. Readings: (a) paired
#    over sessions, which the scatter plots and the per-session differences of Fig. 4c and 4e
#    support and the text names for Fig. 5c; (b) two-sample. All tests are two-sided (Matlab's
#    default; no tail is stated).
#  - The taper of the FFT and the DFT length are not given and are plotting-level choices; a plain
#    FFT of each 0.5-s epoch is the standard choice. At 0.5 s the resolution is 2 Hz, so delta
#    rests on two bins (2 and 4 Hz), with 0 Hz outside the band.
#
# Inconsistencies in the paper that matter for a claim: the panel letters of the Fig. 7 legend (b
# polar example, c to e vectors) differ from the image (e polar example, b to d vectors); this file
# uses the legend's letters. In the image of Fig. 4f the thick arrow labelled 0.042 between AC and
# VP points at VP, while the text and Fig. 4g have VP to AC as the stronger direction.
schema_version: 2
paper: doi:10.1038/s42003-024-06531-9
claims:
- id: fig1bc-relabelling-likelihood
  statement: Labelling 50 more frames and retraining the network raises the DeepLabCut likelihood
    of both the nose and the neck, over frames and over video segments.
  source: Results, paragraph 1; Figure 1b and 1c
  quote: The mean likelihood of both body parts significantly increased after additional labelling
  statistics:
  - about: nose, over frames (Fig. 1b)
    test: Wilcoxon signed-rank test
    p: 3.7e-10
    n: 28,800 frames from 12 video segments, 2400 frames each
  - about: neck, over frames (Fig. 1b)
    test: Wilcoxon signed-rank test
    p: 1.1e-40
    n: 28,800 frames from 12 video segments, 2400 frames each
  - about: nose, over segments (Fig. 1c)
    test: Wilcoxon signed-rank test
    p: 0.0093
    n: 12 video segments
  - about: neck, over segments (Fig. 1c)
    test: Wilcoxon signed-rank test
    p: 0.0024
    n: 12 video segments
  criterion: >-
    Likelihoods before and after relabelling are paired by frame (Fig. 1b) and, as segment means, by
    20-min segment (Fig. 1c), and compared with a Wilcoxon signed-rank test for nose and neck
    (Results, paragraph 1; Methods, Statistical analyses). Reproduced when the mean likelihood is
    higher after relabelling and P < 0.01 in all four tests; partially reproduced when that holds
    for one body part or for one of the two units only. That the segment value is the mean over the
    segment's frames is not stated and is the reading taken from "mean likelihood".
- id: tables12-example-hmm
  statement: In the example session the HMM has high same-state probabilities (0.98, 0.87 and 0.90
    for states 1, 2 and 3), and its states emit mostly Lo/Lo (state 1), mostly Hi/Lo (state 2), and
    Hi/Hi with Lo/Hi (state 3).
  source: Tables 1 and 2; Results, paragraph on Fig. 1f and 1g
  quote: The HMM parameters for this example session are summarised in Tables 1 and 2
  expected:
  - quantity: transition probability, state 1 to state 1
    value: 0.98
    tolerance: 0.098
  - quantity: transition probability, state 2 to state 2
    value: 0.87
    tolerance: 0.087
  - quantity: transition probability, state 2 to state 3
    value: 0.12
    tolerance: 0.012
  - quantity: transition probability, state 3 to state 3
    value: 0.90
    tolerance: 0.09
  - quantity: output probability, state 1 emits Lo/Lo
    value: 0.98
    tolerance: 0.098
  - quantity: output probability, state 2 emits Hi/Hi
    value: 0.21
    tolerance: 0.021
  - quantity: output probability, state 2 emits Hi/Lo
    value: 0.78
    tolerance: 0.078
  - quantity: output probability, state 3 emits Hi/Hi
    value: 0.59
    tolerance: 0.059
  - quantity: output probability, state 3 emits Lo/Hi
    value: 0.29
    tolerance: 0.029
  criterion: >-
    HMM as in the Methods (three states, four symbols, median thresholds, maximum likelihood), under
    the readings HMM-step, ACL-signal and DLC-low-likelihood of the opening comment. The paper does
    not say which session is the example. Reproduced when, under one reading, one session matches
    all nine expected values within tolerance; partially reproduced when the best session matches at
    least six. Table entries below 0.1 are reported, not judged, as 10% of them is below the
    rounding of the tables.
- id: fig2a-same-state-highest
  statement: Across sessions, each HMM state is most likely to be followed by itself, with the
    maximum, 0.98, for state 1.
  source: Results, paragraph on Fig. 2; Figure 2a
  quote: the probability for remaining in the same state was highest for all states (one-way ANOVA, n
    = 15 sessions, P < 0.05). The maximum probability 0.98 was seen for the 1 → 1 transition
  statistics:
  - test: one-way ANOVA
    p: 0.05
    p_relation: "<"
    n: 15 sessions
  expected:
    quantity: mean transition probability, state 1 to state 1
    value: 0.98
    tolerance: 0.098
  criterion: >-
    Transition probabilities of the HMM fitted per session (Methods, Hidden Markov model; readings
    HMM-step, ACL-signal and DLC-low-likelihood). The paper does not say which groups enter the
    one-way ANOVA. Readings: (a) for each starting state, its three transition probabilities as
    groups; (b) all nine transitions as groups, followed by pairwise comparisons. The post hoc test
    is not named; Tukey's test, the default of Matlab's multcompare, is the standard choice.
    Reproduced when, for every starting state, the same-state probability is highest and differs
    from the other two at P < 0.05, and the 1 to 1 mean is within tolerance and the largest of all.
    Because each state's probabilities depend on the step, the HMM-step readings are both shown.
- id: fig2a-states23-less-persistent
  statement: States 2 and 3 have lower same-state probabilities than state 1.
  source: Results, paragraph on Fig. 2; Figure 2a
  quote: States 2 and 3 tended to have lower same state probabilities (one-way ANOVA, n = 15 sessions,
    P < 0.05)
  statistics:
  - test: one-way ANOVA
    p: 0.05
    p_relation: "<"
    n: 15 sessions
  criterion: >-
    One-way ANOVA over sessions (Results) on the same-state probabilities of the three states, from
    the HMM of the Methods under the open readings of the opening comment, with Tukey's test for the
    pairs as the standard choice, since none is named. Reproduced when the ANOVA has P < 0.05 and
    both state 2 and state 3 are below state 1 at P < 0.05; partially reproduced when only one is.
- id: fig2-dwell-times
  statement: The mean dwell time is about 398 s in state 1, 47 s in state 2 and 72 s in state 3.
  source: Results, paragraph on Fig. 2
  quote: yielding a mean dwell time for state 1 of 398 ± 31 s for the curled-up posture state ... with
    mean dwell times of 47 ± 6 s and 72 ± 5 s, respectively
  expected:
  - quantity: mean dwell time, state 1
    value: 398
    tolerance: 31
    unit: s
  - quantity: mean dwell time, state 2
    value: 47
    tolerance: 6
    unit: s
  - quantity: mean dwell time, state 3
    value: 72
    tolerance: 5
    unit: s
  criterion: >-
    Tolerances are the paper's printed spreads (SEM in the legend of Fig. 2, not restated for these
    numbers). How dwell time is obtained is not given. Readings: (a) from the transition matrix,
    step/(1 - same-state probability), which "yielding" suggests; (b) the mean length of the runs of
    a state in the Viterbi sequence. Each is the mean over the 15 sessions of the session's value,
    under the readings HMM-step, ACL-signal and DLC-low-likelihood. Reproduced when all three values
    are within tolerance under one reading; partially reproduced when the order (state 1 longest,
    state 2 shortest) holds and at least one value is within tolerance.
- id: fig2a-2to3-over-3to2
  statement: Transitions from state 2 (DMN) to state 3 (exploration) are more probable than those
    from state 3 to state 2.
  source: Results, paragraph on Fig. 2; Figure 2a
  quote: State 2 → 3 transitions were more probable than 3 → 2 transitions (one-way ANOVA, n = 15
    sessions, P < 0.05)
  statistics:
  - test: one-way ANOVA
    p: 0.05
    p_relation: "<"
    n: 15 sessions
  criterion: >-
    Per-session transition probabilities from the HMM of the Methods, under the open readings of the
    opening comment. The groups of the one-way ANOVA are not given. Readings: (a) the two
    transitions alone; (b) all nine transitions, with Tukey's test (standard choice, none is named)
    for this pair. Reproduced when the mean 2 to 3 probability exceeds the mean 3 to 2 probability
    at P < 0.05.
- id: fig2b-output-symbols
  statement: State 1 emits almost only Lo/Lo. State 2 emits mainly Hi/Lo (0.74), a symbol nearly
    unique to it, and some Hi/Hi. State 3 emits Hi/Hi together with Lo/Hi, which is nearly unique to
    state 3.
  source: Results, paragraph on Fig. 2; Figure 2b
  quote: state 1 was almost exclusively associated with the Lo/Lo output symbol ... State 2 was also
    associated with the Hi/Lo output symbol (0.74 ± 0.04) that tended also to be unique to this
    state, with some occurrence also of the Hi/Hi symbol. This symbol was indeed shared with state 3,
    where it co-occurred with symbol Lo/Hi that tended to be specific to this state
  expected:
    quantity: mean output probability, state 2 emits Hi/Lo
    value: 0.74
    tolerance: 0.074
  criterion: >-
    Mean over sessions of the output probabilities of the HMM (Methods), under the open readings of
    the opening comment. The tolerance is 10%, wider than the printed SEM of 0.04. No test is
    reported, so the pattern is judged on the means. Reproduced when the Hi/Lo value is within
    tolerance, Lo/Lo is the largest output of state 1, Hi/Lo is larger in state 2 than in states 1
    and 3, Hi/Hi is the second output of state 2 and the first or second of state 3, and Lo/Hi is
    larger in state 3 than in states 1 and 2. Partially reproduced when the pattern holds but the
    value does not.
- id: fig2b-animal-1777-lohi
  statement: In state 3, animal 1777 emits the Lo/Hi symbol more often than the other two animals.
  source: Results, paragraph on Fig. 2; Figure 2b
  quote: in animal 1777 the state-specific symbol Lo/Hi occurred significantly more frequently than
    the other two animals
  criterion: >-
    Per-session Lo/Hi output probability of state 3, grouped by animal, from the HMM of the Methods
    under the open readings of the opening comment. The paper calls the difference significant and
    names no test or P value. Readings: (a) one-way ANOVA over the three animals, the test it uses
    for the other comparisons of Fig. 2, with Tukey's test for the pairs; (b) a two-sample t test of
    1777 against the sessions of the other two animals (Methods, t test or ANOVA by group number).
    Reproduced when the mean of 1777 is the highest and the difference has P < 0.05.
- id: fig3bcd-example-overlap
  statement: In the example session the HMM states match the manually scored behaviours. 95% of
    state 1 is sleeping posture, 86% of state 2 is DMN-associated behaviour and 84% of state 3 is
    locomotion or exploration.
  source: Results, paragraph on Fig. 3; Figure 3b to 3d
  quote: we found that in 95% of HMM state 1 time periods tree shrews were in curled-up sleeping
    posture, 86% of HMM 2 segments were DMN-associated activities, and 84% of HMM 3 consisted of
    locomotion and exploration
  expected:
  - quantity: share of HMM state 1 scored as sleeping posture
    value: 95
    tolerance: 9.5
    unit: "%"
  - quantity: share of HMM state 2 scored as DMN-associated behaviour
    value: 86
    tolerance: 8.6
    unit: "%"
  - quantity: share of HMM state 3 scored as locomotion or exploration
    value: 84
    tolerance: 8.4
    unit: "%"
  criterion: >-
    Behavioural sets as in the Results (set 1 sleeping posture; set 2 quiet awake, eating/drinking,
    grooming, nest box; set 3 locomotion and exploration); unclassified epochs count as mismatch, as
    in the pies of Fig. 3c and 3d. The text says both "time periods" and "segments". Readings: (a)
    the share of the state's time; (b) the share of its epochs. The example session is not
    identified beyond Fig. 3a (about 5 h). Reproduced when all three values are within tolerance in
    one manually scored session under one reading; partially reproduced when two are.
- id: fig3e-overlap-five-sessions
  statement: Over five manually scored sessions from three animals, HMM states and behavioural sets
    agree for over 80% of the time, equally for the three states.
  source: Results, paragraph on Fig. 3; Figure 3e
  quote: HMM and behavioural sets corresponded to each other for over 80% of respective time periods
  statistics:
  - about: overlap compared between the three states
    test: one-way ANOVA
    p: 0.5431
    n: 5 datasets
  criterion: >-
    For each scored session and state, the overlap in percent of HMM state and behavioural set.
    Readings of the denominator: (a) the time of the HMM state, as in Fig. 3b to 3d; (b) the time of
    the behavioural set; "respective time periods" allows both. Reproduced when the mean over the
    five sessions exceeds 80% for each of the three states under one reading, and the one-way ANOVA
    over the three states (Results) has P > 0.05. The second part is a claim of absence, judged on
    that ANOVA with sessions as observations. Partially reproduced when only one part holds.
- id: fig3f-time-in-states
  statement: Over 15 sessions the animals spend on average 54% of the time in the sleeping posture
    state, 15% in the DMN state and 30% in the locomotion/exploration state, and the three shares
    differ.
  source: Results, paragraph on Fig. 3; Figure 3f
  quote: 54 ± 3% of time the tree shrews are in the HMM state corresponding to sleeping posture, 15 ±
    2% in the HMM state corresponding DMN activation, and 30 ± 3% in the HMM state corresponding to
    locomotion/exploration
  statistics:
  - test: one-way ANOVA
    p: 1.9e-13
    n: 15 sessions
  expected:
  - quantity: mean share of time in HMM state 1
    value: 54
    tolerance: 5.4
    unit: "%"
  - quantity: mean share of time in HMM state 2
    value: 15
    tolerance: 2
    unit: "%"
  - quantity: mean share of time in HMM state 3
    value: 30
    tolerance: 3
    unit: "%"
  criterion: >-
    Share of each session's time in each Viterbi state (Methods, Hidden Markov model), under the
    open readings of the opening comment, averaged over sessions. Tolerances are the larger of the
    printed SEM (Fig. 3 legend) and 10%. Reproduced when all three means are within tolerance, the
    one-way ANOVA over the states has P < 0.05, and the three pairs differ at P < 0.01, as the lines
    of Fig. 3f mark (post hoc test not named; Tukey's test is the standard choice). Partially
    reproduced when the ANOVA and the order hold but a mean is outside tolerance.
- id: fig3f-animal-1777-less-sleep
  statement: Animal 1777 tends to spend less time in sleeping posture and more in exploration than
    the other two animals.
  source: Results, paragraph on Fig. 3; Figure 3f
  quote: animal 1777 tended to spend less time in sleeping posture and more time in exploration
    behaviours
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    No test is reported ("tended to"), so the direction is judged. Per-animal means over sessions of
    the time shares of Fig. 3f. Reproduced when 1777 has the lowest mean share in state 1 and the
    highest in state 3 of the three animals; partially reproduced when one of the two holds.
- id: fig4a-vp-example-spectrum
  statement: In the example VP recording, power in the gamma (40-60 Hz) and high-gamma (60-150 Hz)
    bands is largest in the DMN state, lower in exploration and lowest in sleep.
  source: Results, paragraph on Fig. 4; Figure 4a
  quote: spectral power in both the gamma (40–60 Hz) and high gamma (60–150 Hz) bands was largest
    during DMN behaviours, attenuated during exploration and strongly attenuated during sleep
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Band power as in the Methods (0.5-s epochs, FFT, mean of the spectrum in the band) per HMM state
    in VP, under the dB-order readings of the opening comment. The example comes from a single
    animal; the filled symbols of Fig. 4b and 4d place it among the sessions of 2172. Reproduced
    when at least one session of 2172 shows DMN above exploration above sleep in both bands and with
    a local maximum of the DMN spectrum between 40 and 60 Hz, as Fig. 4a shows. The number of all
    sessions with this order is reported.
- id: fig4bc-gamma-dmn-sites
  statement: Gamma power (40-60 Hz) is higher during the DMN state than during exploration in VP, AC
    and MD.
  source: Results, paragraph on Fig. 4; Figure 4b and 4c
  quote: the attenuation was indeed significant in VP as well as the other DMN brain areas MD and AC
  statistics:
  - about: VP, DMN against exploration
    test: t test
    p: 1.5e-6
    n: 15 sessions
  - about: AC, DMN against exploration
    test: t test
    p: 0.0011
    n: 15 sessions
  - about: MD, DMN against exploration
    test: t test
    p: 1.6e-5
    n: 15 sessions
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Per session and area, gamma band power (Methods, 0.5-s epochs, FFT, mean over 40-60 Hz) in the
    epochs of HMM states 2 and 3, in dB as in Fig. 4b, under the dB-order readings, compared over
    sessions with a t test under the t-test-pairing readings (opening comment). Reproduced when
    power is higher in the DMN state with P < 0.01 (Results) in all three areas; partially
    reproduced when that holds in one or two.
- id: fig4bc-gamma-v1-no-change
  statement: Gamma power in V1, the control area, does not differ between the DMN state and
    exploration.
  source: Results, paragraph on Fig. 4; Figure 4b and 4c
  quote: but not in V1 (Fig. 4b, c , t tests, P = 0.1967, n = 9 sessions); note that V1 data was
    available for only two animals
  statistics:
  - test: t test
    p: 0.1967
    n: 9 sessions from two animals
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    A claim of absence, judged on the test of fig4bc-gamma-dmn-sites applied to the V1 sessions, a
    t test over sessions. The threshold is the P < 0.01 the Results give for these tests; the result
    at 0.05 is shown as a variant. The paired form is the main test, as the per-session differences
    of Fig. 4c support it; the two-sample form is a variant. Reproduced when the test does not reach
    the threshold, not reproduced when it does. The mean difference in dB is given either way.
- id: fig4de-high-gamma-vp-md
  statement: High-gamma power (60-150 Hz) is higher during the DMN state than during exploration in
    the subcortical areas VP and MD.
  source: Results, paragraph on Fig. 4; Figure 4d and 4e
  quote: Generally similar results were found in the high-gamma band (Fig. 4d, e ), with significant
    attenuation during exploration relative to DMN behaviours observed in VP and MD
  statistics:
  - about: VP, DMN against exploration, as printed in Fig. 4d
    test: t test
    p: 0.01
    p_relation: "<"
  - about: MD, DMN against exploration, as printed in Fig. 4d
    test: t test
    p: 0.01
    p_relation: "<"
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    As fig4bc-gamma-dmn-sites, with the mean of the spectrum over 60-150 Hz (Methods). Reproduced
    when high-gamma power is higher in the DMN state with P < 0.01 in both VP and MD; partially
    reproduced when that holds in one. Whether 50-Hz mains harmonics (100, 150 Hz) were removed is
    not stated; the Methods describe no such step, so none is applied.
- id: fig4de-high-gamma-ac-v1-no-change
  statement: High-gamma power does not differ between the DMN state and exploration in AC and V1.
  source: Results, paragraph on Fig. 4; Figure 4d and 4e
  quote: significant attenuation during exploration relative to DMN behaviours observed in VP and MD,
    but not in V1 or AC
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    A claim of absence, judged on the t test over sessions of fig4de-high-gamma-vp-md at P < 0.01,
    the threshold printed in Fig. 4d (AC and V1 are marked n.s., without P values), in its paired
    form; the 0.05 threshold and the two-sample form are variants. Reproduced when neither AC nor V1
    reaches the threshold, partially reproduced when one does, not reproduced when both do. The mean
    differences in dB are given either way.
- id: fig4f-gc-dmn-over-v1
  statement: During the DMN state, gamma-band Granger causality is larger for the six directions
    among VP, MD and AC than for the six directions between V1 and these sites.
  source: Results, paragraph on Granger causality; Figure 4f
  quote: 6 interactions among DMN-related sites (VP, MD, AC) were overall larger than 6 interactions
    between V1 and the DMN sites
  statistics:
  - test: Wilcoxon test
    p: 0.0039
    n: 9 sessions
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Pairwise conditional Granger causality with the MVGC toolbox on the four LFPs in HMM state 2
    (Methods, Granger causality), model order by AIC up to 20 ms (8 samples at 400 Hz), LWR
    regression. The Methods expand LWR as "locally weighted linear regression"; in the toolbox it is
    the option for the Levinson-Whiggle-Wiggins-Robinson solution, which is used. How the band value
    is formed is open. Readings: (a) spectral causality of the unfiltered LFP averaged over 40-60
    Hz, the toolbox's band-limited measure; (b) time-domain causality of the LFP filtered to 40-60
    Hz. The trials are the 0.5-s epochs of the Methods. The unit of the Wilcoxon test is open.
    Readings: (a) signed-rank over the 9 sessions, each with the mean of its six values per group
    (0.0039 is the smallest two-sided value this test can give with 9 pairs); (b) rank-sum over
    individual values. Reproduced when causality among the DMN sites is larger with P < 0.05.
- id: fig4g-gamma-gc-directions
  statement: Among VP, MD and AC during the DMN state, gamma-band Granger causality differs between
    directions, with MD to AC, MD to VP and VP to AC the elevated ones.
  source: Results, paragraph on Granger causality; Figure 4g, left
  quote: We found that three gamma-band interactions were particularly elevated, namely MD → AC, MD →
    VP and VP → AC
  statistics:
  - test: Kruskal-Wallis test
    p: 1.7e-6
    n: 15 sessions
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Granger causality as in fig4f-gc-dmn-over-v1, with the same band readings, over all 15 sessions.
    V1 is missing in six of them, so the conditioning set is the three DMN sites; conditioning on V1
    where present is a variant. Kruskal-Wallis test over the six directions (Methods). Reproduced
    when P < 0.05 and the three named directions have the three highest means and each differs from
    AC to MD and from AC to VP at P < 0.01, the pairs that the lines of Fig. 4g mark. The post hoc
    test is not named; Matlab's multcompare on the Kruskal-Wallis ranks is the standard choice.
    Partially reproduced when the test is significant and the three directions are the highest, but
    not all six pairs differ.
- id: fig4g-high-gamma-gc-no-difference
  statement: In the high-gamma band, Granger causality among VP, MD and AC during the DMN state does
    not differ between directions.
  source: Results, paragraph on Granger causality; Figure 4g, right
  quote: for the high-gamma band none of the Granger directional influences differed significantly
  statistics:
  - test: Kruskal-Wallis test
    p: 0.4722
    n: 15 sessions
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    A claim of absence, judged on the Kruskal-Wallis test over the six directions and 15 sessions
    (Results; Methods, Granger causality) at P < 0.05, with the causality of fig4g-gamma-gc-directions
    taken over 60-150 Hz. The band measure is spectral causality averaged over the band, with the
    filtered time-domain form as a variant. Reproduced when the test is not significant and not
    reproduced when it is. The means of the six directions are given either way.
- id: discussion-gc-vp-ac-bidirectional
  statement: Gamma-band Granger causality between VP and AC is significant in both directions.
  source: Discussion, paragraph 2; Methods, Granger causality
  quote: we find a significant bi-directional modulation between VP and anterior cingulate (AC) cortex
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    The F test of pairwise conditional Granger causality with a false discovery rate of Q < 0.05
    (Methods, Granger causality), per session in HMM state 2. The F test of the toolbox applies to
    the time-domain causality; whether the authors ran it on the unfiltered or on the gamma-filtered
    LFP is not given, and both are readings. How sessions are combined is not given either; the
    readings are (a) significant in both directions in a majority of the 15 sessions and (b) in all
    of them. The Results report no test for this statement. Reproduced when both directions are
    significant under one reading.
- id: discussion-gc-md-vp-asymmetry
  statement: Gamma-band Granger causality is stronger from MD to VP than from VP to MD.
  source: Discussion, paragraph 2; Figure 4g, left
  quote: an elevated modulation from MD to VP compared to the reverse direction
  depends_on:
  - fig4g-gamma-gc-directions
  criterion: >-
    Uses the values of fig4g-gamma-gc-directions. The paper reports no test for this pair, and the
    lines of Fig. 4g do not mark it, so the direction is judged. Reproduced when the mean over
    sessions is higher for MD to VP than for VP to MD, as the bars of Fig. 4g show. The pair's P
    value in the post hoc comparison and the number of sessions with this order are reported.
- id: fig4h-gc-dmn-over-exploration
  statement: Granger causality among VP, MD and AC, all six directions together, is higher during the
    DMN state than during locomotion/exploration in both the gamma and the high-gamma band.
  source: Results, paragraph on Granger causality; Figure 4h
  quote: in both gamma and high-gamma band, Granger causality values were significantly enhanced
    during DMN behavioural states compared to the locomotion/exploration behavioural state
  statistics:
  - about: gamma band
    test: t test
    p: 0.0034
    n: 90, 6 values from 15 sessions
  - about: high-gamma band
    test: t test
    p: 0.002
    n: 90, 6 values from 15 sessions
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Granger causality as in fig4g-gamma-gc-directions, computed in HMM states 2 and 3, with the six
    values of each of the 15 sessions pooled (n = 90, Results) and compared by a t test (Methods),
    under the t-test-pairing readings (paired by session and direction, or two-sample) and the band
    readings of fig4f-gc-dmn-over-v1. Reproduced when the DMN values are higher with P < 0.01
    (Results) in both bands; partially reproduced when that holds in one. A test on session means is
    shown as a variant, as the 90 values are not independent.
- id: fig5ab-vp-example-behaviours
  statement: In an example scored session, VP gamma amplitude is lowest in sleeping posture and higher
    in the DMN-related behaviours than in locomotion and exploration.
  source: Results, paragraph on Fig. 5; Figure 5a and 5b
  quote: gamma amplitude tended to be low during sleep posture and appeared elevated during DMN-related
    behaviours; a tendency that was confirmed by examining mean gamma amplitude across all
    occurrences of the respective behaviour
  criterion: >-
    Mean VP gamma amplitude (40-60 Hz) of each manually labelled epoch, averaged over the epochs of
    each behaviour (Fig. 5b). The measure in microvolts is not defined. Readings: (a) the amplitude
    of the Hilbert transform of the 40-60 Hz Butterworth-filtered LFP, the paper's gamma amplitude
    in Methods, Cross-frequency coupling; (b) the square root of the FFT band power of the Methods.
    No test is reported and the session is not identified beyond the epoch counts of Fig. 5b (7
    sleep, 47 quiet awake, 40 eating and drinking, 41 grooming, 9 nest box, 65 locomotion, 42
    exploring). Reproduced when, in the session with these counts, or in at least one scored session
    if none has them, sleeping posture has the lowest mean and all four DMN behaviours exceed both
    active ones.
- id: fig5c-gamma-quiet-eating-nest
  statement: Over five scored sessions, VP gamma amplitude is higher during quiet wakefulness,
    eating/drinking and nest-box proximity than during active behaviour (locomotion and exploration).
  source: Results, paragraph on Fig. 5; Figure 5c
  quote: gamma activation was significantly elevated for quiet wakefulness, eating/drinking, and
    nest-box proximity
  statistics:
  - about: quiet wakefulness against active states
    test: paired t test
    p: 0.001
    n: 5 datasets
  - about: eating/drinking against active states
    test: paired t test
    p: 1.5e-4
    n: 5 datasets
  - about: nest box against active states
    test: paired t test
    p: 0.0127
    n: 5 datasets
  criterion: >-
    Per scored session, the mean VP gamma amplitude over the epochs of each behaviour and over the
    active epochs (locomotion and exploration, Fig. 5c legend), with the amplitude readings of
    fig5ab-vp-example-behaviours, compared by a paired t test over the five sessions (Results).
    Whether epochs weigh equally or by duration is not given; the readings are (a) the mean over
    epochs, as in Fig. 5b, and (b) the mean over time. Reproduced when all three behaviours are
    higher with P < 0.05; partially reproduced when one or two are.
- id: fig5c-gamma-grooming-no-change
  statement: VP gamma amplitude during grooming does not differ from that during active behaviour.
  source: Results, paragraph on Fig. 5; Figure 5c
  quote: but not for periods of grooming (paired t test, P = 0.5770)
  statistics:
  - test: paired t test
    p: 0.577
    n: 5 datasets
  criterion: >-
    A claim of absence, judged on the paper's paired t test over the five scored sessions at P <
    0.05 (Results), on the values of fig5c-gamma-quiet-eating-nest, with the Hilbert amplitude
    averaged over epochs; the other readings listed there are variants. Reproduced when the test is
    not significant and not reproduced when it is. The mean difference is given either way.
- id: fig6bc-delta-sleep
  statement: Delta power (0.5-4 Hz) is higher during sleeping posture than during the DMN and
    exploration states in all four areas, with the largest effect in AC.
  source: Results, paragraph on Fig. 6; Figure 6a to 6c
  quote: enhanced delta power during sleeping posture ... The effects were largest in the AC cortex,
    but also evident in V1 and the subcortical regions
  statistics:
  - about: sleeping posture against active states in each of VP, AC, MD and V1, as printed in Fig. 6b
    p: 0.01
    p_relation: "<"
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Per session and area, delta power as the mean of the spectrum over 0.5-4 Hz of the 0.5-s epochs
    (Methods, with the band from the Results), in dB, for HMM states 1, 2 and 3, under the dB-order
    readings. Fig. 6b prints P < 0.01 in each area and names no test; the Methods apply t tests to
    two groups, so a t test over sessions is used under the t-test-pairing readings. What "active"
    pools is open. Readings: (a) the DMN and exploration values as separate points, as Fig. 6b draws
    them; (b) each active state tested on its own. Reproduced when delta is higher in sleeping
    posture with P < 0.01 in all four areas and AC has the largest mean difference from both active
    states (Fig. 6c); partially reproduced when AC is largest but fewer areas are significant.
    Spectra from longer windows are a variant, as 0.5 s barely resolves this band.
- id: fig6de-delta-bimodal
  statement: In an example session only part of the sleeping-posture epochs have high delta amplitude,
    and the distribution of delta amplitude is bimodal (Warren-Sarle coefficient 0.83).
  source: Results, paragraph on Fig. 6; Figure 6d and 6e
  quote: A Warren–Sarle test of bimodality showed that delta amplitude distribution was indeed bimodal
    for this example dataset
  expected:
    quantity: Warren-Sarle bimodality coefficient
    value: 0.83
    tolerance: 0.083
  criterion: >-
    Mean delta amplitude per manually labelled epoch in one session. The area is not named in the
    Results; the Discussion says "Examining AC delta in more detail", so AC is used. The amplitude
    has the readings of fig5ab-vp-example-behaviours, in 0.5-4 Hz. The distribution tested is given
    in two ways. Readings: (a) sleeping-posture epochs only (Fig. 6 legend; Methods, Statistical
    analyses); (b) all epochs, as the Results sentence says and the histogram of Fig. 6e shows. The
    coefficient is (skewness squared + 1) over kurtosis; whether the small-sample correction was
    used is not given, and both forms are readings. The paper gives no cut-off; 5/9, the value for a
    uniform distribution, is the standard one. The session is not identified (about 104 epochs in
    Fig. 6d). Reproduced when one scored session gives a coefficient within tolerance under one
    reading; partially reproduced when the coefficient is above 5/9 but outside tolerance.
- id: fig6f-high-delta-in-sleep-posture
  statement: Across the scored datasets, the animal is in sleeping posture in over 80% of the epochs
    with high delta activity.
  source: Results, paragraph on Fig. 6; Figure 6f
  quote: across datasets the tree shrew was in sleeping posture in over 80% of epochs where high delta
    activity occurred (Fig. 6f , threshold of high delta activity defined by Min + (Max-Min)/2)
  criterion: >-
    Per scored session, epochs whose delta amplitude (as in fig6de-delta-bimodal, in AC) exceeds Min
    + (Max-Min)/2 over the session's epochs (Results), and the percentage of them labelled sleeping
    posture. The number of datasets is not printed; the scored sessions are five and Fig. 6f shows
    individual points for them. Reproduced when the mean over the sessions exceeds 80%. The
    percentage of the epochs pooled over sessions is a second reading of "across datasets".
- id: fig7ab-md-example-cycle
  statement: In MD, gamma activity tends to occur in the trough and the rising phase of the delta
    cycle, with a preferred delta phase of about -π/4 in the example.
  source: Results, paragraph on Fig. 7; Figure 7a and 7b (panel e in the image)
  quote: gamma activity tended to occur in the negativity/trough of the delta cycle and also during the
    rising phase ... For this delta cycle, the preferred angle occurred at a delta phase of about -π/4
  criterion: >-
    The delta cycle is a single unidentified example, so the finding is judged on the MD coupling of
    the sessions, computed as in fig7f-coupling-strength. Phase 0 is the delta peak and ±π the trough
    (the Hilbert transform of the Methods), so the rising phase is -π to 0. Reproduced when, in the
    DMN state, the circular mean over sessions of the MD preferred angle lies between -π and 0;
    whether it is within π/4 of the example's -π/4 is reported. The paper prints -π/4 while the
    vector drawn in the polar example points nearer to -π/3, so no tolerance is set on that value.
- id: fig7f-coupling-area
  statement: Delta-gamma coupling is strongest in MD, intermediate in AC and weakest in VP.
  source: Results, paragraph on Fig. 7; Figure 7f
  quote: Cfc coupling strength was largest in MD thalamus, intermediate in AC and smallest in VP
  statistics:
  - about: main effect of brain area; the paper gives P < 0.001 and P < 0.05 jointly for area, state
      and interaction, and the weaker bound is recorded
    test: two-way repeated-measures ANOVA
    p: 0.05
    p_relation: "<"
    n: 15 datasets from 3 tree shrews
  depends_on:
  - fig7f-coupling-strength
  criterion: >-
    From the ANOVA of fig7f-coupling-strength. Reproduced when the main effect of area has P < 0.05
    and the mean strength over the three states has the order MD, AC, VP; partially reproduced when
    the effect holds and MD is largest but AC and VP are not in this order. No comparison between
    single areas is reported, so none is required.
- id: fig7f-coupling-strength
  statement: Delta-gamma coupling is strongest during the DMN state, intermediate during
    locomotion/exploration and weakest during sleeping posture, and state interacts with brain area.
  source: Results, paragraph on Fig. 7; Figure 7f
  quote: main effects of brain area and behavioural state and significant interaction, see Fig. 7f ).
    At the same time, cfc coupling strength was greatest during DMN behaviours, intermediate during
    locomotion or exploration and smallest during sleeping posture
  statistics:
  - about: sleeping posture against DMN, as marked in Fig. 7f
    test: two-way repeated-measures ANOVA
    p: 0.001
    p_relation: "<"
    n: 15 datasets from 3 tree shrews
  - about: DMN against exploration, as marked in Fig. 7f
    test: two-way repeated-measures ANOVA
    p: 0.05
    p_relation: "<"
    n: 15 datasets from 3 tree shrews
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    LFP filtered to 0.5-4 and 40-60 Hz with Butterworth band-pass filters, delta phase and gamma
    amplitude by the Hilbert transform, gamma accumulated at each delta phase (Methods,
    Cross-frequency coupling), and the vector to the centroid of the resulting angular distribution,
    whose length is the strength (Results; Fig. 7b legend). Open details and their readings. Gamma
    is accumulated as (a) amplitude or (b) power, as the Methods use both words. The accumulated
    value per phase is (a) the mean over samples or (b) the sum, which grows with time in the state;
    the mean is the better supported, since states differ in duration. Filtering is done (a) on the
    whole recording before selecting the state's samples or (b) within each stretch of a state. The
    centroid's length is left in LFP units (a.u. in Fig. 7f), without dividing by mean gamma; the
    normalised length is a variant. Filter order (2, run forward and backward) and phase bins (18)
    are standard choices, as none is given. Two-way repeated-measures ANOVA with area (VP, AC, MD)
    and HMM state within the 15 sessions (Results). Reproduced when the effect of state and the
    interaction have P < 0.05, the mean strength over areas has the order DMN, exploration, sleep,
    and DMN differs from both others at P < 0.05 (post hoc test not named; Tukey's test is the
    standard choice). Partially reproduced when the effect of state holds and DMN is highest.
- id: fig7g-preferred-angle-wake
  statement: During both exploration and DMN behaviours, gamma occurs earliest in the delta cycle in
    VP, then in MD, and last in AC.
  source: Results, paragraph on Fig. 7; Figure 7g
  quote: gamma activity occurring earliest in the delta cycle in VP, followed by MD and finally by AC
    during exploration as well as DMN behaviours
  statistics:
  - test: Circular Median test
    p: 0.01
    p_relation: "<"
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    Preferred angle of the coupling vector of fig7f-coupling-strength per session, area and state,
    with the same readings. Circular Median test of CircStat (Methods, Statistical analyses), over
    the three areas and for each pair, per state. Earlier means a more negative angle within the
    cycle, as in Fig. 7g. The lines of Fig. 7g mark P < 0.01 for MD-AC and AC-VP in the DMN state
    and for all three pairs in exploration; the VP-MD pair in the DMN state is not marked.
    Reproduced when, in both states, the circular medians have the order VP, MD, AC and the marked
    pairs differ at P < 0.01; partially reproduced when the order holds in both states but not every
    marked pair differs, or when all holds in one state only. No correction for the pairs is named,
    so none is applied. The figure's bars could be circular means or medians; both are shown.
- id: fig7g-preferred-angle-sleep-no-difference
  statement: During sleeping posture the preferred delta phase of gamma does not differ between VP, MD
    and AC.
  source: Results, paragraph on Fig. 7; Figure 7g
  quote: No significant difference in cfc preferred angle were seen during sleeping posture
  depends_on:
  - fig3f-time-in-states
  criterion: >-
    A claim of absence, judged on the Circular Median test over the three areas and for each pair in
    HMM state 1 (Methods, Statistical analyses) at P < 0.01, the threshold the paper gives for Fig.
    7g; 0.05 is a variant. Angles as in fig7g-preferred-angle-wake, with gamma amplitude averaged
    per phase and the whole recording filtered; the other readings are variants. Reproduced when no
    test reaches the threshold, not reproduced when one does. The circular medians are given either
    way.
EOF
sed -i 's/Levinson-Whiggle-Wiggins-Robinson/Levinson-Whittle-Wiggins-Robinson/' claims/zhao-2024.yaml
python tools/claims_check.py claims/zhao-2024.yaml paper/10.1038-s42003-024-06531-9.txt
grep -n "—\|–\|rather" claims/zhao-2024.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/zhao-2024.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. I wrote one outside fact from memory, the meaning of the MVGC toolbox's "LWR" option, so I'll check it against the toolbox source.

**Agent calls Bash**

```bash
for u in https://raw.githubusercontent.com/SacklerCentre/MVGC1/master/core/tsdata_to_var.m https://raw.githubusercontent.com/lcbarnett/MVGC1/master/core/tsdata_to_var.m; do curl -sL -m 40 -w '%{http_code}\n' "$u" | grep -i -n "LWR\|levinson\|whittle\|^[0-9]*$" | head -12; done; for u in https://raw.githubusercontent.com/SacklerCentre/MVGC1/master/gc/smvgc_to_mvgc.m https://raw.githubusercontent.com/lcbarnett/MVGC1/master/gc/smvgc_to_mvgc.m; do curl -sL -m 40 "$u" | head -45; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/zhao-2024.yaml';t=open(p).read()
o='''regression. The Methods expand LWR as "locally weighted linear regression"; in the toolbox it is
    the option for the Levinson-Whittle-Wiggins-Robinson solution, which is used.'''
assert o in t
t=t.replace(o,'''regression. The Methods expand LWR as "locally weighted linear regression"; in the toolbox
    (tsdata_to_var.m) 'LWR' is the default regression mode, Morf's version of the LWR algorithm, and
    that option is used.''')
o="LFP averaged over 40-60\n    Hz, the toolbox's band-limited measure;"
assert o in t
t=t.replace(o,"LFP averaged over 40-60\n    Hz, the toolbox's band-limited measure (smvgc_to_mvgc.m);")
open(p,'w').write(t)
E
python tools/claims_check.py claims/zhao-2024.yaml paper/10.1038-s42003-024-06531-9.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/zhao-2024.yaml`, and the quote checker reports 0 problems. A second reader still has to check it. I did not commit it or look at any data files.

**Text read**
- **Paper:** I read the version of record from Europe PMC (PMC11263694), with the Methods, legends and Tables 1 and 2.
- **Fetched from the publisher:** `paper/` has no PDF, so I viewed Figures 2 to 7 online. I also read the Reporting Summary, which is the only supplementary file.
- **Correction (8 August 2024):** it adds only a grant number.
- **Code:** the paper links none; the Reporting Summary names only Matlab R2021b.

**Claims**

| | Count |
|---|---|
| Claims | 34 |
| With quotes | 34 |
| With statistics | 19 (29 values) |
| With criteria | 34 |
| With expected values | 7 |

**Details the paper leaves open, and the readings named**
- **HMM time step:** 0.5 s, or about 7 s, which the printed dwell times and transition probabilities imply.
- **Accelerometer signal:** norm of the sample-to-sample change, or SD of the norm within each step.
- **Low-likelihood tracking frames:** kept, or interpolated.
- **Dwell time:** from the transition matrix, or from Viterbi run lengths.
- **ANOVA groups for the transitions:** per starting state or only the pair compared, or all nine together.
- **Test for animal 1777's Lo/Hi symbol:** ANOVA with Tukey's test, or a t test.
- **Overlap with manual scoring:** by time or by epochs, and over HMM time or behaviour time.
- **Power in dB:** converted after averaging, or before.
- **t tests in Fig. 4:** paired, or two-sample. The delta test (Fig. 6b) is unnamed, and "active" states are pooled or tested separately.
- **Granger causality:** band-averaged spectral, or time-domain on filtered LFP. The unit of the Wilcoxon test and how sessions combine are also open.
- **Gamma and delta amplitude in µV:** Hilbert, or FFT. For Fig. 5c, epochs are weighted equally or by time.
- **Bimodality coefficient:** sleep epochs or all epochs, with or without small-sample correction.
- **High-delta percentage (Fig. 6f):** mean over sessions, or epochs pooled.
- **Delta-gamma coupling:** amplitude or power, mean or sum per phase, and filtering before or after selecting states.
- **Standard choices:** post hoc tests, filter order, phase bins and the 5/9 bimodality cut-off, none of which the paper gives.

**Missing from the paper**
- Example sessions are not identified.
- There are no exact P values for high-gamma power, delta power, coupling or preferred angle.
- There is no test for the two Granger statements in the Discussion (VP and AC in both directions, MD to VP over the reverse).

**Inconsistencies in the paper, noted in the file**
- The Fig. 7 legend letters do not match the image.
- The thick AC/VP arrow in Fig. 4f points opposite to the text and Fig. 4g.
- The Reporting Summary gives N=4 animals; the paper says three.
- For DMN behaviours, the text orders VP before MD in preferred angle, but Fig. 7g does not mark that pair as different.

## End of run

24 turns, 4 minutes, $1.61 at API prices, result: success.
