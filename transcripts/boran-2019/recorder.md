# boran-2019 · recorder · run 52286948693

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; head -3 docs/pilot-notes/knierim-2000-02.md; ls transcripts/boran-2019 summaries docs/pilot-notes; python tools/readme_row.py boran-2019; wc attempts/boran-2019-01.yaml claims/boran-2019.yaml transcripts/boran-2019/*
```

**Agent calls Bash**

```bash
cat attempts/boran-2019-01.yaml; grep -n -B3 -A25 '000574' targets/dandisets.json
```

```
<persisted-output>
Output too large (65KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22962562-496b-42c5-ab05-6672ef58ca60/tool-results/bgpu3g1ig.txt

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

**Agent calls Bash**

```bash
cat claims/boran-2019.yaml
```

```
<persisted-output>
Output too large (97.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22962562-496b-42c5-ab05-6672ef58ca60/tool-results/bwliypcqv.txt

Preview (first 2KB):
schema_version: 3
id: boran-2019-01
datasets:
- archive: dandi
  id: '000574'
  version: 0.250815.1108
  doi: 10.48324/dandi.000574/0.250815.1108
  relation: primary
paper: doi:10.1126/sciadv.aav3687
date: '2026-10-30'
entry: boran-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 48 more lines not kept]
```

```
<persisted-output>
Output too large (66.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22962562-496b-42c5-ab05-6672ef58ca60/tool-results/bsnteceza.txt

Preview (first 2KB):
# Claims for Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science
# Advances 5, eaav3687, on dandiset 000574.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6436923), in
# paper/10.1126-sciadv.aav3687.txt, with its Results, figure legends and Methods, and the
# supplement aav3687_SM.pdf (figs. S1 to S6, table S1 and table S2, the statistics checklist)
# extracted into the same file. Table S1 is garbled by the extraction; it was read by its column
# order (subject, diagnosis, age, hemisphere of the hippocampal electrode with maximal PLV,
# tissue SOZ or non-SOZ, scalp electrode with maximal PLV, PLV peak frequency, individual PLV
# band, maximal PLV, PLV workload dependent and its band, PLV maintenance against encoding,
# EEG workload dependent, iEEG workload dependent, then the median band limits), and the
# medians it prints (6.0 to 11.5 Hz, 7.8 to 10.0 Hz) were recomputed from the rows to confirm
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# The data descriptor for the deposit (Boran et al. 2020, Sci Data 7, 30,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/boran-2019/*-report.md
```

```
<persisted-output>
Output too large (43.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22962562-496b-42c5-ab05-6672ef58ca60/tool-results/brtu5utvt.txt

Preview (first 2KB):
I answered the one question and amended the claims file.

**neurons-recorded** (claims file changed): The criterion was wrong to assign units to regions by electrode name.
- **What the paper does:** its Methods say contacts "were normalized to the MNI space and assigned to a brain region using the Brainnetome Atlas" and were verified by the neurosurgeon. Fig. 1D colours regions by "the positions of all electrode tips, i.e., the positions of the microelectrodes". The data descriptor adds that labels outside an MTL structure were entered by hand, and it lists an "Anatomical label updated after visual inspection of MRI" among the deposited data.
- **New criterion:** a unit's region now comes from the tip contact of its electrode, read two ways: (a) the hand-updated anatomical label, (b) the Brainnetome label. The electrode name (AH/PH, EC, A) is kept only as a variant.
- **Also in the answer:** the author must work out from the data which deposited contact is the tip. The counts stay exact, and this region assignment applies to every claim that groups neurons by region.
- **Marked** `answered: 2026-10-30`.

The quote check passes for all 34 quotes, but `tools/claims_check.py` reports one problem: the p-value 5e-05 in `behavior-rt-correct-incorrect` is not found in the text and needs confirming by reading. That claim is one I didn't edit. Nothing is committed.
The reader answered one question, on `neurons-recorded`. I re-ran every claim that groups neurons by region under the amended criterion; no outcome changed. The entry checks with 0 errors, all three notebooks pass from a clean environment (20, 13 and 14 minutes), and the handover is built in `executed/000574-boran-2019/handover/`. Nothing is committed.

...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22962562-496b-42c5-ab05-6672ef58ca60/tool-results/bgpu3g1ig.txt",
 "limit": 330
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
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/boran-2019 summaries; python tools/readme_row.py boran-2019; wc attempts/boran-2019-01.yaml claims/boran-2019.yaml transcripts/boran-2019/*; head -3 docs/pilot-notes/knierim-2000-02.md; tail -n 5 summaries/*.md | head -40
```

**Agent calls Bash**

```bash
head -c 28000 attempts/boran-2019-01.yaml
```

```
summaries:
README.md
abramson-2023-01.md
adams-2017-01.md
agarwal-2018-01.md
aimon-2019-01.md
aksenov-2026-01.md
alagapan-2016-01.md
alasfour-2024-01.md
ali-2023-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
ammann-2025-01.md
anderson-2025-01.md
andreassen-2022-01.md
andrews-2024-01.md
arbabi-2023-02.md
[... 803 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/boran-2019-01.yaml | head -c 29000
```

```
schema_version: 3
id: boran-2019-01
datasets:
- archive: dandi
  id: '000574'
  version: 0.250815.1108
  doi: 10.48324/dandi.000574/0.250815.1108
  relation: primary
paper: doi:10.1126/sciadv.aav3687
date: '2026-10-30'
entry: boran-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-12
  runner:
[... 446 more lines not kept]
```

```
de, as the amended neurons-recorded criterion
    says for every claim that groups neurons by region; reading (a) is the dandiset's location of contact
    1, which is the updated anatomical label (electrode-labels-gin), and reading (b) the Brainnetome label,
    which leaves out the 25 units of the four tip contacts labelled by hand. Contact 1 is taken as the
    tip because it lies nearest the midline in every bundle (data check). The electrode-name reading is
    a variant. Both readings run in the same notebook.
  - >-
    As a variant, the 28 units of subject 2's AHR, whose tip is labelled fusiform gyrus, are counted as
    entorhinal, which gives the paper's entorhinal count.
- claim: fig4e-workload-decoding-leave-one-subject-out
  outcome: reproduced
  notebook: reproduce_boran_2019_decoding.ipynb
  output: claim:fig4e-workload-decoding-leave-one-subject-out
  measured:
  - 71.6
  - 81.4
  notes: >-
    Leaving out the hippocampal units of one subject gives medians from 71.6% (without subject 1) to 81.4%
    under reading (a) of the regions and 71.8 to 82.3% under reading (b), inside the widened range 63.9
    to 89.1%.
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/boran-2019-01.yaml | head -c 29000
```

```
ubject 8 from contacts 1 and 3 gives 32; neither changes any maximal
    pair (reproduce_boran_2019_plv.ipynb).
  - The 49 trials of subject 8 session 5, whose EEG and iEEG hold only zeros, are left out.
  - >-
    The individual band is the run of significant PLV bins, as the claims file says (from the Results);
    the Methods give that name to the band in which the PLV differs between set sizes, and with it some
    tests find a difference, so the outcome rests on this too. A question is open on the band.
- claim: hfo-rates-unaffected
  outcome: blocked
  blocked_by: methods_underspecified
  notebook: reproduce_boran_2019.ipynb
  notes: >-
    The paper names neither the HFO detector (it cites Fedele et al. 2017, not supplied) nor the test
    nor the comparison; the claims file blocks the claim until the detector is supplied. The files hold
    the iEEG at 2 kHz but only for the 8 s of each trial.
- claim: sfc-maintenance-over-encoding
  outcome: partially_reproduced
  notebook: reproduce_boran_2019_sfc.ipynb
  output: claim:sfc-maintenance-over-encoding
  measured: 121
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/boran-2019/author-report.md; python -c "
import json
d=json.load(open('targets/dandisets.json'))
L=d if isinstance(d,list) else d.get('dandisets',d)
L=L.values() if isinstance(L,dict) else L
for x in L:
  if isinstance(x,dict) and '000574' in json.dumps(x)[:400]: print(json.dumps(x,indent=1)[:5000])"
```

```
I've finished the attempt on DANDI:000574 for steps 1 to 6: the entry is locked, checked (0 errors) and run, the record is written, and the verifier's package is built. Nothing is committed.

## 1. Outcomes (35 claims: 17 reproduced, 9 partially reproduced, 8 not reproduced, 1 blocked)

| Claim | Outcome |
|---|---|
| behavior-accuracy-set-size, behavior-capacity, behavior-rt-workload, behavior-rt-correct-incorrect | Reproduced |
| neurons-recorded | Not reproduced |
| spike-sorting-quality | Partially (waveform SNR 5.34 against 3.28 ± 1.56) |
| fig2b, fig2c (maintenance neurons, load dependence) | Reproduced |
| fig3e, fig3-probe-onset-not-movement | Reproduced (under one reading each) |
| fig3-probe-neurons-few-task-specific | Partially |
| fig4a dPCA | Not reproduced |
| fig4b speed | Partially (highest during retrieval, not encoding) |
| fig4c, figs3d | Reproduced |
| fig4d encoding decodes correct/incorrect | Not reproduced (51%) |
| fig4e workload decoding and its three follow-ups (leave-one-subject-out, maintenance neurons, no 6 against 8) | Reproduced |
| fig4f retrieval decodes IN/OUT | Not reproduced |
| fig5 subject 1: EEG power / hippocampal power / neurons / PLV with Pz | Partially / Reproduced / Partially / Partially |
| fig6-plv-all-subjects, fig6-plv-workload-eight-of-nine | Partially |
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86001 attempts/boran-2019-01.yaml
```

```
oad
    agrees: true
    outcome: reproduced
    reason: I agree with all 36 stated outcomes.
    response: No change.
  - claim: behavior-rt-correct-incorrect
    agrees: true
    outcome: reproduced
    reason: I agree with all 36 stated outcomes.
    response: No change.
  - claim: electrode-labels-gin
    agrees: true
    outcome: reproduced
    reason: I agree with all 36 stated outcomes.
    response: No change.
  - claim: neurons-recorded
    agrees: true
    outcome: partially_reproduced
    reason: >-
      I agree with all 36 stated outcomes, with these qualifications. The criterion does not define a
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/boran-2019; cat answer-report.md author-answers-report.md author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md
```

```
I answered the one question and amended the claims file.

**neurons-recorded** (claims file changed): The criterion was wrong to assign units to regions by electrode name.
- **What the paper does:** its Methods say contacts "were normalized to the MNI space and assigned to a brain region using the Brainnetome Atlas" and were verified by the neurosurgeon. Fig. 1D colours regions by "the positions of all electrode tips, i.e., the positions of the microelectrodes". The data descriptor adds that labels outside an MTL structure were entered by hand, and it lists an "Anatomical label updated after visual inspection of MRI" among the deposited data.
- **New criterion:** a unit's region now comes from the tip contact of its electrode, read two ways: (a) the hand-updated anatomical label, (b) the Brainnetome label. The electrode name (AH/PH, EC, A) is kept only as a variant.
- **Also in the answer:** the author must work out from the data which deposited contact is the tip. The counts stay exact, and this region assignment applies to every claim that groups neurons by region.
- **Marked** `answered: 2026-10-30`.

The quote check passes for all 34 quotes, but `tools/claims_check.py` reports one problem: the p-value 5e-05 in `behavior-rt-correct-incorrect` is not found in the text and needs confirming by reading. That claim is one I didn't edit. Nothing is committed.
The reader answered one question, on `neurons-recorded`. I re-ran every claim that groups neurons by region under the amended criterion; no outcome changed. The entry checks with 0 errors, all three notebooks pass from a clean environment (20, 13 and 14 minutes), and the handover is built in `executed/000574-boran-2019/handover/`. Nothing is committed.

**What the answer changed.** The claims file now takes a unit's region from the tip contact of its electrode, under two readings: (a) the anatomical label updated after visual inspection of MRI, and (b) the Brainnetome label. The electrode name becomes only a varia
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/boran-2019/verifier-1-report.md transcripts/boran-2019/verifier-2-report.md
```

```
Exit code 2
cat: transcripts/boran-2019/verifier-1-report.md: No such file or directory
cat: transcripts/boran-2019/verifier-2-report.md: No such file or directory
```

**Agent calls Bash**

```bash
grep -n "statement:\|  - id:\|^- id:\|kind:\|central\|title:\|authors:\|source:" -A3 claims/boran-2019.yaml | head -c 28000
```

```
grep: claims/boran-2019.yaml: No such file or directory
```

**Agent calls Bash**

```bash
head -c 7000 claims/boran-2019.yaml; grep -n "000574" -B2 -A12 targets/dandisets.json | cut -c1-1500 | head -60; python -c "
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else str(d[0])[:300])"
```

```
Exit code 1
head: cannot open 'claims/boran-2019.yaml' for reading: No such file or directory
grep: targets/dandisets.json: No such file or directory
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    d=json.load(open('targets/dandisets.json'))
                ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tail -n 2); do echo "== $f"; cat $f; done; grep -rl "converted by CatalystNeuro" docs/pilot-notes | head -3; grep -rh -A1 "converted by CatalystNeuro" docs/pilot-notes | head -6; cat summaries/boran-2022-01.md; head -3 docs/pilot-notes/boran-2022-01.md
```

```
Exit code 1
grep: docs/pilot-notes: No such file or directory
grep: docs/pilot-notes: No such file or directory
cat: summaries/boran-2022-01.md: No such file or directory
head: cannot open 'docs/pilot-notes/boran-2022-01.md' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/boran-2019/verifier-1-report.md transcripts/boran-2019/verifier-2-report.md
```

```
## A. Outcomes

These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
| fig3-probe-neurons-few-task-specific | partially_reproduced | IN/OUT count is 8 in one reading (b/paired
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml
d=json.load(open('targets/dandisets.json'))
def f(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and '000574' in v for v in o.values()): print(json.dumps(o,indent=1)[:4000]);return
        for k,v in o.items():
            if k in('000574','DANDI:000574'): print(k,json.dumps(v,indent=1)[:4000])
            else: f(v)
    elif isinstance(o,list):
        for v in o:f(v)
f(d)
c=yaml.safe_load(open('claims/boran-2019.yaml'))
print({k:(v if k!='claims' else len(v)) for k,v in c.items()}.__repr__()[:9000])
for x in c['claims']: print(x['id'],'|',x.get('source') or x.get('location'),'|',x.get('statement'),'|',x.get('data'), x.get('level'),x.get('parent'),x.get('kind'),x.get('depends_on'))
E
```

```
{
 "dandiset": "000574",
 "name": "Dataset of human medial temporal lobe neurons, scalp and intracranial EEG during a verbal working memory task",
 "published_version": "0.250815.1108",
 "asset_count": 37,
 "size_gb": 107.32,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Homo sapiens - Human"
 ],
 "approaches": [
  "electrophysiological approach"
 ],
 "papers": [
  {
   "doi": "10.1126/sciadv.aav3687",
   "title": "Persistent hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory load",
   "relation": "IsSupplementTo",
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
head -n 75 claims/boran-2019.yaml | tail -n 55; sed -n '1,40p' docs/pilot-notes/boran-2022-01.md; grep -rh -A2 "converted by CatalystNeuro" docs/pilot-notes | head -9; cat questions/boran-2019.yaml 2>/dev/null | head -c 6000; git status --short | head
```

```
# requested from the authors"). It links the task (Presentation,
# www.neurobs.com/ex_files/expt_view?id=266, not read; stimulus software) and Combinato
# (spike sorting, run before the data were deposited). The data descriptor names the G-Node
# deposit doi:10.12751/g-node.d76994
# (gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM, master at commit
# 0b27b34ecd0da217e4403bdd080b4a0d78f155fd, read 2026-10-23). Its code_MATLAB folder holds one
# script, Load_Data_Example_Script.m, which only reads and plots the NIX files (metadata, iEEG,
# scalp EEG, trial events, spike times, waveforms, electrode MNI coordinates). No analysis
# method below is settled by code. The dandiset's related resources name the GIN deposit as
# a variant form of it and the conversion code (github.com/janhohenheim/usz-neuro-conversion),
# which was not read.
#
# Data the paper used: nine epilepsy patients (table S1; ages 24, 39, 18, 28, 20, 31, 47, 56
# and 19 for subjects 1 to 9, which match Table 1 of the data descriptor, so subject numbers
# are the same in both papers) with depth electrodes in hippocampus, entorhinal cortex and
# amygdala, each with nine microwires at its tip; 36 sessions in total (up to seven per
# subject), 50 trials per session. Task: modified Sternberg task. Fixation [-6, -5] s;
# encoding [-5, -3] s, a string of eight consonants of which the middle 4, 6 or 8 are the
# memory items (set size; the outer positions are X); maintenance [-3, 0] s; probe letter at
# 0 s, answered IN or OUT by button press, then acoustic feedback. Times are relative to probe
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tail -n 2); do echo "== $f"; cat $f; done; cat summaries/boran-2022-01.md; awk '/^  - claim|^- date/{next}1' /dev/null; grep -n "answered\|third" attempts/boran-2019-01.yaml | head
```

```
== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import textwrap,re
P=["""Seventeen claims reproduced on the dataset, ten partially, seven not reproduced and one blocked, `hfo-rates-unaffected`, as `methods_underspecified`, since the paper names neither the detector of high-frequency oscillations nor the test; the link claim `electrode-labels-gin`, which the author added, is counted apart and reproduced. Four outcomes rest on an assumption: `fig4b-speed-lowest-maintenance` on the width of the dPCA smoothing kernel, `fig6-plv-maintenance-over-encoding` and `soz-plv-no-difference` on how the tapers are combined in the phase locking value (PLV), the second also on the definition of the individual band, and `fig6-power-unchanged-individual-band` on the trials and frequency range. The first verification round agreed with 34 of the 36 outcomes and gave `neurons-recorded` and `fig6-power-unchanged-individual-band` as partially reproduced where the record had not reproduced; the author took the first and kept the second. The second round agreed with all 36, and nothing was proposed after it, so there was no third round. It pins version 0.250815.1108. The paper, Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald and Sarnthein, "Persistent hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory load" (Science Advances 5, eaav3687), records single units, iEEG and scalp EEG in nine epilepsy patients doing a Sternberg task with 4, 6 or 8 letters, and reports hippocampal neurons that keep firing during maintenance and carry workload, and hippocampal-scalp PLV that rises with workload and during maintenance. The claims were written from the version of record and its supplement, and a check of the claims file corrected 14 of them before the attempt; the paper links no analysis code. Every claim but the blocked one could be tested. The four behavior claims reproduce, with F(2, 72) = 37.28 for accuracy by set size against 40.25. Maintenance neurons are most frequent in hippocampus (20.0% against 20.6%), 22 of them are load dependent against 21, in one of four combinations of selection and test, and hippocampal neurons decode workload during maintenance at 80.5% against 80%, with entorhinal cortex and amygdala not significant. `fig3e-probe-neurons-entorhinal` and `fig3-probe-onset-not-movement` also reproduce, under different probe windows. Not reproduced are the decoding of later correctness during encoding (52.9% against 80%, at the level of scrambled data), the decoding of the response before the press (80% for all neurons, one point below the tolerance, corrected P = 0.19) and the dPCA separation of set sizes, where the first three components explain 34.4% against 44.7% and set sizes 6 and 8 are not farther apart than with shuffled labels (P = 0.50). The partial outcome of `fig4b-speed-lowest-maintenance` and the reproduced one of `fig4c-distance-largest-maintenance` need opposite z-score readings, so no single dPCA run gives both. All nine subjects have a significant PLV pair, but 83 to 94% of pairs do with permuted trials, and the band limits are out of tolerance; eight of nine subjects have a higher PLV at set size 8 under one reading, in bands that differ from the paper's, and 4 of nine exceed encoding during maintenance under the adopted reading against eight. No subject matches table S1 on electrode, hemisphere and PLV together, EEG power is unchanged in 4 of nine subjects where five are needed, and the posterior gradient has R2 = 0.045 against 0.118. Spike-field coherence is higher in maintenance than in encoding in all 27 bins from 4 to 30 Hz, but coupling to the iEEG is above chance, against the paper. The author asked a reader how units are assigned to regions; the answer replaced the electrode name by the label of the tip contact, and the rerun changed no outcome. Round 1 found that the spike-field estimator favoured maintenance, that the dPCA smoothing padded the trial edges with zeros and was run at one kernel width, that the EEG power test used the wrong electrodes, that the probe-onset result depended on circular selection and that the missing units would fit one missing session; all were corrected or tested in reply, the last with the G-Node deposit, which changed only `neurons-recorded`. Round 2 found that the dPCA numbers came from a development run and that some sentences had no output behind them, which were corrected. The full run after round 1 had been cut off in the dPCA notebook, whose parallel workers each started several threads; a complete run of all five notebooks on the entry reviewed in round 2 then finished and matches the conclusions. The entry as revised after round 2 has not been run in full, as the G-Node server refused every request from 09:05 to 11:31 UTC and four of the five notebooks read from it. In the author's first session the main notebook took 24 min and the spike-field notebook 13 min, and the first full run failed once on an SVD that did not converge, for which a fallback was added.""",
"""The dandiset lacks the 39 sorted units of subject 6 session 3, which the G-Node deposit holds, so it has 1487 units against the paper's 1526; with them, and with the 28 units of subject 2's AHR, labelled fusiform gyrus, counted as entorhinal, the paper's 676, 449 and 401 come out exactly. Electrode names and atlas labels disagree for several bundles, among them AR of subject 8 (186 units), whose deepest contact is labelled hippocampus: by name the units split 446, 456 and 585 over hippocampus, entorhinal cortex and amygdala, by the label of the tip contact 640, 421 and 398. The labels are the same in the G-Node deposit, so this comes from the source data. Units and microwire LFP channels point at macroelectrode rows of the electrodes table, and the microwires have no rows, coordinates or labels of their own, so a unit's region has to be inferred. The dandiset does not say that four tip-contact labels were entered by hand, and their earlier Brainnetome labels are in neither deposit, which leaves 25 units without a region under that reading. Only 8 s of each trial are stored, up to 2 s after the probe, so later button presses are missing. Subject 8 session 5 holds only zeros in every EEG and iEEG channel for all 49 trials, contact 2 of subject 8's AHL is not deposited, and in subject 2 session 5 the LFP lacks the last two of 46 trials. The electrodes table gives averaged mastoids as the EEG reference, but the deposited EEG is not re-referenced to them, and the EEG and iEEG are labelled volts where the values are consistent with microvolts. Electrode coordinates are not in MNI space, and the scalp positions are template positions on a sphere. In `ttl_stage` the Probe stage carries the number of the next trial (1448 of 1478 Probe stages in 30 files), and seven files have no such table. Spike times are unsorted in 43 units of five sessions, the codes of `response_type` (51 and 52 on correct trials, 1 and 2 on incorrect ones) are not described, and subject 1's description lists a seizure onset electrode, AHR, that the subject does not have. The questions put to the paper's authors are whether regions were assigned by the label of contact 1 with subject 2's AHR as entorhinal and whether subject 6 session 3 is in the count; how the tapers were combined in the PLV, which frequency range, trials and 34 hippocampal channels were used and which band was the individual one; which window defined probe neurons and in which frame the positions of Figure 6I are given; how wide the dPCA kernel was and how rates were smoothed at the trial edges; and which spike window and which iEEG and scalp channels the spike-field coherence used.""",
"""The author's points on the protocol: outcomes follow the criterion, but some criteria leave out expected values, such as the percentage of `fig2c-load-dependent-maintenance-neurons` and the chi-square of `fig3e-probe-neurons-entorhinal`, and the values outside tolerance were given in the notes; a claim that depends on another inherits its readings, and a match under any upstream reading was taken as a match; several claims of absence take their inputs from readings the protocol says not to multiply, and one reading was adopted as an assumption with the others shown; it does not say how to judge a run under the 30-minute limit but over the 10-minute aim, and the spike-field coherence was put in a second notebook; and it does not say whether changing the conclusion text after the final run, with no code touched, needs a re-run."""]
w=lambda p:textwrap.fill(p,78,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/boran-2019-01.md','w').write("# boran-2019, Boran et al. 2019\n\n"+"\n\n".join(map(w,P))+"\n")
S="""The paper's central single-neuron findings held up in this data: neurons with persistent firing during maintenance were most common in the hippocampus, and hippocampal activity decoded memory load at 80.5% against the paper's 80%. Stronger hippocampal-cortical phase locking at high load held only in part, and its rise from encoding to maintenance did not reproduce; the paper leaves open how the coupling was computed. Population trajectories did not separate the larger set sizes, in an analysis whose smoothing width the paper does not give. Decoding of later correctness was at chance, for no reason the records establish, and decoding of the response fell short, with late button presses missing from the files. The behavioral findings held up."""
print(len(S.split()))
open('summaries/boran-2019-01.md','w').write(S+"\n")
t=" ".join(P)+S
print(len(" ".join(P).split()),re.findall(r"—|–|\brather\b|\*\*",t,re.I))
E
python $TMPDIR/w.py; git status --short docs summaries attempts claims entries; cat docs/pilot-notes/boran-2019-01.md
```

```
117
1391 []
?? docs/pilot-notes/boran-2019-01.md
?? summaries/boran-2019-01.md
# boran-2019, Boran et al. 2019

Seventeen claims reproduced on the dataset, ten partially, seven not
reproduced and one blocked, `hfo-rates-unaffected`, as
`methods_underspecified`, since the paper names neither the detector of
high-frequency oscillations nor the test; the link claim
`electrode-labels-gin`, which the author added, is counted apart and
reproduced. Four outcomes rest on an assumption:
`fig4b-speed-lowest-maintenance` on the width of the dPCA smoothing kernel,
`fig6-plv-maintenance-over-encoding` and `soz-plv-no-difference` on how the
tapers are combined in the phase locking value (PLV), the second also on the
definition of the individual band, and `fig6-power-unchanged-individual-band`
on the trials and frequency range. The first verification round agreed with 34
of the 36 outcomes and gave `neurons-recorded` and
`fig6-power-unchanged-individual-band` as partially reproduced where the
record had not reproduced; the author took the first and kept the second. The
[... 104 more lines not kept]
```

**Agent**

The notes and summary are written. I'm correcting two sentences in the notes that were less exact than the record, then I'll do a last check.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("22 of them are load dependent against 21, in one of four combinations of selection and test,","22 are load dependent against 21 under the one of four combinations of selection and test that meets the criterion,")
r("in all 27 bins from 4 to 30 Hz, but","in all 27 bins from 4 to 30 Hz with 3-cycle windows and in 25 with 5-cycle ones, but")
r("Round 2 found that the dPCA numbers came from a development run and that some sentences had no output behind them, which were corrected.","Round 2 found that the dPCA numbers came from a development run and not from a completed run of the notebook, and that some sentences had no output behind them, which were corrected.")
open(p,'w').write(s)
E
python $TMPDIR/w.py; git status --short docs summaries attempts claims entries targets transcripts; cat docs/pilot-notes/boran-2019-01.md | sed -n '36,85p'; cat summaries/boran-2019-01.md
```

```
117
1412 []
?? docs/pilot-notes/boran-2019-01.md
?? summaries/boran-2019-01.md
later correctness during encoding (52.9% against 80%, at the level of
scrambled data), the decoding of the response before the press (80% for all
neurons, one point below the tolerance, corrected P = 0.19) and the dPCA
separation of set sizes, where the first three components explain 34.4%
against 44.7% and set sizes 6 and 8 are not farther apart than with shuffled
labels (P = 0.50). The partial outcome of `fig4b-speed-lowest-maintenance` and
the reproduced one of `fig4c-distance-largest-maintenance` need opposite
z-score readings, so no single dPCA run gives both. All nine subjects have a
significant PLV pair, but 83 to 94% of pairs do with permuted trials, and the
band limits are out of tolerance; eight of nine subjects have a higher PLV at
set size 8 under one reading, in bands that differ from the paper's, and 4 of
nine exceed encoding during maintenance under the adopted reading against
eight. No subject matches table S1 on electrode, hemisphere and PLV together,
EEG power is unchanged in 4 of nine subjects where five are needed, and the
posterior gradient has R2 = 0.045 against 0.118. Spike-field coherence is
higher in maintenance than in encoding in all 27 bins from 4 to 30 Hz with
[... 35 more lines not kept]
```

**Agent**

# boran-2019, Boran et al. 2019

Seventeen claims reproduced on the dataset, ten partially, seven not reproduced and one blocked, `hfo-rates-unaffected`, as `methods_underspecified`, since the paper names neither the detector of high-frequency oscillations nor the test; the link claim `electrode-labels-gin`, which the author added, is counted apart and reproduced. Four outcomes rest on an assumption: `fig4b-speed-lowest-maintenance` on the width of the dPCA smoothing kernel, `fig6-plv-maintenance-over-encoding` and `soz-plv-no-difference` on how the tapers are combined in the phase locking value (PLV), the second also on the definition of the individual band, and `fig6-power-unchanged-individual-band` on the trials and frequency range. The first verification round agreed with 34 of the 36 outcomes and gave `neurons-recorded` and `fig6-power-unchanged-individual-band` as partially reproduced where the record had not reproduced; the author took the first and kept the second. The second round agreed with all 36, and nothing was proposed after it, so there was no third round. It pins version 0.250815.1108. The paper, Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald and Sarnthein, "Persistent hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory load" (Science Advances 5, eaav3687), records single units, iEEG and scalp EEG in nine epilepsy patients doing a Sternberg task with 4, 6 or 8 letters, and reports hippocampal neurons that keep firing during maintenance and carry workload, and hippocampal-scalp PLV that rises with workload and during maintenance. The claims were written from the version of record and its supplement, and a check of the claims file corrected 14 of them before the attempt; the paper links no analysis code. Every claim but the blocked one could be tested. The four behavior claims reproduce, with F(2, 72) = 37.28 for accuracy by set size against 40.25. Maintenance neurons are most frequent in hippocampus (20.0% against 20.6%), 22 are load dependent against 21 under the one of four combinations of selection and test that meets the criterion, and hippocampal neurons decode workload during maintenance at 80.5% against 80%, with entorhinal cortex and amygdala not significant. `fig3e-probe-neurons-entorhinal` and `fig3-probe-onset-not-movement` also reproduce, under different probe windows. Not reproduced are the decoding of later correctness during encoding (52.9% against 80%, at the level of scrambled data), the decoding of the response before the press (80% for all neurons, one point below the tolerance, corrected P = 0.19) and the dPCA separation of set sizes, where the first three components explain 34.4% against 44.7% and set sizes 6 and 8 are not farther apart than with shuffled labels (P = 0.50). The partial outcome of `fig4b-speed-lowest-maintenance` and the reproduced one of `fig4c-distance-largest-maintenance` need opposite z-score readings, so no single dPCA run gives both. All nine subjects have a significant PLV pair, but 83 to 94% of pairs do with permuted trials, and the band limits are out of tolerance; eight of nine subjects have a higher PLV at set size 8 under one reading, in bands that differ from the paper's, and 4 of nine exceed encoding during maintenance under the adopted reading against eight. No subject matches table S1 on electrode, hemisphere and PLV together, EEG power is unchanged in 4 of nine subjects where five are needed, and the posterior gradient has R2 = 0.045 against 0.118. Spike-field coherence is higher in maintenance than in encoding in all 27 bins from 4 to 30 Hz with 3-cycle windows and in 25 with 5-cycle ones, but coupling to the iEEG is above chance, against the paper. The author asked a reader how units are assigned to regions; the answer replaced the electrode name by the label of the tip contact, and the rerun changed no outcome. Round 1 found that the spike-field estimator favoured maintenance, that the dPCA smoothing padded the trial edges with zeros and was run at one kernel width, that the EEG power test used the wrong electrodes, that the probe-onset result depended on circular selection and that the missing units would fit one missing session; all were corrected or tested in reply, the last with the G-Node deposit, which changed only `neurons-recorded`. Round 2 found that the dPCA numbers came from a development run and not from a completed run of the notebook, and that some sentences had no output behind them, which were corrected. The full run after round 1 had been cut off in the dPCA notebook, whose parallel workers each started several threads; a complete run of all five notebooks on the entry reviewed in round 2 then finished and matches the conclusions. The entry as revised after round 2 has not been run in full, as the G-Node server refused every request from 09:05 to 11:31 UTC and four of the five notebooks read from it. In the author's first session the main notebook took 24 min and the spike-field notebook 13 min, and the first full run failed once on an SVD that did not converge, for which a fallback was added.

The dandiset lacks the 39 sorted units of subject 6 session 3, which the G-Node deposit holds, so it has 1487 units against the paper's 1526; with them, and with the 28 units of subject 2's AHR, labelled fusiform gyrus, counted as entorhinal, the paper's 676, 449 and 401 come out exactly. Electrode names and atlas labels disagree for several bundles, among them AR of subject 8 (186 units), whose deepest contact is labelled hippocampus: by name the units split 446, 456 and 585 over hippocampus, entorhinal cortex and amygdala, by the label of the tip contact 640, 421 and 398. The labels are the same in the G-Node deposit, so this comes from the source data. Units and microwire LFP channels point at macroelectrode rows of the electrodes table, and the microwires have no rows, coordinates or labels of their own, so a unit's region has to be inferred. The dandiset does not say that four tip-contact labels were entered by hand, and their earlier Brainnetome labels are in neither deposit, which leaves 25 units without a region under that reading. Only 8 s of each trial are stored, up to 2 s after the probe, so later button presses are missing. Subject 8 session 5 holds only zeros in every EEG and iEEG channel for all 49 trials, contact 2 of subject 8's AHL is not deposited, and in subject 2 session 5 the LFP lacks the last two of 46 trials. The electrodes table gives averaged mastoids as the EEG reference, but the deposited EEG is not re-referenced to them, and the EEG and iEEG are labelled volts where the values are consistent with microvolts. Electrode coordinates are not in MNI space, and the scalp positions are template positions on a sphere. In `ttl_stage` the Probe stage carries the number of the next trial (1448 of 1478 Probe stages in 30 files), and seven files have no such table. Spike times are unsorted in 43 units of five sessions, the codes of `response_type` (51 and 52 on correct trials, 1 and 2 on incorrect ones) are not described, and subject 1's description lists a seizure onset electrode, AHR, that the subject does not have. The questions put to the paper's authors are whether regions were assigned by the label of contact 1 with subject 2's AHR as entorhinal and whether subject 6 session 3 is in the count; how the tapers were combined in the PLV, which frequency range, trials and 34 hippocampal channels were used and which band was the individual one; which window defined probe neurons and in which frame the positions of Figure 6I are given; how wide the dPCA kernel was and how rates were smoothed at the trial edges; and which spike window and which iEEG and scalp channels the spike-field coherence used.

The author's points on the protocol: outcomes follow the criterion, but some criteria leave out expected values, such as the percentage of `fig2c-load-dependent-maintenance-neurons` and the chi-square of `fig3e-probe-neurons-entorhinal`, and the values outside tolerance were given in the notes; a claim that depends on another inherits its readings, and a match under any upstream reading was taken as a match; several claims of absence take their inputs from readings the protocol says not to multiply, and one reading was adopted as an assumption with the others shown; it does not say how to judge a run under the 30-minute limit but over the 10-minute aim, and the spike-field coherence was put in a second notebook; and it does not say whether changing the conclusion text after the final run, with no code touched, needs a re-run.

---

The paper's central single-neuron findings held up in this data: neurons with persistent firing during maintenance were most common in the hippocampus, and hippocampal activity decoded memory load at 80.5% against the paper's 80%. Stronger hippocampal-cortical phase locking at high load held only in part, and its rise from encoding to maintenance did not reproduce; the paper leaves open how the coupling was computed. Population trajectories did not separate the larger set sizes, in an analysis whose smoothing width the paper does not give. Decoding of later correctness was at chance, for no reason the records establish, and decoding of the response fell short, with late button presses missing from the files. The behavioral findings held up.

## End of run

23 turns, 2 minutes, $1.32 at API prices, result: success.
