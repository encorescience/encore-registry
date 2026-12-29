# cogno-2023 · claims-check · run 48190413875

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i cogno; cat claims/cogno-2023.yaml; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i 06864; wc -l claims/cogno-2023.yaml paper/10.1038-s41586-023-06864-1.txt; python tools/claims_check.py claims/cogno-2023.yaml paper/10.1038-s41586-023-06864-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "Reader" docs/protocol.md | head;
```

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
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
 "file_path": "paper/10.1038-s41586-023-06864-1.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/cogno-2023.yaml"
}
```

```
1	# Claims for Gonzalo Cogno, Obenhaus, Lautrup, Jacobsen, Clopath, Andersson, Donato, Moser & Moser,
2	# "Minute-scale oscillatory sequences in medial entorhinal cortex", Nature 625, 338-344 (2024),
3	# doi:10.1038/s41586-023-06864-1, on EBRAINS dataset 10.25493/SKKX-4W3.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol pilot-20 as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, open access, as served by Europe PMC (PMC10781645, JATS
8	# flattened to paper/10.1038-s41586-023-06864-1.txt). Main text, Methods, the legends of Figures 1
9	# to 5 and of Extended Data Figures 1 to 12, Data and Code availability. Equations (1) to (3) of the
10	# Methods (the phase of the oscillation, the angular distance, the mutual information) are lost in
11	# the flattening; their text defines them (the phase is the angle of the (PC1, PC2) projection with
12	# respect to the PC1 axis, the distance is the wrapped angle difference, computed with Matlab
13	# angdiff). No PDF was supplied, so no figure was seen. The supplement holds only Supplementary
14	# Video 1, the Reporting Summary, the Peer Review File and the Source Data spreadsheets; no claim
15	# rests on them, and none was read.
16	#
17	# Code read: github.com/soledadgcogno/Ultraslow-oscillatory-sequences, commit 2326a4a
18	# (2326a4afdcf6322afb8eb3bbf1633398c2900ea6, 2024-03-18), linked under Code availability. MATLAB
19	# scripts: "Selection of codes" (Main_Sequences_Fig2_example_session.m, a demo on
20	# calcium_activity_matrix_60584_session17.mat that draws Fig. 1b,c and Fig. 2a,b, so the example
[... 982 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/cogno-2023.yaml",
 "offset": 1003
}
```

```
1003	    p_relation: ">"
1004	    corrected: Bonferroni
1005	  criterion: >-
1006	    Ten ensembles of PCA-adjacent cells; ensemble activity = mean over its cells, downsampled to
1007	    the session's oscillation bin on concatenated sequences; the most active ensemble per bin,
1008	    repeats dropped; transition probabilities normalized by all transitions; 500 temporal shuffles
1009	    per cell, 95th percentile per transition (Methods). The paper gives no measure of "mostly";
1010	    the reading used: per session the summed probability of the 10 forward-adjacent transitions (i
1011	    to i+1, 10 to 1) exceeds that of the backward-adjacent ones and exceeds the 95th percentile of
1012	    the same sum in shuffles, in at least 12 of 15 sessions. The equality across forward
1013	    transitions is a claim of absence on the paper's Friedman test, reproduced when p >= 0.05.
1014	    Open: whether bins are averaged or summed when downsampling (the same argmax either way when
1015	    bins are equal in length).
1016	  depends_on:
1017	  - fig2g-sequences
1018	  - edf9d-oscillation-bin-size
1019	- id: edf9i-sequential-activation
1020	  statement: >-
1021	    Sequential activation of three or more ensembles is 2.3 times more likely in recorded than in
1022	    shuffled data (probability 0.62 against 0.27), and significantly so for runs of 3 to 9
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk '{print NR": "length($0)}' paper/10.1038-s41586-023-06864-1.txt | sort -t: -k2 -n -r | head -5; grep -n "^#\|^[A-Z][A-Za-z ,-]*$" paper/10.1038-s41586-023-06864-1.txt | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-023-06864-1.txt",
 "limit": 100
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '101,103p;107p;111,112p;119,125p;129p' paper/10.1038-s41586-023-06864-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '135,137p;139p;147,149p;151p;161,163p;167p;171p;179p;187,189p;191p;199,205p' paper/10.1038-s41586-023-06864-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  for n in 169 173 175 177 181; do echo "== $n"; sed -n "${n}p" paper/10.1038-s41586-023-06864-1.txt; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '207,360p' paper/10.1038-s41586-023-06864-1.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c4e7b1c-699e-4688-a90c-a84c95763505/tool-results/b286f7ce1.txt",
 "offset": 20
}
```

