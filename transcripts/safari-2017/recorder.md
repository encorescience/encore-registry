# safari-2017 · recorder · run 51931401899

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "## $f"; cat $f; done; python tools/readme_row.py safari-2017; ls -la transcripts/safari-2017 summaries | head -60; cat docs/pilot-notes/knierim-2000-02.md | head -3; wc attempts/safari-2017-01.yaml claims/safari-2017.yaml transcripts/safari-2017/*.md
```

**Agent calls Bash**

```bash
cat attempts/safari-2017-01.yaml; grep -n -B5 -A40 '6739514' targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (41.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bedf6580-9150-40a9-bab6-2cfc6b6d9ca3/tool-results/b3b26kul3.txt

Preview (first 2KB):
## docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bedf6580-9150-40a9-bab6-2cfc6b6d9ca3/tool-results/bagq3s1cg.txt

Preview (first 2KB):
schema_version: 3
id: safari-2017-01
datasets:
- archive: figshare
  id: '6739514'
  version: '1'
  doi: 10.6084/m9.figshare.6739514.v1
  relation: primary
paper: doi:10.1038/s41598-017-12958-4
date: 2026-12-26
entry: safari-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/safari-2017.yaml
```

**Agent calls Bash**

```bash
cat transcripts/safari-2017/author-report.md
```

```
<persisted-output>
Output too large (73.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bedf6580-9150-40a9-bab6-2cfc6b6d9ca3/tool-results/bcuf8c88o.txt

Preview (first 2KB):
# Claims for Safari, Mirnajafi-Zadeh, Hioki & Tsumoto (2017), Scientific Reports 7,
# doi:10.1038/s41598-017-12958-4.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (pilot-20), Reader, steps 1 to 4.
#
# Text read: the version of record, full text with Methods and figure legends (PubMed Central
# JATS XML, PMC5630625), and its supplement (Supplementary Figures S1 to S5, text and the images
# of S1, S2 and S4 in the PDF). The main figures were not available as images, so nothing here is
# read from them beyond their legends.
#
# Code: the paper links none. The Methods name custom LabView acquisition, MATLAB (in vivo) and
# Igor 4.01 (slices), with no repository. No criterion below rests on code.
#
# Before writing, the reader also saw the registry's record that matched this paper to
# FIGSHARE:6739514 and quotes the archive's description (whole-cell recordings in vivo, mV, 20
# kHz), and one file name (Demo.zip) in the registry's listing. No data file was opened. The claims cover the
[... 14 more lines not kept]
```

```
The attempt on FIGSHARE:6739514 is finished: 1 of the paper's 34 claims could be tested, and it was not reproduced. The other 33 are blocked because the deposit does not hold the data they need. The entry passes its check with 0 errors, runs from a clean environment and is handed over. Nothing was committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `pyr-resting-potential-in-vivo` (-70.2 ± 1.8 mV) | **Not reproduced**, resting on assumptions: -57.2 mV under reading (a), -63.5 mV under reading (b), 4 cells |
| In vivo synaptic currents: `fig1c` to `fig1f`, `fig1ab-2ab`, `fig2c` to `fig2f`, `pipsc-saturated`, `fig3`, `figs4` (12) | Blocked, `data_missing` |
| Slices: `fig4c` to `fig4f`, `fig4ab-5ab`, `fig5cf`, `fig5-pipsc-not-different`, `fig6`, `figs3`, `figs5`, `pyr-resting-potential-slices` (11) | Blocked, `data_missing` |
| Light responses and histology: `figs1`, `figs1l`, `figs2ef` (3) | Blocked, `data_missing` |
| Visual responses under manipulation: `fig7`, `fig8a`, four `fig8c`, `fig8-pv-solo-som-chorus` (7) | Blocked, `data_missing` |

The resting-potential test is weak. With the paper's spread, a mean of 4 cells would land within 1.8 mV of the true mean only 38% of the time. The 5th percentile of the traces averages -70.4 mV, so the result depends on what is called rest.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **Content:** the deposit has 36 in vivo membrane-potential traces (7 PV, 10 SST, 19 pyramidal) and nothing else recorded for the paper. There are no currents, stimulus times, condition labels, cell identifiers or series resistance.
- **Scale:** six of the 19 pyramidal recordings are not in mV as stated, and one factor does not repair them all.
- **Cell counts:** the authors' own table counts 8 pyramidal, 4 PV and 5 SST neurons, fewer than the paper reports.
[... 30 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bedf6580-9150-40a9-bab6-2cfc6b6d9ca3/tool-results/b3b26kul3.txt"
}
```

```
1	## docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '75,330p' attempts/safari-2017-01.yaml | cut -c1-1500 | head -c 28000
```

```
the spikes themselves (cell finding-light).
- claim: figs2ef-chr2-expression-specific
  outcome: blocked
  blocked_by: data_missing
  notes: The deposit holds no immunofluorescence images or cell counts.
- claim: fig2c-pipsc-amplitude-in-vivo
  outcome: blocked
  blocked_by: data_missing
  notes: The claim needs voltage-clamp currents of pyramidal cells. All 36 recordings in the deposit are
    membrane potentials (cell finding-contents and the data check), and the paper says its data are available
    on request only.
- claim: fig2d-pipsc-slope-in-vivo
  outcome: blocked
  blocked_by: data_missing
  notes: The claim needs voltage-clamp currents of pyramidal cells. All 36 recordings in the deposit are
    membrane potentials (cell finding-contents and the data check), and the paper says its data are available
    on request only.
- claim: fig2e-pipsc-decay-in-vivo
  outcome: blocked
  blocked_by: data_missing
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '30,120p' claims/safari-2017.yaml; grep -nE '^ *(- id|statement|  source|figure|location):' claims/safari-2017.yaml | cut -c1-300
```

```
# - Population IPSCs (pIPSC): 1 ms, 473 nm light. In vivo 12 PV, 11 SOM and 13 VGAT mouse Pyr
#   cells (18 mW/mm2, 20 in part of the experiments,
#   about 200 x 200 x 400 um); slices 15 PV and 13 SOM (LED, 20 mW/mm2).
# - Visual responses in vivo, current clamp: square-wave gratings moving in 12 directions (30
#   degree steps; 0.05 cycle/degree, 10-20 degree/s), 2 s before, 2 s during, 2 s after, 4-6 times
#   in shuffled order, before, during and after the interneuron was suppressed or activated by
#   injected current. 18 mice (4 PV-, 3 VGAT-, 11 SOM-ChR2-YFP) gave 18 pairs, namely 3 PV/FS and
#   5 SOM suppressed, 4 PV/FS and 6 SOM activated. Fast-spiking (FS) cells of VGAT-ChR2-YFP mice
#   are counted with PV cells.
#
# Exclusions the paper states, which apply to every claim. In vivo, series resistance above 25
# MOhm or changing by more than 20%. Slices, resting potential more positive than -50 mV, series
# resistance above 25 MOhm, or a 20% change in any of these.
#
# Tolerances are the paper's SEM where it gives one, otherwise 10% of the value; any other is
# explained in the criterion.
#
# Inconsistencies in the paper, kept as printed:
# - The Discussion says the slice pIPSCs of PV and SOM connections did not differ significantly,
#   but the slice means and SEMs in the Results are far apart for amplitude, rising slope and
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/safari-2017; wc -c transcripts/safari-2017/*-report.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '6739514' in json.dumps(o.get('id',o.get('dandiset',''))): print(json.dumps(o,indent=1)[:5000])
        for k,v in o.items():
            if '6739514' in k: print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(d)
E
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
 4286 transcripts/safari-2017/author-report.md
 2825 transcripts/safari-2017/author-revise-1-report.md
 2408 transcripts/safari-2017/author-revise-2-report.md
 2776 transcripts/safari-2017/claims-check-report.md
 2802 transcripts/safari-2017/claims-report.md
 8971 transcripts/safari-2017/verifier-1-report.md
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/safari-2017; for f in claims-report claims-check-report verifier-1-report; do echo "#### $f"; cat $f.md; done
```

```
#### claims-report
I wrote `claims/safari-2017.yaml` with 34 claims. The quote checker reports 34 quotes, 12 statistical values and 0 problems. Nothing is committed.

**Text read**
- I read the version of record in full (PMC5630625), including Methods, legends and Supplementary Figures S1 to S5.
- The numbers in Figure S2e and S2f exist only in the image, so I read them there.
- There is no PDF of the main paper, so Figures 1 to 8 were read from their legends and the Results only.
- The paper links no code.

**Exposure to the dataset**
- I opened no data files.
- I did see the registry's match record, which quotes the archive description, and one file name (`Demo.zip`). The opening comment says so.

**Counts**

| Claims | Quotes | Statistics | Expected values | Criteria |
|---|---|---|---|---|
| 34 | 34 | 12 | 30 | 34 |

**Details left open, with the readings named**
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/safari-2017; for f in author-revise-1-report verifier-2-report author-revise-2-report; do echo "#### $f"; cat $f.md; done
```

```
/bin/bash: line 1: cd: transcripts/safari-2017: No such file or directory
#### author-revise-1-report
I've answered every point in the round-1 report, and no outcome changed: 1 claim is not reproduced and 33 are blocked. The verifier gave the same outcome for all 34. `python tools/entry.py all entries/safari-2017` passes with 0 errors, and the round is recorded under `verifications`.

**What the new analysis settled**
- **Which cell each recording belongs to (B1, C1):** 98% of the rows in the authors' `AP.sav` match a spike in exactly one recording, which gives each recording a neuron number.
    - PV 06-11, SST 06-24 and pyramidal 07-23 each hold two neurons.
    - The four pyramidal cells behind the resting potential are one neuron each, so that result no longer assumes that one date is one cell.
- **Scale of the six excluded recordings (B4, C2):** `AP.sav` can't settle it, because it holds the same unscaled values under the label mV/ms.
- **Light responses (B2, C5):** I added 5, 10 and 30 ms spike counts and a millisecond-scale plot.
    - The extra spikes are real, with two or three within 10 ms in every event. This runs against "single spike" but doesn't refute it, since the pulse settings are unknown.
    - Both blocking reasons are now stated. `blocked_by` stays `data_missing`, because the PV cells, ten of the 11 SOM cells and the ChR2-negative cells are absent.
- **The 07-06 pair (B8, C6):** I added responses per grating for both cells. The interneuron fires about 35% fewer spikes in the second and third recordings but isn't silenced. The pyramidal cell shows no significant change. The text now says a manipulation can't be excluded.

**Corrections**
- **Resting potential (B3, B5, B6, B7):**
    - Reading (b) is now said to lean towards the paper's value, and the paper's 6 s cycle is shown as a variant (-59.8 mV).
    - The miss under reading (a) is said to depend on recording 07-12_13.
    - The 5th percentile is said not to support the claim.
    - Injected
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
n=$(grep -n '^findings:' attempts/safari-2017-01.yaml | cut -d: -f1); tail -n +$((n+52)) attempts/safari-2017-01.yaml | head -c 29000
```

```
grep: attempts/safari-2017-01.yaml: No such file or directory
tail: cannot open 'attempts/safari-2017-01.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
grep -rln '6739514' --include=*.json --include=*.yaml --include=*.md . | head -20; grep -n -A25 -i 'figshare:6739514\|"6739514"' targets/dandisets.json | cut -c1-600 | head -60; cat summaries/README.md; for f in adams-2017-01 aimon-2019-01 armstrong-2026-01 bouchard-2013-01; do echo "## $f"; cat summaries/$f.md; done; sed -n '901,1215p' claims/safari-2017.yaml | grep -A7 -E '^- id'; grep -L zzz $(grep -l '33 .*blocked\|One claim not reproduced' docs/pilot-notes/*.md) | head
```

```
./author-revise-2.md
./author.md
./claims.md
./verifier-2.md
./claims-check.md
./verifier-1.md
./author-revise-1.md
./author-report.md
grep: targets/dandisets.json: No such file or directory
cat: summaries/README.md: No such file or directory
## adams-2017-01
cat: summaries/adams-2017-01.md: No such file or directory
## aimon-2019-01
cat: summaries/aimon-2019-01.md: No such file or directory
## armstrong-2026-01
cat: summaries/armstrong-2026-01.md: No such file or directory
## bouchard-2013-01
cat: summaries/bouchard-2013-01.md: No such file or directory
sed: can't read claims/safari-2017.yaml: No such file or directory
grep: docs/pilot-notes/*.md: No such file or directory
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  n=$(grep -n '^findings:' attempts/safari-2017-01.yaml | cut -d: -f1); m=$(grep -nE '^verifications:|^[a-z_]+:' attempts/safari-2017-01.yaml); echo "$m"; tail -n +$((n+50)) attempts/safari-2017-01.yaml | head -120; tail -60 attempts/safari-2017-01.yaml
```

```
1:schema_version: 3
2:id: safari-2017-01
3:datasets:
9:paper: doi:10.1038/s41598-017-12958-4
10:date: 2026-12-26
11:entry: safari-2017
12:provenance:
23:outcomes:
292:findings:
364:verifications:
  severity: minor
  notebook: reproduce_safari_2017.ipynb
  output: finding-schedule
- kind: other
  about: data
  statement: SST/06-24_4 falls from about -43 to -56 mV and has no spikes after 17.2 s of its 51 s, and
    the spike peaks of PV/07-13_3 fall from -6 to -35 mV during the recording. The deposit notes neither.
  severity: minor
  notebook: reproduce_safari_2017.ipynb
  output: finding-states
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rl '6739514' --include=*.json --include=*.yaml . | head; grep -n -i -A25 'figshare:6739514' targets/dandisets.json | cut -c1-600 | head -60; head -c 700 targets/dandisets.json; cat summaries/README.md; for f in adams-2017-01 aimon-2019-01 armstrong-2026-01 bouchard-2013-01; do echo "## $f"; cat summaries/$f.md; done; sed -n '901,1215p' claims/safari-2017.yaml | grep -A7 -E '^- id'; grep -l '33 blocked\|33 are blocked' docs/pilot-notes/*.md | head -3
```

```
grep: ./.mcp.json: Permission denied
./entries/safari-2017/entry.yaml
./targets/figshare.json
./papers/manifest.yaml
./papers/match/figshare-6739514.yaml
./papers/datasets/safari-2017.yaml
./attempts/safari-2017-01.yaml
./claims/safari-2017.yaml
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 698,
  "with_a_paper": 425,
  "with_a_published_version": 376,
  "papers": 411,
  "converted_by_catalystneuro": 52
 },
 "targets": [
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/figshare.json'))
for t in d['targets']:
    if '6739514' in json.dumps(t): print(json.dumps(t,indent=1)[:4000])
print('6739514' in open('targets/dandisets.json').read())
E
sed -n '325,345p' attempts/safari-2017-01.yaml; sed -n '52,78p' attempts/safari-2017-01.yaml; grep -n 'safari' targets/dandisets.json; grep -n -i 'relation\|title' claims/safari-2017.yaml transcripts/safari-2017/*report.md | head; cat docs/pilot-notes/gao-2025-03.md | head -30; grep -l 'FIGSHARE\|figshare' $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -400) | head; git status --short
```

```
{
 "id": "6739514",
 "name": "Electrophysiological Profiling of Neocortical Neural Subtypes: The in-Vivo whole cell patch-clamp data",
 "url": "https://figshare.com/articles/dataset/Electrophysiological_Profiling_of_Neocortical_Neural_Subtypes_The_in-Vivo_whole_cell_patch-clamp_data/6739514",
 "doi": "10.6084/m9.figshare.6739514.v1",
 "published_version": "1",
 "versions": 1,
 "item_type": "dataset",
 "published": "2018-10-31",
 "license": null,
 "asset_count": 9,
 "size_gb": 0.1556,
 "data_standards": [
  "PDF",
  "sav",
  "zip"
 ],
 "files": [
  {
   "path": "Demo.zip",
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/safari-2017-01.md <<'E'
# safari-2017, Safari et al. 2017

No claim reproduced, none partially, one not reproduced and 33 blocked, all 33
for missing data. The one tested outcome, `pyr-resting-potential-in-vivo`,
rests on assumptions. Both verification rounds agreed with all 34 outcomes, and
nothing was proposed after the second, so there was no third round. It pins
version 1, the only version. The paper, Safari, Mirnajafi-Zadeh, Hioki and
Tsumoto, "Parvalbumin-expressing interneurons can act solo while
somatostatin-expressing interneurons act in chorus in most cases on cortical
pyramidal cells" (Scientific Reports 7), records pairs of interneurons and
pyramidal cells in layer 2/3 of mouse visual cortex, in vivo and in slices, and
reports that single PV neurons evoke larger and faster unitary IPSCs than single
SOM neurons, that light on many SOM neurons evokes large population IPSCs, and
that suppressing or activating a single PV or fast-spiking neuron changes the
visual responses of its pyramidal cell in 6 of 7 pairs, where a single SOM
neuron has no significant effect in 8 of 11. The claims were written from the
version of record and its supplement, with the main figures read only from their
legends; the paper links no code. The deposit holds membrane potentials recorded
in vivo, so the claims on synaptic currents, slices, histology and responses
during manipulation of an interneuron are blocked, and only the mean resting
potential of pyramidal cells in vivo could be tested. Over 4 cells (13
recordings) it is -57.2 mV (SEM 7.1) in the first 1 s and -63.5 mV (SEM 3.3)
between gratings, against -70.2 +/- 1.8 mV in 16 cells, and neither reading is
within tolerance in the main result or in six variants. The test is weak: with
the paper's spread, the mean of 4 cells would fall within 1.8 mV of the true
mean with probability 0.38, the first reading depends on one recording near -30
mV, and the injected current, series resistance and junction potential are
unknown. The 5th percentile of the traces averages -70.4 mV, but it is not a
reading of the criterion and is not used as support. Round 1 found that taking
one date as one cell conflicted with the spike counts in `AP.sav`, that the
light events in two SST recordings were under-reported and that the grating
times were inferred from the same traces they were applied to; in reply the
recordings were matched to the authors' neuron numbers by their spikes, which
confirmed the four cells, and spike counts per event and responses per grating
were added. Round 2 found a wrong number and sentences that went beyond the
outputs, among them that the 4 s visual cycle conflicts with the Methods, which
were corrected. The notebook runs in about 20 s, and no run failed; the first
draft gave the number of claims as 31, which was corrected to 34.

The deposit holds 36 membrane-potential recordings (7 PV, 10 SST and 19
pyramidal), and the paper's synaptic currents, slice recordings, light-pulse
times, immunofluorescence counts and recordings during manipulation of an
interneuron are not in it (major); by the archive's description the files of
`in_vitro.zip` are cells of the Allen Cell Types Database. Each file holds one
trace and its sampling rate, with no animal, cell, stimulus times or directions,
injected current, condition or series resistance (major). The neuron numbers of
`AP.sav` can be linked to the files only by matching spikes, which shows that
three dates hold two neurons of one type, and four pyramidal recordings are
consistent with being simultaneous with the interneuron recording of the same
name, which the deposit does not say. Six of the 19 pyramidal recordings are not
in mV, the unit the archive states: their medians are -6.6 to -0.5 and their
spikes 4 to 13 units high, against 33 to 100 in the others, and no single factor
repairs them all (major). `AP.sav` counts 8 pyramidal, 4 PV and 5 SST neurons,
where the paper reports 16 pyramidal cells for the resting potential and 7 PV/FS
and 11 SOM pairs in Figure 8, and nothing says which of the paper's cells are
deposited (major). Two SST recordings of one neuron contain 24 unmarked events
each, in pairs 500 ms apart every 6.04 s, consistent with the laser protocol of
Figure S1; each event has 2 or 3 spikes within 10 ms, which runs against the
paper's single spike but does not refute it, as the pulse settings are unknown.
The visual responses recur every 4 s, a schedule the files do not give, and one
SST recording stops spiking after 17.2 s of its 51 s while the spike peaks of
one PV recording fall from -6 to -35 mV, neither of which is noted (all minor).
In the paper, the Discussion says the light-evoked currents of PV and SOM
connections did not differ significantly in slices, where the Results give 913
+/- 57 against 447 +/- 47 pA. One question is put to the paper's authors: how
the resting potential was measured, whether it was corrected for the liquid
junction potential, and which 16 cells it covers.

The author's points on the protocol: it does not say when a test on a small,
unidentified subset should be blocked and when judged, and the criterion was
applied with the weakness recorded; step 1.6 covers assumptions about the
paper's methods but not about undocumented data such as cell identity or
stimulus times, and both were marked `assumed`; it does not say what to do with
partial evidence for a blocked claim, and `figs1-light-selective-spikes` was
left blocked with its evidence kept; no rule covers what `measured` holds when
no reading matches, and the first reading listed was given; `relation` has no
value for a deposit made for a later study that reuses the paper's recordings,
and `primary` was kept; and the finding kinds have none for a stimulus protocol
that differs from the Methods, so `other` with `about: data` was used.
E
cat > summaries/safari-2017-01.md <<'E'
The paper's main findings could not be tested in this data. It reports that single parvalbumin (PV) interneurons strongly inhibit pyramidal cells and change their visual responses, while single somatostatin (SOM) interneurons mostly have little effect and act together. The dataset holds only membrane-potential recordings made in vivo, without the paper's synaptic currents or slice recordings, and marks no recording made while an interneuron was suppressed or activated. The one claim tested, a methods detail on the resting potential of pyramidal cells in vivo, did not reproduce. That test is weak, as it rests on 4 cells against the paper's 16 and the paper does not say how rest was measured.
E
wc -w summaries/safari-2017-01.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/safari-2017-01.md summaries/safari-2017-01.md; awk 'length>80' docs/pilot-notes/safari-2017-01.md; grep -n '913\|slope\|diffuse' claims/safari-2017.yaml | sed -n '1,60p' | grep -i '913'; git status --short docs summaries
```

```
111 summaries/safari-2017-01.md
806:    charge of pIPSCs were 913 ± 57 pA, 241 ± 18 pA/ms, 32.8 ± 5.6 ms and 36.7 ± 2.3 pC for the 15
811:    value: 913
866:    the differences are reported either way. The means and SEMs in the Results (913 ± 57 against 447
?? docs/pilot-notes/safari-2017-01.md
?? summaries/safari-2017-01.md
```

**Agent**

# safari-2017, Safari et al. 2017

No claim reproduced, none partially, one not reproduced and 33 blocked, all 33 for missing data. The one tested outcome, `pyr-resting-potential-in-vivo`, rests on assumptions. Both verification rounds agreed with all 34 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only version. The paper, Safari, Mirnajafi-Zadeh, Hioki and Tsumoto, "Parvalbumin-expressing interneurons can act solo while somatostatin-expressing interneurons act in chorus in most cases on cortical pyramidal cells" (Scientific Reports 7), records pairs of interneurons and pyramidal cells in layer 2/3 of mouse visual cortex, in vivo and in slices, and reports that single PV neurons evoke larger and faster unitary IPSCs than single SOM neurons, that light on many SOM neurons evokes large population IPSCs, and that suppressing or activating a single PV or fast-spiking neuron changes the visual responses of its pyramidal cell in 6 of 7 pairs, where a single SOM neuron has no significant effect in 8 of 11. The claims were written from the version of record and its supplement, with the main figures read only from their legends; the paper links no code. The deposit holds membrane potentials recorded in vivo, so the claims on synaptic currents, slices, histology and responses during manipulation of an interneuron are blocked, and only the mean resting potential of pyramidal cells in vivo could be tested. Over 4 cells (13 recordings) it is -57.2 mV (SEM 7.1) in the first 1 s and -63.5 mV (SEM 3.3) between gratings, against -70.2 +/- 1.8 mV in 16 cells, and neither reading is within tolerance in the main result or in six variants. The test is weak: with the paper's spread, the mean of 4 cells would fall within 1.8 mV of the true mean with probability 0.38, the first reading depends on one recording near -30 mV, and the injected current, series resistance and junction potential are unknown. The 5th percentile of the traces averages -70.4 mV, but it is not a reading of the criterion and is not used as support. Round 1 found that taking one date as one cell conflicted with the spike counts in `AP.sav`, that the light events in two SST recordings were under-reported and that the grating times were inferred from the same traces they were applied to; in reply the recordings were matched to the authors' neuron numbers by their spikes, which confirmed the four cells, and spike counts per event and responses per grating were added. Round 2 found a wrong number and sentences that went beyond the outputs, among them that the 4 s visual cycle conflicts with the Methods, which were corrected. The notebook runs in about 20 s, and no run failed; the first draft gave the number of claims as 31, which was corrected to 34.

The deposit holds 36 membrane-potential recordings (7 PV, 10 SST and 19 pyramidal), and the paper's synaptic currents, slice recordings, light-pulse times, immunofluorescence counts and recordings during manipulation of an interneuron are not in it (major); by the archive's description the files of `in_vitro.zip` are cells of the Allen Cell Types Database. Each file holds one trace and its sampling rate, with no animal, cell, stimulus times or directions, injected current, condition or series resistance (major). The neuron numbers of `AP.sav` can be linked to the files only by matching spikes, which shows that three dates hold two neurons of one type, and four pyramidal recordings are consistent with being simultaneous with the interneuron recording of the same name, which the deposit does not say. Six of the 19 pyramidal recordings are not in mV, the unit the archive states: their medians are -6.6 to -0.5 and their spikes 4 to 13 units high, against 33 to 100 in the others, and no single factor repairs them all (major). `AP.sav` counts 8 pyramidal, 4 PV and 5 SST neurons, where the paper reports 16 pyramidal cells for the resting potential and 7 PV/FS and 11 SOM pairs in Figure 8, and nothing says which of the paper's cells are deposited (major). Two SST recordings of one neuron contain 24 unmarked events each, in pairs 500 ms apart every 6.04 s, consistent with the laser protocol of Figure S1; each event has 2 or 3 spikes within 10 ms, which runs against the paper's single spike but does not refute it, as the pulse settings are unknown. The visual responses recur every 4 s, a schedule the files do not give, and one SST recording stops spiking after 17.2 s of its 51 s while the spike peaks of one PV recording fall from -6 to -35 mV, neither of which is noted (all minor). In the paper, the Discussion says the light-evoked currents of PV and SOM connections did not differ significantly in slices, where the Results give 913 +/- 57 against 447 +/- 47 pA. One question is put to the paper's authors: how the resting potential was measured, whether it was corrected for the liquid junction potential, and which 16 cells it covers.

The author's points on the protocol: it does not say when a test on a small, unidentified subset should be blocked and when judged, and the criterion was applied with the weakness recorded; step 1.6 covers assumptions about the paper's methods but not about undocumented data such as cell identity or stimulus times, and both were marked `assumed`; it does not say what to do with partial evidence for a blocked claim, and `figs1-light-selective-spikes` was left blocked with its evidence kept; no rule covers what `measured` holds when no reading matches, and the first reading listed was given; `relation` has no value for a deposit made for a later study that reuses the paper's recordings, and `primary` was kept; and the finding kinds have none for a stimulus protocol that differs from the Methods, so `other` with `about: data` was used.

---

The paper's main findings could not be tested in this data. It reports that single parvalbumin (PV) interneurons strongly inhibit pyramidal cells and change their visual responses, while single somatostatin (SOM) interneurons mostly have little effect and act together. The dataset holds only membrane-potential recordings made in vivo, without the paper's synaptic currents or slice recordings, and marks no recording made while an interneuron was suppressed or activated. The one claim tested, a methods detail on the resting potential of pyramidal cells in vivo, did not reproduce. That test is weak, as it rests on 4 cells against the paper's 16 and the paper does not say how rest was measured.

## End of run

17 turns, 1 minutes, $0.80 at API prices, result: success.
