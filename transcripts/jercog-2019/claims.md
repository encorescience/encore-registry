# jercog-2019 · claims · run 49213718137

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools; cat claims/fouke-2025.yaml
```

```
<persisted-output>
Output too large (74.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/efd3beeb-dac3-47e4-a823-07eca02a5265/tool-results/bme15g99h.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper claims tools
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
[... 505 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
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

**Agent calls Bash**

```bash
wc -l paper/*.txt; cat paper/hc-22.data-description.txt | head -80; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-019-10139-7.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls schemas; python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"; cat papers/datasets/jercog-2019.yaml 2>/dev/null
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[6000:])"; head -40 claims/tingley-2021.yaml
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 173 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/jercog-2019.yaml",
 "content": "# Claims for Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott & Kandel (2019), Nature Communications\n# 10, 2333, doi:10.1038/s41467-019-10139-7, on CRCNS hc-22.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-14,\n# protocol pilot-20 as stated in docs/protocol.md (Reader).\n#\n# Text read: the version of record (PMC6536526, Europe PMC full-text XML, as supplied under\n# paper/), with Results, figure legends of Figures 1 to 3, Methods and Data availability, and the\n# Supplementary Information PDF (legends of Supplementary Figures 1 to 9). No PDF of the main\n# article was supplied, so the figures were not seen. The extraction dropped the display\n# equations of the Methods (the spatial information formula, the model equation, the variance\n# explained formulas of Fig. 1a and Fig. 2c), and the last Methods paragraph (\"In Fig. 2c, we\n# compared ... and\") stops mid-sentence. The model equation is given in words in the Results\n# (R(x, y, H) = alpha + g cos(theta - theta_p)); the variance explained formulas are missing, and\n# the criteria that need them name readings. The Source Data file was not supplied and is not\n# used.\n#\n# Code: the paper links no analysis code (Data availability names only the Source Data file and\n# CRCNS hc-22). The fits used MATLAB fminsearch (Methods, Model fitting). Every method below is\n# from the Results, the Methods or the legends.\n#\n# Data the paper used. 12 male C57BL/6J mice, 4 to 6 months old, tetrodes in dorsal CA1 (4 mice\n# one drive of 4 tetrodes in the right hemisphere, 8 mice two drives, one per hemisphere).\n# Recorded daily, 4 sessions of 10 min per environment, over 7 to 10 days; sessions of a day\n# concatenated (40 min) per environment. Three environments about 50 cm wide with 40 cm walls\n# and a cue card at the same room orientation (\"north\" on the plots): A, a square with black walls,\n# white floor, ground vanilla cookie and a pellet about 10 cm from the S-E corner; B, a circle with\n# black walls and brown textured floor and cocoa puffed rice; C, a white circle without food. All\n# analyses are in Environment A unless stated (Methods, Experimental methods). 1244 neurons were\n# recorded and 697 analysed (Results, paragraph 1). Measured variables: spike times of sorted\n# units (KlustaKwik and Klusters), position of the animal from two head-stage LEDs, tracked at\n# 30 Hz (the rate follows from the 1/30 s sampling the Methods give). The data description of\n# hc-22 names the same 12 mice and three environments and gives 1326 neurons in the dataset, a\n# count the paper does not report.\n#\n# Method common to the criteria (Results, HD modulation, paragraphs 1, 3 and 4; Methods, Data\n# analysis), cited once here and referred to as \"the common method\".\n# - Frames kept when the animal moved faster than 4 cm/s. Cells kept when their mean rate over\n#   the 4 sessions of a day exceeds 0.1 Hz.\n# - Heading H is the direction of the displacement between two positions 1/30 s apart, measured\n#   from the room direction of the cue card. The 50 by 50 cm enclosure is divided into 10 by 10\n#   bins of 5 cm, and H into 10 bins of 36 degrees.\n# - r(x, y, H) is the mean spike count per frame in the bin times 30 (spikes per s); \"firing rates\n#   ... were averaged across multiple occupancies\". Open (could change the outcome a little):\n#   (a) the mean over visits of each visit's rate, as the Methods read; (b) total spikes over total\n#   time in the bin.\n# - r(x, y) is the average of r(x, y, H) over H, and R(x, y, H) = r(x, y, H)/r(x, y). Spatial bins\n#   are used only when r(x, y) > 0.5 Hz, and only bins occupied at least 500 ms on at least 4\n#   separate visits. Open: (a) the occupancy rule applies to each (x, y, H) bin, as the Results say\n#   (\"each spatial and angular bin\"); (b) it applies to the spatial bin, as the Methods say\n#   (\"at least 500 ms in each spatial bin over at least 4 different visits\"). In both, 500 ms is\n#   the total over the visits. How an angular bin that fails the rule enters the average over H is\n#   not said; the readings are to drop it from the average and from the vector sum, or to drop the\n#   whole spatial bin.\n# - HD tuning strength of a neuron. For each used spatial bin, the 10 unit vectors at the angular\n#   bin centres weighted by R(x, y, H) and summed; the length of the sum, averaged over the used\n#   spatial bins. Whether the sum is divided by the number of angular bins is not said; it does not\n#   change any comparison with the shuffle, and dividing by 10 is used as a standard choice.\n# - HD shuffle (Methods, shuffling procedure 2). The heading angles are permuted across the time\n#   samples of the session, without replacement, positions and spikes kept, 1000 times; the mean\n#   of the shuffled tuning strengths and its 95% limit per neuron. Open: the limit is (a) the 95th\n#   percentile or (b) the 97.5th percentile (upper bound of a two-sided 95% interval).\n# - Neuron selection, open. The 697 neurons \"satisfied a set of minimal response and sampling\n#   criteria\" not listed in full. Readings: (a) the cells above 0.1 Hz with at least one used\n#   spatial bin; (b) the cells that also meet the model-fitting rule (at least 20 used spatial bins\n#   and a range of more than 50 degrees of headings \"to which the cell is responsive\", Methods,\n#   Model fitting); (c) cells with more than 400 spikes in the 40 min, the place-cell rule. Each\n#   per-neuron claim is computed on each reading, and the count is reported.\nschema_version: 2\npaper: doi:10.1038/s41467-019-10139-7\nclaims:\n- id: recorded-and-analysed-neurons\n  statement: 1244 neurons were recorded in dorsal CA1 of 12 mice, and 697 of them met the\n    response and sampling criteria and were analysed.\n  source: Results, HD modulation of place-cells activity, paragraph 1\n  quote: We recorded the activity of 1244 neurons in the dorsal region of both the left and right\n    hippocampi ... in 12 C57BL/J6 mice ... The analysis presented here is based on 697 neurons that\n    satisfied a set of minimal response and sampling criteria\n  expected:\n  - quantity: neurons recorded\n    value: 1244\n    tolerance: 124.4\n  - quantity: neurons analysed in Environment A\n    value: 697\n    tolerance: 69.7\n  criterion: The number of neurons analysed is counted under each reading of the neuron selection\n    in the common method; the claim holds when one reading gives a count within tolerance. The\n    recorded count is the number of distinct units over all mice. Whether 1244 counts units in\n    Environment A alone or in all three environments is not said; both are reported.\n- id: fig1a-spatial-information\n  statement: 69.5% of the neurons have significant spatial information by a circular spike-time\n    shuffle at the 95th percentile.\n  source: Results, HD modulation of place-cells activity, paragraph 2; Methods, Data analysis,\n    paragraphs 2 and 3\n  quote: Responses of most of the recorded neurons were modulated by the location of the animal\n    (Fig. 1a , left), and 69.5% had significant spatial information based on a standard shuffling\n    procedure (95th percentile significance threshold\n  expected:\n    quantity: percentage of neurons with significant spatial information\n    value: 69.5\n    tolerance: 6.95\n    unit: '%'\n  criterion: Spatial information in bits per spike, the Skaggs measure the Methods cite (ref. 22),\n    sum over spatial bins of p(x, y) (r(x, y)/rbar) log2(r(x, y)/rbar), on the 10 by 10 map of the\n    common method (the equation itself is missing from the supplied text). Spike trains of the\n    session circularly shifted by a random interval, 100 times; significant when the actual value\n    exceeds the 95th percentile of the shifts (Methods, Data analysis, paragraph 3). Cells with\n    fewer than 400 spikes in the 40 min are not classified (Methods). The denominator is open; the\n    readings are (a) the analysed neurons under each reading of the common method's selection,\n    (b) the cells with more than 400 spikes. Holds when one reading gives a percentage within\n    tolerance.\n- id: fig1a-place-variance-small\n  statement: Place tuning accounts for a relatively small part of the variance of the activity,\n    typically under 50% and often much less, even for the most significant neurons.\n  source: Results, HD modulation of place-cells activity, paragraph 2; Figure 1a, right\n  quote: Even for the most significant neurons, place tuning accounts for a relatively small\n    percentage of the variance of the recorded activity (typically <50% and often considerably less\n  criterion: The variance explained by place, per neuron, measures how well r(x, y) explains\n    r(x, y, H) over the used bins (Methods, Statistical test for modeled data, paragraph 1); its\n    formula is missing from the supplied text. Readings are (a) 1 minus the sum of squares of\n    r(x, y, H) - r(x, y) over the sum of squares of r(x, y, H) minus its mean, over the used\n    (x, y, H) bins; (b) the same on R, where it reduces to the variance of r(x, y) against the\n    total. Holds when, under one reading, the median over the analysed neurons is below 50%.\n- id: fig1d-hd-tuning\n  statement: 46% of the neurons have heading-direction tuning stronger than the 95% limit of the\n    heading shuffle, and 78% have tuning above the mean of the shuffle, a significant population\n    effect.\n  source: Results, HD modulation of place-cells activity, paragraph 4; Figure 1d; Methods,\n    Statistical test for modeled data, paragraph 3\n  quote: In this analysis, 46% of the recorded neurons had statistically significant (outside the\n    95% confidence interval) HD modulation (Fig. 1d ). In addition, 78% of the cells had HD\n    modulation greater than the average for the shuffled data\n  statistics:\n  - test: chi-square goodness-of-fit test\n    p: 6.0e-14\n    n: 697 neurons\n  expected:\n  - quantity: percentage of neurons with HD tuning above the 95% shuffle limit\n    value: 46\n    tolerance: 4.6\n    unit: '%'\n  - quantity: percentage of neurons with HD tuning above the mean shuffle\n    value: 78\n    tolerance: 7.8\n    unit: '%'\n  criterion: Tuning strength and shuffle as in the common method, on each reading of its\n    neuron selection and of its 95% limit. The Methods give 77% for the second value (shuffling\n    procedure 2); 78% is kept, and 77% lies within its tolerance. The chi-square test compares the\n    \"distributions in the X and Y axes\" of Fig. 1d (actual against mean shuffled strengths); the\n    bins are not given. Readings are (a) a chi-square goodness-of-fit of the histogram of actual\n    strengths against the histogram of mean shuffled strengths, 10 equal bins over their joint\n    range; (b) a chi-square test of the count of neurons above against below the diagonal against\n    an even split. Holds when both percentages are within tolerance under one reading and the\n    chi-square test gives p < 0.001 under one of its readings.\n- id: supfig3-angular-sampling\n  statement: The HD tuning does not come from uneven angular sampling; leaving out spatial bins\n    with poor or biased heading coverage increases the tuning strength.\n  source: Results, HD modulation of place-cells activity, paragraph 5; Supplementary Figure 3\n  quote: we found that omitting spatial bins with poor angular sampling or biased distributions of\n    heading angles from the analysis actually increases HD tuning (Supplementary Fig. 3 )\n  criterion: Per spatial bin, the uniformity of the headings of the animal's visits; the measure is\n    not given. Readings are (a) one minus the resultant length of the headings in the bin; (b) the\n    entropy of the 10-bin heading histogram. Spatial bins are ranked by uniformity and the tuning\n    strength of the common method recomputed with the top 10%, 20%, and so on to 100% of bins\n    (Supplementary Fig. 3b). Holds when, under one reading, the population mean strength with the\n    top 10% of bins exceeds that with all bins, and the mean decreases overall as bins are added\n    (Spearman correlation between the percentage included and the mean below zero).\n- id: supfig4-time-shift\n  statement: HD tuning falls when headings are shifted in time against position and spikes by more\n    than a few hundred milliseconds, so the tuning depends on the actual pairing of heading and\n    location.\n  source: Results, HD modulation of place-cells activity, paragraph 5; Supplementary Figure 4\n  quote: The HD tuning in these surrogate data decreases when the temporal shift is greater than a\n    few hundred milliseconds (Supplementary Fig. 4 )\n  criterion: Headings shifted circularly over the session against positions and spikes (Methods,\n    shuffling procedure 1), at shifts from -0.15 to +5 s (Supplementary Fig. 4); the steps are not\n    given and are taken as every frame to 0.5 s, then every 0.5 s, a standard choice. The\n    population mean tuning strength of the common method at each shift. Holds when the mean at\n    every shift of 0.5 s or more is below the mean at zero shift.\n- id: fig1f-not-behavioural\n  statement: The preferred-heading maps are not explained by the animal's motion; only 13.4% of\n    neurons have maps significantly correlated with the velocity direction and 11.2% with the\n    direction of motion, against 5% expected by chance.\n  source: Results, HD modulation of place-cells activity, paragraph 5; Figure 1e and 1f;\n    Supplementary Figure 5; Methods, shuffling procedure 3\n  quote: with only 13.4% of neurons being significantly different from shuffle (outside the 95%\n    confidence interval, so 5% would be expected; Supplementary Fig. 5 ). We did an additional\n    analysis for the correlation of HD with the animal's direction of motion and obtained similar\n    results (11.2% of cells significantly different from shuffle\n  expected:\n  - quantity: percentage of neurons correlated with velocity direction\n    value: 13.4\n    tolerance: 1.34\n    unit: '%'\n  - quantity: percentage of neurons correlated with direction of motion\n    value: 11.2\n    tolerance: 1.12\n    unit: '%'\n  criterion: Per neuron and spatial bin, the preferred heading vector of the common method against\n    the animal's mean velocity vector and mean unit heading vector in the bin. The measure is open\n    between (a) the dot product, summed over bins (Results) and (b) the correlation per bin,\n    averaged over bins (Methods, shuffling procedure 3), taken as the cosine of the angle between\n    the two vectors. Significant when the actual value lies below the 2.5th or above the 97.5th\n    percentile of 1000 heading shuffles (Methods). The Fig. 1f legend gives 13.4% for direction of\n    motion, the Results and Supplementary Fig. 5 give 13.4% for velocity; the pairing of the two\n    numbers with the two measures is open, and the claim holds when both values are within\n    tolerance under one pairing and one reading, each well below a third of the neurons.\n- id: fig2b-rh-tuning\n  statement: With the fitted reference points, 86% of neurons have reference-heading tuning above\n    the mean of the shuffle and 56% above its 95% limit, a significant population effect.\n  source: Results, Model of HD modulation relative to a reference point, paragraph 2; Figure 2b;\n    Methods, Statistical test for modeled data, paragraph 4\n  quote: Most of the neurons (86%) showed greater RH tuning strength for actual than for shuffled\n    data, and 56% show a significant tuning (outside the 95% confidence interval; Fig. 2b )\n  statistics:\n  - test: chi-square goodness-of-fit test\n    p: 4.0e-15\n  expected:\n  - quantity: percentage of neurons with RH tuning above the mean shuffle\n    value: 86\n    tolerance: 8.6\n    unit: '%'\n  - quantity: percentage of neurons with RH tuning above the 95% shuffle limit\n    value: 56\n    tolerance: 5.6\n    unit: '%'\n  depends_on:\n  - model-fit\n  criterion: RH tuning strength is the vector sum and averaging of the common method applied with\n    the reference-heading angle theta in place of H, at the fitted reference point (Results). How\n    theta is binned is not said; readings are (a) theta computed per spatial and angular bin from\n    the bin centres, the R values summed into the vectors at those angles; (b) theta per frame,\n    rebinned into 10 bins of 36 degrees. The shuffle permutes headings as in the common method,\n    with the reference point kept. Whether the model is refitted to each shuffle is not said;\n    the readings are to keep the fitted point, or to refit. The chi-square readings are those of\n    fig1d-hd-tuning. Holds when both percentages are within tolerance under one reading and the\n    chi-square test gives p < 0.001.\n- id: model-fit\n  statement: Each neuron's directional modulation is fitted by R = alpha + g cos(theta - theta_p),\n    where theta is the angle between the heading and the line to a reference point, with four\n    fitted parameters (g, theta_p and the two coordinates of the reference point).\n  source: Results, Model of HD modulation relative to a reference point, paragraph 1; Methods,\n    Model fitting\n  quote: Specifically, we considered the model R ( x, y, H ) = α + g* cos( θ − θ p ), where we fit 4\n    parameters for each neuron\n  criterion: A method claim used by the claims that follow. Fitted neurons have at least 20 used\n    spatial bins and a range of responsive headings of more than 50 degrees (Methods, Model\n    fitting); \"responsive\" is not defined, and the readings are (a) the span of angular bins with\n    an occupied, used R value; (b) the span of angular bins with R above zero. theta is the angle\n    from the line to the reference point (Methods, theta = arctan((Yref - y)/(Xref - x)), taken as\n    the four-quadrant angle) to the heading H. alpha, per spatial bin, makes the mean of the model\n    over the bin's used angular bins equal to 1 (Results). Squared differences between model and\n    R summed over all used bins, minimized with an unconstrained Nelder-Mead search (MATLAB\n    fminsearch, Methods), started at g = 0, theta_p = 0 and the reference point at the\n    rate-weighted centre of mass of the place map; the model is held above 0 (Methods), taken as a\n    large penalty when any model value is 0 or less. Reported, not judged, is the number of\n    neurons fitted and the share that converge.\n- id: fig2cd-variance-increase\n  statement: Adding reference-heading modulation to place tuning increases the variance explained\n    by up to a factor of 0.6, with a mean fractional increase of 0.12.\n  source: Results, Model of HD modulation relative to a reference point, paragraph 2; Figure 2c and\n    2d\n  quote: The RH modulation of the model increased the variance explained for the recorded neurons\n    by up to a factor of 0.6, with an average fractional increase of 0.12 (Fig. 2d )\n  expected:\n  - quantity: mean fractional increase in variance explained\n    value: 0.12\n    tolerance: 0.012\n  - quantity: largest fractional increase in variance explained\n    value: 0.6\n    tolerance: 0.06\n  depends_on:\n  - model-fit\n  - fig1a-place-variance-small\n  criterion: The fractional change is the change in variance explained due to RH modulation divided\n    by the variance explained by place alone (Figure 2d legend). The model's prediction of\n    r(x, y, H) is r(x, y) times the fitted R; the variance explained formulas are missing from the\n    supplied text and follow the readings of fig1a-place-variance-small. Over the fitted neurons.\n    Holds when both values are within tolerance under one reading.\n- id: other-environments-similar\n  statement: Fits in the two other environments give similar percentages of tuned neurons, so\n    reference-heading modulation is a general property and not specific to one environment.\n  source: Results, Model of HD modulation relative to a reference point, paragraph 2\n  quote: We found similar percentages when we performed fits of data from two other environments\n  depends_on:\n  - fig1d-hd-tuning\n  - fig2b-rh-tuning\n  criterion: The paper gives no numbers for Environments B and C. The analyses of fig1d-hd-tuning\n    and fig2b-rh-tuning are repeated on B and C with the same rules (the circular arenas binned on\n    the same 10 by 10 grid of 5 cm). \"Similar\" is fixed here, as the paper sets no bound; holds\n    when, in both B and C, the four percentages (HD and RH, above the mean and above the 95% limit)\n    are each within 10 percentage points of the Environment A values computed in this attempt,\n    and partially holds when this is so in one of the two.\n- id: fig3b-preferred-angle-zero\n  statement: Preferred reference-heading angles are highly peaked around zero, so modulation is\n    largest when the animal heads toward the reference point.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    1; Figure 3b\n  quote: Preferred RH angles are highly peaked around zero (Fig. 3b ), which means that the maximum\n    modulation occurs when the animal is heading toward the reference point\n  depends_on:\n  - model-fit\n  criterion: The paper reports no test. theta_p of the fitted neurons wrapped to -180 to 180\n    degrees, without changing the sign of g. Fixed here; holds when the 36-degree bin centred on\n    zero is the most populated of 10 bins and a V-test toward zero gives p < 0.05.\n- id: fig3a-negative-modulation\n  statement: Most modulation strengths g are positive, but 38% of neurons have negative g, so their\n    rate is most suppressed when heading toward the reference point.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    1; Figure 3a\n  quote: However, the modulation strengths for 38% of the neurons are negative (Fig. 3a ), which\n    means in this case that the rate is maximally suppressed\n  expected:\n    quantity: percentage of fitted neurons with negative g\n    value: 38\n    tolerance: 3.8\n    unit: '%'\n  depends_on:\n  - model-fit\n- id: fig3c-reference-point-locations\n  statement: Reference points lie inside the enclosure for 64% of neurons, outside but near it for\n    7%, and at distal locations for 29%.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    1; Figure 3c and 3d; Supplementary Figure 7\n  quote: Reference points for 64% of the neurons were inside the enclosure, 7% are outside but near\n    the enclosure, and 29% were distal\n  expected:\n  - quantity: percentage of reference points inside the enclosure\n    value: 64\n    tolerance: 6.4\n    unit: '%'\n  - quantity: percentage of reference points outside but near the enclosure\n    value: 7\n    tolerance: 0.7\n    unit: '%'\n  - quantity: percentage of reference points at distal locations\n    value: 29\n    tolerance: 2.9\n    unit: '%'\n  depends_on:\n  - model-fit\n  criterion: Inside is within the 50 by 50 cm square. The bound between near and distal is open;\n    the Methods (shuffling procedure 5) say distal is beyond 150 cm, and Fig. 3d collapses distal\n    points onto a circle of 150 cm diameter. Readings are (a) distal when farther than 150 cm from\n    the centre of the enclosure; (b) farther than 75 cm. Holds when the three percentages are\n    within tolerance under one reading.\n- id: significant-cells-same-parameters\n  statement: The model parameters of neurons significant in Fig. 1d or 2b have the same ranges and\n    distributions as those of the other neurons.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    1; Figure 3a\n  quote: Model parameters for cells marked as statistically significant in Fig. 1d or 2b showed the\n    same ranges and distributions as for all other neurons\n  depends_on:\n  - model-fit\n  - fig1d-hd-tuning\n  - fig2b-rh-tuning\n  criterion: A claim of absence for which the paper names no test. Fixed here; for g, theta_p and\n    the distance of the reference point from the centre, the significant neurons against the\n    others by a two-sided Kolmogorov-Smirnov test (Kuiper test for theta_p) at p < 0.05. Holds when\n    none of the three differs; the medians are reported either way.\n- id: fig3f-distal-south-east\n  statement: Distal reference points are concentrated in one direction, toward the S-E, which\n    coincides with the exit door of the room; reference points within the box show no angular\n    preference.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    2; Figure 3d to 3f; Methods, shuffling procedure 5\n  quote: The distal reference points we extracted show an angular preference (Fig. 3d–f ), with the\n    density peaking at a direction that coincides with the exit door of the experimental room\n  statistics:\n  - about: distal reference point directions against surrogates\n    test: paired sample t test\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig3c-reference-point-locations\n  criterion: Surrogate reference points are drawn \"with the same distribution as the original\n    data\" (Methods, procedure 5); readings are (a) the actual distances from the centre kept, with\n    angles drawn uniformly; (b) points drawn uniformly within the box and uniformly in angle beyond\n    it, in the actual numbers. Circular histograms of the angles from the centre of the box, for\n    points within the box and for distal points (the distal bound read as in\n    fig3c-reference-point-locations), against the 2.5 to 97.5 percentile band of 1000 surrogates;\n    the bin count is not given, and 10 bins of 36 degrees (as for headings) is used as a standard\n    choice. Directions use the room frame with the cue card north. Holds when, under one reading,\n    a distal bin whose centre lies between south and east (90 to 180 degrees clockwise from north)\n    is above the band, and no bin of the within-box histogram is. The paper's paired t test is not\n    specified enough to repeat.\n- id: fig3e-no-central-clustering\n  statement: Reference points inside the enclosure are denser near the centre, but this\n    concentration is not statistically significant.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    2; Figure 3e; Methods, shuffling procedure 4\n  quote: In contrast to the distal reference points, the distribution of proximal reference points\n    ... have a higher density near the center of the arena than near its edges. This difference does\n    not reach statistical significance\n  depends_on:\n  - fig3c-reference-point-locations\n  criterion: A claim of absence, judged on the paper's test (Methods, procedure 4). The density map\n    of the reference points within the box on the 10 by 10 grid, smoothed with a Gaussian kernel of\n    2-bin half width (10 cm); the same for surrogate sets of as many points placed uniformly in the\n    box. Holds when no bin of the actual map lies above the 95th percentile of the surrogates for\n    that bin; not reproduced when any does. The number of surrogates is not given and 1000 is\n    used, as in the paper's other shuffles. \"Half width\" is read as the standard deviation, with\n    the half width at half maximum as a variant. The ratio of central to edge density is reported.\n- id: fig3g-no-place-reference-correlation\n  statement: The location of a neuron's reference point is not correlated with the centre of its\n    place field (r = -0.05 for x, r = -0.03 for y), so place and reference-heading tuning use\n    different reference systems.\n  source: Results, Distribution of reference points relative to the spatial enclosure, paragraph\n    2; Figure 3g; Methods, shuffling procedure 6\n  quote: Correlations were around zero with no significant p value (Pearson's correlation\n    coefficient r = −0.05, p val = 0.27 for x coordinate, and r = −0.03, p val = 0.52 for y\n    coordinate)\n  statistics:\n  - about: x coordinate\n    test: Pearson correlation\n    statistic: r = -0.05\n    p: 0.27\n  - about: y coordinate\n    test: Pearson correlation\n    statistic: r = -0.03\n    p: 0.52\n  - about: shuffle of neuron index, 2.5 to 97.5 percentile of r\n    ci:\n      level: 0.95\n      low: -0.13\n      high: 0.13\n  expected:\n  - quantity: Pearson r, x of reference point against x of place-field centre\n    value: -0.05\n    tolerance: 0.13\n  - quantity: Pearson r, y of reference point against y of place-field centre\n    value: -0.03\n    tolerance: 0.13\n  depends_on:\n  - model-fit\n  criterion: A claim of absence, judged on the paper's test. Pearson correlation per coordinate\n    between reference point and place-field centre of mass; holds when neither has p < 0.05 and\n    both r lie within the 2.5 to 97.5 percentile band of correlations after shuffling the neuron\n    index (1000 shuffles, a standard number). Tolerance on r is the half width of the paper's\n    shuffle band. Which neurons enter is open; the Results speak of reference points \"within the\n    enclosure\", Fig. 3g of \"each neuron\". Readings are (a) neurons with reference points inside the\n    box; (b) all fitted neurons. The centre of mass is the rate-weighted mean of the bin centres\n    of r(x, y).\n- id: supfig9-distal-all-environments\n  statement: In all three environments the distal reference points concentrate toward the\n    south-east of the room, the direction of the exit door, while reference points within and near\n    the arenas show no bias.\n  source: Supplementary Figure 9a and 9b\n  quote: Distribution of reference point at distal locations displays a concentration toward the\n    south-east direction of the room for all three arenas. This direction coincides with the exit\n    door of the experimental room\n  depends_on:\n  - fig3f-distal-south-east\n  - other-environments-similar\n  criterion: The test of fig3f-distal-south-east, repeated in Environments B and C. Holds when the\n    south-east concentration is found in all three; partially when in two.\n- id: supfig9c-global-remapping\n  statement: Place-field locations of the same neuron are random between environments (global\n    remapping).\n  source: Supplementary Figure 9c\n  quote: Place-field locations are completely random between environments, corresponding to global\n    remapping\n  depends_on:\n  - other-environments-similar\n  criterion: The paper reports no test. Fixed here, following the paper's own index shuffle\n    (Methods, procedure 6); for each pair of environments, over neurons fitted in both, the mean\n    distance between a neuron's place-field centres of mass in the two environments against the\n    same mean after shuffling the neuron index 1000 times. Holds when, for every pair, the actual\n    mean lies inside the 2.5 to 97.5 percentile band. Centres in the circular arenas are taken in\n    the same room coordinates as in the square one.\n- id: supfig9d-reference-point-stability\n  statement: Only a subset of neurons, about 40%, have reference points less than 50 cm apart\n    between any two environments.\n  source: Supplementary Figure 9d\n  quote: Only a subset of neurons (~40%) have reference point less than 50 cm separated between any\n    two environments\n  expected:\n    quantity: percentage of neurons with reference points under 50 cm apart across environments\n    value: 40\n    tolerance: 4\n    unit: '%'\n  depends_on:\n  - other-environments-similar\n  criterion: Over neurons fitted in at least two environments. \"Between any two environments\" is\n    open; readings are (a) under 50 cm for at least one pair; (b) under 50 cm for every pair the\n    neuron was fitted in; (c) the share over all neuron and pair combinations. Holds when one\n    reading is within tolerance.\n- id: cutoff-robustness\n  statement: The results do not change when the 0.5 Hz rate cutoff for spatial bins is lowered to\n    0.1 Hz.\n  source: Results, HD modulation of place-cells activity, paragraph 3; Methods, Model fitting\n  quote: We also reproduced the same results with lower thresholds of minimum firing rate (0.1 Hz)\n    than the standard 0.5 Hz cutoff\n  depends_on:\n  - fig1d-hd-tuning\n  - fig2b-rh-tuning\n  criterion: The analyses of fig1d-hd-tuning and fig2b-rh-tuning repeated with r(x, y) > 0.1 Hz.\n    \"The same results\" is fixed here, as the paper sets no bound; holds when the four percentages\n    are each within 10 percentage points of their values at 0.5 Hz.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/jercog-2019.yaml paper/10.1038-s41467-019-10139-7.txt; grep -n "—\|rather" claims/jercog-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jercog-2019.yaml` and did not commit it. The quote checker passes: 22 claims, 22 quotes, 7 statistical values, 0 problems.

**Text read:** the version of record (PMC6536526, from Europe PMC) with its Results, figure legends, Methods and Data availability, plus the Supplementary Information PDF (legends of Supplementary Figs. 1 to 9). The paper links no analysis code, so every method comes from the Methods and legends.

**What the paper is missing**
- **Equations:** the extraction dropped the Methods' display equations: spatial information, the model equation and the variance-explained formulas. The model equation is also stated in words in the Results; the variance-explained formulas are missing outright.
- **End of the Methods:** the last paragraph ("In Fig. 2c, we compared ... and") breaks off mid-sentence.
- **Figures:** no PDF of the main article was supplied, so I could not see the figures.
- **Not supplied:** the Source Data file was not under `paper/`.
- None of these stopped the run: the Methods are otherwise complete.

**Claims**
- **Quotes:** all 22 have one.
- **Statistics:** recorded on 3 claims.
  - The chi-square tests for Fig. 1d (p = 6e-14) and Fig. 2b (p = 4e-15).
  - The Pearson tests for Fig. 3g (r = −0.05, p = 0.27; r = −0.03, p = 0.52), with the shuffle range −0.13 to 0.13.
  - Fig. 3f's paired t-test (p < 0.05).
- **Expected values:** 11 claims have them. Most use ±10% tolerance. Fig. 3g's r values use ±0.13, the width of the paper's shuffle range.
- **Criteria:** 18 claims have one. `model-fit` is a method claim the later claims depend on.
- **Fixed by me:** six criteria have bounds or tests I set myself, because the paper gives none. These are:
  - "similar" percentages in the other two environments;
  - the robustness check at a 0.1 Hz cutoff;
  - θp peaked at zero;
  - significant cells having the same parameter ranges as the others;
  - global remapping between environments;
  - Supp. Fig. 3, where I chose the monotonic-decrease test.

**Details the paper leaves open, with the readings named**
- **The 697 analysed neurons:** the criteria are not fully listed. Readings: (a) cells above 0.1 Hz with at least one used bin, (b) cells that also meet the model-fitting rule (20 bins, more than 50°), (c) cells with more than 400 spikes.
- **Occupancy rule:** 500 ms on 4 visits applies (a) per spatial-and-heading bin, as the Results say, or (b) per spatial bin, as the Methods say. How a failing heading bin is handled is also open.
- **Averaging rates across visits:** the mean of each visit's rate, or total spikes over total time.
- **95% shuffle limit:** the 95th or the 97.5th percentile.
- **Chi-square test:** a histogram goodness-of-fit, or counts above against below the diagonal.
- **Variance explained (formula missing):** computed on raw rates, or on the ratio R.
- **Fig. 1f measure:** the summed dot product (Results) or the per-bin correlation averaged over bins (Methods).
- **Fig. 1f numbers:** which of 13.4% and 11.2% goes with velocity and which with direction of motion. The Fig. 1f legend contradicts the Results and Supp. Fig. 5.
- **Reference-heading binning:** angles per bin or per frame; and whether the model is refitted for each shuffle.
- **"Responsive heading range" in the fitting rule:** the span of occupied heading bins, or of bins with a rate above zero.
- **Distal cutoff:** more than 150 cm or more than 75 cm from the centre.
- **Fig. 3f surrogates:** actual distances with random angles, or uniform placement.
- **Fig. 3g neurons:** reference points inside the box only, or all fitted neurons.
- **Supp. Fig. 9d, "between any two environments":** at least one pair, every pair, or pooled over all pairs.
- **Supp. Fig. 3 uniformity measure:** resultant length, or entropy.
- **Standard choices (cannot change the outcome much):** normalising the vector sum by 10, the time-shift steps, the circular-histogram bins, and the surrogate counts.

**Other gaps**
- The 1244 recorded neurons do not match the dataset description's 1326; I noted this in the file's header.
- The paired t-test in Fig. 3f is not described well enough to repeat, so that criterion uses the paper's surrogate band instead.

## End of run

11 turns, 3 minutes, $1.06 at API prices, result: success.