```
20	The other Neuropixels probe-implanted mouse (no. 102335) was head-restrained by a headbar while resting on a circular disc coated with rubber spray. The radius of this wheel was ∼85 mm. The mouse was allowed self-paced movement on the wheel. Three-dimensional motion capture (OptiTrack Flex 6 cameras and Motive recording software) was used to track the rotation of the wheel by tracking retroreflective markers placed on the wheel edge. Digital pulses were generated using an Arduino microcontroller which were used to align the Neuropixels acquisition system and the OptiTrack system via direct TTL input and infra-red LEDs.
21	In all mice, the self-paced task was performed under conditions of minimal sensory stimulation, in darkness, and with no rewards to signal elapsed time or distance run 16 , 17 . Prior to the imaging sessions, the calcium imaging mice were accustomed to the setup through daily exposures over the course of between 5 and 15 sessions, one session per day. Neuropixels-implanted mice were habituated to the setup by gradually increasing the time spent on the wheel over four days. In each session, after the mice were positioned on the wheel, they were gently head-restrained and free to run or rest 55 , 56 for 30, 45 or 60 min.
22	Recording sessions of Neuropixels-implanted mice also consisted of trials where the mice were freely foraging in a 80 cm × 80 cm open field arena for 30 min. These open field trials preceded the self-paced wheel trials and were not used in the present study.
23	## Two-photon imaging in head-fixed mice
24	A custom-built 2-photon benchtop microscope (Femtonics, Hungary) was used for 2-photon imaging of the target areas (that is, superficial layers of MEC, PaS and VIS). A Ti:Sapphire laser (MaiTai Deepsee eHP DS, Spectra-Physics) tuned to a wavelength of 920 nm was used as the excitation source. Average laser power at the sample (after the objective) was 50–120 mW. Emitted GCaMP6m fluorescence was routed to a GaAsP detector throug
[... 54 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c4e7b1c-699e-4688-a90c-a84c95763505/tool-results/b286f7ce1.txt",
 "offset": 78
}
```

```
78
```

**Agent calls Bash**

```bash
cd  sed -n '361,540p' paper/10.1038-s41586-023-06864-1.txt | grep -v '^$' > $TMPDIR/m2.txt; wc -c $TMPDIR/m2.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.txt"
}
```

