# miranda-2018 · author-revise-1 · run 48073365502

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/miranda-2018/verifier-1-report.md; ls entries/miranda-2018 entries/miranda-2018/*; ls paper questions | head -50
```

```
Tue Dec  8 13:50:27 UTC 2026
**Verifier report, round 1: Miranda et al. 2018 (doi:10.1038/s41598-018-29470-y) on PhysioNet culm 1.0.0**

The claims file has 19 claims. The notebook marks all 19 as tested and none as blocked. One of them, figs1-noise-robustness, has `data: elsewhere` and was tested by simulation.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-one-third-power-law | not_reproduced | Cell 18: the median slope is 0.358 with x and y (inside 0.30–0.37) but 0.42 with x, y and z. Under every reading, no subject has 4 of its 5 ellipses in range (best is 3). Per-trial slopes run from 0.17 to 0.83. |
| fig1c-two-elements-per-repetition | reproduced | Cell 20: the median is 2.0 x-axis elements per repetition under every reading. |
| ellipse-group | partially_reproduced | Cell 22, main reading: r 0.805, α 0.640 and regression r 0.939 are inside the tolerances. K is 1.20 with D in m, against 0.43 ± 0.38. Regression r passes by only 0.001, and fails under the peak-velocity rule (0.941). |
| purefreq-shape | reproduced | Cell 24: with the per-subject mean of element correlations (O6a), 4 of 4 match under every filter and velocity rule. With the median (O6b), 2 or 3 of 4 match. Depends on O6; see B6. |
| purefreq-scaling | partially_reproduced | Cell 26: all 4 α match. All 4 regression r are high (0.90–0.94 against 0.79–0.91). K with D in m matches 2 of 4. |
| handwriting-shape | partially_reproduced | Cell 28: 2 of 4 match (Boston capitals 0.796 and Harvard capitals 0.732 are low). With the median reading, 1 of 4. |
| handwriting-scaling | partially_reproduced | Cell 30: α 4 of 4, regression r 3 of 4 (Boston capitals 0.834 against 0.68 ± 0.11). K with D in m is 0 of 4, about 3 to 8 times the paper's values. The 11/12 shown for K in cm or mm is not a real match (B4). |
| threed-shape | reproduced | Cell 32: O6a gives 0.754 and 0.825, both inside. O6b gives 0 of 2. Reading O3 (pen tip or hand) cannot be run because each file holds one marker. 
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md | wc -l; grep -n "^#" docs/protocol.md
```

```
819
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,819p docs/protocol.md
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/798e69d3-439a-43da-a655-946364457be7/tool-results/b9gs80ssg.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/798e69d3-439a-43da-a655-946364457be7/tool-results/b9gs80ssg.txt"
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
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep miranda; ls claims | grep miranda; cat attempts/miranda-2018-01.yaml | head -400; wc -l attempts/miranda-2018-01.yaml; cat entries/miranda-2018/entry.yaml; ls executed/miranda-2018 2>/dev/null; cat questions/miranda-2018.yaml 2>/dev/null
```

```
Exit code 1
miranda-2018-01.yaml
miranda-2018.yaml
schema_version: 3
id: miranda-2018-01
datasets:
- archive: physionet
  id: culm
  version: 1.0.0
  doi: 10.13026/c24t0m
  relation: primary
paper: doi:10.1038/s41598-018-29470-y
date: 2026-12-08
entry: miranda-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 120,330p attempts/miranda-2018-01.yaml
```

```
- 0.9401
  - 0.9112
  - 0.2455
  - 0.02598
  - 0.0131
  - 0.08534
  notes: Main reading, exponents 0.573, 0.752, 0.671 and 0.650 (nu = 3, 4/3, 4/5, 0), all inside. Regression
    correlations 0.903, 0.945, 0.940 and 0.911, each higher than the paper's 0.79, 0.91, 0.87 and 0.83
    and outside its SDs. K with D in m 0.245, 0.026, 0.0131 and 0.085; the first and third match. 6 of
    12 match with D in m and 7 of 12 with D in cm or mm, under every reading.
  deviations:
  - Main reading (claims O1, O2, O4, O6, O7) is a zero-phase 4th-order Butterworth, central-difference
    velocity, the 1 cm/s minimum on the element's mean absolute velocity, the per-subject mean of element
    correlations and K with D in m.
  - The paper's x (medio-lateral) is the files' Y column and its y the files' X column (finding 1); the
    analysis uses the paper's axes.
  - The incomplete segments before the first and after the last zero crossing of each trial are dropped
    (claims O5, a standard choice).
- claim: handwriting-shape
  outcome: partially_reproduced
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,495p attempts/miranda-2018-01.yaml
```

```
notebook: reproduce_miranda_2018.ipynb
  output: claim:figs1-noise-robustness
  assumed: true
  notes: 100 simulated series per set, element durations 0.5 s and 1 s, Dmax 2, 1 and 0.2 m, noise 0 to
    1 mm, under the claim's seed and the seeds 1000 to 4000 above it. For noise up to 1 mm the number
    of elements found stays at 29.1 to 30.0 of 30 in all sets, and the mean slope within 10% of its noise-free
    value 1.0 in 5 of 6 sets (0.883 at 1 mm for 1 s elements with Dmax 0.2 m). The mean peaks per element
    at 1 mm is 1.13 to 5.03 over sets and seeds, above 1.1 in every set. Every seed gives the same outcome.
  deviations:
  - Assumed, as the supplement does not give them, an element duration fixed for all elements (a normalized
    exponent of 1 means mean velocity proportional to D), run at 0.5 s and 1 s; rest gaps uniform between
    0.1 and 1 s; random element directions; noise uniform in [-A, A] on position; the drawing thresholds
    of the element pipeline; and peaks counted as local maxima of the filtered speed within an element.
    Asked of the authors (finding 10).
  - The noise levels run are 0, 0.1, 0.2, 0.5 and 1 mm, the range the claim is about; the supplement runs
    1E-4 to 0.5 m.
  seed_sensitive: false
findings:
- kind: metadata_error
  about: data
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; python -c "
import json;nb=json.load(open('reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']):
  print(i,c['cell_type'],c['metadata'].get('tags'),len(''.join(c['source'])), ''.join(c['source'])[:80].replace('\n',' '))
"; wc -l culm.py
```

```
0 markdown None 3520 # Reproducing Miranda et al. (2018) from PhysioNet culm  **Paper.** Miranda JGV,
1 code None 828 import time import warnings import zlib  import numpy as np import pandas as pd 
2 markdown None 91 ## Data check  Each check of the description against the values is stated under 
3 code ['sanity'] 1702 print("files per subject and task (13 tasks of the paper; S07 Boston cursive rel
4 markdown None 731 The files hold one marker each with time, x, y and z, as the project page says; 
5 code ['sanity', 'finding-ellipse-scale'] 848 print("ellipse trials: extent along Y (2nd to 98th percentile, m) by file index,
6 markdown None 537 The ellipse files are in order of size (01 the smallest, 05 the largest), which 
7 code ['finding-axes-swapped'] 224 print("extent (m) of the files' X and Y columns, median over trials") print(ext[
8 markdown None 602 The paper's x axis is medio-lateral and its y axis antero-posterior (Methods, Ex
9 code ['finding-s07-boston-labels'] 711 def pen_lifts(d):     z = culm.lowpass(d[["z"]].to_numpy())[:, 0]     up = z > n
10 markdown None 422 S07 has six files named Bostonca and none named Bostoncu. In the other nine subj
11 code ['finding-missing-trials'] 502 cnt = tr.groupby(["task", "subject"]).size().unstack() design = {"ellipse": 5, "
12 markdown None 202 S010 has three Spiral (nu = 0) files, numbered 02 to 04, against four sizes; whi
13 code ['finding-zero-row'] 223 for p, d in raw.items():     zero = (d[["x", "y", "z"]] == 0).all(axis=1)     if
14 markdown None 178 One file, S02/Triangle02.csv, ends with a row whose three positions are 0, a mis
15 markdown None 565 ## The element pipeline under every reading  `culm.element_table` cuts each axis
16 code None 3241 t0 = time.time() EL = {(o, v): culm.all_elements(data, tr, order=o, vel_method=v
17 markdown None 549 ## fig1b-one-third-power-law  > For a representative subject drawing ellipses of
18 code ['claim:fig1b-one-third-power-law'] 1992 def power_law_slope(d, axes, order)
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [15,16,21,22,51,52,65,66,67,71,72,73]:
    c=nb['cells'][i]
    print('=====',i)
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
EOF
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/798e69d3-439a-43da-a655-946364457be7/tool-results/bld572qn2.txt

Preview (first 2KB):
===== 15
## The element pipeline under every reading

`culm.element_table` cuts each axis' velocity at its zero crossings, after a 10 Hz zero-phase
Butterworth low-pass (Methods, Data Processing), and gives per element D, t_f, the mean and peak
absolute velocity, the Pearson r of |v| with Equation 5, and K = t_f^6 / (60 D)^2 (Equation 4).
The thresholds are those of the Methods. Element tables are built for the filter orders 4 and 2
(O1) and, as a variant, forward-difference velocity (O2); per-subject values are then taken under
both rules for the 1 cm/s minimum (O4).
===== 16
t0 = time.time()
EL = {(o, v): culm.all_elements(data, tr, order=o, vel_method=v)
      for o, v in [(4, "central"), (2, "central"), (4, "forward")]}
P = {(o, v, rule): culm.per_subject(e, rule) for (o, v), e in EL.items() for rule in ("mean", "peak")}
MAIN = (4, "central", "mean")
READINGS = [(o, "central", rule) for o in (4, 2) for rule in ("mean", "peak")]
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/798e69d3-439a-43da-a655-946364457be7/tool-results/bld572qn2.txt"
}
```

```
1	===== 15
2	## The element pipeline under every reading
3	
4	`culm.element_table` cuts each axis' velocity at its zero crossings, after a 10 Hz zero-phase
5	Butterworth low-pass (Methods, Data Processing), and gives per element D, t_f, the mean and peak
6	absolute velocity, the Pearson r of |v| with Equation 5, and K = t_f^6 / (60 D)^2 (Equation 4).
7	The thresholds are those of the Methods. Element tables are built for the filter orders 4 and 2
8	(O1) and, as a variant, forward-difference velocity (O2); per-subject values are then taken under
9	both rules for the 1 cm/s minimum (O4).
10	===== 16
11	t0 = time.time()
12	EL = {(o, v): culm.all_elements(data, tr, order=o, vel_method=v)
13	      for o, v in [(4, "central"), (2, "central"), (4, "forward")]}
14	P = {(o, v, rule): culm.per_subject(e, rule) for (o, v), e in EL.items() for rule in ("mean", "peak")}
15	MAIN = (4, "central", "mean")
16	READINGS = [(o, "central", rule) for o in (4, 2) for rule in ("mean", "peak")]
17	print(f"element tables in {time.time() - t0:.0f} s")
18	e = EL[(4, "central")]
19	print("elements before thresholds:", len(e), "| kept (mean rule):", int(e.keep_mean.sum()),
20	      "| kept (peak rule):", int(e.keep_peak.sum()))
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/miranda-2018.yaml'))
print({k:v for k,v in c.items() if k!='claims'})
for cl in c['claims']:
    if cl['id'] in ('tables2-x-y-profiles','figs1-noise-robustness','fig6a-friedman','fig6bc-scaling-range','fig6a-tables1-conover','fig1c-two-elements-per-repetition','oned-with-targets'):
        print(yaml.safe_dump(cl, sort_keys=False, width=110))
EOF
```

```
{'schema_version': 2, 'paper': 'doi:10.1038/s41598-018-29470-y', 'checks': [{'date': datetime.date(2026, 12, 8), 'kind': 'agent', 'model': 'claude-opus-5-5', 'ready': True, 'changes': ['Header, element pipeline. The pooling of x and y and of sizes was cited to the Figure 1D legend, which says neither; now cited to Results, Drawing Ellipses, paragraph 3 ("Estimates for both the x and y components were used in this plot") and Figure 1D.', 'Header O7. Added that Figures 4C and 5 plot displacement in m and velocity in m/s, so D in m is the reading the figures support; the three unit readings are kept.', 'Header O11, fig1b-one-third-power-law. The criterion said speed is the x and y magnitude, citing paragraph 2, which says only "the magnitude of the velocity vector"; the axes are now named open, with x and y and x, y and z as readings. The 4 of 5 ellipses threshold is now marked as the reader\'s.', 'ellipse-group. Same citation fix as the header for pooling the five sizes.', "Header inconsistencies, fig6a-friedman. Added that the printed p (3.95E-10) is the chi-squared tail of 71.67 at 13 degrees of freedom (1.6E-10 at 12), so the paper's test had a 14th group it does not name; the criterion judges chi-squared and p < 0.05 only.", 'oned-without-targets. The correlation 0.08 was taken as log-log without saying the paper leaves the scale open for this task; linear values are named as a second reading.', 'tables2-x-y-profiles. Source cited paragraphs 4 and 5; paragraph 4 is on Table S1, the quote and Table S2 are in paragraph 5. The undefined "percentage difference" is now named open, with two readings.', 'Checked without change. All quotes, Table S1 p-values (column read from the PDF, which highlights p = 0.04 and not 0.05), Table S4 t, p and intervals, Table S2 rows and their swapped p-values (Z = 0.21 gives p of about 0.83, Z = -1.81 about 0.07), Table S5 column means (ellipse 0.433, Harvard capitals 7.42E-3) and the smallest K coefficient of variation (can of soda, 0.7
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "peak|ruler|2\.5 ?cm|mark" 10.1038-s41598-018-29470-y.txt | head -40; ls; pdftotext -v 2>&1 | head -1
```

```
11:The hand trajectory of motion during the performance of one-dimensional point-to-point movements has been shown to be marked by motor primitives with a bell-shaped velocity profile. Researchers have investigated if motor primitives with the same shape mark also complex upper-limb movements. They have done so by analyzing the magnitude of the hand trajectory velocity vector. This approach has failed to identify motor primitives with a bell-shaped velocity profile as the basic elements underlying the generation of complex upper-limb movements. In this study, we examined upper-limb movements by analyzing instead the movement components defined according to a Cartesian coordinate system with axes oriented in the medio-lateral, antero-posterior, and vertical directions. To our surprise, we found out that a broad set of complex upper-limb movements can be modeled as a combination of motor primitives with a bell-shaped velocity profile defined according to the axes of the above-defined coordinate system. Most notably, we discovered that these motor primitives scale with the size of movement according to a power law. These results provide a novel key to the interpretation of brain and muscle synergy studies suggesting that human subjects use a scale-invariant encoding of movement patterns when performing upper-limb movements.
21:Movements that satisfy the one-third power law satisfy the minimum-jerk principle 8 – 10 proposed by Flash and Hogan 11 . Furthermore, curvilinear movements that satisfy the one-third power law are marked by constant affine velocity 12 (i.e. the velocity of movement as described using affine geometry 13 - a non-Euclidean geometry). Simple principles underlying the control of movement can be identified using non-Euclidean transformations 14 – 16 and such principles are consistent with the minimum-jerk principle 17 – 19 . However, this body of work neglects to consider the “cost of time”, a principle that has been suggested to play a key role in th
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 305,345p 10.1038-s41598-018-29470-y.txt; sed -n 468,510p 10.1038-s41598-018-29470-y.txt
```

```
=== page 2 ===
2 
 
Robustness to Additive Noise of the Movement Element Decomposition Method 
To assess the robustness to additive noise of the movement element decomposition method, we 
generated simulated time series with elements marked by a velocity profile v(. ) determined according to 
Equation 5 of the main manuscript, which is reported below: 
v(t) = D [30
tf5 t4 − 60
tf4 t3 + 30
tf3 t2] 
(S1) 
In this equation, t represents time, tf the duration of the movement element, and D the displacement 
associated with the movement element. We simulated three sets of 100 time-series corresponding to 
unidimensional movement trajectories consisting of 30 movement elements obeying Equation S1. The 
velocity profiles were scaled using a “normalized” scaling exponent (i.e. =1). The value of the 
displacement D was generated randomly with uniform distribution between a minimum value Dmin and a 
maximum value Dmax. The minimum displacement was the same for all the sets of simulated time-series 
(Dmin= 5 mm). The maximum displacement was different for each set as follows: Dmax= 2 m for the 
set of simulations whose results are shown in Figure S1, Dmax= 1 m for those shown in Figure S2, and 
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n 1,301p entries/miranda-2018/culm.py | grep -n -E "^def |^[A-Z_]+ =" ; python -c "import fitz" 2>&1; cat entries/miranda-2018/requirements.in
```

```
Tue Dec  8 13:51:26 UTC 2026
31:BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
34:TASK_OF_PREFIX = {
51:TASKS = ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu", "boston_ca", "harvard_cu",
53:TASK_LABEL = {
62:def file_list() -> tuple[pd.DataFrame, str]:
83:def read_bytes(path: str, attempts: int = 6) -> bytes:
96:def read_trial(path: str, sha256: str) -> pd.DataFrame:
107:def clean(df: pd.DataFrame) -> pd.DataFrame:
113:def read_all(files: pd.DataFrame, workers: int = 8) -> dict[str, pd.DataFrame]:
124:FS = 120.0          # Hz, Supplementary Information page 2 ("120 Hz ... the sampling rate of the
126:CUTOFF_HZ = 10.0    # Methods, Data Processing: "low-pass filter with cut-off frequency equal to 10 Hz"
130:MIN_VEL = 0.01
131:THRESHOLDS = {t: (0.005, 0.100) for t in ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu",
137:def lowpass(pos: np.ndarray, order: int = 4) -> np.ndarray:
145:def velocity(pos: np.ndarray, method: str = "central") -> np.ndarray:
154:def hoff_profile(n: int, D: float, tf: float) -> np.ndarray:
160:def elements(p: np.ndarray, v: np.ndarray) -> list[tuple[int, int]]:
170:def element_table(df: pd.DataFrame, task: str, axes: tuple[str, ...], order: int = 4,
195:def keep(el: pd.DataFrame, task: str, vel_rule: str = "mean") -> pd.Series:
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [0,4,5,6,24,25,28,31,34,37,38,39,40,43,45,46,54,55,57,58,63,64,74]:
    c=nb['cells'][i]
    print('=====',i)
    print(''.join(c['source']))
    if i in (5,54,57,63):
      for o in c.get('outputs',[]):
        print('--- out'); print((''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain','')))[:3000])
EOF
```

```
===== 0
# Reproducing Miranda et al. (2018) from PhysioNet culm

**Paper.** Miranda JGV, Daneault J-F, Vergara-Diaz G, et al. (2018). Complex upper-limb movements
are generated by combining motor primitives that scale with the movement size. *Scientific
Reports* 8, 12918. [doi:10.1038/s41598-018-29470-y](https://doi.org/10.1038/s41598-018-29470-y).
The claims file (`claims/miranda-2018.yaml`) was written from the version of record (open access
JATS from Europe PMC, PMC6110807, with Equations 1 to 6, Table 1 and Table S1 read from the PDFs)
and the Supplementary Information (Tables S1 to S5, Figures S1 to S5). No code is public ("available
upon request to the corresponding author").

**Dataset.** [PhysioNet culm](https://physionet.org/content/culm/1.0.0/), Complex Upper-Limb
Movements, version 1.0.0, [doi:10.13026/c24t0m](https://doi.org/10.13026/c24t0m). The paper cites
PhysioNet without a version; 1.0.0 is the only published version (and so the newest), published
2018-08-30, the month the paper appeared. Files are read from
`https://physionet.org/files/culm/1.0.0/<path>` and each is checked against the version's
`SHA256SUMS.txt` (whose own SHA-256 is printed below and equals the target list's
61fa2cf0071496489d567112ef5e03199e3e315f93d6250e2700b8b3e86cec9c). The SHA-256 of every file read
is printed in the first code cell's output. The archive `csvFiles.zip` is not read.

[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [1,3]:
    print(''.join(nb['cells'][i]['source']))
EOF
ls -a entries/miranda-2018 .venv* 2>/dev/null | head; which python; python -c "import scipy, pandas, scikit_posthocs; print(scipy.__version__)"
```

```
Exit code 1
import time
import warnings
import zlib

import numpy as np
import pandas as pd
import scikit_posthocs as sp
from scipy import stats

import culm

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
warnings.filterwarnings("ignore", category=RuntimeWarning)

started = time.time()
files, sums_sha = culm.file_list()
print("SHA-256 of SHA256SUMS.txt:", sums_sha)
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -m venv $TMPDIR/venv && $TMPDIR/venv/bin/pip install -q --require-hashes -r entries/miranda-2018/requirements.lock.txt 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import scipy; print(scipy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /tmp/claude-1001/venv/bin/python -m pip install --upgrade pip
1.18.1
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; cat > $TMPDIR/load.py <<'EOF'
import pickle, time, sys
sys.path.insert(0, '.')
import culm
t=time.time()
files, s = culm.file_list()
tr = culm.trials(files)
raw = culm.read_all(files[files.path.isin(tr.path)], workers=6)
data = {p: culm.clean(d) for p, d in raw.items()}
pickle.dump((files, tr, data), open(sys.argv[1], 'wb'))
print(time.time()-t)
EOF
$TMPDIR/venv/bin/python $TMPDIR/load.py $TMPDIR/data.pkl
```

```
124.10821270942688
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; cat > $TMPDIR/dev1.py <<'EOF'
import pickle, sys
sys.path.insert(0,'.')
import numpy as np, pandas as pd, culm
from scipy import stats
pd.set_option("display.width", 220)
files, tr, data = pickle.load(open(sys.argv[1],'rb'))
D3=["can","random"]
T2 = ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu", "boston_ca", "harvard_cu", "harvard_ca"]
PR = {rule: culm.element_profiles(data, tr[tr.task.isin(T2 + D3)], vel_rule=rule) for rule in ("mean", "peak")}
pts=list(range(20)); rows=[]
for rule, prof in PR.items():
    for reading in ("a","b"):
        for t in T2:
            d = prof[prof.task == t]
            m = d.groupby("axis")[pts].mean() if reading=="a" else d.groupby(["subject", "axis"])[pts].mean().groupby("axis").mean()
            x, y = m.loc[culm.PAPER_X].to_numpy(), m.loc[culm.PAPER_Y].to_numpy()
            ex = stats.wilcoxon(x, y)
            ap = stats.wilcoxon(x, y, method="approx", correction=False)
            rows.append(dict(rule=rule, reading=reading, task=t, W=ap.statistic, p_exact=ex.pvalue, p_approx=ap.pvalue, z=getattr(ap,'zstatistic',np.nan)))
S=pd.DataFrame(rows); print(S.to_string())
for W in (10,4,44,32,33):
    print(W, stats.norm.cdf((W-105)/np.sqrt(20*21*41/24))*2)
el=culm.all_elements(data, tr[tr.task=="oned_targets"])
k=el[el.keep_mean]
print(k.D.describe())
r=(k.D/0.025)
print(np.histogram(r, bins=np.arange(0,50.5,0.5))[0][:60])
print("frac within .25 of integer", np.mean(np.abs(r-np.round(r))<0.25))
EOF
$TMPDIR/venv/bin/python $TMPDIR/dev1.py $TMPDIR/data.pkl
```

```
rule reading        task      W   p_exact  p_approx         z
0   mean       a     ellipse    7.0  0.000036  0.000254 -3.658602
1   mean       a         pf3   32.0  0.004860  0.006425 -2.725285
2   mean       a       pf4_3    5.0  0.000019  0.000189 -3.733267
3   mean       a       pf4_5   32.0  0.004860  0.006425 -2.725285
4   mean       a         pf0   48.0  0.032768  0.033340 -2.127962
5   mean       a   boston_cu  104.0  0.985435  0.970220 -0.037333
6   mean       a   boston_ca   25.0  0.001690  0.002821 -2.986614
7   mean       a  harvard_cu   75.0  0.277355  0.262722 -1.119980
8   mean       a  harvard_ca  102.0  0.927279  0.910825 -0.111998
9   mean       b     ellipse    6.0  0.000027  0.000219 -3.695934
10  mean       b         pf3   32.0  0.004860  0.006425 -2.725285
11  mean       b       pf4_3    5.0  0.000019  0.000189 -3.733267
12  mean       b       pf4_5   33.0  0.005581  0.007189 -2.687952
13  mean       b         pf0   46.0  0.026642  0.027621 -2.202628
14  mean       b   boston_cu  104.0  0.985435  0.970220 -0.037333
15  mean       b   boston_ca   27.0  0.002325  0.003592 -2.911948
16  mean       b  harvard_cu   72.0  0.230513  0.217957 -1.231978
17  mean       b  harvard_ca   96.0  0.756166  0.736875 -0.335994
18  peak       a     ellipse    7.0  0.000036  0.000254 -3.658602
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; cat > $TMPDIR/dev2.py <<'EOF'
import pickle, sys
sys.path.insert(0,'.')
import numpy as np, pandas as pd, culm
files, tr, data = pickle.load(open(sys.argv[1],'rb'))
el=culm.all_elements(data, tr[tr.task=="oned_targets"])
k=el[el.keep_mean]
for s in np.arange(0.5,1.81,0.05):
    R=np.abs(np.mean(np.exp(2j*np.pi*k.D/(0.025*s))))
    print(f"{s:.2f} {R:.3f}", end=" | ")
print()
# rest positions: samples with low speed
rows=[]
for r in tr[tr.task=="oned_targets"].itertuples():
    p=culm.lowpass(data[r.path][[culm.PAPER_X]].to_numpy())[:,0]
    v=np.abs(culm.velocity(p[:,None])[:,0])
    rest=v<0.01
    # segment rests
    idx=np.flatnonzero(np.diff(np.r_[0,rest.astype(int),0]))
    st,en=idx[::2],idx[1::2]
    pos=[np.median(p[a:b]) for a,b in zip(st,en) if b-a>=12]
    d=np.abs(np.diff(pos)); d=d[d>0.015]
    rows+=list(d)
d=np.array(rows); print(len(d))
for s in np.arange(0.5,1.81,0.05):
    R=np.abs(np.mean(np.exp(2j*np.pi*d/(0.025*s))))
    print(f"{s:.2f} {R:.3f}", end=" | ")
EOF
$TMPDIR/venv/bin/python $TMPDIR/dev2.py $TMPDIR/data.pkl
```

```
0.50 0.027 | 0.55 0.017 | 0.60 0.056 | 0.65 0.038 | 0.70 0.046 | 0.75 0.017 | 0.80 0.052 | 0.85 0.023 | 0.90 0.032 | 0.95 0.043 | 1.00 0.247 | 1.05 0.137 | 1.10 0.037 | 1.15 0.025 | 1.20 0.038 | 1.25 0.040 | 1.30 0.021 | 1.35 0.041 | 1.40 0.103 | 1.45 0.083 | 1.50 0.051 | 1.55 0.102 | 1.60 0.018 | 1.65 0.061 | 1.70 0.056 | 1.75 0.070 | 1.80 0.104 | 
911
0.50 0.056 | 0.55 0.015 | 0.60 0.055 | 0.65 0.031 | 0.70 0.060 | 0.75 0.054 | 0.80 0.041 | 0.85 0.012 | 0.90 0.027 | 0.95 0.052 | 1.00 0.275 | 1.05 0.157 | 1.10 0.052 | 1.15 0.039 | 1.20 0.048 | 1.25 0.050 | 1.30 0.040 | 1.35 0.038 | 1.40 0.104 | 1.45 0.095 | 1.50 0.064 | 1.55 0.125 | 1.60 0.036 | 1.65 0.079 | 1.70 0.058 | 1.75 0.076 | 1.80 0.111 |
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; cat > $TMPDIR/dev3.py <<'EOF'
import pickle, sys, time
sys.path.insert(0,'.')
import numpy as np, pandas as pd, culm, zlib
from scipy.signal import find_peaks
files, tr, data = pickle.load(open(sys.argv[1],'rb'))
el=culm.all_elements(data, tr[tr.task.isin(["ellipse","pf4_3","boston_cu","can","random"])])
print(el[el.keep_mean].groupby("task").tf.describe(percentiles=[.1,.5,.9]).round(3))
EOF
$TMPDIR/venv/bin/python $TMPDIR/dev3.py $TMPDIR/data.pkl; sed -n 137,200p culm.py
```

```
count   mean    std    min    10%    50%    90%    max
task                                                              
boston_cu  1242.0  0.272  0.156  0.100  0.133  0.225  0.474  1.442
can        1489.0  0.564  0.319  0.100  0.225  0.475  1.052  1.867
ellipse    1125.0  1.213  0.714  0.158  0.378  1.075  2.217  3.858
pf4_3      2509.0  0.571  0.241  0.142  0.265  0.550  0.883  1.733
random     4229.0  0.343  0.205  0.100  0.142  0.300  0.608  1.875
def lowpass(pos: np.ndarray, order: int = 4) -> np.ndarray:
    """Zero-phase Butterworth low-pass at 10 Hz along axis 0. The design is open (claims O1):
    order 4 is the standard reading, order 2 the variant."""
    from scipy.signal import butter, filtfilt
    b, a = butter(order, CUTOFF_HZ / (FS / 2))
    return filtfilt(b, a, pos, axis=0)


def velocity(pos: np.ndarray, method: str = "central") -> np.ndarray:
    """Velocity (m/s) along axis 0. Central difference (MATLAB gradient) is the standard choice
    (claims O2); `forward` is the variant."""
    if method == "central":
        return np.gradient(pos, 1 / FS, axis=0)
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miranda-2018; cat > $TMPDIR/dev4.py <<'EOF'
import sys, time, zlib
sys.path.insert(0,'.')
import numpy as np, pandas as pd, culm
from scipy.signal import find_peaks
PROM = (0.05, 0.1, 0.25)
def simulate(rng, dmax, tf, noise, n_el=30, gap=(0.1, 1.0)):
    pieces, pos = [], 0.0
    for _ in range(n_el):
        g = np.full(int(rng.uniform(*gap) * culm.FS), pos)
        D = rng.uniform(0.005, dmax) * rng.choice([-1, 1])
        n = int(round(tf * culm.FS)) + 1
        t = np.linspace(0, tf, n)
        x = pos + D * (6 * (t / tf) ** 5 - 15 * (t / tf) ** 4 + 10 * (t / tf) ** 3)
        pieces += [g, x[1:]]
        pos = x[-1]
    pieces.append(np.full(int(0.5 * culm.FS), pos))
    p = np.concatenate(pieces)
    return p + rng.uniform(-noise, noise, len(p)) if noise else p
def analyse(p):
    df = pd.DataFrame({"t": np.arange(len(p)) / culm.FS, "x": p})
    el = culm.element_table(df, "ellipse", ("x",))
    el = el[culm.keep(el, "ellipse", "mean")]
    v = np.abs(culm.velocity(culm.lowpass(p[:, None]))[:, 0])
    pk = {"strict": [], **{f"prom{f:g}": [] for f in PROM}}
    for a, n in zip(el.start, el.n):
        s = v[a:a + n]
        pk["strict"].append(int(np.sum((s[1:-1] > s[:-2]) & (s[1:-1] >= s[2:]))))
        for f in PROM:
            pk[f"prom{f:g}"].append(len(find_peaks(s, prominence=f * s.max())[0]))
    slope = np.polyfit(np.log10(el.D), np.log10(el.vmean), 1)[0] if len(el) > 2 else np.nan
    return dict(slope=slope, n=len(el), **{k: np.mean(x) if x else np.nan for k, x in pk.items()})
base = zlib.crc32(b"miranda-2018/figs1-noise-robustness")
rng = np.random.default_rng(base + 2)
t0=time.time(); rows=[]
for tf in (0.25,):
  for gap in ((0.1,1.0),(0.0,0.1)):
    for dmax in (2.0,0.2):
        for i in range(20):
            for noise in (0, 1e-3):
                rows.append(dict(tf=tf, gap=gap[1], dmax=dmax, noise=noise, **analyse(simulate(rng, dmax, tf, noise, gap=gap))))
print(time.time()-t0, len(rows))
print(pd.DataFrame(rows).groupby(["tf","gap","dmax","noise"]).mean().round(3))
EOF
$TMPDIR/venv/bin/python $TMPDIR/dev4.py
```

```
1.805952548980713 160
                     slope      n  strict  prom0.05  prom0.1  prom0.25
tf   gap dmax noise                                                   
0.25 0.1 0.2  0.000  0.959  28.45   1.145     1.058    1.054     1.043
              0.001  0.962  28.35   1.173     1.074    1.067     1.058
         2.0  0.000  0.968  28.60   1.139     1.061    1.056     1.043
              0.001  0.968  28.80   1.130     1.055    1.046     1.041
     1.0 0.2  0.000  1.000  30.00   1.000     1.000    1.000     1.000
              0.001  1.028  30.00   1.127     1.017    1.003     1.000
         2.0  0.000  1.000  30.00   1.000     1.000    1.000     1.000
              0.001  1.001  30.00   1.007     1.000    1.000     1.000
```

**Agent calls Bash**

```bash
cd paper; grep -n "Table S1" 10.1038-s41598-018-29470-y.txt | head;
```

```
169:Figure 6A shows the values of the correlation coefficients estimated to assess if the movement elements matched the values predicted by Equation 5 . The average correlation coefficient values ranged from 0.77 to 0.89, thus indicating that the movement elements fit well the velocity profiles predicted by Equation 5 . The only task that did not appear to consist of movement elements obeying Equation 5 was the performance of one-dimensional movements without targets. A Friedman ANOVA test showed a significant difference (Friedman χ 2 (13) = 71.67, p ≅ 3.9 E-10) among the correlation coefficient values across tasks. Pairwise comparisons performed using the Conover post-hoc test for dependent samples showed consistent differences between the correlation coefficient values for the one-dimensional movements without targets vs. all other tasks. A few other differences were identified among the correlation coefficient values for the other tasks. However, the magnitude of such differences was small. Detailed results are shown in the Supplementary Information section (Table S1 ).
373:Table S1 shows the differences observed across tasks in how closely the movement elements 
825:Table S1.  Results of Conover post-hoc tests comparing the correlation coefficients estimated for different tasks (Friedman chi-squared=71.67, df=13,
```

**Agent calls Bash**

```bash
cd paper; sed -n 760,830p 10.1038-s41598-018-29470-y.txt
```

```
0.51 
0.60 
0.04 
2.1E-5 
3D Can of Soda 
 
 
 
 
 
 
 
 
 
 
0.90 
7.1E-3 
1.4E-6 
3D Random Movements 
 
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/miranda-2018/README.md; ls questions/miranda-2018* 2>/dev/null; cat questions/README.md | head -60; ls questions/*.yaml | head -3 | xargs -I{} sh -c 'echo == {}; head -30 {}'
```

```
# Miranda, Daneault, Vergara-Diaz et al. (2018) from PhysioNet culm

Tests the findings of [Miranda et al. (2018)](https://doi.org/10.1038/s41598-018-29470-y) on
[PhysioNet culm 1.0.0](https://physionet.org/content/culm/1.0.0/), the marker trajectories of ten
subjects drawing ellipses and pure frequency figures, writing "Boston" and "Harvard", reaching for
a can, moving at random and sliding a pen along a ruler with and without targets. Each axis'
velocity is cut into movement elements at its zero crossings, and the elements are compared with
the minimum-jerk profile (Equation 5), their mean velocity with their displacement (Equation 6),
and the constant K (Equation 4).

| Claim | Outcome |
|---|---|
| One-third power law in ellipse drawing (Figure 1B) | Not reproduced |
| Two x elements per ellipse repetition (Figure 1C) | Reproduced |
| Ellipse group values | Partially reproduced (K too large) |
| Pure frequency shape correlations | Reproduced (assumed per-subject mean) |
| Pure frequency scaling | Partially reproduced |
| Handwriting shape correlations | Partially reproduced |
| Handwriting scaling | Partially reproduced |
| 3D shape correlations | Reproduced (assumed per-subject mean) |
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [7,8,48,49,60,61,69,70]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
EOF
```

```
===== 7
print("extent (m) of the files' X and Y columns, median over trials")
print(ext[ext.task.isin(["oned_targets", "oned_no_targets", "boston_cu", "harvard_ca"])]
      .groupby("task")[["X", "Y"]].median().round(3).to_string())
===== 8
The paper's x axis is medio-lateral and its y axis antero-posterior (Methods, Experimental
Procedures), and the ruler movements are "in the x-direction" (Results, One-Dimensional
Movements). In the files the ruler movements run along Y (about 1.2 m) and barely along X
(about 3 cm), and the words are written along Y. The files' Y is the paper's x and the files' X is
the paper's y; the project page does not define the axes. The analysis uses the paper's axes
(`culm.PAPER_X = "y"`). This matters for the 1D tasks, which use x alone, and for
fig1c-two-elements-per-repetition, which counts x elements.
===== 48
rows = []
for key in READINGS + [(4, "forward", "mean")]:
    e = EL[key[:2]]
    k = e[(e.task == "oned_no_targets") & e[f"keep_{key[2]}"]]
    lin = k.groupby("subject").apply(lambda d: np.corrcoef(d.D, d.vmean)[0, 1], include_groups=False)
    g = culm.group(P[key]).loc["oned_no_targets"]
    for agg in ("r_mean", "r_median"):
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit.py <<'PYEOF'
import json
path = 'entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb = json.load(open(path))
C = nb['cells']
src = lambda i: ''.join(C[i]['source'])
def setsrc(i, s):
    C[i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i)
    assert old in s, (i, old[:60])
    setsrc(i, s.replace(old, new))
def code(s, tags=None):
    return {"cell_type": "code", "execution_count": None, "metadata": {"tags": tags} if tags else {}, "outputs": [], "source": s.splitlines(keepends=True)}
def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s.splitlines(keepends=True)}

# header: which O6 reading governs
rep(0, "the per-subject mean of the\nelement correlations (O6) and K with D in m (O7).",
    "the per-subject mean of the\nelement correlations (O6) and K with D in m (O7). Where the O6 readings disagree (purefreq-shape,\nthreed-shape and the tests built on them), the outcome is the per-subject mean's, marked as\nassumed. K is judged with D in m only: the files and the paper's figures are in metres, and the\ncm and mm readings, which the claims file asks for, are shown but match only because they shrink K\ntowards 0 where the paper's SD exceeds its mean.")

# cell 6: ruler scale check reference
rep(6, "the data cannot tell whether the templates\nwere printed larger than stated or the positions are scaled.",
    "the ruler check below shows that the position\nscale is right, so the ellipses drawn were larger than the Methods state.")

# cell 16: rounding-safe judge, more per-subject tables
rep(16, 'print("\\nrange of per-subject values, main reading")',
    'print("\\nper-subject regression correlation (main reading)")\n'
    'print(P[MAIN].pivot(index="subject", columns="task", values="reg_r")[culm.TASKS].round(3).to_string())\n'
    'print("\\nper-subject K, D in m (main reading)")\n'
    'print(P[MAIN].pivot(index="subject", columns="task", values="K")[culm.TASKS].map(lambda x: f"{x:.2g}").to_string())\n'
    'print("\\nrange of per-subject values, main reading")')
rep(16, '    """Each measured value against (value, tolerance); True where it is inside."""\n    return [abs(m - v) <= tol for m, (v, tol) in zip(measured, expected)]',
    '    """Each measured value against (value, tolerance); True where it is inside. The 1E-9 margin keeps\n    a value on the bound (2.2 against 2 +/- 0.2) from failing by floating-point rounding."""\n    return [abs(m - v) <= tol + 1e-9 for m, (v, tol) in zip(measured, expected)]')

# cell 21/22 fig1c
rep(21, 'outcome="reproduced" if abs(med - 2) <= 0.2 else "not_reproduced"))',
    'outcome="reproduced" if judge([med], [(2, 0.2)])[0] else "not_reproduced"))')
setsrc(22, "**Result: reproduced.** The median number of retained x elements per repetition is 2.0 under every reading (1.6 to 4.4 over trials). S02 has 4.0 to 4.4 per repetition on every ellipse. With the files' X column in place of the paper's x the median is 2.2, on the bound of 2 +/- 0.2.")

# cell 38 threed: sternum
rep(38, "Reading O3 (pen tip or hand marker for the random movements) cannot be run: each file holds one\nmarker, and which one is not said.",
    "Reading O3 (pen tip or hand marker for the random movements) cannot be run, nor can positions be\ntaken relative to the sternum marker: each of the 431 files holds one marker (columns t, x, y, z),\nand which one is not said.")

# Friedman
rep(51, '''        ok = st.pvalue < 0.05 and abs(st.statistic - 71.67) <= 7.17
        rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], per_subject_r=agg,
                         chi2=round(st.statistic, 3), df=M.shape[1] - 1, p=st.pvalue,
                         outcome="reproduced" if ok else "not_reproduced"))''',
'''        sig, near = st.pvalue < 0.05, abs(st.statistic - 71.67) <= 7.17
        rows.append(dict(order=key[0], velocity=key[1], min_v_rule=key[2], per_subject_r=agg,
                         chi2=round(st.statistic, 3), df=M.shape[1] - 1, p=st.pvalue, p_below_005=sig,
                         chi2_within_10pct=near, below_lower_bound_by=round(64.503 - st.statistic, 3),
                         outcome="reproduced" if sig and near else "partially_reproduced" if sig else "not_reproduced"))''')

# Conover: compare the other pairs with the paper, 1D pair
rep(54, 'print("\\nmain reading, p of 1D without targets against each task")',
    'print("\\nmain reading, number of pairs among the other 12 tasks at p < 0.05, and the smallest p:",\n'
    '      int((np.triu(pc.drop(index="oned_no_targets", columns="oned_no_targets").to_numpy(), 1)[np.triu_indices(12, 1)] < 0.05).sum()),\n'
    '      "of 66")\n'
    'print("\\nmain reading, p of 1D without targets against each task")')

# tables2: normal approximation as in Table S2
rep(66, '''            w = stats.wilcoxon(x, y)
            d_xy = x - y''',
'''            w = stats.wilcoxon(x, y, method="approx", correction=False)   # Table S2's Z and p
            w_exact = stats.wilcoxon(x, y, method="exact")
            d_xy = x - y''')
rep(66, '''W_min=w.statistic, W_plus=w_plus, p=w.pvalue,
                             p_bonf=min(1, w.pvalue * 9), sig=w.pvalue * 9 < 0.05,''',
'''W_min=w.statistic, W_plus=w_plus, Z=w.zstatistic, p=w.pvalue,
                             p_bonf=min(1, w.pvalue * 9), sig=w.pvalue * 9 < 0.05,
                             p_exact=w_exact.pvalue, sig_exact=w_exact.pvalue * 9 < 0.05,''')
rep(66, '''for (rule, reading), d in S2.groupby(["min_v_rule", "reading"]):
    sig = set(d[d.sig].task)''',
'''for (rule, reading, test), d in (S2.assign(test="normal approximation")._append(
        S2.assign(test="variant: exact", sig=S2.sig_exact)).groupby(["min_v_rule", "reading", "test"], sort=False)):
    sig = set(d[d.sig].task)''')
rep(66, "summ.append(dict(min_v_rule=rule, reading=reading, significant=",
         "summ.append(dict(min_v_rule=rule, reading=reading, test=test, significant=")
rep(66, "S2 = pd.DataFrame(rows)\nprint(S2.round(4).to_string(index=False))",
    "S2 = pd.DataFrame(rows)\nprint(S2.round(4).to_string(index=False))\n"
    "n_pairs = 20\nmu, sd = n_pairs * (n_pairs + 1) / 4, np.sqrt(n_pairs * (n_pairs + 1) * (2 * n_pairs + 1) / 24)\n"
    "print(\"Table S2's W against its Z and p under the normal approximation, n = 20, no continuity correction:\",\n"
    "      {W: (round((W - mu) / sd, 2), float(f\"{2 * stats.norm.sf(abs(W - mu) / sd):.2g}\")) for W in (10, 4, 44, 46, 76)})")

# insert ruler check after cell 6 and sweep after cell 72 (do later inserts first)
sweep = code('''from scipy.signal import find_peaks

PROM = (0.05, 0.10, 0.25)


def simulate_gap(rng, dmax, tf, noise, gap):
    """As `simulate`, with the rest between elements drawn uniformly from `gap` (s)."""
    pieces, pos = [], 0.0
    for _ in range(30):
        pieces.append(np.full(int(rng.uniform(*gap) * culm.FS), pos))
        D = rng.uniform(0.005, dmax) * rng.choice([-1, 1])
        t = np.linspace(0, tf, int(round(tf * culm.FS)) + 1)
        x = pos + D * (6 * (t / tf) ** 5 - 15 * (t / tf) ** 4 + 10 * (t / tf) ** 3)
        pieces.append(x[1:])
        pos = x[-1]
    pieces.append(np.full(int(0.5 * culm.FS), pos))
    p = np.concatenate(pieces)
    return p + rng.uniform(-noise, noise, len(p)) if noise else p


def analyse_peaks(p):
    """Slope, element count and peaks per element under four peak rules: every strict local maximum
    of the filtered speed (the rule above), and maxima whose prominence is at least 5, 10 or 25% of
    the element's peak speed."""
    df = pd.DataFrame({"t": np.arange(len(p)) / culm.FS, "x": p})
    el = culm.element_table(df, "ellipse", ("x",))
    el = el[culm.keep(el, "ellipse", "mean")]
    v = np.abs(culm.velocity(culm.lowpass(p[:, None]))[:, 0])
    pk = {"local_max": [], **{f"prom_{f:g}": [] for f in PROM}}
    for a, n in zip(el.start, el.n):
        s = v[a:a + n]
        pk["local_max"].append(int(np.sum((s[1:-1] > s[:-2]) & (s[1:-1] >= s[2:]))))
        for f in PROM:
            pk[f"prom_{f:g}"].append(len(find_peaks(s, prominence=f * s.max())[0]))
    slope = np.polyfit(np.log10(el.D), np.log10(el.vmean), 1)[0] if len(el) > 2 else np.nan
    return dict(slope=slope, n=len(el), **{k: np.mean(x) if x else np.nan for k, x in pk.items()})


# Element durations of the recorded tasks, for the range of durations simulated
e = EL[(4, "central")]
print("recorded element durations (s), main reading: median by task")
print(e[e.keep_mean].groupby("task").tf.median().reindex(culm.TASKS).round(3).to_string())

t0 = time.time()
rng = np.random.default_rng(base_seed + 2)          # third generator of this claim
sweep = []
for tf in (0.25, 0.5, 1.0):
    for gap in ((0.1, 1.0), (0.0, 0.1)):
        for dmax in (2.0, 1.0, 0.2):
            for i in range(100):
                for noise in (0, 1e-3):
                    sweep.append(dict(tf=tf, gap=f"{gap[0]}-{gap[1]} s", dmax=dmax, noise_mm=noise * 1000,
                                      **analyse_peaks(simulate_gap(rng, dmax, tf, noise, gap))))
sweep = pd.DataFrame(sweep)
print(f"\\n{len(sweep)} series in {time.time() - t0:.0f} s, claim's seed + 2")
SW = sweep.groupby(["tf", "gap", "dmax", "noise_mm"]).mean(numeric_only=True).drop(columns="series", errors="ignore")
print(SW.round(3).to_string())
judged = []
for (tf, gap), d in SW.groupby(level=["tf", "gap"]):
    row = dict(tf=tf, gap=gap)
    s0 = d.xs(0.0, level="noise_mm").slope
    s1 = d.xs(1.0, level="noise_mm").slope
    row["slope_ok"] = bool(((s1 - s0).abs() <= 0.1 * s0.abs()).all())
    row["n_ok"] = bool(((d.n - 30).abs() <= 3).all())
    for k in ["local_max"] + [f"prom_{f:g}" for f in PROM]:
        row[f"peaks_ok_{k}"] = bool(((d[k] - 1).abs() <= 0.1).all())
    judged.append(row)
print("\\nper duration and gap, over the three Dmax sets: is each part inside its 10% band at 0 and 1 mm?")
print(pd.DataFrame(judged).to_string(index=False))''', ['claim:figs1-noise-robustness'])
C.insert(73, sweep)

ruler = code('''# The ruler marks are 2.5 cm apart (Methods, Experimental Procedures). If the positions are in true
# metres, the displacements of the 1D-with-targets elements on the paper's x cluster at multiples of
# 2.5 cm. The mean resultant length of exp(2 pi i D / (0.025 s)) measures that clustering for a scale
# factor s; it is near 0 when D bears no relation to the spacing.
e1 = culm.all_elements(data, tr[tr.task == "oned_targets"])
d1 = e1[e1.keep_mean].D.to_numpy()
scales = np.round(np.arange(0.5, 1.801, 0.01), 2)
R = pd.Series([np.abs(np.mean(np.exp(2j * np.pi * d1 / (0.025 * s)))) for s in scales], index=scales)
print(f"{len(d1)} elements, D from {d1.min():.3f} to {d1.max():.3f} m")
print("resultant length by scale factor, the 8 largest:", R.nlargest(8).round(3).to_dict())
print(f"median over all scale factors {R.median():.3f}; at s = 1.30 (the ellipse ratio) {R[1.3]:.3f}")
print("D / 2.5 cm, elements per bin of 0.25 (first 40 bins):",
      np.histogram(d1 / 0.025, bins=np.arange(0, 10.01, 0.25))[0].tolist())''', ['sanity', 'finding-ellipse-scale'])
C.insert(7, ruler)
C.insert(8, md("The element displacements of the 1D task with targets cluster at multiples of 2.5 cm at a scale\nfactor of 1 and at no other scale tried, so the positions are in true metres along the paper's x.\nThe ellipses' 1.3 to 1.4 times larger extents are then in the drawings, not in the data's scale."))
json.dump(nb, open(path, 'w'), indent=1, ensure_ascii=False)
open(path, 'a').write('\n')
PYEOF
python $TMPDIR/edit.py && python -c "
import json;nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c['metadata'].get('tags'),''.join(c['source'])[:60].replace('\n',' '))" | sed -n 1,12p; git diff --stat
```

```
0 markdown None # Reproducing Miranda et al. (2018) from PhysioNet culm  **P
1 code None import time import warnings import zlib  import numpy as np 
2 markdown None ## Data check  Each check of the description against the val
3 code ['sanity'] print("files per subject and task (13 tasks of the paper; S0
4 markdown None The files hold one marker each with time, x, y and z, as the
5 code ['sanity', 'finding-ellipse-scale'] print("ellipse trials: extent along Y (2nd to 98th percentil
6 markdown None The ellipse files are in order of size (01 the smallest, 05 
7 code ['sanity', 'finding-ellipse-scale'] # The ruler marks are 2.5 cm apart (Methods, Experimental Pr
8 markdown None The element displacements of the 1D task with targets cluste
9 code ['finding-axes-swapped'] print("extent (m) of the files' X and Y columns, median over
10 markdown None The paper's x axis is medio-lateral and its y axis antero-po
11 code ['finding-s07-boston-labels'] def pen_lifts(d):     z = culm.lowpass(d[["z"]].to_numpy())[
 entries/miranda-2018/reproduce_miranda_2018.ipynb | 169 ++++++++++++++++++++--
 tools/authors.py                                  |   1 +
 tools/backfill_summaries.py                       |   4 +-
 tools/build_reuse_targets.py                      |   1 +
 tools/build_site.py                               |  71 ++++++++-
 tools/contributors.py                             |   1 +
 tools/conversion_issue.py                         |   1 +
 tools/institutions.py                             |   1 +
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git diff entries/miranda-2018/reproduce_miranda_2018.ipynb | head -40; tail -c 100 entries/miranda-2018/reproduce_miranda_2018.ipynb | od -c | tail -3
```

```
diff --git a/entries/miranda-2018/reproduce_miranda_2018.ipynb b/entries/miranda-2018/reproduce_miranda_2018.ipynb
index 1756279..191c6be 100644
--- a/entries/miranda-2018/reproduce_miranda_2018.ipynb
+++ b/entries/miranda-2018/reproduce_miranda_2018.ipynb
@@ -61,7 +61,11 @@
     "opening comment). Every reading named there is run. The main reading, used where the readings\n",
     "disagree, is a zero-phase 4th-order Butterworth (O1), central-difference velocity (O2), the\n",
     "1 cm/s minimum applied to the element's mean absolute velocity (O4), the per-subject mean of the\n",
-    "element correlations (O6) and K with D in m (O7). Why each is preferred is said in the attempt\n",
+    "element correlations (O6) and K with D in m (O7). Where the O6 readings disagree (purefreq-shape,\n",
+    "threed-shape and the tests built on them), the outcome is the per-subject mean's, marked as\n",
+    "assumed. K is judged with D in m only: the files and the paper's figures are in metres, and the\n",
+    "cm and mm readings, which the claims file asks for, are shown but match only because they shrink K\n",
+    "towards 0 where the paper's SD exceeds its mean. Why each is preferred is said in the attempt\n",
     "record and in `culm.py`."
    ]
   },
@@ -195,12 +199,47 @@
    "source": [
     "The ellipse files are in order of size (01 the smallest, 05 the largest), which the file names do\n",
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
for c in nb['cells']:
    s=''.join(c['source'])
    if '_append(' in s:
        s=s.replace('''(S2.assign(test="normal approximation")._append(
        S2.assign(test="variant: exact", sig=S2.sig_exact)).groupby(["min_v_rule", "reading", "test"], sort=False))''',
        '''pd.concat([S2.assign(test="normal approximation"), S2.assign(test="variant: exact", sig=S2.sig_exact)])
                               .groupby(["min_v_rule", "reading", "test"], sort=False))''')
        c['source']=s.splitlines(keepends=True)
        print(s)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
```

```
T2 = ["ellipse", "pf3", "pf4_3", "pf4_5", "pf0", "boston_cu", "boston_ca", "harvard_cu", "harvard_ca"]
PR = {rule: culm.element_profiles(data, tr[tr.task.isin(T2 + D3)], vel_rule=rule) for rule in ("mean", "peak")}
pts = list(range(20))
rows = []
for rule, prof in PR.items():
    for reading in ("a", "b"):
        for t in T2:
            d = prof[prof.task == t]
            if reading == "a":
                m = d.groupby("axis")[pts].mean()
            else:
                m = d.groupby(["subject", "axis"])[pts].mean().groupby("axis").mean()
            x, y = m.loc[culm.PAPER_X].to_numpy(), m.loc[culm.PAPER_Y].to_numpy()
            w = stats.wilcoxon(x, y, method="approx", correction=False)   # Table S2's Z and p
            w_exact = stats.wilcoxon(x, y, method="exact")
            d_xy = x - y
            ranks = stats.rankdata(np.abs(d_xy))
            w_plus = ranks[d_xy > 0].sum()             # R's V, the sum of positive ranks
            rows.append(dict(min_v_rule=rule, reading=reading, task=t, n_x=int((d.axis == culm.PAPER_X).sum()),
                             n_y=int((d.axis == culm.PAPER_Y).sum()), W_min=w.statistic, W_plus=w_plus, Z=w.zstatistic, p=w.pvalue,
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
for c in nb['cells']:
    s=''.join(c['source'])
    old='''for (rule, reading, test), d in pd.concat([S2.assign(test="normal approximation"), S2.assign(test="variant: exact", sig=S2.sig_exact)])
                               .groupby(["min_v_rule", "reading", "test"], sort=False)):'''
    if old in s:
        s=s.replace(old,'''both = pd.concat([S2.assign(test="normal approximation"), S2.assign(test="variant: exact", sig=S2.sig_exact)])
for (rule, reading, test), d in both.groupby(["min_v_rule", "reading", "test"], sort=False):''')
        c['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
cat > $TMPDIR/runnb.py <<'EOF'
import json, sys, pickle, io, contextlib
sys.path.insert(0, 'entries/miranda-2018')
nb = json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
g = {}
skip = set(int(x) for x in sys.argv[1].split(',')) if len(sys.argv) > 1 else set()
for i, c in enumerate(nb['cells']):
    if c['cell_type'] != 'code' or i in skip: continue
    s = ''.join(c['source'])
    if i == 1:
        s = s.split('started = time.time()')[0] + "started=time.time()\nfiles, tr, data = pickle.load(open('" + __import__('os').environ['TMPDIR'] + "/data.pkl','rb'))\nraw=data\nsums_sha=''\n"
        s = "import pickle\n" + s
    print(f"##### cell {i}", flush=True)
    exec(compile(s, f"cell{i}", "exec"), g)
EOF
python - <<'EOF'
import json
nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': print(i, ''.join(c['source'])[:50].replace('\n',' '))
EOF
```

```
1 import time import warnings import zlib  import nu
3 print("files per subject and task (13 tasks of the
5 print("ellipse trials: extent along Y (2nd to 98th
7 # The ruler marks are 2.5 cm apart (Methods, Exper
9 print("extent (m) of the files' X and Y columns, m
11 def pen_lifts(d):     z = culm.lowpass(d[["z"]].to
13 cnt = tr.groupby(["task", "subject"]).size().unsta
15 for p, d in raw.items():     zero = (d[["x", "y", 
18 t0 = time.time() EL = {(o, v): culm.all_elements(d
20 def power_law_slope(d, axes, order):     p = culm.
23 rows = [] for (o, v), e in EL.items():     for rul
26 def group_claim(tasks, shape=None, slope=None, reg
29 PF = ["pf3", "pf4_3", "pf4_5", "pf0"] T = group_cl
32 T = group_claim(PF, slope=dict(zip(PF, [(0.54, 0.1
35 HW = ["boston_cu", "boston_ca", "harvard_cu", "har
38 T = group_claim(HW, slope=dict(zip(HW, [(0.60, 0.0
41 D3 = ["can", "random"] T = group_claim(D3, shape=d
44 T = group_claim(D3, slope=dict(zip(D3, [(0.64, 0.0
47 T = group_claim(["oned_targets"], shape={"oned_tar
50 rows = [] for key in READINGS + [(4, "forward", "m
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; time $TMPDIR/venv/bin/python $TMPDIR/runnb.py > $TMPDIR/dev_out.txt 2>&1; tail -5 $TMPDIR/dev_out.txt
```

```
Tue Dec  8 13:56:28 UTC 2026

real	4m43.853s
user	4m44.135s
sys	0m0.187s
0.25 0.1-1.0 s      True  True               False                True               True                True
0.50 0.0-0.1 s      True  True               False               False              False               False
0.50 0.1-1.0 s      True  True               False               False              False                True
1.00 0.0-0.1 s      True  True               False               False              False               False
1.00 0.1-1.0 s     False  True               False               False              False               False
```

**Agent calls Bash**

```bash
cd  awk '/##### cell 7$/,/##### cell 9$/' $TMPDIR/dev_out.txt; awk '/##### cell 23$/,/##### cell 26$/' $TMPDIR/dev_out.txt | head -20; awk '/##### cell 53$/,/##### cell 54$/' $TMPDIR/dev_out.txt; awk '/##### cell 56$/,/##### cell 59$/' $TMPDIR/dev_out.txt|head -20; awk '/##### cell 68$/,/##### cell 71$/' $TMPDIR/dev_out.txt | tail -22; awk '/##### cell 75$/,0' $TMPDIR/dev_out.txt
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/798e69d3-439a-43da-a655-946364457be7/tool-results/b7kdelfkt.txt

Preview (first 2KB):
##### cell 7
935 elements, D from 0.020 to 1.103 m
resultant length by scale factor, the 8 largest: {1.02: 0.381, 1.01: 0.371, 1.03: 0.277, 1.0: 0.247, 1.04: 0.153, 1.06: 0.148, 1.05: 0.137, 0.98: 0.133}
median over all scale factors 0.048; at s = 1.30 (the ellipse ratio) 0.021
D / 2.5 cm, elements per bin of 0.25 (first 40 bins): [0, 0, 0, 12, 14, 3, 3, 16, 26, 7, 6, 6, 12, 4, 1, 9, 8, 5, 2, 15, 27, 11, 3, 5, 7, 10, 4, 12, 18, 14, 3, 9, 21, 17, 6, 8, 32, 21, 3, 7]
##### cell 9
##### cell 23
 order velocity min_v_rule               axis  median  min  max    outcome
     4  central       mean paper x (files' Y)     2.0  1.6  4.4 reproduced
     4  central       mean  variant: files' X     2.2  0.8  4.4 reproduced
     4  central       peak paper x (files' Y)     2.0  1.6  4.4 reproduced
     4  central       peak  variant: files' X     2.2  1.6  4.4 reproduced
     2  central       mean paper x (files' Y)     2.0  1.6  4.4 reproduced
     2  central       mean  variant: files' X     2.2  0.8  4.4 reproduced
     2  central       peak paper x (files' Y)     2.0  1.6  4.4 reproduced
     2  central       peak  variant: files' X     2.2  1.6  4.4 reproduced
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$TMPDIR/dev_out.txt; awk '/##### cell 53$/,/##### cell 56$/' $f | head -14; awk '/##### cell 56$/,/##### cell 59$/' $f| sed -n 12,16p; awk '/##### cell 68$/,/##### cell 71$/' $f | tail -14; awk '/##### cell 75$/,0' $f
```

```
##### cell 53
 order velocity min_v_rule per_subject_r   chi2  df            p  p_below_005  chi2_within_10pct  below_lower_bound_by              outcome
     4  central       mean        r_mean 64.299  12 3.673317e-09         True              False                 0.204 partially_reproduced
     4  central       mean      r_median 61.741  12 1.085119e-08         True              False                 2.762 partially_reproduced
     4  central       peak        r_mean 64.629  12 3.193007e-09         True               True                -0.126           reproduced
     4  central       peak      r_median 62.716  12 7.185088e-09         True              False                 1.787 partially_reproduced
     2  central       mean        r_mean 63.310  12 5.588740e-09         True              False                 1.193 partially_reproduced
     2  central       mean      r_median 62.585  12 7.597247e-09         True              False                 1.918 partially_reproduced
     2  central       peak        r_mean 64.497  12 3.377144e-09         True              False                 0.006 partially_reproduced
     2  central       peak      r_median 63.059  12 6.214523e-09         True              False                 1.444 partially_reproduced
     4  forward       mean        r_mean 64.035  12 4.108726e-09         True              False                 0.468 partially_reproduced
     4  forward       mean      r_median 58.945  12 3.512237e-08         True              False                 5.558 partially_reproduced

chi-squared of the main reading at 13 degrees of freedom would give p = 8.84e-09
     4  forward       mean      r_median                 11           28/66          0.848          0.934 partially_reproduced

main reading, number of pairs among the other 12 tasks at p < 0.05, and the smallest p: 31 of 66

main reading, p of 1D without targets against each task
      peak       b  boston_ca  770  710   27.0   183.0 -2.9119 0.0036  0.0323  Tru
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$TMPDIR/dev_out.txt; awk '/##### cell 47$/,/##### cell 50$/' $f | head -22; awk '/##### cell 18$/,/##### cell 20$/' $f | sed -n '/per-subject regression/,/range of per-subject/p'
```

```
##### cell 47
expected: {'r 1D with targets': (0.89, 0.03), 'alpha 1D with targets': (0.55, 0.03), 'reg r 1D with targets': (0.86, 0.07), 'K 1D with targets': (0.00703, 0.00724)}
 order velocity min_v_rule per_subject_r K_unit  r 1D with targets  alpha 1D with targets  reg r 1D with targets  K 1D with targets matches              outcome                                                      missed
     4  central       mean        r_mean      m             0.8317                 0.5814                 0.9209       1.783000e-02     1/4 partially_reproduced r 1D with targets, alpha 1D with targets, K 1D with targets
     4  central       mean        r_mean     cm             0.8317                 0.5814                 0.9209       1.783000e-06     2/4 partially_reproduced                    r 1D with targets, alpha 1D with targets
     4  central       mean        r_mean     mm             0.8317                 0.5814                 0.9209       1.783000e-08     2/4 partially_reproduced                    r 1D with targets, alpha 1D with targets
     4  central       mean      r_median      m             0.8980                 0.5814                 0.9209       1.783000e-02     2/4 partially_reproduced                    alpha 1D with targets, K 1D with targets
     4  central       mean      r_median     cm             0.8980                 0.5814                 0.9209       1.783000e-06     3/4 partially_reproduced                                       alpha 1D with targets
     4  central       mean      r_median     mm             0.8980                 0.5814                 0.9209       1.783000e-08     3/4 partially_reproduced                                       alpha 1D with targets
     4  central       peak        r_mean      m             0.8317                 0.5814                 0.9209       1.783000e-02     1/4 partially_reproduced r 1D with targets, alpha 1D with targets, K 1D with targets
     4  central       peak        r_mean     cm      
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$TMPDIR/dev_out.txt; awk '/##### cell 47$/,/##### cell 50$/' $f | grep forward; awk '/##### cell 26$/,/##### cell 29$/' $f | grep -c forward
```

```
4  forward       mean        r_mean      m             0.8327                 0.5800                 0.9205       1.757000e-02     2/4 partially_reproduced                        r 1D with targets, K 1D with targets
     4  forward       mean        r_mean     cm             0.8327                 0.5800                 0.9205       1.757000e-06     3/4 partially_reproduced                                           r 1D with targets
     4  forward       mean        r_mean     mm             0.8327                 0.5800                 0.9205       1.757000e-08     3/4 partially_reproduced                                           r 1D with targets
     4  forward       mean      r_median      m             0.8980                 0.5800                 0.9205       1.757000e-02     3/4 partially_reproduced                                           K 1D with targets
     4  forward       mean      r_median     cm             0.8980                 0.5800                 0.9205       1.757000e-06     4/4           reproduced                                                            
     4  forward       mean      r_median     mm             0.8980                 0.5800                 0.9205       1.757000e-08     4/4           reproduced                                                            
6
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import json
nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'): print(i, s[:70])
print(len(nb['cells']))
EOF
```

```
Tue Dec  8 14:01:44 UTC 2026
21 **Result: not reproduced.** With speed over x and y the median slope o
24 **Result: reproduced.** The median number of retained x elements per r
27 **Result: partially reproduced.** Under the main reading the shape cor
30 **Result: reproduced, resting on the per-subject mean (O6).** With per
33 **Result: partially reproduced.** The exponents 0.573, 0.752, 0.671 an
36 **Result: partially reproduced.** Boston cursive 0.845 and Harvard cur
39 **Result: partially reproduced.** The four exponents (0.610, 0.685, 0.
42 **Result: reproduced, resting on the per-subject mean (O6).** With per
45 **Result: partially reproduced.** The exponents 0.666 (can) and 0.668 
48 **Result: partially reproduced.** Under the main reading the shape cor
51 **Result: partially reproduced.** The shape correlation is 0.131 +/- 0
54 **Result: not reproduced, resting on the main reading.** Chi-squared i
57 **Result: reproduced, resting on the main reading.** 1D without target
60 **Result: reproduced.** Under every reading the task mean exponents ru
63 **Result: reproduced.** Against 2/3 the 95% interval includes the valu
66 **Result: partially reproduced.** K varies greatly across subjects: it
69 **Result: not reproduced.** Under every reading the adjusted test find
72 **Result: reproduced.** The Friedman p is 0.116 to 0.165 for the can a
76 **Result: partially reproduced, resting on the simulation details assu
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [52,67,73,77]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
EOF
```

```
===== 52
## fig6a-friedman

> The shape correlations differ across tasks (Friedman test, chi-squared = 71.67, p of about
> 3.9E-10).

Criterion: per-subject shape correlations of the 13 tasks of Table S1, subjects as blocks.
Reproduced when p < 0.05 and chi-squared is within 71.67 +/- 7.17 (64.50 to 78.84).
===== 67
## tables2-x-y-profiles

> For two-dimensional tasks the velocity profiles of x and y elements differ significantly only for
> ellipses (median difference 11%) and pure frequency nu = 4/3 (4%), by Wilcoxon tests with
> Bonferroni adjustment, and the differences are modest.

Criterion: per two-dimensional task, the amplitude-normalized mean profile of x and of y elements
at 20 points of normalized time, (a) pooled over subjects, (b) averaged per subject first; Wilcoxon
signed-rank test over the 20 paired points, Bonferroni over 9 tests. Percentage differences:
median of (x - y) / y and of |x - y| / ((x + y) / 2), times 100. Reproduced when only ellipse and
nu = 4/3 are significant and the medians match 11 +/- 1.1 and 4 +/- 0.4; partially when the set of
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit2.py <<'PYEOF'
import json
path = 'entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb = json.load(open(path)); C = nb['cells']
src = lambda i: ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))

rep(27, "with the peak velocity rule the regression correlation is 0.941, just above 0.94.",
    "with the peak velocity rule the regression correlation is 0.941, just above 0.94. Under the main reading the regression correlation (0.9386) is inside by only 0.0014. The cm and mm values of K are shown as the claims file asks; the files and the paper's figures are in metres, so K is judged with D in m.")
rep(33, "6 of 12 match with D in m and 7 of 12 with D in cm or mm, under every reading.",
    "6 of 12 match with D in m under every reading. With D in cm or mm 7 of 12 match, but the extra match only reflects K shrunk towards 0 inside a tolerance whose SD exceeds its mean; K is judged in m.")
rep(39, "with D in cm or mm every K matches. 7 of 12 values match with D in m and 11 of 12 with D in cm or mm, under every reading.",
    "they are about 3 to 8 times the paper's values. 7 of 12 values match with D in m under every reading. With D in cm or mm every K \"matches\", only because the paper's SDs exceed its means and the shrunk K lies near 0; K is judged in m.")
rep(45, "(and below it in cm or mm)", "(cm and mm shown, not judged)")
rep(48, "The exponent is outside under every named reading (0.581 to 0.591);",
    "The exponent is outside under every named reading (0.581 to 0.591; the main reading misses the bound of 0.58 by 0.001);")
rep(52, "Reproduced when p < 0.05 and chi-squared is within 71.67 +/- 7.17 (64.50 to 78.84).",
    "Reproduced when p < 0.05 and chi-squared is within 71.67 +/- 7.17 (64.50 to 78.84). The criterion\nnames no partial result; when only p < 0.05 holds, the difference across tasks is present with a\nsmaller chi-squared, recorded as partially reproduced.")
setsrc(54, "**Result: partially reproduced, resting on the main reading.** Chi-squared is 64.30 with 12 degrees of freedom (p = 3.7E-9), 0.20 below the lower bound of 64.50, so the difference across tasks is reproduced (p < 0.05) but chi-squared is just outside its tolerance. Across the readings chi-squared runs from 58.9 to 64.6 and p < 0.05 holds in all of them; one reading (order 4, peak rule, per-subject means) gives 64.63, inside, and nine are partial. The paper's p (3.95E-10) is the 13-degree tail of 71.67, where 13 tasks give 12 degrees.")
setsrc(57, "**Result: reproduced, resting on the main reading.** 1D without targets differs from all 12 other tasks (p from 8.8E-14 to 0.040, the largest against Harvard capitals), and the other tasks' mean correlations lie in 0.732 to 0.871, inside 0.69 to 0.98. One named reading (order 2, peak rule, per-subject medians) gives 11 of 12, partially reproduced. Two parts of the statement are not tested by the criterion and hold less well here: 31 of the 66 pairs among the other tasks differ at p < 0.05 (28 to 33 over the readings), more than the \"few\" of Table S1, and 1D with targets against 1D without gives p = 1.2E-7 against the paper's 0.02.")
rep(60, "the criterion judges the widened range, which holds.",
    "the criterion judges the widened range, which holds. Judged on the claim's expected values (each end of the range within 10%), the lowest regression correlation would fail and 3 of 4 would match; the difference between the expected values and the criterion is asked of a reader (questions/miranda-2018.yaml).")
rep(67, "Wilcoxon\nsigned-rank test over the 20 paired points, Bonferroni over 9 tests.",
    "Wilcoxon\nsigned-rank test over the 20 paired points, Bonferroni over 9 tests. The test is the normal\napproximation without continuity correction, as Table S2's Z and p show: with n = 20 its W of 10, 4\nand 44 give p = 3.9E-4, 1.6E-4 and 0.023, the printed values (computed below). The exact test is\nshown as a variant.")
setsrc(69, "**Result: partially reproduced.** With the normal approximation of Table S2, the adjusted test is significant for ellipse, nu = 4/3 and Boston capitals under all four readings, one task more than the paper's two. nu = 3 and nu = 4/5 (W = 32 and 33, p = 0.0064 and 0.0072) fall just above 0.05/9; with the exact test they are significant too, and the sets differ by 2 or 3. The median difference for ellipses is 9.1 to 10.8% as (x - y)/y and 9.9 to 11.4% as the symmetric difference, inside 11 +/- 1.1 under reading (b); for nu = 4/3 it is 4.6 to 4.9%, outside 4 +/- 0.4 under every reading. The sums of positive ranks are about 210 minus the paper's W for most tasks (ellipse 203 against 10, nu = 4/3 205 against 4), so the paper's differences have the opposite sign under the paper's axes as read here.")
rep(73, "Reproduced when, for noise up to 1 mm,",
    "The supplement does not define a peak (Figures S1 to S3, panel C, \"average number of peaks detected for\neach movement element ... Spurious peaks were detected as the amplitude of the additive noise\ncomponent increased\"). The main rule counts every strict local maximum of the filtered speed, the\ndefault of MATLAB's findpeaks, which the authors' MATLAB pipeline (Methods, Data Processing) would\nmost plainly use. The second cell runs, under the claim's third seed, durations of 0.25, 0.5 and\n1 s (the recorded elements' medians run from 0.23 to 1.1 s), gaps of 0 to 0.1 s as well as 0.1 to\n1 s, and peaks with a minimum prominence of 5, 10 or 25% of the element's peak speed.\nReproduced when, for noise up to 1 mm,")
setsrc(76, "**Result: partially reproduced, resting on the simulation details assumed.** For noise up to 1 mm the number of elements found stays between 29.1 and 30.0 of 30 in every set, and the mean slope within 10% of its noise-free value 1.0 in 5 of 6 sets (0.883 to 1.000 for 1 s elements with Dmax = 0.2 m). The mean number of peaks per element rises above 1.1 at 1 mm in every set (1.13 to 5.03 over the five seeds), so that part does not hold with peaks counted as local maxima of the filtered speed. The five seeds give the same outcome. The outcome depends on the details the supplement leaves open: in the sweep, every part holds for 0.25 s elements with any prominence rule, and for 0.5 s elements with 0.1 to 1 s gaps and the 25% rule (peaks 1.000 to 1.042); with 1 s elements, or with any duration and the local-maximum rule, the peaks part fails (up to 5.0 peaks per element), and with 1 s elements and 0.1 to 1 s gaps the slope part fails too (0.890 at Dmax = 0.2 m). The element count holds in every combination.")
s = src(77)
s = s.replace("| fig1c-two-elements-per-repetition | reproduced | no |", "| fig1c-two-elements-per-repetition | reproduced | no |")
s = s.replace("| fig6a-friedman | not reproduced (64.30 against 64.50 to 78.84) | main reading |",
              "| fig6a-friedman | partially reproduced (p < 0.05; chi-squared 64.30 against 64.50 to 78.84) | main reading |")
s = s.replace("| tables2-x-y-profiles | not reproduced | no |",
              "| tables2-x-y-profiles | partially reproduced (Boston capitals also significant) | no |")
s = s.replace("| figs1-noise-robustness (simulation, counted apart) | partially reproduced | simulation details |",
              "| figs1-noise-robustness (simulation, counted apart) | partially reproduced | simulation details (duration, gaps, peak rule) |")
s = s.replace("the units of K and the units paired in Table S2 are not given;",
              "the units of K and the units paired in Table S2 are not given;")
s = s.replace("S07's last three Boston files are taken as cursive.",
              "S07's last three Boston files are taken as cursive. K is judged with D in m. The Table S2 tests use\nthe normal approximation, which the table's Z and p show.")
s = s.replace("The ellipse extents are 1.3 to 1.4 times the stated sizes (second data\ncheck).",
              "The ellipse extents are 1.3 to 1.4 times the stated sizes, while the\n1D task's displacements fall on the ruler's 2.5 cm spacing at the files' scale, so the drawings,\nnot the positions, are larger than stated (`finding-ellipse-scale`).")
setsrc(77, s)
json.dump(nb, open(path, 'w'), indent=1, ensure_ascii=False); open(path, 'a').write('\n')
PYEOF
python $TMPDIR/edit2.py && git diff --stat entries/
```

```
entries/miranda-2018/reproduce_miranda_2018.ipynb | 219 ++++++++++++++++++----
 1 file changed, 185 insertions(+), 34 deletions(-)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
c=nb['cells'][73]; s=''.join(c['source'])
old="(the recorded elements' medians run from 0.23 to 1.1 s)"
assert old in s
s=s.replace(old,"(the recorded elements' medians run from 0.23 to 1.1 s in every task but 1D without\ntargets)")
c['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
python - <<'EOF'
p='entries/miranda-2018/README.md'
s=open(p).read()
for a,b in [("| Friedman test across tasks (Figure 6A) | Not reproduced (assumed main reading) |","| Friedman test across tasks (Figure 6A) | Partially reproduced (assumed main reading) |"),
            ("| x against y profiles (Table S2) | Not reproduced |","| x against y profiles (Table S2) | Partially reproduced |"),
            ("the ellipses are 1.3 to 1.4 times the stated sizes;","the ellipses are 1.3 to 1.4 times the stated sizes, although the 1D task's displacements confirm\nthe position scale against the ruler's 2.5 cm marks;"),
            ("task durations, and the axes.","task durations, the axes, and the position scale against the ruler's 2.5 cm marks."),
            ("It takes about seven minutes: two to read the 431\n  files, five for the noise simulation.","It takes about eight minutes: two to read the 431\n  files, six for the noise simulation and its sweep of the open details.")]:
    assert a in s, a
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "runtime" entries/miranda-2018/entry.yaml
```

```
15:  runtime_minutes: 8
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/miranda-2018 > $TMPDIR/run.txt 2>&1; tail -20 $TMPDIR/run.txt
```

```
Tue Dec  8 14:02:34 UTC 2026

real	6m53.916s
user	5m1.559s
sys	0m2.970s
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-miranda-2018 in executed/miranda-2018/.venv/share/jupyter/kernels/registry-miranda-2018
0 error(s)
pass  reproduce_miranda_2018.ipynb  (400 s)
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('entries/miranda-2018/reproduce_miranda_2018.ipynb'))
print(nb['nbformat'],nb['nbformat_minor'],[('id' in c) for c in nb['cells']][:12])"; git show HEAD:entries/miranda-2018/reproduce_miranda_2018.ipynb | grep -c '"id"'
```

```
4 5 [True, True, True, True, True, True, True, False, False, True, True, True]
75
```

**Agent**

Now I'll add ids to the three new cells, then verify the executed outputs before re-running.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
names=iter(["ruler-scale-check","ruler-scale-text","noise-sweep"])
for c in nb['cells']:
    if 'id' not in c:
        c['id']=next(names); print(c['id'], ''.join(c['source'])[:40])
        # keep key order like others
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
python - <<'EOF'
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [7,53,56,59,68,74,75]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain',''))
        print('=====',i); print(t[:1500])
EOF
```

```
ruler-scale-check # The ruler marks are 2.5 cm apart (Meth
ruler-scale-text The element displacements of the 1D task
noise-sweep from scipy.signal import find_peaks

PRO
===== 7
935 elements, D from 0.020 to 1.103 m
resultant length by scale factor, the 8 largest: {1.02: 0.381, 1.01: 0.371, 1.03: 0.277, 1.0: 0.247, 1.04: 0.153, 1.06: 0.148, 1.05: 0.137, 0.98: 0.133}
median over all scale factors 0.048; at s = 1.30 (the ellipse ratio) 0.021
D / 2.5 cm, elements per bin of 0.25 (first 40 bins): [0, 0, 0, 12, 14, 3, 3, 16, 26, 7, 6, 6, 12, 4, 1, 9, 8, 5, 2, 15, 27, 11, 3, 5, 7, 10, 4, 12, 18, 14, 3, 9, 21, 17, 6, 8, 32, 21, 3, 7]

===== 53
 order velocity min_v_rule per_subject_r   chi2  df            p  p_below_005  chi2_within_10pct  below_lower_bound_by              outcome
     4  central       mean        r_mean 64.299  12 3.673317e-09         True              False                 0.204 partially_reproduced
     4  central       mean      r_median 61.741  12 1.085119e-08         True              False                 2.762 partially_reproduced
     4  central       peak        r_mean 64.629  12 3.193007e-09         True               True                -0.126           reproduced
     4  central       peak      r_median 62.716  12 7.185088e-09         True              False                 1.787 partially_reproduced
     2  central       mean        r_mean 63.310  12 5.588740e-09         True              False                 1.193 partially_reproduced
     2  central       mean      r_median 62.585  12 7.597247e-09         True              False                 1.918 partially_reproduced
     2  central       peak        r_mean 64.497  12 3.377144e-09         True              False                 0.006 partially_reproduced
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
n=0
for c in nb['cells']:
    s=''.join(c['source'])
    if 'at p < 0.05, and the smallest p:' in s:
        s=s.replace('at p < 0.05, and the smallest p:','at p < 0.05:'); c['source']=s.splitlines(keepends=True); n+=1
print(n)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
date -u; python tools/entry.py all entries/miranda-2018 > $TMPDIR/run.txt 2>&1; tail -3 $TMPDIR/run.txt; date -u
```

```
1
Tue Dec  8 14:09:42 UTC 2026
Installed kernelspec registry-miranda-2018 in executed/miranda-2018/.venv/share/jupyter/kernels/registry-miranda-2018
0 error(s)
pass  reproduce_miranda_2018.ipynb  (407 s)
Tue Dec  8 14:16:40 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/miranda-2018/reproduce_miranda_2018.ipynb'))
for i in [23,53,56,68,75]:
    t=''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
    print('=====',i); print(t[-1200:])
EOF
```

```
===== 23
orward       mean paper x (files' Y)     2.0  1.6  4.4 reproduced
     4  forward       mean  variant: files' X     2.2  0.8  4.4 reproduced
     4  forward       peak paper x (files' Y)     2.0  1.6  4.4 reproduced
     4  forward       peak  variant: files' X     2.2  1.6  4.4 reproduced

main reading, elements per repetition (rows subjects, columns files)
file     Ellipse01  Ellipse02  Ellipse03  Ellipse04  Ellipse05
subject                                                       
S010           2.0        2.0        2.0        1.8        1.8
S011           2.0        2.0        2.0        1.8        2.0
S02            4.4        4.2        4.0        4.4        4.0
S03            2.0        2.0        1.6        2.4        2.2
S04            2.0        2.2        1.8        2.0        2.0
S05            1.8        2.4        1.8        2.0        2.0
S06            2.2        2.2        1.8        2.0        2.0
S07            2.0        1.8        1.8        1.8        1.8
S08            2.4        2.4        2.4        2.4        2.0
S09            2.0        2.0        1.8        2.0        2.0
element r with Equation 5, paper x axis, ellipses: median 0.869 IQR [0.783, 0.929]
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); awk '/^verifications:/,0' $f | head -60; grep -n "verifications" -A40 schema/*attempt* 2>/dev/null | head -80; ls schema* 2>/dev/null
```

```
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/amjad-2025-01.yaml
verifications:
- date: '2026-11-25'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
  results:
  - claim: fig1b-metabolic-rate
    agrees: true
    outcome: reproduced
    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
      vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the paper's ANOVA
      has df 26 (29 squid), so F differs (3.80 vs 4.47).
    response: No change.
  - claim: fig1c-ammonia-excretion
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/miranda-2018-01.yaml",
 "offset": 95,
 "limit": 25
}
```

```
95	    nu = 3, 4/3, 4/5 and 0, all inside, under both filter orders and both velocity rules. With per-subject
96	    medians they are 0.893 to 0.918 and nu = 3 (0.898 to 0.901) is outside 0.83 +/- 0.04, so 2 or 3 of
97	    4 match (partially reproduced). S010 has three of the four nu = 0 sizes.
98	  deviations:
99	  - Assumed, per subject the mean of the element correlations (claims O6, reading a). The paper reports
100	    every group value as mean and SD and says descriptive statistics were means and standard deviations
101	    (Methods, Statistical Analyses), so the mean is the reading it best supports; the median reading is
102	    shown and gives a different outcome. Asked of the authors (finding 9).
103	  - The paper's x (medio-lateral) is the files' Y column and its y the files' X column (finding 1); the
104	    analysis uses the paper's axes.
105	  - The incomplete segments before the first and after the last zero crossing of each trial are dropped
106	    (claims O5, a standard choice).
107	  - File names map to figures as the project page gives them (Triangle nu = 3, Flower 4/3, SuperMegaCloud
108	    4/5, Spiral 0).
109	- claim: purefreq-scaling
110	  outcome: partially_reproduced
111	  notebook: reproduce_miranda_2018.ipynb
112	  output: claim:purefreq-scaling
113	  measured:
114	  - 0.5733
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/miranda-2018-01.yaml",
 "offset": 330,
 "limit": 75
}
```

```
330	    correlations and K with D in m.
331	- claim: tables4-exponent-ttests
332	  outcome: reproduced
333	  notebook: reproduce_miranda_2018.ipynb
334	  output: claim:tables4-exponent-ttests
335	  measured: 7
336	  notes: Main reading, against 2/3 the 95% interval includes the value for 7 of 12 tasks and against 0.66
337	    for 8; the largest gap between 2/3 and an interval that misses it is 0.054 (1D with targets, 0.550
338	    to 0.613), within 0.15. Every reading gives 7 to 9 tasks. Excluded against 2/3 are nu = 3, nu = 4/3,
339	    Boston cursive, Harvard cursive and 1D with targets; Table S4 also excludes nu = 3, Boston cursive,
340	    Harvard cursive and 1D with targets, and, unlike here, the ellipse and the can.
341	  deviations:
342	  - Main reading (claims O1, O2, O4, O6, O7) is a zero-phase 4th-order Butterworth, central-difference
343	    velocity, the 1 cm/s minimum on the element's mean absolute velocity, the per-subject mean of element
344	    correlations and K with D in m.
345	- claim: table1-k-varies-across-subjects
346	  outcome: partially_reproduced
347	  notebook: reproduce_miranda_2018.ipynb
348	  output: claim:table1-k-varies-across-subjects
349	  measured:
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'PYEOF'
p = 'attempts/miranda-2018-01.yaml'
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

rep("""S02 has 4.0 to 4.4 per
    repetition on every ellipse. With the files' X column the median is 2.2, outside 2 +/- 0.2.""",
"""S02 has 4.0 to 4.4 per
    repetition on every ellipse. With the files' X column the median is 2.2, on the bound of 2 +/- 0.2
    (judged inside since round 1, which found the earlier comparison failing by floating-point rounding).""")

rep("""Per-subject K runs from 0.0002 (S05) to 3.47 (S04). With the forward-difference
    variant of O2 the values are 0.803, 0.640, 0.939 and 1.20.""",
"""Per-subject K runs from 0.0002 (S05) to 3.47 (S04). With the forward-difference
    variant of O2 the values are 0.803, 0.640, 0.939 and 1.20. The regression correlation (0.9386) is
    inside its tolerance by only 0.0014, so the outcome would be the same with it outside. K is judged
    with D in m, the unit of the files and of the paper's figures.""")

rep("""K with D in m 0.245, 0.026, 0.0131 and 0.085; the first and third match. 6 of
    12 match with D in m and 7 of 12 with D in cm or mm, under every reading.""",
"""K with D in m 0.245, 0.026, 0.0131 and 0.085; the first and third match. 6 of
    12 match with D in m under every reading. K is judged in m; with D in cm or mm 7 of 12 match, but only
    because the shrunk K falls inside a tolerance whose SD exceeds its mean.""")

rep("""K with D in m 4.5E-3, 5.0E-3, 2.4E-2
    and 2.9E-2, each above its tolerance; with D in cm or mm every K matches. 7 of 12 match with D in
    m and 11 of 12 with D in cm or mm, under every reading.""",
"""K with D in m 4.5E-3, 5.0E-3, 2.4E-2
    and 2.9E-2, each above its tolerance, about 3 to 8 times the paper's values. 7 of 12 match with D in
    m under every reading. K is judged in m; with D in cm or mm every K falls inside, but only because
    the paper's SDs exceed its means, so any K near 0 passes.""")

rep("""Reading O3 (pen tip or hand marker for random movements) cannot be run, as each file holds one marker.""",
"""Reading O3 (pen tip or hand marker for random movements) cannot be run, nor positions relative to
    the sternum, as each of the 431 files holds one marker (columns t, x, y, z).""")

rep("""The exponent is outside under every reading the claims file names (0.581 to 0.591); only the forward-difference
    variant of O2 gives 0.580, on the bound, and with medians and D in cm that variant matches all four.""",
"""The exponent is outside under every reading the claims file names (0.581 to 0.591; the main reading
    misses the bound of 0.58 by 0.001); only the forward-difference variant of O2 gives 0.580, on the bound,
    and with medians and D in cm that variant matches all four. K is judged in m.""")

rep("""- claim: fig6a-friedman
  outcome: not_reproduced""", """- claim: fig6a-friedman
  outcome: partially_reproduced""")
rep("""  notes: Main reading, chi-squared 64.30 with 12 degrees of freedom, p = 3.7E-9; p < 0.05 holds but chi-squared
    is 0.20 below the lower bound of 64.50. Over the ten readings chi-squared runs from 58.9 to 64.6,
    and one (order 4, peak rule, per-subject means) gives 64.63, inside.""",
"""  notes: Main reading, chi-squared 64.30 with 12 degrees of freedom, p = 3.7E-9; p < 0.05 holds but chi-squared
    is 0.20 below the lower bound of 64.50. The criterion names no partial result; as the difference across
    tasks is present (p < 0.05 under every reading) and only the size of chi-squared falls short, the
    outcome is partially reproduced (changed from not reproduced after round 1). Over the ten readings
    chi-squared runs from 58.9 to 64.6; one (order 4, peak rule, per-subject means) gives 64.63, inside,
    and nine are partial.""")
rep("""correlations and K with D in m. The readings disagree on the outcome (one of ten is inside); the main
    reading is adopted, as for the shape claims (finding 9).""",
"""correlations and K with D in m. The readings disagree on the outcome (one of ten is reproduced, nine
    partial); the main reading is adopted, as for the shape claims (finding 9).""")

rep("""are 0.732 to 0.871, inside 0.69 to 0.98. 31 of the 66 pairs among the other tasks differ. Nine of
    ten readings give 12 of 12; order 2 with the peak rule and per-subject medians, and the forward-difference
    variant with medians, give 11.""",
"""are 0.732 to 0.871, inside 0.69 to 0.98. Nine of ten readings give 12 of 12; order 2 with the peak
    rule and per-subject medians, and the forward-difference variant with medians, give 11. Two parts of
    the statement that the criterion does not test hold less well. 31 of the 66 pairs among the other
    tasks differ at p < 0.05 (28 to 33 over the readings), while Table S1, as the verifier read it, has
    about 16 such pairs, so "a few other differences" is not matched. 1D with targets against 1D without
    gives p = 1.2E-7 against the paper's 0.02.""")

rep("""The lowest regression correlation, 0.755, is above the paper's lowest (0.64) by more than its 10%
    tolerance, and the highest exponent (0.752) is near the bound; the criterion judges the widened range,
    which holds.""",
"""The lowest regression correlation, 0.755, is above the paper's lowest (0.64) by more than its 10%
    tolerance, and the highest exponent (0.752) is near the bound; the criterion judges the widened range,
    which holds. Judged against the claim's expected values (each end within 10%), 3 of 4 would match;
    this difference between the expected values and the criterion is asked of a reader (questions/miranda-2018.yaml).""")

rep("""- claim: tables2-x-y-profiles
  outcome: not_reproduced""", """- claim: tables2-x-y-profiles
  outcome: partially_reproduced""")
rep("""  notes: After Bonferroni over 9 tests the significant tasks are ellipse, nu = 3, nu = 4/3, nu = 4/5 and
    Boston capitals in reading (a) and ellipse, nu = 3, nu = 4/3 and Boston capitals in reading (b), against
    the paper's ellipse and nu = 4/3; the sets differ by 3 and 2.""",
"""  notes: With the normal approximation of Table S2, after Bonferroni over 9 tests the significant tasks
    are ellipse, nu = 4/3 and Boston capitals under both readings of O9 and both velocity rules, against
    the paper's ellipse and nu = 4/3; the sets differ by one, so partially reproduced (changed from not
    reproduced after round 1, which found that the exact test had been used). nu = 3 and nu = 4/5 (W =
    32 and 33, p = 0.0064 and 0.0072) fall just above 0.05/9 = 0.0056. With the exact test, shown as a
    variant, they are significant too and the sets differ by 2 or 3.""")
rep("""    9.1% (a) and 10.3% (b), for nu = 4/3 4.7%; the symmetric reading gives 9.9 to 11.4% and 4.6 to 4.8%.
    The ellipse value matches 11 +/- 1.1 under most readings and nu = 4/3 under none.""",
"""    9.1% (a) and 10.3% (b), for nu = 4/3 4.7%; the symmetric reading gives 9.9 to 11.4% and 4.6 to 4.8%.
    The ellipse value matches 11 +/- 1.1 under reading (b) and nu = 4/3 under none.""")
rep("""correlations and K with D in m. Readings (a) and (b) of claims O9 and both velocity rules are run;
    all give not reproduced.""",
"""correlations and K with D in m. Readings (a) and (b) of claims O9 and both velocity rules are run;
    all give partially reproduced.
  - The Wilcoxon test is the normal approximation without continuity correction, taken from Table S2,
    whose Z and p are those of that approximation with 20 pairs (W = 10, 4 and 44 give p = 3.9E-4, 1.6E-4
    and 0.023, as printed). The exact test is shown as a variant.""")
open(p, 'w').write(s)
PYEOF
python $TMPDIR/rec.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  grep -n "claim: figs1" -A 25 attempts/miranda-2018-01.yaml; grep -n "kind: other" -A 9 attempts/miranda-2018-01.yaml
```

```
418:- claim: figs1-noise-robustness
419-  outcome: partially_reproduced
420-  notebook: reproduce_miranda_2018.ipynb
421-  output: claim:figs1-noise-robustness
422-  assumed: true
423-  notes: 100 simulated series per set, element durations 0.5 s and 1 s, Dmax 2, 1 and 0.2 m, noise 0 to
424-    1 mm, under the claim's seed and the seeds 1000 to 4000 above it. For noise up to 1 mm the number
425-    of elements found stays at 29.1 to 30.0 of 30 in all sets, and the mean slope within 10% of its noise-free
426-    value 1.0 in 5 of 6 sets (0.883 at 1 mm for 1 s elements with Dmax 0.2 m). The mean peaks per element
427-    at 1 mm is 1.13 to 5.03 over sets and seeds, above 1.1 in every set. Every seed gives the same outcome.
428-  deviations:
429-  - Assumed, as the supplement does not give them, an element duration fixed for all elements (a normalized
430-    exponent of 1 means mean velocity proportional to D), run at 0.5 s and 1 s; rest gaps uniform between
431-    0.1 and 1 s; random element directions; noise uniform in [-A, A] on position; the drawing thresholds
432-    of the element pipeline; and peaks counted as local maxima of the filtered speed within an element.
433-    Asked of the authors (finding 10).
434-  - The noise levels run are 0, 0.1, 0.2, 0.5 and 1 mm, the range the claim is about; the supplement runs
435-    1E-4 to 0.5 m.
436-  seed_sensitive: false
437-findings:
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec2.py <<'PYEOF'
p = 'attempts/miranda-2018-01.yaml'
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
rep("""    at 1 mm is 1.13 to 5.03 over sets and seeds, above 1.1 in every set. Every seed gives the same outcome.
  deviations:""",
"""    at 1 mm is 1.13 to 5.03 over sets and seeds, above 1.1 in every set. Every seed gives the same outcome.
    The outcome depends on the details the supplement leaves open. A sweep under the claim's third seed
    (durations 0.25, 0.5 and 1 s; gaps 0 to 0.1 s or 0.1 to 1 s; peaks as every local maximum or with
    a prominence of at least 5, 10 or 25% of the element's peak speed; 100 series per set at 0 and 1
    mm) finds every part holding for 0.25 s elements under any prominence rule and for 0.5 s elements
    with 0.1 to 1 s gaps under the 25% rule (peaks 1.000 to 1.042), and the peaks part failing for 1 s
    elements under every rule (up to 5.0 peaks per element) and for every duration under the local-maximum
    rule; with 1 s elements and 0.1 to 1 s gaps the slope part fails too (0.890). The element count holds
    in all 24 combinations. The recorded elements' median durations are 0.23 to 1.1 s in every task but
    1D without targets.
  deviations:""")
rep("""of the element pipeline; and peaks counted as local maxima of the filtered speed within an element.
    Asked of the authors (finding 10).""",
"""of the element pipeline; and peaks counted as every strict local maximum of the filtered speed within
    an element, the default of MATLAB's findpeaks (the authors processed the data in MATLAB, Methods, Data
    Processing), which also fits the supplement's report that spurious peaks appeared as noise grew. The
    readings disagree on the outcome (see notes), so the outcome rests on these choices. Asked of the
    authors (finding 10).""")
rep("""  statement: The ellipse trials span 1.27 to 1.41 times the major axes the paper gives (1.5 to 24 cm),
    in every subject (median ratios by size 1.27, 1.27, 1.31, 1.31 and 1.41). Either the templates were
    larger than stated or the positions are scaled; the data cannot tell. The scaling exponents do not
    depend on it; K, proportional to D^-2, does.""",
"""  statement: The ellipse trials span 1.27 to 1.41 times the major axes the paper gives (1.5 to 24 cm),
    in every subject (median ratios by size 1.27, 1.27, 1.31, 1.31 and 1.41). The position scale is right,
    since the displacements of the 1D task with targets cluster at the ruler's 2.5 cm spacing at a scale
    factor of 1.01 to 1.02 and at no scale near 1.3, so the ellipses drawn were larger than the paper
    states. The scaling exponents do not depend on it; K, proportional to D^-2, does.""")
rep("""(2) For
    the noise simulation, what were the element durations, the gaps between elements, the thresholds and
    the peak detector? With durations of 0.5 and 1 s and local maxima of the filtered speed as peaks,
    1 mm of noise raises the peaks per element to 1.13 to 5.0.""",
"""(2) For
    the noise simulation, what were the element durations, the gaps between elements, the thresholds and
    the peak detector? With durations of 0.5 and 1 s and local maxima of the filtered speed as peaks,
    1 mm of noise raises the peaks per element to 1.13 to 5.0; with 0.25 s elements, or a minimum prominence
    of 25% and 0.5 s elements, it does not.""")
open(p, 'w').write(s)
PYEOF
python $TMPDIR/rec2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schema/attempt.schema.json'))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='verifications': print(path, json.dumps(v)[:3000])
            find(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,path+f'[{i}]')
find(s)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'schema/attempt.schema.json'
```

**Agent calls Bash**

```bash
cd  f=$(ls attempt.schema.json */attempt.schema.json 2>/dev/null | head -1); echo $f; python - "$f" <<'EOF'
import json,sys
s=json.load(open(sys.argv[1]))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='verifications' or k=='verification': print(path, json.dumps(v)[:2500])
            find(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,path+f'[{i}]')
