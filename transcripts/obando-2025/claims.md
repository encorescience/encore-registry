# obando-2025 · claims · run 50695932276

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
cd  cat claims/fouke-2025.yaml; cat papers/datasets/obando-2025.yaml; wc -c paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^#\|github\|osf.io\|Supplementary\|SI Appendix" paper/*.txt | head -100; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and SI Appendix are all present. Reading the main text now.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 27,
 "limit": 210
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 237,
 "limit": 670
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 907,
 "limit": 660
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2416720122.txt",
 "offset": 1566,
 "limit": 1310
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and SI Appendix are present. The paper's code is on the same OSF project as the data. Checking how other claims files handled that.

**Agent calls Bash**

```bash
cd  grep -l "archive: osf" claims/*.yaml | head; grep -n -i "code" $(grep -l "archive: osf" claims/*.yaml | head -5) | grep -i "osf\|not read\|dataset" | head -20; cat tools/claims_check.py | head -60
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -ln "osf" claims/*.yaml | head; grep -n -i "osf" docs/archives.md | head -20; ls schemas/; python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"
```

```
claims/chen-2018.yaml
claims/elliott-2026.yaml
claims/garud-2026.yaml
claims/randi-2023.yaml
claims/richardson-2018.yaml
claims/watters-2026.yaml
claims/xiao-2024.yaml
claims/zaimi-2018.yaml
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
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1)); print([k for k in d['properties']])"; head -30 claims/elliott-2026.yaml; head -30 claims/garud-2026.yaml
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.osf.io/v2/nodes/w46ev/ | python -c "import json,sys;d=json.load(sys.stdin)['data'];a=d['attributes'];print(a['title']);print(a['description']);print(a['date_modified'])"; curl -s https://api.osf.io/v2/nodes/w46ev/children/ | python -c "import json,sys;d=json.load(sys.stdin);[print(x['id'],x['attributes']['title'],x['attributes']['description']) for x in d['data']]"; curl -s https://api.osf.io/v2/nodes/w46ev/files/ | python -c "import json,sys;d=json.load(sys.stdin);[print(x['attributes']['name'],x['attributes']['provider']) for x in d['data']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 20 -o /dev/null -w "%{http_code}\n" https://api.osf.io/v2/nodes/w46ev/; curl -s -m 20 https://api.osf.io/v2/nodes/w46ev/ | head -c 300
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -rl "w46ev" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v "^./transcripts" | head
```

```
./targets/osf.json
./papers/triage.yaml
./papers/datasets/obando-2025.yaml
./papers/match/osf-w46ev.yaml
./papers/manifest.yaml
```

**Agent calls Bash**

```bash
cd  cat papers/match/osf-w46ev.yaml; python -c "
import json;d=json.load(open('targets/osf.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'w46ev' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])"
```

```
# Whether each paper OSF:w46ev names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: w46ev
date: '2026-12-20'
papers:
- doi: 10.1073/pnas.2416720122
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OSF:w46ev and no other dataset.
{
 "id": "w46ev",
 "name": "Learning expectations shape cognitive control allocation (2025)",
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B2 -A6 -i "simulat\|model only\|no data" claims/*.yaml | grep -i "data:\|inferred\|criterion" | head -20; grep -n -i "model\b.*claim\|simulation" docs/protocol.md | head
```

```
claims/aksenov-2026.yaml-153-  criterion: Method from the Methods (Rolling window correlation analysis; Surrogate testing
claims/alonso-2020.yaml:100:  criterion: Model 4?6W66 simulated at 16 temperatures from 10 to 25 degrees C (1 degree
claims/alonso-2020.yaml-195-  criterion: The supplement's legend is not in the text read. For each of the 36 models, the
claims/alonso-2020.yaml:208:  criterion: Model G7P2WE, LP cell, 101 temperatures from 10 to 25 degrees C, each simulated
claims/andrews-2024.yaml-174-  data: elsewhere
claims/andrews-2024.yaml:177:  criterion: Run Simulation/simulation.py as published (NEST 3.4, NESTML, 1000 granule and 12
claims/athalye-2023.yaml:1013:  criterion: Simulation as in Methods, Optimal feedback control model and simulation. Per session,
claims/athalye-2023.yaml:1095:  criterion: On the simulations of fig6c and fig6d, commands discretized and tuples of 15 or more
claims/athalye-2023.yaml-1142-  - fig6g-ofc-uses-distinct-patterns, added the Table S2 statistics for the decoder-null comparison's own No Dynamics Model against shuffle (Figure 6H, z = 0.611 and 0.449), and the criterion now requires that absence too and the per-session Mann-Whitney absences of the legends.
claims/athalye-2023.yaml-1144-  - figs1d-command-subtrajectories-differ, the criterion now says why the Statistics Summary's "behavior-preserving shuffle" for Figures S1D and S1E is not used (that shuffle leaves commands unchanged); the Methods and the legend give subsampling of the matched pool.
claims/belal-2026.yaml-359-  data: elsewhere
claims/belal-2026.yaml:362:  criterion: Rerun or read the Figure 4 simulations named in the figure map (control, fast GABA,
claims/belal-2026.yaml-375-  data: elsewhere
claims/belal-2026.yaml:383:  criterion: From the Figure 4d simulations with M1 modulation, the window is the span of Delta t
claims/belal-2026.yaml-393-  data: elsewhere
claims/belal-2026.yaml:405:  criterion: Zero tolerance because the simulation is deterministic and t
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 90,110p claims/alonso-2020.yaml; sed -n 170,180p claims/andrews-2024.yaml; sed -n 355,362p claims/belal-2026.yaml
```

```
frequency of all three cells increases with a Q10 near 2, while each cell's duty cycle and
    the phases of burst onsets and offsets stay approximately constant.
  source: Figure 1B and 1C; Results, Duty cycle and phase maintenance in model pyloric networks,
    paragraph 4
  quote: While the burst frequency increases with Q10 » 2, the duty cycle of the cells, and the
    phases of the onsets/offsets of activity, remain approximately constant.
  expected:
  - quantity: Q10 of burst frequency, model 4?6W66, 10 to 25 degrees C
    value: 2.0
    tolerance: 0.2
  criterion: Model 4?6W66 simulated at 16 temperatures from 10 to 25 degrees C (1 degree
    apart), with averages over 30 s (Figure 1 legend). The paper does not say how Q10 is
    computed. The readings are (a) exp(10 times the slope) of a least-squares fit of ln
    frequency on temperature; (b) (f25 / f10) to the power 10/15; (c) f20 / f10. Nor does it
    give a bound for "approximately constant". The readings are (i) every cell's mean duty
    cycle and every onset and offset phase stays within 0.1 of a cycle over the 16
    temperatures (a standard choice); (ii) each stays within 20% of its 10 degree value (a
    standard choice; the Methods' 0.2 bound on std over mean of duty cycle, Finding
    parameters, paragraph 2, is a burst-to-burst stability test within one temperature and
    does not bound change across temperatures). Reproduced when the frequency Q10 is within tolerance under one reading and
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,250p tools/claims_check.py
```

```
return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
        m, e = f"{float(m):g}", str(int(e))
        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
        if m == "1":
            out.add(f"10{e}")
    if 0 < abs(v) < 0.001:
        plain = f"{v:.12f}".rstrip("0")
        out |= {plain, plain.lstrip("0")}
    return {f.lower() for f in out}


def check(claims_path: Path, paper_paths: list[Path]) -> int:
    doc = yaml.safe_load(claims_path.read_text())
[... 33 more lines not kept]
```

**Agent**