```
1	The PCA method for sorting cells relies on a two-dimensional linear embedding. This linear embedding might not be optimal if the population vectors describe temporal trajectories that, despite being low-dimensional, lie on a curved surface. To take into account potential non-linearities, four additional sorting methods were implemented, based on the following non-linear dimensionality reduction techniques 63 : t -distributed stochastic neighbour embedding ( t -SNE), LEM, Isomap and uniform manifold approximation and projection (UMAP) 64 (see parameters below). First, to express in the sortings the ordering of the cells during the slow temporal progression of the sequences, the four methods used a resampled matrix of calcium activity as input. To compute this matrix, for each session, we downsampled each calcium activity by a factor 4 by calculating its mean in bins of 0.52 s. The calcium activity of all cells was then smoothed by convolving them with a gaussian kernel whose width was given by the oscillation bin size (see ‘Oscillation bin size’). After applying t -SNE, LEM, Isomap or UMAP to the resampled matrix of calcium activity, we kept the first two dimensions obtained with each method, for the same reasons as presented for the PCA sorting method. To obtain the sorting, the following procedure was applied: We let Dim1 and Dim2 be the first two dimensions obtained with the chosen dimensionality reduction technique that we had applied to the resampled matrix. In analogy with the PCA method, the Dim1–Dim2 plane was spanned by Dim1 and Dim2 and for each cell the components on those dimensions defined a vector in this plane for which the angle θ ∈ − π , π with respect to the axis of Dim1 was computed. Cells were then sorted according to their angles in a descending manner.
2	To apply t -SNE to the population activity we used a perplexity value of 50. First, we applied PCA to the resampled matrix of calcium activity, and then we used the projection of the neural ac
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '539,675p' paper/10.1038-s41586-023-06864-1.txt | grep -v '^$' > $TMPDIR/m3.txt; wc -c $TMPDIR/m3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3.txt"
}
```

```
1	## Centre-of-mass calculation of the population activity
2	To determine whether the population calcium activity was anatomically localized, as expected in the presence of travelling waves, we calculated its centre of mass (COM). First, all individual sequences were identified and the neural data was averaged in time bins of 5 s. We chose bins of 5 s because the sequences are very slow, however, results remain unchanged if bins of 1 s or 2 s are used instead. For each time point (bin size = 5 s) and for each sequence separately the COM of the population activity was calculated as:
3	where N is the total number of recorded cells in the session, r i is the position of neuron i in the FOV, m i is the total number of calcium events of neuron i within the 5 s time bin, and M = ∑ i = 1 N m i . The COM was visualized for one example sequence both in experimental data, and after randomly shuffling the position of the cells within the FOV (Extended Data Fig. 8d ). To quantify the temporal trajectory of the COM across individual sequences, we calculated the cumulative distance travelled by the COM as the sum of the distances travelled by the COM between consecutive time points (bin size = 5 s). The cumulative distance travelled calculated on experimental data was compared with the 5th and 95th percentile of a distribution built by shuffling the positions of the cells in the FOV 500 times.
4	## Procedure for merging steps
5	In order to average out the variability observed in single cells at the level of locking degree and participation index while preserving the temporal properties of the oscillatory sequences, an iterative process that defines new variables from combining the calcium activity of cells was implemented for each session separately (Extended Data Fig. 9a ). This process is similar to a coarse-graining approach 76 .
6	First, the N recorded cells in one session were sorted according to the PCA method. In the first iteration of the procedure, named merging step one
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "p_relation\|checks\|ready\|kind" tools/claims_check.py | head -40; grep -rn "checks:" claims/*.yaml | head -3
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
claims/adams-2017.yaml:423:checks:
claims/aimon-2019.yaml:578:checks:
claims/aksenov-2026.yaml:578:checks:
```

**Agent calls Bash**

```bash
cd  grep -n -A6 '"p_relation"' schemas/claims.schema.json; sed -n '423,460p' claims/adams-2017.yaml
```

