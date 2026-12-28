# henze-2000 · recorder · run 52181953318

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md | head -5; python tools/readme_row.py henze-2000; ls transcripts/henze-2000 summaries | head -60; wc attempts/henze-2000-01.yaml claims/henze-2000.yaml transcripts/henze-2000/*-report.md
```

**Agent calls Bash**

```bash
cat attempts/henze-2000-01.yaml
```

**Agent calls Bash**

```bash
cat claims/henze-2000.yaml; grep -n -i -B12 -A25 'hc-1"' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat transcripts/henze-2000/author-report.md
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4ad8b2-3b83-4802-8985-e5a766623866/tool-results/b653h3c9x.txt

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
Output too large (52KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4ad8b2-3b83-4802-8985-e5a766623866/tool-results/b5d34y3bg.txt

Preview (first 2KB):
schema_version: 3
id: henze-2000-01
datasets:
- archive: crcns
  id: hc-1
  version: unversioned
  doi: 10.6080/K02Z13FP
  relation: primary
paper: doi:10.1152/jn.2000.84.1.390
date: 2026-11-09
entry: henze-2000
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4ad8b2-3b83-4802-8985-e5a766623866/tool-results/b70qtsldn.txt

Preview (first 2KB):
# Claims for Henze, Borhegyi, Csicsvari, Mamiya, Harris & Buzsaki (2000), J Neurophysiol 84:390-400,
# "Intracellular Features Predicted by Extracellular Recordings in the Hippocampus In Vivo",
# doi:10.1152/jn.2000.84.1.390, on CRCNS data set hc-1 (doi:10.6080/K02Z13FP).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-13.
#
# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF):
# Introduction, Methods, Results, Discussion and the legends of Figures 1 to 8. The paper has no
# supplement and links no analysis code, so no code was read. The PDF could not be rendered here
# (no renderer installed), so values printed only inside figures were not read. The extracted
# text prints the signs =, <, >, plus/minus and "approximately" as a replacement character; they
# were read from the PDF's content streams, where they are glyphs of the Universal-GreekwithMathPi
# font ("5" is =, "6" is plus/minus, "," is <, "." is >, ";" is approx.) and of
# MathematicalPi-One ("#" is less or equal, "$" is greater or equal). So: start 0.01 +/- 0.02 (SD)
# ms and end 0.02 +/- 0.14 ms earlier; durations 1.28 +/- 0.18 and 1.27 +/- 0.19 ms; "R = 0.66,
# P < 0.03"; negative peak 0.20 +/- 0.08 ms before the intracellular peak; Fig. 4D "R = 0.40;
[... 8 more lines not kept]
```

```
I finished steps 1 to 5 and ran the handover (step 6). The entry is `entries/henze-2000/` (helper `hc1.py`, notebook `reproduce_henze_2000.ipynb`) and the record is `attempts/henze-2000-01.yaml`. `tools/entry.py all` gave 0 errors and the notebook ran from a clean environment in 532 s. I did not change the claims file, did not add any reader questions, and did not commit.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| sample-cells | not reproduced: 21 tetrode cells, not 33; all 21 have a resting potential below -55 mV; none has a cell-type label |
| fig1c-start-end-timing | not reproduced: the start lead is outside 0.01 ± 0.02 ms under all 16 readings |
| ap-duration-match | reproduced under 6 of 16 readings (1.38 and 1.28 ms) |
| duration-correlation | partially reproduced: R 0.76 to 0.94 with P < 0.03; no reading gives R near 0.66 with P < 0.03 |
| neg-peak-precedes-intra-peak | reproduced: 0.207 ± 0.094 ms over 8 cells |
| fig1c-derivative-mismatch | reproduced: holds in 7 of 8 cells |
| notch-and-ahp-landmarks | not reproduced |
| fig2-interneuron-narrow | blocked, metadata_insufficient |
| fig3b-latency-vs-amplitude | reproduced: r -0.70, P 0.0006; dendritic median latency above somatic |
| fig3a-example-pair | blocked, metadata_insufficient: two candidate pairs, neither matches |
| fig3c-backprop-velocity | not reproduced: 0.23 to 0.49 m/s with all spikes |
| fig4bc-burst-attenuation | reproduced, `assumed: true`: 9 of 17 cells, which depends on how cells are selected |
| fig4d-amplitude-correlation | reproduced: two cells give R 0.367 and 0.431 |
| fig5, theta-higher-rates, fig6, tetrode-cell-count-estimate, silent-cells-inference, fig8 | blocked, data_missing |
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,400p attempts/henze-2000-01.yaml | head -c 28000
```

```
- claim: fig1c-start-end-timing
  outcome: not_reproduced
  notebook: reproduce_henze_2000.ipynb
  output: claim:fig1c-start-end-timing
  measured:
  - -0.023
  - 0.64
  notes: Thirteen somatic tetrode cells qualify under rule S3 (the paper has 11). Over the 16 readings
    (O2 x O4) the mean start lead ranges from -0.190 to +0.270 ms and is never within 0.01 +/- 0.02 ms;
    the end lead is within 0.02 +/- 0.14 ms under 4 readings. Under rules S1, S2 and S4 (8, 14 and 9 cells)
    no reading puts the start lead in tolerance either, so the outcome does not depend on the rule. Measured
    values are those of the first reading (all spikes, dV/dt start, 2 SD start, return to threshold).
    The files are sampled at 10 or 20 kHz, a step of 0.1 or 0.05 ms, so a start difference of 0.01 +/-
    0.02 ms cannot be resolved from single samples; the averaged waveforms were interpolated to a 5 us
    grid.
  deviations:
  - 13 somatic cells, where the paper has 11. Somatic and dendritic are classified from each cell's averaged
    AP by the paper's rule (Results, "lack of a fast afterhyperpolarization and/or an action potential
    peak value <0 mV") with a 10 mV allowance for the electrode offset (rule S3), an assumption. The data
    set gives the offset for 2 of the 21 tetrode cells, and the rule applied to uncorrected potentials
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,1000p attempts/henze-2000-01.yaml | tail -c +28001 | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +2000 claims/henze-2000.yaml | head -c 28000
```

```
same "$" glyph as in ">= 13" and ">= 60 uV"); neighbouring-shank cases "< 0.5%" of units; dendritic
# recordings have an action potential peak "< 0 mV"; resting potentials "more negative than -55 mV".
#
# Data the paper used. (1) Anesthetized experiments: 30 Sprague-Dawley rats (350 to 450 g),
# urethane 1.5 g/kg. A wire tetrode (four 13-um nichrome wires; in five rats a single 60-um wire)
# in the CA1 pyramidal layer, and a sharp micropipette (1 M potassium acetate, 2% biocytin)
# advanced near it at a 10 degree angle. Extracellular signals amplified 1,000 to 8,000 times and
# filtered 1 Hz to 3 kHz; all signals sampled at 10, 20, 25 or 50 kHz at 12 or 16 bit. Stable
# recordings from 33 neurons; 22 kept for analysis (resting potential more negative than -55 mV
# and satisfactory biocytin labelling): 21 pyramidal cells and one basket interneuron. Of the
# pyramidal cells, 11 were somatic and 9 dendritic impalements (dendritic: no fast
# afterhyperpolarization and/or an action potential peak below 0 mV), and one cell with an
# atypical large initial positivity was left out of the group analysis. Five further pairs were
# recorded with the single wire. Some cells received depolarizing current steps (e.g. 0.6 nA,
# 350 ms). Histology gave the distance from the tetrode tip to the soma for 19 pyramidal cells.
# Some anesthetized recordings used two-shank silicon probes with six sites per shank (25-um
# vertical, 150-um horizontal spacing) with an intracellular recording (Fig. 7). Measured
# variables: membrane potential, injected current, wideband extracellular potential on 4 (tetrode)
# or 12 (silicon probe) channels.
# (2) Behaving animals: recordings from 19 rats with wire tetrodes or silicon probes during sleep
[... 397 more lines not kept]
```

```
d13521's README gives 10 kHz against 20 kHz in its
    xml, and the d1392101/02 pair overlaps at 0.54 (problem 8; the helper now uses d6811's three channels,
    the notebook checks d13521's rate against its AP duration and shows D13921's measures from each file
    alone).
  results:
  - claim: sample-cells
    agrees: true
    outcome: not_reproduced
    reason: 21 tetrode folders against 33 +/- 3.3. The kept count (21) and pyramidal count (21) are within
      tolerance, but no tetrode interneuron is labelled (0 against 1). The criterion's partial outcome
      needs the total too. Every tetrode folder passes the -55 mV rule, so the deposit looks like a curated
      subset. The paper's Fig. 6A labels a cell D107 that has no folder in the archive.
    response: Outcome kept. The conclusion and notes now say that the deposit looks like a selection (all
      folders pass the -55 mV rule, D107 has no folder), and a selection_undocumented finding records
      it.
  - claim: fig1c-start-end-timing
    agrees: true
    outcome: not_reproduced
    reason: 0 of 16 readings put both means in tolerance. The start lead runs from -0.17 to +0.16 ms against
      0.01 +/- 0.02. This uses 8 somatic cells, not the paper's 11, and the cell set is doubtful (problem
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30000 claims/henze-2000.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v.lower() in('hc-1','crcns:hc-1') for v in o.values()): print(json.dumps(o,indent=1)[:5000]);return
        for k,v in o.items():
            if k.lower() in('hc-1','crcns:hc-1'): print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(d)
E
python tools/readme_row.py henze-2000; ls transcripts/henze-2000; ls summaries|tail -5; wc -w docs/pilot-notes/*.md | tail -8
```

```
the cells beyond 50 um have below 60 uV, and no cell beyond 140 um has an averaged spike
    above 2 SD of the averaged noise (a standard detection rule, the paper names none).
    Partially reproduced when the correlation holds but a threshold part does not.
- id: tetrode-cell-count-estimate
  statement: With a CA1 density of 300,000 cells/mm3 and a 60-um thick layer, a tetrode can record
    spikes above 60 uV from cells within 50 um (a cylinder of 4.71 x 10-4 mm3, 141 cells, at
    least 13 of them displaced by the tetrode), and in principle from 1,108 neurons within 140 um.
  source: Results, Field measurements of action potentials, paragraph 2
  quote: This volume is calculated to contain 141 cells ... theoretically one could record from as
    many as 1,108 neurons with a single tetrode with perfect recording and unit isolation methods
  expected:
  - quantity: cells within 50 um
    value: 141
    tolerance: 14.1
    unit: cells
  - quantity: cells within 140 um
    value: 1108
    tolerance: 110.8
    unit: cells
  depends_on:
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; wc -w $f; done; head -c 24000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4ad8b2-3b83-4802-8985-e5a766623866/tool-results/b653h3c9x.txt
```

**Agent calls Bash**

```bash
cd transcripts/henze-2000; wc -c *-report.md; for f in *-report.md; do [ $f = author-report.md ] || { echo "== $f"; cat $f; }; done | head -c 29000
```

```
== docs/pilot-notes/abramson-2023-01.md
1312 docs/pilot-notes/abramson-2023-01.md
== docs/pilot-notes/adams-2017-01.md
1134 docs/pilot-notes/adams-2017-01.md
== docs/pilot-notes/agarwal-2018-01.md
1227 docs/pilot-notes/agarwal-2018-01.md
== docs/pilot-notes/aimon-2019-01.md
1230 docs/pilot-notes/aimon-2019-01.md
== docs/pilot-notes/alasfour-2024-01.md
1255 docs/pilot-notes/alasfour-2024-01.md
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
[... 324 more lines not kept]
```

```
858 answer-report.md
 2472 author-answers-report.md
 5233 author-report.md
 4995 author-revise-1-report.md
 3285 author-revise-2-report.md
 1949 author-revise-3-report.md
 3080 claims-check-report.md
 4274 claims-report.md
 9427 verifier-1-report.md
 6630 verifier-2-report.md
 5841 verifier-3-report.md
48044 total
== answer-report.md
There were no questions to answer, so I changed nothing.

- **No questions file:** `questions/henze-2000.yaml` doesn't exist, and git history has no file under that name or its old dataset-based name.
- **The author asked none:** `transcripts/henze-2000/author-report.md` says the author "did not change the claims file, did not add any reader questions". Their one open point is which cells and trains make up the Fig. 4B and C analysis. It's recorded in `attempts/henze-2000-01.yaml` as a question for the paper's authors (a `methods_unavailable` finding), so it isn't a reader question.
- **No files written:** I left `claims/henze-2000.yaml` as it was and created no questions file. I didn't run `tools/claims_check.py` on the claims file, since no quotes changed.

If a verifier later files questions for henze-2000, this step can be run again on them.
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd  n=$(grep -n 'Are D11221 and D11222 the two cells' attempts/henze-2000-01.yaml | cut -d: -f1); sed -n "$n,\$p" attempts/henze-2000-01.yaml | head -c 9000; echo; echo ======; tail -c 1800 transcripts/henze-2000/verifier-1-report.md; echo =====; cat transcripts/henze-2000/verifier-2-report.md transcripts/henze-2000/verifier-3-report.md
```

```
adds, whose intracellular duration (5.7 ms) is far above the paper's 1.28 +/- 0.18 ms. Are D11221 and D11222 the two cells
    of Fig. 3A?
- kind: selection_undocumented
  statement: Every one of the 21 tetrode folders has a resting potential below -55 mV, and Fig. 6A labels
    a cell D107 for which there is no folder, so the deposit appears to be a selection of the 33 cells
    the paper recorded with a tetrode. The data set does not say which cells were deposited or why.
- kind: metadata_error
  statement: The README of D13521 gives a sampling rate of 10 kHz where its xml gives 20 kHz. At 20 kHz
    the cell's averaged AP lasts 1.350 ms from start to return to threshold, within the range of the other
    tetrode cells (median 1.653 ms), so the xml is right and the README is wrong.
- kind: metadata_insufficient
  statement: The extracellular gain is not documented per file. With the xml's amplification of 1000 the
    largest averaged spikes of D53, D11221 and D11222 are 4.3 to 6.0 times the amplitudes Fig. 6A shows
    for them (about 85, 72 and 48 uV, read from the figure), and that of D81 1.2 times; the spreadsheet's
    "gains" column ("4@5k", "6@5k") does not say which. The paper amplified 1,000 to 8,000 times.
verifications:
- date: '2026-11-09'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook of the author-answers revision with the conclusion cells and
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 'hc-1\b' targets/dandisets.json | head -80; grep -c catalystneuro targets/dandisets.json; ls targets; for f in abramson-2023-01 adams-2017-01 aimon-2019-01 agarwal-2018-01 alasfour-2024-01; do echo "== $f"; cat summaries/$f.md; done; head -c 700 docs/pilot-notes/knierim-2000-02.md; git status --short
```

```
460
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
== abramson-2023-01
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== adams-2017-01
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +23500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4ad8b2-3b83-4802-8985-e5a766623866/tool-results/b653h3c9x.txt
```

```
he paper's code (sophie63/FlyLFM) was read for method details but not run.
Global Delta F/F is correlated with walking at mean R2 0.379 (SD 0.207, five
flies with hand annotation), inside 0.37 +/- 0.19, and 0.434 with each fly's
R2 at its best time shift, though R2 peaks at +2.3 s in GSB7. The turning
components give mean R 0.622 over 8 claw-like and 0.610 over 3 inverted V
components, and in the two GCaMP6f pairs that could be formed the V component
leads by 100 and 51 ms, mean 75.5 ms against 68 ms; the paper has six pairs,
over all six coloured pairs the mean is 93.5 ms, outside, and with the labels
swapped the claw-like component would lead. Photobleaching after 30 s is 14.5%
for 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s
means, both inside, but ArcLight is inside under one reading of four, at about
half the paper's value. Every claim that needs a brain region (Figure 2, the
component sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the
ArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4
and TH and DDC claims lack their flies or their behaviour. The author's work
ran from 02:20 to about 03:28 UTC, and each full run of the first notebook took
11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development
runs failed on bugs in the notebook, both fixed. In the first revision a run of
all 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim
stayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/henze-2000-01.md <<'E'
# henze-2000, Henze et al. 2000

Six claims reproduced on the dataset, one partially, six not reproduced and
eight blocked, seven for missing data and one for insufficient metadata. Three
outcomes rest on an assumption: `duration-correlation` on the rule that sorts
cells into somatic and dendritic, `fig3a-example-pair` on which two cells form
the pair, and `fig4bc-burst-attenuation` on which cells enter. The first
verification round matched 17 of the 21 outcomes. Of the other four, the author
took the verifier's outcome for `fig3a-example-pair` (blocked to not
reproduced) and `fig4bc-burst-attenuation` (reproduced to partially
reproduced), and kept `fig4d-amplitude-correlation` as reproduced and
`propagation-velocity-range` as blocked. The second round agreed with all 21
but called the Fig. 4 outcome fragile; the author proposed not reproduced for
it, and a third round reviewed that one claim and did not agree, so it stays
partially reproduced with the proposal kept in the record. CRCNS does not
version its datasets, so the version is recorded as `unversioned` and the files
are pinned by their MD5 sums. The paper, Henze, Borhegyi, Csicsvari, Mamiya,
Harris and Buzsaki, "Intracellular Features Predicted by Extracellular
Recordings in the Hippocampus In Vivo" (J Neurophysiol 84:390-400), records CA1
cells of anesthetized rats with a micropipette and a nearby tetrode or silicon
probe at once, and reports how the extracellular spike follows the
intracellular action potential in time, width and amplitude, how fast its
amplitude falls with distance from the soma, and how many cells a tetrode could
record. The claims were written from the version of record without values
printed only in figures; the paper has no supplement and links no code. The
timing, burst and silicon-probe claims could be tested; those on sleeping rats
(Figures 5 and 8 and the theta firing rates), on distance from the soma
(Figure 6) and the cell counts and silent-cell argument that rest on it could
not, nor could the basket cell of Figure 2. The extracellular negative peak
precedes the intracellular peak by 0.237 +/- 0.090 ms over 13 somatic cells,
against 0.20 +/- 0.08 ms, and the latency grows as the action potential gets
smaller under all 8 readings (Pearson r -0.646 to -0.703). The mean durations
match under 1 of 16 readings with the main site rule. The durations correlate
with R = 0.644 (P = 0.0175) against 0.66, but this rests on one cell, D12821,
whose intracellular duration is 5.700 ms: without it no reading under that rule
gives a positive R with P < 0.03. In evoked bursts D15121 gives R = 0.408
against 0.40, though only 16 of 64 rows over 16 candidate cells are positive
with P < 0.0001. The start of the extracellular spike is never within 0.01 +/-
0.02 ms of the intracellular one, a difference that single samples at 10 or 20
kHz cannot resolve. No reading of 96 gives the back-propagation velocity of 1.61
m/s; the first gives 0.474 m/s, and the round 1 verifier, finding about 0.5 m/s
from the points of the paper's own Figure 3C, thought that the paper's value
probably comes from a computation it does not describe. The spike reaches 100 um
from the soma site in 4 of 10 silicon-probe cells. In evoked trains all the
changes of Figure 4 hold in 9 of 17 cells and in 6 of 13 with at least 20
trains, while the amplitude parts hold in a majority under each of the train
selections with more than one cell. Round 1 found that the site rule called
D53, the paper's own somatic example, dendritic, that the per-spike threshold
kept a biased subset of spikes, that the search window for the negative peak was
too narrow and that the selection of trains was the author's own; in reply every
timing claim was run under four site rules and the two measures were fixed,
which moved `duration-correlation` from partially reproduced to reproduced.
Round 2 found the dependence on D12821, five sentences the outputs did not
support and an amplitude baseline that differed from the claims file, all
corrected or stated. The proposal for round 3 needed a cut at 100 ms on step
length, which neither the paper nor the claims file gives, applied to a median
over all depolarizing segments and not to the steps that evoked the trains; the
verifier also withdrew its own round 2 argument about D8131, and the test it
describes, on the train-evoking steps only, is left for a new attempt. The
author asked a reader no questions. The author's work took about 1 h 35 min, and
the notebook ran in 622 s and 532 s at first and 518 s at the end. Nothing
failed in that run; in the next step uncommitted changes to the tools made
`lock` write a field the entry schema rejects, and the committed lock was
restored.

The dataset holds only the anesthetized recordings: the behaving-animal
recordings behind Figures 5 and 8 and, by the paper's counts, the propagation
velocities are not in it, nor are the histological distances of Figure 6, and
the paper names no other archive for them, which blocks seven claims. The
spreadsheet `IntraExtra.xls` covers 18 of the 39 cells and only 2 of the 21
tetrode cells, so for the other 19 there is no cell type, impalement site,
resting potential, electrode offset or depth, and the paper's interneuron, its
somatic and dendritic groups and its Figure 3A pair cannot be identified from
the dataset. The 21 tetrode cells all have a resting potential below -55 mV, and
Figure 6A labels a cell D107 that has no folder, so the deposit appears to be a
selection of the paper's 33 cells, which the dataset does not describe. Only 5
of 39 folders have a README naming the channels, the intracellular channel moves
between files of one cell, and 12-bit and 16-bit files are mixed without a note.
The xml files give an amplification of 1000 for every channel, while the
intracellular channel matches the spreadsheet's resting potentials only with the
descriptor's typical gain of 50, at which the 16-bit files of D128 give a
resting potential near -108 mV. The extracellular gain is not documented per
file, and with the xml's value the largest spikes of D53, D11221 and D11222 are
4.3 to 6.0 times the amplitudes Figure 6A shows. For D172 to D189 the
spreadsheet's site order names channels up to 10 in files that hold six
extracellular channels; halving the listed channel gives smooth amplitude
profiles. Two files of D81 repeat parts of a third, `d15611.001.dat` and
`d16811.001.dat` have no xml, and 19 of 169 files have no channel with a membrane
potential and action potentials. The README of D13521 gives 10 kHz where its xml
gives 20 kHz, which the spike duration supports, and the spreadsheet's file
counts and recording times disagree with the zips for several cells, as the
dataset's README of April 2021 warns. The questions put to the paper's authors
are which cells and trains form the analysis of Figure 4B and C and how long the
steps were, which tetrode cells were somatic and which dendritic and what
electrode offset was removed from each, and whether D11221 and D11222 are the two
cells of Figure 3A.

The author's points on the protocol: the prompt asks for a pinned published
version, which CRCNS does not have, and `unversioned` was recorded with the MD5
sums; nothing covers a dataset whose channel roles have to be inferred from the
data, and they were chosen by a stated rule and printed per file; the clock check
suggests decoding against shifted labels, which does not fit channels that share
one sampled matrix, and the extracellular average at the spike times was compared
with the same average 25 ms later; blocks are to be decided before analysis, but
for `propagation-velocity-range` the dataset allows only the reading the paper's
counts do not imply, which was run and shown before the claim was blocked; it is
unclear whether "identified" in the criterion of `fig3a-example-pair` covers a
pair guessed from folder names; and nothing says how to treat a majority that
depends on a selection threshold the paper never states, which was marked
`assumed` and shown at 10, 20 and 50 trains.
E
cat > summaries/henze-2000-01.md <<'E'
Part of the paper's account of how extracellular spikes mirror intracellular action potentials held up in this data. The extracellular negative peak preceded the intracellular peak by about 0.2 ms, with longer delays for smaller action potentials, and spike amplitudes were correlated within bursts in one cell; the match in spike width held under few readings. The back-propagation velocity of 1.61 m/s did not reproduce, probably because the paper does not describe how it was computed, and the reported vertical spread of spikes appeared in only a minority of silicon-probe cells. The fall of spike amplitude with distance, the number of cells a tetrode can record and the smaller spikes during theta could not be tested, because the histological distances and sleep recordings are not in the dataset.
E
wc -w docs/pilot-notes/henze-2000-01.md summaries/henze-2000-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/henze-2000-01.md summaries/henze-2000-01.md; awk 'length>81' docs/pilot-notes/henze-2000-01.md; git status --short docs summaries attempts claims entries; grep -c 'hc-1"' targets/*.json; cat summaries/README.md | head -40
```

```
1371 docs/pilot-notes/henze-2000-01.md
 128 summaries/henze-2000-01.md
1499 total
?? docs/pilot-notes/henze-2000-01.md
?? summaries/henze-2000-01.md
targets/crcns.json:2
targets/dandisets.json:0
targets/dryad.json:0
targets/ebrains.json:0
targets/figshare.json:0
targets/openneuro.json:0
targets/osf.json:0
targets/physionet.json:0
targets/reuse_datasets.json:0
targets/sparc.json:0
targets/zenodo.json:0
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/henze-2000-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""(Figures 5 and 8 and the theta firing rates), on distance from the soma
(Figure 6)""","""(Figures 5 and 8 and the theta firing rates), on the range of propagation
velocities, on distance from the soma (Figure 6)""")
r("""from the soma site in 4 of 10 silicon-probe cells.""","""from the soma site in 4 of 10 silicon-probe cells, and the notch agrees with the
intracellular peak in at most 4 of the cells that show one.""")
r("""trains, while the amplitude parts hold in a majority under each of the train
selections with more than one cell.""","""trains, while the amplitude parts hold in a majority under each selection with
more than one cell, before any condition on step length.""")
import textwrap
h,*ps=s.strip().split('\n\n')
s=h+'\n\n'+'\n\n'.join(textwrap.fill(' '.join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps)+'\n'
open(p,'w').write(s)
open('summaries/henze-2000-01.md','w').write("""Part of the paper's account of how extracellular spikes mirror intracellular action potentials held up in this data. The extracellular negative peak preceded the intracellular peak by about 0.2 ms, with longer delays for smaller action potentials, and spike amplitudes were correlated within bursts in one cell. The back-propagation velocity of 1.61 m/s did not reproduce, probably because the paper does not describe its computation, and spikes spread as far vertically as reported in only a minority of silicon-probe cells. The fall of spike amplitude with distance, the number of cells a tetrode can record and the smaller spikes during theta could not be tested, because the histological distances and sleep recordings are not in the dataset.
""")
E
wc -w summaries/henze-2000-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/henze-2000-01.md summaries/henze-2000-01.md; cat docs/pilot-notes/henze-2000-01.md
```

```
117 summaries/henze-2000-01.md
# henze-2000, Henze et al. 2000

Six claims reproduced on the dataset, one partially, six not reproduced and
eight blocked, seven for missing data and one for insufficient metadata. Three
outcomes rest on an assumption: `duration-correlation` on the rule that sorts
cells into somatic and dendritic, `fig3a-example-pair` on which two cells form
the pair, and `fig4bc-burst-attenuation` on which cells enter. The first
verification round matched 17 of the 21 outcomes. Of the other four, the author
took the verifier's outcome for `fig3a-example-pair` (blocked to not
reproduced) and `fig4bc-burst-attenuation` (reproduced to partially
reproduced), and kept `fig4d-amplitude-correlation` as reproduced and
`propagation-velocity-range` as blocked. The second round agreed with all 21
but called the Fig. 4 outcome fragile; the author proposed not reproduced for
it, and a third round reviewed that one claim and did not agree, so it stays
partially reproduced with the proposal kept in the record. CRCNS does not
version its datasets, so the version is recorded as `unversioned` and the files
are pinned by their MD5 sums. The paper, Henze, Borhegyi, Csicsvari, Mamiya,
Harris and Buzsaki, "Intracellular Features Predicted by Extracellular
Recordings in the Hippocampus In Vivo" (J Neurophysiol 84:390-400), records CA1
[... 93 more lines not kept]
```

**Agent**

The notes and summary are drafted. I'm fixing one sentence that credits an outcome change to the wrong correction, then I'll print both.

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/henze-2000-01.md'
ps=open(p).read().strip().split('\n\n')
x=' '.join(ps[1].split())
a="in reply every timing claim was run under four site rules and the two measures were fixed, which moved `duration-correlation` from partially reproduced to reproduced."
assert a in x
x=x.replace(a,"in reply the two measures were fixed and every timing claim was run under four site rules, the new main one moving `duration-correlation` from partially reproduced to reproduced.")
ps[1]=textwrap.fill(x,79,break_on_hyphens=False,break_long_words=False)
open(p,'w').write('\n\n'.join(ps)+'\n')
E
git status --short docs summaries attempts claims entries; sed -n 58,75p docs/pilot-notes/henze-2000-01.md
```

```
?? docs/pilot-notes/henze-2000-01.md
?? summaries/henze-2000-01.md
a cut at 100 ms on step length, which neither the paper nor the claims file
gives, applied to a median over all depolarizing segments and not to the steps
that evoked the trains; the verifier also withdrew its own round 2 argument
about D8131, and the test it describes, on the train-evoking steps only, is
left for a new attempt. The author asked a reader no questions. The author's
work took about 1 h 35 min, and the notebook ran in 622 s and 532 s at first
and 518 s at the end. Nothing failed in that run; in the next step uncommitted
changes to the tools made `lock` write a field the entry schema rejects, and
the committed lock was restored.

The dataset holds only the anesthetized recordings: the behaving-animal
recordings behind Figures 5 and 8 and, by the paper's counts, the propagation
velocities are not in it, nor are the histological distances of Figure 6, and
the paper names no other archive for them, which blocks seven claims. The
spreadsheet `IntraExtra.xls` covers 18 of the 39 cells and only 2 of the 21
tetrode cells, so for the other 19 there is no cell type, impalement site,
resting potential, electrode offset or depth, and the paper's interneuron, its
somatic and dendritic groups and its Figure 3A pair cannot be identified from
```

**Agent**

# henze-2000, Henze et al. 2000

Six claims reproduced on the dataset, one partially, six not reproduced and eight blocked, seven for missing data and one for insufficient metadata. Three outcomes rest on an assumption: `duration-correlation` on the rule that sorts cells into somatic and dendritic, `fig3a-example-pair` on which two cells form the pair, and `fig4bc-burst-attenuation` on which cells enter. The first verification round matched 17 of the 21 outcomes. Of the other four, the author took the verifier's outcome for `fig3a-example-pair` (blocked to not reproduced) and `fig4bc-burst-attenuation` (reproduced to partially reproduced), and kept `fig4d-amplitude-correlation` as reproduced and `propagation-velocity-range` as blocked. The second round agreed with all 21 but called the Fig. 4 outcome fragile; the author proposed not reproduced for it, and a third round reviewed that one claim and did not agree, so it stays partially reproduced with the proposal kept in the record. CRCNS does not version its datasets, so the version is recorded as `unversioned` and the files are pinned by their MD5 sums. The paper, Henze, Borhegyi, Csicsvari, Mamiya, Harris and Buzsaki, "Intracellular Features Predicted by Extracellular Recordings in the Hippocampus In Vivo" (J Neurophysiol 84:390-400), records CA1 cells of anesthetized rats with a micropipette and a nearby tetrode or silicon probe at once, and reports how the extracellular spike follows the intracellular action potential in time, width and amplitude, how fast its amplitude falls with distance from the soma, and how many cells a tetrode could record. The claims were written from the version of record without values printed only in figures; the paper has no supplement and links no code. The timing, burst and silicon-probe claims could be tested; those on sleeping rats (Figures 5 and 8 and the theta firing rates), on the range of propagation velocities, on distance from the soma (Figure 6) and the cell counts and silent-cell argument that rest on it could not, nor could the basket cell of Figure 2. The extracellular negative peak precedes the intracellular peak by 0.237 +/- 0.090 ms over 13 somatic cells, against 0.20 +/- 0.08 ms, and the latency grows as the action potential gets smaller under all 8 readings (Pearson r -0.646 to -0.703). The mean durations match under 1 of 16 readings with the main site rule. The durations correlate with R = 0.644 (P = 0.0175) against 0.66, but this rests on one cell, D12821, whose intracellular duration is 5.700 ms: without it no reading under that rule gives a positive R with P < 0.03. In evoked bursts D15121 gives R = 0.408 against 0.40, though only 16 of 64 rows over 16 candidate cells are positive with P < 0.0001. The start of the extracellular spike is never within 0.01 +/- 0.02 ms of the intracellular one, a difference that single samples at 10 or 20 kHz cannot resolve. No reading of 96 gives the back-propagation velocity of 1.61 m/s; the first gives 0.474 m/s, and the round 1 verifier, finding about 0.5 m/s from the points of the paper's own Figure 3C, thought that the paper's value probably comes from a computation it does not describe. The spike reaches 100 um from the soma site in 4 of 10 silicon-probe cells, and the notch agrees with the intracellular peak in at most 4 of the cells that show one. In evoked trains all the changes of Figure 4 hold in 9 of 17 cells and in 6 of 13 with at least 20 trains, while the amplitude parts hold in a majority under each selection with more than one cell, before any condition on step length. Round 1 found that the site rule called D53, the paper's own somatic example, dendritic, that the per-spike threshold kept a biased subset of spikes, that the search window for the negative peak was too narrow and that the selection of trains was the author's own; in reply the two measures were fixed and every timing claim was run under four site rules, the new main one moving `duration-correlation` from partially reproduced to reproduced. Round 2 found the dependence on D12821, five sentences the outputs did not support and an amplitude baseline that differed from the claims file, all corrected or stated. The proposal for round 3 needed a cut at 100 ms on step length, which neither the paper nor the claims file gives, applied to a median over all depolarizing segments and not to the steps that evoked the trains; the verifier also withdrew its own round 2 argument about D8131, and the test it describes, on the train-evoking steps only, is left for a new attempt. The author asked a reader no questions. The author's work took about 1 h 35 min, and the notebook ran in 622 s and 532 s at first and 518 s at the end. Nothing failed in that run; in the next step uncommitted changes to the tools made `lock` write a field the entry schema rejects, and the committed lock was restored.

The dataset holds only the anesthetized recordings: the behaving-animal recordings behind Figures 5 and 8 and, by the paper's counts, the propagation velocities are not in it, nor are the histological distances of Figure 6, and the paper names no other archive for them, which blocks seven claims. The spreadsheet `IntraExtra.xls` covers 18 of the 39 cells and only 2 of the 21 tetrode cells, so for the other 19 there is no cell type, impalement site, resting potential, electrode offset or depth, and the paper's interneuron, its somatic and dendritic groups and its Figure 3A pair cannot be identified from the dataset. The 21 tetrode cells all have a resting potential below -55 mV, and Figure 6A labels a cell D107 that has no folder, so the deposit appears to be a selection of the paper's 33 cells, which the dataset does not describe. Only 5 of 39 folders have a README naming the channels, the intracellular channel moves between files of one cell, and 12-bit and 16-bit files are mixed without a note. The xml files give an amplification of 1000 for every channel, while the intracellular channel matches the spreadsheet's resting potentials only with the descriptor's typical gain of 50, at which the 16-bit files of D128 give a resting potential near -108 mV. The extracellular gain is not documented per file, and with the xml's value the largest spikes of D53, D11221 and D11222 are 4.3 to 6.0 times the amplitudes Figure 6A shows. For D172 to D189 the spreadsheet's site order names channels up to 10 in files that hold six extracellular channels; halving the listed channel gives smooth amplitude profiles. Two files of D81 repeat parts of a third, `d15611.001.dat` and `d16811.001.dat` have no xml, and 19 of 169 files have no channel with a membrane potential and action potentials. The README of D13521 gives 10 kHz where its xml gives 20 kHz, which the spike duration supports, and the spreadsheet's file counts and recording times disagree with the zips for several cells, as the dataset's README of April 2021 warns. The questions put to the paper's authors are which cells and trains form the analysis of Figure 4B and C and how long the steps were, which tetrode cells were somatic and which dendritic and what electrode offset was removed from each, and whether D11221 and D11222 are the two cells of Figure 3A.

The author's points on the protocol: the prompt asks for a pinned published version, which CRCNS does not have, and `unversioned` was recorded with the MD5 sums; nothing covers a dataset whose channel roles have to be inferred from the data, and they were chosen by a stated rule and printed per file; the clock check suggests decoding against shifted labels, which does not fit channels that share one sampled matrix, and the extracellular average at the spike times was compared with the same average 25 ms later; blocks are to be decided before analysis, but for `propagation-velocity-range` the dataset allows only the reading the paper's counts do not imply, which was run and shown before the claim was blocked; it is unclear whether "identified" in the criterion of `fig3a-example-pair` covers a pair guessed from folder names; and nothing says how to treat a majority that depends on a selection threshold the paper never states, which was marked `assumed` and shown at 10, 20 and 50 trains.

---

Part of the paper's account of how extracellular spikes mirror intracellular action potentials held up in this data. The extracellular negative peak preceded the intracellular peak by about 0.2 ms, with longer delays for smaller action potentials, and spike amplitudes were correlated within bursts in one cell. The back-propagation velocity of 1.61 m/s did not reproduce, probably because the paper does not describe its computation, and spikes spread as far vertically as reported in only a minority of silicon-probe cells. The fall of spike amplitude with distance, the number of cells a tetrode can record and the smaller spikes during theta could not be tested, because the histological distances and sleep recordings are not in the dataset.

---

`targets/dandisets.json` has no entry for hc-1, so there was no `catalystneuro` field to read and the notes say nothing about a CatalystNeuro conversion.

## End of run

17 turns, 1 minutes, $1.07 at API prices, result: success.
