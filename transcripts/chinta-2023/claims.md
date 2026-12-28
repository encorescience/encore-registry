# chinta-2023 · claims · run 51696691502

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . paper claims tools; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -laR paper; wc paper/*.txt; ls schemas
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl 000301 --include=* . | grep -v '^./.git/' | head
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
[... 356 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-41755-z.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/chinta-2023.yaml papers/match/000301.yaml; ls claims; grep -n -A12 '"000301"' targets/dandisets.json | cut -c1-1500; for f in paper/*.pdf; do echo "== $f"; pdfinfo $f | grep -E 'Pages|Title'; pdftotext -layout $f - | head -60; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-41755-z.supp1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-023-41755-z.supp4.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 2500,2560p targets/dandisets.json; grep -n -B3 -A12 000301 targets/description_papers.yaml papers/manifest.yaml | head -60; python -c "import fitz" ; python -c "import pypdf"; which mutool gs
```

```
Exit code 1
     "preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "000301",
   "name": "Extracellular electrophysiology unit data from mouse Superior Colliculus during whisker guided virtual navigation",
   "published_version": "0.230806.0034",
   "asset_count": 14,
   "size_gb": 29.68,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
   "species": [
    "Mus musculus - House mouse"
   ],
   "approaches": [
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 7000 claims/rodgers-2022.yaml; curl -s -m 30 https://api.dandiarchive.org/api/dandisets/000301/versions/0.230806.0034/info/ | head -c 5000
```

Result: the fetched text is not kept.

**Agent**

The main figures aren't stored, and a few legend values look inconsistent: "p = 526", and a transient mean lower than the self-generated one. I'll try to view the published figures to check.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs; cd $TMPDIR/figs; for i in 1 2 3 4 5 6; do curl -s -m 40 -L -o f$i.png -w "%{http_code} %{size_download} %{content_type}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41467-023-41755-z/MediaObjects/41467_2023_41755_Fig${i}_HTML.png"; done; echo $TMPDIR; file * ; python -c "import PIL; print(PIL.__version__)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; head -c 600 f1.png; echo; rm -f *; curl -s -m 60 -L -o a -w "%{http_code} %{size_download} %{content_type}\n" "https://europepmc.org/articles/PMC10542789/bin/41467_2023_41755_Fig2_HTML.jpg"; head -c 200 a | strings | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/ndt" && curl -s -m 60 https://api.github.com/repos/emeyers/Neural-Decoding-Toolbox/commits?per_page=2 | grep -E '"sha"|"date"|message' | head; curl -s -m 60 "https://api.github.com/repos/emeyers/Neural-Decoding-Toolbox/git/trees/master?recursive=1" | grep '"path"' | grep '\.m"' | head -80; curl -sL -m 30 http://www.readout.info/ -w "%{http_code}\n" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL -m 30 http://www.readout.info/ | grep -oE 'href="[^"]+"' | sort -u | head -80; curl -s -m 30 "https://api.github.com/search/repositories?q=neural+decoding+toolbox" | grep full_name | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  R=emeyers/Neural_Decoding_Toolbox; curl -s https://api.github.com/repos/$R | grep -E 'default_branch|pushed_at|"description"'; curl -s "https://api.github.com/repos/$R/commits?per_page=1" | grep -E '"sha"|"date"' | head -3
B=$(curl -s https://api.github.com/repos/$R | grep default_branch | sed 's/.*: "\(.*\)".*/\1/')
T=$(curl -s "https://api.github.com/repos/$R/git/trees/$B?recursive=1" | grep '"path"' | grep -E 'basic_DS|libsvm_CL|standard_resample_CV|zscore' | sed 's/.*: "\(.*\)".*/\1/'); echo "$T"
for f in $T; do case $f in *.m) echo "===== $f"; curl -s "https://raw.githubusercontent.com/$R/$B/$f" | head -170;; esac; done
```

**Agent calls Bash**

```bash
for p in toolbox-design/classifiers toolbox-design/cross-validator toolbox-design/datasources tutorials/introduction-tutorial; do echo "##### $p"; curl -sL -m 30 http://www.readout.info/$p/index.html | sed 's/<script.*<\/script>//g;s/<[^>]*>//g' | grep -v '^\s*$' | grep -iE -A2 'svm|kernel|num_resample|default|zero.?one|bin_width|num_times_to_repeat|simultaneous' | head -60; done
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ed45e35e-62e4-4ce4-bb29-aae4a89b8c73/tool-results/bewok2tq3.txt; grep -nE "=====|kernel *=|^ *C *=|multi_class|num_resample_runs|num_times_to_repeat|zero.one|create_simultan|default|test_only_at" $F | cut -c1-330 | head -120
```

```
3:  "default_branch": "main",
20:===== ndt.1.0.5.9999/classifiers/@libsvm_CL/libsvm_CL.m
53:%   default (although the decision values might be considered more crude).
56:%  Function options and default values: 
61:%  - svm.C: scalar  (default svm.C = 1). This is the 1/regularization constant that determines
65:%  - svm.kernel:  'linear',  'polynomial'/'poly', or 'gaussian'/'rbf' (default 'linear).  The type of kernel used
68:%       -  If svm.kernel = 'polynomial', then the following options must be set:
69:%           - svm.poly_degree: scalar (there is no default value so this must be set).  The degree of the of the polynomial.
70:%           - svm.poly_offset: scalar (default svm.poly_offset = 0);  a constant offset if a polynomntal kernel is used 
72:%       -  If svm.kernel = 'gaussian', then the following options must be set:
73:%           - svm.gaussian_gamma (there is no default value so this must be set).  This controls the fall off
76:%  - svm.additional_libsvm_options (default svm.additional_libsvm_options = '').  This allows one to add additional
80:%  - svm.multiclass_classificaion_scheme (default value is 'all_pairs').  This field can
105:%==========================================================================
123:%==========================================================================    
129:        C = 1;  % inverse of the regularization constant - higher values cause more emphasis to be place on the
131:        kernel = 'linear';  % the type of kernel used in the SVM.  Choices are 'linear', 'polynomial'/'poly', or 'gaussian'/'rbf'.
133:        poly_offset = 1;  % a constant offset if a polynomntal kernel is used (default is to use an offset of 1)
166:            cl.kernel = lower(cl.kernel);
167:            if strcmp(cl.kernel, 'poly'), cl.kernel = 'polynomial'; end
[... 81 more lines not kept]
```

**Agent**

The toolbox code fixes several decoding choices the Methods leave open: linear SVM, C = 1, all-pairs, and 50 resample runs by default. Now writing the claims file.

**Agent calls Bash**

```bash
cat > claims/chinta-2023.yaml <<'EOF'
# Claims for Chinta & Pluta (2023, Nature Communications), "Neural mechanisms for the
# localization of unexpected external motion".
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read. The version of record, full text from PubMed Central (PMC10542789, JATS), with the
# Supplementary Information (Supplementary Figs. 1 to 8, text and PDF), the peer review file
# (text), the descriptions of the movies, and the Reporting Summary (PDF, as its text was not
# extracted). The PDF of the main paper is not stored, so main Figs. 1 to 6 were not seen and are
# known from their legends and the Results. The Source Data file is not stored and was not read.
# The supplementary movies were not seen. Some p-values of the supplement (Supplementary Figs. 1c,
# 4e, 4f, 5b) are printed only inside the figures and were read from the PDF by eye.
#
# Code. The paper links no analysis code of its own ("available from the authors upon request").
# The Reporting Summary names the Neural Decoding Toolbox (http://www.readout.info/), Kilosort
# 2.0, phy 2.0 and DeepLabCut 2.1. The toolbox was read for its defaults, as the Methods give only
# some settings: https://github.com/emeyers/Neural_Decoding_Toolbox at commit
# bcc081caf017972b766c9cbe806166553919527a (directory ndt.1.0.5.9999; the paper does not say which
# version it used). Files read: libsvm_CL.m, standard_resample_CV.m, basic_DS.m and
# zscore_normalize_FP.m.
#
# Archive. Only the title, description and version page of DANDI:000301 were read. The version page
# also shows a summary (14 files, 14 subjects; Units, Position, SpatialSeries, ElectrodeGroup).
# No file, file list or file header was opened, and no criterion uses that summary.
#
# Data the paper describes. CD-1 mice of both sexes, 9 to 15 weeks old, head-fixed on a circular
# treadmill, naive and unrewarded. Single units (Kilosort2, curated in Phy) from a 3-shank,
# 128-channel probe in the intermediate and deep layers of the lateral superior colliculus. Three
# experiments:
#   1. Main experiment (Figs. 1, 2, 5, 6): 12 mice, 873 neurons, 578 responsive. A cylinder turns
#      with the treadmill. After 200 cm of running and 1.4 s of imaging it moves 1 cm rostrally or
#      caudally or stays at the center (33.33% each); after 200 cm more it returns to the center.
#      In 6 mice there was also a location outside the whisker field (25% each). Movement took
#      approximately 175 ms (peer review file).
#   2. Self- against external-GoW (Fig. 3, Supplementary Fig. 5): 4 mice, 139 neurons. The surface
#      moves between rostral space and a location outside the whisking field. 108 external and 38
#      self-generated touches. Supplementary Fig. 5a labels the mice E60, E45, E44 and E40.
#   3. Expected and unexpected touch (Fig. 4, Supplementary Fig. 6): 2 mice, 74 neurons, one whisker
#      (B1 or C1). A pneumatic rectangular surface enters (150 ms) after the mouse has stopped
#      running, and is withdrawn after 600 cm. 28 external and 40 self touches.
# There are also a trimming experiment (2 mice, 156 neurons), two movement velocities (2 mice, "not
# included in the primary analysis", peer review file) and single against multi-whisker contact.
# Variables: spike times, surface position, treadmill speed, whisker angle and curvature at 500
# frames/s. GoW and LoW are a gain and a loss of contact with at least one whisker during
# surface movement.
#
# Inconsistencies in the paper that bear on the claims.
#   - Fig. 2c: the Results say the transient response is larger than the self-generated activity;
#     the legend prints the smaller mean (10.4) for the transient and the larger (17.7) for the
#     self-generated, and "p = 526", which cannot be a p-value. See the two fig2c claims.
#   - Fig. 6a, b: the Results give 76 neurons, 30 self-responsive and 46 transient; the legend gives
#     75, 29 and 34.
#   - Fig. 3f: p = 0.0351 in the legend, 0.04 in the Results. The legend's is recorded.
#   - Neurons with both GoW and LoW responses: 251 of 529 (Results), 251 of 459 (peer review file).
#   - Mice: Figs. 2c and 2d use 10 mice and 529 neurons, but Fig. 6d says 4 of 12 mice had no
#     GoW or LoW movement, which leaves 8. The paper does not say which mice make up the 10.
#
# Details open in every claim of the main experiment.
#   - Which movements were GoW or LoW in each mouse. The paper decided from whisker kinematics and
#     manual inspection of video and lists the result nowhere. Labels in the dataset are to be used
#     if there are any. Without them, the paper fixes the class of one kind of movement only:
#     from inside the whisker field to the location outside it is a LoW, and the return a GoW.
#     Any other movement needs the whisker kinematics, for which the paper gives no threshold.
#   - The transient window of each mouse, which was marked by eye (claim tactile-responsive-fraction).
#   - Trial rejection. Data are from locomotion and whisking (Methods, Whisker-guided virtual
#     navigation) and trials with a "saltatory" pattern were filtered out (peer review file), with
#     no threshold given. Use all trials, less any the dataset marks as rejected.
# Where the paper reports no test for a finding, the criterion says so, borrows the test the paper
# uses for the most similar comparison, and says where that test comes from.
schema_version: 2
paper: doi:10.1038/s41467-023-41755-z
claims:
- id: tactile-responsive-fraction
  statement: About two-thirds of the neurons recorded in the superior colliculus respond
    significantly to surface movement (67 ± 6%, 578 of 873 neurons in 12 mice).
  source: Results, Simulating whisker-guided virtual reality, paragraph 1; Figure 1D
  quote: About two-thirds of all recorded neurons displayed a significant response to surface movement
    (67 ± 6%, 12 mice, 578 neurons, α < 0.05, 1-way ANOVA)
  expected:
    quantity: neurons responsive to surface movement
    value: 67
    tolerance: 6
    unit: "%"
  criterion: >-
    Classes and windows are from Methods, Transient and sustained neuron classification, and the
    other claims reuse them. For each neuron, firing rates per trial in three windows, which are
    baseline (300 ms before movement), transient (one window per mouse) and sustained (300 ms
    starting 1 s after the transient window ends); a one-way ANOVA across the three, then Tukey's
    post hoc test at alpha 0.05. Sustained neurons differ between baseline and sustained; transient
    neurons have a transient rate greater than both the baseline and the sustained rate; a neuron in
    either class is tactile responsive. The transient window runs between the troughs on either side
    of the peak of the mouse's population average firing rate over GoW/LoW movements. The paper
    marked it by eye and gives no values, so it is open. Readings are (a) the local minima either
    side of the largest peak after movement onset in the 50 ms binned population average (the bin of
    Fig. 2), and (b) the 500 ms after movement onset, the only other response window the paper states
    (Methods, Modulation indices). Also open is how movements enter the ANOVA. Readings are (i)
    each GoW/LoW movement type tested alone, a neuron counting if it responds to any, and (ii) all
    GoW/LoW trials pooled. The Results name the ANOVA alone, so its main effect at p < 0.05
    without the post hoc classes is a further reading of "significant response". For the four mice
    with no GoW/LoW movement the paper defines no window; use all their movements and say so. The
    percentage is read as (1) the mean over mice, which the ± suggests, or (2) the pooled share
    (578 of 873 is 66.2%). Tolerance is the paper's stated spread. Reproduced when the value is
    within tolerance under a reading.
- id: running-and-whisking-rates
  statement: The head-fixed mice ran at 23.7 ± 1.6 cm/s (12 mice) and whisked rhythmically at 19 ± 1 Hz
    (10 mice).
  source: Methods, Whisker-guided virtual navigation, paragraph 1
  quote: Head-fixed mice ran at their own volition (23.7 ± 1.6 cm/s, 12 mice) with concomitant rhythmic
    whisking (19 ± 1 Hz, 10 mice)
  expected:
  - quantity: mean running speed over mice
    value: 23.7
    tolerance: 1.6
    unit: cm/s
  - quantity: mean whisking frequency over mice
    value: 19
    tolerance: 1
    unit: Hz
  criterion: >-
    Tolerances are the paper's stated spreads. Running speed comes from the treadmill encoder and
    whisking from the whisker angle band-pass filtered at 1 to 30 Hz (Methods, Whisker tracking and
    kinematics). The paper does not say over which period either is averaged; readings are (a) the
    imaged trial periods and (b) all periods of locomotion. How the frequency is measured is open.
    Readings are (a) the mean rate of whisk cycles from the phase of the filtered angle, and (b)
    the frequency of the higher peak of the power spectrum computed from whisker phase
    (Supplementary Fig. 1b). Reproduced when both values are within tolerance under a reading;
    partially reproduced when one is.
- id: fig1a-whiskers-track-surface
  statement: Running mice shift the position of their whiskers to follow changes in the location of the
    surface.
  source: Results, Simulating whisker-guided virtual reality, paragraph 1; Figure 1A, right
  quote: While running and touching the surface, mice innately adapted the position of their whiskers to
    track changes in surface location and maintained a stable whisking frequency across conditions
  criterion: >-
    The paper reports no test. For each mouse, the trial-averaged whisker position while the surface is
    at the rostral, center and caudal locations (Fig. 1a), from the tracked whisker angle (Methods,
    Whisker tracking and kinematics). Reproduced when mean whisker position is ordered rostral,
    center, caudal, in the direction of the surface, in most mice, and the rostral and caudal means
    differ over mice by a two-sided paired t-test at p < 0.05 (the paper's test for paired values,
    Fig. 2c, borrowed). Open is the period averaged at each location; readings are (a) the
    sustained window (300 ms starting 1 s after the transient window) and (b) all imaged time after
    the movement ends. Which whisker is used when several are tracked is not stated; use the mean
    over whiskers and show each.
  depends_on:
  - tactile-responsive-fraction
- id: figs1c-whisk-frequency-stable
  statement: Whisking frequency does not change with the location of the surface, for either of the two
    peaks of the whisk power spectrum.
  source: Supplementary Figure 1C (p-values printed in the figure); Results, Simulating whisker-guided
    virtual reality, paragraph 1
  quote: mice innately adapted the position of their whiskers to track changes in surface location and
    maintained a stable whisking frequency across conditions
  statistics:
  - about: peak 1 (near 7 Hz), center, rostral and caudal locations
    test: one-way ANOVA
    p: 0.9
    n: 12 mice
  - about: peak 2 (near 16 Hz), center, rostral and caudal locations
    test: one-way ANOVA
    p: 0.4
    n: 12 mice
  criterion: >-
    A claim of absence, judged on the paper's test. For each mouse and location, the frequencies of
    the two peaks of the power spectral density computed from whisker phase (Supplementary Fig. 1b,
    c), then a one-way ANOVA over the three locations for each peak. Reproduced when neither has p <
    0.05; not reproduced when either does. The range of the means is given either way. The spectral
    estimator is not stated; use a standard one (Welch) and say so. How the peaks are found is not
    stated; take the largest local maximum on each side of the trough between them (peaks at 7.3
    and 15.6 Hz in the example mouse of Supplementary Fig. 1b).
- id: fig2a-no-transient-without-contact-change
  statement: Surface movement that pushes against the whiskers without gaining or losing contact with a
    whisker does not evoke a transient response; movements that gain or lose contact do.
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 1; Figure 2A and 2B; Supplementary Figure 2A and 2F
  quote: We discovered that surface movements elicited transient increases in firing rate only when they
    entered a location that gained (GoW) or lost (LoW) contact with a whisker ... Surface movement that
    pushed against the whiskers without gaining contact with a new whisker did not elicit a transient
    response
  criterion: >-
    A claim of absence for which the paper reports no test. The test borrowed is the paper's own for a
    transient response (claim tactile-responsive-fraction), applied to movements without a contact
    change, in the mouse's own transient window, for the tactile responsive neurons of Supplementary
    Fig. 2f (8 mice, 385 neurons). Reproduced when no more than 5% of neurons (the test's alpha) are
    transient for these movements while more than 5% are for GoW/LoW movements in the same mice.
    Partially reproduced when the share is above 5% but below that for GoW/LoW movements in every
    mouse. The population averaged z-scored rates in 50 ms bins (Supplementary Fig. 2a, f) are shown
    for both. Supplementary Fig. 2f itself shows a small rise after such movements, so the size is to be
    reported.
  depends_on:
  - tactile-responsive-fraction
- id: figs2b-gow-preferred
  statement: Most neurons respond preferentially to gains in whisker contact (55 ± 4% of 385 neurons in 8
    mice), over losses of contact and movements with no change in contact.
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 1; Supplementary Figure 2B
  quote: Most neurons preferentially responded to gains in whisker contact (Supplementary Fig. 2b , GoW,
    55 ± 4%, 8 mice, 385 neurons)
  expected:
    quantity: neurons preferring GoW, mean over mice
    value: 55
    tolerance: 4
    unit: "%"
  criterion: >-
    Tolerance is the paper's stated spread. Each tactile responsive neuron is given the one of GoW, LoW
    and no change that it prefers, and the percentage preferring GoW is averaged over mice
    (Supplementary Fig. 2b shows a point per mouse). The paper does not define preference. Readings are
    the stimulus with the largest (a) mean rate in the transient window minus baseline, (b) mean rate
    in the transient window, or (c) modulation index, the rate in the 500 ms after movement
    onset minus that in the 500 ms before, over their sum (Methods, Modulation indices). Reproduced
    when the percentage is within tolerance under a reading and GoW is the most frequent
    preference; partially reproduced when GoW is the most frequent preference only.
  depends_on:
  - tactile-responsive-fraction
- id: fig2c-transient-larger-than-self
  statement: The transient response to external motion is significantly larger than the activity evoked by
    self-generated touch.
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 1; Figure 2C
  quote: Overall, the transient response was significantly larger than this self-generated activity ( p <
    0.0001, paired t -test, 529 neurons, 10 mice, Fig. 2c )
  statistics:
  - test: two-sided paired-sample t-test
    p: 0.0001
    p_relation: "<"
    n: 529 neurons from 10 mice
  criterion: >-
    For each tactile responsive neuron, the mean rate in the transient window and in the sustained
    window (claim tactile-responsive-fraction), compared over neurons with a two-sided paired t-test
    (Fig. 2c legend). Reproduced when the transient rate is higher at p < 0.05; the paper's bound of
    0.0001 is compared as well. Not reproduced when the sustained rate is higher, which is what the
    means printed in the legend say if their labels are right (claim fig2c-mean-rates). Open is which
    movements enter. Readings are (a) all GoW and LoW movements and (b) GoW movements only, the
    subject of the figure. Open too is whether baseline is subtracted; readings are (i) firing
    rates as measured, which the legend's "firing rates" suggests, and (ii) rates minus baseline.
  depends_on:
  - tactile-responsive-fraction
- id: fig2c-mean-rates
  statement: The mean transient and self-generated firing rates of 529 neurons are 10.4 ± 0.7 and 17.7 ± 1
    spikes/s, as labelled in the legend of Figure 2C.
  source: Figure 2C legend
  quote: Scatter plot comparing the transient and self-generated firing rates of SC neurons (10.4 ± 0.7
    spikes/s for transient, 17.7 ± 1 spikes/s for self-generated activity
  expected:
  - quantity: mean transient firing rate, as labelled in the legend
    value: 10.4
    tolerance: 0.7
    unit: spikes/s
  - quantity: mean self-generated firing rate, as labelled in the legend
    value: 17.7
    tolerance: 1
    unit: spikes/s
  criterion: >-
    Means over neurons of the rates of claim fig2c-transient-larger-than-self, under its readings of
    movements and baseline. Tolerances are the paper's s.e.m. The legend contradicts the Results, which
    say that the transient response is the larger. Readings are (a) the labels as printed, and (b) the
    labels exchanged, with 17.7 the transient and 10.4 the self-generated rate, as the Results
    require. Reproduced when both values are within tolerance under a reading; partially reproduced
    when one is. The notes say which reading matches.
  depends_on:
  - fig2c-transient-larger-than-self
- id: figs2c-whisker-trimming
  statement: Trimming the whiskers abolishes nearly all responses to external motion (59 ± 4% of neurons
    responsive before, 6 ± 1% after).
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 1; Supplementary Figure 2C
  quote: we repeated the experiment after trimming off the whiskers and found that nearly all neurons became
    unresponsive to external motion (59 ± 4% pre-trimming vs. 6 ± 1% post-trimming, 156 neurons, 2 mice,
    1-way ANOVA, α < 0.05
  expected:
  - quantity: responsive neurons before trimming
    value: 59
    tolerance: 4
    unit: "%"
  - quantity: responsive neurons after trimming
    value: 6
    tolerance: 1
    unit: "%"
  criterion: >-
    Share of neurons responsive to surface movement by the one-way ANOVA at alpha 0.05 of claim
    tactile-responsive-fraction, before and after trimming, as the mean over the 2 mice. Tolerances are
    the paper's stated spreads. Open is the window after trimming, when there is no transient peak;
    use the window set before trimming in the same mouse and say so. The denominator is read as (a)
    all recorded neurons (156) in both conditions or (b) after trimming, only the neurons
    responsive before. Reproduced when both values are within tolerance under a reading; partially
    reproduced when the share falls in both mice but a value is outside tolerance.
  depends_on:
  - tactile-responsive-fraction
- id: fig2d-gow-and-low-facilitated
  statement: Almost half of the neurons (251 of 529) raise their firing rate for both gains and losses of
    whisker contact; the others raise it for one and lower it for the other.
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 1; Figure 2D and 2E; Supplementary Figure 2D and 2E
  quote: Almost half of all neurons displayed a transient increase in firing rate during both GoW and LoW
    (251/529 neurons) stimulation, while the remaining neurons increased their firing rate for one stimulus
    type yet decreased it for the other
  expected:
    quantity: neurons facilitated by both GoW and LoW
    value: 47.4
    tolerance: 4.7
    unit: "%"
  criterion: >-
    251 of 529 is 47.4%; tolerance 10%. For each tactile responsive neuron, a GoW and a LoW index, the
    difference over the sum of the mean rates in the 500 ms after and the 500 ms before the start of
    surface movement (Methods, Modulation indices); facilitated means an index above zero
    (Supplementary Fig. 2e groups neurons by sign). Reproduced when the share positive for both is
    within tolerance and more of the remaining neurons have indices of opposite sign than of the
    same sign. Partially reproduced when only one of these holds. Supplementary Fig. 2e prints 94
    neurons suppressed by GoW and facilitated by LoW and 153 the other way, which with 251 make
    498, so 31 neurons are in none of the paper's groups. Open is which movements enter when a mouse has
    several GoW or LoW movements; readings are (a) all pooled and (b) the one with the largest
    response.
  depends_on:
  - tactile-responsive-fraction
- id: fig2g-consecutive-gow
  statement: When consecutive surface movements gain contact with different whiskers, the transient response
    appears again with each gain, from an adapted state.
  source: Results, The transient response emerges during externally generated gains in whisker contact,
    paragraph 2; Figure 2F and 2G
  quote: With each additional gain in whisker contact, the transient response re-emerged from an adapted
    state
  criterion: >-
    The paper shows population averages in 50 ms bins for two mice and reports no test. In trials with two
    consecutive GoW stimuli that engage different whiskers, each neuron's mean rate in the transient
    window of the second GoW is compared with its rate in the 300 ms before that movement (the baseline
    window of Methods, Transient and sustained neuron classification), with the paired two-sided t-test
    of Fig. 2c, borrowed. Reproduced when the second response is above its baseline at p < 0.05 in both
    mice; partially reproduced when in one. Open is which two mice and which trials, as the paper
    names neither. They are to be found from the contact labels; without labels that say which whisker
    was gained they cannot be selected.
  depends_on:
  - tactile-responsive-fraction
- id: figs3-velocity-no-effect
  statement: The velocity of external motion does not change the size of the transient response, but the
    response starts sooner when the surface moves faster.
  source: Supplementary Figure 3; Results, The transient response emerges during externally generated gains
    in whisker contact, paragraph 2
  quote: Notice how response magnitude is the same, but response onset is sooner for faster velocities, due to
    GoW stimulation occurring earlier in time
  criterion: >-
    The paper shows two mice (33 neurons at 3.2 and 2.4 cm/s; 81 neurons at 2.8 and 1.6 cm/s, from
    Supplementary Fig. 3) and reports no test. For each mouse and velocity, each neuron's peak z-scored
    rate during GoW stimulation, in 50 ms bins, compared between the two velocities with the two-sided
    paired Wilcoxon signed rank test that Supplementary Fig. 4 uses for the same kind of comparison,
    borrowed. Reproduced when neither mouse has p < 0.05 and the peak of the population average comes
    earlier at the faster velocity in both. Partially reproduced when this holds in one mouse. Open is
    the reference for the z-score; use the neuron's rates over the trial and say so.
- id: figs4e-gow-whisker-number
  statement: The transient response to a gain in contact does not depend on the number of whiskers that gain
    contact.
  source: Supplementary Figure 4E (p-values printed in the figure); Results, The transient response emerges
    during externally generated gains in whisker contact, paragraph 2
  quote: The magnitude of the transient response was not affected by the velocity of external motion
    (Supplementary Fig. 3 ), nor the absolute number of whiskers that gained surface contact
  statistics:
  - about: single against multi-whisker GoW
    test: two-sided paired Wilcoxon signed rank test
    p: 0.64
    n: 94 neurons from 3 mice
  - about: two-whisker against six-whisker GoW
    test: two-sided paired Wilcoxon signed rank test
    p: 0.13
    n: 58 neurons from 1 mouse
  criterion: >-
    A claim of absence, judged on the paper's test (Supplementary Fig. 4 legend), a two-sided paired
    Wilcoxon signed rank test over neurons of the transient response to the two GoW stimuli, for each of
    the two groups of mice. Reproduced when neither has p < 0.05; not reproduced when either does. The
    median difference is given either way. The response is the rate in the transient window (claim
    tactile-responsive-fraction); the figure's axes do not say whether baseline is subtracted, so
    both are shown and the raw rate is the paper's label ("transient response"). The number of whiskers
    engaged by each movement is needed and the paper lists it nowhere.
  depends_on:
  - tactile-responsive-fraction
- id: figs4f-low-whisker-number
  statement: Losing contact with more whiskers at once gives a larger transient response than losing contact
    with fewer.
  source: Supplementary Figure 4F (p-values printed in the figure)
  inferred: The Results speak only of gains in contact. The direction and the p-values are read from
    the scatter plots of Supplementary Figure 4F, where most points lie above the diagonal; the peer
    review file says the effect of adding whiskers was more notable for LoW.
  statistics:
  - about: single against multi-whisker LoW
    test: two-sided paired Wilcoxon signed rank test
    p: 0.000003
    n: 33 neurons from 3 mice
  - about: two-whisker against six-whisker LoW
    test: two-sided paired Wilcoxon signed rank test
    p: 0.0000012
    n: 33 neurons from 1 mouse
  criterion: >-
    As claim figs4e-gow-whisker-number, for LoW movements. Reproduced when the response to the loss of
    more whiskers is larger at p < 0.05 in both groups; partially reproduced when in one.
  depends_on:
  - tactile-responsive-fraction
- id: fig3e-external-over-self-gow
  statement: Neurons respond more strongly to externally generated than to self-generated gains in whisker
    contact.
  source: Results, SC neurons prefer external over self-generated gains in whisker contact, paragraph 2;
    Figure 3C and 3E
  quote: Overall, population firing rates were significantly greater during external-GoW stimulation ( p = 6e
    − 13 , Wilcoxon signed rank test, 4 mice, 139 neurons
  statistics:
  - test: two-sided Wilcoxon signed rank test
    p: 6.0e-13
    n: 139 neurons from 4 mice
  criterion: >-
    For each neuron, the mean rate in the 50 ms after touch onset minus its baseline (Methods, Self-GoW and
    external-GoW). For external touches the baseline is the pre-touch, free-whisking window; for self
    touches it is the rate during self-motion, when the animal goes from rest to locomotion while
    whisking in air. A two-sided Wilcoxon signed rank test over neurons (Fig. 3e legend). Reproduced
    when external is greater at p < 0.05. External touches are those started during protraction, without
    trials where the surface pushed against a protracted whisker (Results); self touches are the first
    touch after quiescence. Touch onsets were taken from video by hand; deposited touch times are used if
    there are any, and otherwise onsets from whisker curvature and position, for which the paper gives
    no threshold. Open is the length of both baseline windows. Readings are (a) 50 ms, equal to the
    touch window and as the Methods give for Fig. 4, and (b) for self touches, the whole period of
    self-motion in air. Neurons are the tactile responsive ones (Reporting Summary, Data exclusions). The
    paper does not say how they were classed in this experiment; readings are (i) the classes of claim
    tactile-responsive-fraction on the surface movement and (ii) all single units.
- id: figs5d-pretouch-rates-equal
  statement: Firing rates before touch do not differ between externally and self-generated gains in contact.
  source: Supplementary Figure 5D; Results, SC neurons prefer external over self-generated gains in whisker
    contact, paragraph 2
  quote: Scatter plots of baseline and GoW firing rates during self- and external-GoW stimulation (twosided
    Wilcoxon signed rank test, p = 0.81 for pre-touch
  statistics:
  - about: pre-touch firing rate, external against self
    test: two-sided Wilcoxon signed rank test
    p: 0.81
    n: 139 neurons from 4 mice
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed rank test over neurons of
    the raw rate before touch, external against self. Reproduced when p is 0.05 or more; not reproduced
    when below. The median difference is given either way. The pre-touch window is open, with the
    readings of claim fig3e-external-over-self-gow; the outcome is that of the 50 ms window, the only
    pre-touch length the Methods give, and the other is shown as a variant.
  depends_on:
  - fig3e-external-over-self-gow
- id: figs5e-raw-touch-rates
  statement: Raw firing rates after touch, without baseline subtraction, are also higher for externally than
    for self-generated gains in contact.
  source: Supplementary Figure 5E
  quote: Scatter plots of baseline and GoW firing rates during self- and external-GoW stimulation (twosided
    Wilcoxon signed rank test, p = 0.81 for pre-touch, p=2e-10 for touch response, 4 mice, 139 neurons)
  statistics:
  - about: firing rate during touch, external against self
    test: two-sided Wilcoxon signed rank test
    p: 2.0e-10
    n: 139 neurons from 4 mice
  criterion: >-
    The rate in the 50 ms after touch onset (Methods, Self-GoW and external-GoW), not baseline subtracted,
    for the touches and neurons of claim fig3e-external-over-self-gow. Reproduced when external is
    greater by a two-sided Wilcoxon signed rank test over neurons at p < 0.05.
  depends_on:
  - fig3e-external-over-self-gow
- id: fig3d-curvature-similar
  statement: Whisker curvature is nearly identical for externally and self-generated gains in contact, so
    stimulus strength does not explain the difference in response.
  source: Results, SC neurons prefer external over self-generated gains in whisker contact, paragraph 2;
    Figure 3D; Supplementary Figure 5A
  quote: Whisker curvature between both conditions was nearly identical, indicating that differences in
    stimulus strength did not cause this effect
  criterion: >-
    A claim of absence for which the paper reports no test. The z-scored Menger curvature of the whisker
    (Methods, Whisker tracking and kinematics) is aligned to touch onset for the touches of claim
    fig3e-external-over-self-gow. The mean curvature in the 50 ms after onset, the window of the
    neural response, is compared between external and self touches with the two-sided Mann-Whitney U-test
    that Fig. 3f and 3g use for the same touches, borrowed. Reproduced when p is 0.05 or more over all
    touches; not reproduced when below. Each mouse is shown apart, as in Supplementary Fig. 5a, with the
    traces from 50 ms before to 100 ms after onset. Open is the reference for the z-score; use the
    mouse's curvature over the recording and say so.
  depends_on:
  - fig3e-external-over-self-gow
- id: figs5c-angle-no-correlation
  statement: The angle of the whisker at touch onset is not correlated with the size of the external-GoW
    response, in any of four mice (R of 0.12, 0.10, 0.07 and 0.10).
  source: Supplementary Figure 5C (R values printed in the figure); Results, SC neurons prefer external over
    self-generated gains in whisker contact, paragraph 2
  quote: The angle of the whisker at touch onset had no influence on the external-GoW response
  criterion: >-
    A claim of absence. The paper's measure is the Pearson correlation, for each mouse, over external
    touches, of the whisker angle at touch onset with the population mean firing rate
    (Supplementary Fig. 5c); it prints R and no p-value. The rate is that in the 50 ms after touch onset
    (Methods, Self-GoW and external-GoW). Reproduced when the correlation has p of 0.05 or more (the
    paper's alpha elsewhere) in all four mice; not reproduced when any is below. R is compared with the
    printed values, which are not given as expected because the figure does not match them to named
    mice.
  depends_on:
  - fig3e-external-over-self-gow
- id: fig3f-external-faster-rate
  statement: Mice spent slightly less time without touch before an external than before a self-generated gain
    in contact, so adaptation would predict a smaller external response, the opposite of what was seen.
  source: Results, SC neurons prefer external over self-generated gains in whisker contact, paragraph 2;
    Figure 3F
  quote: Overall, the external-GoW stimulus occurred at a marginally faster rate (Mann–Whitney, p = 0.04
  statistics:
  - test: two-sided Mann-Whitney U-test
    p: 0.0351
    n: 108 external touches and 38 self-touches from 4 mice
  criterion: >-
    The time without touch before each touch of claim fig3e-external-over-self-gow, external against self,
    by a two-sided Mann-Whitney U-test over touches pooled across mice (Fig. 3f legend). Reproduced when
    the external median is lower at p < 0.05. The time is that from the end of the last contact to the
    touch; for external touches the last contact is before the surface left the whisker field. The paper
    does not say this in more detail. The four mice are shown apart (Supplementary Fig. 5b prints p of
    0.58963, 0.10321, 0.32831 and 0.030331).
  depends_on:
  - fig3e-external-over-self-gow
- id: fig3g-run-speed-differs
  statement: Running speed at touch onset differs between external and self-generated touches; the animal is
    already running at external touches and is starting to run at self-generated ones.
  source: Figure 3G; Results, Self-generated stimulus history controls transient response magnitude,
    paragraph 1
  quote: In the external-GoW condition, the animal was already locomoting, yet in the self-GoW condition,
    the animal was transitioning into locomotion
  statistics:
  - test: two-sided Mann-Whitney U-test
    p: 4.6e-7
    n: 108 external touches and 38 self-touches from 4 mice
  criterion: >-
    Treadmill speed at onset of the touches of claim fig3e-external-over-self-gow, by a two-sided
    Mann-Whitney U-test over touches (Fig. 3g legend). Reproduced when external speed is higher at p <
    0.05. The direction is that of the quoted sentence. Open is the time over which speed is measured;
    readings are (a) the encoder sample at onset and (b) the mean in the 50 ms after onset, the
    window of the neural response.
  depends_on:
  - fig3e-external-over-self-gow
- id: fig4d-external-over-self-matched
  statement: With locomotion and whisking matched, the response to an unexpected, externally generated touch
    is larger than to a repeated, self-generated touch of the same object.
  source: Results, Self-generated stimulus history controls transient response magnitude, paragraph 2;
    Figure 4B to 4D
  quote: On average, the external-GoW response, which followed free-whisking, was significantly greater than
    the self-GoW response that followed a bout of active touch (Fig. 4b–d , p = 2e − 11 , n = 74, two-sided
    Wilcoxon signed rank test)
  statistics:
  - test: two-sided Wilcoxon signed rank test
    p: 2.0e-11
    n: 74 neurons from 2 mice
  criterion: >-
    For each neuron, the post-touch minus the pre-touch firing rate in a 50 ms window (Methods, Expected and
    unexpected touch), averaged over external touches (the first touch after the object enters) and over
    self touches (the first touch of each later whisking bout, Results). A two-sided Wilcoxon signed
    rank test over neurons. Reproduced when external is greater at p < 0.05. Touch onsets are deposited
    times if there are any, and otherwise come from whisker curvature and position, for which the
    paper gives no threshold. How the 74 neurons were selected is open; readings are (a) the tactile
    responsive ones (Reporting Summary, Data exclusions), by an ANOVA as in claim
    tactile-responsive-fraction with windows set from touch onset, and (b) all single units.
- id: fig4c-kinematics-matched
  statement: Whisker position and curvature at touch are identical for external and self-generated touches in
    the matched experiment.
  source: Results, Self-generated stimulus history controls transient response magnitude, paragraph 2;
    Figure 4C
  quote: Touch kinematics (whisker position and curvature) were identical between the external- and self-GoW
    conditions
  criterion: >-
    A claim of absence for which the paper reports no test. Mean whisker position and mean curvature in the
    50 ms after onset of the touches of claim fig4d-external-over-self-matched are compared, external
    against self, with the two-sided Mann-Whitney U-test that Fig. 4e uses for the same touches,
    borrowed. Reproduced when both have p of 0.05 or more; partially reproduced when one does. The
    aligned mean traces are shown.
  depends_on:
  - fig4d-external-over-self-matched
- id: fig4d-self-response-scales
  statement: Neurons with a larger response to self-generated touch are more strongly modulated by external
    touch.
  source: Results, Self-generated stimulus history controls transient response magnitude, paragraph 2;
    Figure 4D
  quote: Neurons with a larger self-GoW response were more strongly modulated by external-GoW stimulation
  criterion: >-
    The paper reports no test and refers to the scatter plot of Fig. 4d. Over the neurons of claim
    fig4d-external-over-self-matched, the Pearson correlation (the paper's correlation measure,
    Supplementary Fig. 5c, borrowed) of the self-GoW response with the external-GoW response.
    Reproduced when it is positive at p < 0.05. "More strongly modulated" can also be read as a larger
    difference between the external and self responses; the correlation of the self response with that
    difference is the second reading.
  depends_on:
  - fig4d-external-over-self-matched
- id: fig4e-repetition-rate-equal
  statement: In the matched experiment the time without touch before external and self-generated touches does
    not differ, so sensory adaptation does not explain the larger external response.
  source: Results, Self-generated stimulus history controls transient response magnitude, paragraph 2;
    Figure 4E
  quote: Importantly, repetition rate was equivalent between external- and self-GoW stimulation, indicating
    that sensory adaptation could not explain the larger external-GoW response (Fig. 4e , p = 0.17,
    Mann–Whitney)
  statistics:
  - test: two-sided Mann-Whitney U-test
    p: 0.17
    n: 28 external-GoWs and 40 self-GoWs from 2 mice
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Mann-Whitney U-test of the time without
    touch before external against self touches (Fig. 4e legend), for the touches of claim
    fig4d-external-over-self-matched. Reproduced when p is 0.05 or more; not reproduced when below.
    Both medians are given either way.
  depends_on:
  - fig4d-external-over-self-matched
- id: fig5e-transient-habituation
  statement: The transient response decreases linearly with repetition of external gains in contact, across
    the population of transient neurons.
  source: Results, External motion history controls transient response magnitude, paragraph 1; Figure 5C to 5E
  quote: The linear rate of transient response habituation was consistent across the population (Fig. 5e ,
    223 transient neurons, 8 mice, p = 2e − 12
  statistics:
  - test: one-sided t-test on regression slopes
    p: 2.0e-12
    n: 223 neurons from 8 mice
  criterion: >-
    For each transient neuron (claim tactile-responsive-fraction), a linear regression (MATLAB fitlm) of its
    firing rate in the transient window on the repetition number of one GoW movement of the experiment
    (Methods, Stimulus repetition; Results). Neurons that drift are left out, which are those whose
    baseline rate differs between the first 10 and the last 10 trials by a Wilcoxon signed rank test. A
    one-sided one-sample t-test of the slopes against zero, for slopes below zero. Reproduced when p <
    0.05. The Methods give no alpha for drift; use the paper's 0.05. Open is which GoW movement is
    used in a mouse that has several. Fig. 5a uses the return of the second stimulus. Readings are
    (a) the GoW movement with the largest population response and (b) each GoW movement in turn. Open too
    is whether the first and last 10 trials are of all trials or of the selected movement; both are
    readings.
  depends_on:
  - tactile-responsive-fraction
- id: fig5e-self-response-stable
  statement: Activity related to self-generated touch does not decrease with repetition of the stimulus.
  source: Results, External motion history controls transient response magnitude, paragraph 1; Figure 5D and 5E
  quote: the magnitude of the transient response linearly decayed with increasing external-GoW repetitions,
    while activity related to self-generated touch was stable ... 98 self-responsive neurons, p = 0.64,
    one-sided t -test
  statistics:
  - test: one-sided t-test on regression slopes
    p: 0.64
    n: 98 neurons from 8 mice
  criterion: >-
    A claim of absence, judged on the paper's test. As claim fig5e-transient-habituation, for sustained
    neurons and their rate in the sustained window (Methods, Stimulus repetition), with a one-sided
    t-test of the slopes for a decrease. Reproduced when p is 0.05 or more; not reproduced when below.
    The mean slope is given either way. The choice of movement and trials is the one adopted in claim
    fig5e-transient-habituation; the others are variants.
  depends_on:
  - tactile-responsive-fraction
  - fig5e-transient-habituation
- id: fig5-gow-interval
  statement: External gains in contact were about 1 minute apart (67 ± 5 s), too far apart for low-level
    sensory adaptation to explain habituation.
  source: Results, External motion history controls transient response magnitude, paragraph 1
  quote: Habituation was unlikely caused by low-level sensory adaptation since the average interval between
    each external-GoW stimulus was around 1 min (67 ± 5 s, 8 mice)
  expected:
    quantity: mean interval between external-GoW stimuli, over mice
    value: 67
    tolerance: 5
    unit: s
  criterion: >-
    Tolerance is the paper's stated spread. For each mouse, the mean time between successive GoW stimuli,
    then the mean over the 8 mice of claim fig5e-transient-habituation. "Each external-GoW stimulus" is
    read as (a) the GoW movement selected for the regression or (b) any GoW movement. Reproduced when
    the mean is within tolerance under a reading.
  depends_on:
  - fig5e-transient-habituation
- id: fig5b-whisking-stable
  statement: Whisker position during the transient response does not change notably with stimulus repetition.
  source: Results, External motion history controls transient response magnitude, paragraph 1; Figure 5B
  quote: Across the population (8 mice), there was no notable change in whisking
  criterion: >-
    A claim of absence for which the paper reports no test. The measure is the paper's, the mean normalized
    whisker position in the transient window at each repetition, scaled to its range as (X - Xmin) /
    (Xmax - Xmin) (Methods, Stimulus repetition). The test is borrowed from Fig. 5e, a linear regression
    on repetition for each mouse and a t-test of the slopes against zero over the 8 mice, made two-sided
    because the paper names no direction. Reproduced when p is 0.05 or more; not reproduced when below.
    The mean slope is given either way.
  depends_on:
  - fig5e-transient-habituation
- id: fig5f-spike-amplitude-stable
  statement: Spike waveform amplitude is stable over stimulus repetitions, so loss of spikes does not explain
    habituation.
  source: Results, External motion history controls transient response magnitude, paragraph 1; Figure 5F
  quote: Spike waveform amplitude was stable in our recordings, indicating that a progressive decrease in
    spike detection cannot explain these effects
  criterion: >-
    A claim of absence for which the paper reports no test. The measure is the paper's, the normalized
    amplitude of the spikes in the transient window at each repetition, averaged, from the
    amplitudes.npy output of Phy and scaled to its range (Methods, Stimulus repetition). The test is
    borrowed from Fig. 5e as in claim fig5b-whisking-stable. Reproduced when p is 0.05 or more over the
    8 mice; not reproduced when below. It needs an amplitude or waveform for each spike.
  depends_on:
  - fig5e-transient-habituation
- id: figs6c-external-habituation
  statement: In the matched touch experiment, the response to external touch also decreases with repetition.
  source: Supplementary Figure 6C
  quote: Slope of the linear regression for each response type (40 external responses, p = 5e-4;14
    self-responses, p = 0.08; 2 mice, one-sided t-test)
  statistics:
  - about: slope of external responses
    test: one-sided t-test
    p: 0.0005
    n: 40 external responses from 2 mice
  criterion: >-
    A linear regression of firing rate on repetition for each neuron and a one-sided t-test of the slopes for
    a decrease (Supplementary Fig. 6b, c), with the drift exclusion of claim fig5e-transient-habituation.
    Reproduced when p < 0.05. The response windows and the selection of the 40 neurons are not given for
    this experiment. Readings of the window are (a) the 50 ms after touch onset (Methods, Expected and
    unexpected touch) and (b) a transient window marked on the population average aligned to touch, as
    in claim tactile-responsive-fraction. Neurons are those whose rate in the window is above their
    baseline and sustained rates by the test of that claim.
  depends_on:
  - fig4d-external-over-self-matched
- id: figs6c-self-stable
  statement: In the matched touch experiment, the slope of the self-generated response with repetition is not
    significantly below zero.
  source: Supplementary Figure 6C
  quote: Slope of the linear regression for each response type (40 external responses, p = 5e-4;14
    self-responses, p = 0.08; 2 mice, one-sided t-test)
  statistics:
  - about: slope of self-generated responses
    test: one-sided t-test
    p: 0.08
    n: 14 self-responses from 2 mice
  criterion: >-
    A claim of absence, judged on the paper's test, the one-sided t-test of claim
    figs6c-external-habituation applied to the slopes of the persistent self-generated response
    (Supplementary Fig. 6b). Reproduced when p is 0.05 or more; not reproduced when below. The mean slope
    is given either way. The window is not given for this experiment; use 300 ms starting 1 s after
    the transient window ends, as the Methods define the sustained response, and say so.
  depends_on:
  - figs6c-external-habituation
- id: fig6a-decoding-accuracy
  statement: Population activity in one mouse classifies the surface as center, rostral or caudal with up to
    99% accuracy, highest during external motion.
  source: Results, The transient response encodes the direction of external motion, paragraph 1; Figure 6A
  quote: we discovered that SC activity accurately classified surface location (center, rostral, or caudal),
    with the highest accuracy during external motion, as shown in one example mouse (Fig. 6a , 99% accuracy,
    76 neurons)
  expected:
    quantity: peak decoding accuracy, example mouse
    value: 99
    tolerance: 9.9
    unit: "%"
  criterion: >-
    The decoder, which the other decoding claims reuse, is from Methods, Surface movement statistical
    classifier. A support vector machine of the Neural Decoding Toolbox predicts rostral, caudal or
    center from the z-scored rates of the tactile responsive neurons of one mouse, in 150 ms bins every
    20 ms, with 10-fold cross-validation, 50 resample runs and zero-one loss. The toolbox defaults settle
    what the Methods leave out (repository and commit in the opening comment). They are a linear kernel,
    C of 1 and all-pairs voting (libsvm_CL), z-scoring from the training folds
    (zscore_normalize_FP), and one trial of each location per fold, drawn for each neuron independently
    (basic_DS, pseudo-populations). Two of these could have been set otherwise without the
    paper saying so, and are readings. They are (a) the defaults, and (b) trials kept simultaneous, with as many
    trials per fold as the rarest location allows. The accuracy is read as the peak of the curve after
    movement onset. Reproduced when it is within tolerance and falls while the surface moves or in the
    mouse's transient window. The mouse is not named; it is the one with 76 (Results) or 75 (legend)
    tactile responsive neurons, or the closest count. In mice with a fourth location outside the
    whisker field, only the three locations the paper names are classes.
  depends_on:
  - tactile-responsive-fraction
- id: fig6a-chance-before-motion
  statement: Before external motion starts, decoding accuracy is at chance, so activity does not predict the
    coming movement.
  source: Results, The transient response encodes the direction of external motion, paragraph 1; Figure 6A
  quote: Before the start of external motion, classification accuracy was at chance, indicating that neural
    activity could not predict the upcoming surface movement
  criterion: >-
    The paper reports no test. The decoder of claim fig6a-decoding-accuracy, on 150 ms bins that end before
    movement from the center starts. Chance is one third, for three locations. Reproduced when the mean
    accuracy over these bins, from 500 ms before movement (the span plotted in Supplementary Fig. 7), is
    within 10% of chance (30.0 to 36.7%), the registry's usual tolerance, in the example mouse; the
    other mice are shown.
  depends_on:
  - fig6a-decoding-accuracy
- id: fig6b-self-persistent-external-transient
  statement: Neurons activated by self-generated touch encode surface location persistently, while neurons
    selective for external motion encode it equally well but only during movement.
  source: Results, The transient response encodes the direction of external motion, paragraph 1; Figure 6B
  quote: In neurons that were activated by self-generated touch, classification accuracy was persistently
    high, revealing a stable representation of object location in this population (Fig. 6b , 30 neurons, 1
    mouse). In neurons selective to external motion (transient responsive), classifier accuracy was equally
    high, but only during surface movement
  criterion: >-
    The paper reports no test. The decoder of claim fig6a-decoding-accuracy, in the same mouse, on
    self-responsive (sustained) and external selective (transient) neurons apart. A neuron can meet both
    definitions of the Methods. The counts of Fig. 6d and Supplementary Fig. 7 (59 and 22 make 81, 96
    and 166 make 262, 33 and 116 make 149) show that the groups do not overlap and cover all
    responsive neurons, so external selective means transient and not sustained. Reproduced when the
    peak accuracy after movement onset of the external selective group is within 10% of that of the
    self-responsive group (the registry's usual tolerance, for "equally high"), and in the sustained
    window (300 ms starting 1 s after the transient window) the self-responsive group is the more
    accurate and the external selective group is below its own peak by more than 10%. Partially
    reproduced when only one of the two parts holds. The neuron counts differ between the Results (30
    and 46) and the legend (29 and 34) and are not judged.
  depends_on:
  - fig6a-decoding-accuracy
- id: fig6d-accuracy-follows-contact-change
  statement: Decoding from external selective neurons is best in mice where every movement gained or lost
    whisker contact (94 ± 5%), lower where half did (71 ± 7%) and lowest where none did (56 ± 3%); without
    contact changes these neurons carry almost no information about external movement.
  source: Results, The transient response encodes the direction of external motion, paragraph 1; Figure 6C
    and 6D
  quote: We found that classifier accuracy was highest between surface locations that gained/lost whisker
    contact (Fig. 6c, d , Supplementary Fig. 7 , GoW/LoW in all movements ... 94 ± 5% accuracy, 2 mice;
    GoW/LoW in half ... 71 ± 7%, 6 mice; GoW/LoW in no movements ... 56 ± 3%, 4 mice). Transient responsive
    neurons had almost no information about external movements that did not gain or lose whisker contact
  expected:
  - quantity: accuracy, GoW/LoW in all movements
    value: 94
    tolerance: 5
    unit: "%"
  - quantity: accuracy, GoW/LoW in half of all movements
    value: 71
    tolerance: 7
    unit: "%"
  - quantity: accuracy, GoW/LoW in no movements
    value: 56
    tolerance: 3
    unit: "%"
  criterion: >-
    Tolerances are the paper's stated spreads. The decoder of claim fig6a-decoding-accuracy for each mouse
    on its external selective neurons (claim fig6b-self-persistent-external-transient), averaged over
    the mice of each group (2, 6 and 4 mice; 59, 96 and 33 neurons). How one accuracy is taken from
    the curve is open. Readings are (a) the peak of the group's mean curve after movement from the
    center starts, (b) the mean of each mouse's own peak, and (c) the mean accuracy in the transient
    window. Which neurons the numbers of the Results refer to is also open, since they cite both Fig. 6d
    (external selective) and Supplementary Fig. 7a (all responsive neurons); both are readings.
    Reproduced when all three values are within tolerance under one reading. Partially reproduced when
    the order of the groups holds but a value is outside. Chance is 33.3%, so the paper's own 56% is
    above it, and "almost no information" is not judged apart from the numbers.
  depends_on:
  - fig6a-decoding-accuracy
  - fig6b-self-persistent-external-transient
- id: figs7b-self-code-persists
  statement: Averaged across mice, self-responsive neurons carry a persistent code for surface location that
    outlasts the external motion.
  source: Supplementary Figure 7B and its title
  quote: Persistent self-generated neural code for surface location
  criterion: >-
    The paper reports no test. The decoder of claim fig6a-decoding-accuracy for each mouse on its
    self-responsive neurons, averaged over the mice of each group of claim
    fig6d-accuracy-follows-contact-change (22, 166 and 116 neurons). Reproduced when the mean accuracy
    in the last 300 ms of the first second after movement from the center (the span plotted) is above
    36.7%, chance plus 10%, in all three groups; partially reproduced when in one or two. The length of
    the span is that of the paper's sustained window, which itself starts after the plotted second.
  depends_on:
  - fig6a-decoding-accuracy
  - fig6d-accuracy-follows-contact-change
- id: figs8d-whisker-map
  statement: In one recording where rostral and caudal movements gained contact with different whiskers (C3
    and C1), each preferentially activated a different part of the superior colliculus, which is evidence
    for a map of whisker space.
  source: Results, The transient response encodes the direction of external motion, paragraph 1;
    Supplementary Figure 8C and 8D
  quote: We found evidence for such a map in one of our recordings where the rostral and caudal surface
    movements gained contact with different whiskers and preferentially activated their corresponding brain
    areas
  criterion: >-
    The paper shows one mouse (30, 23 and 43 neurons on the anterior, middle and posterior shanks) and reports
    no test. The population averaged z-scored rate of each shank's neurons for C1 GoW and C3 GoW
    (Supplementary Fig. 8d). Reproduced when the peak response to C1 GoW is larger on the
    posterior than the anterior shank and the peak response to C3 GoW is larger on the anterior than the
    posterior, the direction the figure shows. Partially reproduced when one of the two holds. Open is
    the reference for the z-score; use the period before movement onset and say so. The mouse is not
    named; it is to be found from its shank counts and whisker labels.
EOF
python tools/claims_check.py claims/chinta-2023.yaml paper/10.1038-s41467-023-41755-z.txt; grep -nP '—|\brather\b' claims/chinta-2023.yaml; git status --short
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/chinta-2023.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')],sum(len(c.get('statistics',[])) for c in d))
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/chinta-2023.yaml';s=open(p).read()
for a,b in [("treadmill, naive and unrewarded.","treadmill, not seeking reward."),
("""The time is that from the end of the last contact to the
    touch; for external touches the last contact is before the surface left the whisker field. The paper
    does not say this in more detail.""","""The paper does not define the time
    further; the plain meaning is from the end of the last contact with the surface to the touch, and
    using it is an assumption.""")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/chinta-2023.yaml paper/10.1038-s41467-023-41755-z.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/chinta-2023.yaml` is written, with 38 claims. Every quote was found in the text and the schema check passes. The checker still exits non-zero on four p-values (0.9, 0.13, 3e-6, 1.2e-6). They are printed only inside Supplementary Figs. 1c, 4e and 4f; I read them by eye from the PDF, and the sources say so.

**Text read**
- I read the version of record (PubMed Central, PMC10542789), including the Methods, Supplementary Figs. 1 to 8, the peer review file, the movie descriptions and the Reporting Summary.
- The paper links no analysis code; it is available on request. I read the Neural Decoding Toolbox it names (commit `bcc081ca`) for decoder defaults; the paper does not give the version used.
- From the archive I read the title, description and version page. That page also shows a summary (14 files, 14 subjects, variable types), which no criterion uses.

**Counts**

| Item | Claims |
|---|---|
| Quote | 37, plus 1 marked `inferred` (Supplementary Fig. 4f) |
| Statistics | 15 (18 tests) |
| Expected values | 9 |
| Criterion | 38 |

**Contradictions in the paper**
- **Fig. 2c:** the Results say the transient response is larger, but the legend gives it the smaller mean (10.4 against 17.7 spikes/s) and prints "p = 526". The size claim has two readings, labels as printed or exchanged. The direction claim follows the Results.
- **Fig. 6a, b:** neuron counts differ between text and legend (76, 30 and 46 against 75, 29 and 34), so they are not judged.

**Details left open, with the readings named**
- **Contact changes:** the paper does not list which movements gained or lost a whisker in each mouse. Dataset labels come first; otherwise only movements to and from the location outside the whisker field are settled.
- **Transient window:** it was marked by eye. The readings are the troughs around the population peak, or 500 ms after movement onset.
- **Responsive neurons:** movements are tested singly or pooled, by ANOVA alone or with the post hoc classes, and the percentage is a mean over mice or a pooled share.
- **Firing rates and preference:** rates are raw or baseline-subtracted, and there are three definitions of the preferred stimulus.
- **Figs. 3 and 4:** open points are baseline window length, how neurons were selected, and touch onset, which has no stated threshold.
- **Habituation:** open points are which contact-gaining movement is used, and which trials the drift test covers.
- **Decoding:** trials are drawn independently or kept simultaneous, accuracy is read from the curve in three ways, and all neurons or only external-selective ones are used.
- **Findings with no reported test:** 13 criteria say so. They borrow the paper's closest test or, for decoding and a few others, use a stated rule of mine. The second reader should check these first.

**Missing**
- The main-paper PDF is not stored, so I did not see main Figs. 1 to 6. The publisher's site returned an error page, and the command for a second source was denied because it included a file deletion.
- The Source Data file is not stored either. It could settle the Fig. 2c labels and the p-values read by eye.

## End of run

20 turns, 5 minutes, $2.15 at API prices, result: success.