```
309:        "p_relation": {
310-          "description": "How p was reported: exactly (the default) or as a bound.",
311-          "enum": [
312-            "=",
313-            "<",
314-            ">"
315-          ]
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
[... 5 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "# sessions: MEC 27 over 5, PaS 25 over 4, VIS 19 over 3 imaging, Neuropixels MEC 2 over 2. The\n# anatomical analyses need ROI positions in the field of view, and the Fig. 2e and Extended Data\n# Fig. 7g claims need the fluorescence traces; whether the dataset holds them is the author's to\n# find.",
 "new_string": "# sessions: MEC 27 over 5, PaS 25 over 4, VIS 19 over 3 imaging, Neuropixels MEC 2 over 2. The\n# anatomical analyses need ROI positions in the field of view; whether the dataset holds them is\n# the author's to find. No claim rests on the fluorescence traces (Fig. 2e and Extended Data Fig.\n# 7g show them only as illustrations)."
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "    frequency. The main number uses W = 20 s (Methods); the code's MEC setting of W = 1 s is the\n    paper's own W = 1 s row. The peak-frequency readings of fig1b-example-primary-frequency apply.",
 "new_string": "    frequency. The main number uses W = 20 s (Methods); the code's MEC setting of W = 1 s is the\n    paper's own W = 1 s row. The paper gives two counts for W = 20 s, 5,691 (Results) and 5,695\n    (Methods, Autocorrelations and spectral analysis, the W list); 5,691 is used, and the\n    tolerance covers both. The peak-frequency readings of fig1b-example-primary-frequency apply."
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "    Example session (60584, session 17). The paper's measure of oscillatory sequences is the\n    oscillation score (Methods, Oscillation score; threshold 0.72). Reproduced when the recorded",
 "new_string": "    Example session (60584, session 17). The paper shows this finding only as raster plots\n    (Extended Data Fig. 4d) and reports no measure for the shuffled data; the reading used (not\n    from the paper) applies the paper's measure of oscillatory sequences, the oscillation score\n    (Methods, Oscillation score; threshold 0.72), to the shuffled matrices, and the outcome rests\n    on it. The random sorting is shown as a raster only, since the score does not depend on the\n    display order. Reproduced when the recorded"
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "    samples\" chosen to avoid the periodic boundary). Readings: (a) the seed paired with each cell",
 "new_string": "    samples\" chosen to avoid the periodic boundary), and the legend does not say that the pairs\n    include the seed (its examples are pairs 5, 199 and 401 cells apart). Readings: (a) the seed paired with each cell"
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "    for each, the Gaussian width as window or SD. Reproduced when, under one reading, the count is\n    within tolerance, the shortest sequence lasts 10 s or more and the longest 60 s or more.",
 "new_string": "    for each, the Gaussian width as window or SD. Reproduced when, under one reading, the count is\n    within tolerance, the shortest sequence lasts 10 s or more and the longest 60 s or more (these\n    two bounds are a reading of \"tens of seconds to minutes\", not numbers of the paper)."
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent**

Now edf8bc, edf8f, and the model claim.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "  - quantity: sequences with mean below cutoff, 50 um neighbourhood\n    value: 16\n    tolerance: 1.6\n    unit: sequences of 421\n  - quantity: sequences with median below cutoff, 100 um neighbourhood\n    value: 19\n    tolerance: 1.9\n    unit: sequences of 421\n  - quantity: sequences with mean below cutoff, 200 um neighbourhood\n    value: 25\n    tolerance: 2.5\n    unit: sequences of 421",
 "new_string": "  - quantity: sequences with mean below cutoff, 50 um neighbourhood\n    value: 16\n    tolerance: 1.6\n    unit: sequences of 421\n  - quantity: sequences with median below cutoff, 50 um neighbourhood\n    value: 16\n    tolerance: 1.6\n    unit: sequences of 421\n  - quantity: sequences with mean below cutoff, 100 um neighbourhood\n    value: 16\n    tolerance: 1.6\n    unit: sequences of 421\n  - quantity: sequences with median below cutoff, 100 um neighbourhood\n    value: 19\n    tolerance: 1.9\n    unit: sequences of 421\n  - quantity: sequences with mean below cutoff, 200 um neighbourhood\n    value: 25\n    tolerance: 2.5\n    unit: sequences of 421\n  - quantity: sequences with median below cutoff, 200 um neighbourhood\n    value: 18\n    tolerance: 1.8\n    unit: sequences of 421"
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "    (Methods) or more than 10 (legend); both run. A claim of absence: reproduced when the fraction",
 "new_string": "    (Methods) or more than 10 (legend); both run. The legend says the 25 sequences of the 200 um\n    mean were \"slightly above the cutoff\"; read here as 25 significant sequences, slightly above\n    the 21 expected by chance (the legend's \"19/451\" for the 100 um median is read as 19 of 421).\n    A claim of absence: reproduced when the fraction"
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "  - quantity: sequences below the 5th percentile, 1 s bins\n    value: 23\n    tolerance: 2.3\n    unit: sequences of 421\n  criterion: >-",
 "new_string": "  - quantity: sequences below the 5th percentile, 1 s bins\n    value: 23\n    tolerance: 2.3\n    unit: sequences of 421\n  - quantity: sequences below the 5th percentile, 2 s bins\n    value: 23\n    tolerance: 2.3\n    unit: sequences of 421\n  criterion: >-"
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "    iterations; mean total error over the last 100). The Methods' Ornstein-Uhlenbeck time constant\n    25.6 s and the code's 1/200 per step are the same in the code's time base. Reproduced when, for\n    both targets, the mean total error at 240 and 120 s is lower than at 60, 40 and 30 s.",
 "new_string": "    iterations; mean total error over the last 100). The code's relaxation rate of 1/200 per 129\n    ms step is a time constant of 25.8 s, close to the Methods' 25.6 s. The paper is not\n    consistent on the input lengths: the Methods give 240 s and, compressing it by 2, 3, 4 and 8,\n    lengths of 120, 60, 40 and 30 s (the factors would give 120, 80, 60 and 30 s), and the\n    Extended Data Fig. 12c legend shows sequences of 400, 120 and 30 s. The lengths the Methods\n    list, which the code uses, are run. Reproduced when, for\n    both targets, the mean total error at 240 and 120 s is lower than at 60, 40 and 30 s."
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/cogno-2023.yaml",
 "old_string": "#     1/200 per 129 ms step (time constant 25.6 s in that time base) and the error is summed over",
 "new_string": "#     1/200 per 129 ms step (time constant 25.8 s in that time base) and the error is summed over"
}
```

