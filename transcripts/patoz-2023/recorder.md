# patoz-2023 · recorder · run 52173449443

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; echo; done; ls -t summaries | head -3; ls transcripts/patoz-2023; python tools/readme_row.py patoz-2023; wc attempts/patoz-2023-01.yaml claims/patoz-2023.yaml transcripts/patoz-2023/*report.md; git log --oneline -3 -- docs/pilot-notes
```

**Agent calls Bash**

```bash
cat attempts/patoz-2023-01.yaml
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80078239-c8f1-4ed0-acdb-1723dd2ddd96/tool-results/bljqkm2pa.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (71.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80078239-c8f1-4ed0-acdb-1723dd2ddd96/tool-results/bhg5fjxpg.txt

Preview (first 2KB):
schema_version: 3
id: patoz-2023-01
datasets:
  - archive: physionet
    id: gaitpdb
    version: 1.0.0
    doi: 10.13026/c24h3n
    relation: primary
paper: doi:10.3389/fnins.2023.1119390
date: '2026-12-27'
entry: patoz-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/patoz-2023.yaml; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
  if isinstance(o,dict):
    if 'gaitpdb' in json.dumps({k:v for k,v in o.items() if isinstance(v,str)}) : print(json.dumps(o,indent=1)[:3000]);return
    for k,v in o.items():
      if 'gaitpdb' in k: print(k,json.dumps(v,indent=1)[:3000])
      else: w(v)
  elif isinstance(o,list):
    for x in o: w(x)
w(d)"
```

**Agent calls Bash**

```bash
cat transcripts/patoz-2023/author-report.md
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80078239-c8f1-4ed0-acdb-1723dd2ddd96/tool-results/bbf9cnw7w.txt

Preview (first 2KB):
# Claims for Patoz et al. (2023), "Isolating the speed factor is crucial in gait analysis for
# Parkinson's disease", Frontiers in Neuroscience, doi:10.3389/fnins.2023.1119390.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the full text as served by PubMed Central (PMC10160620, open access JATS, flattened),
# with main text, Methods, Tables 1 to 5 and figure legends. The flattened text lost Equation 1
# (the symmetry index); it was read from the JATS of the same article at Europe PMC. That JATS lists
# no supplementary material. The figures' images were not read. The paper links to no analysis
# code; it names only general software (spm1D v0.4.6, Python v3.7.4, Jamovi v1.6.23).
# The reader has not seen the dataset's data or files.
#
# Data the paper used: PhysioNet gaitpdb 1.0.0 (the version it cites), 93 people with Parkinson's
# disease (PD) and 73 controls, from three earlier studies (Yogev 2005, Hausdorff 2007,
# Frenkel-Toledo 2005b). Free walking for 2 min or 100 m along a 25 m level corridor, eight pressure
# sensors under each shoe, vertical ground reaction force at 100 Hz. Participant variables used are
[... 10 more lines not kept]
```

```
I tested all 23 claims: 22 are reproduced, one is partially reproduced and none is blocked. The entry passes `check` and runs from a clean environment. The handover package is built, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key result (PD against control) |
|---|---|---|
| speed-matched-selection | reproduced | 54 PD and 41 controls (paper 54 and 39) |
| table1-groups-matched | reproduced | all p ≥ 0.13 |
| table1-timed-up-and-go | reproduced | 10.8 against 10.0, p = 0.031 |
| table1-pd-severity | reproduced | Hoehn-Yahr 2.19, UPDRS 29.9 |
| updrs-speed-correlation | reproduced | r = 0.356, p = 0.009 |
| strides-per-subject | reproduced* | 79 ± 16 (paper 73 ± 14) |
| table2-shorter-stride-time | reproduced* | 1071 against 1108 ms, p = 0.031 |
| higher-cadence | reproduced* | 1.83, in strides per minute, not steps |
| table2-shorter-single-support | reproduced* | 380 against 396 ms, p = 0.025 |
| table2-relative-times-similar | reproduced* | p = 0.28 to 0.36 |
| table2-double-support-stance-ms-similar | reproduced* | p = 0.71 and 0.096 |
| **table2-temporal-variability** | **partially reproduced*** | 3 of 6 CVs (coefficients of variation) significant |
| table2-stride-variability-similar | reproduced* | p = 0.37 |
| table3-temporal-asymmetry | reproduced* | p = 0.006 to 0.016 |
[... 60 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80078239-c8f1-4ed0-acdb-1723dd2ddd96/tool-results/bljqkm2pa.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 attempts/patoz-2023-01.yaml
```

```
schema_version: 3
id: patoz-2023-01
datasets:
  - archive: physionet
    id: gaitpdb
    version: 1.0.0
    doi: 10.13026/c24h3n
    relation: primary
paper: doi:10.3389/fnins.2023.1119390
date: '2026-12-27'
entry: patoz-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 attempts/patoz-2023-01.yaml | head -c 25000
```

**Agent calls Bash**

```bash
tail -c +49001 attempts/patoz-2023-01.yaml
```

```
hose of the other 53.
verifications:
  - date: '2026-12-27'
    kind: agent
    by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
    reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed,
      the helper module gait.py and the claims file, with the paper's full text. The verifier tested gait.py
      on synthetic gait and spm1d on synthetic curves, and checked the archive's file list and hashes.
      It downloaded no recordings and did not re-run the notebook, and had neither the protocol nor the
      attempt record. The cell numbers it gives are those of the notebook it was handed. It found no misreading
      of the paper in the claims file that changes an outcome. Its problem 6 (JuPt01's file is a control's
      recording, and one person may appear three times in PD) asks for no change, as both are kept and
      tested as variants. Its report is transcripts/patoz-2023/verifier-1-report.md.
    results:
      - claim: speed-matched-selection
        agrees: true
        outcome: reproduced
        reason: 'Cell 16: mean 1.125 +/- 0.214 m/s, with 54 PD and 41 controls (walk 01 speed, bounds
          excluded). All are within tolerance. There are two controls too many (24 M/17 F against 23/16);
          the PD sexes match exactly. (Problem 5) The paper''s 39 controls are inferred, not known; "the
[... 359 more lines not kept]
```

```
robably left out three
        controls it does not mention; the sample inferred from Table 1 is shown as a variant.
      - Zero-lag filtering (O2 a), and toe-off taken as the first sample under 20 N; the paper states
        neither. A single pass and the previous sample are shown as variants.
      - Every crossing of 20 N counts, as Temporal variables is written; false contacts in swing, which
        the paper does not mention, are removed in a variant. A stride is kept only when its stance holds
        one toe-off and then one foot-strike of the other foot.
    assumed: true
  - claim: table4-larger-total-peak
    outcome: reproduced
    notebook: reproduce_patoz_2023.ipynb
    output: claim:table4-larger-total-peak
    measured:
      - 1.847
      - 1.748
    notes: 'Fz,tot,peak is larger in PD under both windows: 1.85 against 1.75 BW over stance (p = 0.031)
      and 1.77 against 1.68 BW over double support (p = 0.045; paper 1.78 and 1.69). It stays near the
      threshold: over double support, the probable 39 controls give p = 0.055 and the second Ga walk 0.061.
      No single study shows it alone (p = 0.14 to 0.26). Forces are not calibrated between people (data
      check), which adds spread to this comparison. The measured values are those over stance, the first
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/patoz-2023.yaml
```

```
# Claims for Patoz et al. (2023), "Isolating the speed factor is crucial in gait analysis for
# Parkinson's disease", Frontiers in Neuroscience, doi:10.3389/fnins.2023.1119390.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the full text as served by PubMed Central (PMC10160620, open access JATS, flattened),
# with main text, Methods, Tables 1 to 5 and figure legends. The flattened text lost Equation 1
# (the symmetry index); it was read from the JATS of the same article at Europe PMC. That JATS lists
# no supplementary material. The figures' images were not read. The paper links to no analysis
# code; it names only general software (spm1D v0.4.6, Python v3.7.4, Jamovi v1.6.23).
# The reader has not seen the dataset's data or files.
#
# Data the paper used: PhysioNet gaitpdb 1.0.0 (the version it cites), 93 people with Parkinson's
# disease (PD) and 73 controls, from three earlier studies (Yogev 2005, Hausdorff 2007,
# Frenkel-Toledo 2005b). Free walking for 2 min or 100 m along a 25 m level corridor, eight pressure
# sensors under each shoe, vertical ground reaction force at 100 Hz. Participant variables used are
# sex, age, height, body mass, walking speed, Hoehn-Yahr scale, unified PD rating scale (UPDRS) and
# timed up and go test. The analysis is of 54 PD and 39 controls who walked at 1.0 to 1.3 m/s.
#
# PROCESSING shared by the claims on gait variables (Materials and methods, sections named):
[... 607 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A25 gaitpdb targets/dandisets.json | head -80; tail -c +28001 claims/patoz-2023.yaml
```

```
: The first and second peaks of the single-foot force, and the times at which they occur, do
    not differ between PD and controls.
  source: Discussion, paragraph 7; Table 4
  quote: There was no difference for F z , peak 1 and F z , peak 2 , and for the time at which these
    peaks occurred between PD patients and controls
  statistics:
  - about: Fz,peak1
    test: unpaired two-sided Student's t-test
    p: 0.31
    n: 54 PD and 39 controls
  - about: time to Fz,peak1 (ms)
    test: unpaired two-sided Student's t-test
    p: 0.62
    n: 54 PD and 39 controls
  - about: time to Fz,peak1 (%)
    test: unpaired two-sided Student's t-test
    p: 0.54
    n: 54 PD and 39 controls
  - about: Fz,peak2
    test: unpaired two-sided Student's t-test
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/patoz-2023; ls; for f in $(ls *-report.md | grep -v author-report.md); do echo "=== $f"; cat $f; done
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
=== author-revise-1-report.md
Round 1 of verification is answered and recorded. The entry re-ran cleanly in 84 s, and its checks report 0 errors. Nothing is committed.

**Outcomes:** none changed. The verifier gave the same outcome as the record on all 23 claims: 22 reproduced and `table2-temporal-variability` partially reproduced. All 23 are recorded under `verifications` with the verifier's reason and my response.

**Added to the notebook**
[... 286 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -rn -i "gaitpdb" targets | cut -c1-600; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d)); print(str(d)[:1200])
E
for f in $(ls summaries | head -4); do echo "== $f"; cat summaries/$f; done; ls docs/pilot-notes | grep -c .; tail -c 6500 attempts/patoz-2023-01.yaml
```

```
targets/physionet.json:43187:   "id": "gaitpdb",
targets/physionet.json:43189:   "url": "https://physionet.org/content/gaitpdb/1.0.0/",
targets/physionet.json:43214:    "url": "https://physionet.org/files/gaitpdb/1.0.0/SHA256SUMS.txt",
<class 'dict'> 5
{'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}, {'dandiset': '000004', 'name': 'A NWB-based dataset and processing pipeline of human single-neuron activity during a declarative memory task', 'published_version': '0.220126.1852', 'asset_count': 87, 'size_gb': 6.2, 'data_standards': ['Neurodata Withou
== README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== abramson-2023-01.md
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 43180,43225p targets/physionet.json; grep -c '"catalystneuro"' targets/physionet.json; grep -L "^The author's points" $(ls docs/pilot-notes/*-01.md | head -40) | head -3; grep -l "physionet\|PhysioNet" docs/pilot-notes/*.md | head -5; date
```

```
"resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "gaitpdb",
   "name": "Gait in Parkinson's Disease",
   "url": "https://physionet.org/content/gaitpdb/1.0.0/",
   "doi": "10.13026/c24h3n",
   "published_version": "1.0.0",
   "core_doi": "",
   "versions": [
    "1.0.0"
   ],
   "version_dois": [
    "10.13026/c24h3n"
   ],
   "resource_type": "Database",
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,textwrap
d=json.load(open('targets/physionet.json'))
print([ (t['id'],t.get('catalystneuro')) for t in d['targets'] if t['id']=='gaitpdb'])
p1="""22 claims reproduced on the dataset and one partially; none is not reproduced and none is blocked. 18 outcomes, all but the five on the selection of participants and Table 1, rest on an assumption: the paper removed the turns at the ends of the corridor by hand, and here a rule finds them from the stride pattern. Two of these, `table2-temporal-variability` and `table4-force-variability`, also rest on taking the coefficient of variation (CV) over the strides of both feet pooled. Both verification rounds agreed with all 23 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0, the only version. The paper, Patoz et al., "Isolating the speed factor is crucial in gait analysis for Parkinson's disease" (Frontiers in Neuroscience, doi:10.3389/fnins.2023.1119390), compares 54 people with Parkinson's disease (PD) and 39 controls who walked at 1.0 to 1.3 m/s, and reports that at matched speed PD patients have shorter stride and single support times, a larger peak of the total vertical force, and more variable and less symmetric gait, with similar relative times and force curves. The claims were written from the full text without the figure images; the paper lists no supplement and links no analysis code. Every claim could be tested. The selection gives 54 PD and 41 controls with the bounds excluded. Stride time is 1071 ms in PD against 1108 ms (p = 0.031) and single support 380 against 396 ms (p = 0.025), but the three source studies differ: in Si, the largest, both differences go the other way without reaching significance (+24 ms, p = 0.23, and +17 ms, p = 0.057). With study taken into account both stay significant (p = 0.008 and 0.014). The symmetry indices of single support, double support and stance times and of the two force peaks are larger in PD in all 31 settings of the turn rule. The peak of the total force is larger in PD (1.85 against 1.75 body weights, p = 0.031) but stays near the threshold, and the absence of a difference in stride time symmetry (p = 0.084) is fragile, with p at most 0.05 in 4 of the 31 settings and 0.049 once false contacts in swing are removed. `table2-temporal-variability` is partial because all six CVs are larger in PD but only three significantly; the count is zero to three over 27 combinations of the rule's settings, and six when a fixed time around each turn is removed or with the 39 controls the paper probably used. With a CV per foot none of the six is significant in the main sample (two with the probable 39 controls), and `table4-force-variability` would be partial. The pooled reading was chosen after both results were seen and favours the paper; the paper's wording favours a CV per foot, while its printed CVs are nearer to pooling, and as pooling counts a constant difference between the feet as variability, the temporal claim's variation from stride to stride is not shown. Round 1 found that this choice and its effect had to be stated in the conclusions, that only one setting of the turn rule had been tested, that the paper's 39 controls are inferred and not known, and that the differences between studies needed stating; in reply the 31 settings, a table with study taken into account and the share of the pooled variance that lies between the feet were added. Round 2 found that the record left out the part of the paper's sentence that favours a CV per foot, that "none of the six" holds for the main sample only, and that the force curves and the second reading of the symmetry index had not been run over the 31 settings, as the record said; the text was corrected and the runs were added, with no outcome changed. The author asked a reader no questions. The author's run took about 32 minutes, and the notebook ran in about 1 minute at first and 82 s at the end. spm1d 0.4.6, the paper's version, is not on PyPI, so 0.5.1 was used, and the first draft of the attempt record had invalid YAML, which was fixed."""
p2="""Two recordings are each filed under two people (critical). JuPt01_01 (PD) and JuCo26_01 (control) are identical, and the recording is the control's, as JuPt01's other walks load the sensors differently and with 1.6 times the force; GaPt17_02 and GaPt18_01 are also identical and match GaPt17's other walks. The usual walk of JuPt01 and the first of GaPt18 are therefore not in the dataset; JuPt01 is within the paper's speed range, but leaving that person out changes no pooled result. JuPt29_02 and JuPt29_03, two walks of one person, are identical too. Three sets of three participants, one from each study (GaPt32, JuPt20, SiPt25; GaCo11, JuCo02, SiCo04; GaCo12, JuCo03, SiCo03), agree in sex, age, height, weight and timed up and go, and are probably three people who took part in all three studies, which the files do not say, so the 166 rows may not be 166 people (major). The forces, described as newtons, are not calibrated to the person: the mean total force over a walk is a median of 1.28 times body weight and ranges from 0.81 to 1.95 (major). The speed of JuCo09 (1.051 m/s) does not fit its recording, giving 82 m for a walk that is over 100 m in other participants with this protocol; either the speed is wrong or the file is that of JuCo10, who has no recording (major). `format.txt` explains walk numbers 01 and 10 only, and in the Ju study, which tested rhythmic cues, walks 02 to 07 may not be free walking (major). The other findings on the data are minor. 40 recordings have no speed and 22 speeds have no recording. `demographics.txt` gives height in cm for Ju and in m for the others with no unit, and codes sex and group with no key; `demographics.html` spells the codes out but heads the height column "meters", which is wrong for Ju. The turns in the Si walks are a median of 37 m apart at the listed speeds, against 26 to 27 m in Ga and Ju, where the paper describes a 25 m corridor for all. In the paper, the 39 controls are probably those at 1.0 to 1.3 m/s, bounds included, without SiCo14, SiCo16 and SiCo17, the one of 5100 possible exclusions that gives Table 1's values for five variables; the paper mentions no exclusion. The cadence difference of 1.82 step/min is in strides per minute (3.64 in steps), the Methods take the total force peak during stance where the legend of Table 4 says double support, which the values fit, and the correlation of the UPDRS with speed is given for 54 people though SiPt07 has no UPDRS. The questions put to the paper's authors are whether and why the three controls were left out, which segments were removed as turns, whether the CV was taken per foot or over both feet, and how the two force peaks, strides with one maximum and contacts registered in swing were handled."""
p3="""The author's points on the protocol: the selection criterion picks the range closest to 54 and 39 (bounds excluded) although Table 1 shows that the paper included the bounds, and the criterion was followed with the recovered sample as a variant; the rule that first readings decide does not cover details missing from the claims file's list, such as false contacts in swing, and the paper's text was taken literally with the cleaned version as a variant; the variability criterion covers one to six significant CVs but not none, which is what the per-foot reading gives; it does not say whether a reading may be chosen by the paper's own numbers, and only variables that no claim rests on were used, with the choice stated to come after the results; it is unclear whether `assumed` applies when every listed reading agrees but the turn rule is the author's own, and it was set on every gait claim; and it does not say whether to keep a recording filed under the wrong person, and the files were kept as deposited with a variant without JuPt01."""
w=lambda s:textwrap.fill(s,79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/patoz-2023-01.md','w').write("# patoz-2023, Patoz et al. 2023\n\n"+"\n\n".join(map(w,(p1,p2,p3)))+"\n")
s="""Most of the paper's main findings held up in this data: at matched walking speed, people with Parkinson's disease had shorter stride and single support times and a less symmetric gait than controls. The shorter times came from two of the three source studies and did not appear in the largest. The peak total force was also larger, though only narrowly significant, and the force curves did not differ, as reported. Greater variability of the gait phases held up only in part, with three of six measures significant, most likely because the paper does not describe how turns were removed or how variability was computed across the two feet. Relative phase durations and stride time variability were similar between groups, as reported."""
open('summaries/patoz-2023-01.md','w').write(s+"\n")
print(len(s.split()),len(p1.split()),len(p2.split()))
for t in (p1,p2,p3,s): assert '—' not in t and 'rather' not in t and '**' not in t
E
git status --short; cat docs/pilot-notes/patoz-2023-01.md summaries/patoz-2023-01.md
```

```
[('gaitpdb', [])]
122 699 492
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
?? docs/pilot-notes/patoz-2023-01.md
?? scripts
?? summaries/patoz-2023-01.md
# patoz-2023, Patoz et al. 2023

22 claims reproduced on the dataset and one partially; none is not reproduced
and none is blocked. 18 outcomes, all but the five on the selection of
participants and Table 1, rest on an assumption: the paper removed the turns at
[... 102 more lines not kept]
```

**Agent**

Both files are drafted. The summary runs to 122 words, over the 120 limit, so I'm trimming it and fixing one ambiguous "two of these" in the notes.

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/patoz-2023-01.md'
t=open(p).read()
h,a,b,c=t.strip().split("\n\n")
a=" ".join(a.split("\n"))
o="Two of these, `table2"; assert o in a
a=a.replace(o,"Two of the 18, `table2")
a=textwrap.fill(a,79,break_long_words=False,break_on_hyphens=False)
open(p,'w').write("\n\n".join((h,a,b,c))+"\n")
s="""Most of the paper's main findings held up in this data: at matched walking speed, people with Parkinson's disease had shorter stride and single support times and a less symmetric gait than controls. The shorter times came from two of the three source studies and did not appear in the largest. The peak total force was also larger, though narrowly, and the force curves did not differ, as reported. Greater variability of the gait phases held up only in part, with three of six measures significant, most likely because the paper does not describe how it identified the turns it removed. Relative phase durations and stride time variability were similar between groups, as reported."""
open('summaries/patoz-2023-01.md','w').write(s+"\n"); print(len(s.split()))
E
head -12 docs/pilot-notes/patoz-2023-01.md; git status --short docs summaries attempts claims entries
```

```
114
# patoz-2023, Patoz et al. 2023

22 claims reproduced on the dataset and one partially; none is not reproduced
and none is blocked. 18 outcomes, all but the five on the selection of
participants and Table 1, rest on an assumption: the paper removed the turns at
the ends of the corridor by hand, and here a rule finds them from the stride
pattern. Two of the 18, `table2-temporal-variability` and
`table4-force-variability`, also rest on taking the coefficient of variation
(CV) over the strides of both feet pooled. Both verification rounds agreed with
all 23 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.0, the only version. The paper, Patoz et al.,
"Isolating the speed factor is crucial in gait analysis for Parkinson's
?? docs/pilot-notes/patoz-2023-01.md
?? summaries/patoz-2023-01.md
```

**Agent**

I wrote the notes (`docs/pilot-notes/patoz-2023-01.md`) and the summary (`summaries/patoz-2023-01.md`). No other file changed, and nothing is committed.

`gaitpdb` has no entry in `targets/dandisets.json`. Its entry is in `targets/physionet.json`, where the `catalystneuro` field is empty, so the notes have no conversion sentence.

## Notes

# patoz-2023, Patoz et al. 2023

22 claims reproduced on the dataset and one partially; none is not reproduced and none is blocked. 18 outcomes, all but the five on the selection of participants and Table 1, rest on an assumption: the paper removed the turns at the ends of the corridor by hand, and here a rule finds them from the stride pattern. Two of the 18, `table2-temporal-variability` and `table4-force-variability`, also rest on taking the coefficient of variation (CV) over the strides of both feet pooled. Both verification rounds agreed with all 23 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0, the only version. The paper, Patoz et al., "Isolating the speed factor is crucial in gait analysis for Parkinson's disease" (Frontiers in Neuroscience, doi:10.3389/fnins.2023.1119390), compares 54 people with Parkinson's disease (PD) and 39 controls who walked at 1.0 to 1.3 m/s, and reports that at matched speed PD patients have shorter stride and single support times, a larger peak of the total vertical force, and more variable and less symmetric gait, with similar relative times and force curves. The claims were written from the full text without the figure images; the paper lists no supplement and links no analysis code. Every claim could be tested. The selection gives 54 PD and 41 controls with the bounds excluded. Stride time is 1071 ms in PD against 1108 ms (p = 0.031) and single support 380 against 396 ms (p = 0.025), but the three source studies differ: in Si, the largest, both differences go the other way without reaching significance (+24 ms, p = 0.23, and +17 ms, p = 0.057). With study taken into account both stay significant (p = 0.008 and 0.014). The symmetry indices of single support, double support and stance times and of the two force peaks are larger in PD in all 31 settings of the turn rule. The peak of the total force is larger in PD (1.85 against 1.75 body weights, p = 0.031) but stays near the threshold, and the absence of a difference in stride time symmetry (p = 0.084) is fragile, with p at most 0.05 in 4 of the 31 settings and 0.049 once false contacts in swing are removed. `table2-temporal-variability` is partial because all six CVs are larger in PD but only three significantly; the count is zero to three over 27 combinations of the rule's settings, and six when a fixed time around each turn is removed or with the 39 controls the paper probably used. With a CV per foot none of the six is significant in the main sample (two with the probable 39 controls), and `table4-force-variability` would be partial. The pooled reading was chosen after both results were seen and favours the paper; the paper's wording favours a CV per foot, while its printed CVs are nearer to pooling, and as pooling counts a constant difference between the feet as variability, the temporal claim's variation from stride to stride is not shown. Round 1 found that this choice and its effect had to be stated in the conclusions, that only one setting of the turn rule had been tested, that the paper's 39 controls are inferred and not known, and that the differences between studies needed stating; in reply the 31 settings, a table with study taken into account and the share of the pooled variance that lies between the feet were added. Round 2 found that the record left out the part of the paper's sentence that favours a CV per foot, that "none of the six" holds for the main sample only, and that the force curves and the second reading of the symmetry index had not been run over the 31 settings, as the record said; the text was corrected and the runs were added, with no outcome changed. The author asked a reader no questions. The author's run took about 32 minutes, and the notebook ran in about 1 minute at first and 82 s at the end. spm1d 0.4.6, the paper's version, is not on PyPI, so 0.5.1 was used, and the first draft of the attempt record had invalid YAML, which was fixed.

Two recordings are each filed under two people (critical). JuPt01_01 (PD) and JuCo26_01 (control) are identical, and the recording is the control's, as JuPt01's other walks load the sensors differently and with 1.6 times the force; GaPt17_02 and GaPt18_01 are also identical and match GaPt17's other walks. The usual walk of JuPt01 and the first of GaPt18 are therefore not in the dataset; JuPt01 is within the paper's speed range, but leaving that person out changes no pooled result. JuPt29_02 and JuPt29_03, two walks of one person, are identical too. Three sets of three participants, one from each study (GaPt32, JuPt20, SiPt25; GaCo11, JuCo02, SiCo04; GaCo12, JuCo03, SiCo03), agree in sex, age, height, weight and timed up and go, and are probably three people who took part in all three studies, which the files do not say, so the 166 rows may not be 166 people (major). The forces, described as newtons, are not calibrated to the person: the mean total force over a walk is a median of 1.28 times body weight and ranges from 0.81 to 1.95 (major). The speed of JuCo09 (1.051 m/s) does not fit its recording, giving 82 m for a walk that is over 100 m in other participants with this protocol; either the speed is wrong or the file is that of JuCo10, who has no recording (major). `format.txt` explains walk numbers 01 and 10 only, and in the Ju study, which tested rhythmic cues, walks 02 to 07 may not be free walking (major). The other findings on the data are minor. 40 recordings have no speed and 22 speeds have no recording. `demographics.txt` gives height in cm for Ju and in m for the others with no unit, and codes sex and group with no key; `demographics.html` spells the codes out but heads the height column "meters", which is wrong for Ju. The turns in the Si walks are a median of 37 m apart at the listed speeds, against 26 to 27 m in Ga and Ju, where the paper describes a 25 m corridor for all. In the paper, the 39 controls are probably those at 1.0 to 1.3 m/s, bounds included, without SiCo14, SiCo16 and SiCo17, the one of 5100 possible exclusions that gives Table 1's values for five variables; the paper mentions no exclusion. The cadence difference of 1.82 step/min is in strides per minute (3.64 in steps), the Methods take the total force peak during stance where the legend of Table 4 says double support, which the values fit, and the correlation of the UPDRS with speed is given for 54 people though SiPt07 has no UPDRS. The questions put to the paper's authors are whether and why the three controls were left out, which segments were removed as turns, whether the CV was taken per foot or over both feet, and how the two force peaks, strides with one maximum and contacts registered in swing were handled.

The author's points on the protocol: the selection criterion picks the range closest to 54 and 39 (bounds excluded) although Table 1 shows that the paper included the bounds, and the criterion was followed with the recovered sample as a variant; the rule that first readings decide does not cover details missing from the claims file's list, such as false contacts in swing, and the paper's text was taken literally with the cleaned version as a variant; the variability criterion covers one to six significant CVs but not none, which is what the per-foot reading gives; it does not say whether a reading may be chosen by the paper's own numbers, and only variables that no claim rests on were used, with the choice stated to come after the results; it is unclear whether `assumed` applies when every listed reading agrees but the turn rule is the author's own, and it was set on every gait claim; and it does not say whether to keep a recording filed under the wrong person, and the files were kept as deposited with a variant without JuPt01.

## Summary

Most of the paper's main findings held up in this data: at matched walking speed, people with Parkinson's disease had shorter stride and single support times and a less symmetric gait than controls. The shorter times came from two of the three source studies and did not appear in the largest. The peak total force was also larger, though narrowly, and the force curves did not differ, as reported. Greater variability of the gait phases held up only in part, with three of six measures significant, most likely because the paper does not describe how it identified the turns it removed. Relative phase durations and stride time variability were similar between groups, as reported.

## End of run

17 turns, 1 minutes, $1.03 at API prices, result: success.