find(s)
EOF
```

```
schemas/attempt.schema.json
/properties {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}}
```

**Agent calls Bash**

```bash
cd  cat >> attempts/miranda-2018-01.yaml <<'EOF'
verifications:
- date: '2026-12-08'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier tested the helpers on synthetic sinusoids
    and minimum-jerk sequences, checked SHA256SUMS.txt against the archive and the file-name parsing, and
    could not render the PDFs. Its report is transcripts/miranda-2018/verifier-1-report.md.
  results:
  - claim: fig1b-one-third-power-law
    agrees: true
    outcome: not_reproduced
    reason: The median slope is 0.358 with x and y (inside 0.30 to 0.37) but 0.42 with x, y and z. Under
      every reading, no subject has 4 of its 5 ellipses in range (best is 3). Per-trial slopes run from 0.17
      to 0.83.
    response: No change.
  - claim: fig1c-two-elements-per-repetition
    agrees: true
    outcome: reproduced
    reason: The median is 2.0 x-axis elements per repetition under every reading. (Problem 3) abs(med - 2)
      <= 0.2 is False for med = 2.2 because of float rounding, so the files' X variant is wrongly marked
      not_reproduced; 2.2 sits exactly on the tolerance edge. judge has the same edge risk.
    response: The comparison and judge now allow a 1E-9 margin for rounding; the files' X variant is now
      marked reproduced, on the bound, and the text and notes say so. No judged main value changed. Outcome
      unchanged.
  - claim: ellipse-group
    agrees: true
    outcome: partially_reproduced
    reason: Main reading, r 0.805, alpha 0.640 and regression r 0.939 are inside the tolerances. K is 1.20
      with D in m, against 0.43 +/- 0.38. Regression r passes by only 0.001, and fails under the peak-velocity
      rule (0.941). (Problem 5) Ellipse extents are 1.27 to 1.41 times the stated major axes in every subject;
      this is left unexplained and never checked against a known length, such as the 2.5 cm ruler marks
      in the 1D task. A scale error would move K but not the slopes or correlations.
    response: A data check now tests the position scale against the ruler. The 1D-with-targets displacements
      cluster at multiples of 2.5 cm at a scale factor of 1.01 to 1.02 (resultant length 0.38, median over
      scales 0.048, 0.021 at 1.3), so the positions are in true metres and the ellipses drawn were larger
      than stated; finding 5 is reworded. The notes now say the regression correlation passes by 0.0014
      and that K is judged in m. Outcome unchanged.
  - claim: purefreq-shape
    agrees: true
    outcome: reproduced
    reason: With the per-subject mean of element correlations (O6a), 4 of 4 match under every filter and
      velocity rule. With the median (O6b), 2 or 3 of 4 match. (Problem 6) O6a and O6b disagree; the notebook
      picks O6a as its main reading without saying which reading governs the outcome. I took O6a, because
      the paper averages over elements elsewhere (K).
    response: The notebook header now says that where the O6 readings disagree the per-subject mean governs
      the outcome, marked as assumed, as the record already did. Outcome unchanged.
  - claim: purefreq-scaling
    agrees: true
    outcome: partially_reproduced
    reason: All 4 alpha match. All 4 regression r are high (0.90 to 0.94 against 0.79 to 0.91). K with D
      in m matches 2 of 4.
    response: The text and notes now say that K is judged in m and why the cm and mm matches do not count
      (problem 4). Outcome unchanged.
  - claim: handwriting-shape
    agrees: true
    outcome: partially_reproduced
    reason: 2 of 4 match (Boston capitals 0.796 and Harvard capitals 0.732 are low). With the median reading,
      1 of 4.
    response: No change.
  - claim: handwriting-scaling
    agrees: true
    outcome: partially_reproduced
    reason: Alpha 4 of 4, regression r 3 of 4 (Boston capitals 0.834 against 0.68 +/- 0.11). K with D in
      m is 0 of 4, about 3 to 8 times the paper's values. The 11/12 shown for K in cm or mm is not a real
      match. (Problem 4) Where the paper's SD exceeds its mean, any K near 0 passes; the files are in metres
      and the figures plot metres, so only the m reading is meaningful.
    response: The text, notes and header now judge K in m only and say that the cm and mm rows, kept because
      the claims file asks for them, match only because the shrunk K lies near 0. Outcome unchanged.
  - claim: threed-shape
    agrees: true
    outcome: reproduced
    reason: O6a gives 0.754 and 0.825, both inside. O6b gives 0 of 2. Reading O3 (pen tip or hand) cannot
      be run because each file holds one marker. (Problem 9) The notebook says this only for the random
      movements and does not mention the sternum variant.
    response: The section and the notes now say that positions relative to the sternum cannot be run either,
      as each of the 431 files holds one marker. Outcome unchanged.
  - claim: threed-scaling
    agrees: true
    outcome: partially_reproduced
    reason: 4 of 6. Random-movement regression r is 0.910 against 0.72 +/- 0.05; can K is 9.6E-3 against
      3.1E-3 +/- 2.3E-3.
    response: The text now marks the cm and mm values of K as shown and not judged. Outcome unchanged.
  - claim: oned-with-targets
    agrees: true
    outcome: partially_reproduced
    reason: Main reading, 1 of 4 (regression r 0.921). Shape r is 0.832 against 0.89 +/- 0.03. Alpha is 0.581
      against 0.55 +/- 0.03, out by 0.001. K is 1.78E-2 against 7.03E-3 +/- 7.24E-3.
    response: The text and notes now give the 0.001 margin and judge K in m. Outcome unchanged.
  - claim: oned-without-targets
    agrees: true
    outcome: partially_reproduced
    reason: Shape r 0.131 matches 0.13 +/- 0.13. The velocity-displacement correlation is 0.28 (log) or 0.20
      (linear) against 0.08 +/- 0.08, under every reading.
    response: No change.
  - claim: fig6a-friedman
    agrees: false
    outcome: partially_reproduced
    reason: p is about 4E-9 under every reading, so the difference across tasks is reproduced. Chi-squared
      is 64.30 under the main reading, just below the 64.50 bound; only 1 of 10 readings falls in the band.
      The paper's test apparently had a 14th group, which raises chi-squared.
    response: Changed to partially reproduced. The criterion names no partial result, and only its chi-squared
      part fails, by 0.20, while p < 0.05 holds under every reading; the effect is present and weaker, as
      the protocol defines partial. The cell now prints both parts and the gap to the bound for each reading
      (nine partial, one reproduced). Still assumed, resting on the main reading.
  - claim: fig6a-tables1-conover
    agrees: true
    outcome: reproduced
    reason: 1D without targets differs from 12 of 12 tasks (11 of 12 under two variants). The other task
      means lie in 0.73 to 0.87. (Problem 7) 31 of 66 other pairs are significant here; Table S1 has 27
      of about 78 values below 0.05, about 16 of 66 once the 1D-without-targets pairs are removed. The criterion
      tests "small" only through the range of task means, so this gap goes unjudged. Separately, 1D with
      targets against 1D without gives p = 1.2E-7 here against 0.02 in the paper.
    response: The cell now prints the count of significant pairs among the other tasks, and the conclusion
      and notes state both gaps as parts of the statement the criterion does not test. Outcome unchanged.
  - claim: fig6bc-scaling-range
    agrees: true
    outcome: reproduced
    reason: All 12 alpha lie in 0.573 to 0.752 and all regression r in 0.755 to 0.957, inside the criterion's
      bands. Judged against the claims file's expected entries, the lowest regression r fails (0.755 against
      0.64 +/- 0.064). (Problem 8) The claim's expected entries and its criterion disagree; the notebook followed
      the criterion.
    response: The disagreement between the expected values and the criterion is added to questions/miranda-2018.yaml
      for a reader, and the conclusion and notes give the result under the expected values (3 of 4). The
      claim is tested as the criterion has it. Outcome unchanged.
  - claim: tables4-exponent-ttests
    agrees: true
    outcome: reproduced
    reason: The interval includes 2/3 for 7 of 12 tasks and 0.66 for 8 of 12. The largest gap is 0.054, under
      the 0.15 limit. Same result under all readings.
    response: No change.
  - claim: table1-k-varies-across-subjects
    agrees: true
    outcome: partially_reproduced
    reason: The coefficient of variation is at least 0.68 for 12 of 12 tasks. The range, 3.3E-4 to 1.20 with
      D in m, misses 6.45E-4 to 0.43 under every unit, although the extremes fall on the right tasks (random
      movements lowest, ellipses highest).
    response: No change. The per-subject regression correlation and K tables the verifier could not extract
      in full are now printed for all tasks in the pipeline cell.
  - claim: tables2-x-y-profiles
    agrees: false
    outcome: partially_reproduced
    reason: (Problem 1) The cell calls stats.wilcoxon with its default, which for n = 20 is the exact test.
      Table S2's p-values are the normal approximation without continuity correction; W = 10 gives 3.9E-4,
      W = 4 gives 1.6E-4, W = 44 gives 0.023, all matching to the printed digits. Under that approximation
      W = 32 (nu = 3, nu = 4/5) gives p = 0.0064 and W = 33 gives p = 0.0072, both above 0.05/9 = 0.0056,
      and the significant set is ellipse, nu = 4/3 and Boston capitals under all four readings, one off from
      the paper's, which the criterion calls partial. The ellipse percentage difference matches under reading
      (b); nu = 4/3 (4.6 to 4.9) misses 4 +/- 0.4.
    response: Changed to partially reproduced. The test is now the normal approximation without continuity
      correction, taken from Table S2 (the cell prints the Z and p that the table's W give), with the exact
      test as a variant. All four readings give ellipse, nu = 4/3 and Boston capitals, one more than the
      paper.
  - claim: tables3-xyz-profiles
    agrees: true
    outcome: reproduced
    reason: p is 0.12 to 0.17 for the can and 0.86 to 0.95 for random movements under all readings. The can
      chi-squared of 3.6 to 4.3 is close to the paper's 3.9.
    response: No change.
  - claim: figs1-noise-robustness
    agrees: true
    outcome: partially_reproduced
    reason: The element count stays within 10% of 30 everywhere. The slope stays within 10% except at t_f
      = 1 s, Dmax = 0.2 m and 1 mm noise (0.883). Peaks per element reach 1.1 to 5.0, but the peak detector
      is the author's own and the paper does not define one. (Problem 2) Peaks are counted as every strict
      local maximum of the filtered |v|, with no minimum prominence or amplitude. The element durations,
      the rest gaps and the random directions are also the author's choices; these are stated in the cell's
      text, but their effect on the result is not explored.
    response: A new cell sweeps durations (0.25, 0.5, 1 s), gaps (0 to 0.1 s, 0.1 to 1 s) and four peak rules
      (every local maximum, prominence of 5, 10 or 25% of the element's peak). Every part holds for 0.25
      s elements under any prominence rule and for 0.5 s elements with the 25% rule; the peaks part fails
      for 1 s elements and for the local-maximum rule. The main rule is kept, as MATLAB's findpeaks default
      in the authors' MATLAB pipeline and the supplement's report of spurious peaks, and is now stated with
      its reason as an assumption. Outcome unchanged, still assumed.
EOF
python tools/entry.py check entries/miranda-2018 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  ls tools | grep -i -E "valid|check|lint"; grep -rn "def .*check" tools/entry.py | head
```

```
claims_check.py
179:def check(entry_dir: Path) -> Report:
485:def _derivation_checks(report: Report, where, code: str) -> None:
```

**Agent calls Bash**

```bash
cd  sed -n 179,260p tools/entry.py | grep -n -i -E "attempt|schema|record|yaml" | head -20; ls tools/*.py | head -50
```

```
4:    entry = validate(report, entry_dir / "entry.yaml", "entry")
8:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
13:        report.error(rel / name, "notebook is not listed in entry.yaml")
15:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
19:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
29:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
47:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
50:                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
67:                                         f"of dataset {dandiset}, which entry.yaml pins")
73:    # Claims and attempts that go with this entry.
tools/agent_run.py
tools/author_notes.py
tools/authors.py
tools/backfill_summaries.py
tools/build_reuse_targets.py
tools/build_site.py
tools/build_targets.py
tools/changed_entries.py
tools/claims_check.py
tools/colab.py
[... 23 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "questions/miranda-2018.yaml",
 "content": "# Questions from attempt miranda-2018-01 (author-revise-1, 2026-12-08) about the claims file\n# claims/miranda-2018.yaml. Each is asked under docs/protocol.md, Author, step 1.6. The attempt applied\n# the criteria as written and showed the reading the questions propose as a variant.\ndataset: physionet-culm\npaper: doi:10.1038/s41598-018-29470-y\nquestions:\n- claim: fig6bc-scaling-range\n  asked: 2026-12-08\n  question: The claim's expected values are the two ends of each range (lowest exponent 0.54, highest\n    0.69, lowest regression correlation 0.64, highest 0.94, each within 10%), but the criterion asks only\n    that every task mean lie inside the ranges widened by 10% (exponents 0.486 to 0.759, correlations 0.576\n    to 1). Which should decide the outcome? The round-1 verifier reported the disagreement.\n  passage: Results, Summary, paragraph 3, \"The average scaling exponent value ranged from 0.54 to 0.69\n    across tasks ... The average Pearson correlation for the regression lines ranged from 0.64 to 0.94\n    across tasks (Fig. 6C).\"\n  why: In the attempt every task mean lies inside the widened ranges, so the criterion gives reproduced.\n    Judged on the expected values, the lowest regression correlation (0.755, Harvard cursive) is above\n    0.64 by more than 10%, and 3 of 4 ends match, which would be partially reproduced.\n"
}
```

```
File created successfully at: questions/miranda-2018.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset:" questions/*.yaml | sort | uniq -c | sort -rn | head; grep -n -i "physionet\|dataset" claims/miranda-2018.yaml | head -5; ls papers/datasets/miranda-2018.yaml && cat papers/datasets/miranda-2018.yaml
```

```
1 dataset: zenodo:3924718
      1 dataset: physionet-culm
      1 dataset: crcns:pvc-9
      1 dataset: crcns:pvc-12
      1 dataset: crcns:pag-1
      1 dataset: crcns:ofc-3
      1 dataset: crcns:hc-27
      1 dataset: crcns:hc-20
      1 dataset: crcns:hc-12
      1 dataset: crcns:fcx-3
2:# doi:10.1038/s41598-018-29470-y, tested on PhysioNet culm (Complex Upper-Limb Movements).
755:  criterion: Not tested on the dataset. A test would simulate, as the supplement describes, 100
papers/datasets/miranda-2018.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-018-29470-y
title: Complex Upper-Limb Movements Are Generated by Combining Motor Primitives that Scale with the Movement
  Size
datasets:
- archive: physionet
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset: physionet\|^dataset: dryad\|^dataset: DRYAD" questions/*.yaml | head; sed -i 's/^dataset: physionet-culm$/dataset: physionet:culm/' questions/miranda-2018.yaml; python -c "import yaml;print(yaml.safe_load(open('questions/miranda-2018.yaml'))['questions'][0]['claim'])"
```

```
dataset: DRYAD:rjdfn2zqz
dataset: DRYAD:bvq83bkk9
dataset: DRYAD:4j0zpc8hz
dataset: DRYAD:t1g1jwtb0
dataset: physionet-culm
fig6bc-scaling-range
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
p='entries/miranda-2018/reproduce_miranda_2018.ipynb'
nb=json.load(open(p))
c=nb['cells'][69]; s=''.join(c['source'])
old="inside 11 +/- 1.1 under reading (b);"
assert old in s
s=s.replace(old,"inside 11 +/- 1.1 under every reading but (x - y)/y in reading (a);")
c['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
p='attempts/miranda-2018-01.yaml'
s=open(p).read()
old="The ellipse value matches 11 +/- 1.1 under reading (b) and nu = 4/3 under none."
assert old in s
s=s.replace(old,"The ellipse value matches 11 +/- 1.1 under every reading but (x - y)/y in reading (a), and nu = 4/3\n    under none.")
open(p,'w').write(s)
EOF
date -u; python tools/entry.py all entries/miranda-2018 > $TMPDIR/run.txt 2>&1; tail -2 $TMPDIR/run.txt; date -u
```

```
Tue Dec  8 14:18:51 UTC 2026
0 error(s)
pass  reproduce_miranda_2018.ipynb  (406 s)
Tue Dec  8 14:25:50 UTC 2026
```

**Agent calls Bash**

```bash
cd  git diff -U0 attempts entries questions | grep "^+" | grep -n -i -E "—|rather" ; cat questions/miranda-2018.yaml | grep -c "—"; python tools/entry.py check entries/miranda-2018 | tail -1; git status --short | grep -v tools/
```

```
0
0 error(s)
 M attempts/miranda-2018-01.yaml
 M entries/miranda-2018/README.md
 M entries/miranda-2018/reproduce_miranda_2018.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? questions/miranda-2018.yaml
?? scripts
```

**Agent calls Bash**

```bash
cd  ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc scripts .idea .vscode 2>&1 | head -30
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  8 13:44 scripts
```

**Agent**

I've addressed all ten points in the round-1 report. Two outcomes changed, both to the verifier's outcome. The entry re-runs cleanly with `python tools/entry.py all entries/miranda-2018` (about 7 minutes), and the record passes `tools/entry.py check`.

**Outcomes changed**
- **tables2-x-y-profiles**: not reproduced → partially reproduced. The verifier was right that Table S2's p-values come from the normal approximation without continuity correction, not the exact test the notebook used. The cell now uses that approximation and prints the Z and p that the paper's W values give, which match the table. Under all four readings the significant tasks are ellipse, ν = 4/3 and Boston capitals: one more than the paper's two. The exact test is still shown as a variant.
- **fig6a-friedman**: not reproduced → partially reproduced. p < 0.05 holds under every reading; only χ² falls short, by 0.20 under the main reading. The criterion defines no partial result, so the protocol's definition decides: the effect is present but weaker. It still rests on the main reading: nine of the ten readings give partial and one gives reproduced.

The other 17 outcomes are unchanged, and the verifier agreed with all of them.

**Added or corrected**
- **Position scale (point 5)**: a new data check compares the 1D-with-targets displacements with the ruler's 2.5 cm marks. They line up at a scale factor of 1.01 to 1.02 and not near 1.3. So the positions are in true metres, and the ellipses drawn were larger than the paper states. I reworded finding 5 to say this.
- **Noise simulation (point 2)**: a new sweep runs three element durations, two gap ranges and four peak rules (every local maximum, or a minimum prominence of 5, 10 or 25%).
  - Every part of the claim holds for 0.25 s elements with any prominence rule, and for 0.5 s elements with the 25% rule.
  - The peaks part fails for 1 s elements and under the local-maximum rule.
  - I kept the local-maximum rule as the main reading: it is MATLAB `findpeaks`' default, the authors processed the data in MATLAB, and the supplement reports spurious peaks appearing as noise grew. It is recorded as an assumption, and the outcome stays partially reproduced.
- **Rounding (point 3)**: comparisons now allow for floating-point rounding. The files'-X variant in fig1c (2.2, on the bound) now counts as inside. No main outcome moved.
- **Units of K (point 4)**: K is judged with D in m only. The text says the cm and mm "matches" come only from shrinking K towards 0 inside tolerances whose SD exceeds the mean.
- **Smaller points**:
  - The header now says the per-subject mean governs where the two O6 readings disagree (point 6).
  - The Conover conclusion now states two parts of the claim the criterion doesn't test. Here 31 of 66 other pairs differ, against about 16 in Table S1 as the verifier read it. The 1D-with-targets vs. 1D-without p is 1.2E-7 here, against the paper's 0.02 (point 7).
  - The notes now say the sternum-relative reading can't be run either (point 9).
  - The notes give the narrow margins (point 10).
  - The full per-subject tables of regression r and K are now printed.
- **Question for a reader (point 8)**: for fig6bc-scaling-range, the claim's expected values and its criterion disagree. I added this to `questions/miranda-2018.yaml` and gave the result under the expected values (3 of 4 ends match). The claim is still judged by the criterion.
- **Record**: the round-1 verifications are recorded for all 19 claims, with the verifier's reasons in its own words and my responses.

**Not done**
- No findings are rated critical, so there are no finding reviews to record.
- I did not check the verifier's count of significant pairs in Table S1: the text extraction of that table is garbled and no PDF renderer was available. The record credits the count to the verifier.
- Nothing is committed, as instructed.

## End of run

62 turns, 36 minutes, $3.93 at API prices, result: success.