```
The file claims/cogno-2023.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  cat >> claims/cogno-2023.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header, data. It said a Fig. 2e claim needs the fluorescence traces; there is no Fig. 2e claim and fig3d-participation uses only the binary events. Restated that no claim rests on the traces.
  - Header and edf12-model-template. A relaxation rate of 1/200 per 129 ms step is a time constant of 25.8 s, not 25.6 s; corrected, and the criterion now says the two are close, not the same.
  - edf12-model-template. Named the paper's inconsistency on the input lengths (Methods, Inputs, paragraph 2, factors 2, 3, 4, 8 against lengths 120, 60, 40, 30 s; Extended Data Fig. 12c legend, 400, 120 and 30 s) and that the Methods' listed lengths are run.
  - fig1-oscillatory-cells-calcium. The Methods list 5,695 oscillatory cells for W = 20 s where the Results give 5,691; the criterion now names both.
  - fig2b-pca-sequences. The paper shows the shuffled and randomly sorted rasters only and gives no measure; the criterion's use of the oscillation score on shuffled data is now stated as a reading not from the paper, with the outcome resting on it, and the random sorting as shown only.
  - edf4a-lag-vs-correlation-sorting. Added that the legend does not say the 301 pairs include the seed (its examples are pairs 5, 199 and 401 cells apart), so readings (a) and (b) are not the only ones the text allows.
  - fig2g-sequences. The 10 s and 60 s bounds on the shortest and longest sequence are a reading of "tens of seconds to minutes"; the criterion now says so.
  - edf8bc-local-phase-similarity. The legend gives six neighbourhood counts and expected held three; added 50 um median 16, 100 um mean 16 and 200 um median 18 (10%). Stated the reading of "25 sequences were slightly above the cutoff for the mean" as 25 significant sequences, and of the legend's "19/451" as 19 of 421.
  - edf8f-centre-of-mass. Added the 2 s bin count, 23 of 421 (legend, panel f), which expected lacked.
  - Open. fig3b-locking-all records p = 6.1e-5 where the text prints "6.1 × 10 5" (the checker's VALUE NOT FOUND); with n = 15 and W = 120 the exact two-sided signed-rank p is 2/2^15 = 6.1e-5, so the value stands. The test's null value is not stated, as the criterion says.
  - Open. The code helpers listed in the header are missing from the repository, so what the header says of the code was not checked here against the repository; the criteria follow the Methods first and name the code's choices as readings.
  - Open. Extended Data Fig. 7f (sequences still seen after removing the most locked cells), Fig. 2c (ring-shaped manifold) and Extended Data Fig. 4d (non-linear sortings) are shown only as images and have no claim; they are robustness displays, not main findings.
EOF
python tools/claims_check.py claims/cogno-2023.yaml paper/10.1038-s41586-023-06864-1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "rather\|—" claims/cogno-2023.yaml; git diff --stat
```