I've read the whole text (main, Methods, SI Appendix). Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/obando-2025.yaml",
 "content": "# Claims for Masís Obando, Musslick & Cohen (2025), \"Learning expectations shape cognitive control\n# allocation\", PNAS 122, doi:10.1073/pnas.2416720122, tested on OSF:w46ev (relation primary).\n#\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did\n# not open the dataset's data or files. Its title and description were read from the registry's\n# target record (targets/osf.json); that record also lists file paths, of which the first few\n# (rawdata/*.json) were printed while the title was read. No file was opened.\n#\n# Text read: the version of record as served by Europe PMC (PMC12595486, open access JATS,\n# paper/10.1073-pnas.2416720122.txt), with the Significance statement, main text, figure legends,\n# Materials and Methods and Data Availability, and the SI Appendix (pnas.2416720122.sapp.pdf, its\n# text extracted with PyMuPDF; the PDF itself is not stored), which holds the supplementary\n# Methods, the Supplemental Discussion, Tables S1 to S13 and Figs. S1 to S21. No figure was read\n# from a PDF; the main figures and the SI figures are known from their legends and the text.\n#\n# Code read: none. Data Availability says \"Data and code are available at https://osf.io/w46ev/\",\n# the same OSF project as the dataset, so the code is among the dataset's files, which this run\n# was told not to open; the OSF API was also not reachable from the run. No method detail below is\n# settled by code. The SI names the software: Python, HDDM with the HDDM-LAN(nn) extension for the\n# DDM regressions (including linearly collapsing bound models), and pymer4 for the linear mixed\n# effects regressions. The LDDM is described fully in ref. 10 of the paper (Masís et al., eLife 12,\n# e64978, 2023), which the Methods defer to.\n#\n# Data the paper used (Methods, Study; SI Methods, Study; SI Figs. S1 to S5):\n# - 197 participants recorded online on Prolific; after engagement exclusions (fewer than 30 of 50\n#   signal detection trials, 25 participants; or fewer than 300 of 400 test trials, 13 more), 159\n#   remain, 58, 50 and 51 in the 5, 10 and 15% coherence conditions of Block 1. The SI figures of\n#   raw data (Figs. S3, S4, S6, S21) give n = 195, with 56, 63 and 76 per condition.\n# - Per participant, in order. Gender and age questions. A baseline signal detection task of 50\n#   trials (respond with X as soon as a dot stimulus appears; 500 ms limit, \"Respond Faster\"),\n#   used to measure non-decision time t0 (mean over trials 310 ms). Then 10 learning trials at 100%\n#   coherence with the answer shown, 10 to 20 practice trials until 70% correct, and Block 1, 200\n#   trials of random dot motion at 5, 10 or 15% coherence (randomly assigned), with 3 short breaks.\n#   Then, for \"Phase 2\", 10 learning and 10 to 20 practice trials again, and Block 2, 200 trials at\n#   0% coherence for everyone, with motion on the orthogonal axis. Motion axis (vertical or\n#   horizontal) was randomly assigned in Block 1 and switched in Block 2; responses used A/D or W/S,\n#   orthogonal to the motion. Each trial is 600 ms fixation, dots for up to 2500 ms while a response\n#   can be made, then 700 ms feedback (\"Correct\", \"Incorrect\", or \"Too Slow\" with no response).\n#   After the task, two survey questions on perceived improvement and a comment box.\n# - Measured per trial: the response, whether it was correct, reaction time; decision time is\n#   reaction time minus t0 (310 ms, the mean over participants, SI Methods).\n# - A pilot study (n = 594) over coherences 0, 2.5, 5, 10, 15 and 30%, 200 trials, with a\n#   confidence judgment every 8 to 12 trials and the same end survey (SI Fig. S2). Whether the\n#   dataset holds it is the author's to find.\n# - The model results (Figs. 2, 3C and 3D, 4A and 4B, SI Figs. S16 to S21) are simulations of the\n#   EVCL-LDDM with the parameters of Tables S8 to S10; they use no data except where they are\n#   compared with the Block 2 decision times.\n#\n# Method details fixed here from the paper:\n# - DDM regressions (Methods, DDM regressions; SI Table S12 priors; SI Table S13 terms). Block 1 is\n#   fit with a linearly collapsing bound DDM (\"initial threshold\" and \"angle of collapse\"), with\n#   drift rate ~ 1 + trial + (1 + trial | participant) and threshold ~ 1 + trial + (1 + trial |\n#   participant) (Eqs. 12, 13). Participant intercepts and slopes of drift are \"starting drift rate\"\n#   and \"change in drift rate\"; \"inferred final threshold\" is the participant's Block 1 initial\n#   threshold estimate after 200 trials from intercept and slope. Block 2, its first 25 trials, is\n#   fit with a standard DDM, threshold ~ 1 + starting drift rate * change in drift rate + inferred\n#   final threshold + (1 | participant) (Eq. 14). Decision times (RT minus 310 ms), not reaction\n#   times, are fit. Shaded posterior intervals in the SI are 89% high-density intervals.\n# - Linear mixed effects regressions (Eqs. 15 to 17), fit with pymer4: log DT ~ 1 + starting drift\n#   rate * change in drift rate + inferred final threshold + (1 | participant) on the first 25 trials\n#   of Block 2; outcome and DT ~ 1 + trial * coherence + (1 | participant) on Block 1.\n#\n# Details the paper leaves open, with the readings named (each criterion says which apply):\n# - O1, the scale of the trial covariate in Eqs. 12, 13, 16 and 17 (and so what \"after 200 trials\"\n#   means for the inferred final threshold). Readings, (a) trial / 200, (b) (trial - 1) / 199,\n#   (c) trial number 1 to 200, (d) trial / 100. The size of the Table S1 to S3 coefficients\n#   (trial effects of about 0.01 to 0.3) excludes reading (c) for those tables.\n# - O2, the coding of coherence in Eqs. 16 and 17. Readings, (a) a proportion (0.05, 0.10, 0.15);\n#   (b) percent (5, 10, 15).\n# - O3, the t0 subtracted to make decision time. Readings, (a) the group mean, 310 ms, as the SI\n#   Methods state for the DDM fits; (b) each participant's own mean signal detection time.\n# - O4, which trials enter the regressions. Readings, (a) every trial with a response within the\n#   2500 ms limit; (b) those and also no decision time at or below 0. Table S1 to S3 report 30852\n#   Block 1 observations and Table S6 3845 Block 2 observations, which check the reading.\n# - O5, whether Block 1 is fit once per coherence condition (as Table S11's per-condition DIC and\n#   Fig. S7's \"group fits\" by condition suggest) or once over all participants.\n# - O6, how a participant's estimate is taken from the posterior. Readings, (a) posterior mean;\n#   (b) posterior median.\n# - O7, the response coding of the Block 2 DDM (0% coherence has only a nominal correct\n#   direction). Readings, (a) accuracy coding against the nominal direction (HDDM's default);\n#   (b) stimulus coding by the key chosen.\n# - O8, the log in Eq. 15. Readings, (a) natural log (log() in the R formula pymer4 passes to\n#   lme4); (b) log base 10.\n# - Sampler settings (samples, burn-in, chains) are not given. A standard choice is used; it should\n#   not change the outcome but is recorded as a deviation.\n# - For the model (Methods, EVCL-LDDM; SI Tables S8 to S10): the response-to-stimulus interval in\n#   D_tot is not given (readings, 1.3 s, the 700 ms feedback and 600 ms fixation, or 0.7 s,\n#   feedback alone, each plus t0 = 0.31 s); the time constant of Eq. 6 is \"related to the learning\n#   rate\" without a formula (ref. 10 gives it); the grid of candidate thresholds is not given.\nschema_version: 2\npaper: doi:10.1073/pnas.2416720122\nclaims:\n- id: sample-exclusions\n  statement: Of 197 participants recorded, 25 completed fewer than 30 of 50 signal detection trials\n    and 13 more fewer than 300 of 400 test trials, leaving 159, of whom 58, 50 and 51 performed the\n    5, 10 and 15% coherence conditions of Block 1.\n  source: Methods, Participants; SI Methods, Participant exclusions; SI Fig. S5\n  quote: After basic engagement exclusions ( SI Appendix , Fig. S5 ), 159 participants remained.\n    Of these, 58, 50, and 51 performed the 5, 10, and 15% coherence conditions during Block 1 ...\n    We excluded participants who completed fewer than 30 out of 50 signal ... detection trials (25\n    participants), and/or participants who completed fewer than 300 out of 400 test trials (an\n    additional 13\n  expected:\n  - quantity: participants after exclusions\n    value: 159\n    tolerance: 0\n  - quantity: participants, 5% condition\n    value: 58\n    tolerance: 0\n  - quantity: participants, 10% condition\n    value: 50\n    tolerance: 0\n  - quantity: participants, 15% condition\n    value: 51\n    tolerance: 0\n  - quantity: participants excluded on signal detection trials\n    value: 25\n    tolerance: 0\n  - quantity: further participants excluded on test trials\n    value: 13\n    tolerance: 0\n  criterion: Zero tolerance because these are counts from a stated rule (SI Methods, Participant\n    exclusions). \"Completed\" is not defined. Readings, (a) a trial with a response (not timed out);\n    (b) a trial presented before the session ended. The 400 test trials are the 200 of Block 1 and\n    200 of Block 2 (SI Task instructions). Reproduced when, under one reading, the counts match.\n    The SI raw-data figures give 195 participants (56, 63, 76 by condition) where the Methods give\n    197; the count of participants in the dataset is reported, and the match is judged on the 159\n    and its split.\n- id: figs3-nondecision-time\n  statement: In the baseline signal detection task, response times are stable and similar across\n    participants, with a mean of 310 ms and median of 299 ms over all trials (mean of participant\n    means 309 ms, median of medians 296 ms) and a mean of 40 completed trials per participant.\n  source: SI Fig. S3 legend (d) and (f), and (c); SI Methods, Baseline signal detection task\n  quote: Aggregate distribution of signal detection time trials (mean = 310 ms, median = 299 ms)\n  expected:\n  - quantity: mean signal detection time over all trials\n    value: 310\n    tolerance: 31\n    unit: ms\n  - quantity: median signal detection time over all trials\n    value: 299\n    tolerance: 29.9\n    unit: ms\n  - quantity: mean of participant mean signal detection times\n    value: 309\n    tolerance: 30.9\n    unit: ms\n  - quantity: median of participant median signal detection times\n    value: 296\n    tolerance: 29.6\n    unit: ms\n  - quantity: mean completed signal detection trials per participant\n    value: 40\n    tolerance: 4\n    unit: trials\n  criterion: Over the participants Fig. S3 shows (n = 195, before exclusions), and over the 159\n    included as a variant. Trials with a response within the 500 ms limit (SI Methods).\n- id: table-s1-accuracy-learning\n  statement: In Block 1 accuracy rises more over trials at higher coherence (positive trial by\n    coherence interaction) and is higher at higher coherence, in a linear mixed effects regression\n    of outcome on trial and coherence with a random participant intercept.\n  source: Results, Learning Scales with Stimulus Difficulty, paragraph 1; Methods, Linear mixed\n    effects regressions, Eq. 16; SI Table S1\n  quote: Linear regressions (Eqs. 16 and 17 ) confirmed that average error rate and decision time\n    decreased over trials, indicative of learning, and that the degree of decrease corresponded to\n    stimulus difficulty\n  statistics:\n  - about: trial by coherence interaction\n    test: linear mixed effects regression\n    statistic: t = 2.774\n    p: 0.006\n    ci:\n      level: 0.95\n      low: 0.092\n      high: 0.535\n    n: 30852 trials from 159 participants\n  - about: coherence\n    test: linear mixed effects regression\n    statistic: t = 6.725\n    p: 0\n    ci:\n      level: 0.95\n      low: 1.04\n      high: 1.895\n    n: 30852 trials from 159 participants\n  expected:\n  - quantity: trial by coherence coefficient\n    value: 0.314\n    tolerance: 0.2215\n  - quantity: coherence coefficient\n    value: 1.468\n    tolerance: 0.4275\n  - quantity: trial coefficient\n    value: -0.014\n    tolerance: 0.0235\n  - quantity: intercept\n    value: 0.457\n    tolerance: 0.0455\n  - quantity: observations\n    value: 30852\n    tolerance: 0\n  criterion: Eq. 16, outcome ~ 1 + trial * coherence + (1 | participant), a Gaussian linear mixed\n    model (Table S1 reports a residual variance) fit with pymer4 (SI Software), p-values from its\n    Satterthwaite degrees of freedom. Tolerances are the half-widths of the Table S1 95% CIs; the\n    observation count has zero tolerance as a check of trial selection. The outcome is coded 1 for\n    correct, the only coding under which the table's signs agree with its title (a positive\n    intercept near 0.5 and accuracy rising with coherence). Trial scale O1 (a, b, d), coherence\n    coding O2 and trial selection O4 are open. Reproduced when the interaction and the coherence\n    effect are positive with p < 0.05 and, under one reading, the four coefficients are within\n    tolerance; partially reproduced when signs and significance hold but no reading puts the\n    coefficients within tolerance.\n- id: table-s2-decision-time-learning\n  statement: In Block 1 decision time decreases over trials, and decreases more at higher coherence\n    (negative trial by coherence interaction), with no main effect of coherence.\n  source: Results, Learning Scales with Stimulus Difficulty, paragraph 1; Methods, Linear mixed\n    effects regressions, Eq. 17; SI Table S2\n  quote: Linear regressions (Eqs. 16 and 17 ) confirmed that average error rate and decision time\n    decreased over trials, indicative of learning, and that the degree of decrease corresponded to\n    stimulus difficulty\n  statistics:\n  - about: trial\n    test: linear mixed effects regression\n    statistic: t = -4.067\n    p: 0\n    ci:\n      level: 0.95\n      low: -0.057\n      high: -0.02\n    n: 30852 trials from 159 participants\n  - about: trial by coherence interaction\n    test: linear mixed effects regression\n    statistic: t = -3.634\n    p: 0\n    ci:\n      level: 0.95\n      low: -0.495\n      high: -0.148\n    n: 30852 trials from 159 participants\n  expected:\n  - quantity: trial coefficient\n    value: -0.038\n    tolerance: 0.0185\n  - quantity: trial by coherence coefficient\n    value: -0.321\n    tolerance: 0.1735\n  - quantity: coherence coefficient\n    value: 0.016\n    tolerance: 0.9965\n  - quantity: intercept\n    value: 0.909\n    tolerance: 0.106\n    unit: s\n  criterion: Eq. 17, DT ~ 1 + trial * coherence + (1 | participant), fit with pymer4 as for\n    table-s1-accuracy-learning, DT in seconds. Tolerances are the half-widths of the Table S2 95%\n    CIs. Trial scale O1 (a, b, d), coherence coding O2, t0 O3 and trial selection O4 are open (O3\n    moves only the intercept). Reproduced when the trial effect and the interaction are negative\n    with p < 0.05 and, under one reading, the coefficients are within tolerance; partially\n    reproduced when signs and significance hold but no reading puts them within tolerance.\n- id: fig3a-learning-curves\n  statement: In each coherence condition of Block 1, mean error rate and mean decision time\n    decrease over the block, in 25-trial bins.\n  source: Figure 3A legend\n  quote: ( A ) Decrease in mean error rates and decision times (25 trial bins, 95% CI) across\n    motion coherence conditions in Block 1 (5%, n = 58; 10%, n = 50; 15%, n = 51) indicate learning\n    scales with stimulus difficulty\n  criterion: Bins of 25 trials (8 per block) and means over participants with 95% CIs, from the\n    legend. The paper gives no test for the panel (its test is table-s1-accuracy-learning and\n    table-s2-decision-time-learning). Reproduced when, in each condition, the mean error rate and\n    the mean decision time of the last bin (trials 176 to 200) are below those of the first bin\n    (trials 1 to 25); partially reproduced when this holds for decision time in all three\n    conditions but for error rate in only some (the Table S1 estimates imply little change in\n    accuracy at 5%). The curves are shown.\n- id: fig3e-drift-scales-with-coherence\n  statement: Group-level posterior estimates from the Block 1 DDM regression show that both starting\n    drift rate and change in drift rate increase from the 5% to the 10% to the 15% coherence\n    condition.\n  source: Results, Learning Scales with Stimulus Difficulty, paragraph 1; Figure 3E legend\n  quote: Group-level posterior estimates from hierarchical linear Bayesian DDM fits confirmed our raw\n    behavioral data analysis and revealed that, as expected, both starting drift rate and change in\n    drift rate on average increased with decreasing stimulus difficulty in Block 1 ( Fig. 3 E )\n  criterion: HDDM-LAN linearly collapsing bound DDM with Eqs. 12 and 13 on Block 1 decision times,\n    priors of Table S12 (Block 1), as in the Methods and SI Methods. Fit per condition or pooled\n    (O5); trial scale O1, t0 O3, trials O4 open. Measure, the posterior mean of the group intercept\n    and group trial slope of drift rate per condition. Reproduced when both are ordered 5% < 10% <\n    15% under one reading; partially reproduced when 15% exceeds 5% for both but the order is not\n    monotonic.\n- id: fig3f-starting-threshold-similar\n  statement: The group-level starting initial threshold in Block 1 is similar across coherence\n    conditions (posteriors largely overlap), so learning priors did not differ at the outset.\n  source: Results, Learning Scales with Stimulus Difficulty, paragraph 2; Figure 3F legend, left panel\n  quote: we examined group-level posterior estimates for initial threshold in Block 1, and found\n    that these largely overlapped across coherence ( Fig. 3 F , Left panel)\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  criterion: A claim of absence, judged as the paper judged it, by overlap of the group posteriors\n    of the intercept of initial threshold from the fit of fig3e-drift-scales-with-coherence. The\n    interval is the 89% high-density interval the SI uses for posteriors (Figs. S9, S11). Reproduced\n    when the 89% HDIs of every pair of conditions overlap; not reproduced when any pair is\n    disjoint. The posterior means and HDIs are reported either way.\n- id: fig3f-threshold-decreases\n  statement: Initial threshold decreases over Block 1, with a trend toward a larger decrease in the\n    easiest, 15% coherence condition.\n  source: Results, Learning Scales with Stimulus Difficulty, paragraph 2; Figure 3F legend, right\n    panel\n  quote: Thresholds decreased over Block 1, with a trend toward a larger decrease for the easiest\n    15% coherence condition ( Fig. 3 F , Right panel)\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  criterion: From the fit of fig3e-drift-scales-with-coherence, the group trial slope of initial\n    threshold per condition. Reproduced when its posterior mean is negative in all three\n    conditions and most negative at 15%; partially reproduced when it is negative in all three but\n    not most negative at 15%, or negative in two of three. The 89% HDIs are reported.\n- id: fig3b-block2-dt-by-coherence\n  statement: At the start of Block 2 (first 25 trials, 0% coherence), mean decision time is higher\n    for participants who had a higher coherence in Block 1.\n  source: Results, Previous Performance Predicts Subsequent Control Allocation, paragraph 1; Figure\n    3B legend\n  quote: Examination of the raw data revealed that at the start of Block 2, mean decision time\n    scaled with coherence condition during Block 1 ( Fig. 3 B )\n  criterion: Decision time is RT minus t0 (O3) over the first 25 trials of Block 2 (SI Table S13,\n    \"start of Block 2\"), trials O4. The paper does not say how the mean is taken. Readings, (a) the\n    mean over participants of each participant's mean; (b) the mean over all trials pooled. No test\n    is reported. Reproduced when, under one reading, the condition means are ordered 5% < 10% <\n    15%; partially reproduced when 15% exceeds 5% but 10% is out of order.\n- id: fig3d-evcl-fits-block2-dt\n  statement: Optimal decision times from the EVCL policy (maximizing cumulative reward), computed\n    with parameters qualitatively fit to Block 1, match the mean decision times at the start of\n    Block 2 better than those of the greedy policy.\n  source: Results, Previous Performance Predicts Subsequent Control Allocation, paragraph 2; Figure\n    3C and 3D legends; Methods, Qualitative model fits\n  quote: We found that predictions of the EVCL policy, maximizing cumulative reward, better fit the\n    participants’ mean decision times at the start of Block 2 ( Fig. 3 B and D )\n  depends_on:\n  - fig3b-block2-dt-by-coherence\n  criterion: The EVCL-LDDM as in the Methods (Eqs. 1 to 11) with the Table S8 parameters per\n    condition (q 0.67, A 0.62, 0.67, 1.13, u(0) 0.07, 0.32, 0.37, lambda 0.03, ci 0.96, co 1.05,\n    dt 25 trials, Nsteps 8); greedy is discount factor 0, EVCL discount factor 1; threshold fixed\n    over the horizon and the optimal threshold at its start reported; decision time from Eq. 5\n    (Methods, Threshold control policies and Qualitative model fits). Open, the RSI in D_tot\n    (1.3 s or 0.7 s, plus 0.31 s), the time constant of Eq. 6 (taken from ref. 10), the threshold\n    grid, and the skill level the Block 2 prediction uses (readings, u(0) of Table S8, as the\n    Methods' \"optimal thresholds for these qualitative parameters\" reads; or u after 200 Block 1\n    trials, as SI Fig. S17 also considers). The fit measure is mean-squared error against the\n    condition means of fig3b-block2-dt-by-coherence, the measure the SI uses to fit the discount\n    factor (Supplemental Discussion). Reproduced when, under one reading, the EVCL mean-squared\n    error is below the greedy one and the EVCL decision times have the data's order across\n    conditions.\n- id: fig4ab-model-threshold-policies\n  statement: In the model, the greedy optimal threshold rises with starting drift rate but does not\n    depend on change in drift rate, while the EVCL optimal threshold rises with both, with an\n    approximately negative linear interaction over the parameter range explored.\n  source: Results, Model Predicts Learning Expectations Determine Optimal Control Allocation,\n    paragraph 1; Figure 4A and 4B legends; SI Table S9\n  quote: The greedy policy prescribes that the optimal threshold should increase with starting drift\n    rate (skill level) but, by construction, not change in drift rate (learning rate) ( Fig. 4 A ).\n    In contrast, the EVCL policy prescribes that optimal threshold should increase as a function of\n    both starting drift rate (skill level) and change in drift rate (learning rate) ( Fig. 4 B ) ...\n    an approximately negative linear interaction for the range of parameters explored\n  criterion: A model result. The EVCL-LDDM with the Table S9 parameters (q 0.67, A 2.45, dt 25\n    trials, Nsteps 8, ci 0.96, co 1.05), over a grid of lambda from 0.0005 to 0.05 and u(0) from\n    0.1 to 0.65 (grid spacing not given, a standard choice), optimal thresholds under discount\n    factors 0 and 1, expressed against starting drift rate A u(trial = 1) and change in drift rate\n    (A u(trial = 200) - A u(trial = 1)) / 2 (Fig. 4 legend). The Fig. 4 legend draws linear\n    approximations; here a least-squares fit of threshold ~ starting drift * change in drift over\n    the grid. Reproduced when the greedy threshold at fixed u(0) is the same for every lambda (up\n    to the threshold grid) and rises with u(0), and the EVCL fit has positive coefficients for both\n    terms and a negative interaction. Open details as in fig3d-evcl-fits-block2-dt.\n- id: fig4c-block2-threshold-regression\n  statement: Threshold over the first 25 trials of Block 2 rises with Block 1 starting drift rate\n    and with change in drift rate, with a negative interaction between them, beyond the effect of\n    the inferred final Block 1 threshold.\n  source: Results, Learning Expectations Shape Control Allocation, paragraphs 1 and 2; Figure 4C\n    legend; SI Fig. S9\n  quote: The regression revealed that Block 1 starting drift rate and change in drift rate both had\n    positive effects on threshold at the outset of Block 2 ( Fig. 4 C , see SI Appendix , Fig. S9\n    for posteriors on coefficients). There was also a negative interaction between the two main\n    effects\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  criterion: HDDM-LAN standard DDM on decision times of the first 25 Block 2 trials with Eq. 14,\n    priors of Table S12 (Block 2); regressors are each participant's Block 1 starting drift rate,\n    change in drift rate, and inferred final threshold (initial threshold intercept plus slope\n    times the trial value of trial 200 under O1), from the fit of fig3e-drift-scales-with-coherence\n    (Methods, DDM regressions; Table S13). Regressors enter raw, as the Methods give no\n    standardization. Open, O1, O3 to O7. Reproduced when, under one reading, the posterior means\n    of starting drift rate, change in drift rate and inferred final threshold are positive with\n    89% HDIs (the SI's interval) above 0, and the interaction's posterior mean is negative;\n    partially reproduced when the signs hold but an HDI of a main effect includes 0. The\n    interaction's HDI is reported.\n- id: table-s6-dt-skill-and-learning\n  statement: Log decision time over the first 25 trials of Block 2 rises with Block 1 starting\n    drift rate (beta 0.320, 95% CI 0.167 to 0.473) and change in drift rate (beta 0.534, 95% CI\n    0.228 to 0.839), in a linear mixed effects regression.\n  source: Results, Learning Expectations Shape Control Allocation, paragraph 3; Methods, Eq. 15; SI\n    Table S6; SI Fig. S10\n  quote: revealed positive effects for starting drift rate ( β = 0.320 , 95% CI [ 0.167 , 0.473 ]\n    , P < 0.001 ) and change in drift rate ( β = 0.534 , 95% CI [ 0.228 , 0.839 ] , P = 0.001 ) in\n    Block 1\n  statistics:\n  - about: starting drift rate\n    test: linear mixed effects regression\n    statistic: t = 4.092\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.167\n      high: 0.473\n    n: 3845 trials from 159 participants\n  - about: change in drift rate\n    test: linear mixed effects regression\n    statistic: t = 3.426\n    p: 0.001\n    ci:\n      level: 0.95\n      low: 0.228\n      high: 0.839\n    n: 3845 trials from 159 participants\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  expected:\n  - quantity: starting drift rate coefficient\n    value: 0.32\n    tolerance: 0.153\n  - quantity: change in drift rate coefficient\n    value: 0.534\n    tolerance: 0.3055\n  - quantity: intercept\n    value: -0.225\n    tolerance: 0.048\n  - quantity: observations\n    value: 3845\n    tolerance: 0\n  criterion: Eq. 15, log DT ~ 1 + starting drift rate * change in drift rate + inferred final\n    threshold + (1 | participant), with pymer4 (Satterthwaite p-values), on the first 25 Block 2\n    trials, regressors as in fig4c-block2-threshold-regression. Tolerances are the half-widths of\n    the Table S6 95% CIs; the observation count, zero tolerance, checks trial selection. Open, O1,\n    O3 to O6 and O8. Reproduced when both coefficients are positive with p < 0.05 and within\n    tolerance under one reading; partially reproduced when both are positive with p < 0.05 but no\n    reading puts them within tolerance.\n- id: table-s6-dt-interaction-trend\n  statement: The interaction of Block 1 starting drift rate and change in drift rate on log decision\n    time at the start of Block 2 is a negative, non-significant trend (beta -0.539, 95% CI -1.190\n    to 0.112, P = 0.107).\n  source: Results, Learning Expectations Shape Control Allocation, paragraph 3; SI Table S6; SI Fig.\n    S10\n  quote: a negative trend for the interaction between starting drift rate and change in drift rate\n    on decision time at the start of Block 2 ( β = − 0.539 , 95% CI [ − 1.190 , 0.112 ] , P = 0.107\n    )\n  statistics:\n  - test: linear mixed effects regression\n    statistic: t = -1.621\n    p: 0.107\n    ci:\n      level: 0.95\n      low: -1.19\n      high: 0.112\n    n: 3845 trials from 159 participants\n  depends_on:\n  - table-s6-dt-skill-and-learning\n  expected:\n  - quantity: starting drift rate by change in drift rate coefficient\n    value: -0.539\n    tolerance: 0.651\n  criterion: From the regression of table-s6-dt-skill-and-learning, under the same readings.\n    Tolerance is the half-width of the Table S6 95% CI. Reproduced when the coefficient is negative\n    and within tolerance under one reading; its p-value is reported.\n- id: table-s6-dt-final-threshold\n  statement: The inferred final Block 1 threshold has a positive effect on log decision time at the\n    start of Block 2 (beta 0.515, 95% CI 0.417 to 0.613), and the effects of starting drift rate\n    and change in drift rate hold beyond it.\n  source: Results, Learning Expectations Shape Control Allocation, paragraph 3; SI Table S6\n  quote: These effects were above and beyond the positive effect of inferred final threshold in\n    Block 1 ( β = 0.515 , 95% CI [ 0.417 , 0.613 ] , P < 0.001 )\n  statistics:\n  - test: linear mixed effects regression\n    statistic: t = 10.286\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.417\n      high: 0.613\n    n: 3845 trials from 159 participants\n  depends_on:\n  - table-s6-dt-skill-and-learning\n  expected:\n  - quantity: inferred final threshold coefficient\n    value: 0.515\n    tolerance: 0.098\n  criterion: From the regression of table-s6-dt-skill-and-learning, under the same readings.\n    Tolerance is the half-width of the Table S6 95% CI. Reproduced when the coefficient is positive\n    with p < 0.05 and within tolerance under one reading.\n- id: table-s7-dt-no-interaction\n  statement: Without the interaction term, log decision time at the start of Block 2 still rises\n    with starting drift rate (beta 0.310, 95% CI 0.157 to 0.464) and change in drift rate (beta\n    0.440, 95% CI 0.155 to 0.726), beyond the inferred final threshold (beta 0.524).\n  source: SI Supplemental Discussion, On the Interaction between Skill Level and Learning Rate; SI\n    Table S7\n  quote: Running the regression on decision time without the interaction term also preserves the\n    significant positive relationship ... between log(DT) and both starting drift rate and change in\n    drift rate during Block 1 (Table S7)\n  statistics:\n  - about: starting drift rate\n    test: linear mixed effects regression\n    statistic: t = 3.958\n    p: 0\n    ci:\n      level: 0.95\n      low: 0.157\n      high: 0.464\n    n: 3845 trials from 159 participants\n  - about: change in drift rate\n    test: linear mixed effects regression\n    statistic: t = 3.027\n    p: 0.003\n    ci:\n      level: 0.95\n      low: 0.155\n      high: 0.726\n    n: 3845 trials from 159 participants\n  depends_on:\n  - table-s6-dt-skill-and-learning\n  expected:\n  - quantity: starting drift rate coefficient\n    value: 0.31\n    tolerance: 0.1535\n  - quantity: change in drift rate coefficient\n    value: 0.44\n    tolerance: 0.2855\n  - quantity: inferred final threshold coefficient\n    value: 0.524\n    tolerance: 0.098\n  criterion: Eq. 15 without the interaction term, otherwise as table-s6-dt-skill-and-learning,\n    under the same readings. Tolerances are the half-widths of the Table S7 95% CIs. Reproduced\n    when both effects are positive with p < 0.05 and the three coefficients within tolerance under\n    one reading; partially reproduced when the effects are positive with p < 0.05 but not within\n    tolerance.\n- id: figs11-threshold-no-interaction\n  statement: Without the interaction term, the Block 2 threshold regression still shows positive\n    effects of starting drift rate and change in drift rate.\n  source: SI Supplemental Discussion, On the Interaction between Skill Level and Learning Rate; SI\n    Fig. S11\n  quote: Running the DDM regression without the interaction term still preserves ... the significant\n    positive relationship between threshold and both starting drift rate and change in drift rate\n    during Block 1\n  depends_on:\n  - fig4c-block2-threshold-regression\n  criterion: As fig4c-block2-threshold-regression, with threshold ~ 1 + starting drift rate +\n    change in drift rate + inferred final threshold + (1 | participant) (Fig. S11 title), under the\n    same readings. Reproduced when the posterior means of both effects are positive with 89% HDIs\n    above 0 under one reading; partially reproduced when they are positive but an HDI includes 0.\n- id: figs12-window-robustness\n  statement: The effects of starting drift rate and change in drift rate on Block 2 threshold are\n    robust to the number of Block 2 trials analyzed, while the threshold itself drops as the window\n    grows.\n  source: SI Methods, Block 2 Trial Window Sensitivity Analysis; SI Fig. S12\n  quote: Overall we found that (1) thresholds dropped as the window of trials became larger (Fig.\n    S12b), and that (2) the effects of ... skill level and learning rate were robust to the size of\n    the window (Fig. S12a)\n  depends_on:\n  - fig4c-block2-threshold-regression\n  criterion: The regression of fig4c-block2-threshold-regression refit on Block 2 trials 1 to x for\n    x in 5, 10, 15, 25, 35, 50, 75, 100, 125, 150, 175 and 200 (Fig. S12 axes), under the same\n    readings. Reproduced when the posterior means of the starting drift rate and change in drift\n    rate effects are positive in every window and the threshold intercept is lower for 1 to 200\n    than for 1 to 25 and falls overall with window size; partially reproduced when the effects are\n    positive in all but one or two windows. The HDIs per window are reported.\n- id: figs14-collapsing-bound-fixed-angle\n  statement: Fitting the first 25 Block 2 trials with a linearly collapsing bound DDM, with only the\n    initial threshold depending on the regressors, the initial threshold relates to starting drift\n    rate, change in drift rate and their interaction in the directions the model predicts.\n  source: SI Methods, Linearly Collapsing Bound DDM Fits to Block 2, paragraph 1; SI Figs. S13b and\n    S14\n  quote: We found that initial threshold correlated with ... starting drift rate, change in drift\n    rate and their interaction in the ways predicted by our model\n  depends_on:\n  - fig4c-block2-threshold-regression\n  criterion: HDDM-LAN linearly collapsing bound DDM, initial threshold ~ 1 + starting drift rate *\n    change in drift rate + inferred final threshold + (1 | participant), angle of collapse a single\n    free parameter (Fig. S13b), otherwise as fig4c-block2-threshold-regression. Priors for Block 2\n    angle are not in Table S12; the Block 1 angle prior is used, as an assumption. Reproduced when\n    the posterior means are positive for starting drift rate and change in drift rate and negative\n    for the interaction under one reading; HDIs are reported.\n- id: figs15-collapsing-bound-angle-compensates\n  statement: When both initial threshold and angle of collapse in Block 2 depend on the regressors,\n    both show the predicted associations, the angle compensating so that bounds reach zero near\n    2200 ms, and the bound for high starting drift rate encloses more area than for low.\n  source: SI Methods, Linearly Collapsing Bound DDM Fits to Block 2, paragraphs 3 to 5; SI Fig. S15\n  quote: We found that initial threshold was associated with starting drift, change in drift and\n    their interaction ... in ways predicted by our model (Fig. S15a). We additionally found that\n    angle of collapse had the same associations\n  depends_on:\n  - figs14-collapsing-bound-fixed-angle\n  criterion: As figs14-collapsing-bound-fixed-angle with the angle of collapse also regressed on the\n    same terms (Fig. S13c). Marginal bounds at the 5th and 95th percentiles of the participants'\n    Block 1 values (Fig. S15g legend). Reproduced when, under one reading, the posterior means for\n    both initial threshold and angle have positive starting drift and change in drift effects and a\n    negative interaction, and the bound for high starting drift encloses more area than for low\n    (Fig. S15g gives AUC 124 against 101). The AUC's units are not defined, so only the order is\n    judged; the time at which each marginal bound reaches zero is reported.\n- id: ddm-fit-sanity\n  statement: DDM fits to decision times give non-decision times near 0, and the Block 2 drift rate\n    is near 0, as expected at 0% coherence.\n  source: Methods, DDM regressions, paragraph 3; SI Methods, Baseline signal detection task; SI Figs.\n    S7a, S9, S11c and S11d\n  quote: In Block 2, however, we expected (and verified) drift rate to be 0 ( SI Appendix , Fig. S9\n    C ) ... times, we expected drift diffusion model fits to predict non-decision times of around 0,\n    and found that this was indeed the case\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  - fig4c-block2-threshold-regression\n  criterion: From the fits of fig3e-drift-scales-with-coherence and\n    fig4c-block2-threshold-regression. Reproduced when the 89% HDI of the Block 2 group drift rate\n    includes 0 and the group non-decision time posterior mean is below 50 ms in each Block 1\n    condition and in Block 2. The paper gives no bound for \"around 0\"; 50 ms is a standard choice\n    (a sixth of the 310 ms subtracted), recorded as a deviation, and the values are reported.\n- id: table-s11-collapsing-bound-dic\n  statement: In each coherence condition of Block 1, the linearly collapsing bound DDM fits better\n    (lower DIC) than the standard DDM (DIC 23160 against 25879 at 5%, 18293 against 21231 at 10%,\n    16503 against 18623 at 15%).\n  source: SI Table S11; Methods, DDM regressions, paragraph 3\n  inferred: Numbers from SI Table S11; no sentence of the paper states the comparison. The Methods\n    give the reason for the collapsing bound model as accurate estimation of trial effects.\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  expected:\n  - quantity: DIC, collapsing bound, 5%\n    value: 23160\n    tolerance: 2316\n  - quantity: DIC, collapsing bound, 10%\n    value: 18293\n    tolerance: 1829.3\n  - quantity: DIC, collapsing bound, 15%\n    value: 16503\n    tolerance: 1650.3\n  - quantity: DIC, standard DDM, 5%\n    value: 25879\n    tolerance: 2587.9\n  - quantity: DIC, standard DDM, 10%\n    value: 21231\n    tolerance: 2123.1\n  - quantity: DIC, standard DDM, 15%\n    value: 18623\n    tolerance: 1862.3\n  criterion: The collapsing bound fit of fig3e-drift-scales-with-coherence and a standard DDM with\n    the same regressions (Eqs. 12, 13), fit per condition (the table's layout; this settles O5 for\n    this claim). Reproduced when the collapsing bound DIC is lower in all three conditions and the\n    values are within tolerance; partially reproduced when it is lower in all three but the values\n    are out of tolerance.\n- id: table-s3-decision-time-predicts-learning\n  statement: Across participants, change in drift rate in Block 1 is predicted by decision time,\n    with a negative interaction between decision time and trial, so the effect of decision time\n    fades over trials.\n  source: SI Supplemental Discussion, On Lapse Rates and the Effect of Decision Time on Learning,\n    paragraph 1; SI Table S3\n  quote: We found that indeed, the change in drift rate was ... predicted by decision time, and that\n    there was a negative interaction between decision time and trials\n  statistics:\n  - about: decision time\n    test: linear regression\n    statistic: t = 7.306\n    p: 0\n    ci:\n      level: 0.95\n      low: 0.023\n      high: 0.041\n    n: 30852 trials\n  - about: decision time by trial\n    test: linear regression\n    statistic: t = -13.895\n    p: 0\n    ci:\n      level: 0.95\n      low: -0.061\n      high: -0.046\n    n: 30852 trials\n  depends_on:\n  - fig3e-drift-scales-with-coherence\n  expected:\n  - quantity: decision time coefficient\n    value: 0.032\n    tolerance: 0.009\n  - quantity: trial coefficient\n    value: 0.044\n    tolerance: 0.0075\n  - quantity: decision time by trial coefficient\n    value: -0.053\n    tolerance: 0.0075\n  criterion: An ordinary least-squares regression (Table S3 has no random effects) with one row per\n    Block 1 trial (30852 observations), the outcome being the participant's change in drift rate\n    from the fit of fig3e-drift-scales-with-coherence, on decision time * trial. Open, O1, O3, O4,\n    O5, O6. Tolerances are the half-widths of the Table S3 95% CIs. Reproduced when the decision\n    time effect is positive and the interaction negative, each with p < 0.05, and the coefficients\n    are within tolerance under one reading; partially reproduced when signs and significance hold\n    only.\n- id: tables-s4-s5-without-long-decision-times\n  statement: Excluding decision times above 1.5 s, or above 1 s, change in drift rate is still\n    predicted by decision time.\n  source: SI Supplemental Discussion, On Lapse Rates and the Effect of Decision Time on Learning,\n    paragraph 2; SI Tables S4 and S5\n  quote: We found that in both ... cases, the change in drift rate was still predicted by decision\n    time\n  statistics:\n  - about: decision time, decision times below 1.5 s\n    test: linear regression\n    statistic: t = 5.836\n    p: 0\n    ci:\n      level: 0.95\n      low: 0.023\n      high: 0.047\n    n: 27907 trials\n  - about: decision time, decision times below 1 s\n    test: linear regression\n    statistic: t = 3.069\n    p: 0.002\n    ci:\n      level: 0.95\n      low: 0.012\n      high: 0.055\n    n: 20574 trials\n  depends_on:\n  - table-s3-decision-time-predicts-learning\n  expected:\n  - quantity: decision time coefficient, below 1.5 s\n    value: 0.035\n    tolerance: 0.012\n  - quantity: decision time coefficient, below 1 s\n    value: 0.034\n    tolerance: 0.0215\n  - quantity: observations, below 1.5 s\n    value: 27907\n    tolerance: 0\n  - quantity: observations, below 1 s\n    value: 20574\n    tolerance: 0\n  criterion: The regression of table-s3-decision-time-predicts-learning on trials with decision\n    time below 1.5 s and below 1 s, under the same readings. Tolerances are the half-widths of the\n    Table S4 and S5 95% CIs; the counts check trial selection. Table S5 prints the trial row with\n    the interaction's estimate and CI but a positive t (7.405), so the trial coefficient there is\n    not judged. Reproduced when the decision time effect is positive with p < 0.05 in both and\n    within tolerance under one reading.\n- id: figs6-lapses-long-decision-times\n  statement: In Block 1 accuracy is near chance for decision times above 1.5 s, and such responses\n    are only about 9.5% of all responses (2,945 of 30,852).\n  source: SI Supplemental Discussion, On Lapse Rates and the Effect of Decision Time on Learning,\n    paragraph 2; SI Fig. S6a and S6b\n  quote: it is clear that across conditions, accuracy is ... around chance above decision times\n    greater than 1.5 seconds. Notwithstanding, the number of responses above 1.5 seconds in ...\n    Block 1 was only about 9.5% of all responses (2,945/30,852)\n  expected:\n  - quantity: Block 1 responses with decision time above 1.5 s\n    value: 2945\n    tolerance: 294.5\n  - quantity: fraction of Block 1 responses with decision time above 1.5 s\n    value: 0.095\n    tolerance: 0.0095\n  criterion: Decision time is RT minus t0 (O3), trials O4, over the 159 included participants.\n    \"Around chance\" has no bound in the paper; reading, the mean error rate over pooled trials with\n    decision time above 1.5 s, per condition, has a 95% CI (binomial) that includes 0.5 or lies\n    within 0.05 of it (a standard choice, recorded as a deviation). Reproduced when the count and\n    fraction are within tolerance and accuracy is near chance in all three conditions.\n- id: figs2-pilot-learning-without-confidence\n  statement: In the pilot study, at 5 to 15% coherence accuracy rose and reaction time fell over\n    200 trials while mean confidence judgments stayed around 50%, and participants' answers to the\n    end survey showed considerable uncertainty about having improved.\n  source: SI Methods, Pilot studies investigating task difficulty; SI Fig. S2\n  quote: In the range of 5-15% coherence, average confidence judgments throughout the entire\n    experiment oscillated ... around 50%, whereas average accuracy increased and average reaction\n    time decreased\n  criterion: Pilot data (n = 594, SI Fig. S2), if the dataset holds them. Bins of 25 trials, means\n    with bootstrapped SEM for accuracy and reaction time and 95% CI for confidence (Fig. S2\n    legend). No test is reported. Reproduced when, for each of 5, 10 and 15%, accuracy in the last\n    bin exceeds the first, reaction time in the last bin is below the first, and the mean\n    confidence judgment over the block has a 95% CI that includes 50% or lies within 10 points of\n    it (a standard choice; the paper gives no bound). The survey answer proportions are reported.\n- id: figs19-discount-factor-one\n  statement: Fitting the EVCL model's discount factor to the mean decision times at the start of\n    Block 2 by mean-squared error gives a best discount factor of 1, so participants showed little\n    temporal discounting.\n  source: SI Supplemental Discussion, On Temporal Discounting and Prospection, paragraphs 2 and 3;\n    SI Fig. S19\n  quote: Even when we fit the discount factor directly to the data, the best discount factor was\n    still 1\n  depends_on:\n  - fig3d-evcl-fits-block2-dt\n  expected:\n  - quantity: best-fitting discount factor\n    value: 1\n    tolerance: 0\n  criterion: The model of fig3d-evcl-fits-block2-dt, with the discount factor fit by mean-squared\n    error to the three condition means of decision time over the first 25 Block 2 trials, the\n    threshold optimized under each discount factor (SI, 2-step optimization). The set of discount\n    factors is not given. Readings, (a) those of Fig. S19 (0, 0.8, 0.95, 0.98, 1); (b) a grid of\n    step 0.01 on 0 to 1 (a standard choice). Reproduced when 1 has the lowest error under one\n    reading, with the same open details as fig3d-evcl-fits-block2-dt.\n- id: figs20-evcl-equals-greedy-without-learning\n  statement: With the expected learning rate set to 0, the EVCL and greedy models give the same\n    optimal decision times.\n  source: SI Supplemental Discussion, On Learning (and Other Possible Sources of Dynamics) and\n    Prospection; SI Fig. S20\n  quote: That is, if we simulate our EVCL model (full prospection) and our purely greedy ... model\n    (no prospection) but in both cases set the expected learning rate to 0, then the models are\n    indistinguishable (Fig. S20)\n  criterion: A model result. The model of fig3d-evcl-fits-block2-dt with lambda 0. Reproduced when\n    the EVCL and greedy optimal thresholds are equal, to the threshold grid's resolution, in each\n    condition.\n- id: figs18-sophisticated-greedy-mismatch\n  statement: A \"sophisticated\" greedy model, free to choose its first threshold to maximize\n    cumulative reward, chooses the highest first threshold for the lowest initial SNR and does not\n    match the empirical Block 2 decision times.\n  source: Methods, Threshold control policies, paragraph 3; SI Supplemental Discussion,\n    \"Sophisticated\" Greedy Model; SI Fig. S18\n  quote: This model did not produce predictions that matched the empirical results ... The lower\n    the initial SNR, the higher ... that first threshold will be\n  depends_on:\n  - fig3b-block2-dt-by-coherence\n  criterion: The model of fig3d-evcl-fits-block2-dt with the first threshold chosen to maximize\n    cumulative reward and later thresholds to maximize immediate reward rate, with timesteps of 1\n    and 25 trials (Fig. S18). Reproduced when, for both timesteps, the first threshold is highest\n    for the 5% condition fit and the order of its optimal initial decision times across conditions\n    differs from the data's order in fig3b-block2-dt-by-coherence.\n- id: figs17-greedy-dt-rises-with-coherence\n  statement: The greedy model's optimal decision times rise from the 5% to the 10% to the 15%\n    condition, whether the SNR is set from the initial or the final Block 1 skill level.\n  source: SI Supplemental Discussion, Greedy Model, paragraph 3; SI Fig. S17\n  quote: As can be seen in Fig. S17, the 5, 10 and 15% coherence conditions intersect the OPC at\n    increasing decision times whether\n  criterion: A model result. Greedy optimal thresholds and Eq. 5 decision times with the Table S8\n    parameters, SNR from u(0) and from u after 200 Block 1 trials, open details as in\n    fig3d-evcl-fits-block2-dt. Reproduced when the decision times are ordered 5% < 10% < 15% in\n    both cases.\n- id: figs21-decaying-threshold-block2\n  statement: With the Block 1 parameters, signal strength near 0 and a faster threshold decay, the\n    LDDM with a threshold decaying toward the reward-rate optimal one qualitatively matches Block 2\n    error rates and decision times.\n  source: SI Methods, Parameters of EVCL-LDDM, paragraphs 3 and 4; SI Table S10; SI Fig. S21\n  quote: With these minimal adjustments, we were able to obtain simulation results that\n    qualitatively matched the ... Block 2 data\n  criterion: Table S10 parameters (A 0.01 in Block 2, decay 0.0002 in Block 1 and 0.0008 in Block 2,\n    others as Table S8). The decay rule is given only by reference (SI ref. 7, Masís et al. 2023),\n    which is followed. Measures as in Fig. S21, error rate and decision time over Block 2 trials,\n    per condition, in the data and the model. \"Qualitatively matched\" is not defined; reading,\n    model and data both have error rates near 0.5 throughout, decision times falling over Block 2,\n    and the same order of conditions at the start of Block 2. Reproduced when all three hold.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/obando-2025.yaml paper/10.1073-pnas.2416720122.txt; grep -n -- "—\|rather" claims/obando-2025.yaml; grep -nP "^(?!\s*#).*\S: .*: " claims/obando-2025.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -nP "^\s+[^#\s-][^:]*: " claims/obando-2025.yaml | grep -vP "^\d+:\s+(- )?[a-z_]+: " | head; python -c "
import yaml;d=yaml.safe_load(open('claims/obando-2025.yaml'));c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"
```

```
31 8 31 13
```

**Agent**

I wrote `claims/obando-2025.yaml` and did not commit it. The quote checker reports 31 claims, 30 quotes, 42 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC12595486, open-access JATS). It has the main text, figure legends and Methods, plus the text of the SI Appendix (supplementary Methods, Supplemental Discussion, Tables S1–S13, legends of Figs. S1–S21). The SI PDF is not stored, so I read no figure from it. Nothing the claims need is missing from the text.

**Code:** I read none. The paper puts its code in the same OSF project as the data (osf.io/w46ev), which I was told not to open, and the OSF API could not be reached from this run. So no method detail is settled by code. While reading the dataset's title from the registry's target record, its first few file paths (`rawdata/*.json`) were printed. I opened no file. The opening comment records both points.

**Claims:** 31 in all. 30 have quotes and one is `inferred` (Table S11's DIC comparison, which no sentence states). 8 have statistics, 13 have expected values and all 31 have criteria. For coefficients, the tolerance is half the width of the paper's 95% CI. Counts have zero tolerance because they come from a stated rule.
- **Data claims:** exclusions; non-decision time; the Table S1 and S2 learning regressions; Fig. 3A, 3E, 3F (two claims) and 3B; the Fig. 4C threshold regression; Table S6 (three claims) and Table S7; Figs. S11, S12, S14 and S15; DDM fit checks; the Table S11 DIC comparison; Tables S3 to S5; lapses (Fig. S6); the pilot study (Fig. S2).
- **Model claims:** Figs. 3D and 4A/B, and SI Figs. S17 to S21.

**Details the paper leaves open, with the readings named:**
- **O1, trial scale** in Eqs. 12, 13, 16 and 17 (and so the "final threshold after 200 trials"): trial/200, (trial−1)/199, raw 1–200, or trial/100.
- **O2, coherence coding:** a proportion or percent.
- **O3, t0 subtracted:** the group mean of 310 ms, or each participant's own.
- **O4, trials kept:** responded trials only, or also dropping decision times ≤ 0. The observation counts in the tables (30852, 3845, 27907, 20574) serve as a check.
- **O5, Block 1 HDDM fit:** once per coherence condition, or pooled.
- **O6, participant estimate:** posterior mean or median.
- **O7, Block 2 response coding:** accuracy-coded against the nominal direction, or stimulus-coded by key.
- **O8, log in Eq. 15:** natural or base 10.
- **Means in Fig. 3B:** mean of participant means, or pooled trials.
- **Model:** the response-to-stimulus interval in D_tot (1.3 s or 0.7 s, plus 0.31 s), the Eq. 6 time constant (deferred to ref. 10), the threshold grid, the skill level used for the Fig. 3D prediction (u(0) or end of Block 1), and the discount-factor grid (the Fig. S19 values or a fine grid).
- **No bound in the paper:** for "around 0", "around chance", "around 50%" and "qualitatively matched", each criterion states the bound I chose as a standard choice, to be recorded as a deviation. Sampler settings are also not given; a standard choice is used.

**Inconsistencies in the paper, noted in the claims:**
- The Methods give 197 participants, but the SI raw-data figures give n = 195 (56/63/76 by condition).
- Table S5's trial row repeats the interaction row's estimate but with a positive t, so that coefficient is not judged.
- Table S12 gives no prior for the Block 2 angle of collapse; the Fig. S14 claim uses the Block 1 prior and says this is an assumption.
- The AUC units in Fig. S15 are undefined, so only the order of the AUC values is judged.

## End of run

23 turns, 7 minutes, $2.49 at API prices, result: success.
