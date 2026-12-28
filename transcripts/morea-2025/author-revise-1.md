# morea-2025 · author-revise-1 · run 50763862911

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md | head -400; ls entries/morea-2025 transcripts/morea-2025 paper questions 2>&1 | head -50
```

```
Mon Dec 21 08:57:43 UTC 2026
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,900p docs/protocol.md
```

```
An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/morea-2025; cat transcripts/morea-2025/verifier-1-report.md
```

```
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
**Verifier report, round 1: Morea et al. 2025 (OSF 4rn7p)**

The claims file lists 24 claims. The notebook marks none as blocked. I confirmed the archive contents through the OSF API: `OSFfiles.zip` is at v2 (690,895 bytes), `Behavioral Data/EXP1–4.csv` are at v1, v1, v2 and v1, there are no child components, and the project's date_modified is 2025-07-16T08:14:56.242640. This matches the notebook. I checked the helper statistics on synthetic data: `bh`, `rm_anova`, `rm_anova2` and the Greenhouse-Geisser epsilon all agree with statsmodels to machine precision. I also derived the `rm2_contrast` variance and Satterthwaite formula by hand. It reproduces the paper's printed degrees of freedom (51.8, 37.2, 35.9) and t values exactly. The paper gives no chance level for any selection: the measure is a 75% threshold on a two-alternative task.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| exp1-crowding-160ms | reproduced | Cell 11: t = −8.22, −3.96, −4.59 and d = 2.20, 1.06, 1.23. Bonferroni p is 2.5e-6, 0.0024 and 0.00076 for the 3-test family, and below the printed bounds for the 6-test family too. |
| exp1-interaction | reproduced | Cell 13: F(2, 26) = 11.98, partial η² = 0.479, uncorrected p = 2.1e-4. The Greenhouse-Geisser variant gives p = 0.0012, but the uncorrected test is the main reading. |
| exp1-uncrowding-160ms | reproduced | Cell 16, reading (P)(b) with the 15-pair family: Lines vs Cubes t(51.8) = 4.81, p = 2e-4, d = 1.29. Lines vs Rectangles t = 4.02, p = 0.0028, d = 1.08. Cubes vs Rectangles p = 1. |
| exp1-crowding-20ms | partially_reproduced | Cell 18: all adjusted p < 0.001 and Lines d = 2.59 matches. The Rectangles and Cubes d values (2.80 and 2.35) fall outside tolerance of the printed 2.34 and 2.80. The data values are exactly the paper's values with the two labels swapped, so this looks like a labelling error 
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep morea; wc -l attempts/morea-2025-01.yaml claims/morea-2025.yaml entries/morea-2025/*; cat entries/morea-2025/entry.yaml; ls questions/morea-2025.yaml
```

```
Exit code 2
morea-2025-01.yaml
   381 attempts/morea-2025-01.yaml
   773 claims/morea-2025.yaml
    52 entries/morea-2025/README.md
    22 entries/morea-2025/entry.yaml
   463 entries/morea-2025/preview.py
  1502 entries/morea-2025/reproduce_morea_2025.ipynb
     7 entries/morea-2025/requirements.in
  1238 entries/morea-2025/requirements.lock.txt
  4438 total
schema_version: 1
name: morea-2025
type: reproduction
title: Grouping takes longer than crowding (Morea et al. 2025)
description: Tests the findings of Morea, Francis, Herzog and Manassi (2025) on OSF project 4rn7p,
  which holds per-observer vernier thresholds for the paper's four experiments and the LAMINART
  simulation code with one simulated trial per condition. It tests the crowding and uncrowding
  contrasts, the ANOVAs, the preview effect and its time course, the intermediate-frame
  comparisons of Table 1, and the model's agreement with the behaviour.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/morea-2025-01.yaml
```

```
schema_version: 3
id: morea-2025-01
datasets:
- archive: osf
  id: 4rn7p
  version: '2025-07-16T08:14:56.242640'
  doi: 10.17605/osf.io/4rn7p
  relation: primary
paper: doi:10.1167/jov.25.12.16
date: 2026-12-21
entry: morea-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^- id:\|^  - id:\|id: " claims/morea-2025.yaml | head -40; grep -n "exp4-scrambled-lines-no-uncrowd" -A45 claims/morea-2025.yaml | head -70
```

```
71:- id: exp1-crowding-160ms
121:- id: exp1-interaction
145:- id: exp1-uncrowding-160ms
185:- id: exp1-crowding-20ms
227:- id: exp1-no-difference-20ms
255:- id: exp1-duration-effect
295:- id: exp1-model
309:- id: exp1-model-segmentation
328:- id: exp2-crowding-20ms
361:- id: exp2-interaction
385:- id: exp2-cubes-preview-uncrowding
408:- id: exp2-lines-preview-no-effect
423:- id: exp2-postview-no-effect
443:- id: exp2-preview-comparable-to-160ms
458:- id: exp2-model
468:- id: exp3-isi-effect
493:- id: exp3-preview-up-to-1000ms
553:- id: exp3-model
576:- id: exp4-flanker-effect
599:- id: exp4-cubes-rectangles-uncrowd
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,70p claims/morea-2025.yaml; sed -n 361,384p claims/morea-2025.yaml; sed -n 468,492p claims/morea-2025.yaml; sed -n 553,575p claims/morea-2025.yaml
```

```
# Claims for Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
# than crowding", Journal of Vision 25(12):16, doi:10.1167/jov.25.12.16, tested on OSF 4rn7p.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC12517361, JATS
# flattened to text): main text with General methods, the Methods of each experiment, figure
# legends and Table 1. The paper cites no supplement. It links no analysis code; its Data
# availability statement points to OSF 4rn7p for the data "together with the model
# simulations". The OSF project ("Preview crowding") describes itself as holding the simulation
# code (NEST, Python) and results. That code sits inside the dataset and was not read here.
#
# Data the paper used (General methods, Observers; Procedure; each experiment's Methods).
# Human observers, paid EPFL students, one experiment each. Analysed observers, as the
# reported degrees of freedom confirm: Experiment 1, 14 (t(13)); Experiment 2, 10 (t(9));
# Experiment 3, 10; Experiment 4, 12 (t(11), F(6, 66)). Further observers were excluded for
# "exceptionally unstable performance or excessive ceiling/floor effects" (3, 3, 2 and 3);
# the paper gives no numeric rule. Sixteen observers were tested at 6 degrees eccentricity
# instead of 9 (1, 4, 5 and 6 per experiment) and are pooled with the rest.
# Task: left or right offset of the bottom line of a vernier. Measured variable: the vernier
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/morea-2025; python - <<'E'
import json
nb=json.load(open('reproduce_morea_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')} ")
    print(src[:600])
E
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b047c323-cf48-49e8-9d4a-a07098a59f83/tool-results/b33vd53o6.txt

Preview (first 2KB):
=== 0 markdown None 
# Reproducing Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p

**Paper.** Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
than crowding", *Journal of Vision* 25(12):16, doi:10.1167/jov.25.12.16. The claims file
(`claims/morea-2025.yaml`) was written from the version of record (Europe PMC, PMC12517361); the
paper cites no supplement and links no analysis code.

**Dataset.** OSF project [4rn7p](https://osf.io/4rn7p/) ("Preview crowding",
doi:10.17605/osf.io/4rn7p), OSF Storage only, no components, no wiki, no README. Project
`date_modified` 2025-07-16T0
=== 1 code None 
import warnings
import numpy as np
import pandas as pd
import preview as P
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b047c323-cf48-49e8-9d4a-a07098a59f83/tool-results/b33vd53o6.txt"
}
```

```
1	=== 0 markdown None 
2	# Reproducing Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p
3	
4	**Paper.** Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
5	than crowding", *Journal of Vision* 25(12):16, doi:10.1167/jov.25.12.16. The claims file
6	(`claims/morea-2025.yaml`) was written from the version of record (Europe PMC, PMC12517361); the
7	paper cites no supplement and links no analysis code.
8	
9	**Dataset.** OSF project [4rn7p](https://osf.io/4rn7p/) ("Preview crowding",
10	doi:10.17605/osf.io/4rn7p), OSF Storage only, no components, no wiki, no README. Project
11	`date_modified` 2025-07-16T0
12	=== 1 code None 
13	import warnings
14	import numpy as np
15	import pandas as pd
16	import preview as P
17	
18	warnings.filterwarnings("ignore", category=UserWarning)
19	from statsmodels.tools.sm_exceptions import ConvergenceWarning
20	warnings.filterwarnings("ignore", category=ConvergenceWarning)  # counted and reported by the helper instead
[... 572 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -n "64)\|F (7\|repeated measures\|one-way" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/morea-2025; grep -n "def \|templateTime\|df2" preview.py | head -80
```

```
28:  (`templateTime1` to `templateTime1 + 5 steps`, both ends included), as a check.
78:def read_bytes(path: str, version: int | None = None, size: int | None = None) -> bytes:
94:def sha_table() -> pd.DataFrame:
103:def read_csv(path: str, version: int | None = None, size: int | None = None) -> pd.DataFrame:
117:def load_exp1() -> pd.DataFrame:
122:def load_exp2() -> pd.DataFrame:
130:def load_exp3(version: int | None = None, size: int | None = None) -> pd.DataFrame:
136:def load_exp4() -> pd.DataFrame:
143:def wide(d: pd.DataFrame, col: str) -> pd.DataFrame:
149:def paired(a, b, alternative="two-sided"):
157:def bonferroni(p, m):
161:def bh(ps):
171:def rm_anova(Y: np.ndarray) -> dict:
179:    df1, df2 = k - 1, (k - 1) * (n - 1)
180:    F = (ss_cond / df1) / (ss_err / df2)
185:    return dict(F=F, df1=df1, df2=df2, p=stats.f.sf(F, df1, df2), eta_p2=ss_cond / (ss_cond + ss_err),
186:                gg_eps=eps, p_gg=stats.f.sf(F, df1 * eps, df2 * eps), ms_err=ss_err / df2)
189:def rm_anova2(Y: np.ndarray) -> dict:
223:        out[e] = dict(F=F, df1=d1, df2=d2, p=stats.f.sf(F, d1, d2), eta_p2=ss[e][0] / (ss[e][0] + ss[e][1]),
231:def _helmert(k):
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/morea-2025; sed -n 1,76p preview.py; sed -n 300,400p preview.py
```

```
/bin/bash: line 1: cd: entries/morea-2025: No such file or directory
"""Loading and measures for OSF project 4rn7p ("Preview crowding").

Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer than
crowding", Journal of Vision 25(12):16, doi:10.1167/jov.25.12.16.

The project holds, in OSF Storage, four CSV files of vernier offset thresholds (arcsec), one
row per observer and condition (`Behavioral Data/EXP1.csv` to `EXP4.csv`), and `OSFfiles.zip`,
the LAMINART simulation code (`PreviewSims.py` and its modules) with one simulated trial per
condition (`SimFiguresPreview/<condition>/MatchValues.txt` and, under `Trial0/`, the contrast
score per 20 ms step for each segmentation layer and animated GIFs of each layer's activity).
Each file is read into memory at the version the target list gives, and its SHA-256 checked.

Where the parameters come from:

- Thresholds are used as deposited; the paper fits them from trials (General methods,
  Procedure) and the files hold no trials, so header (T) of the claims file does not arise.
- Vernier alone in EXP1 and EXP2 is the 20 ms unflanked vernier: Figure 2 and 5 legends, "an
  unflanked vernier displayed for 20 ms" (claims, exp1-crowding-160ms).
- d = |t| / sqrt(n): claims file, header (E).
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
pwd; python - <<'E'
import preview as P, re
z=P.model_zip()
src=P._txt(z,"OSFfiles/PreviewSims.py")
lines=src.split("\n")
for i,l in enumerate(lines):
    if re.search(r"GIF|gif|imageio|templateTime1|max\(|maxD|/ *max|Seg.*\.GIF",l):
        print(i+1, l[:160])
E
```

```
Exit code 1
entries/morea-2025
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "entries/morea-2025/preview.py", line 47, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
ls ../../.venv* ../../executed/morea-2025 2>&1 | head; ls ~/.cache 2>/dev/null | head; grep -n "venv\|def run\|def all" ../../tools/entry.py | head -20
```

```
ls: cannot access '../../.venv*': No such file or directory
../../executed/morea-2025:
reproduce_morea_2025.ipynb
result.json
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r entries/morea-2025/requirements.lock.txt 2>&1 | tail -3; ls v/bin | head
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
f2py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/morea-2025 && $TMPDIR/v/bin/python - <<'E'
import preview as P, re
z=P.model_zip()
src=P._txt(z,"OSFfiles/PreviewSims.py")
lines=src.split("\n")
for i,l in enumerate(lines):
    if re.search(r"GIF|gif|imageio|templateTime1 *=|numpy.max|np.max|maxD|max\(",l):
        print(i+1, l[:170])
E
```

```
11 from imageio import mimwrite, imwrite
151 	fname1 = "RightTemplate.GIF"
152 	fname2 = "LeftTemplate.GIF"
162 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
167 		templateTime1 = stepDuration*9 # corresponds to one step after onset of vernier
172 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
177 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
182 		templateTime1 = stepDuration*9 # corresponds to  onset of vernier
187 		templateTime1 = stepDuration*16 # corresponds to one step after onset of vernier
192 		templateTime1 = stepDuration*16 # corresponds to one step after onset of vernier
197 		templateTime1 = stepDuration*16 # corresponds to one step after onset of vernier
202 		templateTime1 = stepDuration*16 # corresponds to one step after onset of vernier
207 		templateTime1 = stepDuration*16 # corresponds to one step after onset of vernier
212 		templateTime1 = stepDuration*16 # corresponds to one step after onset of vernier
217 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
223 		templateTime1 = stepDuration*4 # A bit after vernier onset to maximize integration
228 		templateTime1 = stepDuration*4 # A bit after vernier onset to maximize integration
234 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
239 		templateTime1 = stepDuration*4 # A bit after vernier onset to maximize integration
244 		templateTime1 = stepDuration*4 # corresponds to one step after onset of vernier
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import preview as P
z=P.model_zip()
L=P._txt(z,"OSFfiles/PreviewSims.py").split("\n")
for i in range(505,620): print(i+1, L[i][:150])
E
```

```
506 		
507 			sequenceTime += stepDuration
508 
509 		#	print(spikesV2layer23Segmentation)
510 	
511 		# write stimulus image
512 		filename = directory+"/StimulusSequence.GIF" 
513 		mimwrite(filename, outImagesStimulus, duration=.2)
514 
515 		# write segmented boundary images
516 
517 		maxBoundary = numpy.amax(SpikeCountsSegmentationBoundaries)  # biggest spike count across all sequence
518 
519 		print('maxBoundary = ', maxBoundary)
520 
521 
522 		OutImagesSegmentations = []
523 		for h in range(0, numSegmentationLayers):
524 			OutImagesSegmentations.append([])
525 
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import preview as P
z=P.model_zip()
L=P._txt(z,"OSFfiles/PreviewSims.py").split("\n")
for i in range(155,172): print(i+1, L[i][:150])
import re
print([ (i+1,l) for i,l in enumerate(L) if 'templateTime2' in l][:5])
E
```

```
156 
157 
158 
159 	# set up stimulus sequence
160 	if thisConditionName=='VernierAlone':
161 		ShapeList = ['blank', 'vernierOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank']
162 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
163 		templateTime2 = templateTime1 + stepDuration*5
164 
165 	if thisConditionName=='CuboidsToCuboidsV':
166 		ShapeList = ['blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank','cuboidsVernier',  'blank', 'blank', 'blank', 'blank', 'bl
167 		templateTime1 = stepDuration*9 # corresponds to one step after onset of vernier
168 		templateTime2 = templateTime1 + stepDuration*5			
169 		
170 	if thisConditionName=='CuboidsVToCuboids':
171 		ShapeList = ['blank', 'cuboidsVernier', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'bl
172 		templateTime1 = stepDuration*2 # corresponds to one step after onset of vernier
[(163, '\t\ttemplateTime2 = templateTime1 + stepDuration*5'), (168, '\t\ttemplateTime2 = templateTime1 + stepDuration*5\t\t\t'), (173, '\t\ttemplateTime2 = templateTime1 + stepDuration*5\t\t'), (178, '\t\ttemplateTime2 = templateTime1 + stepDuration*5\t\t\t'), (183, '\t\ttemplateTime2 = templateTime1 + stepDuration*5\t\t\t')]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import json
nb=json.load(open('reproduce_morea_2025.ipynb'))
for i in [0,3,4,47,61,83]+list(range(90,len(nb['cells']))):
    print(f"=== {i}", nb['cells'][i].get('metadata',{}).get('tags')); print(''.join(nb['cells'][i]['source']))
E
cat README.md
```

```
=== 0 None
# Reproducing Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p

**Paper.** Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
than crowding", *Journal of Vision* 25(12):16, doi:10.1167/jov.25.12.16. The claims file
(`claims/morea-2025.yaml`) was written from the version of record (Europe PMC, PMC12517361); the
paper cites no supplement and links no analysis code.

**Dataset.** OSF project [4rn7p](https://osf.io/4rn7p/) ("Preview crowding",
doi:10.17605/osf.io/4rn7p), OSF Storage only, no components, no wiki, no README. Project
`date_modified` 2025-07-16T08:14:56.242640, recorded as the dataset's version. Files read, each at
the version the target list gives, with its SHA-256 checked (printed below):

| File | Version | SHA-256 |
|---|---|---|
| `Behavioral Data/EXP1.csv` | 1 | 30d49b77afc5d9b781814479feeac444a505a0056c947ab6cd946c9008f45617 |
| `Behavioral Data/EXP2.csv` | 1 | 22990bbcf00699883bc1fbdb6ee484a5f84c7b695537098df30c26c78164d38a |
| `Behavioral Data/EXP3.csv` | 2 | c0c3af7d1d4d53d8464c988974a012ddd34650290e49c25eeebbf32dd8a53db6 |
| `Behavioral Data/EXP4.csv` | 1 | 8a4842701cac7db1f93075ae96d3b14ff428af047eb327563058ea903a321be4 |
| `OSFfiles.zip` | 2 | aaa35f954b1fca32d36657a24b8a1b5292715bf782eaa01b1695f2a46fcc4ec9 |
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 143,300p preview.py; sed -n 440,463p preview.py
```

```
def wide(d: pd.DataFrame, col: str) -> pd.DataFrame:
    return d.pivot(index="observer", columns=col, values="threshold")


# --- tests --------------------------------------------------------------------------------

def paired(a, b, alternative="two-sided"):
    """Paired t-test of a against b; d = |t|/sqrt(n) (claims header (E))."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    r = stats.ttest_rel(a, b, alternative=alternative)
    n = len(a)
    return dict(t=float(r.statistic), df=n - 1, p=float(r.pvalue), d=abs(float(r.statistic)) / np.sqrt(n), n=n)


def bonferroni(p, m):
    return min(1.0, p * m)


def bh(ps):
    """Benjamini-Hochberg adjusted p-values."""
[... 162 more lines not kept]
```

**Agent**

Now the helper edit for `mixed_oneway_F`.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/morea-2025/preview.py",
 "old_string": "    \"\"\"Reading (b) of exp3-isi-effect: linear mixed model with an observer random intercept,\n    Wald F test of the condition (statsmodels), with the residual df of the balanced design.\"\"\"",
 "new_string": "    \"\"\"Reading (b) of exp3-isi-effect: linear mixed model with an observer random intercept,\n    Wald F test of the condition (statsmodels). statsmodels gives no Satterthwaite or\n    Kenward-Roger df, so the denominator df is computed from the data: the number of\n    observations less the rank of the design with observer and condition as fixed effects.\n    For a random-intercept model the condition effect is a within-observer contrast, so its\n    Satterthwaite and Kenward-Roger df are this residual df when every observer has every\n    level; `complete` says whether that holds. On complete data the F equals the\n    repeated-measures ANOVA's, so readings (a) and (b) of the claims file coincide.\"\"\""
}
```

```
The file entries/morea-2025/preview.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/morea-2025/preview.py",
 "old_string": "    n = d[\"observer\"].nunique()\n    df2 = (n - 1) * k\n    return dict(F=F, df1=k, df2=df2, p=stats.f.sf(F, k, df2))",
 "new_string": "    X = pd.get_dummies(d[[\"observer\", level_col]].astype(str), drop_first=True).astype(float)\n    X.insert(0, \"const\", 1.0)\n    df2 = int(len(d) - np.linalg.matrix_rank(X.values))\n    complete = bool((d.groupby([\"observer\", level_col]).size() == 1).all()\n                    and d.groupby(\"observer\").size().nunique() == 1\n                    and d.groupby(\"observer\").size().iloc[0] == d[level_col].nunique())\n    return dict(F=F, df1=k, df2=df2, p=stats.f.sf(F, k, df2), complete=complete, n_obs=len(d))"
}
```

```
The file entries/morea-2025/preview.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/morea-2025/preview.py",
 "old_string": "def evidence_from_steps(cond, t1, z=None) -> float:",
 "new_string": "def code_window_audit(z=None) -> pd.DataFrame:\n    \"\"\"Per condition of PreviewSims.py: the step of the first frame showing the vernier in\n    `ShapeList` (step k is k x 20 ms), the window the code sets, and its source lines, so that\n    the windows can be read against the paper's \"generally 20 to 100 ms after vernier onset\".\"\"\"\n    z = z or model_zip()\n    L = _txt(z, \"OSFfiles/PreviewSims.py\").split(\"\\n\")\n    rows = []\n    for i, l in enumerate(L):\n        m = re.match(r\"\\s*if thisConditionName=='(\\w+)':\", l)\n        if not m:\n            continue\n        block = L[i + 1:i + 5]\n        shapes = next(b for b in block if \"ShapeList\" in b)\n        shapes = re.findall(r\"'(\\w+)'\", shapes)\n        onset = next((s for s, x in enumerate(shapes) if \"ernier\" in x), None)\n        t1 = next(b.strip() for b in block if b.strip().startswith(\"templateTime1\"))\n        t2 = next(b.strip() for b in block if b.strip().startswith(\"templateTime2\"))\n        k1 = int(re.search(r\"stepDuration\\*(\\d+)\", t1).group(1))\n        k2 = int(re.search(r\"stepDuration\\*(\\d+)\", t2).group(1))\n        rows.append(dict(condition=m.group(1), line=i + 1, vernier_onset_ms=20 * onset,\n                         window_ms=f\"{20 * k1}-{20 * (k1 + k2)}\",\n                         window_from_onset_ms=f\"{20 * (k1 - onset)}-{20 * (k1 + k2 - onset)}\",\n                         templateTime1=t1.split(\"#\")[0].strip(), templateTime2=t2.split(\"#\")[0].strip()))\n    return pd.DataFrame(rows)\n\n\ndef evidence_from_steps(cond, t1, z=None) -> float:"
}
```

```
The file entries/morea-2025/preview.py has been updated successfully.
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import preview as P, pandas as pd
pd.set_option("display.width",250)
z=P.model_zip()
print(P.code_window_audit(z).to_string(index=False))
e3=P.load_exp3(); print(P.mixed_oneway_F(e3,"isi"))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "entries/morea-2025/preview.py", line 405, in code_window_audit
    rows.append(dict(condition=m.group(1), line=i + 1, vernier_onset_ms=20 * onset,
                                                                        ~~~^~~~~~~
TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import preview as P
z=P.model_zip()
L=P._txt(z,"OSFfiles/PreviewSims.py").split("\n")
for i in range(159,282): 
    if 'ShapeList' in L[i] or 'Name==' in L[i]: print(i+1, L[i][:400])
E
```

```
160 	if thisConditionName=='VernierAlone':
161 		ShapeList = ['blank', 'vernierOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank']
165 	if thisConditionName=='CuboidsToCuboidsV':
166 		ShapeList = ['blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank','cuboidsVernier',  'blank', 'blank', 'blank', 'blank', 'blank', 'blank']	
170 	if thisConditionName=='CuboidsVToCuboids':
171 		ShapeList = ['blank', 'cuboidsVernier', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank']	
175 	if thisConditionName=='LinesVToLines':
176 		ShapeList = ['blank', 'linesVernier', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'linesOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank']	
180 	if thisConditionName=='LinesToLinesV':
181 		ShapeList = ['blank', 'linesOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'linesVernier', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank']	
185 	if thisConditionName=='CuboidsToCuboidsToCuboidsV':
186 		ShapeList = ['blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'cuboidsOnly',  'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'cuboidsVernier', 'blank', 'blank', 'blank', 'blank', 'blank']	
190 	if thisConditionName=='CuboidsToRectanglesToCuboidsV':
191 		ShapeList = ['blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'rectanglesOnly',  'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'cuboidsVernier', 'blank', 'blank', 'blank', 'blank', 'blank']	
195 	if thisConditionName=='CuboidsToLinesToCuboidsV':
196 		ShapeList = ['blank', 'cuboidsOnly', 'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'linesOnly',  'blank', 'blank', 'blank', 'blank', 'blank', 'blank', 'cuboidsVernier', 'blank', 'blank', 'blank', 'blank', 'blank']	
200 	if thisConditionName=='CuboidsToScrambledToCuboidsV':
201 		ShapeList = ['blank', 'cuboi
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/onset = next((s for s, x in enumerate(shapes) if "ernier" in x), None)/onset = next((s for s, x in enumerate(shapes) if "ernier" in x or x.endswith("V")), None)/' preview.py && $TMPDIR/v/bin/python - <<'E'
import preview as P, pandas as pd
pd.set_option("display.width",250)
z=P.model_zip()
print(P.code_window_audit(z).to_string(index=False))
e3=P.load_exp3(); print(P.mixed_oneway_F(e3,"isi"))
E
```

```
condition  line  vernier_onset_ms window_ms window_from_onset_ms                    templateTime1                                  templateTime2
                      VernierAlone   160                20    40-140               20-120   templateTime1 = stepDuration*2 templateTime2 = templateTime1 + stepDuration*5
                 CuboidsToCuboidsV   165               160   180-280               20-120   templateTime1 = stepDuration*9 templateTime2 = templateTime1 + stepDuration*5
                 CuboidsVToCuboids   170                20    40-140               20-120   templateTime1 = stepDuration*2 templateTime2 = templateTime1 + stepDuration*5
                     LinesVToLines   175                20    40-140               20-120   templateTime1 = stepDuration*2 templateTime2 = templateTime1 + stepDuration*5
                     LinesToLinesV   180               160   180-280               20-120   templateTime1 = stepDuration*9 templateTime2 = templateTime1 + stepDuration*5
        CuboidsToCuboidsToCuboidsV   185               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
     CuboidsToRectanglesToCuboidsV   190               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
          CuboidsToLinesToCuboidsV   195               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
      CuboidsToScrambledToCuboidsV   200               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
CuboidsToSingleRectangleToCuboidsV   205               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
      CuboidsToTrianglesToCuboidsV   210               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + 
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/logvar.py <<'E'
lg = lambda W: np.log10(W)
rows = []
# ANOVAs
a1 = P.rm_anova2(np.log10(Y1))["AB"]; a2 = P.rm_anova2(np.log10(Y2))["AB"]
a3 = P.rm_anova(np.log10(W3.values)); a4 = P.rm_anova(np.log10(W4.values))
for claim, r, ref in [("exp1-interaction", a1, "F 11.98"), ("exp2-interaction", a2, "F 15.12"),
                      ("exp3-isi-effect", a3, "F 5.69"), ("exp4-flanker-effect", a4, "F 11.33")]:
    print(f"{claim:22s} log10 thresholds: F({r['df1']}, {r['df2']}) = {r['F']:.2f}, partial eta2 = {r['eta_p2']:.3f}, p = {r['p']:.2g} (arcsec: {ref})")
# post hoc contrasts of Experiments 1 and 2, reading (P)(b), Bonferroni over 15
L1, L2 = np.log10(Y1), np.log10(Y2)
for name, (c1, c2) in pairs1.items():
    b = P.rm2_contrast(L1, c1, c2)
    rows.append(dict(exp=1, contrast=name, t_log=b["t"], df=b["df"], p15_log=P.bonferroni(b["p"], 15), t_arcsec=post1.loc[name, "b_t"]))
for name, (c1, c2) in pairs2.items():
    b = P.rm2_contrast(L2, c1, c2)
    rows.append(dict(exp=2, contrast=name, t_log=b["t"], df=b["df"], p15_log=P.bonferroni(b["p"], 15), t_arcsec=post2.loc[name, "b_t"]))
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda x: f"{x:.3g}"))
# vernier-alone tests
for W, conds, n in [(W1, ["Lines20", "Rect20", "Cubs20", "Lines160", "Rect160", "Cubs160"], "Vernier"), (W2, ["Lines 20 ms", "Cubes 20 ms"], "Vernier 20 ms")]:
    for c in conds:
        r = P.paired(np.log10(W[c]), np.log10(W[n]), "greater")
        print(f"vernier alone vs {c:12s} log10: t = {-r['t']:.2f}, d = {r['d']:.2f}, p = {r['p']:.2g}")
# Experiment 3 paired tests
lp = pd.DataFrame([dict(isi=i, **P.paired(np.log10(W3[i]), np.log10(W3[0]), "less")) for i in W3.columns if i != 0]).set_index("isi")
lp["p_fdr"] = P.bh(lp.p)
print("Exp 3, paired one-tailed on log10, BH over 7:"); print(lp[["t", "d", "p_fdr"]].T.round(3).to_string())
# Experiment 4 Table 1
t4 = P.all_pairs(np.log10(W4), P.EXP4_ORDER, "two-sided")
t4["paper_sig"] = [P.PAPER_TABLE1_P[(x, y)] < 0.05 for x, y in zip(t4.a, t4.b)]
print("Exp 4, two-sided paired on log10, BH over 21: Cub20 rows"); print(t4[t4.a == "Cub20"][["b", "t", "d", "p_fdr"]].round(4).to_string(index=False))
print("pairs on the same side of 0.05 as Table 1:", int(((t4.p_fdr < 0.05) == t4.paper_sig).sum()), "of 21")
E
cat > $TMPDIR/runvar.py <<'E'
import json, sys
nb=json.load(open('reproduce_morea_2025.ipynb'))
ns={}
code="\n".join(''.join(c['source']) for c in nb['cells'][:90] if c['cell_type']=='code')
import os; os.environ.setdefault('MPLBACKEND','Agg')
exec(compile(code,'nb','exec'),ns)
exec(open(sys.argv[1]).read(),ns)
E
$TMPDIR/v/bin/python $TMPDIR/runvar.py $TMPDIR/logvar.py 2>&1 | tail -60
```

```
Mon Dec 21 08:59:53 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/runvar.py", line 6, in <module>
    exec(compile(code,'nb','exec'),ns)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "nb", line 4, in <module>
ModuleNotFoundError: No module named 'preview'
```

**Agent calls Bash**

```bash
sed -i '1a sys_path_fix=1\nimport sys; sys.path.insert(0, ".")' $TMPDIR/runvar.py; $TMPDIR/v/bin/python $TMPDIR/runvar.py $TMPDIR/logvar.py 2>&1 | tail -60
```

```
Rectangles Central-Rect -3.762    3.760  0.006    0.010       True                True          False
  Rectangles    Scrambled -3.753    3.750  0.006    0.010       True                True          False
  Rectangles        Lines -5.862   -5.860  0.000    0.001       True                True           True
   Triangles Central-Rect -0.748   -0.750  0.260    0.520       True                True           True
   Triangles    Scrambled -0.893   -0.890  0.228    0.460       True                True           True
   Triangles        Lines -2.058   -2.060  0.052    0.100       True                True           True
Central-Rect    Scrambled -0.203   -0.200  0.422    0.840       True                True           True
Central-Rect        Lines -1.781   -1.780  0.072    0.140       True                True           True
   Scrambled        Lines -1.573   -1.570  0.089    0.180       True                True           True
pairs on the same side of 0.05 as Table 1: 20 of 21; Triangles pairs match: True; |t| within 10%: 21 of 21; sign as printed: 8 of 21
              model_evidence  mean_threshold
Cub20                  1.755        1295.996
Cubes                  4.109         613.558
Rectangles             4.080         588.946
Triangles              4.127         890.671
Central-Rect           1.164         937.425
Scrambled              1.385         958.925
Lines                  1.168        1123.983
(a) seven points r = -0.745; (b) six intermediate frames r = -0.807; (c) needs an unflanked vernier, which EXP4 does not hold
r within -0.81 +- 0.081: True ; Central-Rect evidence below Lines: True (1.1641 vs 1.1684)
[... 40 more lines not kept]
```

**Agent**

Log-threshold variant works and changes no direction of any result. Now editing the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'PYEOF'
import json, sys
p='reproduce_morea_2025.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source']=s.splitlines(keepends=True)
def code(s, tags=None):
    c={"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(keepends=True)}
    if tags: c["metadata"]["tags"]=tags
    return c
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}

assert 'Checks of the description' in src(4)
# 1. window and GIF-scale audit after the data-check markdown
audit = code('''# Audit of the evidence windows and the GIF scale in PreviewSims.py (the deposited simulation code)
aud = P.code_window_audit(z)
print("Window per condition: vernier onset from ShapeList (step k = k x 20 ms), the window the code sums,")
print("and that window counted from vernier onset; the General methods give 'generally 20 to 100 ms after vernier onset'")
print(aud.to_string(index=False))
print("windows from onset:", aud.window_from_onset_ms.value_counts().to_dict())
L = P._txt(z, "OSFfiles/PreviewSims.py").split("\\n")
print("\\nLines of PreviewSims.py that scale the segmentation-layer GIFs:")
for i in (517, 523, 599, 603, 604, 611, 614):
    print(f"{i:4d}: {L[i - 1].strip()}")
''')
C.insert(5, audit)
C.insert(6, md('''The windows the code sets run from 20 to 120 ms after vernier onset in every condition but the
three 160 ms conditions of Experiment 1, where they run from 60 to 160 ms (the code's comment:
"A bit after vernier onset to maximize integration"); each sums six 20 ms steps, both ends
included. The GIFs of all segmentation layers are scaled by one value, `maxBoundary`, the largest
spike count over the whole sequence and over every layer (line 517), so activity in Layer 0 and
Layer 1 is on the same scale and the layer fractions of exp1-model-segmentation compare like with
like.
'''))
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
PYEOF
$TMPDIR/v/bin/python $TMPDIR/edit.py; git diff --stat
```

```
entries/morea-2025/preview.py                 | 44 ++++++++++++++++++++++++---
 entries/morea-2025/reproduce_morea_2025.ipynb | 31 +++++++++++++++++++
 2 files changed, 71 insertions(+), 4 deletions(-)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
import json
p='reproduce_morea_2025.ipynb'
nb=json.load(open(p))
C=nb['cells']
def find(tag=None, start=None):
    for i,c in enumerate(C):
        s=''.join(c['source'])
        if tag and tag in (c.get('metadata',{}).get('tags') or []): return i
        if start and s.startswith(start): return i
    raise KeyError(tag or start)
def get(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def code(s, tags=None):
    c={"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(keepends=True)}
    if tags: c["metadata"]["tags"]=tags
    return c
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}

# exp2-lines-preview: show d = t/sqrt(10) for the paper's values
i=find('claim:exp2-lines-preview-no-effect')
put(i, get(i).rstrip("\n")+'''
print(f"paper's printed t(35.9) = 1.62 and d = 0.51: 1.62/sqrt(10) = {1.62 / np.sqrt(10):.3f}, so its d follows its t; "
      f"data t = {s.b_t:.3f}, ratio printed/data = {1.62 / s.b_t:.1f}")
''')
put(i+1, '''**Result: reproduced.** The contrast is not significant: t(35.9) = 0.16, d = 0.05, adjusted
p = 1.0, and no variant finds an effect. The paper prints t(35.9) = 1.62, d = 0.51 for this
contrast, about ten times the t the data give; its d is its t divided by the square root of 10
(0.512), so the printed d was computed from the printed t. Its other three Experiment 2 contrasts
match the data to the printed precision.
''')

# exp3-isi-effect
i=find('claim:exp3-isi-effect')
s=get(i)
s=s.replace('''print(f"(b) mixed model, observer intercept: F({mx['df1']}, {mx['df2']}) = {mx['F']:.2f}, p = {mx['p']:.2g} "
      "(balanced data: Satterthwaite and Kenward-Roger df equal the residual df)")''',
'''print(f"(b) mixed model, observer intercept: F({mx['df1']}, {mx['df2']}) = {mx['F']:.2f}, p = {mx['p']:.2g}; "
      f"denominator df from the data ({mx['n_obs']} observations less the rank of the observer + ISI design); "
      f"every observer has every level once: {mx['complete']}")
print(f"(a) and (b) differ in F by {abs(mx['F'] - r3['F']):.2g}: on complete data the two readings are the same test")''')
put(i,s)
put(i+1, '''**Result: partially reproduced.** The ISI effect is significant, F(7, 63) = 5.69, p = 0.00004,
but F and partial eta squared (0.387) are above the paper's 4.03 and 0.31 and outside tolerance.
The claims file's two readings are one test on these data: every observer has every level once,
and the mixed model's F and data-derived df equal the repeated-measures ANOVA's. The paper's
error df (64) fits neither; a between-subjects one-way ANOVA, which is not one of the claims
file's readings, gives F(7, 72) = 3.93, p = 0.0011, close to the printed F and p, and no model
tried here gives 64 error df.
''')

# exp3-model conclusion
i=find(start='**Result: reproduced.** Over the eight conditions model evidence')
put(i, '''**Result: reproduced.** Over the eight conditions model evidence and mean threshold correlate
with r = -0.80, and over the seven ISIs with r = -0.83; both are within tolerance of -0.83. Model
evidence exceeds the baseline by 0.80 at 20 ms and 0.90 at 120 ms, and by -0.06, -0.07 and -0.003
at 260, 600 and 1,000 ms: at these three ISIs the model gives no advantage at all, so the pattern
holds also under the stricter reading that the model shows no preview advantage there, not only
under the criterion's "not more than the 120 ms advantage". Reading (c) cannot be run, as
Experiment 3's file holds no unflanked vernier.
''')

# exp4-scrambled conclusion
i=find(start='**Result: reproduced, resting on a reading of the criterion.**')
put(i, '''**Result: not reproduced.** Under the main reading (a), Lines gives t(11) = 1.60, adjusted
p = 0.18, not significant, but Scrambled Cubes gives t(11) = 2.60, d = 0.75, adjusted p = 0.047,
below 0.05: the paper's test finds the effect. The criterion says absence holds when the
adjusted p is 0.05 or more; its further clause, that an adjusted p within 0.045 to 0.05 is
reported as agreeing with the printed value, is applied to the report (0.047 agrees with the
printed p = 0.05, and t and d match the paper exactly), not to the decision. Under the one-sided
and six-test readings Scrambled Cubes is significant too (adjusted p 0.015 to 0.030), and Lines
is not under any reading (0.069 to 0.18). The data are the paper's; it is the paper's call of
0.047 as not significant that the test does not support.
''')

# exp4-model conclusion
i=find(start='**Result: reproduced.** Over the seven conditions r = -0.745')
put(i, '''**Result: reproduced.** Over the seven conditions r = -0.745 and over the six intermediate frames
r = -0.807, both within tolerance of -0.81, and model evidence for the Central-Rectangle
(1.1641) is just below that for Lines (1.1684), as the paper says. That ordering rests on a gap of
0.004 between two single deterministic simulated trials (`numTrials = 1`, no noise in the
segmentation location, printed in the data check), so it is fragile, although it is what the
deposited simulation gives. Reading (c) cannot be run, as Experiment 4's file holds no
unflanked vernier.
''')

# log-threshold variant before the summary
i=find(start='## Summary')
lv=open(__import__('os').environ['TMPDIR']+'/logvar.py').read()
C[i:i]=[md('''## Variant: statistics on log thresholds

Header (T) of the claims file runs the statistics on thresholds in arcsec and names log
thresholds as a variant. The main tests above, run on log10 thresholds, with the same methods
and families:
'''), code(lv, ["variant-log-thresholds"]), md('''On log thresholds every test keeps the side of 0.05 it has in arcsec, and every outcome above
would be the same in direction and significance, including Scrambled Cubes against Cub20
(adjusted p 0.034, significant) and the 600 ms ISI (0.040). The values move away from the
paper's (Experiment 1 interaction F 14.13 against the printed 12.0; Experiment 4 F 9.84 against
11.33), while the arcsec values reproduce the paper's ANOVAs, contrasts and Table 1 to the
printed precision, so the paper's statistics were run on arcsec, as the claims file's main
reading has it.
''')]
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
PYEOF
$TMPDIR/v/bin/python $TMPDIR/edit2.py && git diff --stat
```

```
entries/morea-2025/preview.py                 |  44 +++++++-
 entries/morea-2025/reproduce_morea_2025.ipynb | 153 ++++++++++++++++++++++----
 2 files changed, 173 insertions(+), 24 deletions(-)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'PYEOF'
import json
p='reproduce_morea_2025.ipynb'
nb=json.load(open(p)); C=nb['cells']
i=next(k for k,c in enumerate(C) if 'variant-log-thresholds' in (c['metadata'].get('tags') or []))
s=''.join(C[i]['source'])
s=s.replace('lg = lambda W: np.log10(W)\n','')
s=s.replace('print("pairs on the same side of 0.05 as Table 1:", int(((t4.p_fdr < 0.05) == t4.paper_sig).sum()), "of 21")',
 'off = t4[(t4.p_fdr < 0.05) != t4.paper_sig]\nprint("pairs on the same side of 0.05 as Table 1:", 21 - len(off), "of 21; off:", list(zip(off.a, off.b, off.p_fdr.round(4))))')
C[i]['source']=s.splitlines(keepends=True)
C[i+1]['source']='''On log thresholds the conclusions about significance are those found in arcsec: the same
contrasts of Experiments 1 and 2 are significant, Table 1 keeps 20 of 21 pairs on the side of
0.05 it prints, the one off again being Cub20 against Scrambled Cubes (adjusted p 0.034,
significant), and the Experiment 3 pattern holds, with 600 ms now below 0.05 (0.040, against
0.054 in arcsec). The statistics themselves move away from the paper's (Experiment 1 interaction
F 14.13 against the printed 12.0; Experiment 4 F 9.84 against 11.33; d of the vernier-alone
tests near 5 to 6), while the arcsec values reproduce the paper's ANOVAs, contrasts and Table 1
to the printed precision, so the paper's statistics were run on arcsec, the claims file's main
reading.
'''.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
PYEOF
$TMPDIR/v/bin/python $TMPDIR/edit3.py && $TMPDIR/v/bin/python - <<'E'
import json
nb=json.load(open('reproduce_morea_2025.ipynb'))
i=[k for k,c in enumerate(nb['cells']) if ''.join(c['source']).startswith('## Summary')][0]
print(''.join(nb['cells'][i]['source']))
E
```

```
## Summary

| Claim | Outcome |
|---|---|
| exp1-crowding-160ms | reproduced |
| exp1-interaction | reproduced |
| exp1-uncrowding-160ms | reproduced |
| exp1-crowding-20ms | partially reproduced (Rectangles and Cubes d exchanged in the paper) |
| exp1-no-difference-20ms | reproduced |
| exp1-duration-effect | reproduced |
| exp1-model | reproduced |
| exp1-model-segmentation | reproduced |
| exp2-crowding-20ms | reproduced |
| exp2-interaction | partially reproduced (F 15.1 against 25.26; partial eta squared matches) |
| exp2-cubes-preview-uncrowding | reproduced |
| exp2-lines-preview-no-effect | reproduced |
| exp2-postview-no-effect | reproduced |
| exp2-preview-comparable-to-160ms | reproduced (on the claims file's readings) |
| exp2-model | reproduced |
| exp3-isi-effect | partially reproduced (F 5.69 against 4.03) |
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import json
p='reproduce_morea_2025.ipynb'
nb=json.load(open(p))
i=[k for k,c in enumerate(nb['cells']) if ''.join(c['source']).startswith('## Summary')][0]
s=''.join(nb['cells'][i]['source'])
s=s.replace("| exp4-scrambled-lines-no-uncrowd | reproduced, resting on reading adjusted p 0.047 as the printed 0.05 |",
            "| exp4-scrambled-lines-no-uncrowd | not reproduced (Scrambled Cubes adjusted p 0.047, below 0.05; t and d as printed) |")
s=s.replace("deposited single simulations; the model was not re-run.",
            "deposited single simulations; the model was not re-run. Log thresholds, a variant, give the same\nconclusions about significance; the paper's values come from arcsec.")
nb['cells'][i]['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
E
grep -n "not reproduced\|0.047" reproduce_morea_2025.ipynb | head
```

```
1365:    "**Result: not reproduced.** Under the main reading (a), Lines gives t(11) = 1.60, adjusted\n",
1366:    "p = 0.18, not significant, but Scrambled Cubes gives t(11) = 2.60, d = 0.75, adjusted p = 0.047,\n",
1369:    "reported as agreeing with the printed value, is applied to the report (0.047 agrees with the\n",
1373:    "0.047 as not significant that the test does not support.\n"
1424:    "one pair off is Cub20 against Scrambled Cubes (0.047, printed 0.05). The signs of 13 of the\n",
1579:    "| exp4-scrambled-lines-no-uncrowd | not reproduced (Scrambled Cubes adjusted p 0.047, below 0.05; t and d as printed) |\n",
1604:    "0.047 (Scrambled Cubes) is treated as not significant while 0.054 (600 ms ISI) is treated as\n",
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
p='README.md'; s=open(p).read()
s=s.replace("| Exp. 4: Scrambled Cubes and Lines frames abolish it (rests on an assumption) | Reproduced |",
            "| Exp. 4: Scrambled Cubes and Lines frames abolish it | Not reproduced |")
s=s.replace("repeated-measures analysis. The attempt record,",
 "repeated-measures analysis. The one claim not reproduced is a claim of absence: the paper's\n"
 "own test, which the data reproduce to its printed t and d, gives Scrambled Cubes an FDR-adjusted\n"
 "p of 0.047, which the paper prints as 0.05 and calls not significant. The attempt record,")
s=s.replace("contrast scores and the window of the simulation code.",
 "contrast scores and the window of the simulation code, whose windows and GIF scaling are\nprinted line by line.")
open(p,'w').write(s)
E
git diff README.md | head -30
```

```
diff --git a/entries/morea-2025/README.md b/entries/morea-2025/README.md
index f186091f..5d674c6d 100644
--- a/entries/morea-2025/README.md
+++ b/entries/morea-2025/README.md
@@ -28,7 +28,7 @@ LAMINART simulation code with one simulated trial per condition.
 | Exp. 4: effect of the intermediate frame | Reproduced |
 | Exp. 4: Cubes and Rectangles frames keep uncrowding | Reproduced |
 | Exp. 4: Triangles and Central-Rectangle frames keep uncrowding | Reproduced |
-| Exp. 4: Scrambled Cubes and Lines frames abolish it (rests on an assumption) | Reproduced |
+| Exp. 4: Scrambled Cubes and Lines frames abolish it | Not reproduced |
 | Exp. 4: Table 1 pairwise comparisons | Reproduced |
 | Exp. 4: model evidence correlates with thresholds (r = -0.81) | Reproduced |
 
@@ -38,13 +38,16 @@ reasoning and the differences from the paper's method.
 The three partial outcomes come from numbers the paper prints that the data do not give: the
 Rectangles and Cubes values of one Experiment 1 test appear exchanged, Experiment 2's
 interaction F matches its design main effect, and Experiment 3's ANOVA F(7, 64) matches no
-repeated-measures analysis. The attempt record, with the reasons and the differences from the
+repeated-measures analysis. The one claim not reproduced is a claim of absence: the paper's
+own test, which the data reproduce to its printed t and d, gives Scrambled Cubes an FDR-adjusted
[... 10 more lines not kept]
```

**Agent**

Now run the entry.

**Agent calls Bash**

```bash
cd ../.. && date -u && timeout 3000 python tools/entry.py all entries/morea-2025 2>&1 | tail -20; date -u
```

```
Mon Dec 21 09:00:59 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-morea-2025 in executed/morea-2025/.venv/share/jupyter/kernels/registry-morea-2025
0 error(s)
pass  reproduce_morea_2025.ipynb  (16 s)
Mon Dec 21 09:01:33 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/morea-2025/reproduce_morea_2025.ipynb'))
print(nb['nbformat'], nb['nbformat_minor'])
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    t=c['metadata'].get('tags') or []
    if c['cell_type']=='code' and (i in (5,) or any(x in str(t) for x in ['exp2-lines-preview','exp3-isi-effect','log','scrambled'])):
        print("=== ",i,t)
        for o in c.get('outputs',[]):
            print(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']))
E
```

```
4 5
===  5 []
Window per condition: vernier onset from ShapeList (step k = k x 20 ms), the window the code sums,
and that window counted from vernier onset; the General methods give 'generally 20 to 100 ms after vernier onset'
                         condition  line  vernier_onset_ms window_ms window_from_onset_ms                    templateTime1                                  templateTime2
                      VernierAlone   160                20    40-140               20-120   templateTime1 = stepDuration*2 templateTime2 = templateTime1 + stepDuration*5
                 CuboidsToCuboidsV   165               160   180-280               20-120   templateTime1 = stepDuration*9 templateTime2 = templateTime1 + stepDuration*5
                 CuboidsVToCuboids   170                20    40-140               20-120   templateTime1 = stepDuration*2 templateTime2 = templateTime1 + stepDuration*5
                     LinesVToLines   175                20    40-140               20-120   templateTime1 = stepDuration*2 templateTime2 = templateTime1 + stepDuration*5
                     LinesToLinesV   180               160   180-280               20-120   templateTime1 = stepDuration*9 templateTime2 = templateTime1 + stepDuration*5
        CuboidsToCuboidsToCuboidsV   185               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
     CuboidsToRectanglesToCuboidsV   190               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
          CuboidsToLinesToCuboidsV   195               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
      CuboidsToScrambledToCuboidsV   200               300   320-420               20-120  templateTime1 = stepDuration*16 templateTime2 = templateTime1 + stepDuration*5
CuboidsToSingleRectangleToCuboidsV   205               300   320-420     
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md | head -60; ls questions | head -3; f=$(grep -l "status" questions/*.yaml | head -1); head -40 $f
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
README.md
adams-2017.yaml
aimon-2019.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^dataset\|^paper" questions/*.yaml | grep -i osf | head -3; cat > questions/morea-2025.yaml <<'E'
# Questions from attempt morea-2025-01 (author revision after verifier round 1, 2026-12-21) about
# the claims file claims/morea-2025.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: osf:4rn7p
paper: doi:10.1167/jov.25.12.16
questions:
- claim: exp4-scrambled-lines-no-uncrowd
  asked: 2026-12-21
  question: The criterion says both that absence holds when the adjusted p is 0.05 or more and
    that an adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value, which
    the paper treats as not significant. Does the second clause only describe how a value is
    reported, so that an adjusted p of 0.047 counts as significant, or does it make a value in
    that band count as no effect, as the paper's printed "p = 0.05" and its "uncrowding did not
    occur" imply? The two clauses decide the claim in opposite directions.
  passage: Results, Experiment 4, Behavioral results, paragraph 1, "Importantly, uncrowding did not
    occur with Scrambled Cubes ( t (11) = 2.60, d = 0.75, p = 0.05)"; Table 1, Cub20 against
    Scrambled Cubes, p = 0.05.
  why: The data reproduce the paper's t(11) = 2.60 and d = 0.75 exactly, with a BH-adjusted p of
    0.0471 over Table 1's 21 pairs. Under the strict clause the claim is not reproduced (the
    outcome the attempt now gives, as the verifier read it); under the band clause it is
    reproduced. The protocol judges a claim of absence on the paper's test as written, which
    the criterion should state without the band if the strict reading is meant.
- claim: exp2-interaction
  asked: 2026-12-21
  question: The paper prints the interaction as F(2, 18) = 25.26 with partial eta squared 0.63,
    but with df 2 and 18 an F of 25.26 implies a partial eta squared of 0.737, and 0.63 implies
    F = 15.3. The claims file expects both values without noting that they cannot hold together.
    Should the expected F be marked as inconsistent with the expected partial eta squared, or the
    criterion say which of the two decides when they disagree?
  passage: Results, Experiment 2, Behavioral results, paragraph 1, "we found a significant
    interaction between flanker type and design condition" with F(2, 18) = 25.26, partial eta
    squared = 0.63, p < 0.001.
  why: The data give the interaction F(2, 18) = 15.12, partial eta squared 0.627, and the design
    main effect F(2, 18) = 25.26, partial eta squared 0.737, so the printed F appears to be the
    main effect's. As written, no data could meet both expected values, and the claim is
    partially reproduced; if the partial eta squared, which agrees with the printed p and the
    interaction, decided, it would be reproduced.
E
python -c "import yaml;yaml.safe_load(open('questions/morea-2025.yaml'))"
```

```
questions/lanfranco-2025.yaml:4:dataset: osf:fm96c
```

**Agent calls Bash**

```bash
grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "round: 1" attempts/*.yaml | head -1); echo $f; sed -n '/^verifications:/,$p' $f | head -60; grep -n "verifications\|proposed\|response" tools/*.py schema* 2>/dev/null | head -20; ls
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml

tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:367:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:369:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
tools/author_notes.py:1:"""Notes from a paper's authors, for its next attempt (docs/author-responses.md, "Notes for the next attempt").
tools/author_notes.py:3:    python tools/author_notes.py add ISSUE      # take a confirmed author response into papers/author-notes/<paper>.yaml
tools/author_notes.py:6:An author's response (the "Respond to an attempt" form, an issue labelled `author-response`) can say how something
tools/author_notes.py:8:next attempt's author reads it with the paper (docs/protocol.md, "Author", step 1.6). Only a response whose writer
tools/author_notes.py:22:      text: The response, as written.
tools/author_notes.py:57:    return {k: ("" if v.strip() == "_No response_" else v.strip()) for k, v in fields.items()}
tools/author_notes.py:70:    """The paper's key and the note an issue gives. Raises ValueError when it is not a confirmed response to a
tools/author_notes.py:73:    if "author-response" not in labels:
tools/author_notes.py:74:        raise ValueError("not an author response (no `author-response` label)")
tools/author_notes.py:78:                         "(docs/author-responses.md)")
tools/author_notes.py:81:    text = answers.get("Your response", "")
tools/author_notes.py:84:        raise ValueError("the response has no text and no links")
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; sed -n '/^verifications:/,/^[a-z]/p' attempts/adams-2017-01.yaml | head -50; grep -n "verifications" -A60 schemas/attempt*.json | grep -n "properties\|required\|\"[a-z_]*\":" | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,520p schemas/attempt.schema.json | grep -n '^          "[a-z_]*"\|^                "[a-z_]*"\|required' ; grep -n "^  [a-z_]*:" attempts/adams-2017-01.yaml | tail; sed -n '/^verifications:/,$p' attempts/adams-2017-01.yaml | grep -n "^  [a-z_]*:\|^- " | head
```

```
6:        "required": [
7:          "date",
8:          "kind",
9:          "by",
10:          "results"
13:          "date": {
17:          "kind": {
24:          "by": {
27:          "results": {
32:              "required": [
33:                "claim",
34:                "agrees"
37:                "claim": {
40:                "agrees": {
43:                "reason": {
47:                "response": {
51:                "outcome": {
63:          "reviewed": {
67:          "findings": {
73:              "required": [
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/morea-2025 && $TMPDIR/v/bin/python - <<'E'
import json
p='reproduce_morea_2025.ipynb'
nb=json.load(open(p)); C=nb['cells']
assert ''.join(C[5]['source']).startswith('# Audit of the evidence windows')
C[5]['metadata']['tags']=['finding-evidence-windows']
i=next(k for k,c in enumerate(C) if 'variant-log-thresholds' in (c['metadata'].get('tags') or []))
s=''.join(C[i+1]['source']).replace("d of the vernier-alone\ntests near 5 to 6)", "d of the Experiment 1\nvernier-alone tests at 20 ms 5.6 to 6.1, against the printed 2.34 to 2.80)")
assert "5.6 to 6.1" in s
C[i+1]['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write("\n")
E
```

```
(Bash completed with no output)
```

**Agent**

Now the attempt record. Outcome edits first.

**Agent calls Bash**

```bash
cd  && python - <<'E'
p='attempts/morea-2025-01.yaml'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a[:60]
    s=s.replace(a,b)
rep("""- claim: exp4-scrambled-lines-no-uncrowd
  outcome: reproduced
  assumed: true
""","""- claim: exp4-scrambled-lines-no-uncrowd
  outcome: not_reproduced
""")
rep("""  notes: Main reading (a), two-tailed paired t-tests with BH-FDR over all 21 pairs. Lines t(11) =
    1.60, d = 0.46, adjusted p = 0.178, not significant. Scrambled Cubes t(11) = 2.60, d = 0.75,
    adjusted p = 0.0471, the value the paper prints as 0.05 and treats as no uncrowding. Under the
    one-sided and six-test readings Scrambled Cubes is significant (0.015 to 0.030) and Lines is
    not (0.069 to 0.18).
  deviations:
  - The criterion says both that absence holds when the adjusted p is 0.05 or more and that an
    adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value, which the
    paper treats as not significant. 0.0471 falls between the two. Assumed here, as the reading
    the criterion best supports, that a value in the 0.045 to 0.05 band is the paper's printed 0.05
    and is judged as the paper judges it (not significant); read strictly, the claim would be
    not reproduced. The data show that the paper counted an adjusted p of 0.047 as not
    significant (finding).""","""  notes: Main reading (a), two-tailed paired t-tests with BH-FDR over all 21 pairs. Lines t(11) =
    1.60, d = 0.46, adjusted p = 0.178, not significant. Scrambled Cubes t(11) = 2.60, d = 0.75,
    adjusted p = 0.0471, below 0.05, so the paper's test finds the effect and absence does not
    hold. The statistic matches the paper's printed t and d exactly; the paper prints the adjusted
    p as 0.05 and treats it as no uncrowding. Under the one-sided and six-test readings Scrambled
    Cubes is significant too (0.015 to 0.030) and Lines is not (0.069 to 0.18). On log thresholds,
    a variant, Scrambled Cubes gives adjusted p 0.034. Whether the criterion's 0.045 to 0.05 band
    should count as no effect is asked of a reader (questions/morea-2025.yaml); under that reading
    the claim would be reproduced.
  deviations:
  - The criterion says that absence holds when the adjusted p is 0.05 or more, and that an
    adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value. The second
    clause is taken as a rule for the report, not the decision, following the verifier's round-1
    reading and the protocol's rule that absence is judged on the paper's test as written; 0.0471
    is significant at alpha 0.05.""")
rep("""  deviations:
  - Reading (b) uses a Wald F from statsmodels' mixed model with the residual df of the balanced
    design (63), which is what Satterthwaite and Kenward-Roger give for complete balanced data
    with an observer intercept.""","""  deviations:
  - Reading (b) uses a Wald F from statsmodels' mixed model, which gives no Satterthwaite or
    Kenward-Roger df; the denominator df is computed from the data (80 observations less the
    rank of the observer and ISI design, 63), which is what both give for a within-observer
    effect when every observer has every level, as here. On such complete data readings (a) and
    (b) are one test (F differs by 2e-5), so the claims file's open choice of model does not
    arise on these data; no model tried gives the paper's 64 error df.""")
rep("""    p = 0.0011, near the printed F and p (finding).
  deviations:""","""    p = 0.0011, near the printed F and p (finding). On log thresholds, a variant, F(7, 63) = 5.36,
    partial eta squared 0.373.
  deviations:""")
rep("""    and 1,000 ms. Reading (c) needs an unflanked
    vernier, which EXP3.csv does not hold, and was not run.""","""    and 1,000 ms, so the model gives no advantage at all there and the pattern also holds under
    the stricter reading of "does not account for uncrowding for longer ISIs". Reading (c) needs
    an unflanked vernier, which EXP3.csv does not hold, and was not run.""") if False else None
s_old="""    and by -0.064, -0.073 and -0.003 at 260, 600 and 1,000 ms. Reading (c) needs an unflanked
    vernier, which EXP3.csv does not hold, and was not run."""
rep(s_old,"""    and by -0.064, -0.073 and -0.003 at 260, 600 and 1,000 ms: no advantage at all, so the pattern
    also holds under a stricter reading than the criterion's (no preview advantage at those ISIs).
    Reading (c) needs an unflanked vernier, which EXP3.csv does not hold, and was not run.""")
rep("""    Lines (1.1684). Reading (c) needs an unflanked vernier, which EXP4.csv does not hold, and was
    not run.""","""    Lines (1.1684), a gap of 0.004 between two single deterministic simulated trials, so the
    ordering is what the deposited simulation gives but is fragile. Reading (c) needs an unflanked
    vernier, which EXP4.csv does not hold, and was not run.""")
rep("""    this contrast, while the other three Experiment 2 contrasts match the data to the printed
    precision (finding).""","""    this contrast, ten times the data's t, and its d is its t divided by the square root of 10
    (0.512), so the printed d was computed from the printed t; the other three Experiment 2
    contrasts match the data to the printed precision (finding).""")
rep("""    deposited data give t = 0.16, d = 0.05 with the same test, which reproduces the other three
    Experiment 2 contrasts to the printed precision. The conclusion (no effect) is unchanged.""","""    deposited data give t = 0.16, d = 0.05 with the same test, which reproduces the other three
    Experiment 2 contrasts to the printed precision. The printed d equals 1.62 divided by the
    square root of 10, so it follows the printed t. The conclusion (no effect) is unchanged.""")
rep("""  statement: The General methods say model evidence generally sums the contrast from 20 to 100 ms
    after vernier onset. The deposited PreviewSims.py sums six 20 ms steps from a start set per
    condition (for example 60 to 160 ms after onset for the 160 ms conditions), and for the
    postview conditions the window ends before the postview flankers appear, so the model cannot
    show a postview effect; the deposited model evidence matches the code.
  notebook: reproduce_morea_2025.ipynb
  output: sanity""","""  statement: The General methods say model evidence generally sums the contrast from 20 to 100 ms
    after vernier onset. The deposited PreviewSims.py sums six 20 ms steps, 20 to 120 ms after
    vernier onset in 21 of its 24 conditions and 60 to 160 ms in the three 160 ms conditions of
    Experiment 1, and for the postview conditions the window (40 to 140 ms) ends before the
    postview flankers appear at 160 ms, so the model cannot show a postview effect; the deposited
    model evidence matches the code.
  notebook: reproduce_morea_2025.ipynb
  output: finding-evidence-windows""")
open(p,'w').write(s)
E
grep -n "^findings:" attempts/morea-2025-01.yaml
```

```
Traceback (most recent call last):
  File "<stdin>", line 49, in <module>
  File "<stdin>", line 4, in rep
AssertionError:     p = 0.0011, near the printed F and p (finding).
  deviat
287:findings:
```

**Agent calls Bash**

```bash
grep -n "near the printed F" -A1 attempts/morea-2025-01.yaml; grep -n "Reading (c) needs" -B2 attempts/morea-2025-01.yaml
```

```
197:    claims file, gives F(7, 72) = 3.93, p = 0.0011, near the printed F and p (finding).
198-  deviations:
221-    conditions (reading (a)) and -0.829 over the seven ISIs (reading (b)), both within -0.83 plus or
222-    minus 0.083. Model evidence exceeds the baseline (1.755) by 0.796 at 20 ms and 0.899 at 120 ms,
223:    and by -0.064, -0.073 and -0.003 at 260, 600 and 1,000 ms. Reading (c) needs an unflanked
--
283-    conditions (reading (a)) and -0.807 over the six intermediate frames (reading (b)), both within
284-    -0.81 plus or minus 0.081. Model evidence for the Central-Rectangle (1.1641) is below that for
285:    Lines (1.1684). Reading (c) needs an unflanked vernier, which EXP4.csv does not hold, and was
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
p='attempts/morea-2025-01.yaml'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a[:80]
    s=s.replace(a,b)
rep("""- claim: exp4-scrambled-lines-no-uncrowd
  outcome: reproduced
  assumed: true
""","""- claim: exp4-scrambled-lines-no-uncrowd
  outcome: not_reproduced
""")
rep("""  notes: Main reading (a), two-tailed paired t-tests with BH-FDR over all 21 pairs. Lines t(11) =
    1.60, d = 0.46, adjusted p = 0.178, not significant. Scrambled Cubes t(11) = 2.60, d = 0.75,
    adjusted p = 0.0471, the value the paper prints as 0.05 and treats as no uncrowding. Under the
    one-sided and six-test readings Scrambled Cubes is significant (0.015 to 0.030) and Lines is
    not (0.069 to 0.18).
  deviations:
  - The criterion says both that absence holds when the adjusted p is 0.05 or more and that an
    adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value, which the
    paper treats as not significant. 0.0471 falls between the two. Assumed here, as the reading
    the criterion best supports, that a value in the 0.045 to 0.05 band is the paper's printed 0.05
    and is judged as the paper judges it (not significant); read strictly, the claim would be
    not reproduced. The data show that the paper counted an adjusted p of 0.047 as not
    significant (finding).""","""  notes: Main reading (a), two-tailed paired t-tests with BH-FDR over all 21 pairs. Lines t(11) =
    1.60, d = 0.46, adjusted p = 0.178, not significant. Scrambled Cubes t(11) = 2.60, d = 0.75,
    adjusted p = 0.0471, below 0.05, so the paper's test finds the effect and absence does not
    hold. The statistic matches the paper's printed t and d exactly; the paper prints the adjusted
    p as 0.05 and treats it as no uncrowding. Under the one-sided and six-test readings Scrambled
    Cubes is significant too (0.015 to 0.030) and Lines is not (0.069 to 0.18). On log thresholds,
    a variant, Scrambled Cubes gives adjusted p 0.034. Whether the criterion's 0.045 to 0.05 band
    should count as no effect is asked of a reader (questions/morea-2025.yaml); under that reading
    the claim would be reproduced.
  deviations:
  - The criterion says that absence holds when the adjusted p is 0.05 or more, and that an
    adjusted p within 0.045 to 0.05 is reported as agreeing with the printed value. The second
    clause is taken as a rule for the report, not the decision, following the verifier's round-1
    reading and the protocol's rule that absence is judged on the paper's test as written; 0.0471
    is significant at alpha 0.05.""")
rep("""  deviations:
  - Reading (b) uses a Wald F from statsmodels' mixed model with the residual df of the balanced
    design (63), which is what Satterthwaite and Kenward-Roger give for complete balanced data
    with an observer intercept.""","""  deviations:
  - Reading (b) uses a Wald F from statsmodels' mixed model, which gives no Satterthwaite or
    Kenward-Roger df; the denominator df is computed from the data (80 observations less the
    rank of the observer and ISI design, 63), which is what both give for a within-observer
    effect when every observer has every level, as here. On such complete data readings (a) and
    (b) are one test (F differs by 2e-5), so the claims file's open choice of model does not
    arise on these data; no model tried gives the paper's 64 error df.""")
rep("""near the printed F and p (finding).
  deviations:""","""near the printed F and p (finding).
    On log thresholds, a variant, F(7, 63) = 5.36, partial eta squared 0.373.
  deviations:""")
rep("""    and by -0.064, -0.073 and -0.003 at 260, 600 and 1,000 ms. Reading (c) needs an unflanked
    vernier, which EXP3.csv does not hold, and was not run.""","""    and by -0.064, -0.073 and -0.003 at 260, 600 and 1,000 ms: no advantage at all, so the pattern
    also holds under a stricter reading than the criterion's (no preview advantage at those ISIs).
    Reading (c) needs an unflanked vernier, which EXP3.csv does not hold, and was not run.""")
rep("""    Lines (1.1684). Reading (c) needs an unflanked vernier, which EXP4.csv does not hold, and was
    not run.""","""    Lines (1.1684), a gap of 0.004 between two single deterministic simulated trials, so the
    ordering is what the deposited simulation gives but is fragile. Reading (c) needs an unflanked
    vernier, which EXP4.csv does not hold, and was not run.""")
rep("""    this contrast, while the other three Experiment 2 contrasts match the data to the printed
    precision (finding).""","""    this contrast, ten times the data's t, and its d is its t divided by the square root of 10
    (0.512), so the printed d was computed from the printed t; the other three Experiment 2
    contrasts match the data to the printed precision (finding).""")
rep("""    deposited data give t = 0.16, d = 0.05 with the same test, which reproduces the other three
    Experiment 2 contrasts to the printed precision. The conclusion (no effect) is unchanged.""","""    deposited data give t = 0.16, d = 0.05 with the same test, which reproduces the other three
    Experiment 2 contrasts to the printed precision. The printed d equals 1.62 divided by the
    square root of 10, so it follows the printed t. The conclusion (no effect) is unchanged.""")
rep("""  statement: The General methods say model evidence generally sums the contrast from 20 to 100 ms
    after vernier onset. The deposited PreviewSims.py sums six 20 ms steps from a start set per
    condition (for example 60 to 160 ms after onset for the 160 ms conditions), and for the
    postview conditions the window ends before the postview flankers appear, so the model cannot
    show a postview effect; the deposited model evidence matches the code.
  notebook: reproduce_morea_2025.ipynb
  output: sanity""","""  statement: The General methods say model evidence generally sums the contrast from 20 to 100 ms
    after vernier onset. The deposited PreviewSims.py sums six 20 ms steps, 20 to 120 ms after
    vernier onset in 21 of its 24 conditions and 60 to 160 ms in the three 160 ms conditions of
    Experiment 1, and for the postview conditions the window (40 to 140 ms) ends before the
    postview flankers appear at 160 ms, so the model cannot show a postview effect; the deposited
    model evidence matches the code.
  notebook: reproduce_morea_2025.ipynb
  output: finding-evidence-windows""")
open(p,'w').write(s)
E
python $TMPDIR/rec.py && git diff --stat
```

```
attempts/morea-2025-01.yaml                   |  64 +++++-----
 entries/morea-2025/README.md                  |   9 +-
 entries/morea-2025/preview.py                 |  44 ++++++-
 entries/morea-2025/reproduce_morea_2025.ipynb | 164 ++++++++++++++++++++++----
 4 files changed, 225 insertions(+), 56 deletions(-)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec2.py <<'E'
p='attempts/morea-2025-01.yaml'; s=open(p).read()
a="""    4 pixels. One simulated trial per condition."""
assert s.count(a)==1
s=s.replace(a,"""    4 pixels. One simulated trial per condition. PreviewSims.py scales the GIFs of every layer by
    one value, the largest spike count over the sequence and all layers (`maxBoundary`, line 517,
    printed in the notebook), so the Layer 0 and Layer 1 activities are on one scale.""")
s=s.rstrip("\n")+"\n"+open(__import__('os').environ['TMPDIR']+'/ver.yaml').read()
open(p,'w').write(s)
E
cat > $TMPDIR/ver.yaml <<'E'
verifications:
- date: '2026-12-21'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module preview.py and the claims file, with the paper's full text. The verifier checked the
    archive's file list and versions through the OSF API, tested the helper's statistics against
    statsmodels on synthetic data, and derived the Satterthwaite contrast by hand. It had no attempt
    record, so its counts come from the claims file. Its report is
    transcripts/morea-2025/verifier-1-report.md. Points not tied to one claim, and the response to
    each - the log-threshold variant of header (T) was not run (problem 9; a section now runs the
    ANOVAs, the contrasts of Experiments 1 and 2, the vernier-alone tests, the Experiment 3 paired
    tests and Table 1 on log10 thresholds, and every conclusion about significance is the same, while
    only arcsec gives the paper's printed values); Experiment 1 thresholds above the 1,600 arcsec cap
    (problem 12, no change, already a finding); the GIF intensity scaling, the evidence windows and
    the origin of F(7, 64) could not be checked (a new cell prints, per condition, the vernier onset
    from ShapeList, the window the code sets and its source lines, and the GIF-scaling lines of
    PreviewSims.py, which show one scale for all layers; the deposited files hold no analysis
    script, so the origin of F(7, 64) stays a question for the paper's authors).
  results:
  - claim: exp1-crowding-160ms
    agrees: true
    outcome: reproduced
    reason: 'Cell 11: t = -8.22, -3.96, -4.59 and d = 2.20, 1.06, 1.23. Bonferroni p is 2.5e-6, 0.0024
      and 0.00076 for the 3-test family, and below the printed bounds for the 6-test family too.'
    response: No change.
  - claim: exp1-interaction
    agrees: true
    outcome: reproduced
    reason: 'Cell 13: F(2, 26) = 11.98, partial eta squared = 0.479, uncorrected p = 2.1e-4. The
      Greenhouse-Geisser variant gives p = 0.0012, but the uncorrected test is the main reading.'
    response: No change.
  - claim: exp1-uncrowding-160ms
    agrees: true
    outcome: reproduced
    reason: 'Cell 16, reading (P)(b) with the 15-pair family: Lines vs Cubes t(51.8) = 4.81, p = 2e-4,
      d = 1.29. Lines vs Rectangles t = 4.02, p = 0.0028, d = 1.08. Cubes vs Rectangles p = 1.'
    response: No change.
  - claim: exp1-crowding-20ms
    agrees: true
    outcome: partially_reproduced
    reason: 'Cell 18: all adjusted p < 0.001 and Lines d = 2.59 matches. The Rectangles and Cubes d
      values (2.80 and 2.35) fall outside tolerance of the printed 2.34 and 2.80. The data values are
      exactly the paper''s values with the two labels swapped, so this looks like a labelling error in
      the paper. (Problem 4, not affecting a conclusion) The notebook shows this; under the criterion
      the result is partial.'
    response: No change; the exchange is already a finding.
  - claim: exp1-no-difference-20ms
    agrees: true
    outcome: reproduced
    reason: 'Cell 20: all three adjusted p = 1 under (P)(b), and under every variant.'
    response: No change.
  - claim: exp1-duration-effect
    agrees: true
    outcome: reproduced
    reason: 'Cell 22: Cubes t(37.2) = 5.95 (d = 1.59) and Rectangles t = 5.86 (d = 1.57), adjusted p
      ~1e-5. Lines t = 0.40, p = 1.'
    response: No change.
  - claim: exp1-model
    agrees: true
    outcome: reproduced
    reason: 'Cell 24: from 20 to 160 ms, Rectangles go 1.72 to 3.13 and Cubes 1.75 to 3.15; Lines go
      1.74 to 2.00. All three conditions hold. (Not checked) The evidence windows against "generally
      20-100 ms after vernier onset" were taken from the regex in code_windows and from deposited =
      recomputed; printing the raw templateTime1 lines per condition would let the windows be audited
      directly.'
    response: Added a cell (tag finding-evidence-windows) that prints, for each of the 24 conditions,
      the vernier onset read from ShapeList, the window the code sets, the window counted from onset,
      and the templateTime1 and templateTime2 source lines. The windows run 20 to 120 ms after onset
      in 21 conditions and 60 to 160 ms in the three 160 ms conditions; the code_mismatch finding now
      says so and points at that cell. Outcome unchanged.
  - claim: exp1-model-segmentation
    agrees: true
    outcome: reproduced
    reason: 'Cell 26: at 160 ms, 0.988 of Cubes flanker activity is in Layer 1 and the vernier share in
      Layer 1 is 0.000. Lines flanker share in Layer 1 is 0.000. The result is the same at 0, 2 and 4 px
      dilation. (Not checked) Whether Layer 0 and Layer 1 GIFs share one scale (the "run''s maximum")
      or are each normalised separately; printing the GIF-writing lines of PreviewSims.py would settle
      it. The fractions (0.988 vs 0.000) make a reversal unlikely.'
    response: The new cell prints the GIF-writing lines of PreviewSims.py. Every layer's GIF is scaled by
      one value, maxBoundary, the largest spike count over the sequence and all layers (line 517), so
      the layers share one scale. Notes updated; outcome unchanged.
  - claim: exp2-crowding-20ms
    agrees: true
    outcome: reproduced
    reason: 'Cell 30: d = 3.84 and 3.16 (printed 3.83 and 3.15); p < 0.001 under both Bonferroni
      families.'
    response: No change.
  - claim: exp2-interaction
    agrees: true
    outcome: partially_reproduced
    reason: 'Cell 32: interaction F(2, 18) = 15.12 is outside 25.26 +/- 2.53. Partial eta squared =
      0.627 and p = 1.4e-4 meet the criterion. The printed F = 25.26 is exactly the design main effect
      (eta squared 0.737), so the paper appears to mix two effects. (Problem 1, affecting a conclusion)
      The partial outcome comes from this inconsistency in the paper, not from the data. The claims file
      takes the paper''s text as written, which is defensible, but it does not flag the inconsistency.'
    response: Added a question for a reader (questions/morea-2025.yaml) on whether the claims file
      should mark the expected F as inconsistent with the expected partial eta squared, or say which
      decides. The claim is tested as the file has it; outcome unchanged.
  - claim: exp2-cubes-preview-uncrowding
    agrees: true
    outcome: reproduced
    reason: 'Cell 34, reading (b): t(35.9) = 7.44, d = 2.35, adjusted p = 1.4e-7. (Problem 8, not
      affecting a conclusion) None of the 4 Experiment 2 mixed-model fits converged. The function also
      borrows reading (b)''s degrees of freedom, so (a) is not an independent check of the printed df.
      Reading (b) carries the outcomes.'
    response: No change; the deviation already says the fits did not converge, that reading (a) takes
      the df of reading (b), and that the outcome rests on reading (b).
  - claim: exp2-lines-preview-no-effect
    agrees: true
    outcome: reproduced
    reason: 'Cell 36: adjusted p = 1. The data give t = 0.162 and d = 0.05, against the printed 1.62 and
      0.51; the absence holds either way. (Problem 5, not affecting a conclusion) t = 0.16 against the
      printed 1.62 is a tenfold gap. The printed d = 0.51 equals 1.62/sqrt(10), so the paper''s d was
      computed from the wrong t. The notebook does not flag this explicitly.'
    response: The cell now prints 1.62/sqrt(10) = 0.512 and the ratio of the printed to the data's t
      (10.0); the conclusion, the notes and the finding say the printed d follows the printed t.
  - claim: exp2-postview-no-effect
    agrees: true
    outcome: reproduced
    reason: 'Cell 38: t = -0.37 and -1.09 (as printed), adjusted p = 1.'
    response: No change.
  - claim: exp2-preview-comparable-to-160ms
    agrees: true
    outcome: reproduced
    reason: 'Cell 40: mean relative reductions are 0.586 and 0.606 (ratio 1.04); Welch p = 0.85. Both
      measures are the claims file''s own choices, as it states.'
    response: No change.
  - claim: exp2-model
    agrees: true
    outcome: reproduced
    reason: 'Cell 42: preview advantage is +0.90 for Cubes and -0.04 for Lines; both postview advantages
      are 0. (Problem 6, not affecting a conclusion) The postview evidence equals the 20 ms baseline by
      construction. The evidence window (40-140 ms) ends before the postview flankers appear at 160 ms,
      so "no postview advantage" is guaranteed by the window and does not test the model.'
    response: No change; the notes, the conclusion and the code_mismatch finding already say this, and
      the new window audit prints the postview windows.
  - claim: exp3-isi-effect
    agrees: true
    outcome: partially_reproduced
    reason: 'Cell 46: F(7, 63) = 5.69 and eta squared = 0.387 are outside 4.03 +/- 0.40 and 0.31 +/-
      0.031. p = 4e-5 is within the 0.0015 bound. Readings (a) and (b) give the same result. (Problem 3,
      affecting a conclusion) The claims file''s readings (a) and (b) are identical on complete, balanced
      data. The helper also hard-codes df2 = (n-1)k rather than estimating it. So the open model
      question behind F(7, 64) was in effect run under one reading only. The notebook''s exploratory
      between-subjects ANOVA (F(7, 72) = 3.93, eta squared 0.277) comes closer to the printed values,
      but it is not a reading in the claims file. Nothing tried yields 64 error degrees of freedom.'
    response: The helper now computes the mixed model's denominator df from the data (observations less
      the rank of the observer and ISI design) and checks that every observer has every level; the cell
      prints both and the difference between the two readings' F (2e-5). The conclusion and the
      deviation now say that the two readings are one test on these data, so the claims file's open
      choice does not arise here, and that no model tried gives 64 error df. The between-subjects ANOVA
      stays a variant outside the claims file. Outcome unchanged.
  - claim: exp3-preview-up-to-1000ms
    agrees: true
    outcome: reproduced
    reason: 'Cell 48, reading (b), paired tests: t = 2.56, 6.82, 2.33, 2.00, 3.76, 1.36, 0.28 and FDR p =
      0.036, 3e-4, 0.039, 0.054, 0.008, 0.12, 0.39 match the printed values. The significance pattern
      matches and d = 2.16 and 1.19 are within tolerance. Reading (a) fails. (Problem 7, not affecting a
      conclusion) The paper''s "t(64)" contrasts are in fact paired t-tests with df 9 (reading (b)
      matches every value). This is a labelling error in the paper.'
    response: No change; this is already a finding.
  - claim: exp3-model
    agrees: true
    outcome: reproduced
    reason: 'Cell 50: r = -0.798 with 8 points and -0.829 with 7, both within tolerance. The model
      advantage is 0.80 at 20 ms and 0.90 at 120 ms, and <= 0 at 260, 600 and 1,000 ms. (Problem 10,
      not affecting a conclusion) "Does not exceed it by more than the 120 ms advantage" is lax: the
      paper says there is no advantage at 260-1,000 ms. The observed advantages are <= 0, so the outcome
      holds under a stricter reading too.'
    response: The conclusion and the notes now say that the advantages at 260, 600 and 1,000 ms are at or
      below zero, so the pattern holds under the stricter reading too. Outcome unchanged.
  - claim: exp4-flanker-effect
    agrees: true
    outcome: reproduced
    reason: 'Cell 54: F(6, 66) = 11.33, eta squared = 0.507, p = 1e-8.'
    response: No change.
  - claim: exp4-cubes-rectangles-uncrowd
    agrees: true
    outcome: reproduced
    reason: 'Cell 57: t = 6.43 (d = 1.86) and t = 11.46 (d = 3.31); FDR p < 0.001 under all four
      readings.'
    response: No change.
  - claim: exp4-gestalt-uncrowd
    agrees: true
    outcome: reproduced
    reason: 'Cell 59: t = 3.46 (d = 1.00) and t = 3.11 (d = 0.90); FDR p <= 0.023 under all readings.'
    response: No change.
  - claim: exp4-scrambled-lines-no-uncrowd
    agrees: false
    outcome: not_reproduced
    reason: 'Cell 61: under the main reading (a), Scrambled has FDR p = 0.0471 < 0.05, and p < 0.05 under
      readings (b)-(d) too. The criterion says absence holds only at p >= 0.05. The statistic matches
      the printed t = 2.60, p = 0.05 exactly, so it is the paper''s inference that fails, not the data.
      Lines is not significant (p = 0.18). (Problem 2, affecting a conclusion) The clause "an adjusted p
      within 0.045 to 0.05 is reported as agreeing with the printed value" can be read as counting 0.047
      as not significant. That conflicts with "absence holds when adjusted p is 0.05 or more". I applied
      the strict rule. Under the lenient reading the outcome would be reproduced.'
    response: Changed the outcome to not_reproduced and removed the assumption. The strict rule is the
      one the criterion states for the decision, and the protocol judges a claim of absence on the
      paper's test as written; the band clause is read as a rule for reporting agreement with the
      printed value. The conclusion, the notes, the deviation, the summary and the README are revised,
      and the conflict between the two clauses is asked of a reader in questions/morea-2025.yaml. On log
      thresholds, a variant, Scrambled Cubes also gives adjusted p 0.034.
  - claim: exp4-table1-pairwise
    agrees: true
    outcome: reproduced
    reason: 'Cell 63: 20 of 21 pairs fall on the same side of 0.05 as Table 1; the one off is Scrambled,
      for the reason above. Both Triangles pairs match, and all 21 |t| values are within 10%.'
    response: No change.
  - claim: exp4-model
    agrees: true
    outcome: reproduced
    reason: 'Cell 65: r = -0.745 with 7 points and -0.807 with 6, both within +/-0.081. Central-Rectangle
      evidence (1.1641) is below Lines (1.1684). (Problem 11, not affecting a conclusion) Central-Rectangle
      sits below Lines by only 0.004, from a single deterministic simulated trial (numTrials = 1,
      segmentation-location SD 0). This is consistent with the paper''s "fixed location" but fragile.'
    response: The conclusion and the notes now say the ordering rests on a gap of 0.004 between two
      single deterministic simulated trials and is fragile. Outcome unchanged.
E
python $TMPDIR/rec2.py && python -c "import yaml;d=yaml.safe_load(open('attempts/morea-2025-01.yaml'));print(len(d['outcomes']),len(d['verifications'][0]['results']))"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml;d=yaml.safe_load(open('attempts/morea-2025-01.yaml'));print(len(d['outcomes']),len(d['verifications'][0]['results']))
                  ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 226,232p attempts/morea-2025-01.yaml
```

```
measured: -0.798
  notes: Pearson r between deposited model evidence and mean threshold is -0.798 over the eight
    conditions (reading (a)) and -0.829 over the seven ISIs (reading (b)), both within -0.83 plus or
    minus 0.083. Model evidence exceeds the baseline (1.755) by 0.796 at 20 ms and 0.899 at 120 ms,
    and by -0.064, -0.073 and -0.003 at 260, 600 and 1,000 ms: no advantage at all, so the pattern
    also holds under a stricter reading than the criterion's (no preview advantage at those ISIs).
    Reading (c) needs an unflanked vernier, which EXP3.csv does not hold, and was not run.
```

**Agent calls Bash**

```bash
sed -i '230s/1,000 ms: no advantage at all, so/1,000 ms, no advantage at all, so/' attempts/morea-2025-01.yaml && python -c "import yaml;d=yaml.safe_load(open('attempts/morea-2025-01.yaml'));print(len(d['outcomes']),len(d['verifications'][0]['results']))"; grep -n ": " attempts/morea-2025-01.yaml | grep -v "^[0-9]*: *[-a-z_]*: \|^[0-9]*:  *- [a-z_]*: " | grep -v "'" | head
```

```
24 24
4:- archive: osf
24:- claim: exp1-crowding-160ms
39:- claim: exp1-interaction
47:- claim: exp1-uncrowding-160ms
61:- claim: exp1-crowding-20ms
73:- claim: exp1-no-difference-20ms
81:- claim: exp1-duration-effect
89:- claim: exp1-model
103:- claim: exp1-model-segmentation
121:- claim: exp2-crowding-20ms
```

**Agent calls Bash**

```bash
grep -n "—\|rather" attempts/morea-2025-01.yaml questions/morea-2025.yaml entries/morea-2025/README.md entries/morea-2025/preview.py entries/morea-2025/reproduce_morea_2025.ipynb | head; cd entries/morea-2025 && date -u && python ../../tools/entry.py all . 2>&1 | tail -4; cd ../.. && python tools/entry.py check entries/morea-2025 2>&1 | tail -5
```

```
attempts/morea-2025-01.yaml:537:      data. The helper also hard-codes df2 = (n-1)k rather than estimating it. So the open model
Mon Dec 21 09:03:40 UTC 2026
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-morea-2025 in executed/morea-2025/.venv/share/jupyter/kernels/registry-morea-2025
0 error(s)
pass  reproduce_morea_2025.ipynb  (16 s)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
0 error(s)
```

**Agent calls Bash**

```bash
sed -i '537s/rather than estimating it/instead of estimating it/' attempts/morea-2025-01.yaml; ls tools; python tools/entry.py --help 2>&1 | head -20
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/morea-2025 2>&1 | tail -1; git status --short
```

```
0 error(s)
 M attempts/morea-2025-01.yaml
 M entries/morea-2025/README.md
 M entries/morea-2025/preview.py
 M entries/morea-2025/reproduce_morea_2025.ipynb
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
?? questions/morea-2025.yaml
?? scripts
```

**Agent**

I've worked through the round-1 report. One outcome changed. The entry re-ran cleanly with `python tools/entry.py all entries/morea-2025` (16 s, 0 errors), and the check passes on the entry, the attempt record and the new questions file. Nothing is committed.

**Outcome changed**
- **exp4-scrambled-lines-no-uncrowd**: from reproduced (assumed) to **not_reproduced**, as the verifier gave it. The criterion says "no effect" holds only when the adjusted p is 0.05 or more. Scrambled Cubes gives 0.0471, so the paper's own test finds an effect. The data match the paper's printed t = 2.60 and d = 0.75 exactly. The issue is that the paper calls 0.047 not significant.
- I read the criterion's "0.045 to 0.05" clause as a rule for reporting the value, not for deciding the outcome. I removed `assumed`, revised the conclusion, notes, deviation, summary and README, and asked a reader about the conflict between the two clauses.

**Added or corrected, by verifier point**
- **Log thresholds (point 9):** a new notebook section reruns the main tests on log thresholds:
  - the four ANOVAs;
  - the Experiment 1 and 2 contrasts;
  - the tests against the vernier alone;
  - the Experiment 3 tests;
  - Table 1.

  Every conclusion about significance stays the same. Only the arcsec values match the paper's printed numbers, so the paper used arcsec.
- **exp3-isi-effect (point 3):** the helper now works out the mixed model's degrees of freedom from the data instead of fixing them in the code. The notebook shows the claims file's two readings are the same test on these data: their F values differ by 0.00002. No model I tried gives the paper's 64 error degrees of freedom. The outcome stays partially reproduced.
- **exp2-interaction (point 1):** I added a reader question about the paper's printed F and partial eta squared, which cannot both be true. The outcome stays partially reproduced.
- **exp2-lines-preview-no-effect (point 5):** the notebook now prints 1.62/√10 = 0.512, so the paper's d was computed from its own wrong t. The conclusion, notes and finding say so.
- **What the verifier could not check:** a new cell prints, for each of the 24 simulated conditions, when the vernier appears, the time window the model code sums, and the code lines that set it. It also prints the lines that scale the model's layer images.
  - Every layer's image is scaled by one shared maximum, so the segmentation fractions compare like with like.
  - The windows run 20 to 120 ms after the vernier appears, except in the three 160 ms conditions, where they run 60 to 160 ms. The paper says "generally 20 to 100 ms". The code_mismatch finding now says this and points at the new cell.
- **exp3-model (point 10) and exp4-model (point 11):** the notes and conclusions now say the model shows no advantage at all at the longer gaps (260, 600 and 1,000 ms). They also say the Central-Rectangle below Lines ordering in Experiment 4 rests on a 0.004 gap between two single noise-free simulated trials.
- **Record:** round 1 is recorded under `verifications`, with the verifier's reasons in its own words and my response for each of the 24 claims. Points not tied to one claim are covered in `reviewed`. The new file is `questions/morea-2025.yaml`.

**Not done, and why**
- **Points 4, 6, 7, 8 and 12:** no change. The notebook and record already said what the verifier described.
- **Where the paper's F(7, 64) comes from:** still open. The deposited files hold no analysis script, so it stays a question for the paper's authors.
- **No finding is rated critical,** so there were no severity reviews to record. This was round 1, so nothing was written under `proposed`.

## End of run

51 turns, 7 minutes, $2.86 at API prices, result: success.