```
claims/cogno-2023.yaml | 73 +++++++++++++++++++++++++++++++++++++++++---------
 1 file changed, 61 insertions(+), 12 deletions(-)
```

**Agent**

The file is ready for an attempt. I corrected nine things, all from the paper, and nothing was committed.

**Checker result:** `claims/cogno-2023.yaml: 46 claims, 46 quotes, 29 statistical values, 1 problems`. The one problem is `VALUE NOT FOUND fig3b-locking-all 6.1e-05`. The paper prints "6.1 × 10 5" with the minus sign lost. With 15 sessions and W = 120, the exact two-sided signed-rank p is 2/2^15 = 6.1e-5, so the recorded value is right and stays.

**Changes, by claim:**
- **Header:**
  - It referred to a Fig. 2e claim needing the fluorescence traces. There is no such claim, so I removed the reference.
  - The model's code time constant is 25.8 s, not 25.6 s (200 steps × 129 ms).
- **edf12-model-template:**
  - The criterion now says the code's 25.8 s is close to the Methods' 25.6 s, not the same.
  - It now names the paper's inconsistent input lengths. The Methods' compression factors don't match the lengths they list, and the Extended Data Fig. 12c legend shows 400 s, 120 s and 30 s. The lengths the Methods list are the ones run.
- **fig1-oscillatory-cells-calcium:** the Methods give 5,695 oscillatory cells for 20 s epochs, while the Results give 5,691. The criterion now names both; the tolerance covers both.
- **fig2b-pca-sequences:** the paper shows this only as raster plots and gives no measure for shuffled data. Using the oscillation score on shuffled data is now marked as a reading not taken from the paper, and the outcome rests on it.
- **edf4a-lag-vs-correlation-sorting:** the legend doesn't say the 301 pairs include the seed cell, so the two listed readings are not the only ones the text allows. The criterion now says this.
- **fig2g-sequences:** the 10 s and 60 s bounds are now labelled as a reading of "tens of seconds to minutes", not numbers from the paper.
- **edf8bc-local-phase-similarity:**
  - Added the three neighbourhood counts that were missing: 16, 16 and 18.
  - Stated how two garbled phrases in the legend are read: "25 sequences were slightly above the cutoff" as 25 significant sequences, and "19/451" as 19 of 421.
- **edf8f-centre-of-mass:** added the 2 s bin count (23 of 421).

All other statements, sources, statistics, tolerances and methods matched the paper. Every claim comes from this paper.

**What remains open:**
- Fig. 3b: the null value of the signed-rank test is not stated. The criterion already names readings of 1% and 5%.
- Several helper functions are missing from the paper's code repository. I did not check the header's description of the code against the repository myself.
- Three findings are shown only as images and have no claim: Extended Data Fig. 7f (sequences persist after removing the most locked cells), Fig. 2c (ring-shaped manifold) and Extended Data Fig. 4d (non-linear sortings). I judged them robustness displays, not main findings.

These changes and open points are recorded in the `checks` entry at the end of the file, with `ready: true`.

## End of run

34 turns, 3 minutes, $2.23 at API prices, result: success.
