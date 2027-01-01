# eichert-2020 · recorder · run 53075656712

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py eichert-2020; ls -la transcripts/eichert-2020 summaries | head -60; wc attempts/eichert-2020-01.yaml claims/eichert-2020.yaml; grep -n -B3 -A25 ds002634 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/eichert-2020-01.yaml
```

**Agent calls Bash**

```bash
cat claims/eichert-2020.yaml
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4c05c8-4851-41ef-b9a6-8cda986c84eb/tool-results/bemvoagsp.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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
for f in transcripts/eichert-2020/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (83.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4c05c8-4851-41ef-b9a6-8cda986c84eb/tool-results/bw8a8v57y.txt

Preview (first 2KB):
schema_version: 3
id: eichert-2020-01
datasets:
- archive: openneuro
  id: ds002634
  version: 3.0.0
  doi: 10.18112/openneuro.ds002634.v3.0.0
  relation: primary
paper: doi:10.1093/cercor/bhaa182
date: 2026-12-31
entry: eichert-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4c05c8-4851-41ef-b9a6-8cda986c84eb/tool-results/bpyolx6cw.txt

Preview (first 2KB):
# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
# findings stated only there carry an "inferred" note, or, where the main text states part of the
# finding, a quote of that part with the supplement named under source.
#
# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4c05c8-4851-41ef-b9a6-8cda986c84eb/tool-results/b1y822u1t.txt

Preview (first 2KB):
=== transcripts/eichert-2020/author-report.md
The attempt on Eichert et al. (2020) is finished, locked and handed over for verification. Of its 41 claims, 28 are reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked. `entry.py all` passes with 0 errors, the attempt record is valid against its schema, and nothing is committed or pushed.

## 1. Outcomes
"Assumed" means the outcome depends on a choice the paper leaves open.

| Claim | Outcome | Key result |
|---|---|---|
| audio-compliance | blocked, data missing | no audio deposited |
| fig1c-four-breathing-cycles | reproduced | 4 peaks in all 8 conditions |
| fig1c-breathing-shape | not reproduced | vowel is not the most gradual under either reading |
| fig2a-vocalization-two-regions | reproduced (assumed) | separate clusters in both hemispheres |
| tables1-vocalization-peaks | reproduced (assumed) | 4 of 4 peaks within 5 mm |
| fig2a-vocalization-auditory | reproduced | 589 and 958 voxels |
| fig2a-articulation-midportion | reproduced | printed coordinates matched exactly |
| fig2b-articulation-overlap | reproduced | 19 subjects |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4c05c8-4851-41ef-b9a6-8cda986c84eb/tool-results/bemvoagsp.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 559 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee4c05c8-4851-41ef-b9a6-8cda986c84eb/tool-results/b1y822u1t.txt"
}
```

```
1	=== transcripts/eichert-2020/author-report.md
2	The attempt on Eichert et al. (2020) is finished, locked and handed over for verification. Of its 41 claims, 28 are reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked. `entry.py all` passes with 0 errors, the attempt record is valid against its schema, and nothing is committed or pushed.
3	
4	## 1. Outcomes
5	"Assumed" means the outcome depends on a choice the paper leaves open.
6	
7	| Claim | Outcome | Key result |
8	|---|---|---|
9	| audio-compliance | blocked, data missing | no audio deposited |
10	| fig1c-four-breathing-cycles | reproduced | 4 peaks in all 8 conditions |
11	| fig1c-breathing-shape | not reproduced | vowel is not the most gradual under either reading |
12	| fig2a-vocalization-two-regions | reproduced (assumed) | separate clusters in both hemispheres |
13	| tables1-vocalization-peaks | reproduced (assumed) | 4 of 4 peaks within 5 mm |
14	| fig2a-vocalization-auditory | reproduced | 589 and 958 voxels |
15	| fig2a-articulation-midportion | reproduced | printed coordinates matched exactly |
16	| fig2b-articulation-overlap | reproduced | 19 subjects |
17	| fig2b-vocalization-count-map | reproduced | separate clusters, smaller areas |
18	| fig3a-lip-tongue-somatotopy | reproduced | tongue below lip in both hemispheres |
19	| tables1-lip-tongue-peaks | reproduced | 4 of 4 peaks |
20	| tables1-hand-peak | blocked, data missing | hand task not deposited |
[... 417 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/eichert-2020-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: eichert-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds002634
6	  version: 3.0.0
7	  doi: 10.18112/openneuro.ds002634.v3.0.0
8	  relation: primary
9	paper: doi:10.1093/cercor/bhaa182
10	date: 2026-12-31
11	entry: eichert-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1431 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/eichert-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Eichert, Papp, Mars & Watkins (2020), "Mapping Human Laryngeal Motor Cortex during
2	# Vocalization", Cerebral Cortex, doi:10.1093/cercor/bhaa182, on OpenNeuro ds002634.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC7610685, JATS flattened to text: main text,
7	# Methods, legends) and the supplement (EMS122731-supplement-Supplementary_Data.docx: Figures S1 to
8	# S3, Table S1, ROI definitions). The images of main Figures 1 to 5 were not supplied; what is said of
9	# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
10	# findings stated only there carry an "inferred" note, or, where the main text states part of the
11	# finding, a quote of that part with the supplement named under source.
12	#
13	# Code read: git.fmrib.ox.ac.uk/neichert/project_larynx at 844974f (single commit, 2020-07-07):
14	# breathing traces, audio scoring, count maps (func_task_surf.sh), individual peaks (func_ROIs.sh),
15	# reliability, MPM surface mapping, Figure 5 values (func_plot_MPM_values.py), statistics
16	# (mpm_stats.r). It holds no FEAT design files, no ROI masks, no script that reads values out at the
17	# peaks, and no discriminant analysis. func_ROIs.sh as published lacks a closing "fi" and does not run.
18	# Subject numbers differ between scripts: func_task_surf.sh lists 01 to 21 without 10, the others 01 to
19	# 20, so "subject 19" of the Figure 5 code need not be sub-19 of the dataset.
20	# Seen of the dataset: its title and the registry's archive record, which names two tasks (ArtVoc and
[... 735 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if '2634' in str(k): print(p,k,v)
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+f'[{i}]')
    elif isinstance(o,str) and ('2634' in o or 'eichert' in o.lower()): print(p,o)
w(d)
E
grep -rln ds002634 targets | head; cat summaries/README.md; for f in abramson-2023-01 aimon-2019-01 aksenov-2026-01 bech-2026-01; do echo; cat summaries/$f.md; done; grep -l "OpenNeuro\|converted by CatalystNeuro" docs/pilot-notes/*.md | head -5; git status --short
```

```
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/openneuro.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.

The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.

The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and particip
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if 'ds002634' in json.dumps(t): print(json.dumps(t,indent=1)[:2500])
print('with catalystneuro field:',sum('catalystneuro' in t for t in d['targets']),len(d['targets']))
E
grep -n -i "catalystneuro" targets/README.md docs/agents/recorder.md | head; awk 'FNR==1{n=0}' /dev/null; head -12 docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/anjum-2024-01.md
```

```
{
 "id": "ds002634",
 "name": "Project_larynx",
 "url": "https://openneuro.org/datasets/ds002634/versions/3.0.0",
 "doi": "10.18112/openneuro.ds002634.v3.0.0",
 "published_version": "3.0.0",
 "git_commit": "e040ef5a530a1e4af1efafb5fe74bdeb063271ed",
 "versions": 6,
 "latest": true,
 "published": "2020-12-18",
 "license": "CC0",
 "bids_version": "1.2.2",
 "modalities": [
  "mri"
 ],
 "subjects": 20,
 "sessions": [],
 "tasks": [
  "ArtVoc",
  "Factorial"
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
for t in json.load(open('targets/openneuro.json'))['targets']:
    if t['id']=='ds002634': print(repr(t.get('catalystneuro')), {k:v for k,v in t.items() if k not in ('layout','validation')}.keys())"
```

```
[] dict_keys(['id', 'name', 'url', 'doi', 'published_version', 'git_commit', 'versions', 'latest', 'published', 'license', 'bids_version', 'modalities', 'subjects', 'sessions', 'tasks', 'asset_count', 'size_gb', 'snapshot_size_gb', 'data_standards', 'events', 'derivatives', 'files', 'readme', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro'])
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Twenty-eight claims reproduced on the dataset, seven partially and four not reproduced, and two are blocked for missing data. Six outcomes rest on an assumption: `fig2a-vocalization-two-regions`, `tables1-vocalization-peaks` and `tables1-vowel-peaks`, that a printed maximum is the local maximum nearest the printed coordinate, which favours a match; `figs1-vowel-gyral-is-breathing`, on FEAT's default gamma response and on weaker meaning a lower maximum; `figs2-cerebellum-larynx`, that two maxima in one cluster count as two representations; and `fig4c-boundary-more-ventral-right`, on the settings of the boundary profile. Both verification rounds agreed with all 41 outcomes and nothing was proposed after the second, so there was no third round. It pins version 3.0.0. The paper, Eichert, Papp, Mars and Watkins, "Mapping Human Laryngeal Motor Cortex during Vocalization" (Cerebral Cortex, doi:10.1093/cercor/bhaa182), scans 20 adults with fMRI during syllable production and a basic localizer, and reports that vocalization activates a dorsal and a ventral larynx region in both hemispheres, and that the ventral one has lower myelin-related values than the dorsal larynx, lip and tongue regions. The claims were written from the full text, the supplement and the authors' code (commit 844974f), without the images of the main figures. Vocal compliance and the hand maximum of Table S1 could not be tested, as the audio and the hand task are not deposited. Where the authors deposited a group or count map, that map decides the outcome, so agreement shows that the paper matches its own files; a re-analysis from the raw BOLD, with Python and ANTs in place of FSL, is shown beside it. On the raw BOLD alone `figs2-cerebellum-larynx` would be partial, `fig3b-vowel-count-map` partial or not reproduced, and `fig2a-vocalization-two-regions` partial with a double gamma response. The two larynx regions are separate in both hemispheres, and all four of their maxima are within 5 mm of Table S1 on every axis. The ventral larynx has lower myelin-related values than each other region (F = 53.4, paper 60.69), and the right hemisphere higher values than the left. The dorsal larynx, however, is above the lip (p = 0.0006), and the authors' own deposited z-scores give the same (p = 0.0008). `clean-no-interaction` is not reproduced but fragile: the patch means the Methods describe give p = 0.023, while the authors' z-scores give 0.083, as printed, and dropping sub-19 in place of sub-16 gives 0.064. The other two not reproduced are `fig1c-breathing-shape`, where vowel production is not the most gradual exhalation under either reading, and `figs1-vowel-gyral-is-breathing`, where the gyral activity stays against breathing only, as the paper's Results say and its Discussion does not. `lda-larynx-accuracy` reproduces at 0.851 against 0.94, on the fitted data only and by one maximum. Among the partial claims, `figs2-sma-larynx` fails its single-cluster criterion by one voxel, and `reliability-across-tasks` has three of six medians below 10 mm. Round 1 found that the values recomputed at the maxima do not equal the authors' z-scores, that outcomes read from deposited maps needed the raw result stated beside them, and that the boundary settings were not marked as assumptions; in reply a Gaussian weighting was found to match the authors' table better (r 0.998 against 0.993), and 144 combinations of the boundary settings were run, 99 giving partially reproduced and 45 not reproduced. Round 2 found sentences the outputs did not support, among them that no few maxima drive the interaction and that the cause of the mismatch had been traced, and that no conclusion said that the choice of the excluded subject changes `clean-no-interaction` and `lda-larynx-accuracy`; all were corrected, with no outcome changed. The author asked a reader no questions. The notebook ran in 33 minutes at first and 23 minutes at the end, with peak memory of at most 13.4 GB. The first repeatable registration misaligned several runs and crashed on one, and was rewritten. Two full runs gave the same outcomes but differ in the last digit of some values, for a cause that was not traced. R was not available, so the mixed models were not compared with lmerTest.

The event onsets of all 40 BOLD runs count from the 26th volume of the file and not from its first, as BIDS defines them (major). The README says to discard the first 25 volumes (20 s) but not that the onsets already assume it, so a BIDS tool models every block 20 s early; the last event ends after 600 and 750 volumes in files of 625 and 775. The hand localizer has no BOLD run, events file or group map, and the audio recordings and the raw multi-parameter mapping images are missing (major). The dataset does not say which subject's multi-parameter maps the paper excludes for motion blur (major): it is sub-16, the only subject with no rows in the authors' value tables, whose MT, R1 and R2* maps are deposited with no flag, while the authors' code calls the subject 19. The value tables behind Figure 5 have no subject column and are not in the order of the subject numbers, so the order had to be recovered by matching values to the deposited maps (r = 0.99 when matched, 0.31 in numerical order) (major). The other findings on the data are minor. `mpm_ROIs_zvals.csv` includes a region named precentral that is not described, leaves out the hand and lacks one row. The `breathing-traces.pkl` files hold only the 16 blocks of the basic localizer, where the README offers them as the traces of Figure 1C, which shows both tasks. Several paths in the README do not exist in the snapshot, the echo times in the `phasediff.json` files are text where BIDS asks for numbers, and there is no `participants.tsv`. In the paper, the Results say that the dorsal larynx, lip and tongue do not differ, which the authors' own z-scores contradict; the Results and the Discussion disagree on gyral activity for vowels; the effect of hemisphere is called stronger after thin maxima are excluded, while its F falls from 43.54 to 20.81; and the z-scoring the Methods describe, within each map and region, would leave no effect of region, so the code's version was followed. In the code, `beh_breathing.py` applies one block order to every subject where sub-06 had its own, with a small effect on the group mean, and `func_ROIs.sh` lacks a closing `fi`, so it does not run as published, and masks a tongue sphere of 7 mm radius where the supplement gives a diameter of 7 voxels (16.8 mm). Seven questions are put to the paper's authors: which haemodynamic response function was used, how the maxima of Table S1 were chosen and what bounds the somatomotor strip, which map and threshold gave the breathing peak at (55, 0, 43), what made the cerebellar activity two representations and that of the supplementary motor area one, on which data the accuracy of 0.94 was measured, how the values at the maxima were made, and how the ventral boundary of somatomotor cortex was placed.

The author's points on the protocol: it does not say whether deposited results or a re-analysis of the raw data decide an outcome, and the deposited maps decided where they exist; it has no rule for two deposited sources that disagree, as in `clean-no-interaction`, where values computed from the maps were used and the authors' table was reported as a second source; some criteria list readings without saying how they combine, and one was adopted and marked as assumed; a criterion can fail on a technicality, such as the single voxel in the supplementary motor area, and it was applied literally; it covers blocking but not substitution when software such as FSL cannot be installed, and Python and ANTs were used and recorded as a deviation; and it is unclear whether deposited derivatives count as data under the rule to compute every result from the data, and they were treated as data.
E
python3 - <<'E'
import os,textwrap
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
o='# eichert-2020, Eichert et al. 2020\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n'
open('docs/pilot-notes/eichert-2020-01.md','w').write(o)
s="The paper's main findings mostly held up in this data: producing voice activates separate dorsal and ventral larynx regions in both hemispheres, and the ventral region has lower myelin-related values than the dorsal larynx, lip and tongue regions. The activation result rests largely on the authors' own deposited group maps. The finding that the dorsal larynx matches the lip and tongue in these values did not reproduce, as it lies above the lip in the authors' own deposited values too. A classifier separated the two larynx regions with 0.85 accuracy against the reported 0.94, and only on the data it was fitted to; the paper does not say how accuracy was measured. Vocal compliance could not be checked, because the audio is not deposited."
open('summaries/eichert-2020-01.md','w').write(s+'\n')
a=o+s
print(len(s.split()),[len(p.split()) for p in t],[w for w in ('—','–','rather','**') if w in a.lower()])
E
cat docs/pilot-notes/eichert-2020-01.md; git status --short docs summaries attempts claims entries
```

```
124 [659, 486, 152] []
# eichert-2020, Eichert et al. 2020

Twenty-eight claims reproduced on the dataset, seven partially and four not
reproduced, and two are blocked for missing data. Six outcomes rest on an
assumption: `fig2a-vocalization-two-regions`, `tables1-vocalization-peaks` and
`tables1-vowel-peaks`, that a printed maximum is the local maximum nearest the
printed coordinate, which favours a match; `figs1-vowel-gyral-is-breathing`, on
FEAT's default gamma response and on weaker meaning a lower maximum;
`figs2-cerebellum-larynx`, that two maxima in one cluster count as two
representations; and `fig4c-boundary-more-ventral-right`, on the settings of
the boundary profile. Both verification rounds agreed with all 41 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 3.0.0. The paper, Eichert, Papp, Mars and Watkins, "Mapping Human
Laryngeal Motor Cortex during Vocalization" (Cerebral Cortex,
doi:10.1093/cercor/bhaa182), scans 20 adults with fMRI during syllable
production and a basic localizer, and reports that vocalization activates a
dorsal and a ventral larynx region in both hemispheres, and that the ventral
one has lower myelin-related values than the dorsal larynx, lip and tongue
regions. The claims were written from the full text, the supplement and the
[... 91 more lines not kept]
```

**Agent**

The notes are fine, but the summary is 124 words and the limit is under 120, so I'm tightening it.

**Agent calls Bash**

```bash
cat > summaries/eichert-2020-01.md <<'E'
The paper's two main findings held up in this data: vocalization activates separate dorsal and ventral larynx regions in both hemispheres, and the ventral region has lower myelin-related values than the dorsal larynx, lip and tongue regions. The activation result is read from the authors' own deposited group maps. The finding that the dorsal larynx does not differ from the lip and tongue in these values did not reproduce: it is higher than the lip, in the authors' deposited values too. A classifier told the two larynx regions apart with accuracy 0.85 against the reported 0.94, but only on the data it was fitted to. Whether subjects vocalized as instructed could not be tested, as the audio is not deposited.
E
wc -w summaries/eichert-2020-01.md; grep -ciE "—|rather" summaries/eichert-2020-01.md docs/pilot-notes/eichert-2020-01.md
```

```
120 summaries/eichert-2020-01.md
summaries/eichert-2020-01.md:0
docs/pilot-notes/eichert-2020-01.md:0
```

**Agent calls Bash**

```bash
sed -i 's/The finding that the dorsal larynx does not differ from the lip and tongue in these values did not reproduce: it is higher than the lip, in the authors. deposited values too\./That the dorsal larynx matches the lip and tongue in these values did not reproduce: it is higher than the lip, also in the authors'"'"' deposited values./; s/, but only on the data/, only on the data/' summaries/eichert-2020-01.md; cat summaries/eichert-2020-01.md; wc -w summaries/eichert-2020-01.md
```

```
The paper's two main findings held up in this data: vocalization activates separate dorsal and ventral larynx regions in both hemispheres, and the ventral region has lower myelin-related values than the dorsal larynx, lip and tongue regions. The activation result is read from the authors' own deposited group maps. That the dorsal larynx matches the lip and tongue in these values did not reproduce: it is higher than the lip, also in the authors' deposited values. A classifier told the two larynx regions apart with accuracy 0.85 against the reported 0.94, only on the data it was fitted to. Whether subjects vocalized as instructed could not be tested, as the audio is not deposited.
114 summaries/eichert-2020-01.md
```

**Agent**

# eichert-2020, Eichert et al. 2020

Twenty-eight claims reproduced on the dataset, seven partially and four not reproduced, and two are blocked for missing data. Six outcomes rest on an assumption: `fig2a-vocalization-two-regions`, `tables1-vocalization-peaks` and `tables1-vowel-peaks`, that a printed maximum is the local maximum nearest the printed coordinate, which favours a match; `figs1-vowel-gyral-is-breathing`, on FEAT's default gamma response and on weaker meaning a lower maximum; `figs2-cerebellum-larynx`, that two maxima in one cluster count as two representations; and `fig4c-boundary-more-ventral-right`, on the settings of the boundary profile. Both verification rounds agreed with all 41 outcomes and nothing was proposed after the second, so there was no third round. It pins version 3.0.0. The paper, Eichert, Papp, Mars and Watkins, "Mapping Human Laryngeal Motor Cortex during Vocalization" (Cerebral Cortex, doi:10.1093/cercor/bhaa182), scans 20 adults with fMRI during syllable production and a basic localizer, and reports that vocalization activates a dorsal and a ventral larynx region in both hemispheres, and that the ventral one has lower myelin-related values than the dorsal larynx, lip and tongue regions. The claims were written from the full text, the supplement and the authors' code (commit 844974f), without the images of the main figures. Vocal compliance and the hand maximum of Table S1 could not be tested, as the audio and the hand task are not deposited. Where the authors deposited a group or count map, that map decides the outcome, so agreement shows that the paper matches its own files; a re-analysis from the raw BOLD, with Python and ANTs in place of FSL, is shown beside it. On the raw BOLD alone `figs2-cerebellum-larynx` would be partial, `fig3b-vowel-count-map` partial or not reproduced, and `fig2a-vocalization-two-regions` partial with a double gamma response. The two larynx regions are separate in both hemispheres, and all four of their maxima are within 5 mm of Table S1 on every axis. The ventral larynx has lower myelin-related values than each other region (F = 53.4, paper 60.69), and the right hemisphere higher values than the left. The dorsal larynx, however, is above the lip (p = 0.0006), and the authors' own deposited z-scores give the same (p = 0.0008). `clean-no-interaction` is not reproduced but fragile: the patch means the Methods describe give p = 0.023, while the authors' z-scores give 0.083, as printed, and dropping sub-19 in place of sub-16 gives 0.064. The other two not reproduced are `fig1c-breathing-shape`, where vowel production is not the most gradual exhalation under either reading, and `figs1-vowel-gyral-is-breathing`, where the gyral activity stays against breathing only, as the paper's Results say and its Discussion does not. `lda-larynx-accuracy` reproduces at 0.851 against 0.94, on the fitted data only and by one maximum. Among the partial claims, `figs2-sma-larynx` fails its single-cluster criterion by one voxel, and `reliability-across-tasks` has three of six medians below 10 mm. Round 1 found that the values recomputed at the maxima do not equal the authors' z-scores, that outcomes read from deposited maps needed the raw result stated beside them, and that the boundary settings were not marked as assumptions; in reply a Gaussian weighting was found to match the authors' table better (r 0.998 against 0.993), and 144 combinations of the boundary settings were run, 99 giving partially reproduced and 45 not reproduced. Round 2 found sentences the outputs did not support, among them that no few maxima drive the interaction and that the cause of the mismatch had been traced, and that no conclusion said that the choice of the excluded subject changes `clean-no-interaction` and `lda-larynx-accuracy`; all were corrected, with no outcome changed. The author asked a reader no questions. The notebook ran in 33 minutes at first and 23 minutes at the end, with peak memory of at most 13.4 GB. The first repeatable registration misaligned several runs and crashed on one, and was rewritten. Two full runs gave the same outcomes but differ in the last digit of some values, for a cause that was not traced. R was not available, so the mixed models were not compared with lmerTest.

The event onsets of all 40 BOLD runs count from the 26th volume of the file and not from its first, as BIDS defines them (major). The README says to discard the first 25 volumes (20 s) but not that the onsets already assume it, so a BIDS tool models every block 20 s early; the last event ends after 600 and 750 volumes in files of 625 and 775. The hand localizer has no BOLD run, events file or group map, and the audio recordings and the raw multi-parameter mapping images are missing (major). The dataset does not say which subject's multi-parameter maps the paper excludes for motion blur (major): it is sub-16, the only subject with no rows in the authors' value tables, whose MT, R1 and R2* maps are deposited with no flag, while the authors' code calls the subject 19. The value tables behind Figure 5 have no subject column and are not in the order of the subject numbers, so the order had to be recovered by matching values to the deposited maps (r = 0.99 when matched, 0.31 in numerical order) (major). The other findings on the data are minor. `mpm_ROIs_zvals.csv` includes a region named precentral that is not described, leaves out the hand and lacks one row. The `breathing-traces.pkl` files hold only the 16 blocks of the basic localizer, where the README offers them as the traces of Figure 1C, which shows both tasks. Several paths in the README do not exist in the snapshot, the echo times in the `phasediff.json` files are text where BIDS asks for numbers, and there is no `participants.tsv`. In the paper, the Results say that the dorsal larynx, lip and tongue do not differ, which the authors' own z-scores contradict; the Results and the Discussion disagree on gyral activity for vowels; the effect of hemisphere is called stronger after thin maxima are excluded, while its F falls from 43.54 to 20.81; and the z-scoring the Methods describe, within each map and region, would leave no effect of region, so the code's version was followed. In the code, `beh_breathing.py` applies one block order to every subject where sub-06 had its own, with a small effect on the group mean, and `func_ROIs.sh` lacks a closing `fi`, so it does not run as published, and masks a tongue sphere of 7 mm radius where the supplement gives a diameter of 7 voxels (16.8 mm). Seven questions are put to the paper's authors: which haemodynamic response function was used, how the maxima of Table S1 were chosen and what bounds the somatomotor strip, which map and threshold gave the breathing peak at (55, 0, 43), what made the cerebellar activity two representations and that of the supplementary motor area one, on which data the accuracy of 0.94 was measured, how the values at the maxima were made, and how the ventral boundary of somatomotor cortex was placed.

The author's points on the protocol: it does not say whether deposited results or a re-analysis of the raw data decide an outcome, and the deposited maps decided where they exist; it has no rule for two deposited sources that disagree, as in `clean-no-interaction`, where values computed from the maps were used and the authors' table was reported as a second source; some criteria list readings without saying how they combine, and one was adopted and marked as assumed; a criterion can fail on a technicality, such as the single voxel in the supplementary motor area, and it was applied literally; it covers blocking but not substitution when software such as FSL cannot be installed, and Python and ANTs were used and recorded as a deviation; and it is unclear whether deposited derivatives count as data under the rule to compute every result from the data, and they were treated as data.

---

The paper's two main findings held up in this data: vocalization activates separate dorsal and ventral larynx regions in both hemispheres, and the ventral region has lower myelin-related values than the dorsal larynx, lip and tongue regions. The activation result is read from the authors' own deposited group maps. That the dorsal larynx matches the lip and tongue in these values did not reproduce: it is higher than the lip, also in the authors' deposited values. A classifier told the two larynx regions apart with accuracy 0.85 against the reported 0.94, only on the data it was fitted to. Whether subjects vocalized as instructed could not be tested, as the audio is not deposited.

---

One departure from the named sources: `targets/dandisets.json` has no entry for ds002634, so I read its `catalystneuro` field in `targets/openneuro.json`. The field is empty, so the notes carry no conversion sentence.

## End of run

15 turns, 1 minutes, $1.31 at API prices, result: success.
