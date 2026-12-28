# mizuseki-2009 · author-revise-1 · run 52207000799

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/mizuseki-2009/verifier-1-report.md; ls -la entries/mizuseki-2009 paper transcripts/mizuseki-2009 questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98e4d525-20c0-4570-af12-ca2296335e03/tool-results/bdkgsqmfz.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Mon Dec 28 02:22:40 UTC 2026
I checked all 37 claims in the claims file. The notebook tests 11 of them on CA1 alone. It treats `tables1-cell-counts` and the other 25 claims as blocked. The archive's own file list (`checksums.md5`, `filelist.txt`, shank maps) confirms that hc-2 holds only 21 open-field sessions with CA1 probes, from rats ec13, ec14 and ec16.

My outcomes: 5 reproduced, 2 partially reproduced, 4 not reproduced and 26 blocked. One of the blocked claims, `figs6-identified-cells`, could be partly tested on CA1 but was not attempted.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| tables1-cell-counts | blocked (metadata_insufficient) | The per-rat counts cover all tasks, and hc-2 holds only the open field. For the open-field totals (paper 1083 principal cells / 188 interneurons; hc-2 739 / 181 counted session by session, cell 14), the notebook asserts the paper's figure "includes i01" but shows nothing to support it. Whether hc-2 holds all of the paper's open-field sessions is also unknown. |
| fig3d-hippocampal-modulation | partially_reproduced | Mean R 0.193 is inside 0.19±0.019. Percent modulated is 93.0% against 84±8.4 (limit 92.4), so just outside (cell 16). Two of the four theta-epoch variants fall inside (91.1%, 92.0%; cell 17). The CA1-vs-CA3/DG comparisons cannot be tested. |
| fig3-interneurons-min-ascending | reproduced (CA1 only) | Minimum bin is 335° for principal cells and 315° for interneurons. Both stay inside reading (a), 180–360°, after converting to EC3 phase with the 0–80° shift (255–335° and 235–315°). The result is stable across rats, cell-type rules and epoch variants (cell 19). |
| figs9-phase-method | reproduced | Maxima, minima and Hilbert methods differ by at most 0.7° (cell 21). |
| fig5-rate-phase-shift | not_reproduced | CA1 principal cells advance by 130.2° from 4 Hz to ≥40 Hz; the criterion needs more than 135° (cell 23). Every variant gives 129–131°. Only the single-cell variant (−137°, which the criterion
[... 206 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 38
}
```

```
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
[... 592 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mizuseki-2009; cat README.md entry.yaml hc2.py; cd ../..; find . -path ./.git -prune -o -name '*mizuseki-2009*' -print; ls; ls attempts 2>/dev/null | head -3
```

```
# Mizuseki, Sirota, Pastalkova & Buzsaki (2009) on CRCNS hc-2

Tests the findings of [Mizuseki et al. (2009)](https://doi.org/10.1016/j.neuron.2009.08.037) that
can be tested on [CRCNS hc-2](https://doi.org/10.6080/K0Z60KZ9), which holds 21 open-field
sessions of CA1 recordings from three rats (ec13, ec14, ec16). The entorhinal, CA3 and dentate
recordings, the other tasks and two of the five rats of the paper are not in it, so the claims
are tested on CA1 alone, with theta referred to the CA1 pyramidal layer in place of EC3.

| Claim | Outcome |
|---|---|
| CA1 pyramidal cells: mean R 0.19, 84% theta modulated (Figure 3D) | Partially reproduced (assumed) |
| CA1 cells least active on the ascending theta phase | Reproduced (assumed) |
| Preferred phases agree across three phase methods | Reproduced (assumed) |
| CA1 pyramidal cells advance with firing rate | Partially reproduced (assumed) |
| Burst spikes share the phase of fast spikes, with a double peak | Partially reproduced (assumed) |
| Interneuron phase changes little with rate (< 30 degrees) | Not reproduced (assumed) |
| Burst and single spikes differ in phase in many CA1 cells | Reproduced (assumed) |
| Most CA1 spikes are at low rates | Reproduced (assumed) |
| Phase preferences consistent across rats | Reproduced (assumed) |
| Pair time offsets agree with phase differences | Partially reproduced (assumed) |
[... 576 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mizuseki-2009; python3 - <<'E'
import json
nb=json.load(open('reproduce_mizuseki_2009.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'#### {i} {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])); print('--> ',t[:2500])
E
```

```
<persisted-output>
Output too large (49.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98e4d525-20c0-4570-af12-ca2296335e03/tool-results/brh4b1wft.txt

Preview (first 2KB):
#### 0 markdown
# Mizuseki, Sirota, Pastalkova & Buzsaki (2009) on CRCNS hc-2

Tests the claims of Mizuseki K, Sirota A, Pastalkova E, Buzsaki G (2009), "Theta Oscillations
Provide Temporal Windows for Local Circuit Computation in the Entorhinal-Hippocampal Loop",
Neuron 64, 267-280, doi:10.1016/j.neuron.2009.08.037, on the CRCNS data set hc-2
(doi:10.6080/K0Z60KZ9). The claims file `claims/mizuseki-2009.yaml` was written from the version
of record and its Supplemental Data (main text, legends, Supplemental Experimental Procedures,
Table S1).

**Data set and version.** CRCNS data sets are not versioned; hc-2 is recorded as `unversioned`
and the files read are pinned by their MD5 sums from the data set's `checksums.md5`, printed
below. This is the only published form of hc-2 (data descriptor version 1.2, 18 January 2012), so
there is no version to choose; the paper cites none. Each session's `<session>.tar.gz` (spike
times, clusters, waveforms, LFP, positions, .xml) is streamed from the public bucket; the
wideband `.dat` and the video are not read.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/98e4d525-20c0-4570-af12-ca2296335e03/tool-results/brh4b1wft.txt | head -c 27000 | tail -c 25000
```

```
tested on CA1 |
| figs9-phase-method | tested on CA1 |
| fig5-rate-phase-shift | tested on CA1 |
| fig5b-burst-double-peak | tested on CA1 |
| figs13-interneuron-rate | tested on CA1 |
| figs12b-burst-single-phase | tested on CA1 |
| figs19-fast-firing-minority | tested on CA1 |
| figs7-individual-rats | tested on CA1, three rats |
| figs11-phase-time-agreement | tested on CA1 pairs |
| figs2-ripple-sequence | tested on CA1 (fold increases) |
| fig2c, figs4, fig1 (2), fig3 EC and CA3/DG claims (5), fig3d-ec2, figs10, fig4 (4), figs8, fig6, fig7a, figs15, fig7b, figs16, figs18, fig7, fig8, figs6, discussion | blocked: data missing (EC, CA3, DG, other tasks, Montgomery et al. CSD) |

Every tested outcome rests on these assumptions and is marked so in the record. Methods the paper
leaves open and the choices made (each an assumption, varied below where it
could change a result): the theta-epoch threshold (theta ratio above 2) and running speed (above
3 cm/s); the CA1 cell-type rule (trough-to-peak latency below 0.4 ms or mean rate above 10 Hz);
the pyramidal layer channel (largest ripple-band power among sound channels). Details are in the
docstring of `hc2.py`.
#### 1 code
import os, time, resource
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cat ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/98e4d525-20c0-4570-af12-ca2296335e03/tool-results/brh4b1wft.txt | tail -c +27001
```

```
h {np.round(shift_summary(rate_table(uu[uu.type == 'pyr'], th)), 1)}")
#### 28 markdown
**Result: Partially reproduced.** CA1 pyramidal cells move to earlier phases as instantaneous rate rises, every step between rate categories being an advance, by 130.2 degrees from 4 Hz to >= 40 Hz, below the criterion's 135 (the paper: more than 150). The 139 single cells modulated in both categories advance by a median of 134.6 degrees (91% advance); the theta-epoch variants give 129.9 to 131.1 and the rats 125.6, 147.3 and 129.6. EC2, CA3, DG and EC3 cannot be tested.
#### 29 markdown
## fig5b-burst-double-peak

> Burst spikes (ISI < 6 ms) tend to occupy the same theta phase as fast spikes (>= 40 Hz), but in
> EC2 and CA1 principal cells the burst probability has two small peaks.

Pooled phase histograms (10 degree bins, all CA1 pyramidal cells) of burst spikes and of >= 40 Hz
spikes. Similar phase: circular means within 90 degrees. Two peaks: (a) two local maxima of the
3-bin smoothed histogram at least 60 degrees apart, each above the histogram mean; (b) a mixture
of two von Mises components preferred to one by BIC.
#### 30 code
def local_peaks(h, min_sep=60):
    hs = (np.roll(h, 1) + h + np.roll(h, -1)) / 3
    pk = [i for i in range(len(hs)) if hs[i] > hs[i - 1] and hs[i] >= hs[(i + 1) % len(hs)] and hs[i] > hs.mean()]
    pk = sorted(pk, key=lambda i: -hs[i])
    sel = []
    for i in pk:
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; head -c 28000 attempts/mizuseki-2009-01.yaml
```

```
schema_version: 3
id: mizuseki-2009-01
datasets:
- archive: crcns
  id: hc-2
  version: unversioned
  doi: 10.6080/K0Z60KZ9
  relation: primary
paper: doi:10.1016/j.neuron.2009.08.037
date: '2026-11-09'
entry: mizuseki-2009
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
  runner:
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; tail -c +28001 attempts/mizuseki-2009-01.yaml; cat transcripts/mizuseki-2009/author-report.md transcripts/mizuseki-2009/*answer*-report.md; ls questions | grep mizu; ls executed
```

```
Exit code 2
tail: cannot open 'attempts/mizuseki-2009-01.yaml' for reading: No such file or directory
cat: transcripts/mizuseki-2009/author-report.md: No such file or directory
cat: 'transcripts/mizuseki-2009/*answer*-report.md': No such file or directory
ls: cannot access 'questions': No such file or directory
ls: cannot access 'executed': No such file or directory
```

**Agent calls Bash**

```bash
pwd; tail -c +27800 attempts/mizuseki-2009-01.yaml; cat transcripts/mizuseki-2009/author-report.md transcripts/mizuseki-2009/author-answers-report.md transcripts/mizuseki-2009/answer-report.md; ls questions | grep mizu; ls executed; df -h . | tail -1; free -g; nproc; python -V; which uv
```

```
e
    tracked area.
- kind: methods_unavailable
  statement: 'Question for the authors. How were theta epochs set: what threshold on the 5-11 Hz to 1-4
    and 12-14 Hz power ratio, over which window, and what speed or behaviour criterion defined walking/running?
    The manual adjustment cannot be repeated. Here a ratio above 2 in 2 s windows and speed above 3 cm/s
    were assumed; the share of modulated CA1 pyramidal cells moves from 91.1 to 95.8% across the variants,
    across the bound of fig3d-hippocampal-modulation.'
- kind: methods_unavailable
  statement: Question for the authors. What thresholds on autocorrelogram, waveform and mean rate separated
    CA1 principal cells from interneurons? Here a trough-to-peak latency below 0.4 ms or a mean rate above
    10 Hz was assumed, giving 19.7% interneurons against 14.8% in the paper's open-field counts; the interneuron
    rate-phase shift (figs13-interneuron-rate) and between-rat agreement depend on it.
- kind: methods_unavailable
  statement: Question for the authors. For the ripple-triggered rates of Figure S2, what bin and what
    baseline define the 6-fold and 3-fold increases of CA1 pyramidal cells and interneurons? With a pre-ripple
    baseline the increases here are 10.05 and 4.41, with the rate outside ripples 7.41 and 2.12.
I tested 11 of the 37 claims on CA1 alone; the other 26 are blocked because hc-2 doesn't hold the data. The entry passes its checks and ran twice from a clean environment with identical numbers, and the handover is built. I did not verify the work myself, as the protocol requires.

## (1) Outcomes
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 claims/mizuseki-2009.yaml
```

```
# Claims for Mizuseki, Sirota, Pastalkova & Buzsaki (2009), Neuron 64, 267-280, "Theta Oscillations
# Provide Temporal Windows for Local Circuit Computation in the Entorhinal-Hippocampal Loop",
# doi:10.1016/j.neuron.2009.08.037, on CRCNS data set hc-2.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record with its supplement (Supplemental Data, 678d1873-mmc1_1.pdf),
# as supplied under paper/ (PyMuPDF text): main text, figure legends, the short Experimental
# Procedures, the Supplemental Experimental Procedures, Table S1 and the legends of Figures S1 to
# S19. The text prints degree signs, minus signs and "approximately" as a replacement character;
# those values were read from the PDF. Table S1 is an image in the supplement and was read from
# the rendered page. Figure 3D and 3H (significance marks), Figure 4 (arrows) and Figure 7 (the
# percentages and n above each panel) were read from the rendered pages. The CRCNS data
# description (paper/hc-2.data-description.txt) was read for the layout of the deposit only; no
# claim comes from it.
#
# Code: the paper links no code. Its analyses were "carried out by custom-written MATLAB-based
# software" (Supplemental Experimental Procedures), not published with it. Every method below
# comes from the paper and its supplement alone.
#
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 claims/mizuseki-2009.yaml | head -c 30000
```

```
eak taken is open;
    readings (a) the first significant peak (bins above the 99.9% band) of the smoothed group
    CCG at positive lag, (b) the mode of the smoothed distribution of pair offsets at positive
    lag. Reproduced when, under one reading, EC2-DG, EC2-CA3 and EC3-CA1 all peak at 45 to 93.5
    ms. Theta modulation of the group CCG is compared by the CCG's peak-to-trough ratio over
    [-150, 150] ms (a measure the paper does not name) and reported. Not testable without EC
    neurons.
- id: fig4a-pair-offset-ranges
  statement: Most EC2-DG, EC2-CA3 and EC3-CA1 principal pairs have temporal offsets in [-60, 0] ms
    or [60, 120] ms, and only a minority peak at [0, 30] ms.
  source: Results, Temporal relationship between entorhinal and hippocampal neurons, paragraph 1;
    Figure 4A, black histograms
  quote: Most of EC2-DG, EC2-CA3, and EC3-CA1 principalprincipal neuron pairs had temporal offsets
    at
  criterion: Significantly correlated pairs and their offsets as in the shared methods (Supplemental
    Experimental Procedures, temporal offsets). The quote is cut where the PDF text garbles the
    minus sign; the passage continues "[-60 to 0] ms or [60 to 120] ms, and only a minority of
    pairs had peaks at [0 to 30] ms". Reproduced when, for each of the three categories, more
    than half of the significant pairs fall in [-60, 0] or [60, 120] ms and fewer than half in
    [0, 30] ms; partially reproduced for one or two categories.
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +60001 claims/mizuseki-2009.yaml | head -c 30000; wc -c claims/mizuseki-2009.yaml; ls papers/datasets; cat papers/datasets/mizuseki-2009.yaml
```

```
in the criterion.
  - fig6-hippocampal-precession. The "under 10 Hz" bound was made up; named the low-rate bound open with two readings, and added how the EC part of the statement is judged.
  - fig7-ca1-highest-precession. The criterion required EC3 to have the lowest fraction of the EC layers, a comparison the paper does not make; EC3 is now judged by figs15-ec3-no-precession. Named "strongest" as open, and added the EC minority part of the statement.
  - figs2-ripple-sequence. The legend does not say whether 15-25 ms is per stage or across the CA1-EC2 axis; named both readings, added onsets, and the EC principal against interneuron recruitment.
  - figs19-fast-firing-minority. The statement spoke of spikes where the quoted Figure 8 legend speaks of neurons; reworded to the paper. The 4-12 Hz bound for low rates was made up; now named open with two readings.
  - Added claims figs6-identified-cells, figs7-individual-rats (Results, paragraph 2), figs12b-burst-single-phase (Figure S12B legend) and discussion-ec-interneurons-with-ec2 (Discussion), findings with no claim.
  - Open. Several criteria rest on thresholds the paper does not give ("in phase", "essentially identical", "close correlation", "small" and "large" lags); each names its readings. Whether the dataset holds EC units, CA3/DG units, tasks besides the open field, and cell-type and layer labels is for the author.
  - Open. fig8-ec-population-predicts-sinks needs the CSD phases of Montgomery et al. (2009), for which the paper names no archive.
61529 claims/mizuseki-2009.yaml
amjad-2025.yaml
armstrong-2026.yaml
ashworth-2025.yaml
athalye-2023.yaml
azcorra-2023.yaml
bakalar-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
bennett-2024.yaml
berg-2020.yaml
boran-2019.yaml
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1016-j.neuron.2009.08.037.txt',errors='replace').read()
i=t.find('Supplemental Experimental Procedures'); print(len(t),i)
import re
for k in ['Table S1','jitter','Jarvis','Figure S16','Figure S6','Figure S2','Figure S11','Cell Type Classification','Csicsvari']:
    print(k,[m.start() for m in re.finditer(k,t)])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "depends_on\|verifications\|proposed\|assumed" tools/entry.py | head -60; ls schemas; grep -ln "^verifications" attempts/*.yaml | head -5; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    d=json.load(open(f)); 
    p=d['properties']; print(f, json.dumps(p.get('verifications'),indent=1)[:5000]); print(json.dumps(p['outcomes'],indent=1)[:6000])
E
```

```
267:            for other in c.get("depends_on", []):
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/amjad-2025-01.yaml
attempts/armstrong-2026-01.yaml
attempts/ashworth-2025-01.yaml
attempts/athalye-2023-01.yaml
attempts/azcorra-2023-01.yaml
schemas/attempt.schema.json {
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(grep -ln "^verifications" attempts/*.yaml | tail -1); echo $f; sed -n '/^verifications/,$p' $f | head -90; sed -n 1,80p docs/agents/author-revise.md 2>/dev/null; ls docs docs/agents; python -c "import fitz" ; which pdftoppm; grep -n "cache\|cache" docs/archives.md | head
```

**Agent calls Bash**

```bash
cat paper/hc-2.data-description.txt | head -c 19000
```

```
attempts/zhuang-2025-01.yaml
verifications:
- date: '2026-10-28'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The handover of the first run, the executed notebook with the conclusions and summary removed,
    the helper module and the claims file, with the paper under paper/. The verifier also queried the DANDI
    API for the assets' metadata.
  results:
  - claim: fig1b-th-loss
    agrees: true
    outcome: partially_reproduced
    reason: Per-cohort normalisation, DLS and DMS do not differ (Dunn p = 0.38) and VS is less depleted than
      both (p < 0.001), but the losses are 64.3% and 56.8%, outside 50 +/- 5. With all-controls normalisation
      DMS is 52.4% but DLS is 60.5% and DMS vs VS gives p = 0.052. Cell 43 has 45 parkinsonian mice where the
      paper has 44, and cohorts 3 and 4 have a single control each for the per-cohort normalisation (does not
      affect a conclusion).
    response: No change of outcome. The notebook now prints the cohorts with one control and the result without
      them (losses 65.7% and 58.1%, pattern holds), and says no mouse has sections in two cohorts, so the extra
      mouse cannot be identified.
[... 117 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

The report is actionable. Next I'm reading the paper's supplement, including Table S1, which the verifier couldn't render. I'm also streaming the data once into a local cache for development.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1016-j.neuron.2009.08.037.txt',errors='replace').read()
print(t[81000:97800])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1016-j.neuron.2009.08.037.txt',errors='replace').read()
print(t[97800:100000]); print('=====S6'); print(t[105700:106900]); print('=====S11'); print(t[110200:111800]); print('====S16'); print(t[116700:120400]); print("====maintext"); print(t[20300:22700]); print(t[34800:37000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v 2>&1 | tail -1; uv pip install -q --python v/bin/python pymupdf 2>&1 | tail -2; cd - >/dev/null; $TMPDIR/v/bin/python - <<'E'
import fitz,os
d=fitz.open('paper/10.1016-j.neuron.2009.08.037.supp.pdf')
for i,p in enumerate(d):
    t=p.get_text()
    if 'Table S1' in t or 'Figure S2' in t[:200] or 'Figure S6' in t[:200]: print(i,t[:80].replace('\n','|'),len(p.get_images()))
E
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; uv venv -q --python 3.13 $TMPDIR/dev/env && uv pip install -q --python $TMPDIR/dev/env/bin/python --require-hashes -r entries/mizuseki-2009/requirements.lock.txt 2>&1 | tail -3
cat entries/mizuseki-2009/requirements.in; curl -sI https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-2/ec013.527/ec013.527.tar.gz | head -8; date -u; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E' 2>/dev/null
import pymupdf,os
d=pymupdf.open('paper/10.1016-j.neuron.2009.08.037.supp.pdf')
T=os.environ['TMPDIR']
d[9].get_pixmap(dpi=170).save(T+'/t9.png'); d[8].get_pixmap(dpi=170).save(T+'/t8.png')
d[10].get_pixmap(dpi=60).save(T+'/t10.png')
for i in (17,16): print(i,d[i].get_text()[:100])
E
ls -la $TMPDIR/*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t9.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mizuseki-2009/hc2.py'
s=open(p).read()
s=s.replace('''def load_session(session):
    """Stream one session's tarball and reduce it. Returns a dict (see module docstring)."""''','''def channel_depth_check(eeg, groups, ch, lfp, seconds=600):
    """Where the reference channel ``ch`` sits: theta phase and sharp wave of every channel.

    Theta phase of each channel minus that of ``ch`` (circular, power weighted, 5-11 Hz, first
    ``seconds``), and the ripple-triggered sharp wave: the mean raw LFP within 10 ms of the ripple
    peaks minus the mean 200 to 400 ms before them (ripples from ``ch``, non-theta periods). The
    sharp wave is negative in stratum radiatum and small or positive in and above the pyramidal
    layer, and theta changes phase gradually below the layer, so the two show whether ``ch`` is
    off the layer. A diagnostic only: it chooses nothing.
    """
    n = min(len(eeg), int(seconds * FS_LFP))
    t, ratio = theta_ratio(lfp)
    nt = np.interp(np.arange(len(lfp)) / FS_LFP, t, ratio) <= THETA_RATIO
    ev = np.round(detect_ripples(lfp, nt) * FS_LFP).astype(int)
    ev = ev[(ev > 500) & (ev < len(eeg) - 13)]
    zr = signal.hilbert(theta_filter(lfp[:n]))
    out = {}
    for sh, g in enumerate(groups, 1):
        for k, c in enumerate(g):
            zc = signal.hilbert(theta_filter(eeg[:n, c]))
            x = eeg[:, c]
            sw = np.nan
            if len(ev):
                peak = np.mean([x[ev + j].mean() for j in range(-12, 13)])
                base = np.mean([x[ev + j].mean() for j in range(-500, -249, 5)])
                sw = float(peak - base)
            out[c] = {"shank": sh, "site": k + 1, "n_sites": len(g), "sharp_wave": sw,
                      "theta_offset": float(np.degrees(np.angle((zc * np.conj(zr)).sum())))}
    return out


def load_session(session):
    """Stream one session's tarball and reduce it. Returns a dict (see module docstring)."""''')
s=s.replace('''    clu, res, wave, members = {}, {}, {}, {}''','''    clu, res, wave, members, clu_header = {}, {}, {}, {}, {}''')
s=s.replace('''            clu[int(ext[4:])] = c[1:]
''','''            clu[int(ext[4:])] = c[1:]
            clu_header[int(ext[4:])] = (int(c[0]), len(np.unique(c[1:])))
''')
s=s.replace('''    eeg_samples = len(eeg)
    del eeg
''','''    eeg_samples = len(eeg)
    depth = channel_depth_check(eeg, xml["spike_groups"], ch, lfp)
    del eeg
''')
s=s.replace('''            "eeg_samples": eeg_samples,
''','''            "eeg_samples": eeg_samples, "depth_check": depth, "clu_header": clu_header,
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/load.py <<'E'
import sys,os,time,pickle,resource
os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,'entries/mizuseki-2009')
import hc2
from concurrent.futures import ProcessPoolExecutor
out=os.environ['TMPDIR']+'/dev/raw/'
os.makedirs(out,exist_ok=True)
def f(s):
    t=time.time(); 
    d=hc2.load_session(s); pickle.dump(d,open(out+s+'.pkl','wb'),protocol=4)
    print(s,round(time.time()-t),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,d['clu_header'],flush=True)
if __name__=='__main__':
    ss=sys.argv[1:] or [s for s,*_ in hc2.SESSIONS]
    with ProcessPoolExecutor(3) as ex: list(ex.map(f,ss))
E
time $TMPDIR/dev/env/bin/python $TMPDIR/dev/load.py ec013.527 && time $TMPDIR/dev/env/bin/python $TMPDIR/dev/load.py; date -u
```

```
ec013.527 12 s 0.492552 {1: (17, 15), 2: (14, 11), 3: (13, 13), 4: (6, 6)}

real	0m14.782s
user	0m7.716s
sys	0m1.239s
ec013.527 11 s 0.481736 {1: (17, 15), 2: (14, 11), 3: (13, 13), 4: (6, 6)}
ec013.528 16 s 0.539252 {1: (17, 16), 2: (14, 11), 3: (13, 12), 4: (6, 6)}
ec013.529 16 s 0.56672 {1: (17, 12), 2: (14, 10), 3: (13, 10), 4: (6, 6)}
ec013.713 15 s 0.739652 {1: (19, 16), 2: (14, 14), 3: (18, 14), 4: (17, 12)}
ec013.714 17 s 0.761116 {1: (19, 13), 2: (14, 14), 3: (18, 15), 4: (17, 13)}
ec013.754 19 s 0.959052 {1: (12, 11), 2: (22, 12), 3: (17, 12), 4: (12, 10)}
ec013.755 14 s 0.739652 {1: (12, 10), 2: (22, 11), 3: (17, 13), 4: (12, 10)}
ec013.756 13 s 0.761116 {1: (12, 9), 2: (22, 9), 3: (17, 13), 4: (12, 10)}
ec013.757 13 s 0.959052 {1: (12, 9), 2: (22, 11), 3: (17, 13), 4: (12, 9)}
ec013.808 16 s 0.739652 {1: (17, 13), 2: (18, 12), 3: (17, 9), 4: (13, 11)}
ec013.844 14 s 0.761116 {1: (11, 8), 2: (13, 5), 3: (12, 7), 4: (7, 6)}
ec014.793 48 s 1.588904 {1: (5, 5), 2: (8, 3), 3: (12, 10), 4: (17, 8), 5: (12, 6), 6: (10, 8), 7: (6, 5), 8: (3, 2)}
ec014.800 50 s 1.588904 {1: (5, 3), 2: (8, 5), 3: (12, 11), 4: (17, 12), 5: (12, 9), 6: (10, 8), 7: (6, 5), 8: (3, 2)}
ec014.333 148 s 2.889496 {1: (16, 10), 2: (6, 4), 3: (8, 8), 4: (2, 2), 5: (12, 11), 6: (23, 22), 7: (15, 15), 8: (2, 2)}
ec015.041 49 s 1.588904 {1: (13, 13), 2: (11, 6), 3: (19, 12), 4: (9, 3), 5: (10, 5), 6: (16, 5), 7: (4, 2), 8: (2, 2)}
[... 11 more lines not kept]
```

**Agent**

Data cached. I'm now timing the monosynaptic jitter test on a subset, and checking whether the identified cells can calibrate the cell-type rule the verifier questioned.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/common.py <<'E'
import os,sys,pickle,glob,time
os.environ["OMP_NUM_THREADS"]="1"
sys.path.insert(0,'entries/mizuseki-2009')
import numpy as np, pandas as pd, hc2
pd.set_option("display.width",180); pd.set_option("display.max_columns",40)
T=os.environ['TMPDIR']+'/dev/'
def raw(s): return pickle.load(open(T+'raw/'+s+'.pkl','rb'))
SS=[s for s,*_ in hc2.SESSIONS]
INFO={s:(r,side) for s,r,side,_ in hc2.SESSIONS}
E
cat > $TMPDIR/dev/a.py <<'E'
from common import *
from concurrent.futures import ProcessPoolExecutor
def f(s):
    d=raw(s); r=hc2.theta_session(d,INFO[s][1]); rows=[]
    for i,(u,v) in enumerate(zip(r['units'],d['units'])):
        mu,R,p=hc2.circ_stats(u['ph'])
        t=v['spikes']; isi=np.diff(t)*1000
        # ACG 0-50ms first moment
        lags=[]
        for k in range(1,60):
            if len(t)<=k: break
            x=(t[k:]-t[:-k])*1000; x=x[x<=50]
            if len(x)==0: break
            lags.append(x)
        acgm=np.mean(np.concatenate(lags)) if lags else np.nan
        rows.append(dict(session=s,rat=INFO[s][0],day=hc2.DAY[s],shank=u['shank'],cluster=u['cluster'],i=i,n=len(t),rate=u['rate'],t2p=u['t2p'],asym=u['asym'],bi=u['burst_index'],acgm=acgm,n_theta=u['n_theta'],theta_rate=u['theta_rate'],phase=mu,R=R,p=p))
    pickle.dump(r,open(T+'th_'+s+'.pkl','wb'))
    ev=0
    tt=np.concatenate([u['spikes'] for u in d['units']]); tt.sort()
    ev=(np.searchsorted(tt,tt+.03)-np.arange(len(tt))-1).sum()
    return rows,(s,ev,sum(v[0]-2 for v in d['clu_header'].values()),len(d['units'])),{k:d['depth_check'][k] for k in d['depth_check']},d['lfp_channel'],d['channel_check']
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: out=list(ex.map(f,SS))
    U=pd.DataFrame([r for o in out for r in o[0]]); U.to_pickle(T+'U.pkl')
    print(pd.DataFrame([o[1] for o in out],columns=['s','events30ms','hdr_units','units']).assign(tot=lambda d:d.events30ms.cumsum()))
    print('hdr total',sum(o[1][2] for o in out))
    for o,s in zip(out,SS):
        dc,ch,cc=o[2],o[3],o[4]; m=[c for c in dc if cc[c]['ok']]
        off=np.array([dc[c]['theta_offset'] for c in m]); med=np.median(off)
        # best ripple channel by shank
        print(s,'ch',ch,'shank',dc[ch]['shank'],'site',dc[ch]['site'],'/',dc[ch]['n_sites'],'SWref %.0f'%dc[ch]['sharp_wave'],'offset median %.0f range %.0f..%.0f'%(med,off.min(),off.max()))
        if s in('ec013.808','ec013.844','ec013.754'): print({c:(v['shank'],v['site'],round(v['theta_offset']),round(v['sharp_wave']),round(cc[c]['rel_rms'],2),cc[c]['ok']) for c,v in dc.items()})
E
cd $TMPDIR/dev && ln -sfn $OLDPWD/entries entries; time env/bin/python a.py; cd - >/dev/null
```

```
s  events30ms  hdr_units  units       tot
0   ec013.527      332767         42     37    332767
1   ec013.528      543625         42     37    876392
2   ec013.529     1080709         42     30   1957101
3   ec013.713     1585417         60     48   3542518
4   ec013.714     2007100         60     47   5549618
5   ec013.754      694422         55     37   6244040
6   ec013.755      302234         55     36   6546274
7   ec013.756      315137         55     33   6861411
8   ec013.757      328730         55     34   7190141
9   ec013.808     1069822         57     37   8259963
10  ec013.844      190487         35     18   8450450
11  ec014.277     2515256         82     77  10965706
12  ec014.333     1255401         68     58  12221107
13  ec014.793       32125         57     32  12253232
14  ec014.800       35290         57     40  12288522
15  ec015.041      265449         68     32  12553971
16  ec015.047     1857086         68     44  14411057
17  ec016.397     3744734         59     58  18155791
18  ec016.430     1358877         49     47  19514668
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/b.py <<'E'
from common import *
for s in SS:
    d=raw(s); dc,cc=d['depth_check'],d['channel_check']; print('##',s,'ch',d['lfp_channel'])
    if s in('ec013.528','ec013.529','ec013.714','ec013.755','ec013.756','ec013.757','ec016.430','ec014.800','ec015.047'): continue
    for sh in sorted({v['shank'] for v in dc.values()}):
        g=[c for c in dc if dc[c]['shank']==sh]
        print(' ',sh,' '.join(('*' if c==d['lfp_channel'] else '')+f"{cc[c]['rel_rms']:.2f}{'' if cc[c]['ok'] else 'x'}/{dc[c]['sharp_wave']:.0f}/{dc[c]['theta_offset']:.0f}" for c in g))
E
cd $TMPDIR/dev; env/bin/python b.py; cd - >/dev/null
```

```
## ec013.527 ch 24
  1 0.95/-1870/51 0.93/-1791/50 0.93/-1614/46 0.93/-1296/41 0.97/-1019/36 0.96/-721/30 1.01/-449/23 0.97/-290/18
  2 0.95/-1770/50 0.94/-1634/48 0.95/-1337/44 0.95/-1081/38 1.01/-805/32 1.00/-613/27 1.06/-327/20 1.01/-228/17
  3 1.03/-773/34 1.03/-667/31 1.07/-389/25 1.11/-30/11 1.06/-243/19 1.05/-31/9 1.04/11/5 0.97/-40/5
  4 *1.30/100/-0 1.21/110/-1 1.10/74/-1 1.04/32/-0 0.97/-86/0 0.88/-268/3 0.86/-290/3
## ec013.528 ch 24
## ec013.529 ch 24
## ec013.713 ch 27
  1 0.95/-27/48 0.94/97/44 0.94/245/40 0.95/412/36 0.98/560/31 0.98/745/25 1.02/907/19 0.99/976/15
  2 0.94/-73/51 0.94/50/47 0.96/249/41 0.96/404/35 1.00/627/29 1.01/788/23 1.06/980/15 1.04/1135/9
  3 0.96/302/41 0.97/422/36 1.02/668/27 1.05/1039/11 1.02/834/20 1.04/1089/8 1.04/1232/2 1.00/1220/2
  4 1.06/618/27 1.09/806/19 1.11/1048/6 *1.11/1206/0 1.05/1252/-2 0.96/1220/-2 0.93/1195/-2
## ec013.714 ch 27
## ec013.754 ch 27
  1 0.96/-491/38 0.96/-283/34 0.96/-70/30 0.97/165/25 0.99/362/21 1.00/614/15 1.04/758/11 1.02/942/4
  2 0.96/-488/38 0.95/-326/36 0.96/-106/31 0.96/129/26 0.99/399/21 1.01/596/16 1.03/742/11 1.04/947/4
  3 0.96/-145/34 0.96/28/30 0.98/267/24 1.05/705/12 1.01/470/17 1.10/864/5 1.05/1059/-0 1.04/1043/-3
  4 1.01/350/23 1.04/547/17 1.10/797/7 *1.11/1000/-0 1.09/1113/-5 0.99/1101/-7 0.96/1063/-7
## ec013.755 ch 27
## ec013.756 ch 28
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mizuseki-2009/hc2.py'
s=open(p).read()
a=s.index("def _pick_pyramidal_channel"); b=s.index("def channel_depth_check"); c=s.index("def load_session")
new='''def _channel_ripple_rms(eeg, groups, seconds=600):
    """Ripple-band (140-230 Hz) RMS and soundness of every channel over the first ``seconds``.

    A channel is unsound when its LFP (below 50 Hz) correlates with the median of its shank at
    r < 0.8, or when its ripple-band RMS is above 1.5 times the median over channels. Both checks
    are standard choices, made after a first pass picked a noisy channel in session ec016.582.
    ``score`` is the median ripple-band RMS of a site and its sound neighbours on the shank (the
    lower of the two at the end of a shank), so that one noisy site cannot win alone.
    """
    n = min(len(eeg), int(seconds * FS_LFP))
    sos = signal.butter(4, [140, 230], btype="band", fs=FS_LFP, output="sos")
    sos_lo = signal.butter(4, 50, btype="low", fs=FS_LFP, output="sos")
    diag = {}
    for sh, g in enumerate(groups, 1):
        seg = eeg[:n, g].astype(np.float32)
        rms = np.sqrt((signal.sosfiltfilt(sos, seg, axis=0) ** 2).mean(axis=0))
        lo = signal.sosfiltfilt(sos_lo, seg, axis=0)
        med = np.median(lo, axis=1)
        for k, c in enumerate(g):
            r = np.corrcoef(lo[:, k], med)[0, 1] if len(g) > 2 else 1.0
            diag[c] = {"ripple_rms": float(rms[k]), "r_shank": float(r), "shank": sh,
                       "site": k + 1, "n_sites": len(g)}
    m = np.median([v["ripple_rms"] for v in diag.values()])
    for v in diag.values():
        v["ok"] = v["r_shank"] >= 0.8 and v["ripple_rms"] <= 1.5 * m
        v["rel_rms"] = v["ripple_rms"] / m
    for g in groups:
        for k, c in enumerate(g):
            near = sorted(diag[g[j]]["rel_rms"] for j in (k - 1, k, k + 1)
                          if 0 <= j < len(g) and (j == k or diag[g[j]]["ok"]))
            diag[c]["score"] = near[(len(near) - 1) // 2] if len(near) > 1 else 0.0
    return diag


def _sharp_waves(eeg, lfp):
    """Ripple-triggered sharp wave of every channel, ripples from the channel ``lfp``.

    Mean raw LFP within 10 ms of the ripple peaks minus the mean 200 to 400 ms before them
    (non-theta periods). Returns the values (A/D units) and the number of ripples.
    """
    t, ratio = theta_ratio(lfp)
    nt = np.interp(np.arange(len(lfp)) / FS_LFP, t, ratio) <= THETA_RATIO
    ev = np.round(detect_ripples(lfp, nt) * FS_LFP).astype(int)
    ev = ev[(ev > 500) & (ev < len(eeg) - 13)]
    if len(ev) == 0:
        return np.full(eeg.shape[1], np.nan), 0
    peak = np.mean([eeg[ev + j].mean(axis=0) for j in range(-12, 13)], axis=0)
    base = np.mean([eeg[ev + j].mean(axis=0) for j in range(-500, -249, 5)], axis=0)
    return peak - base, len(ev)


def pick_pyramidal_channel(eeg, groups, seconds=600):
    """CA1 pyramidal layer channel: where ripples are largest, at or above the sharp wave reversal.

    Among sound channels (``_channel_ripple_rms``) whose ripple-triggered sharp wave is not
    negative, the one with the largest ripple-band ``score``. The sharp wave is negative in
    stratum radiatum and reverses at the pyramidal layer, where ripples are largest; this is
    standard anatomy of CA1, and an assumption here since the files do not name the layer. The
    first version of this entry took the largest single-site ripple power (returned as ``first``
    and run as a variant), which picked isolated noisy sites and sites in stratum radiatum in
    some sessions. Theta phase of each channel minus that of the choice (``theta_offset``,
    circular, power weighted, first ``seconds``) shows how much the choice matters.
    """
    diag = _channel_ripple_rms(eeg, groups, seconds)
    ok = [c for c, v in diag.items() if v["ok"]]
    first = max(ok, key=lambda c: diag[c]["rel_rms"])
    seed = max(ok, key=lambda c: diag[c]["score"])
    sw, n_rip = _sharp_waves(eeg, eeg[:, seed].astype(np.float32))
    above = [c for c in ok if sw[c] >= 0] or ok
    ch = max(above, key=lambda c: diag[c]["score"])
    n = min(len(eeg), int(seconds * FS_LFP))
    zr = signal.hilbert(theta_filter(eeg[:n, ch]))
    for c, v in diag.items():
        zc = signal.hilbert(theta_filter(eeg[:n, c]))
        v["theta_offset"] = float(np.degrees(np.angle((zc * np.conj(zr)).sum())))
        v["sharp_wave"] = float(sw[c])
        v["n_ripples"] = n_rip
    return ch, first, diag


'''
s=s[:a]+new+s[c:]
s=s.replace('ch, rms = _pick_pyramidal_channel(eeg, xml["spike_groups"])','ch, first, rms = pick_pyramidal_channel(eeg, xml["spike_groups"])')
s=s.replace('    depth = channel_depth_check(eeg, xml["spike_groups"], ch, lfp)\n','    lfp_first = eeg[:, first].astype(np.float32)\n')
s=s.replace('"depth_check": depth, "clu_header"','"lfp_first": lfp_first, "lfp_first_channel": first, "clu_header"')
s=s.replace('''- CA1 pyramidal layer channel: the channel with the largest ripple-band (140-230 Hz, SEP ripple
  detection) power among sound channels, since ripples are largest in the pyramidal layer (a
  standard choice; the files do not say which channel is in the layer). See
  ``_pick_pyramidal_channel``.''','''- CA1 pyramidal layer channel: the channel with the largest ripple-band (140-230 Hz, SEP ripple
  detection) power, agreeing with its neighbours, among sound channels where the sharp wave is
  not negative (an assumption; the files do not say which channel is in the layer). See
  ``pick_pyramidal_channel``.''')
open(p,'w').write(s)
E
cd $TMPDIR/dev; time env/bin/python load.py | cut -c1-40; cat > c.py <<'E'
from common import *
for s in SS:
    d=raw(s); cc=d['channel_check']; ch=d['lfp_channel']; f=d['lfp_first_channel']; v=cc[ch]
    off=[x['theta_offset'] for x in cc.values() if x['ok']]
    print(s,'ch',ch,'shank',v['shank'],'site',v['site'],'rms %.2f score %.2f SW %.0f nrip %d'%(v['rel_rms'],v['score'],v['sharp_wave'],v['n_ripples']),'| first',f,'offset %.0f SW %.0f'%(cc[f]['theta_offset'],cc[f]['sharp_wave']),'| offsets %.0f..%.0f'%(min(off),max(off)))
E
env/bin/python c.py; cd - >/dev/null; date -u
```

```
ec013.527 12 s 0.485728 {1: (17, 15), 2:
ec013.528 17 s 0.528132 {1: (17, 16), 2:
ec013.529 17 s 0.567704 {1: (17, 12), 2:
ec013.713 16 s 0.616048 {1: (19, 16), 2:
ec013.714 17 s 0.760588 {1: (19, 13), 2:
ec013.754 18 s 0.958008 {1: (12, 11), 2:
ec013.755 14 s 0.616048 {1: (12, 10), 2:
ec013.756 13 s 0.760588 {1: (12, 9), 2: 
ec013.757 13 s 0.958008 {1: (12, 9), 2: 
ec013.808 16 s 0.616048 {1: (17, 13), 2:
ec013.844 15 s 0.760588 {1: (11, 8), 2: 
ec014.793 47 s 1.139976 {1: (5, 5), 2: (
ec014.333 78 s 2.895412 {1: (16, 10), 2:
ec014.800 51 s 1.1655 {1: (5, 3), 2: (8,
ec015.041 48 s 2.895412 {1: (13, 13), 2:
ec014.277 141 s 2.882152 {1: (26, 25), 2
ec015.047 55 s 1.677576 {1: (13, 9), 2: 
ec016.397 84 s 2.895412 {1: (4, 4), 2: (
ec016.430 81 s 2.882152 {1: (4, 4), 2: (
ec016.582 61 s 2.895412 {1: (2, 2), 2: (
[... 27 more lines not kept]
```

**Agent**

The new channels sit where ripples are largest and the sharp wave reverses. The references move by at most 32°. Next is the monosynaptic jitter test, one session per process.

**Agent calls Bash**

```bash
cat >> entries/mizuseki-2009/hc2.py <<'E'


# ---------------------------------------------------------------- monosynaptic pairs

def monosynaptic_pairs(units, rng, n_sur=1000, jitter_ms=5.0, batch=50):
    """Monosynaptic excitation and inhibition by the paper's jitter test, all pairs of one session.

    SEP, Cell Type Classification: "each spike in each neuron in the original data set was randomly
    and independently perturbed (or "jittered") on a uniform interval of [-5,+5] ms", 1000 times;
    cross-correlograms over [-20, 20] ms; global bands at 99% from the maximum and minimum of each
    surrogate over [-20, 20] ms; a peak above the upper band, or a trough below the lower band, in
    any 1 ms bin at a latency of [1, 5] ms. For pairs on one shank the 0-1 ms bin is not
    considered. The visual inspection the paper adds cannot be repeated.

    To save time a pair is dropped after the first 100 surrogates when more than 10 of them reach
    both the observed peak and the observed trough: a pair significant at 1% would do so with
    probability below 1e-6. Returns one dict per significant direction: presynaptic and postsynaptic
    unit index, ``kind`` ("exc" or "inh") and ``same_shank``; and the number of pairs with events.
    """
    t = [u["spikes"] * 1000.0 for u in units]
    nb = 40
    fwd, bwd = np.arange(21, 25), np.arange(15, 19)  # 1 ms bins of [1, 5) and (-5, -1] ms
    # the jitter of a unit is shared by its pairs, independent between units and surrogates
    J = [rng.uniform(-jitter_ms, jitter_ms, size=(batch, len(x))).astype(np.float32) for x in t]
    live, out, n_pairs = [], [], 0
    reach = 20.0 + 2 * jitter_ms
    for a in range(len(t)):
        for b in range(a + 1, len(t)):
            lo = np.searchsorted(t[b], t[a] - reach)
            n = np.searchsorted(t[b], t[a] + reach) - lo
            tot = int(n.sum())
            if tot < 20:  # too few events for any bin to leave the bands
                continue
            n_pairs += 1
            ia = np.repeat(np.arange(len(t[a])), n)
            ib = lo[ia] + np.arange(tot) - np.repeat(np.cumsum(n) - n, n)
            lag = (t[b][ib] - t[a][ia]).astype(np.float32)
            same = units[a]["shank"] == units[b]["shank"]
            use = np.ones(nb, bool)
            if same:
                use[[19, 20]] = False
            k = np.floor(lag + 20).astype(int)
            obs = np.bincount(k[(k >= 0) & (k < nb)], minlength=nb)
            peak = max(obs[fwd].max(), obs[bwd].max())
            trough = min(obs[fwd].min(), obs[bwd].min())
            live.append({"a": a, "b": b, "ia": ia, "ib": ib, "lag": lag, "same": same, "use": use,
                         "obs": obs, "peak": peak, "trough": trough, "mx": [], "mn": []})
    done = 0
    while done < n_sur and live:
        if done:
            for x in J:
                x[:] = rng.uniform(-jitter_ms, jitter_ms, size=x.shape)
        for q in live:
            offs = (np.arange(batch) * (nb + 2))[:, None]
            H = np.zeros((batch, nb))
            for c in range(0, len(q["lag"]), 40000):
                s = slice(c, c + 40000)
                d = q["lag"][s] + J[q["b"]][:, q["ib"][s]] - J[q["a"]][:, q["ia"][s]]
                k = np.clip(np.floor(d + 20).astype(np.int32), -1, nb) + 1
                H += np.bincount((k + offs).ravel(), minlength=batch * (nb + 2)).reshape(batch, nb + 2)[:, 1:-1]
            q["mx"].append(H[:, q["use"]].max(1))
            q["mn"].append(H[:, q["use"]].min(1))
        done += batch
        if done == 100:
            live = [q for q in live if (np.concatenate(q["mx"]) >= q["peak"]).sum() <= 10
                    or (np.concatenate(q["mn"]) <= q["trough"]).sum() <= 10]
    for q in live:
        up, dn = np.quantile(np.concatenate(q["mx"]), 0.99), np.quantile(np.concatenate(q["mn"]), 0.01)
        for pre, post, bins in ((q["a"], q["b"], fwd), (q["b"], q["a"], bwd)):
            for kind, sig in (("exc", (q["obs"][bins] > up).any()), ("inh", (q["obs"][bins] < dn).any())):
                if sig:
                    out.append({"pre": pre, "post": post, "kind": kind, "same_shank": q["same"]})
    return out, n_pairs
E
cat > $TMPDIR/dev/j.py <<'E'
from common import *
import resource
from concurrent.futures import ProcessPoolExecutor
def f(s):
    t=time.time(); d=raw(s)
    r,n=hc2.monosynaptic_pairs(d['units'],np.random.default_rng([6,SS.index(s)]))
    print(s,n,len(r),round(time.time()-t),'s',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),'GB',flush=True)
    return s,r,n
if __name__=='__main__':
    ss=sys.argv[1:] or SS
    with ProcessPoolExecutor(4) as ex: out=list(ex.map(f,ss))
    pickle.dump(out,open(T+'mono_%d.pkl'%len(ss),'wb'))
E
cd $TMPDIR/dev; time env/bin/python j.py ec013.527 ec013.844 ec014.793 ec013.756; cd - >/dev/null
```

```
ec014.793 72 0 0 s 0.15 GB
ec013.527 190 7 2 s 0.2 GB
ec013.844 67 3 2 s 0.21 GB
ec013.756 284 7 2 s 0.19 GB

real	0m3.632s
user	0m7.119s
sys	0m0.606s
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; time env/bin/python j.py; env/bin/python a.py >/dev/null 2>&1; cat > k.py <<'E'
from common import *
out=pickle.load(open(T+'mono_21.pkl','rb')); U=pd.read_pickle(T+'U.pkl')
U['ident']=''
for s,r,n in out:
    for i in range((U.session==s).sum()):
        e=any(x['pre']==i and x['kind']=='exc' for x in r); h=any(x['pre']==i and x['kind']=='inh' for x in r)
        e2=any(x['pre']==i and x['kind']=='exc' and not x['same_shank'] for x in r); h2=any(x['pre']==i and x['kind']=='inh' and not x['same_shank'] for x in r)
        ix=U.index[(U.session==s)&(U.i==i)]
        U.loc[ix,'ident']='both' if e and h else 'exc' if e else 'inh' if h else ''
        U.loc[ix,'ident_o']='both' if e2 and h2 else 'exc' if e2 else 'inh' if h2 else ''
print(U.ident.value_counts(),U.ident_o.value_counts())
print(U.groupby('ident')[['rate','t2p','asym','bi','acgm']].describe().T.to_string() if 0 else U.groupby('ident')[['rate','t2p','asym','bi','acgm']].quantile([.1,.25,.5,.75,.9]).round(2))
U.to_pickle(T+'U2.pkl')
main=hc2.classify(U.t2p,U.rate); v3=np.where(((U.t2p<.4)&(U.rate>1))|(U.rate>10),'int','pyr')
for thr in (0.5,1,2,3,5):
    print(thr,pd.crosstab(np.where(((U.t2p<.4)&(U.rate>thr))|(U.rate>10),'int','pyr'),U.ident).to_dict())
print('old',pd.crosstab(main,U.ident)); print(pd.crosstab(main,U.ident_o)); print(pd.crosstab(v3,U.ident_o))
print(pd.crosstab(pd.cut(U.t2p,[0,.29,.34,.375,.425,.6,2]),pd.cut(U.rate,[0,.1,.5,1,2,5,10,1000])))
print(pd.crosstab([U.rat,v3],1), pd.crosstab([U.rat,main],1))
E
env/bin/python k.py; cd - >/dev/null
```

```
ec013.527 190 7 2 s 0.2 GB
ec013.528 209 9 3 s 0.23 GB
ec013.529 172 14 7 s 0.26 GB
ec013.754 392 9 6 s 0.27 GB
ec013.755 355 8 2 s 0.26 GB
ec013.713 626 35 12 s 0.3 GB
ec013.756 284 7 3 s 0.27 GB
ec013.757 304 6 3 s 0.26 GB
ec013.844 67 3 2 s 0.27 GB
ec013.714 553 34 19 s 0.3 GB
ec013.808 397 16 10 s 0.3 GB
ec014.793 72 0 0 s 0.3 GB
ec014.800 69 0 0 s 0.3 GB
ec015.041 262 4 2 s 0.3 GB
ec014.333 462 20 15 s 0.35 GB
ec014.277 1283 17 23 s 0.49 GB
ec015.047 422 16 17 s 0.34 GB
ec016.430 386 14 14 s 0.45 GB
ec016.448 432 30 30 s 0.49 GB
ec016.397 866 34 46 s 0.52 GB
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 255,290p tools/entry.py; sed -n 405,460p tools/entry.py; cat > $TMPDIR/dev/e.py <<'E'
from common import *
from concurrent.futures import ProcessPoolExecutor
from scipy.signal.windows import dpss
def f(s):
    r=pickle.load(open(T+'th_'+s+'.pkl','rb')); e=r['epochs']; L=np.diff(e,axis=1)[:,0]
    return s,len(e),round(np.median(L),1),round(np.percentile(L,90),1),round(r['theta_s']), [int((L//w).sum()) for w in (4,5,10)]
if __name__=='__main__':
    for s in SS: print(*f(s))
E
cd $TMPDIR/dev; env/bin/python e.py; date -u
```

```
claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
    for path in claims_paths():
        data = validate(report, path, "claims") or {}
        ids = {c["id"] for c in data.get("claims", [])}
        claims_by_target[claims_target(data)] = ids
        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
                                                  default="")
        kinds_by_target[claims_target(data)] = {
            c["id"]: c.get("data", "dataset") for c in data.get("claims", [])}
        labels_used[claims_target(data)] = any(
            c.get("data") == "with_labels" for c in data.get("claims", []))
        for c in data.get("claims", []):
            for other in c.get("depends_on", []):
                if other not in ids:
                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
            if isinstance(load(Report(), p), dict) and load(Report(), p).get("entry") == entry["name"]]
    for path in sorted((ROOT / "attempts").glob("*.yaml")):
        attempt = load(report, path)
        if not isinstance(attempt, dict) or attempt.get("entry") != entry["name"]:
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mizuseki-2009/hc2.py'
s=open(p).read()
a=s.index("def classify("); b=s.index("# ---------------------------------------------------------------- ripples")
s=s[:a]+'''def classify(t2p_ms, rate_hz, t2p_thr=0.4, rate_min=1.0, rate_thr=10.0):
    """Putative interneuron when narrow and not nearly silent, or when the rate is high.

    Assumption: the paper separates hippocampal cells "on the basis of their autocorrelograms,
    waveforms and mean firing rates" (SEP, Cell Type Classification), the features taken together,
    and gives no thresholds. A unit is an interneuron when its trough-to-peak latency is below
    0.4 ms and its mean rate above 1 Hz, or when its mean rate is above 10 Hz. The first version of
    this entry called every narrow unit an interneuron (``rate_min=0``), which put 104 units firing
    at or below 1 Hz among them, implausible for CA1 interneurons. ``CLASS_VARIANTS`` holds the
    rules the notebook compares.
    """
    t2p_ms, rate_hz = np.asarray(t2p_ms), np.asarray(rate_hz)
    return np.where(((t2p_ms < t2p_thr) & (rate_hz > rate_min)) | (rate_hz > rate_thr), "int", "pyr")


CLASS_VARIANTS = {
    "type_or": dict(rate_min=0.0),  # narrow, or above 10 Hz (the rule of round 1)
    "type_wave": dict(rate_min=0.0, rate_thr=np.inf),  # narrow alone
    "type_strict": dict(rate_min=5.0),  # narrow and above 5 Hz, or above 10 Hz
}


'''+s[b:]
s=s.replace('def theta_session(d, side_cm, ratio_thr=THETA_RATIO, speed_thr=SPEED_CM_S):','def theta_session(d, side_cm, ratio_thr=THETA_RATIO, speed_thr=SPEED_CM_S, ref="lfp"):')
s=s.replace('''    and then restricted to theta epochs.
    """''','''    and then restricted to theta epochs. ``ref`` names the LFP used for epochs and phase ("lfp", or
    "lfp_first", the channel of the first version of the entry). ``cycle`` numbers the theta cycle
    of each spike.
    """
    lfp = d[ref]''')
i=s.index("def theta_session"); t=s[i:]
t=t.replace('theta_mask(d["lfp"],','theta_mask(lfp,').replace('theta_filter(d["lfp"])','theta_filter(lfp)').replace('dur = len(d["lfp"])','dur = len(lfp)')
t=t.replace('''            "ph_hil": spike_phase(tt, ph_hil),
''','''            "ph_hil": spike_phase(tt, ph_hil), "cycle": spike_cycle(tt, ph_max),
''')
s=s[:i]+t
s=s.replace('''# ---------------------------------------------------------------- circular statistics
''','''def spike_cycle(t, un):
    """Number of the theta cycle (peak to peak) each spike falls in, -1 where phase is undefined."""
    c = np.floor(np.interp(t, np.arange(len(un)) / FS_LFP, un) / 360.0)
    return np.where(np.isfinite(c), c, -1).astype(int)


# ---------------------------------------------------------------- circular statistics
''',1)
s=s.replace('''  1999)" (SEP, Cell Type Classification) without thresholds. ``classify`` uses the
  trough-to-peak latency of the mean filtered waveform and the mean rate; its thresholds are an
  assumption (see its docstring).''','''  1999)" (SEP, Cell Type Classification) without thresholds. ``classify`` uses the
  trough-to-peak latency of the mean filtered waveform and the mean rate together; its thresholds
  are an assumption (see its docstring).
- Monosynaptic pairs (``monosynaptic_pairs``): the jitter test of the SEP, Cell Type
  Classification. Unit-LFP frequency shift (``frequency_shift``): SEP, Phase precession analysis,
  second method, and Figure S16 legend for significant theta power.''')
s+='''

# ---------------------------------------------------------------- unit-LFP frequency shift

def frequency_shift(d, r, unit_index, nw=3.0, k=5, win_s=10.0):
    """Unit minus LFP theta frequency for the given units of one session, theta epochs only.

    SEP, Phase precession analysis, second method: multitaper spectra of the spike train and of the
    LFP (Jarvis and Mitra, 2001), and the lag of the peak of the cross-correlation of the two power
    spectra over 5-12 Hz. Spikes and LFP outside theta epochs are set to zero in both, in windows of
    ``win_s`` seconds (0.1 Hz grid) at least half inside theta epochs; the window is a choice, as the
    paper gives none. Spectra are mean-subtracted over 5-12 Hz before the cross-correlation, so that
    the finite band does not pull the peak to zero. Theta power is significant when the mean power
    within 0.5 Hz of the unit's peak is 30% above that at 4-6 and at 12-14 Hz (Figure S16 legend).
    Returns one dict per unit with ``shift`` (Hz, positive when the unit is faster) and ``sig``.
    """
    from scipy.signal.windows import dpss
    fs = FS_LFP / 5
    x = signal.resample_poly(d["lfp"].astype(np.float64), 1, 5)
    m = r["theta_mask"][::5][:len(x)].astype(float)
    n = int(win_s * fs)
    nw_ = len(x) // n
    M = m[:nw_ * n].reshape(nw_, n)
    keep = M.mean(1) >= 0.5
    if not keep.any():
        return []
    M = M[keep]
    tap = dpss(n, nw, k)
    nfft = int(round(10 * fs))
    f = np.fft.rfftfreq(nfft, 1 / fs)
    top = np.searchsorted(f, 15.0)

    def spec(y):
        y = y[:nw_ * n].reshape(nw_, n)[keep]
        y = (y - (y * M).sum() / M.sum()) * M
        return sum((np.abs(np.fft.rfft(y * w, nfft, axis=1)[:, :top]) ** 2).sum(0) for w in tap)

    f = f[:top]
    band = (f >= 5 - 1e-6) & (f <= 12 + 1e-6)
    lf = spec(x)[band]
    lf = lf - lf.mean()
    lags = np.arange(-band.sum() + 1, band.sum()) * (f[1] - f[0])
    out = []
    for i in unit_index:
        idx = (r["units"][i]["t"] * fs).astype(int)
        p = spec(np.bincount(idx[idx < len(x)], minlength=len(x)).astype(float))
        pk = f[band][np.argmax(p[band])]
        near = p[np.abs(f - pk) <= 0.5 + 1e-6].mean()
        sig = near > 1.3 * p[(f >= 4) & (f <= 6)].mean() and near > 1.3 * p[(f >= 12) & (f <= 14)].mean()
        q = p[band] - p[band].mean()
        out.append({"i": int(i), "shift": float(lags[np.argmax(np.correlate(q, lf, "full"))]), "sig": bool(sig),
                    "peak_hz": float(pk)})
    return out
'''
open(p,'w').write(s)
E
cat > $TMPDIR/dev/t.py <<'E'
from common import *
# synthetic check: unit faster than LFP by .6 Hz
rng=np.random.default_rng(0); n=int(1250*300); t=np.arange(n)/1250
d={'lfp':np.cos(2*np.pi*8*t).astype(np.float32)+.3*rng.normal(size=n).astype(np.float32)}
tt=np.arange(0,300,.001); 
def tr(fr): return tt[rng.random(len(tt))<.02*(1+.9*np.cos(2*np.pi*fr*tt))]
r={'theta_mask':(np.floor(t/4)%2==0),'units':[{'t':tr(8.6)},{'t':tr(8)},{'t':tr(7.5)},{'t':tt[rng.random(len(tt))<.02]}]}
print(hc2.frequency_shift(d,r,range(4)))
# jitter synthetic
a=np.sort(rng.uniform(0,2000,8000)); b=np.sort(np.r_[rng.uniform(0,2000,8000),a[rng.random(8000)<.05]+.0025]); c=np.sort(rng.uniform(0,2000,8000))
keep=np.ones(len(c),bool); j=np.searchsorted(a,c)-1; keep=~((c-a[j]>.001)&(c-a[j]<.004)&(rng.random(len(c))<.95)); c=c[keep]
print(hc2.monosynaptic_pairs([{'spikes':x,'shank':i} for i,x in enumerate((a,b,c))],rng))
E
cd $TMPDIR/dev; time env/bin/python t.py; cd - >/dev/null
```

```
[{'i': 0, 'shift': 0.6000000000000001, 'sig': True, 'peak_hz': 8.5}, {'i': 1, 'shift': 0.0, 'sig': True, 'peak_hz': 7.9}, {'i': 2, 'shift': -0.5, 'sig': True, 'peak_hz': 7.6000000000000005}, {'i': 3, 'shift': 1.8, 'sig': False, 'peak_hz': 9.8}]
([{'pre': 0, 'post': 1, 'kind': 'exc', 'same_shank': False}, {'pre': 0, 'post': 2, 'kind': 'inh', 'same_shank': False}], 3)

real	0m1.617s
user	0m1.460s
sys	0m0.151s
```

**Agent**

Both new helpers recover the effects I put into synthetic data. Now the notebook edits, scripted so I can rerun them.

**Agent calls Bash**

```bash
git show HEAD:entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb > $TMPDIR/dev/orig.ipynb
python3 - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/dev/orig.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'],nb['cells'][0].keys())
for i,c in enumerate(nb['cells']): print(i,c.get('id'),c['metadata'])
E
cat > $TMPDIR/dev/edit.py <<'PYEOF'
import json,os
T=os.environ['TMPDIR']+'/dev/'
nb=json.load(open(T+'orig.ipynb')); C=nb['cells']
src={i:''.join(c['source']) for i,c in enumerate(C)}
def rep(i,*prs):
    for a,b in prs:
        assert a in src[i],(i,a); src[i]=src[i].replace(a,b)
new={}   # after index -> list of (type, tags, source)
# ---- 1 imports
rep(1,('from concurrent.futures import ProcessPoolExecutor','from concurrent.futures import ProcessPoolExecutor\nfrom scipy.ndimage import gaussian_filter1d'))
# ---- 4 theta tables
rep(4,('''def theta_all(ratio_thr=hc2.THETA_RATIO, speed_thr=hc2.SPEED_CM_S):
    """Theta reduction of every session; returns per-session results and a unit table."""
    TH, rows = {}, []
    for s, d in RAW.items():
        rat, side, rew = INFO[s]
        r = hc2.theta_session(d, side, ratio_thr, speed_thr)
        TH[s] = r
''','''def _theta(args):
    s, kw = args
    return s, hc2.theta_session(RAW[s], INFO[s][1], **kw)

def theta_all(**kw):
    """Theta reduction of every session; returns per-session results and a unit table."""
    TH, rows = {}, []
    with ProcessPoolExecutor(max_workers=4) as ex:  # forked: the workers share RAW with this process
        TH = dict(ex.map(_theta, [(s, kw) for s in RAW]))
    for s, r in TH.items():
        rat, side, rew = INFO[s]
'''),('''    U["type"] = hc2.classify(U.t2p, U.rate)
''','''    U["type"] = hc2.classify(U.t2p, U.rate)
    for k, rule in hc2.CLASS_VARIANTS.items():
        U[k] = hc2.classify(U.t2p, U.rate, **rule)
'''))
# ---- 6 data check
i=src[6].index('print("\\nLFP reference channel')
j=src[6].index('print("\\nmembers of each tarball')
src[6]=src[6][:i]+'''hdr = {s: (sum(h - 2 for h, _ in d["clu_header"].values()), len(d["units"])) for s, d in RAW.items()}
print("\\nclusters named by the .clu headers less artifact and noise, and units with spikes in the session:", hdr)
print("totals:", np.sum(list(hdr.values()), axis=0).tolist(), "(the header counts the clusters of the whole day's sort, so it "
      "includes clusters without a spike in the session)")
print("\\nLFP reference channel (hc2.pick_pyramidal_channel). Ripple-band RMS is relative to the median channel; sharp wave is the "
      "ripple-triggered LFP in A/D units, negative in stratum radiatum; theta offset is the phase of a channel minus that of the choice.")
rows = []
for s, d in RAW.items():
    cc, c, f1 = d["channel_check"], d["lfp_channel"], d["lfp_first_channel"]
    off = [v["theta_offset"] for v in cc.values() if v["ok"]]
    rows.append({"session": s, "channel": c, "shank": cc[c]["shank"], "site": f"{cc[c]['site']}/{cc[c]['n_sites']}",
                 "rms": cc[c]["rel_rms"], "score": cc[c]["score"], "r_shank": cc[c]["r_shank"], "sharp_wave": cc[c]["sharp_wave"],
                 "ripples": cc[c]["n_ripples"], "round1_channel": f1, "round1_score": cc[f1]["score"], "round1_rms": cc[f1]["rel_rms"],
                 "round1_sharp_wave": cc[f1]["sharp_wave"], "round1_theta_offset": cc[f1]["theta_offset"],
                 "offset_min": min(off), "offset_max": max(off), "unsound": [k for k, v in cc.items() if not v["ok"]]})
CH = pd.DataFrame(rows)
print(CH.round(2).to_string())
print("ripple-band RMS by site along each shank, sessions whose round 1 channel moved theta by more than 20 degrees:")
for s in CH[CH.round1_theta_offset.abs() > 20].session:
    cc = RAW[s]["channel_check"]
    print(" ", s, {sh: [round(v["rel_rms"], 2) for v in cc.values() if v["shank"] == sh] for sh in sorted({v["shank"] for v in cc.values()})})
'''+src[6][j:]
# ---- 11/12 cell types
src[11]='''### Cell types

The paper separates hippocampal principal cells and interneurons by "autocorrelograms, waveforms
and mean firing rates" (Supplemental Experimental Procedures, Cell Type Classification), taken
together, without giving thresholds; hc-2 has no cell-type labels (the `structure` and `type`
fields of the .xml files are empty). The main classification (`hc2.classify`, an assumption) marks
a unit as a putative interneuron when its trough-to-peak latency is below 0.4 ms and its mean rate
above 1 Hz, or when its mean rate is above 10 Hz. Three other rules are run throughout: narrow or
above 10 Hz (`type_or`, the rule of round 1), narrow alone (`type_wave`), and narrow and above 5 Hz,
or above 10 Hz (`type_strict`).

As the paper did for EC cells, cells are also identified by their monosynaptic interactions
(`hc2.monosynaptic_pairs`, the jitter test of the same section). They check the rules here and are
used in the section on Figure S6.'''
src[12]='''print("trough-to-peak latency (ms) of all units:", np.round(np.sort(U.t2p.unique()), 2))
print(pd.crosstab(pd.cut(U.t2p, [0, 0.29, 0.34, 0.375, 0.425, 0.6, 2]),
                  pd.cut(U.rate, [0, 0.1, 0.5, 1, 2, 5, 10, 1000]), margins=True))
print("\\nfeatures by type (median), main rule:")
print(U.groupby("type")[["t2p", "asym", "rate", "burst_index"]].median().round(3))
print("features by type (median), narrow or above 10 Hz:")
print(U.groupby("type_or")[["t2p", "asym", "rate", "burst_index"]].median().round(3))
KT = list(hc2.CLASS_VARIANTS)
for k in ["type"] + KT:
    v = U[k]
    by = {rat: round(float((g[k] == "int").mean()), 3) for rat, g in U.groupby("rat")}
    print(f"{k:12s} pyr {int((v == 'pyr').sum()):4d}  int {int((v == 'int').sum()):4d}  int fraction {(v == 'int').mean():.3f}  "
          f"by rat {by}  int at or below 1 Hz {int(((v == 'int') & (U.rate <= 1)).sum())}")
frac_p = {"ec13": 205 / (940 + 205), "ec14": 80 / (832 + 80), "ec16": 44 / (528 + 44)}
print("paper, all tasks (Table S1), int fraction by rat:", {k: round(v, 3) for k, v in frac_p.items()},
      "; open field, all rats:", round(188 / (1083 + 188), 3))

def _mono(a):
    k, s = a
    return s, hc2.monosynaptic_pairs(RAW[s]["units"], np.random.default_rng([6, k]))
with ProcessPoolExecutor(max_workers=4) as ex:
    MONO = dict(ex.map(_mono, list(enumerate(RAW))))
def identify(other_shank_only=False):
    lab = []
    for r in U.itertuples():
        kinds = {x["kind"] for x in MONO[r.session][0] if x["pre"] == r.i and not (other_shank_only and x["same_shank"])}
        lab.append("both" if len(kinds) == 2 else (kinds.pop() if kinds else "none"))
    return lab
U["ident"], U["ident_other"] = identify(), identify(True)
print(f"\\nmonosynaptic pairs: {sum(n for _, n in MONO.values())} pairs tested in {len(MONO)} sessions, "
      f"{sum(len(x) for x, _ in MONO.values())} significant directions")
print("cells identified, pairs on any shank:", U.ident.value_counts().to_dict(), " pairs on different shanks:", U.ident_other.value_counts().to_dict())
print("paper, CA1 in all tasks (Table S1): 1001 exciting and 220 inhibiting of 3864; different shanks 379 and 84")
for k in ["type"] + KT:
    print(f"identified cells by {k}:", {i: g[k].value_counts().to_dict() for i, g in U[U.ident != "none"].groupby("ident")})
print(f"time {time.time() - T0:.0f} s")'''
# ---- 13/14 tables1
src[13]='''## tables1-cell-counts

> The study recorded 2744 EC neurons ... and 3864 CA1, 876 CA3 and 175 DG neurons; CA1 held 3270
> principal cells and 464 interneurons, of which ec13 gave 940 and 205, ec14 832 and 80, ec16 528
> and 44, and i01 970 and 135; 1083 CA1 principal cells and 188 CA1 interneurons were tested in the
> open field.

hc-2 holds only CA1 open-field sessions of rats ec13, ec14 and ec16. The counts per rat in Table S1
cover all tasks. The open-field counts are the "square" column of the tables "number of principal
neurons (interneurons) tested during each task", which give one total over rats: neither the table
nor its legend says which rats or sessions they come from, or whether rat i01 is among them, and
hc-2 does not say whether it holds all the open-field sessions of its rats. The counts are shown
session by session (O2 a) and once per unit (b; sessions of one day share cluster ids, data
descriptor 2c).'''
rep(14,('CA1 pyr, open field (paper: 4 rats incl. i01)','CA1 pyr, open field (paper: rats not stated)'),
 ('CA1 int, open field (paper: 4 rats incl. i01)','CA1 int, open field (paper: rats not stated)'),
 ('''for k in ["type_wave", "type_v3"]:
    print(f"\\nclassification variant {k}: session by session", U.groupby(k).size().to_dict())''','''for k in KT:
    print(f"classification {k}: session by session", U.groupby(k).size().to_dict())
print(f"\\nwhatever the classification: {len(U)} units with spikes, session by session, of either type; "
      f"lower bound of the paper's open-field principal cells alone {1083 - 108}, of both types {1083 - 108 + 188 - 19}")
print("clusters named by the .clu headers, session by session, with or without spikes:", int(sum(h for h, _ in hdr.values())))'''))
# ---- 17
rep(17,('for k in ["type_wave", "type_v3"]:','for k in KT:'),('print(f"\\nclassification {k}, pyramidal cells:")\n    print(modstats(U[U[k] == "pyr"]).round(3).to_dict())','print(f"classification {k}, pyramidal cells:", modstats(U[U[k] == "pyr"]).round(3).to_dict())'))
rep(18,('"ratio > 2, speed > 5": dict(speed_thr=5.0)}','"ratio > 2, speed > 5": dict(speed_thr=5.0),\n                 "round 1 reference channel": dict(ref="lfp_first")}'))
rep(18,('print(pd.DataFrame(rows).round(3).to_string())','print(pd.DataFrame(rows).round(3).to_string())\nprint(f"time {time.time() - T0:.0f} s")'))
for i in (21,27,30,33,42): rep(i,('["type_wave", "type_v3"]','KT'))
# ---- 24 variants for phase methods: none
# ---- 30 burst variants
src[30]+='''
def burst_vs_fast(df, th=TH):
    a = hc2.circ_stats(pooled(df, th=th, sel=lambda u: u["burst"]))[0]
    b = hc2.circ_stats(pooled(df, th=th, sel=lambda u: u["count"] == 10))[0]
    return round(float(abs(hc2.circ_diff(a, b))), 1)
print("difference of the circular means of burst and >=40 Hz spikes (deg), by classification:",
      {k: burst_vs_fast(U[U[k] == "pyr"]) for k in KT})
print("by theta epochs and reference:", {n: burst_vs_fast(uu[uu.type == "pyr"], th) for n, (th, uu) in VAR.items()})
print("by rat:", {rat: burst_vs_fast(pyr[pyr.rat == rat]) for rat in ["ec13", "ec14", "ec16"]})'''
# ---- 36 WW by cycle
rep(36,('''        rows.append({"rat": r.rat, "diff": hc2.circ_diff(ma, mb), "ww_p": watson_williams(a, b)[1]})''','''        # one value per theta cycle: spikes of one cycle are not independent
        ca, cb = cycle_means(a, u["cycle"][u["burst"]]), cycle_means(b, u["cycle"][u["single"]])
        rows.append({"rat": r.rat, "diff": hc2.circ_diff(ma, mb), "ww_p": watson_williams(a, b)[1],
                     "ww_cycle_p": watson_williams(ca, cb)[1]})'''),
('''rows = []
for _, r in U[U.type == "pyr"].iterrows():''','''def cycle_means(ph, cyc):
    """Circular mean phase of the spikes of each theta cycle."""
    ok = np.isfinite(ph)
    _, k = np.unique(cyc[ok], return_inverse=True)
    z = np.exp(1j * np.radians(ph[ok]))
    return np.degrees(np.angle(np.bincount(k, z.real) + 1j * np.bincount(k, z.imag))) % 360

rows = []
for _, r in U[U.type == "pyr"].iterrows():'''),
('("(b) Watson-Williams p < 0.05", int((B.ww_p < 0.05).sum()))]','("(b) Watson-Williams p < 0.05", int((B.ww_p < 0.05).sum())),\n                ("(b) on one value per theta cycle", int((B.ww_cycle_p < 0.05).sum()))]'))
rep(35,('5%, p < 0.05.','5%, p < 0.05. The Watson-Williams test treats spikes as independent, which spikes of one theta cycle\nare not, so it is also run on one mean phase per theta cycle.'))
# ---- 45 pairs
rep(45,('from scipy.ndimage import gaussian_filter1d\n',''),
('"pair": f"{ra.type}-{rb.type}", "lag_ms"','"pair": f"{ra.type}-{rb.type}",\n                         **{k: f"{getattr(ra, k)}-{getattr(rb, k)}" for k in KT}, "lag_ms"'),
('P["pair"] = P.pair.replace({"int-pyr": "pyr-int"})','''for k in ["pair"] + KT:
    P[k] = P[k].replace({"int-pyr": "pyr-int"})
# Figure S11 shows principal pairs (A) and principal cell-interneuron pairs (B); interneuron pairs are listed apart.
FIG = [("S11 A+B", P[P.pair != "int-int"])]'''),
('[("all", P)] + list(P.groupby("pair"))','FIG + list(P.groupby("pair"))'),
('for rat, g in P.groupby("rat"):\n    print(f"{rat}: pairs {len(g)}, Pearson r (unwrapped lag) {stats.pearsonr(g.phase_ms, g.lag_wrapped)[0]:.3f}")',
'''for (rat, pr), g in P.groupby(["rat", "pair"]):
    print(f"{rat} {pr}: pairs {len(g)}, Pearson r (unwrapped lag) {stats.pearsonr(g.phase_ms, g.lag_wrapped)[0]:.3f}")
for k in KT:
    print(f"classification {k}, Pearson r (unwrapped lag):",
          {pr: (len(g), round(stats.pearsonr(g.phase_ms, g.lag_wrapped)[0], 3)) for pr, g in P.groupby(k)})'''),
('g2 = P[P.lag_ms.abs() <= 62.5]\nr, p = stats.pearsonr(g2.phase_ms, g2.lag_ms)\nprint(f"variant, only pairs whose peak lies within +/-62.5 ms: {len(g2)}, Pearson r {r:.3f} (p {p:.2g})")',
'''for pr, g in P[P.lag_ms.abs() <= 62.5].groupby("pair"):
    print(f"variant, only pairs whose peak lies within +/-62.5 ms, {pr}: {len(g)}, Pearson r {stats.pearsonr(g.phase_ms, g.lag_ms)[0]:.3f}")
# A pair's peak lag is noisy when its CCG has few events: the correlation by number of events.
for pr, g in P[P.pair != "int-int"].groupby("pair"):
    print(f"{pr}, by CCG events in [-150, 150] ms:", {f"> {n}": (int((g.events > n).sum()), round(stats.pearsonr(
        g.phase_ms[g.events > n], g.lag_wrapped[g.events > n])[0], 3)) for n in [100, 300, 1000, 3000]})'''),
('"phase_ms": pred})','"phase_ms": pred,\n                         "events": h[win].sum()})'))
# ---- 48 ripples
src[48]='''EDGES = np.arange(-0.5, 0.5001, 0.005)
CT = (EDGES[:-1] + EDGES[1:]) / 2
def peri(t, ev):
    lo = np.searchsorted(t, ev - 0.5); hi = np.searchsorted(t, ev + 0.5)
    d = np.concatenate([t[a:b] - e for a, b, e in zip(lo, hi, ev)]) if len(ev) else np.array([])
    return np.histogram(d, EDGES)[0] / max(len(ev), 1) / 0.005

def ripple_rates(ref="lfp"):
    """Per unit (rows of U): ripple-triggered rate, rate outside ripples, and the same around random times."""
    rng = np.random.default_rng(2)
    PR, BASE, NULL, NRIP = [], [], [], {}
    for s, d in RAW.items():
        t_, ratio = hc2.theta_ratio(d[ref])
        nt = np.interp(np.arange(len(d[ref])) / hc2.FS_LFP, t_, ratio) <= hc2.THETA_RATIO
        ev = hc2.detect_ripples(d[ref], nt)
        NRIP[s] = (len(ev), nt.mean() * len(d[ref]) / hc2.FS_LFP)
        rnd = np.sort(rng.choice(np.flatnonzero(nt), len(ev), replace=False)) / hc2.FS_LFP
        dur = len(d[ref]) / hc2.FS_LFP
        near = np.c_[ev - 0.1, ev + 0.1]
        near = near[np.r_[True, np.diff(ev) > 0.2]] if len(ev) else near
        for i in range(len(d["units"])):
            tt = d["units"][i]["spikes"]
            PR.append(peri(tt, ev)); NULL.append(peri(tt, rnd))
            BASE.append((~hc2.in_epochs(tt, near)).sum() / (dur - 0.2 * len(near)))
    return np.array(PR), np.array(BASE), np.array(NULL), NRIP

NEAR, PRE = np.abs(CT) <= 0.05, (CT >= -0.5) & (CT <= -0.25)
def folds(M, base, w=1):
    """Fold increase of the group mean rate, baselines (a) and (b), bins of w x 5 ms."""
    g = M.mean(0); n = len(g) // w * w
    gb, cb = g[:n].reshape(-1, w).mean(1), CT[:n].reshape(-1, w).mean(1)
    pk = gb[np.abs(cb) <= 0.05 + 1e-9].max()
    return pk / gb[(cb >= -0.5) & (cb <= -0.25)].mean(), pk / base.mean()

def ok_fold(fp, fi):
    return [bool(abs(a - 6) <= 0.6 and abs(b - 3) <= 0.3) for a, b in zip(fp, fi)]

assert (U.groupby("session", sort=False).i.apply(lambda x: (x.values == np.arange(len(x))).all())).all() and list(U.session.unique()) == list(RAW)
PR, BASE, NULL, NRIP = ripple_rates()
print("ripples per session (count, non-theta seconds):", {s: (n, round(x)) for s, (n, x) in NRIP.items()})
print(f"total ripples {sum(n for n, _ in NRIP.values())}")
for ty in ["pyr", "int"]:
    k = (U.type == ty).values
    g = PR[k].mean(0); fa, fb = folds(PR[k], BASE[k])
    print(f"CA1 {ty}: {k.sum()} cells; peak {g[NEAR].max():.2f} Hz at {CT[NEAR][np.argmax(g[NEAR])] * 1000:.0f} ms; baseline (a) {g[PRE].mean():.2f} Hz, "
          f"(b) {BASE[k].mean():.2f} Hz; fold (a) {fa:.2f}, (b) {fb:.2f}; SEM at peak {(PR[k].std(0) / np.sqrt(k.sum()))[np.argmax(g)]:.2f}")
print("\\ngroup mean fold (a, b), pyramidal cells and interneurons; both within tolerance (a, b)?")
def line(name, k_p, k_i, PR=PR, BASE=BASE, w=1):
    fp, fi = folds(PR[k_p], BASE[k_p], w), folds(PR[k_i], BASE[k_i], w)
    print(f"  {name:34s} pyr {fp[0]:5.2f} {fp[1]:5.2f}   int {fi[0]:5.2f} {fi[1]:5.2f}   {ok_fold(fp, fi)}")
isp = lambda col: ((U[col] == "pyr").values, (U[col] == "int").values)
line("main, 5 ms bins", *isp("type"))
for w in [2, 4]:  # the bin of Figure S2 is not given
    line(f"main, {5 * w} ms bins", *isp("type"), w=w)
for c in KT:
    line(f"classification {c}", *isp(c))
P1, B1, _, N1 = ripple_rates("lfp_first")
line(f"round 1 channel, {sum(n for n, _ in N1.values())} ripples", *isp("type"), PR=P1, BASE=B1)
for rat in ["ec13", "ec14", "ec16"]:
    line(rat, *[k & (U.rat == rat).values for k in isp("type")])

print("\\nper cell: the ratio of each cell, not of the group mean (cells with a baseline above zero)")
def per_cell(M, k):
    g = M[k][:, :200].reshape(k.sum(), -1, 4).mean(2); cb = CT.reshape(-1, 4).mean(1)
    pre, pk = g[:, (cb >= -0.5) & (cb <= -0.25)].mean(1), g[:, np.abs(cb) <= 0.05 + 1e-9]
    q = lambda x, b: np.round(np.quantile(x[b > 0] / b[b > 0], [0.25, 0.5, 0.75]), 2).tolist()
    b = BASE[k]
    return {"peak (20 ms bins) / (a)": q(pk.max(1), pre), "peak / (b)": q(pk.max(1), b),
            "mean of +/-50 ms / (a)": q(pk.mean(1), pre), "mean of +/-50 ms / (b)": q(pk.mean(1), b)}, int((pre > 0).sum()), int((b > 0).sum())
for ty in ["pyr", "int"]:
    k = (U.type == ty).values
    q, na, nb = per_cell(PR, k); q0, _, _ = per_cell(NULL, k)
    print(f"  {ty}: cells with baseline (a) {na}, (b) {nb} of {k.sum()}; quartiles")
    for m in q:
        print(f"     {m:26s} ripples {q[m]}   random non-theta times {q0[m]}")
fig, ax = plt.subplots(figsize=(5, 3))
for ty, c in [("pyr", "k"), ("int", "r")]:
    ax.plot(CT * 1000, PR[(U.type == ty).values].mean(0), c, label=ty)
ax.set_xlabel("time from ripple power peak (ms)"); ax.set_ylabel("mean rate (Hz)"); ax.legend(); plt.show()'''
rep(47,('Only the CA1 fold increases are\ntestable (expected 6 +/- 0.6 and 3 +/- 0.3).','Only the CA1 fold increases are\ntestable (expected 6 +/- 0.6 and 3 +/- 0.3), and the criterion judges the mean rate per group. The\nratio taken cell by cell is shown as a variant, with the same measure around random non-theta times,\nas the peak of a sparse histogram exceeds its baseline by chance.'))
# ---- new sections
new[43]=[('markdown',[],'''## figs6-identified-cells

> The theta phase distributions of the groups are confirmed when only principal cells and
> interneurons physiologically identified by their monosynaptic interactions are considered.

CA1 cells identified as exciting or inhibiting by the paper's jitter test (cell types, above): all
pairs of a session, on the same or different shanks (Table S1, "exciting" and "inhibiting"), with
pairs on different shanks only as a variant. Cells with both signs of interaction are left out of
the main groups and shown apart. Group phase: (a) circular mean of the preferred phases of
significantly modulated cells, (b) peak of the pooled phase histogram (10 degree bins), for
identified cells and for all cells of the group. Reproduced when identified and all cells differ by
less than 90 degrees (ii) in each group and the order of the groups is the same; 45 degrees (i) is
reported. The claims file makes this claim depend on `fig2c-ec-cell-classes` for the jitter test
alone, which the CA1 spike times allow. The visual inspection of the pairs cannot be repeated.'''),
('code',['claim:figs6-identified-cells'],'''def gphase(df, th=TH):
    """Reading (a) with its cell count and 95% bootstrap interval, and reading (b)."""
    m = df[df.modulated]
    if len(m) == 0:
        return np.nan, 0, (np.nan, np.nan), np.nan
    mu = hc2.circ_stats(m.phase.values)[0]
    rng = np.random.default_rng(6)
    bs = [hc2.circ_diff(hc2.circ_stats(rng.choice(m.phase.values, len(m)))[0], mu) for _ in range(1000)]
    h = hist(pooled(df, th=th))
    return mu, len(m), tuple(np.round((mu + np.quantile(bs, [0.025, 0.975])), 0)), CEN[np.argmax(h)]

def compare(name, exc, inh, base=U, th=TH, col="type"):
    res = {}
    for g, idn, al in [("principal", exc, base[base[col] == "pyr"]), ("interneuron", inh, base[base[col] == "int"])]:
        a, b = gphase(idn, th), gphase(al, th)
        res[g] = (a, b)
        print(f"{name}, {g}: identified {len(idn)} cells ({a[1]} modulated), (a) {a[0]:.1f} [{a[2][0]:.0f}, {a[2][1]:.0f}], (b) {a[3]}; "
              f"all {len(al)} ({b[1]} modulated), (a) {b[0]:.1f}, (b) {b[3]}; difference (a) {abs(hc2.circ_diff(a[0], b[0])):.1f}, "
              f"(b) {abs(hc2.circ_diff(a[3], b[3])):.0f}")
    lead = [hc2.circ_diff(res["principal"][j][0], res["interneuron"][j][0]) for j in (0, 1)]
    print(f"   principal minus interneuron phase (a): identified {lead[0]:.1f}, all {lead[1]:.1f}; same order {bool(np.sign(lead[0]) == np.sign(lead[1]))}")

compare("main", U[U.ident == "exc"], U[U.ident == "inh"])
compare("cells of both signs counted as inhibiting", U[U.ident == "exc"], U[U.ident.isin(["inh", "both"])])
compare("identified and classified alike", U[(U.ident == "exc") & (U.type == "pyr")], U[U.ident.isin(["inh", "both"]) & (U.type == "int")])
compare("different shanks only", U[U.ident_other == "exc"], U[U.ident_other.isin(["inh", "both"])])
for k in KT:
    compare(f"classification {k}", U[U.ident == "exc"], U[U.ident == "inh"], col=k)
for n, (th, uu) in VAR.items():
    compare(n, uu[(U.ident == "exc").values], uu[(U.ident == "inh").values], base=uu, th=th)
print("identified cells by rat:", U[U.ident != "none"].groupby(["rat", "ident"]).size().to_dict())
print("inhibiting cells (inh and both):")
print(U[U.ident.isin(["inh", "both"])][["session", "shank", "cluster", "ident", "type", "rate", "t2p", "n_theta", "phase", "R", "modulated"]].round(2).to_string())
print("mean R and share modulated of included cells, identified exciting:", modstats(U[U.ident == "exc"]).round(3).to_dict())'''),
('markdown',[],'@figs6')]
new[49]=[('markdown',[],'''## figs16-open-field-smallest-shift

> The unit-LFP frequency shift results hold in each task separately, with the smallest shift in the
> open field for every neuron type.

hc-2 holds the open field alone, so the comparison between tasks is not testable. The criterion asks
then only for the shift in the open field to be reported: the lag of the peak of the
cross-correlation of the unit and LFP power spectra over 5-12 Hz (`hc2.frequency_shift`;
Supplemental Experimental Procedures, Phase precession analysis), for CA1 pyramidal cells with at
least 50 spikes and a rate above 0.1 Hz in theta epochs. Taper readings (a) time-bandwidth 3 with 5
tapers, (b) 5 with 9. The reference is CA1 theta; the paper reports "virtually identical results"
with local theta (Results, Phase precession in the hippocampus and EC, paragraph 3).'''),
('code',['claim:figs16-open-field-smallest-shift'],'''def _shift(a):
    s, idx, nw, k, win = a
    return [{"session": s, **x} for x in hc2.frequency_shift(RAW[s], TH[s], idx, nw, k, win)]
jobs = {s: U[(U.session == s) & (U.type == "pyr") & U.included].i.tolist() for s in RAW}
for name, (nw, k, win) in {"(a) NW 3, 5 tapers, 10 s windows": (3, 5, 10), "(b) NW 5, 9 tapers, 10 s windows": (5, 9, 10),
                           "NW 3, 5 tapers, 5 s windows": (3, 5, 5)}.items():
    with ProcessPoolExecutor(max_workers=4) as ex:
        F = pd.DataFrame([x for r in ex.map(_shift, [(s, i, nw, k, win) for s, i in jobs.items()]) for x in r])
    g = F[F.sig]
    print(f"{name}: {len(F)} pyramidal cells, {len(g)} ({100 * len(g) / len(F):.1f}%) with significant theta power; shift median {g['shift'].median():.2f} Hz, "
          f"mean {g['shift'].mean():.2f}, quartiles {g['shift'].quantile(0.25):.2f} to {g['shift'].quantile(0.75):.2f}; positive in {100 * (g['shift'] > 0).mean():.1f}%, "
          f"sign test p {stats.binomtest(int((g['shift'] > 0).sum()), int((g['shift'] != 0).sum())).pvalue:.2g}")
    print("   median by rat:", g.assign(rat=g.session.map(lambda s: INFO[s][0])).groupby("rat")["shift"].median().round(2).to_dict())
print(f"time {time.time() - T0:.0f} s")'''),
('markdown',[],'@figs16')]
exec(open(T+'text.py').read()) if os.path.exists(T+'text.py') else None
out=[]
for i,c in enumerate(C):
    c['source']=src[i].splitlines(True); out.append(c)
    for k,(ty,tags,s) in enumerate(new.get(i,[])):
        s=TXT.get(s,s) if 'TXT' in globals() else s
        d={'cell_type':ty,'id':f'r1-{i}-{k}','metadata':{'tags':tags} if tags else {},'source':s.splitlines(True)}
        if ty=='code': d.update(execution_count=None,outputs=[])
        out.append(d)
nb['cells']=out
json.dump(nb,open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb','w'),indent=1,ensure_ascii=False); open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb','a').write('\n')
PYEOF
cat > $TMPDIR/dev/run.py <<'E'
# dev run: same code, sessions from the cache
import json,os,sys,pickle,traceback,time
T=os.environ['TMPDIR']+'/dev/'; E='entries/mizuseki-2009/'
sys.path.insert(0,E); import matplotlib; matplotlib.use('Agg')
import hc2; hc2.load_session=lambda s: pickle.load(open(T+'raw/'+s+'.pkl','rb'))
nb=json.load(open(E+'reproduce_mizuseki_2009.ipynb')); G={'__name__':'__main__'}
t0=time.time()
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f'\n######## {i} {c["metadata"]} t={time.time()-t0:.0f}',flush=True)
    src=''.join(c['source']).replace('d["load_s"] = time.time() - t','d["load_s"] = time.time() - t; d["lfp"] = d["lfp"]')
    try: exec(compile(src,f'cell{i}','exec'),G)
    except Exception: traceback.print_exc(file=sys.stdout)
E
python3 $TMPDIR/dev/edit.py && (time $TMPDIR/dev/env/bin/python -W ignore $TMPDIR/dev/run.py > $TMPDIR/dev/out.txt 2>&1); grep -n "Error\|########" $TMPDIR/dev/out.txt; date -u
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5 dict_keys(['cell_type', 'id', 'metadata', 'source'])
0 3739da3e {}
1 1a694609 {}
2 f4f8d564 {}
3 9dd6d906 {}
4 7aad5cfe {}
5 fe2b76a2 {}
6 286926c6 {'tags': ['sanity']}
7 a41f96ea {}
8 eb2c049f {'tags': ['sanity']}
9 2fa38c3b {}
10 dc8e8f00 {'tags': ['sanity']}
11 7933bcde {}
12 cf0f35fa {'tags': ['sanity']}
13 a57faf9f {}
14 4cdbcd48 {'tags': ['claim:tables1-cell-counts']}
15 0120216f {}
16 6d59ea8b {}
17 8f442124 {'tags': ['claim:fig3d-hippocampal-modulation']}
18 e044e4ff {'tags': ['claim:fig3d-hippocampal-modulation']}
[... 83 more lines not kept]
```

**Agent**

The dev runner needs the code in the real `__main__` so the worker processes can find its functions. That's a problem with my runner, not the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/run.py <<'E'
import sys
def _dev_main():
    import json,os,pickle,traceback,time
    T=os.environ['TMPDIR']+'/dev/'; E='entries/mizuseki-2009/'
    sys.path.insert(0,E); import matplotlib; matplotlib.use('Agg')
    import hc2; hc2.load_session=lambda s: pickle.load(open(T+'raw/'+s+'.pkl','rb'))
    nb=json.load(open(E+'reproduce_mizuseki_2009.ipynb')); G=globals()
    t0=time.time()
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print(f'\n######## {i} {c["metadata"]} t={time.time()-t0:.0f}',flush=True)
        try: exec(compile(''.join(c['source']),f'cell{i}','exec'),G)
        except Exception: traceback.print_exc(file=sys.stdout)
if __name__=='__main__': _dev_main()
E
(time $TMPDIR/dev/env/bin/python -W ignore $TMPDIR/dev/run.py > $TMPDIR/dev/out.txt 2>&1); grep -n "Error\|########" $TMPDIR/dev/out.txt; tail -4 $TMPDIR/dev/out.txt; date -u
```

```
real	4m43.537s
user	11m40.641s
sys	1m37.642s
2:######## 1 {} t=0
5:######## 3 {} t=0
29:######## 4 {} t=3
32:######## 6 {'tags': ['sanity']} t=22
97:######## 8 {'tags': ['sanity']} t=22
104:######## 10 {'tags': ['sanity']} t=22
130:######## 12 {'tags': ['sanity']} t=35
167:######## 14 {'tags': ['claim:tables1-cell-counts']} t=123
200:######## 17 {'tags': ['claim:fig3d-hippocampal-modulation']} t=123
223:######## 18 {'tags': ['claim:fig3d-hippocampal-modulation']} t=123
238:######## 21 {'tags': ['claim:fig3-interneurons-min-ascending']} t=219
265:######## 24 {'tags': ['claim:figs9-phase-method']} t=221
276:######## 27 {'tags': ['claim:fig5-rate-phase-shift']} t=221
319:######## 30 {'tags': ['claim:fig5b-burst-double-peak']} t=228
334:######## 33 {'tags': ['claim:figs13-interneuron-rate']} t=230
350:######## 36 {'tags': ['claim:figs12b-burst-single-phase']} t=232
361:######## 39 {'tags': ['claim:figs19-fast-firing-minority']} t=232
[... 12 more lines not kept]
```

**Agent**

One bug (`lag_wrapped` used before it exists). Everything else ran. Reading the outputs.

**Agent calls Bash**

```bash
sed -n 32,62p $TMPDIR/dev/out.txt | cut -c1-400; sed -n 63,96p $TMPDIR/dev/out.txt | cut -c1-260; sed -n 97,262p $TMPDIR/dev/out.txt | cut -c1-330
```

```
######## 6 {'tags': ['sanity']} t=22
Sessions, rats and duration (s) from the LFP, the .whl file and the last spike:
      session   rat         day  maze_cm reward  n_channels  shanks    lfp_s    whl_s  last_spike_s  units  units_unsorted_times  noise_spikes  lfp_channel  theta_s  theta_hz  cm_per_px  load_s
0   ec013.527  ec13  2006-02-02      180   food          31       4  1060.10  1060.12       1060.09     37                     0        303962           24   701.73      7.96       1.04    0.01
1   ec013.528  ec13  2006-02-02      180   food          31       4  1604.40  1604.43       1604.40     37                     0        476265           24  1035.75      7.96       1.05    0.02
2   ec013.529  ec13  2006-02-02      180  water          31       4  1849.75  1849.78       1849.75     30                     0        414138           24  1071.57      8.01       1.09    0.02
3   ec013.713  ec13  2006-02-10      180  water          31       4  2270.41  2270.44       2270.36     48                     0        180471           26  1367.23      8.06       1.04    0.02
4   ec013.714  ec13  2006-02-10      180  water          31       4  2278.10  2278.12       2278.07     47                     0        189984           27  1351.47      8.17       1.05    0.02
5   ec013.754  ec13  2006-02-13      180  water          31       4  3234.40  3234.41       3234.35     37                     0        307082           26  2025.62      8.12       1.06    0.03
6   ec013.755  ec13  2006-02-13      180   food          31       4  1968.54  1968.56       1968.53     36                     0        379997           27  1431.20      8.17       1.03    0.00
7   ec013.756  ec13  2006-02-13      180  water          31       4  2423.60  2423.63       2423.59     33                     0        159751           28  1760.81      8.28       1.07    0.00
8   ec013.757  ec13  2006-02-13      180  water          31       4  2418.28  2418.30       2418.18     34                     0        1
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 263,411p $TMPDIR/dev/out.txt | cut -c1-420
```

```
theta epochs round 1 reference channel: pyr minimum 335, int minimum 315

######## 24 {'tags': ['claim:figs9-phase-method']} t=221
pyr: largest difference between methods 0.6 deg; within 90: True; within 45: True
int: largest difference between methods 0.4 deg; within 90: True; within 45: True
  group   method  modulated  group_mean_phase  R_of_prefs
0   pyr   maxima        459            211.06        0.77
1   pyr   minima        459            210.59        0.77
2   pyr  Hilbert        460            211.17        0.76
3   int   maxima         76            169.44        0.45
4   int   minima         76            169.09        0.45
5   int  Hilbert         76            169.08        0.45

######## 27 {'tags': ['claim:fig5-rate-phase-shift']} t=221
pyr
   category  Hz  cells  group_phase  mean_R  step_from_previous
0         1   4    494       246.58    0.29                 NaN
1         2   8    391       239.82    0.28               -6.76
2         3  12    316       226.24    0.26              -13.58
3         4  16    248       197.91    0.23              -28.33
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 412,530p $TMPDIR/dev/out.txt | cut -c1-500
```

```
######## 45 {'tags': ['claim:figs6-identified-cells']} t=232
main, principal: identified 210 cells (187 modulated), (a) 207.7 [201, 214], (b) 205; all 843 (459 modulated), (a) 211.1, (b) 235; difference (a) 3.4, (b) 30
main, interneuron: identified 7 cells (7 modulated), (a) 212.3 [75, 306], (b) 105; all 77 (76 modulated), (a) 169.4, (b) 195; difference (a) 42.9, (b) 90
   principal minus interneuron phase (a): identified -4.7, all 41.6; same order False
cells of both signs counted as inhibiting, principal: identified 210 cells (187 modulated), (a) 207.7 [201, 214], (b) 205; all 843 (459 modulated), (a) 211.1, (b) 235; difference (a) 3.4, (b) 30
cells of both signs counted as inhibiting, interneuron: identified 14 cells (14 modulated), (a) 198.7 [158, 230], (b) 105; all 77 (76 modulated), (a) 169.4, (b) 195; difference (a) 29.2, (b) 90
   principal minus interneuron phase (a): identified 9.0, all 41.6; same order True
identified and classified alike, principal: identified 170 cells (148 modulated), (a) 212.9 [207, 219], (b) 235; all 843 (459 modulated), (a) 211.1, (b) 235; difference (a) 1.8, (b) 0
identified and classified alike, interneuron: identified 8 cells (8 modulated), (a) 173.6 [61, 257], (b) 105; all 77 (76 modulated), (a) 169.4, (b) 195; difference (a) 4.1, (b) 90
   principal minus interneuron phase (a): identified 39.3, all 41.6; same order True
different shanks only, principal: identified 58 cells (56 modulated), (a) 198.2 [182, 213], (b) 155; all 843 (459 modulated), (a) 211.1, (b) 235; difference (a) 12.9, (b) 80
different shanks only, interneuron: identified 5 cells (5 modulated), (a) 143.4 [25, 277], (b) 105; all 77 (76 modulated), (a) 169.4, (b) 195; difference (a) 26.1, (b) 90
   principal minus interneuron phase (a): identified 54.8, all 41.6; same order True
classification type_or, principal: identified 210 cells (187 modulated), (a) 207.7 [201, 214], (b) 205; all 739 (428 modulated), (a) 211.6, (b) 235; difference (a) 4.0, (b) 30
classificatio
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/edit.py'; s=open(p).read()
s=s.replace('''# Figure S11 shows principal pairs (A) and principal cell-interneuron pairs (B); interneuron pairs are listed apart.
FIG = [("S11 A+B", P[P.pair != "int-int"])]\'\'\'),''','''P["lag_wrapped"] = (P.lag_ms + 62.5) % 125 - 62.5  # the lag unwrapped to one theta cycle, used below
# Figure S11 shows principal pairs (A) and principal cell-interneuron pairs (B); interneuron pairs are listed apart.
FIG = [("S11 A+B", P[P.pair != "int-int"])]\'\'\'),
('P["lag_wrapped"] = (P.lag_ms + 62.5) % 125 - 62.5\\ndef circ_corr','def circ_corr'),''')
# order: the removal must run before insertion of the new assignment -> handled since pattern includes newline+def
s=s.replace('''round(v["rel_rms"], 2) for v in cc''','''round(float(v["rel_rms"]), 2) for v in cc''')
s=s.replace('''# ---- 36 WW by cycle''','''rep(33,('{k: (round(v[0], 1), v[1]) for k, v in g.items()}','{k: (round(float(v[0]), 1), v[1]) for k, v in g.items()}'),
 ('abs(hc2.circ_diff(g[a][0], g[b][0]))','float(abs(hc2.circ_diff(g[a][0], g[b][0])))'))
src[33]=src[33].replace('for k in KT:\\n    print(f"classification {k}:",','for k in KT:\\n    print(f"classification {k}, {int((U[k] == \\'int\\').sum())} units:",')
rep(39,('inc = U[(U.type == "pyr") & U.included]','inc = U[(U.type == "pyr") & U.included]\\ncat = rate_table(inc).cells.values'),('RT["pyr"].cells.values / len(inc)','cat / len(inc)'))
rep(27,('for rat in ["ec13", "ec14", "ec16"]:\\n    T = rate','''+"""'''# 95% interval of the group shift, resampling cells (each with its phases in the two categories)
rng = np.random.default_rng(5)
pp = np.full((int((U.type == "pyr").sum()), 2), np.nan)
for j, (_, r) in enumerate(U[U.type == "pyr"].iterrows()):
    u = TH[r.session]["units"][r.i]
    for m, k in enumerate([1, 10]):
        ph = u["ph"][u["count"] == k]
        if len(ph) >= 50 and hc2.circ_stats(ph)[2] < 0.01:
            pp[j, m] = hc2.circ_stats(ph)[0]
bs = []
for _ in range(2000):
    q = pp[rng.integers(0, len(pp), len(pp))]
    bs.append(hc2.circ_diff(hc2.circ_stats(q[:, 1])[0], hc2.circ_stats(q[:, 0])[0]))
print(f"95% bootstrap interval of the group shift over cells: {np.quantile(bs, 0.025):.1f} to {np.quantile(bs, 0.975):.1f} deg; "
      f"resamples beyond 135 deg {np.mean(np.array(bs) < -135):.2f}")
for rat in ["ec13", "ec14", "ec16"]:
    T = rate'''"""+'''))
# ---- 36 WW by cycle''')
open(p,'w').write(s)
r=open(os.environ['TMPDIR']+'/dev/run.py').read()
r=r.replace("        if c['cell_type']!='code': continue\n","        if c['cell_type']!='code': continue\n        only=os.environ.get('ONLY')\n        if only and str(i) not in only.split(','): continue\n        if only and i==27: exec('KT=list(hc2.CLASS_VARIANTS); VAR={}; '+''.join(nb['cells'][21]['source']),G)\n")
open(os.environ['TMPDIR']+'/dev/run.py','w').write(r)
E
python3 $TMPDIR/dev/edit.py && time ONLY=1,3,4,27,39,48 $TMPDIR/dev/env/bin/python -W ignore $TMPDIR/dev/run.py > $TMPDIR/dev/out2.txt 2>&1; grep -n "bootstrap\|Error" $TMPDIR/dev/out2.txt; sed -n '/######## 39/,$p' $TMPDIR/dev/out2.txt | cut -c1-420
```

```
real	0m31.132s
user	0m58.235s
sys	0m14.171s
83:95% bootstrap interval of the group shift over cells: -138.2 to -127.8 deg; resamples beyond 135 deg 0.24
######## 39 {'tags': ['claim:figs19-fast-firing-minority']} t=24
fraction of CA1 pyramidal theta spikes per category (4..>=40 Hz): [0.231, 0.175, 0.142, 0.115, 0.092, 0.072, 0.055, 0.041, 0.029, 0.048]  spikes 978020
(a) low 4-12 Hz 0.549, high >=40 Hz 0.048: low > high True
(b) low <20 Hz 0.663, high >=20 Hz 0.337: low > high True
ec13: (a) low 0.550 high 0.055; (b) low 0.662 high 0.338
ec14: (a) low 0.515 high 0.048; (b) low 0.635 high 0.365
ec16: (a) low 0.592 high 0.037; (b) low 0.704 high 0.296

neuron level: proportion of 493 included pyramidal cells significantly modulated in each category: [0.89, 0.777, 0.637, 0.503, 0.448, 0.359, 0.312, 0.276, 0.221, 0.325]

######## 48 {'tags': ['claim:figs11-phase-time-agreement']} t=24
S11 A+B  pairs  5475: Pearson r 0.046 (p 0.00063), Spearman 0.108; lags within +/-62.5 ms 0.58
int-int  pairs   135: Pearson r 0.146 (p 0.092), Spearman 0.446; lags within +/-62.5 ms 0.87
pyr-int  pairs  1629: Pearson r 0.113 (p 5.1e-06), Spearman 0.289; lags within +/-62.5 ms 0.74
pyr-pyr  pairs  3846: Pearson r 0.021 (p 0.2), Spearman 0.041; lags within +/-62.5 ms 0.51

[... 24 more lines not kept]
```

**Agent**

All numbers are in place. Next are the conclusions, header and summary, written from these outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'PYEOF'
import re
TXT={}
# float printing in the pair cell
src[45]=src[45].replace('round(stats.pearsonr(g.phase_ms, g.lag_wrapped)[0], 3))','round(float(stats.pearsonr(g.phase_ms, g.lag_wrapped)[0]), 3))').replace('round(stats.pearsonr(\n        g.phase_ms[g.events > n], g.lag_wrapped[g.events > n])[0], 3))','round(float(stats.pearsonr(\n        g.phase_ms[g.events > n], g.lag_wrapped[g.events > n])[0]), 3))')
rep(0,
('| tables1-cell-counts | blocked: every expected count includes data hc-2 does not hold (counts shown) |','| tables1-cell-counts | blocked: ten of the twelve expected counts need other tasks, regions or rats; the two open-field totals cannot be matched to the sessions hc-2 holds (counts shown) |'),
('| figs2-ripple-sequence | tested on CA1 (fold increases) |','| figs2-ripple-sequence | tested on CA1 (fold increases) |\n| figs6-identified-cells | tested on CA1 (cells identified by the jitter test) |\n| figs16-open-field-smallest-shift | blocked: one task only (the CA1 open-field shift is reported, as the criterion asks) |'),
('fig3 EC and CA3/DG claims (5), fig3d-ec2','fig3 EC and CA3/DG claims (4), fig3d-ec2-strongest-modulation'),
('fig7b, figs16, figs18, fig7, fig8, figs6, discussion','fig7b, figs18, fig7, fig8, discussion'),
('''above
3 cm/s); the CA1 cell-type rule (trough-to-peak latency below 0.4 ms or mean rate above 10 Hz);
the pyramidal layer channel (largest ripple-band power among sound channels). Details are in the
docstring of `hc2.py`.''','''above
3 cm/s); the CA1 cell-type rule (trough-to-peak latency below 0.4 ms and mean rate above 1 Hz, or
mean rate above 10 Hz); the pyramidal layer channel (largest ripple-band power, shared by the
neighbouring sites, where the sharp wave is not negative). Details are in the docstring of `hc2.py`.

**Changed after the first verification round.** The cell-type rule (the first version called every
narrow unit an interneuron, 104 of them firing at or below 1 Hz) and the choice of the pyramidal
layer channel (the first version took isolated noisy sites, or sites in stratum radiatum, in some
sessions). Both choices were made from the units' rates and the depth profile of ripples and sharp
waves; both first versions are kept as variants (`type_or`, "round 1 reference channel").'''))
src[15]='''**Result: Not testable against the paper's numbers, so blocked (`data_missing`).** Ten of the twelve expected counts need other tasks, regions or rats that hc-2 does not hold. The two open-field totals (1083 principal cells, 188 interneurons) cannot be compared either: Table S1 does not say which rats or sessions they cover. hc-2 gives 843 putative pyramidal cells and 77 putative interneurons counted session by session (616 and 56 once per unit), and 739 and 181 under the rule of round 1. Whatever the classification, its 920 units of both types are fewer than the paper's open-field principal cells alone less 10% (975), which suggests that hc-2 holds only part of the paper's open-field units; the .clu headers name 1207 clusters, but 287 of them have no spike in the session.'''
src[19]='''**Result: Partially reproduced, resting on assumptions.** Mean R of the 459 significantly modulated CA1 pyramidal cells is 0.197 (expected 0.19 +/- 0.019, inside), and 93.1% of the 493 included cells are modulated (expected 84 +/- 8.4, just above the bound of 92.4). Across the theta-epoch and reference variants the percentage is 91.7 to 95.7 and R 0.174 to 0.202; only a theta ratio above 3 puts both values in tolerance. The cell-type rules give 93.2 to 93.3% and R 0.192 to 0.198. The CA3 and DG comparisons cannot be tested.'''
src[22]='''**Result: Reproduced for the CA1 groups hc-2 holds.** The population minimum is at 335 degrees for pyramidal cells and 325 for interneurons of CA1 pyramidal layer theta, inside both readings of the ascending phase (180-360 and 265-360), in each rat (305 to 345) and under every classification, theta-epoch and reference variant (315 to 335). In EC3 coordinates (CA1 leading by 0 to 80 degrees) the minima would be 255-335 and 245-325, inside reading (a) for any shift.'''
src[25]='''**Result: Reproduced for CA1.** The group mean preferred phases by the maxima, minima and Hilbert methods differ by at most 0.6 degrees for pyramidal cells and 0.4 for interneurons, within both 45 and 90 degrees.'''
src[28]='''**Result: Partially reproduced.** CA1 pyramidal cells move to earlier phases as instantaneous rate rises, every step between rate categories being an advance, by 133.1 degrees from 4 Hz to >= 40 Hz: the effect is present and just weaker than the criterion's 135 (the paper: more than 150). The 95% interval over cells is 127.8 to 138.2 degrees, so the data do not separate the shift from 135, but they do from 150. The 153 single cells modulated in both categories advance by a circular mean of 140.6 and a median of 134.6 degrees (90% advance). The classification variants give 133.1 to 133.9, the theta-epoch variants 132.8 to 134.3, the round 1 reference channel 129.0, and the rats 126.5, 149.6 and 132.8. EC2, CA3, DG and EC3 cannot be tested.'''
src[31]='''**Result: Partially reproduced.** One of the claim's two parts holds. The burst-spike histogram of CA1 pyramidal cells has two peaks (245 and 25 degrees; two von Mises components preferred by BIC), in each rat. Burst spikes do not share the phase of >= 40 Hz spikes: their circular means are 162 degrees apart (criterion within 90), and 102 to 169 under every classification, theta-epoch and reference variant and in each rat. EC2 cannot be tested.'''
src[34]='''**Result: Not reproduced, resting on the assumed cell classification.** The group mean phase of CA1 interneurons moves 44.8 degrees between 4 Hz and >= 40 Hz and 34.8 between 4 Hz and burst spikes, above the 33 degree bound. The result is close to the bound and depends on the rule: the strictest rule (narrow and above 5 Hz, or above 10 Hz; 62 units) gives 32.2, inside it, and the two rules that keep nearly silent narrow units give 60.6 and 64.2; the theta-epoch and reference variants give 33.1 to 44.7. Rat ec13 alone stays inside (18.7), ec14 (89.1) and ec16 (53.5) do not. The shift is about a third of that of pyramidal cells (133.1).'''
src[37]='''**Result: Reproduced for CA1.** Of 235 pyramidal cells modulated in both spike groups, 69 (29.4%) have burst and single-spike phases more than 90 degrees apart and 186 (79.1%) differ by Watson-Williams test, both far above 5% (binomial p 1.3e-33 and 9.6e-193). With one mean phase per theta cycle in place of single spikes, 184 (78.3%) differ, so the count does not come from treating spikes of one cycle as independent. EC2 is not in hc-2.'''
src[40]='''**Result: Reproduced for CA1.** Of CA1 pyramidal theta spikes, 0.549 fall at 4 to 12 Hz and 0.048 at >= 40 Hz (a); 0.663 below 20 Hz and 0.337 at or above (b); the same holds in each rat. The EC part cannot be tested.'''
src[43]='''**Result: Reproduced for CA1.** The group mean preferred phases of pyramidal cells in the three rats differ by at most 7.3 degrees and those of interneurons by at most 56.6, within 90 degrees (reading b, which decides); the interneurons are not within 45 (a). One CA1 reference in every rat may make rats look more alike than the paper's EC3 reference would.'''
src[46]='''**Result: Partially reproduced.** With the CCG lag unwrapped to one theta cycle (the criterion's reading), the phase-derived and CCG time offsets correlate at r = 0.674 for 1629 pyramidal cell-interneuron pairs (Figure S11B), but only r = 0.107 for 3846 pyramidal cell pairs (Figure S11A) and 0.307 over both (criterion r > 0.5). The split holds in each rat and under every classification rule (0.593 to 0.732 against 0.105 to 0.135), and pyramidal pairs stay low with more than 3000 CCG events (0.205). Interneuron pairs, which Figure S11 does not show, give 0.888. Without unwrapping r is 0.046 over the pairs of Figure S11.'''
src[49]='''**Result: Not reproduced.** Around 1542 ripples, the group mean rate of CA1 pyramidal cells peaks at 10.28 times (baseline -500 to -250 ms) or 7.56 times (rate outside ripples) its baseline, and that of interneurons at 4.26 or 2.06 times, against 6 +/- 0.6 and 3 +/- 0.3. No baseline reading, bin width, classification rule, reference channel or single rat puts both within tolerance. Pyramidal cells increase more than interneurons, as the paper states. Cell by cell, the median peak ratios are 12.0 and 9.95 for pyramidal cells and 4.0 and 1.85 for interneurons, also outside, and the peak of a sparse histogram exceeds its baseline by chance (2.4 and 1.33 around random times for pyramidal cells). One of the four cell-by-cell measures does fall in tolerance, the median ratio of the mean rate within 50 ms of the ripple to the pre-ripple rate (6.0 and 2.81); it is not the peak rate per group that the criterion judges, so it does not decide the outcome. The EC delays and recruitment cannot be tested.'''
TXT['@figs6']='''**Result: Partially reproduced for CA1.** Principal cells confirm: the 187 modulated cells identified as exciting have a group mean phase of 207.7 degrees against 211.1 for all CA1 pyramidal cells, 3.4 apart (30 by the histogram peak), within both 45 and 90 degrees and under every variant (1.8 to 12.9). Interneurons cannot be confirmed: the test identifies only 7 inhibiting cells, with a mean phase of 212.3 degrees, 42.9 from that of all interneurons but with a 95% interval from 75 to 306, and their histogram peak is 90 degrees away. The order of the two groups (interneurons earlier by 41.6 degrees in all cells) is not kept (4.7 degrees the other way); it is kept when the 7 cells of both signs are counted as inhibiting. Inspecting the pairs by eye, as the paper did, is not possible here. EC, CA3 and DG cells are not in hc-2.'''
TXT['@figs16']='''**Result: Blocked (`data_missing`), as hc-2 holds one task.** The open-field shift the criterion asks for is positive: of 493 CA1 pyramidal cells, 415 (84.2%) have significant theta power, and their median shift is 0.30 Hz (mean 0.29; 91.1% positive), the same under both taper readings and with 5 s windows. Whether it is the smallest of the tasks cannot be tested.'''
s=src[50]
a=s.index('| Claim | Outcome |'); b=s.index('A failure to reproduce')
s=s[:a]+'''| Claim | Outcome |
|---|---|
| tables1-cell-counts | blocked (data missing): other tasks, regions and rats; coverage of the open-field totals not stated |
| fig3d-hippocampal-modulation | partially reproduced (assumed) |
| fig3-interneurons-min-ascending | reproduced on CA1 (assumed) |
| figs9-phase-method | reproduced on CA1 (assumed) |
| fig5-rate-phase-shift | partially reproduced (assumed; CA1 advance 133 degrees) |
| fig5b-burst-double-peak | partially reproduced (assumed) |
| figs13-interneuron-rate | not reproduced (assumed; depends on the cell-type rule) |
| figs12b-burst-single-phase | reproduced on CA1 (assumed) |
| figs19-fast-firing-minority | reproduced on CA1 (assumed) |
| figs7-individual-rats | reproduced on CA1 (assumed) |
| figs6-identified-cells | partially reproduced on CA1 (assumed; principal cells confirm, 7 inhibiting cells are too few) |
| figs11-phase-time-agreement | partially reproduced (assumed) |
| figs2-ripple-sequence | not reproduced (assumed) |
| figs16-open-field-smallest-shift | blocked (data missing): one task; CA1 shift in the open field 0.30 Hz |
| 23 claims on EC, CA3, DG, other tasks and outside CSD data | blocked (data missing) |

'''+s[b:]
for x,y in (('''from a waveform and rate rule, as the paper's labels are not in hc-2.''','''from a waveform and rate rule, as the paper's labels are not in hc-2, and monosynaptic pairs are
not inspected by eye.'''),('''given and are varied.''','''given and are varied, and ripples come from the pauses of open-field sessions, while the paper
does not say which sessions its Figure S2 uses.'''),('''data (three of five rats, one of four tasks, one of four regions).''','''data (three of five rats, one of four tasks, one of four regions), and by its unit count probably
not all of that.''')):
    assert x in s,x; s=s.replace(x,y)
src[50]=s
PYEOF
python3 $TMPDIR/dev/edit.py && python3 - <<'E'
import json
nb=json.load(open('entries/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
print(''.join(nb['cells'][0]['source'])[1500:]); print(''.join(nb['cells'][-2]['source'])[-2600:])
t=json.dumps(nb,ensure_ascii=False)+open('entries/mizuseki-2009/hc2.py').read()
print('—' in t,'–' in t,'rather' in t)
for c in nb['cells']: assert c.get('id')
E
sed -i 's/runtime_minutes: 10/runtime_minutes: 13/' entries/mizuseki-2009/entry.yaml; date -u; python tools/entry.py check entries/mizuseki-2009 | tail -5
```

```
, and the tested claims are
tested on CA1 alone. hc-2 has no EC3 LFP, so theta phase is referred to the CA1 pyramidal layer
LFP (the paper's reference for rat i01 and for Figure S10); CA1 theta leads EC3 theta by 0 to 80
degrees in the paper.

| Claim | Tested here |
|---|---|
| tables1-cell-counts | blocked: ten of the twelve expected counts need other tasks, regions or rats; the two open-field totals cannot be matched to the sessions hc-2 holds (counts shown) |
| fig3d-hippocampal-modulation | tested on CA1 (expected values) |
| fig3-interneurons-min-ascending | tested on CA1 |
| figs9-phase-method | tested on CA1 |
| fig5-rate-phase-shift | tested on CA1 |
| fig5b-burst-double-peak | tested on CA1 |
| figs13-interneuron-rate | tested on CA1 |
| figs12b-burst-single-phase | tested on CA1 |
| figs19-fast-firing-minority | tested on CA1 |
| figs7-individual-rats | tested on CA1, three rats |
| figs11-phase-time-agreement | tested on CA1 pairs |
| figs2-ripple-sequence | tested on CA1 (fold increases) |
| figs6-identified-cells | tested on CA1 (cells identified by the jitter test) |
[... 54 more lines not kept]
```

**Agent**

The notebook edit passes the entry check. I'm starting the full clean run, and writing the attempt record alongside it.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mizuseki-2009/hc2.py'; s=open(p).read()
a='''    negative, the one with the largest ripple-band ``score``. The sharp wave'''
assert a in s
s=s.replace(a,'''    negative (among all sound channels when it is negative on every one), the one with the largest
    ripple-band ``score``. The sharp wave''')
open(p,'w').write(s)
E
git log -1 --format=%cI e12b483b; date -u; time python tools/entry.py all entries/mizuseki-2009 2>&1 | tail -15; date -u; ls executed/mizuseki-2009
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'PYEOF'
import yaml,subprocess,sys
P='attempts/mizuseki-2009-01.yaml'
R=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P],text=True))
O={o['claim']:o for o in R['outcomes']}
NB='reproduce_mizuseki_2009.ipynb'
CT=("Putative interneurons are units with a trough-to-peak latency below 0.4 ms and a mean rate above 1 Hz, or a mean rate above 10 Hz. "
"The paper separates hippocampal cells by autocorrelograms, waveforms and mean rates (Supplemental Experimental Procedures, Cell Type Classification) without thresholds, "
"and hc-2 has no labels; the rule is an assumption that uses waveform and rate together. Three variants are shown (narrow or above 10 Hz, the rule of round 1; narrow alone; narrow and above 5 Hz, or above 10 Hz).")
CH=("The CA1 pyramidal layer channel is the one with the largest 140-230 Hz power, shared by its neighbours on the shank, among channels that correlate with their shank, "
"are not outliers and have a sharp wave that is not negative; hc-2 does not say which channel is in the layer, so this is an assumption. The channel of round 1 (largest single-site power) is run as a variant.")
for o in R['outcomes']:
    d=o.get('deviations')
    if not d: continue
    d=[CT if x.startswith('Putative interneurons are units') else x for x in d]
    d=[x for x in d if not x.startswith('The CA1 pyramidal layer channel is the one')]
    if o['claim']!='tables1-cell-counts': d.insert(1 if d[0].startswith('Theta phase') else 0,CH)
    o['deviations']=d
def up(c,**k): O[c].update(k)
up('tables1-cell-counts',notes="Ten of the twelve expected counts need data hc-2 does not hold (EC and all-region totals, and per-rat counts of Table S1 that cover all tasks). The two open-field totals (1083 principal cells, 188 interneurons) are the square column of Table S1, which gives one total over rats and does not say which rats or sessions it covers, so they cannot be matched to hc-2's 21 sessions (a lack of metadata, the second reason for the block). The earlier statement that they include rat i01 had no support in the paper and is withdrawn. hc-2 gives 843 putative pyramidal cells and 77 putative interneurons counted session by session (616 and 56 once per unit), ec13 350 and 44, ec14 268 and 15, ec16 225 and 18; under the rule of round 1 739 and 181. Whatever the classification, the 920 units with spikes are fewer than 975, the lower bound for the paper's open-field principal cells alone, which suggests hc-2 holds only part of them; the .clu headers name 1207 clusters, 287 of them without a spike in the session.")
up('fig3-interneurons-min-ascending',notes="Tested on the CA1 groups hc-2 holds. The minimum of the pooled phase histogram is at 335 degrees for 843 pyramidal cells and 325 for 77 interneurons, inside both readings of the ascending phase (180-360 and 265-360), in each rat (305 to 345) and under every classification, theta-epoch and reference variant (315 to 335). Referred to EC3 with the paper's 0 to 80 degree lead of CA1, the minima would be 255-335 and 245-325, inside reading (a) for any shift. The EC and DG/CA3 groups of the statement cannot be tested.")
up('fig3d-hippocampal-modulation',measured=[0.197,93.1],notes="CA3 and DG are not in hc-2, so the claim is judged on its two CA1 values, as the criterion says. Mean R of the 459 significantly modulated pyramidal cells is 0.197 (expected 0.19 +/- 0.019, inside), and 93.1% of 493 included cells are modulated (expected 84 +/- 8.4, above the bound of 92.4). The theta-epoch and reference variants give 91.7 to 95.7% and R 0.174 to 0.202; only a ratio above 3 (91.7%, R 0.202) puts both values in tolerance. The classification variants give 93.2 to 93.3% and R 0.192 to 0.198. By rat 93.8, 89.0 and 97.3%; once per unit 93.0% and R 0.195. Interneurons give 98.7% and R 0.316. The comparisons with CA3 and DG cannot be tested.")
up('figs9-phase-method',notes="For CA1 pyramidal cells (459 modulated by maxima, 460 by Hilbert) and interneurons (76), the group mean preferred phases by the maxima, minima and Hilbert methods differ by at most 0.6 and 0.4 degrees, within both 45 and 90 degrees. Other groups are not in hc-2.")
up('figs11-phase-time-agreement',measured=0.307,notes="5475 CA1 pairs of the kinds Figure S11 shows, from the same session, both members modulated and more than 100 CCG events in [-150, 150] ms. With the CCG peak lag unwrapped to one theta cycle (the criterion's reading), the Pearson correlation with the phase difference as time is 0.674 for 1629 pyramidal cell-interneuron pairs (Figure S11B), 0.107 for 3846 pyramidal cell pairs (Figure S11A) and 0.307 over both (criterion r > 0.5, all p < 1e-10); circular correlations 0.758, 0.183 and 0.365. The split holds in each rat and under every classification variant (0.593 to 0.732 against 0.105 to 0.135), and pyramidal pairs with more than 3000 events give 0.205. The 135 interneuron pairs, which Figure S11 does not show, give 0.888 and are left out of the pooled value. Without unwrapping r is 0.046 over the pairs of the figure. The claim holds for principal-interneuron pairs and not for principal pairs. The measured value is the correlation over both kinds.")
up('fig5-rate-phase-shift',measured=133.1,notes="Tested on CA1 pyramidal cells; EC2, EC3, CA3 and DG are not in hc-2. The group mean preferred phase moves earlier at every step between rate categories, from 246.6 degrees at 4 Hz (494 cells) to 113.5 at >= 40 Hz (160 cells), an advance of 133.1 degrees, below the criterion's 135 (the paper's more than 150 less 10%). The 95% bootstrap interval over cells is 127.8 to 138.2. The 153 cells modulated in both categories advance by a circular mean of 140.6 and a median of 134.6 degrees (90% advance). The theta-epoch variants give 132.8 to 134.3, the classification variants 133.1 to 133.9, the round 1 reference channel 129.0, and the rats 126.5, 149.6 and 132.8. The effect is present and large, but weaker than the bound, which is what partially_reproduced describes. The round 1 verifier would give not_reproduced; the disagreement is recorded.")
up('fig5b-burst-double-peak',notes="CA1 pyramidal cells only (EC2 not in hc-2). The claim has two parts and one holds. The burst-spike phase histogram has two peaks under both readings, at 245 and 25 degrees of the smoothed histogram (a), in each rat, and with two von Mises components (means 230 and 37) preferred by BIC (72999 against 73386) (b). Burst spikes do not share the phase of >= 40 Hz spikes; circular means 277 and 115, 162 degrees apart (criterion within 90), and 102 to 169 under the classification, theta-epoch and reference variants and in each rat. The round 1 verifier would give not_reproduced; the disagreement is recorded.")
up('figs13-interneuron-rate',measured=44.8,notes="CA1 interneurons (65 modulated at 4 Hz, 61 at >= 40 Hz, 71 for bursts). The group mean phases are 202.1, 157.3 and 167.3 degrees; pairwise differences 44.8, 34.8 and 10.0, above the 33 degree bound. The result depends on the assumed rule. The strictest rule (62 units) gives a largest difference of 32.2, inside the bound; the two rules that keep nearly silent narrow units give 60.6 and 64.2. The theta-epoch and reference variants give 33.1 to 44.7. Rat ec13 alone gives 18.7, ec14 89.1 and ec16 53.5. The shift is about a third of that of pyramidal cells (133.1). Mean R falls with rate (Spearman -1.00). The question for the authors is which thresholds separated the cell types.")
up('figs2-ripple-sequence',measured=[10.28,4.26],notes="1542 ripples in 21 sessions. Peak of the group mean rate within +/-50 ms over baseline, 5 ms bins. CA1 pyramidal cells (843) 10.28-fold with baseline (a) -500 to -250 ms and 7.56-fold with (b) the rate outside ripples; interneurons (77) 4.26 and 2.06 (expected 6 +/- 0.6 and 3 +/- 0.3). Bins of 10 and 20 ms, the three classification variants, the round 1 reference channel and each rat alone do not put both in tolerance. Cell by cell, the median peak ratios (20 ms bins) are 12.0 and 9.95 for pyramidal cells and 4.0 and 1.85 for interneurons; around random non-theta times the same measure gives 2.4 and 1.33 for pyramidal cells. Of the four cell-by-cell measures one falls in tolerance, the median ratio of the mean rate within 50 ms to baseline (a) (6.0 and 2.81); it is not the peak rate per group the criterion judges and does not decide. Pyramidal cells are recruited more than interneurons, as the legend says. The EC delays and recruitment cannot be tested. Measured values are reading (a), 5 ms bins.")
O['figs2-ripple-sequence']['deviations'].append("Ripples come from the non-theta periods of open-field sessions, the only task in hc-2; the Figure S2 legend does not say which sessions or behaviour its ripples come from.")
up('figs19-fast-firing-minority',notes="CA1 pyramidal theta spikes (978020). Reading (a) 0.549 at 4-12 Hz against 0.048 at >= 40 Hz; reading (b) 0.663 below 20 Hz against 0.337 at or above; the same in each rat. 89% of 493 included cells are significantly modulated at 4 Hz and 32% at >= 40 Hz. The EC part cannot be tested.")
up('figs7-individual-rats',notes="CA1 groups in rats ec13, ec14 and ec16. Pyramidal cells (211, 138, 110 modulated) have group mean phases 213.9, 206.6 and 210.5 degrees, at most 7.3 apart, within 45 and 90 degrees; interneurons (43, 15, 18) 198.5, 161.3 and 141.9, at most 56.6 apart, within 90 (reading b, which decides) but not within 45 (a). Under the rule of round 1 the interneuron means are 194.0, 186.6 and 162.9. One CA1 reference in every rat may make rats look more alike than the paper's EC3 reference would. EC groups are not in hc-2.")
up('figs12b-burst-single-phase',notes="235 CA1 pyramidal cells modulated in both spike groups. 69 (29.4%) have burst and single-spike phases more than 90 degrees apart (a) and 186 (79.1%) differ by Watson-Williams test (b); binomial p against 5% 1.3e-33 and 9.6e-193. On one mean phase per theta cycle, which removes the dependence between spikes of a cycle, 184 (78.3%) differ. It holds in each rat. EC2 is not in hc-2.")
up('figs16-open-field-smallest-shift',notebook=NB,output='claim:figs16-open-field-smallest-shift',notes="hc-2 holds the open field alone, and the criterion makes the comparison between tasks not testable then. The shift it asks to be reported is positive. Of 493 CA1 pyramidal cells, 415 (84.2%) have significant theta power, with a median unit minus LFP frequency of 0.30 Hz (mean 0.29, 91.1% positive), the same with time-bandwidth 3 or 5 and with 5 s windows. The reference is CA1 theta, as there is no EC3 LFP; the paper reports virtually identical results with local theta (Results, Phase precession in the hippocampus and EC, paragraph 3).")
f6=O['figs6-identified-cells']; f6.pop('blocked_by')
th=[x for x in O['figs9-phase-method']['deviations'] if x.startswith('Theta')]
f6.update(outcome='partially_reproduced',assumed=True,notebook=NB,output='claim:figs6-identified-cells',
notes="Tested on CA1, as the round 1 verifier asked; EC, CA3 and DG cells are not in hc-2. The jitter test finds 210 exciting, 7 inhibiting and 7 cells of both signs among 920 units (8955 pairs). Principal cells confirm, with 187 modulated identified cells at 207.7 degrees against 211.1 for all pyramidal cells (3.4 apart; 30 by the histogram peak), 1.8 to 12.9 apart under the variants. The 7 inhibiting cells have a mean phase of 212.3 degrees, 42.9 from all interneurons, inside both readings, but with a 95% interval of 75 to 306, and by the histogram peak 90 degrees away. The order of the two groups in all cells (interneurons 41.6 degrees earlier) is not kept (4.7 the other way), and is kept when cells of both signs count as inhibiting. So the claim holds for principal cells, and the interneuron part rests on too few cells to be confirmed. The claims file makes this claim depend on fig2c-ec-cell-classes, blocked for missing EC cells; only its jitter test is used here.",
deviations=[th[0],CH,th[1],CT,
"Monosynaptic pairs by the jitter test of the Supplemental Experimental Procedures, Cell Type Classification (jitter of [-5, +5] ms, 1000 surrogates, 99% global bands over [-20, +20] ms, a bin outside the band at [1, 5] ms, the 0-1 ms bin left out for pairs on one shank). Pairs that 100 surrogates already show to be far from significant are not carried to 1000.",
"The paper inspected the significant pairs by eye and removed spurious ones; that cannot be repeated.",
"The paper does not say how a cell with both exciting and inhibiting interactions is counted; such cells are left out, with a variant that counts them as inhibiting."])
for x in ('fig2c-ec-cell-classes',): pass
F=R['findings']
F[0]['statement']="hc-2 holds only the CA1 open-field part of the paper's data, 21 sessions of rats ec13, ec14 and ec16. The entorhinal recordings, the CA3 and dentate recordings, the linear track, T-maze and wheel sessions, and rats ec12 and i01 are not in it, so 25 of the 37 claims cannot be tested. Its 920 units with spikes, of both types and counted session by session, are fewer than the 1083 CA1 principal cells the paper tested in the open field (Table S1), so it probably lacks part of the open-field sessions too; the data descriptor does not say."
for f in F:
    s=f['statement']
    if 'which channel lies in the CA1' in s:
        f['statement']="The files do not say which channel lies in the CA1 pyramidal layer, which the paper uses for ripples and as a theta reference, and some channels are noisy (in ec016.582 the channel with the largest ripple-band power correlates with its shank at r = 0.52; in ec013.808 one site has 1.35 times the median ripple-band power and its neighbour 0.97). Theta phase differs by up to about 70 degrees between channels of one session, so the choice matters. Positions in the .whl files are in video pixels with no scale."
    if 'How were theta epochs set' in s: f['statement']=s.replace('from 91.1 to 95.8%','from 91.7 to 95.7%')
    if 'What thresholds on autocorrelogram' in s:
        f['statement']="Question for the authors. What thresholds on autocorrelogram, waveform and mean rate separated CA1 principal cells from interneurons? Here a trough-to-peak latency below 0.4 ms with a mean rate above 1 Hz, or a mean rate above 10 Hz, was assumed, giving 8.4% interneurons against 14.8% in the paper's open-field counts. The interneuron rate-phase shift (figs13-interneuron-rate) is 44.8 degrees under this rule and 32.2 to 64.2 under the others, across the bound of 33."
    if 'ripple-triggered rates of Figure S2' in s:
        f['statement']="Question for the authors. For the ripple-triggered rates of Figure S2, which sessions and behaviour do the ripples come from, and what bin, baseline and averaging (group mean or cell by cell, peak or mean rate) define the 6-fold and 3-fold increases of CA1 pyramidal cells and interneurons? With a pre-ripple baseline the peaks of the group means here are 10.28 and 4.26 times baseline, with the rate outside ripples 7.56 and 2.06."
F.append({'kind':'methods_unavailable','statement':"Question for the authors. Which rats and sessions make up the open-field (square) counts of Table S1, and which of those sessions are in hc-2? Without that the counts of the dataset cannot be compared with the paper's."})

# ---------------- verification round 1
V=[]
def v(c,ag,out,reason,resp): V.append({'claim':c,'agrees':ag,'outcome':out,'reason':reason,'response':resp})
v('tables1-cell-counts',True,'blocked',"Blocked, metadata_insufficient. The per-rat counts cover all tasks, and hc-2 holds only the open field. For the open-field totals (paper 1083 principal cells / 188 interneurons; hc-2 739 / 181) the notebook asserts the paper's figure \"includes i01\" but shows nothing to support it. Whether hc-2 holds all of the paper's open-field sessions is also unknown.",
 "The statement about i01 is withdrawn. Table S1, read from the rendered page, gives the open-field counts as one total over rats, with no rats or sessions named. The block stays data_missing, since ten of the twelve expected counts need data that are absent; the lack of metadata for the two open-field totals is given in the notes as the second reason. The per-rat counts, the .clu header counts and a comparison free of the classification (920 units against 975) are printed.")
v('fig3d-hippocampal-modulation',True,'partially_reproduced',"Mean R 0.193 is inside 0.19 +/- 0.019. Percent modulated is 93.0% against 84 +/- 8.4 (limit 92.4), so just outside. Two of the four theta-epoch variants fall inside (91.1%, 92.0%). The CA1-vs-CA3/DG comparisons cannot be tested.",
 "No change of outcome. With the revised cell-type rule and reference channel the values are 0.197 and 93.1%, and one of the variants (ratio above 3) puts both in tolerance.")
v('fig3-interneurons-min-ascending',True,'reproduced',"Reproduced (CA1 only). Minimum bin is 335 for principal cells and 315 for interneurons. Both stay inside reading (a) after converting to EC3 phase with the 0-80 degree shift. The result is stable across rats, cell-type rules and epoch variants.",
 "No change of outcome. After the revision the minima are at 335 and 325 degrees.")
v('figs9-phase-method',True,'reproduced',"Maxima, minima and Hilbert methods differ by at most 0.7 degrees.","No change of outcome. The largest difference is now 0.6 degrees.")
v('fig5-rate-phase-shift',False,'not_reproduced',"CA1 principal cells advance by 130.2 degrees from 4 Hz to >= 40 Hz; the criterion needs more than 135. Every variant gives 129-131. Only the single-cell variant (-137, which the criterion reports but does not judge on) and rat ec14 (-147) exceed 135. The EC2 part cannot be tested.",
 "Outcome kept at partially_reproduced, and the disagreement recorded. The criterion for reproduced is not met, as the verifier says; the protocol describes an effect that is present but weaker as partially reproduced, and here every step between rate categories is an advance. The revised shift is 133.1 degrees, and its 95% interval over cells (127.8 to 138.2), now printed, includes the bound.")
v('fig5b-burst-double-peak',False,'not_reproduced',"Burst spikes and >= 40 Hz spikes differ by 154 degrees; the criterion requires under 90. The two-peak part does hold under both readings (peaks at 235 and 25 degrees; the two-component BIC is lower).",
 "Outcome kept at partially_reproduced, and the disagreement recorded. The claim states two findings and one of them holds, which the protocol describes as holding only in part. The failed part is now shown under every classification, epoch and reference variant and by rat (102 to 169 degrees).")
v('figs13-interneuron-rate',True,'not_reproduced',"The largest pairwise difference is 59.6 degrees, above the 33 degree limit. It stays above 33 under every cell-type and epoch variant (minimum 43.2).",
 "No change of outcome. With the revised cell-type rule the largest difference is 44.8 degrees. A stricter rule added in this round gives 32.2, inside the limit, so the notes and the conclusion now say that the outcome depends on the rule.")
v('figs12b-burst-single-phase',True,'reproduced',"Reproduced (CA1). 64 of 226 cells (28%) under reading (a) and 177 of 226 (78%) under reading (b), each against 5% chance, binomial p <= 3e-30. The Watson-Williams test treats spikes as independent, which inflates significance; the formula itself is correct, and reading (a) passes anyway.",
 "No change of outcome. The test is now also run on one mean phase per theta cycle, with nearly the same count (184 against 186 of 235 cells).")
v('figs19-fast-firing-minority',True,'reproduced',"Reproduced (CA1). Low against high rates, 0.546 vs 0.049 under reading (a), 0.662 vs 0.338 under (b); this holds in every rat. The EC part cannot be tested.",
 "No change of outcome. The proportion of modulated cells per rate category now counts included cells only; before, its numerator also counted a few cells that were not included.")
v('figs7-individual-rats',True,'reproduced',"Reproduced (CA1). Largest difference between rats is 8.5 degrees for principal cells and 31.9 for interneurons, inside both 45 and 90. In ec013.808 and ec013.844 the session-mean principal-cell phase is 248-265 degrees, against about 200-220 in other sessions, which may mean the reference channel is off the pyramidal layer; results by rat are robust to it. A single CA1 reference may make rats look more alike than the paper's EC3 reference would.",
 "No change of outcome. The depth profiles of ripples and sharp waves showed that the reference channel was an isolated noisy site in these two sessions, and off the layer in others; the choice was corrected, and the session means are now 236 and 208 degrees. With the revised cell-type rule interneurons differ by up to 56.6 degrees, within 90 but not within 45. The caution about the CA1 reference is in the conclusion.")
v('figs11-phase-time-agreement',True,'partially_reproduced',"After wrapping the lag to one cycle, principal-interneuron pairs give r = 0.614 (circular 0.659), which passes. Principal-principal pairs give r = 0.146 (circular 0.205), which fails. All pairs pooled give r = 0.361, which also fails. The pooled correlation includes interneuron-interneuron pairs, which Figure S11 does not show.",
 "No change of outcome. Interneuron pairs are now listed apart and left out of the pooled value (0.307). The correlations are given under every cell-type rule, by rat and by number of CCG events.")
v('figs2-ripple-sequence',True,'not_reproduced',"Firing increase during ripples, principal cells 10.05x under baseline (a), 7.41x under (b), against 6 +/- 0.6. Interneurons 4.41x and 2.12x against 3 +/- 0.3. No baseline reading puts either group inside tolerance. The stricter cell-type variant and a per-cell fold were not run, and either could move the result; the paper's Figure S2 ripple set is not stated. The onset/peak delays need EC data and cannot be tested.",
 "No change of outcome. The increases are now given under every cell-type rule, both reference channels, by rat and cell by cell, with the same measure around random times. One of the four cell-by-cell measures (mean rate within 50 ms) falls in tolerance and is reported; the criterion judges the peak of the group mean, which does not. The unstated ripple set is recorded as a deviation and as a question for the authors.")
v('figs6-identified-cells',False,'blocked',"Blocked (other, not attempted). Figure S6 includes hippocampal neurons. The jitter test for monosynaptic pairs can be run on hc-2's CA1 spike times (20 kHz), so the CA1 part could be tested. \"data_missing\" is wrong for that part.",
 "Agreed, and the CA1 part is now tested. The outcome changes from blocked to partially_reproduced. Identified principal cells confirm the phase of all principal cells (3.4 degrees apart), while only 7 inhibiting cells are found, too few to confirm the interneurons or the order of the two groups.")
v('figs16-open-field-smallest-shift',True,'blocked',"Blocked (data_missing). Open field is the only task, so the comparison between tasks cannot be tested. The criterion still asks for the open-field median shift to be reported, and the notebook does not report it.",
 "No change of outcome. The shift is now measured and reported (median 0.30 Hz, 91.1% of cells with significant theta power positive).")
for c in "fig2c-ec-cell-classes, figs4-ec2-bursting, fig1-ec3-ca1-theta-coherence, fig1-layer-reversals, fig3-dg-ca3-precede-ca1, fig3-ec-opposite-to-targets, fig3c-ec3-subset-locked, fig3-ec5-weakest, fig3d-ec2-strongest-modulation, figs10-ca1-reference, fig4a-ec-hippocampus-offsets, fig4a-pair-offset-ranges, fig4a-ec5-ca1-flat, fig4-ec2-ec3-opposite-lags, discussion-ec-interneurons-with-ec2".split(', '):
    v(c,True,'blocked',"Needs EC units or EC LFP, or CA3/DG units. The archive has none, no EC probe and only CA1 shanks in the shank maps."+(" Every bursting ordering involves EC, CA3 or DG." if c.startswith('figs4') else ''),"No change.")
for c in "figs8-task-invariance, fig6-hippocampal-precession, fig7a-precession-strength, figs15-ec3-no-precession, fig7b-frequency-shift, figs18-spike-phase-spectrum, fig7-ca1-highest-precession".split(', '):
    v(c,True,'blocked',"Needs several tasks, linear-track sessions, EC groups, or results that depend on those. The archive holds only open-field sessions.","No change.")
v('fig8-ec-population-predicts-sinks',True,'blocked',"Needs the CSD data of Montgomery et al. and EC populations; neither is in hc-2.","No change.")
order=[o['claim'] for o in R['outcomes']]; V.sort(key=lambda x:order.index(x['claim']))
assert sorted(order)==sorted(x['claim'] for x in V), set(order)^{x['claim'] for x in V}
date=subprocess.check_output(['git','log','-1','--format=%cs','e12b483b'],text=True).strip()
R['verifications']=[{'date':date,'kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"The handover of the first run, the executed notebook with the conclusions and summary removed, the helper module and the claims file, with the paper under paper/, and the archive's file list and metadata for the blocked claims.",'results':V}]
s=yaml.safe_dump(R,sort_keys=False,width=100,allow_unicode=True)
assert 'rather' not in s and '—' not in s
open(P,'w').write(s)
from collections import Counter; print(Counter(o['outcome'] for o in R['outcomes']),date)
PYEOF
python3 $TMPDIR/dev/rec.py; git diff --stat -- attempts; git diff -- attempts | head -60
```

```
2026-11-09T23:00:59Z
Mon Dec 28 02:51:06 UTC 2026
Installed kernelspec registry-mizuseki-2009 in executed/mizuseki-2009/.venv/share/jupyter/kernels/registry-mizuseki-2009
0 error(s)
pass  reproduce_mizuseki_2009.ipynb  (614 s)

real	10m22.270s
user	15m45.952s
sys	2m47.048s
Mon Dec 28 03:01:28 UTC 2026
reproduce_mizuseki_2009.ipynb
result.json
```

Result: not kept, because it reads the paper's text.

**Agent**

The clean run passed in 614 s. Now I'm comparing its numbers with the ones I wrote the conclusions from, and updating the README.

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 13/runtime_minutes: 11/' entries/mizuseki-2009/entry.yaml
sed -i "s/before, its numerator also counted a few cells that were not included/before, its numerator also counted cells that were not included/" $TMPDIR/dev/rec.py && python3 $TMPDIR/dev/rec.py
python3 - <<'E'
import json,os,re
T=os.environ['TMPDIR']+'/dev/'
nb=json.load(open('executed/mizuseki-2009/reproduce_mizuseki_2009.ipynb'))
ex='\n'.join(''.join(o.get('text',[])) for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='stream')
exl=set(l.strip() for l in ex.splitlines())
for f in ('out.txt','out2.txt'):
    for l in open(T+f):
        l=l.strip()
        if l and l not in exl and not re.search(r'^#####|np\.float64|^time |Traceback|File |\^\^|load_s|notebook run|^real|^user|^sys|loaded|theta reduction|ec0\d\d\.\d+ +ec1',l): print(f,'DIFF',l[:230])
err=[o for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='error']; print('errors',len(err))
print([l for l in ex.splitlines() if 'notebook run time' in l or l.startswith('loaded')])
i=ex.index('classification type_or, Pearson'); print(ex[i:i+900])
i=ex.index('neuron level'); print(ex[i:i+200])
# stderr
print(set(''.join(o['text'])[:200] for c in nb['cells'] for o in c.get('outputs',[]) if o.get('name')=='stderr'))
p='entries/mizuseki-2009/README.md'; s=open(p).read()
def r(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
r('| Table S1 cell counts | Blocked: data missing |\n| 25 claims on EC, CA3, DG, other tasks and outside CSD data | Blocked: data missing |',
'''| Phases confirmed in cells identified by monosynaptic pairs (Figure S6) | Partially reproduced (assumed) |
| Table S1 cell counts | Blocked: data missing |
| Smallest unit-LFP frequency shift in the open field | Blocked: data missing (one task; the CA1 shift is 0.30 Hz) |
| 23 claims on EC, CA3, DG, other tasks and outside CSD data | Blocked: data missing |''')
r('''of the pyramidal layer channel. The notebook shows the results under variants of each. The attempt
record,''','''of the pyramidal layer channel. The notebook shows the results under variants of each; the result
for interneuron phase and firing rate changes with the cell-type rule. The attempt record,''')
r('It takes about ten minutes, most of it streaming','It takes about eleven minutes, half of it streaming')
r('instantaneous rate and burst groups, waveform features, cell types and ripple detection. Other\n  notebooks on hc-2 can import it.','instantaneous rate and burst groups, waveform features, cell types, monosynaptic pairs, the\n  unit-LFP frequency shift, the choice of the pyramidal layer channel and ripple detection. Other\n  notebooks on hc-2 can import it.')
open(p,'w').write(s)
E
sed -n 25,50p entries/mizuseki-2009/README.md; python tools/entry.py check entries/mizuseki-2009 | tail -3; python tools/entry.py handover entries/mizuseki-2009 | tail -3; git status --short | grep -i "mizuseki\|executed\|questions"
```

```
Counter({'blocked': 25, 'reproduced': 5, 'partially_reproduced': 5, 'not_reproduced': 2}) 2026-11-09
out.txt DIFF neuron level: proportion of 493 included pyramidal cells significantly modulated in each category: [1.002, 0.793, 0.641, 0.503, 0.448, 0.359, 0.312, 0.276, 0.221, 0.325]
out.txt DIFF try: exec(compile(''.join(c['source']),f'cell{i}','exec'),G)
out.txt DIFF return object.__getattribute__(self, name)
out.txt DIFF AttributeError: 'DataFrame' object has no attribute 'lag_wrapped'
errors 0
['loaded 21 sessions in 358 s; peak memory of this process 1.11 GB', 'notebook run time 10.1 min; peak memory of this process 3.32 GB']
classification type_or, Pearson r (unwrapped lag): {'int-int': (252, 0.716), 'pyr-int': (1865, 0.594), 'pyr-pyr': (3493, 0.105)}
classification type_wave, Pearson r (unwrapped lag): {'int-int': (231, 0.688), 'pyr-int': (1832, 0.593), 'pyr-pyr': (3547, 0.126)}
classification type_strict, Pearson r (unwrapped lag): {'int-int': (87, 0.884), 'pyr-int': (1440, 0.732), 'pyr-pyr': (4083, 0.135)}
variant, only pairs whose peak lies within +/-62.5 ms, int-int: 118, Pearson r 0.872
variant, only pairs whose peak lies within +/-62.5 ms, pyr-int: 1201, Pearson r 0.700
variant, only pairs whose peak lies within +/-62.5 ms, pyr-pyr: 1961, Pearson r 0.141
pyr-int, by CCG events in [-150, 150] ms: {'> 100': (1629, 0.674), '> 300': (1577, 0.692), '> 1000': (1423, 0.722), '> 3000': (1149, 0.764)}
pyr-pyr, by CCG events in [-150, 150] ms: {'> 100': (3846, 0.107), '> 300': (2494, 0.139), '> 1000': (1116, 0.
neuron level: proportion of 493 included pyramidal cells significantly modulated in each category: [0.89, 0.777, 0.637, 0.503, 0.448, 0.359, 0.312, 0.276, 0.221, 0.325]

pyr ec13: 211 modulated cells,
set()
| 23 claims on EC, CA3, DG, other tasks and outside CSD data | Blocked: data missing |
[... 23 more lines not kept]
```

**Agent**

Every number in the clean run matches what the text was written from. Two last checks: a noisy-channel correlation carried over from the first record, and the README line wrap.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; env/bin/python -c "
from common import *
c=raw('ec016.582')['channel_check']; k=max(c,key=lambda x:c[x]['rel_rms']); print(k,c[k])
c=raw('ec013.755')['channel_check']; print('max SW 755',max(v['sharp_wave'] for v in c.values() if v['ok']))"; cd - >/dev/null
python3 - <<'E'
p='entries/mizuseki-2009/README.md'; s=open(p).read()
s=s.replace('''for interneuron phase and firing rate changes with the cell-type rule. The attempt record, with the reasons and the differences from the paper's method, is
''','''for interneuron phase and firing rate changes with the cell-type rule. The attempt record, with
the reasons and the differences from the paper's method, is
''')
open(p,'w').write(s)
E
python tools/entry.py check entries/mizuseki-2009 | tail -1; git diff --stat; ls executed/mizuseki-2009/handover; date -u
```

```
49 {'ripple_rms': 98.45186112740454, 'r_shank': 0.5168900943803024, 'shank': 7, 'site': 4, 'n_sites': 6, 'ok': False, 'rel_rms': np.float64(2.57985780025311), 'score': np.float64(1.0996363378924416), 'theta_offset': -2.3106225206186433, 'sharp_wave': 52.78375350140051, 'n_ripples': 63}
max SW 755 -104.83279178338005
0 error(s)
 attempts/mizuseki-2009-01.yaml                     |  677 ++-
 entries/mizuseki-2009/README.md                    |   14 +-
 entries/mizuseki-2009/entry.yaml                   |    2 +-
 entries/mizuseki-2009/hc2.py                       |  269 +-
 .../mizuseki-2009/reproduce_mizuseki_2009.ipynb    |  524 +-
 tools/agent_run.py                                 |   81 +-
 tools/archives/__init__.py                         |   49 +-
 tools/archives/crcns.py                            |    4 +-
 tools/archives/dandi.py                            |    7 +-
 tools/archives/dryad.py                            |   85 +-
 tools/archives/ebrains.py                          |    6 +-
 tools/archives/figshare.py                         |    6 +-
 tools/archives/openneuro.py                        |    9 +-
 tools/backfill_summaries.py                        |   21 +-
 tools/blind.sh                                     |    2 +-
 tools/build_dryad_targets.py                       |    7 +-
 tools/build_figshare_targets.py                    |    7 +-
[... 36 more lines not kept]
```

**Agent**

The round 1 revision of `mizuseki-2009-01` is done, and one outcome changed: `figs6-identified-cells`, from blocked to partially reproduced. The notebook ran from a clean environment in 614 s, the entry check reports 0 errors, and the handover is rebuilt. Nothing is committed.

## Outcomes
The record now has 5 reproduced, 5 partially reproduced, 2 not reproduced and 25 blocked.

- **`figs6-identified-cells`:** the verifier was right that the CA1 part could be tested.
  - **Principal cells:** identified cells match all principal cells (3.4° apart).
  - **Interneurons:** only 7 inhibiting cells were found, too few to confirm their phase or the order of the two groups.
- **Disagreements kept and recorded:** the verifier would call `fig5-rate-phase-shift` and `fig5b-burst-double-peak` not reproduced. I kept both as partially reproduced:
  - **`fig5-rate-phase-shift`:** the shift is present but just under the bound (133.1° against 135°, 95% interval 127.8 to 138.2).
  - **`fig5b-burst-double-peak`:** one of the claim's two parts holds.

## Corrected
- **Cell types:** the old rule called 104 nearly silent units interneurons. The new one uses waveform and firing rate together, and the old rule is kept as a variant.
- **Theta reference channel:** the verifier's suspicion was right. In five sessions the old choice was an isolated noisy site or lay below the pyramidal layer. I fixed the choice from depth profiles before looking at any outcome.
- **`tables1-cell-counts`:** I withdrew the unsupported statement that the paper's open-field counts include rat i01. The claim stays blocked as `data_missing`; the verifier's reason, missing metadata, is noted as the second one.
- **Smaller fixes:** interneuron pairs are out of the pooled `figs11` value, the count of blocked claims in the header is right, and a firing-rate proportion no longer counts cells that were not included.

## Added
- The outputs the verifier asked for are in the notebook, including the CA1 open-field frequency shift (median 0.30 Hz).
- There is a new question for the paper's authors about which sessions make up the Table S1 open-field counts. The ripple question now also asks which sessions were used.

## For round 2 to look at
- **`figs13-interneuron-rate`** (not reproduced) depends on the cell-type rule. It gives 44.8° against a 33° bound, but the strictest rule gives 32.2°.
- **`figs2-ripple-sequence`** (not reproduced) has one cell-by-cell measure that falls within tolerance. It is reported, but it is not the measure the criterion judges.

## Not done
- The paper's inspection of cell pairs by eye cannot be repeated.
- I could not establish whether hc-2 holds all of the paper's open-field sessions. Its 920 units are fewer than the paper's 1083 open-field principal cells alone, so it probably does not.
- I added no question for a reader, because the verifier reported no misreading in the claims file.

## End of run

44 turns, 40 minutes, $4.35 at API prices, result: success.
