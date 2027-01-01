# eichert-2020 · author-revise-1 · run 53055390293

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/eichert-2020/verifier-1-report.md; ls -R entries/eichert-2020 paper transcripts/eichert-2020 | head -100; ls questions claims* 2>/dev/null | head -50
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Thu Dec 31 23:36:06 UTC 2026
Claims file: 41 claims, of which the notebook tests 39 and blocks 2. My outcomes are 28 reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked.

## A. Outcomes

Cell numbers are 0-based notebook indices. "Dep" is the authors' deposited map. "γ" and "dγ" are the re-analyses from raw BOLD under the two O1 readings.

| Claim | Outcome | Reason |
|---|---|---|
| audio-compliance | blocked (data_missing) | I found no audio in any of the six snapshots. The Biopac file does not replace scoring by listening. |
| fig1c-four-breathing-cycles | reproduced | Cell 16: all eight group means have exactly four peaks in 22 s. |
| fig1c-breathing-shape | not_reproduced | Cell 18: vowel is not the most gradual condition under (a) or (b). The syllable difference holds fully under (a), but covert speech fails under (b) (3.425 vs 3.516 s). Neither difference holds under both readings. The non-criterion "relative" variant agrees with the paper. |
| fig2a-vocalization-two-regions | reproduced | Cell 22, Dep, reading (b): both peaks are above 3.5, separate, and ventral is more anterior, in both hemispheres. Under (a) the right dorsal peak is gyral (54, 8, 48), so the anterior condition fails there. In dγ the left peaks are connected. |
| tables1-vocalization-peaks | reproduced | Cell 24, Dep: 4/4 under (b) and with the dorsal search limited to the central sulcus; 3/4 under (a), which would be partial. |
| fig2a-vocalization-auditory | reproduced | Cell 26: 589 (L) and 958 (R) suprathreshold voxels; both re-analyses agree. |
| fig2a-articulation-midportion | reproduced | Cell 28: Dep peaks match exactly. γ and dγ are within 5 mm. |
| fig2b-articulation-overlap | reproduced | Cell 52: maximum 19 in all three sources. |
| fig2b-vocalization-count-map | reproduced | Cell 54: clusters separate in both hemispheres; maxima 9 and 10 vs 19 and 16; median areas smaller. |
| fig3a-lip-tongue-somatotopy | reproduced | Cell 30: tongue is lower in both hemispheres
[... 144 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/brg7cgoet.txt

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

**Agent calls Bash**

```bash
cat entries/eichert-2020/entry.yaml; cat entries/eichert-2020/README.md; ls questions | head; cat questions/eichert-2020.yaml; ls attempts reproductions 2>/dev/null | head; git grep -l eichert-2020 | head -30
```

```
schema_version: 1
name: eichert-2020
type: reproduction
title: Laryngeal motor cortex during vocalization (Eichert et al. 2020)
description: Tests the findings of Eichert, Papp, Mars and Watkins (2020) on OpenNeuro ds002634. It checks
  the group and count maps of vocalization, articulation, lip, tongue and vowel production, the individual
  activation maxima and their microstructure, on the maps the authors deposited and on a re-analysis of
  the raw BOLD of 20 subjects. The hand localizer and the audio recordings are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_eichert_2020.ipynb
  title: Reproducing Eichert et al. (2020) from OpenNeuro ds002634
  runtime_minutes: 34
helpers:
- larynx.py
related:
- id: openneuro:ds002634/3.0.0
  relation: uses_data
- id: doi:10.1093/cercor/bhaa182
  relation: reproduces
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/eichert-2020.yaml
```

```
<persisted-output>
Output too large (56.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bf37fx6ne.txt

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

**Agent calls Bash**

```bash
cat transcripts/eichert-2020/author-report.md; wc -l entries/eichert-2020/*; cat tools/entry.py | head -150; nproc; free -g; df -h .
```

```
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
| fig2b-vocalization-count-map | reproduced | separate clusters, smaller areas |
| fig3a-lip-tongue-somatotopy | reproduced | tongue below lip in both hemispheres |
| tables1-lip-tongue-peaks | reproduced | 4 of 4 peaks |
| tables1-hand-peak | blocked, data missing | hand task not deposited |
| fig3a-tongue-overlaps-articulation | reproduced | Dice 0.74 and 0.73 |
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,420p docs/protocol.md
```

```
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/eichert-2020-01.yaml | head -c 60000
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/b1emq6tfu.txt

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

**Agent calls Read**

```json
{
 "file_path": "entries/eichert-2020/larynx.py"
}
```

```
1	"""Streaming and fMRI helpers for OpenNeuro ds002634 (Eichert et al. 2020, Cerebral Cortex), snapshot 3.0.0.
2	
3	Everything is read over HTTPS into memory from the URL OpenNeuro pins to the snapshot. FSL and Connectome Workbench
4	cannot be installed from PyPI in a locked environment, so the first-level and group models of the paper's Methods are written
5	here in numpy and ANTs. Where each parameter comes from:
6	
7	* first 25 volumes dropped: the dataset's README ("the first 25 volumes ... need to be discarded").
8	* fieldmap not applied to sub-11 Factorial: the dataset's README.
9	* 5 mm FWHM smoothing, 90 s high-pass, motion parameters and outlier volumes as regressors, rest unmodelled, contrasts:
10	  Methods, fMRI Data Analysis (claims file M1, M2).
11	* haemodynamic response (claims file O1): "gamma" = FEAT's default gamma (sd 3 s, mean lag 6 s) with temporal derivative,
12	  "dgamma" = double gamma without derivative. Both are run.
13	* outlier volumes: refrms above the 75th percentile + 1.5 IQR, the fsl_motion_outliers default (claims file O1).
14	* prewhitening: FILM's scheme (Woolrich et al. 2001, cited in the Methods), Tukey taper at sqrt(T), spatially smoothed;
15	  voxels pooled in 100 bins of autocorrelation, a numerical shortcut that cannot change a result materially.
16	* individual threshold: Gaussian field theory at P < 0.05 with the resel count (func_task_surf.sh, ptoz 0.05 -g).
17	* group model: FLAME stage 1 (Methods, Volumetric Group Average Activation Maps), REML between-subject variance.
18	* tongue sphere of 7 voxels diameter = 16.8 mm (supplement, Regions-of-interest); radius 7 mm in the code, a variant.
19	* registration: a mutual-information affine and ANTs SyN in place of FLIRT + FNIRT, and boundary-based rigid registration to
20	  the deposited surfaces in place of FLIRT (substitutions, recorded as deviations). No step draws random numbers.
[... 580 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,760p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p attempts/eichert-2020-01.yaml
```

```
13 and 18.5 s. By subject, 15 to 20 of 20 traces per condition have exactly four peaks.
  deviations:
  - A peak needs a prominence of a tenth of the trace's range, a standard choice; the paper counts by
    eye.
- claim: fig1c-breathing-shape
  outcome: not_reproduced
  notebook: reproduce_eichert_2020.ipynb
  output: claim:fig1c-breathing-shape
  notes: Vowel production is not the most gradual condition of the localizer under either reading. Its
    steepest fall is 0.567 per s, against 0.502 (tongue), 0.549 (lip) and 0.665 (breathing only), and
    its fall lasts 3.67 s against 3.73 s for the tongue. The second difference holds under (a) only. All
    four syllable conditions fall less steeply than the localizer mean (0.474 to 0.536 against 0.571),
    but under (b) covert speech falls faster (3.43 s against 3.52 s). When each fall is divided by its
    own height, both differences hold (vowel 0.595, others 0.605 to 0.692), so what the paper saw may
    be the shape relative to its amplitude. Giving sub-06 the common block order, as the authors' code
    does, changes no comparison with the localizer mean.
  deviations:
  - The paper judged the traces by eye. The two measures are those of the criterion; the amplitude-relative
    one is a variant chosen here.
  - sub-06's own block order is used in the syllable task; the authors' code applies one order to every
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p attempts/eichert-2020-01.yaml
```

```
prewhitening, boundary-based registration to the deposited surfaces, SyN in place of FNIRT), as FSL
    cannot be installed in a locked environment from PyPI.
  - The paper names no haemodynamic response. FEAT's default gamma with temporal derivative is the main
    analysis and a double gamma is the second reading (O1).
  - The authors' deposited ventral ROIs, dorsal mask and sulcal labels are used.
- claim: reliability-across-tasks
  outcome: partially_reproduced
  notebook: reproduce_eichert_2020.ipynb
  output: claim:reliability-across-tasks
  notes: Three of six medians are below 10 mm, dorsal larynx right 5.1, tongue left 8.5 and right 6.7.
    Dorsal larynx left is 17.6, ventral larynx left 12.0 and right 10.2 mm. The number is also three with
    the double gamma, and three or four with the Destrieux sulcus. The two ventral larynx medians are
    within about 2 mm of the limit, but the left dorsal larynx is not.
  deviations:
  - The maxima come from this entry's individual z maps, as only one set of peaks is deposited and not
    one per task.
  - First-level and individual analyses use Python and ANTs in place of FSL (own motion correction, FILM-style
    prewhitening, boundary-based registration to the deposited surfaces, SyN in place of FNIRT), as FSL
    cannot be installed in a locked environment from PyPI.
  - The paper names no haemodynamic response. FEAT's default gamma with temporal derivative is the main
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))
for i,c in enumerate(n['cells'][:50]): print(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bu9cp7zrh.txt

Preview (first 2KB):
=== 0 markdown 
# Reproducing Eichert et al. (2020) from OpenNeuro ds002634

**Paper.** Eichert N, Papp D, Mars RB, Watkins KE (2020). Mapping Human Laryngeal Motor Cortex during Vocalization.
*Cerebral Cortex*. [doi:10.1093/cercor/bhaa182](https://doi.org/10.1093/cercor/bhaa182). The claims file was written from the full
text in PubMed Central (PMC7610685) and the supplement; the same text was used here.

**Dataset.** [OpenNeuro ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0
(doi:10.18112/openneuro.ds002634.v3.0.0). The text of the paper names no snapshot. 3.0.0 is the newest of the six published, and
the only one that holds the individual activation peaks, the ventral ROIs and the individual sulcal labels that several claims need. Files are read
into memory from the address OpenNeuro pins to the snapshot, never from the bucket's unversioned keys.

**What the dataset holds.** 20 subjects with T1w, T2w, diffusion and field map images, BOLD for the two vocal tasks and Biopac recordings (breathing
belt, scanner pulses). The authors also deposited their group maps, surface count maps, individual peak patches, native surfaces and
microstructure maps, and the value tables behind Figure 5. The hand localizer, the audio recordings and the raw multi-parameter mapping images are not in it.

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))
for i,c in enumerate(n['cells'][50:],50): print(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bwkgk87cx.txt

Preview (first 2KB):
=== 50 markdown 
### tables1-vowel-peaks

Coordinates of the vowel maxima (Supplementary Table S1).

=== 51 code ['claim:tables1-vowel-peaks']
tally(VOW)
for name, xyz in {"L dorsal": (-42, -16, 40), "R dorsal": (50, -6, 40), "L ventral": (-58, -2, 20), "R ventral": (58, -4, 18)}.items(): print(name, "z of the deposited map at the printed coordinate:", round(float(Z["vowel", "deposited"][inb][(G == np.array(xyz)).all(1)][0]), 2))

=== 52 markdown 
**Result: partially reproduced.** Three of four maxima are within tolerance. The nearest local maximum on the
left ventral side is at (-52, -6, 26), 9.4 mm from the printed (-58, -2, 20), where the authors' own map has z
4.74 and no maximum. With the highest voxel of the strip only the left dorsal maximum matches and three of
four are within 10 mm. Both re-analyses give the same counts within tolerance. The outcome rests on an
assumption: that a printed maximum is the local maximum nearest the printed coordinate (reading O2 b), because
the paper reports a dorsal and a ventral peak within one strip and does not say how it bounded the search. The
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bu9cp7zrh.txt"
}
```

```
1	
2	=== 0 markdown 
3	# Reproducing Eichert et al. (2020) from OpenNeuro ds002634
4	
5	**Paper.** Eichert N, Papp D, Mars RB, Watkins KE (2020). Mapping Human Laryngeal Motor Cortex during Vocalization.
6	*Cerebral Cortex*. [doi:10.1093/cercor/bhaa182](https://doi.org/10.1093/cercor/bhaa182). The claims file was written from the full
7	text in PubMed Central (PMC7610685) and the supplement; the same text was used here.
8	
9	**Dataset.** [OpenNeuro ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0
10	(doi:10.18112/openneuro.ds002634.v3.0.0). The text of the paper names no snapshot. 3.0.0 is the newest of the six published, and
11	the only one that holds the individual activation peaks, the ventral ROIs and the individual sulcal labels that several claims need. Files are read
12	into memory from the address OpenNeuro pins to the snapshot, never from the bucket's unversioned keys.
13	
14	**What the dataset holds.** 20 subjects with T1w, T2w, diffusion and field map images, BOLD for the two vocal tasks and Biopac recordings (breathing
15	belt, scanner pulses). The authors also deposited their group maps, surface count maps, individual peak patches, native surfaces and
16	microstructure maps, and the value tables behind Figure 5. The hand localizer, the audio recordings and the raw multi-parameter mapping images are not in it.
17	
18	**How claims are judged.** Where the authors deposited the map a criterion names, that map decides, since it is the output of the paper's own
19	method. The same claim is then tested on group maps made here from the raw BOLD, under both response functions of reading O1. Where nothing is
20	deposited, the raw data decide. FSL cannot be installed from PyPI, so the re-analysis uses Python and ANTs; `larynx.py` says where each parameter comes from.
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bwkgk87cx.txt
```

```
=== 50 markdown 
### tables1-vowel-peaks

Coordinates of the vowel maxima (Supplementary Table S1).

=== 51 code ['claim:tables1-vowel-peaks']
tally(VOW)
for name, xyz in {"L dorsal": (-42, -16, 40), "R dorsal": (50, -6, 40), "L ventral": (-58, -2, 20), "R ventral": (58, -4, 18)}.items(): print(name, "z of the deposited map at the printed coordinate:", round(float(Z["vowel", "deposited"][inb][(G == np.array(xyz)).all(1)][0]), 2))

=== 52 markdown 
**Result: partially reproduced.** Three of four maxima are within tolerance. The nearest local maximum on the
left ventral side is at (-52, -6, 26), 9.4 mm from the printed (-58, -2, 20), where the authors' own map has z
4.74 and no maximum. With the highest voxel of the strip only the left dorsal maximum matches and three of
four are within 10 mm. Both re-analyses give the same counts within tolerance. The outcome rests on an
assumption: that a printed maximum is the local maximum nearest the printed coordinate (reading O2 b), because
the paper reports a dorsal and a ventral peak within one strip and does not say how it bounded the search. The
highest voxel of the strip (reading a) is shown too.

=== 53 markdown 
## Breathing and the dorsal gyral activity
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bwkgk87cx.txt
```

```
19 dropped instead": fit(mpm(values([19])))}
CLEAN = {"this entry": fit(mpm(values(clean=True))), "authors' z-scores": fit(csv_clean), "variant: value at the central vertex": fit(mpm(values(clean=True, col="centre"))), "variant: hand left out of the z-scores": fit(mpm(values(clean=True, hand=False))), "variant: sub-19 dropped instead": fit(mpm(values([19], clean=True)))}
def term(M, t): print(pd.DataFrame({k: m.anova().loc[t] for k, m in M.items()}).T.assign(rows=[m.n for m in M.values()]).to_string(float_format=lambda v: f"{v:.4g}"))
def side(M): print({k: round(m.emm(h="R") - m.emm(h="L"), 3) for k, m in M.items()})

=== 99 markdown 
### fig5a-ventral-larynx-lower-myelin

> "The significant effect of ROI reflects that values for the ventral larynx are lower than in the other ROIs (post hoc pair-wise t -tests with Tukey adjustment, P < 0.001)" (F(3, 600) = 60.69)

=== 100 code ['claim:fig5a-ventral-larynx-lower-myelin']
term(FULL, "roi")
for k in ("this entry", "authors' z-scores"): p = FULL[k].pairs("roi"); print("\n", k); print(p[p.b == "ventral_larynx"].round(5).to_string(index=False))
print("\nEvery variant, largest adjusted p of the three pairs with the ventral larynx:", {k: float(m.pairs("roi").query("b == 'ventral_larynx'")["p (Tukey)"].max()) for k, m in FULL.items()}); print("Random intercept variance:", {k: round(float(m.th[1]), 3) for k, m in FULL.items()})

=== 101 markdown 
**Result: reproduced.** The effect of ROI has F = 53.4, p = 2e-30 (paper F = 60.69). The ventral larynx is
lower than each other ROI (0.72 to 1.08 z, adjusted p below 1e-8 in every variant). The authors' own z-scores
through the same model give F = 60.6.

[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/eichert-2020 executed/eichert-2020/handover 2>&1 | head -30; which uv python; ls -d ~/.cache/uv .venv* 2>/dev/null
```

```
Exit code 2
ls: cannot access 'executed/eichert-2020/handover': No such file or directory
executed/eichert-2020:
total 664
drwxr-xr-x 3 runner runner   4096 Dec 31 23:10 .
drwxr-xr-x 3 runner runner   4096 Dec 31 23:35 ..
-rw-r--r-- 1 runner runner    319 Dec 31 23:10 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 22:37 .venv
-rw-r--r-- 1 runner runner 658977 Dec 31 23:10 reproduce_eichert_2020.ipynb
-rw-r--r-- 1 runner runner    173 Dec 31 23:10 result.json
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
```

**Agent calls Bash**

```bash
sed -n 25,330p claims/eichert-2020.yaml
```

```
# - 20 adults (12 female, 18 to 40 years, 5 left-handed). MPM data of one subject were excluded for
#   motion (the code drops subject 19 from all Figure 5 analyses), so n = 19 in Figure 5.
# - Task 1, syllable production (Factorial): 750 volumes, 10 min. Overt speech, silent mouthing, vowel
#   production, covert speech; 22 s blocks (four cycles of 1.5 s inhale and 4 s exhale), each followed
#   by 8 s rest with normal breathing; five blocks per condition.
# - Task 2, basic localizer (ArtVoc): 600 volumes, 8 min. Tongue retraction, lip protrusion, vowel /i/,
#   breathing only; same timing; four blocks per condition.
# - Hand localizer: a phonological and semantic judgement task of 9 min with right-hand button presses.
#   The code (timing_file_to_BIDS_events.py) names three conditions: phonological, semantic and visual.
# - fMRI: 3 T, TR 0.8 s, multiband 6, 2.4 mm, with fieldmap. Structural: T1w and T2w at 1 mm; MPM
#   (PDw, MTw, T1w multi-echo, with B1 and B0 maps) at 1 mm.
# - Respiratory belt and pulse (500 Hz); audio recordings in both vocal tasks (22050 Hz).
#
# Shared methods, cited in the criteria by letter.
# M1 First level (Methods, fMRI Data Analysis): FSL FEAT; MCFLIRT, BET, 5 mm FWHM smoothing, grand-mean
#    scaling, 90 s high-pass, fieldmap unwarping; FILM GLM with motion parameters and one regressor per
#    outlier volume from fsl_motion_outliers. Rest is the unmodelled baseline.
# M2 Contrasts (same section). Articulation = (overt - vowel) + (mouthing - covert). Vocalization =
#    (overt - mouthing) + (vowel - covert). Task 2: tongue, lip and vowel, each minus breathing only.
#    Hand: all button-press conditions against rest. Figure S1 also has each condition against rest.
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,640p claims/eichert-2020.yaml
```

```
- {quantity: left ventral y, value: -2, tolerance: 5, unit: mm}
  - {quantity: left ventral z, value: 20, tolerance: 5, unit: mm}
  - {quantity: right ventral x, value: 58, tolerance: 5, unit: mm}
  - {quantity: right ventral y, value: -4, tolerance: 5, unit: mm}
  - {quantity: right ventral z, value: 18, tolerance: 5, unit: mm}
  criterion: Maxima as in O2, tolerance as in O3. Reproduced when all four peaks are within tolerance on
    every axis; partially reproduced when at least two are, or when all four are near (below 10 mm).
    The Discussion gives (43, -13, 38) for the sulcal part of the right dorsal activity; that place is
    tested in figs1-vowel-gyral-is-breathing and does not count as a match here.
- id: fig3b-tongue-lip-overlap
  statement: The count maps reach all 20 subjects for tongue movement and 15 for lip movement in the
    midportion of the central sulcus.
  source: Figure 3B; Results, Basic Localizer Task, Surface Results, paragraph 1
  quote: The tongue condition showed highly consistent activation in the midportion of the central sulcus
    during articulation (maximum overlap was achieved for all 20 subjects). ... Complete overlap of
    activated vertices was not achieved for the lip condition, but the activated region was still highly
    consistent across subjects (maximum ... 15 subjects)
  expected:
  - {quantity: maximum of the tongue count map, value: 20, tolerance: 2, unit: subjects}
  - {quantity: maximum of the lip count map, value: 15, tolerance: 2, unit: subjects}
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('executed/eichert-2020/reproduce_eichert_2020.ipynb'))
for i,c in enumerate(n['cells']):
    if c['cell_type']!='code': continue
    o=''.join(''.join(x.get('text',[])) for x in c['outputs'] if 'text' in x)
    if i in (4,): o=o[:6000]
    print(f"\n=== {i} {c['metadata'].get('tags','')}\n"+o)
E
```

```
<persisted-output>
Output too large (65.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/b6i0cwp6z.txt

Preview (first 2KB):
=== 1 
ds002634 snapshot 3.0.0: 984 files, 30.8 GB
anatomy of 20 subjects: 671 s
40 runs: 1731 s
memory of this process 2.87 GB, 1736 s


=== 2 
1876 s


=== 4 ['sanity']
Files per subject-level kind:
sub-XX.H.MT.native.func.gii              40
sub-XX.H.R1.native.func.gii              40
sub-XX.H.R2.native.func.gii              40
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/eichert-2020/.clean-run.json executed/eichert-2020/result.json; ls executed/eichert-2020/.venv; python - <<'E'
import json
s=json.load(open('protocol/schemas/attempt.schema.json')) if __import__('os').path.exists('protocol/schemas/attempt.schema.json') else None
import glob
if s is None:
    f=glob.glob('**/attempt.schema.json',recursive=True); print(f); s=json.load(open(f[0]))
print(json.dumps(s['properties']['verifications'],indent=1)[:5000])
E
grep -n "verifications:" -A60 attempts/abramson-2023-01.yaml | head -90
```

```
{
 "entry": "eichert-2020",
 "hash": "764d7a994bb5b1183061a304b75b9f10837d05edf57d25688715aa5ce8377bce",
 "finished": 1798758652,
 "results": [
  {
   "notebook": "reproduce_eichert_2020.ipynb",
   "ok": true,
   "seconds": 1984,
   "sha256": "797b849031ab323ed82f6551997b4363993672ce1042f2fa6897b0f0388baa06"
  }
 ]
}
{
 "entry": "eichert-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_eichert_2020.ipynb",
   "ok": true,
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "max_s|threshold|z-score|dissimil|thickness" paper/*.txt | cut -c1-600 | head -50; grep -n -i "supplementary motor\|SMA" paper/*.txt | cut -c1-900 | head; python -c "
import zipfile,re
t=zipfile.ZipFile('paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx').read('word/document.xml').decode()
print(re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',t))[:9000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 60,420p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/b6i0cwp6z.txt | grep -v "md5\|SHA256\|MD5" | cut -c1-900 | head -c 29000
```

```
1    ArtVoc    480.0  570        16      1.10     2.33     6.45 4711.38         5.00      True
   1 Factorial    600.0  736         0      1.09     1.88     6.37 4889.23         5.00      True
   2    ArtVoc    480.0  584         2      2.24     4.88     6.47 4778.22         5.00      True
   2 Factorial    600.0  727         9      2.62     4.66     6.60 4504.93         4.99      True
   3    ArtVoc    480.0  585         1      2.52     0.69     6.55 5241.79         5.02      True
   3 Factorial    600.0  732         4      1.47     1.17     6.42 5572.45         5.03      True
   4    ArtVoc    480.0  579         7      1.08     0.73     6.13 6087.00         5.05      True
   4 Factorial    600.0  733         3      0.99     0.87     6.21 5872.02         5.04      True
   5    ArtVoc    480.0  585         1      1.19     1.15     5.99 5956.61         5.05      True
   5 Factorial    600.0  736         0      1.51     1.41     6.10 5646.28         5.04      True
   6    ArtVoc    480.0  574        12      2.30     1.24     6.14 5290.06         5.02      True
   6 Factorial    600.0  736         0      1.58     1.56     6.21 5117.37         5.01      True
   7    ArtVoc    480.0  586         0      0.88     1.06     6.10 6794.09         5.08      True
   7 Factorial    600.0  736         0      0.83     0.77     6.15 6619.18         5.07      True
   8    ArtVoc    480.0  586         0      0.60     0.49     6.11 7253.84         5.09      True
   8 Factorial    600.0  736         0      0.79     1.07     6.13 7191.27         5.09      True
   9    ArtVoc    480.0  581         5      1.25     0.64     6.33 5429.06         5.03      True
   9 Factorial    600.0  730         6      3.31     3.40     6.42 5211.71         5.02      True
  10    ArtVoc    480.0  581         5      1.42     1.13     6.21 5170.67         5.02      True
  10 Factorial    600.0  736         0      2.23     1.64     6.38 4763.70         5.00      True
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/b6i0cwp6z.txt; python - "$F" <<'E'
import sys,re
t=open(sys.argv[1]).read(); i=t.index("=== 45 "); print(t[i:i+29000])
E
```

```
=== 45 ['claim:fig3a-vowel-regions']
deposited voxels above 3.5: {'L': {'dorsal_sulcus': 139, 'dorsal_precentral': 36, 'ventral_anterior': 65, 'superior_temporal': 699}, 'R': {'dorsal_sulcus': 41, 'dorsal_precentral': 87, 'ventral_anterior': 139, 'superior_temporal': 764}}
gamma voxels above 3.5: {'L': {'dorsal_sulcus': 119, 'dorsal_precentral': 26, 'ventral_anterior': 119, 'superior_temporal': 729}, 'R': {'dorsal_sulcus': 43, 'dorsal_precentral': 75, 'ventral_anterior': 107, 'superior_temporal': 642}}
dgamma voxels above 3.5: {'L': {'dorsal_sulcus': 104, 'dorsal_precentral': 12, 'ventral_anterior': 90, 'superior_temporal': 594}, 'R': {'dorsal_sulcus': 23, 'dorsal_precentral': 43, 'ventral_anterior': 86, 'superior_temporal': 610}}


=== 48 ['claim:fig3a-vowel-connected']
      map reading      peak        printed          found    z  dist  within  cluster
deposited       a  L dorsal (-42, -16, 40) (-42, -16, 40) 4.67   0.0    True        3
deposited       b  L dorsal (-42, -16, 40) (-42, -16, 40) 4.67   0.0    True        3
deposited       a  R dorsal   (50, -6, 40)   (56, -2, 46) 4.60   9.4   False       41
deposited       b  R dorsal   (50, -6, 40)   (50, -6, 40) 4.43   0.0    True       41
deposited       a L ventral  (-58, -2, 20)  (-52, -6, 26) 4.99   9.4   False        3
deposited       b L ventral  (-58, -2, 20)  (-52, -6, 26) 4.99   9.4   False        3
deposited       a R ventral   (58, -4, 18)    (64, 6, 26) 4.68  14.1   False       41
deposited       b R ventral   (58, -4, 18)   (58, -4, 18) 4.44   0.0    True       41
    gamma       a  L dorsal (-42, -16, 40) (-50, -10, 30) 4.53  14.1   False        2
    gamma       b  L dorsal (-42, -16, 40) (-44, -16, 40) 4.40   2.0    True        2
    gamma       a  R dorsal   (50, -6, 40)   (52, -6, 40) 4.49   2.0    True       24
    gamma       b  R dorsal   (50, -6, 40)   (52, -6, 40) 4.49   2.0    True       24
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); d=s.get('$defs',s.get('definitions',{})); print(list(d))
def f(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='verifications': print(p,json.dumps(v,indent=1)[:4500])
            f(v,p+'/'+k)
f(s)
E
ls questions | wc -l; cat questions/README.md; cat transcripts/eichert-2020/verifier-1.md | grep -v "^$" | tail -c 3000
```

```
[]
/properties {
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d4e75da5-e3c1-4c66-a987-debf10457067/tool-results/bt1sjr2ah.txt; python - "$T" <<'E'
import sys
t=open(sys.argv[1]).read(); print(t[-13000:])
E
```

```
ures of the volumetric group-level results ( Figs 2 and 3 ) are centered, on the voxel of maximal z -value within the right hemisphere centra
113:Individual volumetric ROIs were linearly transformed from FreeSurfer’s anatomical to functional space of the respective task fMRI scan. Within the ROI, the voxel of maximal intensity was determined from the uncorrected z -statistics image. It should be noted that for some subjects this local maximum did not achieve the corrected voxel-wise significance threshold, which was used to create the surface count maps (left hemisphere: hand, n = 3; dorsal larynx, n = 6; ventral larynx, n = 5; right hemisphere: dorsal larynx, n = 5; ventral larynx n = 4). Using a lower uncorrected threshold is justified, given our goal to visualize and assess spatial variability of the activation maxima. Activation maxima were manually inspected in the subject’s native volume space to confirm that the systematic approach captured task-related activations. The activation maxima were mapped to the individual’s 
129:We acquired fMRI data in 20 subjects during performance of two tasks: 1) a syllable production task required subjects to produce “/la leı li la leı li/” overtly, mouthed silently, and covertly and to produce the vowel /i/ and 2) a basic localizer task required subjects to make small repetitive movements of the lips, tongue, and larynx (vowel production); an additional task was used as functional localizer for movement of the right hand.
147:Vocalization and articulation also activated parts of cerebellum and supplementary motor area (SMA) in a somatotopic fashion. Group-level volumetric results for cerebellum and SMA in both functional tasks are described in supplementary material Figure S2 . In SMA, one single representation for laryngeal activity during vocalization was observed, while in cerebellum, two distinct representations were found.
151:Group count maps of the syllable production task projected to the surface showed that several 
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; which R Rscript; sed -n 640,760p claims/eichert-2020.yaml; mkdir -p $TMPDIR/w; cat > $TMPDIR/w/a.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np
f=L.files()
g=L.gii("derivatives/sub-01/func/sub-01_peaks_L.func.gii")
for a in g.darrays: d=a.data; print(a.meta["Name"],d.dtype,(d>0).sum(),np.unique(d)[:12])
for n in f:
    if n.startswith("derivatives/group") or n.startswith("derivatives/sub-01"): print(n,f[n]["size"])
for n in ("mpm_ROIs_zvals","mpm_ROIs_zvals_gr_2"): print(L.csv(f"derivatives/group/mpm/{n}.csv").groupby(["map","ROI","hemi"]).size().unstack())
E
executed/eichert-2020/.venv/bin/python $TMPDIR/w/a.py
```

```
Thu Dec 31 23:37:03 UTC 2026
    decreased values in the ventral larynx representation
  statistics:
  - about: main effect of ROI
    test: linear mixed effects model
    statistic: F(3, 480) = 73.62
    p: 0.001
    p_relation: "<"
    n: maxima with thickness of 2 mm or more, 19 subjects, 4 maps
  depends_on:
  - fig5a-ventral-larynx-lower-myelin
  criterion: Model of M8 on the values left after M9. Reproduced when the ROI effect has p < 0.001, its F
    exceeds that of fig5a-ventral-larynx-lower-myelin, and the ventral larynx is lower than each other ROI
    (Tukey-adjusted p < 0.05, as the paper prints no post hoc p-value here; threshold as in
    fig5a-dorsal-larynx-like-articulators); partially reproduced when all but the rise in F hold.
- id: clean-right-hemisphere-higher
  statement: With sensory maxima excluded, myelin-related values are still higher in the right hemisphere.
  source: Results, Microstructural Properties at Activation Maxima, paragraph 3
  quote: the hemispheric effect due to increased values in the right hemisphere
  statistics:
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/b.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np, pandas as pd, pickle, os
from concurrent.futures import ThreadPoolExecutor
P=os.environ["TMPDIR"]+"/w/V.pkl"
if not os.path.exists(P):
    L.files()
    with ThreadPoolExecutor(6) as ex: V=pd.DataFrame([r for o in ex.map(L.patches,range(1,21)) for r in o])
    V.to_pickle(P)
V=pd.read_pickle(P)
ORDER=[6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]
c1=L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals.csv"); c1["s"]=[ORDER[p] for p in c1.pos]
c2=L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals_gr_2.csv"); c2["s"]=[ORDER[p] for p in c2.pos]
print("mean/sd of table by map, all ROIs"); print(c1.groupby("map").value.agg(["mean",lambda x:x.std(ddof=0),lambda x:x.std(ddof=1),"size"]))
print("without precentral"); print(c1[c1.roi!="precentral"].groupby("map").value.agg(["mean",lambda x:x.std(ddof=0)]))
print("clean"); print(c2.groupby("map").value.agg(["mean",lambda x:x.std(ddof=0),"size"]))
K=["s","h","roi","map"]
for nm,c in (("full",c1),("clean",c2)):
    m=c[c.roi!="precentral"].merge(V,on=K,suffixes=("_t","_v"))
    for mp,q in m.groupby("map"):
        for col in ("value_v","centre"):
            a,b=np.polyfit(q[col],q.value_t,1); r=q.value_t-(a*q[col]+b); print(nm,mp,col,"r",round(np.corrcoef(q[col],q.value_t)[0,1],4),"resid rms",round(r.std(),4),"max",round(abs(r).max(),3), "implied mean",round(-b/a,4),"sd",round(1/a,4), "own mean/sd incl hand",round(V[(V.map==mp)&(V.s!=16)].value.mean(),4) if False else "")
# retained sets
t=V[(V["map"]=="thickness")&(V.s!=16)&(V.roi!="hand")]
keep=set(map(tuple,t[t.value>=2][["s","h","roi"]].values)); auth=set(map(tuple,c2[(c2["map"]=="MT")&(c2.roi!="precentral")][["s","h","roi"]].values))
print("in mine not theirs",keep-auth,"theirs not mine",auth-keep)
m=c1[c1.roi!="precentral"].merge(V,on=K,suffixes=("_t","_v"))
o=[]
for mp,q in m.groupby("map"):
    a,b=np.polyfit(q.value_v,q.value_t,1); o.append(q.assign(res=q.value_t-a*q.value_v-b))
o=pd.concat(o); print(o.reindex(o.res.abs().sort_values(ascending=False).index).head(25).to_string()); print(o.groupby(["map"]).res.describe()); print(o.groupby(["roi","h"]).res.agg(["mean","std"]))
E
executed/eichert-2020/.venv/bin/python $TMPDIR/w/b.py
```

```
mean/sd of table by map, all ROIs
            mean  <lambda_0>  <lambda_1>  size
map                                           
MT     -0.043097    0.995564    0.998195   190
R1      0.005592    1.004942    1.007597   190
R2     -0.037875    0.993865    0.996491   190
T1vsT2 -0.034152    1.021884    1.024599   189
without precentral
            mean  <lambda_0>
map                         
MT     -0.014563    1.009089
R1      0.068984    0.988227
R2      0.063413    0.995717
T1vsT2  0.097729    0.964066
clean
            mean  <lambda_0>  size
map                               
MT     -0.030879    1.002413   166
R1     -0.017064    1.017234   166
R2     -0.036886    1.006033   166
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/c.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np, pandas as pd, os, pickle
from concurrent.futures import ThreadPoolExecutor
P=os.environ["TMPDIR"]+"/w/M.pkl"
def ld(s):
    S=f"sub-{s:02d}"; o={}
    for h in "LR":
        M={m:L.gii(f"derivatives/{S}/anat/{S}.{h}.{m}.native.func.gii").darrays[0].data for m in("T1vsT2","MT","R1","R2")}
        g=L.gii(f"derivatives/{S}/anat/{S}.{h}.midthickness.native.surf.gii"); 
        pk={a.meta["Name"]:np.flatnonzero(a.data>0) for a in L.gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays}
        o[h]=(M,g.darrays[0].data.astype(float),g.darrays[1].data,pk)
    return s,o
if not os.path.exists(P):
    L.files()
    with ThreadPoolExecutor(6) as ex: pickle.dump(dict(ex.map(ld,range(1,21))),open(P,"wb"))
D=pickle.load(open(P,"rb"))
ORDER=[6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]
c1=L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals.csv"); c1["s"]=[ORDER[p] for p in c1.pos]; c1=c1[c1.roi!="precentral"]
rows=[]
for s,o in D.items():
    if s==16: continue
    for h in "LR":
        M,v,f,pk=o[h]; G=L.graph(v,f); a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; va=np.bincount(f.ravel(),np.repeat(a,3),len(v))
        for r,k in pk.items():
            if r=="hand": continue
            c=k[np.argmin(np.linalg.norm(v[k]-v[k].mean(0),axis=1))]; g=L.geo(G,c,limit=15.); fin=np.flatnonzero(np.isfinite(g)); d=g[fin]; rad=g[k].max()
            # central by geodesic
            ck=k[np.argmin([L.geo(G,x,limit=15.)[k].max() for x in k])]
            W={"mean":(k,np.ones(len(k))),"area":(k,va[k])}
            for sg in (.5,1,1.5,2,2.5,3,4): W[f"gauss{sg}"]=(fin,va[fin]*np.exp(-d**2/2/sg**2)); W[f"gaussnoarea{sg}"]=(fin,np.exp(-d**2/2/sg**2))
            for rr in (1.5,2,2.5,3,3.5,4,5,6): q=fin[d<=rr]; W[f"disc{rr}"]=(q,np.ones(len(q)))
            g2=np.exp(-g[k]**2/2/1.); W["patch*gauss1"]=(k,g2); W["patch*gauss2"]=(k,np.exp(-g[k]**2/8))
            for m,x in M.items():
                d_=dict(s=s,h=h,roi=r,map=m,rad=rad,moved=ck!=c,medianpatch=np.median(x[k]),mx=x[k].max(),mn=x[k].min())
                for n,(q,w) in W.items(): d_[n]=(x[q]*w).sum()/w.sum()
                rows.append(d_)
X=pd.DataFrame(rows); X.to_pickle(os.environ["TMPDIR"]+"/w/X.pkl"); m=c1.merge(X,on=["s","h","roi","map"])
cols=[c for c in X if c not in("s","h","roi","map","rad","moved")]
print(X.rad.describe())
print(pd.DataFrame({mp:{c:np.corrcoef(q.value,q[c])[0,1] for c in cols} for mp,q in m.groupby("map")}).round(4).to_string())
E
executed/eichert-2020/.venv/bin/python $TMPDIR/w/c.py
```

```
count    608.000000
mean       3.166415
std        0.376645
min        2.273919
25%        2.895299
50%        3.128014
75%        3.383449
max        4.426490
Name: rad, dtype: float64
                    MT      R1      R2  T1vsT2
medianpatch     0.9832  0.9914  0.9836  0.9905
mx              0.9232  0.9529  0.8458  0.9656
mn              0.9218  0.9718  0.8477  0.9338
mean            0.9900  0.9955  0.9925  0.9945
area            0.9897  0.9954  0.9908  0.9942
gauss0.5        0.9525  0.9784  0.9626  0.9642
gaussnoarea0.5  0.9520  0.9782  0.9629  0.9641
gauss1          0.9751  0.9886  0.9790  0.9832
gaussnoarea1    0.9730  0.9852  0.9694  0.9831
gauss1.5        0.9901  0.9952  0.9904  0.9941
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np, pandas as pd, os, pickle, time
from multiprocessing import Pool
T=os.environ["TMPDIR"]+"/w/"
SG=(1.6,1.8,1.9,2,2.1,2.2,2.3,2.4,2.6)
def one(a):
    s,o=a; rows=[]
    for h in "LR":
        M,v,f,pk=o[h]; G=L.graph(v,f); ar=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; va=np.bincount(f.ravel(),np.repeat(ar,3),len(v))
        for r,k in pk.items():
            c=k[np.argmin(np.linalg.norm(v[k]-v[k].mean(0),axis=1))]
            near=k[np.argsort(np.linalg.norm(v[k]-v[k].mean(0),axis=1))[:10]]; gg=L.geo(G,near,limit=14.); ins=np.array([g[k].max() for g in gg]); 
            # best centre: the patch equals the geodesic disc around it (fewest mismatched vertices)
            pm=np.zeros(len(v),bool); pm[k]=1; mis=[min(int((pm!=(g<=t)).sum()) for t in np.arange(2.4,4.6,.1)) for g in gg]; j=int(np.lexsort((ins,mis))[0]); b=near[j]
            for nm,g in (("euclid",gg[0]),("disc",gg[j])):
                q=np.flatnonzero(np.isfinite(g)); d=g[q]
                for sg in SG:
                    for cut in (3,99):
                        w=np.exp(-d**2/2/sg**2)*(d<=cut*sg)*va[q]
                        # column normalised, as wb_command smoothing divides by the kernel sum at the target vertex; for one source weight differs little
                        for m,x in M.items(): rows.append((s,h,r,m,nm,sg,cut,(x[q]*w).sum()/w.sum(),int(mis[j]),len(k)))
    return rows
if __name__=="__main__":
    t=time.time(); D=pickle.load(open(T+"M.pkl","rb"))
    with Pool(4) as p: R=[r for o in p.imap_unordered(one,D.items()) for r in o]
    X=pd.DataFrame(R,columns=["s","h","roi","map","centre","sg","cut","v","mis","n"]); X.to_pickle(T+"X2.pkl")
    ORDER=[6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]
    c1=L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals.csv"); c1["s"]=[ORDER[p] for p in c1.pos]; c1=c1[c1.roi!="precentral"]
    m=c1.merge(X,on=["s","h","roi","map"])
    print(m.groupby(["centre","cut","sg","map"]).apply(lambda q:np.corrcoef(q.value,q.v)[0,1]).unstack().round(5).to_string()); print("mismatch",X.drop_duplicates(["s","h","roi"]).mis.describe()); print(time.time()-t)
E
time executed/eichert-2020/.venv/bin/python $TMPDIR/w/d.py 2>&1 | grep -v Warn
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/e.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np
t,b=L.template(); m=b.get_fdata()>0; G=L.mni_grid(b); HO=L.tfn("HO"); sma=np.asarray(HO.dataobj)==26; g3=np.argwhere(np.ones(b.shape))
for c,task,thr in (("vocalization","Factorial",2.),("vowel","ArtVoc",3.5),("lip","ArtVoc",3.5),("tongue","ArtVoc",3.5)):
    z=L.nii(f"derivatives/group/func/task/group_task-{task}_{c}_zstat1.nii.gz",ras=True).get_fdata(); cl=L.clusters(z,thr); ids=[i for i in np.unique(cl[sma]) if i]
    print(c,"clusters of the whole map that touch the SMA:",[(int((cl==i).sum()),"voxels,",int(((cl==i)&sma).sum()),"in SMA, max",round(float(z[(cl==i)].max()),2)) for i in ids])
    k=L.clusters(np.where(sma,z,0),thr)
    for i in range(1,k.max()+1):
        q=np.argwhere(k==i); mm=L.apply(b.affine,q); 
        if len(q)<5: print("  masked island",mm.tolist(),"z",z[tuple(q.T)],"in whole-map cluster",set(cl[tuple(q.T)].tolist()),"main:",set(cl[(k==np.argmax(np.bincount(k[k>0])))].tolist()))
    for side,sel in (("left",lambda x:x<0),("left+midline",lambda x:x<=0),("both",lambda x:x<99)):
        X=L.apply(b.affine,np.argwhere(sma)); zz=z[sma]; j=sel(X[:,0]); i=np.flatnonzero(j)[np.argmax(zz[j])]; print("  ",side,X[i].tolist(),round(zz[i],2))
E
time executed/eichert-2020/.venv/bin/python $TMPDIR/w/e.py
```

```
map                  MT       R1       R2   T1vsT2
centre cut sg                                     
disc   3   1.6  0.99101  0.99551  0.99098  0.99487
           1.8  0.99415  0.99686  0.99351  0.99674
           1.9  0.99521  0.99735  0.99431  0.99736
           2.0  0.99596  0.99769  0.99483  0.99780
           2.1  0.99641  0.99793  0.99507  0.99809
           2.2  0.99660  0.99804  0.99502  0.99823
           2.3  0.99653  0.99802  0.99470  0.99825
           2.4  0.99623  0.99790  0.99414  0.99815
           2.6  0.99504  0.99731  0.99238  0.99765
       99  1.6  0.99138  0.99571  0.99129  0.99511
           1.8  0.99437  0.99701  0.99368  0.99688
           1.9  0.99536  0.99746  0.99443  0.99746
           2.0  0.99604  0.99778  0.99487  0.99788
           2.1  0.99644  0.99797  0.99503  0.99813
           2.2  0.99657  0.99805  0.99492  0.99824
           2.3  0.99645  0.99800  0.99455  0.99822
           2.4  0.99610  0.99784  0.99395  0.99810
           2.6  0.99480  0.99718  0.99210  0.99755
[... 32 more lines not kept]
```

```
vocalization clusters of the whole map that touch the SMA: [(33, 'voxels,', 31, 'in SMA, max', 2.86)]
   left [-10.0, 6.0, 42.0] 1.78
   left+midline [0.0, 6.0, 64.0] 2.48
   both [2.0, 6.0, 66.0] 2.86
vowel clusters of the whole map that touch the SMA: [(115, 'voxels,', 113, 'in SMA, max', 4.69), (1, 'voxels,', 1, 'in SMA, max', 3.54)]
  masked island [[-6.0, -6.0, 68.0]] z [3.54371595] in whole-map cluster {24} main: {23}
   left [-2.0, 2.0, 66.0] 4.61
   left+midline [0.0, 4.0, 64.0] 4.69
   both [0.0, 4.0, 64.0] 4.69
lip clusters of the whole map that touch the SMA: [(185, 'voxels,', 168, 'in SMA, max', 4.57)]
   left [-4.0, -2.0, 58.0] 4.57
   left+midline [-4.0, -2.0, 58.0] 4.57
   both [-4.0, -2.0, 58.0] 4.57
tongue clusters of the whole map that touch the SMA: [(13965, 'voxels,', 501, 'in SMA, max', 6.44)]
   left [-6.0, 0.0, 54.0] 5.31
   left+midline [-6.0, 0.0, 54.0] 5.31
   both [-6.0, 0.0, 54.0] 5.31

real	0m2.462s
user	0m1.551s
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/g.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np, pandas as pd, os
from multiprocessing import Pool
T=os.environ["TMPDIR"]+"/w/"; LAR=["dorsal_larynx","lip","tongue","ventral_larynx"]; MPM=["T1vsT2","MT","R1","R2"]
V=pd.read_pickle(T+"V.pkl"); X=pd.read_pickle(T+"X2.pkl"); ORDER=[6,20,4,1,13,11,5,8,15,12,19,3,18,9,14,17,7,10,2]
c2=L.csv_values("derivatives/group/mpm/mpm_ROIs_zvals_gr_2.csv"); c2["s"]=[ORDER[p] for p in c2.pos]; c2=c2[c2.roi.isin(LAR)].rename(columns={"value":"zs"})
bad=set(map(tuple,V[(V["map"]=="thickness")&(V.value<2)][["s","h","roi"]].values))
def z(x,clean):
    x=x[(x.s!=16)&x["map"].isin(MPM)]; x=x[[not(clean and tuple(k) in bad) for k in x[["s","h","roi"]].values]].copy(); x["zs"]=x.groupby("map").v.transform(lambda q:(q-q.mean())/q.std(ddof=0)); return x[x.roi.isin(LAR)]
def fit(a):
    n,d=a; m=L.LMM(d,"zs",["roi","h","map"],"s"); an=m.anova(); return n,m.n,round(an.F["roi:h"],3),round(an.p["roi:h"],4),round(an.F["roi"],2),round(an.F["h"],2)
if __name__=="__main__":
    J=[("table clean",c2)]; mean=V.assign(v=V.value); base=z(mean,True); J.append(("patch mean clean",base))
    J.append(("patch mean clean, minus sub-20 T1T2 tongue L",base[~((base.s==20)&(base["map"]=="T1vsT2")&(base.roi=="tongue")&(base.h=="L"))]))
    for sg in (1.6,2,2.2,2.4,2.6):
        for cl in (True,False): J.append((f"gauss {sg} clean={cl}",z(X[(X.centre=="euclid")&(X.cut==99)&(X.sg==sg)],cl)))
    K=["s","h","roi","map"]; m=base.merge(c2[K+["zs"]],on=K,suffixes=("","_t")); 
    m["d"]=m.zs_t-m.zs; dist=m.groupby(["s","h","roi"]).d.apply(lambda d:np.sqrt((d**2).mean())).sort_values(ascending=False); print(dist.head(8))
    for n in (1,2,3,5,10):
        top=set(dist.index[:n]); q=m.copy(); k=[tuple(t) in top for t in q[["s","h","roi"]].values]; q.loc[k,"zs"]=q.zs_t[k]; J.append((f"table values for the {n} most different maxima",q))
    for t in list(dist.index[:0]): pass
    with Pool(4) as p:
        for r in p.imap(fit,J): print(r)
    lo=[(f"without s{s} {h} {r}",base[~((base.s==s)&(base.h==h)&(base.roi==r))]) for s,h,r in base[["s","h","roi"]].drop_duplicates().values]
    with Pool(4) as p: R=p.map(fit,lo)
    R=sorted(R,key=lambda r:r[3]); print(len(R),"above .05:",sum(r[3]>=.05 for r in R)); print(R[:3],R[-6:])
E
time executed/eichert-2020/.venv/bin/python $TMPDIR/w/g.py; date -u
```

```
s   h  roi           
2   R  ventral_larynx    0.424063
    L  lip               0.295088
18  L  ventral_larynx    0.288210
11  L  tongue            0.281410
1   L  lip               0.252114
13  R  ventral_larynx    0.248589
9   R  dorsal_larynx     0.233331
13  L  lip               0.232173
Name: d, dtype: float64
('table clean', 511, np.float64(2.234), np.float64(0.0835), np.float64(73.45), np.float64(21.29))
('patch mean clean', 512, np.float64(3.209), np.float64(0.0229), np.float64(64.61), np.float64(17.1))
('patch mean clean, minus sub-20 T1T2 tongue L', 511, np.float64(3.17), np.float64(0.0241), np.float64(64.56), np.float64(16.86))
('gauss 1.6 clean=True', 512, np.float64(2.884), np.float64(0.0354), np.float64(64.71), np.float64(17.76))
('gauss 1.6 clean=False', 608, np.float64(4.998), np.float64(0.002), np.float64(53.16), np.float64(39.17))
('gauss 2 clean=True', 512, np.float64(2.56), np.float64(0.0545), np.float64(68.65), np.float64(19.37))
('gauss 2 clean=False', 608, np.float64(4.467), np.float64(0.0041), np.float64(56.35), np.float64(41.03))
('gauss 2.2 clean=True', 512, np.float64(2.397), np.float64(0.0675), np.float64(70.51), np.float64(20.28))
('gauss 2.2 clean=False', 608, np.float64(4.195), np.float64(0.006), np.float64(57.96), np.float64(42.08))
('gauss 2.4 clean=True', 512, np.float64(2.238), np.float64(0.0831), np.float64(72.23), np.float64(21.25))
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re,zipfile
t=zipfile.ZipFile('paper/10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx').read('word/document.xml').decode()
t=re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',t)); t=re.sub(r'ADDIN CSL_CITATION.*?schema/raw/master/csl-citation.json"\}','',t)
for m in re.finditer('Figure S2',t): print(t[m.start()-50:m.start()+900].replace('\n',' | ')); print('--')
E
grep -n -i "mean value\|binaris\|binariz\|patch" paper/*.txt | grep -o -i ".\{250\}\(patch\|binariz\).\{350\}" | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/h.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter1d
t,b=L.template(); A=L.atlas(b); GM={m:{h:L.gii(p.format(h)).darrays[0].data for h in "LR"} for m,p in L.MAPS.items()}
def boundary(m,h,step=2.,smooth=1.,oper=True,pre=False,win=95,zlo=0,zhi=32):
    a=A[h]; x=GM[m][h][a["to32"]]; v=a["v"]; lab=a["lab"]; y0,y1=np.percentile(v[lab=="G-and-S-subcentral"][:,1],[(100-win)/2,100-(100-win)/2]); strip=[l for l in L.STRIP if pre or m!="thickness" or l!="G-precentral"]
    k=np.isin(lab,strip+(["Lat-Fis-post","S-circular-insula-sup"] if oper else []))&(v[:,1]>=y0)&(v[:,1]<=y1)&(np.abs(v[:,0])>35); lo=np.arange(0,50,step); c=lo+step/2; n=[(k&(v[:,2]>=l)&(v[:,2]<l+step)).sum() for l in lo]
    p=np.array([x[k&(v[:,2]>=l)&(v[:,2]<l+step)].mean() if q>2 else np.nan for l,q in zip(lo,n)]); ok=~np.isnan(p); s=gaussian_filter1d(np.interp(c,c[ok],p[ok]),smooth)*(-1 if m=="thickness" else 1); g=np.gradient(s,step)
    j=np.argmax(np.where((c<zhi)&(c>zlo),g,-9)); half=(s[c>30].mean()+s[c<6].mean())/2; q=len(c)-1
    while q>0 and s[q-1]>half: q-=1
    return c[j],c[q]
for nm,kw in {"main":{},"smooth2":dict(smooth=2.),"step3":dict(step=3.),"no operculum":dict(oper=False),"precentral kept":dict(pre=True),"full window":dict(win=100),"window 80":dict(win=80),"zhi 28":dict(zhi=28),"zhi 40":dict(zhi=40)}.items():
    r={m:[boundary(m,h,**kw) for h in "LR"] for m in GM}; print(nm,"(a)",sum(x[1][0]<x[0][0] for x in r.values()),"(b)",sum(x[1][1]<x[0][1] for x in r.values()),"T1w/T2w",r["T1w/T2w"])
E
executed/eichert-2020/.venv/bin/python $TMPDIR/w/h.py
```

```
main (a) 4 (b) 2 T1w/T2w [(np.float64(7.0), np.float64(13.0)), (np.float64(17.0), np.float64(17.0))]
smooth2 (a) 4 (b) 3 T1w/T2w [(np.float64(7.0), np.float64(13.0)), (np.float64(15.0), np.float64(17.0))]
step3 (a) 3 (b) 2 T1w/T2w [(np.float64(7.5), np.float64(13.5)), (np.float64(16.5), np.float64(19.5))]
no operculum (a) 4 (b) 4 T1w/T2w [(np.float64(23.0), np.float64(21.0)), (np.float64(19.0), np.float64(21.0))]
precentral kept (a) 3 (b) 2 T1w/T2w [(np.float64(7.0), np.float64(13.0)), (np.float64(17.0), np.float64(17.0))]
full window (a) 2 (b) 2 T1w/T2w [(np.float64(7.0), np.float64(13.0)), (np.float64(5.0), np.float64(19.0))]
window 80 (a) 1 (b) 2 T1w/T2w [(np.float64(19.0), np.float64(19.0)), (np.float64(19.0), np.float64(21.0))]
zhi 28 (a) 3 (b) 2 T1w/T2w [(np.float64(7.0), np.float64(13.0)), (np.float64(17.0), np.float64(17.0))]
zhi 40 (a) 4 (b) 2 T1w/T2w [(np.float64(7.0), np.float64(13.0)), (np.float64(17.0), np.float64(17.0))]
```

**Agent calls Bash**

```bash
cd $PWD; sed -i '/^for nm,kw in/,$d' $TMPDIR/w/h.py; cat >> $TMPDIR/w/h.py <<'E'
import itertools
R=[]
for win,oper,pre,(st,sm),zhi in itertools.product((100,99,97.5,95,92.5,90,85,80,70),(True,False),(False,True),((2.,1.),(2.,2.),(3.,1.),(1.,2.)),(32,40)):
    r={m:[boundary(m,h,win=win,oper=oper,pre=pre,step=st,smooth=sm,zhi=zhi) for h in "LR"] for m in GM}
    R.append(dict(win=win,oper=oper,pre=pre,st=st,sm=sm,zhi=zhi,a=sum(x[1][0]<x[0][0] for x in r.values()),b=sum(x[1][1]<x[0][1] for x in r.values()),**{f"{m}_{k}":r[m][1][i]-r[m][0][i] for m in GM for i,k in enumerate("ab")}))
R=pd.DataFrame(R); R["out"]=np.where((R.a==5)&(R.b==5),"rep",np.where((R.a>=3)|(R.b>=3),"partial","not"))
print(R.out.value_counts()); print(R.groupby("win").out.value_counts().unstack()); print(R.groupby("oper").out.value_counts().unstack()); print(R.groupby("zhi").out.value_counts().unstack())
print((R.filter(regex="_[ab]$")<0).mean().round(2)); print(R.filter(regex="_[ab]$").median())
E
time executed/eichert-2020/.venv/bin/python $TMPDIR/w/h.py; grep -n -i "boundary" paper/*.txt | grep -o -i ".\{300\}ventral boundary.\{500\}\|.\{400\}further ventrally.\{200\}\|.\{500\}consistently more ventrally.\{200\}" | head; awk '/^# M6/,/^# M7/' claims/eichert-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json,re
p='entries/eichert-2020/larynx.py'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]); t=t.replace(a,b)
sub('''    o=anat(s,_G["m"],_G["b"]); b=_G["b"].get_fdata()>0; o["corr"]=''','''    o=anat(s,_G["m"],_G["b"]); b=_G["b"].get_fdata()>0; k=int(round(apply(np.linalg.inv(_G["b"].affine),np.array([[0,0,36.]]))[0,2])); o["slice"]=o["warped"][:,:,k].astype(np.float32); o["corr"]=''')
sub('''    res["mask"]=mz; res["surf"]=sp; lap("out"); return res''','''    # for the figure that shows the registration: the unwarped axial EPI slice nearest the left dorsal larynx, and the vertices in it
    k=int(round(float(sp["L"][np.argmin(np.linalg.norm(an["surf"]["L"][4]-np.array([-42,-16,38]),axis=1)),0]))); res["slice"]=(U[:,:,k].astype(np.float32),np.vstack([q[np.abs(q[:,0]-k)<.4][:,[2,1]] for q in sp.values()]).astype(np.float32))
    res["mask"]=mz; res["surf"]=sp; lap("out"); return res''')
sub('''def patches(s):
    """mean of each deposited native surface map within the deposited patch of each activation maximum (Methods, Cortical
    Surface Features), and the value at the patch's central vertex (claims file O6)"""''','''SIGMAS=(1.6,1.8,2.0,2.2,2.4,2.6)
def patches(s):
    """mean of each deposited native surface map within the deposited patch of each activation maximum (Methods, Cortical
    Surface Features), and the value at the patch's central vertex (claims file O6). g<sigma> is a variant that is not in the
    paper: the mean weighted by a Gaussian of geodesic distance (sigma in mm) and by vertex area around that vertex, which
    is what reading a map through a smoothed maximum gives (the code reads files named _max_s.txt, whose making it lacks)"""''')
sub('''midthickness.native.surf.gii").darrays[0].data
        for a in gii(f"derivatives/{S}/func''','''midthickness.native.surf.gii"); f=v.darrays[1].data; v=v.darrays[0].data.astype(float); G=graph(v,f); ar=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; ar=np.bincount(f.ravel(),np.repeat(ar,3),len(v))
        for a in gii(f"derivatives/{S}/func''')
sub('''o+=[dict(s=s,h=h,roi=a.meta["Name"],map=m,value=float(x[k].mean()),centre=float(x[k][c]),nvert=int(k.sum())) for m,x in M.items()]''','''g=geo(G,int(np.flatnonzero(k)[c]),limit=14.); q=np.flatnonzero(np.isfinite(g)); W={f"g{w}":ar[q]*np.exp(-g[q]**2/2/w**2) for w in SIGMAS}
            o+=[dict(s=s,h=h,roi=a.meta["Name"],map=m,value=float(x[k].mean()),centre=float(x[k][c]),nvert=int(k.sum()),**{n:float((x[q]*w).sum()/w.sum()) for n,w in W.items()}) for m,x in M.items()]''')
open(p,'w').write(t)

N='entries/eichert-2020/reproduce_eichert_2020.ipynb'; nb=json.load(open(N)); C=nb['cells']; src=lambda i:''.join(C[i]['source'])
orig=[c.get('id') for c in C]
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:60]); put(i,s.replace(a,b))
import uuid
def new(kind,s,tags=None):
    c=dict(cell_type=kind,metadata={"tags":tags} if tags else {},source=s.splitlines(True))
    if kind=='code': c.update(outputs=[],execution_count=None)
    if nb['nbformat_minor']>=5: c['id']=uuid.uuid4().hex[:8]
    return c
ins={}
# clock
rep(7,'''print("\\nBest shift, number of runs:", best.value_counts().to_dict())''','''print("\\nBest shift, number of runs:", best.value_counts().to_dict(), "| within 5 s of 0:", int(best.isin(["-5 s", "+0 s", "+5 s"]).sum()), "of", len(sh)); print("Runs best at +10 s:", {k: sh.loc[k, ["+0 s", "+10 s"]].round(3).tolist() for k in sh.index[best == "+10 s"]})''')
ins[5]=[new('markdown','''Each run and subject can be checked below. The table gives the boundary contrast of every EPI registration, the figure shows the
unwarped EPI with the deposited midthickness surface on it, and the last cell lists the individual maxima more than 10 mm from the
authors' own.'''),
new('code','''bb = pd.Series({k: -r["bbr"][1] for k, r in R.items()}).unstack(); print("Boundary contrast of the EPI registration (white against grey matter, higher is better), by subject:"); print(bb.round(3).T.to_string())
fig, ax = plt.subplots(6, 10, figsize=(20, 13))
for x, (t, s) in zip(ax.ravel(), [(t, s) for t in ("T1w", "ArtVoc", "Factorial") for s in SUBS]):
    im, q = (AN[s]["slice"], None) if t == "T1w" else R[s, t]["slice"]; x.imshow(im.T, origin="lower", cmap="gray", vmin=0, vmax=np.percentile(im, 99.5)); x.set_title(f"sub-{s:02d} {t}", fontsize=8); x.axis("off")
    if q is None: x.contour((template.get_fdata()[:, :, int(round(L.apply(np.linalg.inv(template.affine), np.array([[0, 0, 36.]]))[0, 2]))] > .5*np.percentile(template.get_fdata(), 98)).T, [.5], colors="r", linewidths=.4)
    else: x.plot(q[:, 0], q[:, 1], "r.", ms=.6)
plt.suptitle("Top: T1w warped to MNI at z = 36, with the template's outline. Below: unwarped EPI slice through the left dorsal larynx, with the midthickness surface"); plt.tight_layout(); plt.show()''',['sanity']),
new('code','''q = MAX[(MAX.hrf == "gamma") & (MAX.dist > 10)][["s", "h", "roi", "dist", "z", "z_dep", "thr"]].rename(columns={"dist": "mm from the authors'", "z": "z here", "z_dep": "z at the authors' peak"}); print(f"Individual maxima more than 10 mm from the deposited patch (gamma), {len(q)} of {int(((MAX.hrf == 'gamma') & MAX.dist.notna()).sum())}:"); print(q.sort_values(["roi", "h", "s"]).round(2).to_string(index=False)); print("Of these, below the corrected threshold here:", int((q["z here"] <= q.thr).sum()))''',['sanity'])]
# SMA
rep(60,'S2 = {}','S2 = {}; SMAOK = {}; SIZES = {}')
rep(60,'S2[c, k] = p\n','S2[c, k] = p; SIZES[c, k] = sizes\n')
rep(60,'''for k in SRC:
    print(k, {c: dict(''','''for k in SRC:
    SMAOK[k] = {c: dict(''')
rep(60,'''("vowel", (4, 64)))})''','''("vowel", (4, 64)))}; print(k, SMAOK[k])
print("\\nClusters of the whole deposited map, not masked, that touch the SMA, and the maximum in the left hemisphere (legend of Figure S2):")
sx = L.mni_grid(brain)[sma[inb]][:, 0]
for c, thr in (("vocalization", 2.), ("vowel", 3.5), ("lip", 3.5), ("tongue", 3.5)):
    z = Z[c, "deposited"]; cl = L.clusters(z, thr); print(f"{c:13s}", [dict(voxels=int((cl == i).sum()), in_SMA=int(((cl == i) & sma).sum()), max_z=round(float(z[cl == i].max()), 2), at=L.apply(brain.affine, np.argwhere((cl == i) & sma)[[np.argmax(z[(cl == i) & sma])]])[0].astype(int).tolist()) for i in np.unique(cl[sma]) if i], "| maximum with x < 0:", *[(p.astype(int).tolist(), round(v, 2)) for p, v in [L.peak(z, brain, (sma[inb]) & (G[:, 0] < 0))]], "| with x <= 0:", *[(p.astype(int).tolist(), round(v, 2)) for p, v in [L.peak(z, brain, (sma[inb]) & (G[:, 0] <= 0))]])''')
rep(60,'sx = L.mni_grid(brain)[sma[inb]][:, 0]\n','')
rep(63,'''for k in SRC:
    mid''','''CBOK = {}
for k in SRC:
    mid''')
rep(63,'f = [L.nearest_max(z, brain, np.array(p)) for p in pr]\n','''f = [L.nearest_max(z, brain, np.array(p)) for p in pr]
        CBOK[k, c] = (all(np.linalg.norm(p - q) < 10 and abs(p[2] - q[2]) <= 5 and v > 3.5 for q, (p, v) in zip(pr, f)) and not (f[0][0] == f[1][0]).all(), all(f[1][0][2] < m[0][2] < f[0][0][2] for m in mid.values()))
''')
# count map helper
rep(66,'''separate=bool(cl[a] != cl[b]), sizes=(int((cl == cl[a]).sum()), int((cl == cl[b]).sum())))''','''separate=bool(cl[a] != cl[b]) if n[a] > 4 and n[b] > 4 else None, sizes=tuple(int((cl == cl[i]).sum()) if n[i] > 4 else 0 for i in (a, b)))   # None: a region has no vertex above n = 4''')
# reliability
put(86,src(86)+'''
D = MAX[(MAX.sulcus == "authors' sulcal labels") & (MAX.hrf == "gamma") & MAX.dist.notna()].assign(roi=lambda d: d.roi.str.replace("_", " ")); j = m.merge(D[["s", "h", "roi", "dist", "z", "thr"]], on=["s", "h", "roi"])
print("\\nMedian without the subjects whose task 1 larynx maximum (task 2 for the tongue) lies more than 10 mm from the authors':"); print(j[j.dist <= 10].groupby(["roi", "h"]).d.agg(["median", "size"]).round(1).to_string()); print("and only with maxima above the corrected threshold:"); print(j[j.z > j.thr].groupby(["roi", "h"]).d.agg(["median", "size"]).round(1).to_string())''')
# boundary
rep(92,'def boundary(m, h, step=2., smooth=1.):','def boundary(m, h, step=2., smooth=1., width=95, operculum=True, precentral=False, top=32):')
rep(92,'[2.5, 97.5])','[50 - width/2, 50 + width/2])'); rep(92,'if m != "thickness" or l','if precentral or m != "thickness" or l'); rep(92,'strip + ["Lat-Fis-post", "S-circular-insula-sup"]','strip + (["Lat-Fis-post", "S-circular-insula-sup"] if operculum else [])'); rep(92,'c < 32','c < top')
put(92,src(92)+'''
from itertools import product
g = []
for w, o, pc, (st, sm), tp in product((100, 97.5, 95, 90, 80, 70), (True, False), (False, True), ((2., 1.), (2., 2.), (3., 1.)), (32, 40)):
    q = {m: [boundary(m, h, st, sm, w, o, pc, tp) for h in "LR"] for m in GM}; n = [sum(x[1][i] < x[0][i] for x in q.values()) for i in (0, 1)]; g.append(dict(width=w, operculum=o, precentral=pc, top=tp, a=n[0], b=n[1], outcome="reproduced" if n == [5, 5] else "partially reproduced" if max(n) >= 3 else "not reproduced", **{m: x[1][0] < x[0][0] for m, x in q.items()}))
g = pd.DataFrame(g); print(f"Every combination of the settings chosen here ({len(g)}): outcome by the criterion", g.outcome.value_counts().to_dict()); print(g.groupby("width").outcome.value_counts().unstack(fill_value=0).to_string()); print("by opercular labels used:", g.groupby("operculum").outcome.value_counts().unstack(fill_value=0).to_dict("index")); print("share of combinations with the right boundary lower under (a):", g[list(GM)].mean().round(2).to_dict())
one = g[(g.width != 95) & g.operculum & ~g.precentral & (g.top == 32)].iloc[::3]; print("window width alone changed, 2 mm steps:", {float(r.width): (int(r.a), int(r.b)) for r in one.itertuples()})''')
# microstructure
s=src(98); a,b=s.split('csv_main = ',1); put(98,a.rstrip()+'\n'+'csv_main = '+b.split('\nFULL = ')[0])
b2='FULL = '+b.split('\nFULL = ')[1]
b2=b2.replace('''"variant: sub-19 dropped instead": fit(mpm(values([19])))}''','''"variant: sub-19 dropped instead": fit(mpm(values([19]))), "variant: Gaussian weights": fit(mpm(values(col=BEST)))}''').replace('''"variant: sub-19 dropped instead": fit(mpm(values([19], clean=True)))}''','''"variant: sub-19 dropped instead": fit(mpm(values([19], clean=True))), "variant: Gaussian weights": fit(mpm(values(clean=True, col=BEST)))}''')
assert b2.count('BEST')==2
b2+='''
print("Check of the model on the authors' z-scores: F here, printed F, p with the degrees of freedom here and with the printed ones")
for M, t, F0, d0 in ((FULL, "roi", 60.69, 600), (FULL, "h", 43.54, 600), (FULL, "roi:h", 3.93, 600), (CLEAN, "roi", 73.62, 480), (CLEAN, "h", 20.81, 480), (CLEAN, "roi:h", 2.26, 480)): r = M["authors' z-scores"].anova().loc[t]; print(f"  {'after exclusion ' if d0 == 480 else 'all maxima      '}{t:6s} F {r.F:.2f}, printed {F0}; p {r.p:.3g} at {r['den df']:.0f} df, {L.stats.f.sf(r.F, r['df'], d0):.3g} at {d0} df")'''
ins[98]=[new('markdown','''### Where the values differ from the authors' table

The values read here correlate at 0.99 with the authors' z-scores but do not equal them. The table lists every maximum. The Methods take the
mean "within the area defined by the circular patch"; the code reads files named `_max_s.txt` whose making is not in the repository. If those
hold a smoothed maximum, the value is a weighted mean. That is tested here with Gaussian weights around the centre of each patch.
The width is fitted to the authors' table, so this explains the difference and does not decide a claim.'''),
new('code','''K = ["s", "h", "roi", "map"]; mine = mpm(values()); j = mine.merge(csv_main[K + ["zs"]], on=K, suffixes=("", "_table")); j["diff"] = j.zs_table - j.zs
w = j.pivot_table(index=["s", "h", "roi", "nvert"], columns="map", values=["zs", "zs_table"])[["zs", "zs_table"]]; w["rms"] = np.sqrt((j.assign(q=j["diff"]**2).pivot_table(index=["s", "h", "roi", "nvert"], values="q"))["q"]); w = w.sort_values("rms", ascending=False); print("z-scores here and in the authors' table, by maximum, largest difference first:"); print(w.round(2).to_string()); print("Correlation of the difference with the patch size:", round(float(np.corrcoef(w.index.get_level_values("nvert"), w.rms)[0, 1]), 2))
def match(col): x = mpm(values(col=col)).merge(csv_main[K + ["zs"]], on=K, suffixes=("", "_table")); return {m: np.corrcoef(q.zs, q.zs_table)[0, 1] for m, q in x.groupby("map")}
rows = []
for c in ["value"] + [f"g{q}" for q in L.SIGMAS]:
    r = match(c); f, e = fit(mpm(values(col=c))).anova(), fit(mpm(values(clean=True, col=c))).anova(); rows.append(dict(weights="patch mean (Methods)" if c == "value" else f"Gaussian, sigma {c[1:]} mm", **{f"r {m}": v for m, v in r.items()}, mean_r=np.mean(list(r.values())), F_roi=f.F["roi"], F_h=f.F["h"], F_int=f.F["roi:h"], clean_F_roi=e.F["roi"], clean_F_h=e.F["h"], clean_F_int=e.F["roi:h"], clean_p_int=e.p["roi:h"]))
rows = pd.DataFrame(rows); print("\\nCorrelation with the table, and F values of the model (printed: 60.69, 43.54, 3.93; after exclusion 73.62, 20.81, 2.26 with p = 0.08):"); print(rows.round(4).to_string(index=False)); BEST = f"g{L.SIGMAS[int(rows.mean_r.iloc[1:].values.argmax())]}"; print("Best match:", BEST[1:], "mm, used below as the variant 'Gaussian weights'")''',['sanity']),
new('code',b2)]
# interaction influence
put(127,src(127)+'''
x = mpm(values(clean=True)); u = x[["s", "h", "roi"]].drop_duplicates().values; key = list(map(tuple, x[["s", "h", "roi"]].values)); lo = pd.Series({tuple(t): fit(x[[k != tuple(t) for k in key]]).anova().p["roi:h"] for t in u}).sort_values(); print(f"\\nLeaving out one maximum at a time ({len(lo)}): p {lo.iloc[0]:.4f} to {lo.iloc[-1]:.4f}, 0.05 or more in {int((lo >= .05).sum())}: {[(k, round(v, 3)) for k, v in lo[lo >= .05].items()]}")
y = x.merge(csv_clean[K + ["zs"]], on=K, suffixes=("", "_t")); d = y.assign(q=(y.zs - y.zs_t)**2).groupby(["s", "h", "roi"]).q.mean().sort_values(ascending=False); print("p when the maxima that differ most take the authors' values:", {n: round(float(fit(y.assign(zs=np.where([tuple(t) in set(d.index[:n]) for t in y[["s", "h", "roi"]].values], y.zs_t, y.zs))).anova().p["roi:h"]), 4) for n in (0, 1, 3, 5, 10, 20, 40, len(d))}); print("Same maxima kept as in the authors' table:", set(map(tuple, u)) == set(map(tuple, csv_clean[["s", "h", "roi"]].values)))''')
rep(133,'''"variant: sub-19 dropped instead": lda(values([19], clean=True))}''','''"variant: sub-19 dropped instead": lda(values([19], clean=True)), "variant: Gaussian weights": lda(values(clean=True, col=BEST))}''')
# outcomes by source
ins[137]=[new('markdown','''## What each source and reading would give

The deposited maps are the authors' own output, so agreement with them shows that the paper matches its files. It does not show that the raw data lead
there. This table applies each criterion to the deposited maps and to the re-analysis from the raw BOLD alone, under both readings of O2 where
peaks are searched ((a) the highest voxel of the strip, (b) the local maximum nearest the printed coordinate, which favours a match).'''),
new('code','''def grade(full, part): return "reproduced" if full else "partial" if part else "not"
def sub_(t, k, rd): return t[(t["map"] == k) & (t.reading == rd)].set_index("peak")
ART = peaks("articulation", two([-50, -12, 32], [54, -2, 32])); OUTC = {}
for k in SRC:
    for rd in "ab":
        o = {}; v = sub_(VOC, k, rd); q = {h: ((v.z[[f"{h} dorsal", f"{h} ventral"]] > 3.5).all(), v.found[f"{h} ventral"][1] > v.found[f"{h} dorsal"][1], v.cluster[f"{h} dorsal"] != v.cluster[f"{h} ventral"]) for h in "LR"}
        o["fig2a-vocalization-two-regions"] = grade(all(all(x) for x in q.values()), all(x[0] for x in q.values()) or any(all(x) for x in q.values()))
        for n, t in (("tables1-vocalization-peaks", v), ("tables1-vowel-peaks", sub_(VOW, k, rd))): o[n] = grade(t.within.all(), t.within.sum() >= 2 or (t.dist < 10).all())
        t = LT[(LT["map"] == k) & (LT.reading == rd)]; o["tables1-lip-tongue-peaks"] = grade(t.within.all(), t.within.sum() >= 2 or (t.dist < 10).all()); z = {(c, h): t[(t.contrast == c) & (t.peak == h)].iloc[0] for c in ("lip", "tongue") for h in "LR"}; q = [z["tongue", h].z > 3.5 and z["lip", h].z > 3.5 and z["tongue", h].found[2] < z["lip", h].found[2] for h in "LR"]; o["fig3a-lip-tongue-somatotopy"] = grade(all(q), any(q))
        t = sub_(ART, k, rd); o["fig2a-articulation-midportion"] = grade(t.within.all(), ((t.z > 3.5) & (t.dist < 10)).all() or t.within.any())
        v = sub_(VOW, k, rd); o["fig3a-vowel-connected"] = grade(any(v.cluster[f"{h} dorsal"] == v.cluster[f"{h} ventral"] > 0 for h in "LR"), False); OUTC[k, rd] = o
    o = {}; s = [inside(Z["vocalization", k], STG, h) > 0 for h in "LR"]; o["fig2a-vocalization-auditory"] = grade(all(s), any(s)); X, Y = Z["tongue", k][inb], Z["articulation", k][inb]; sh, mx = [], []
    for h in "LR": r = L.region(A, L.STRIP, h); i = np.flatnonzero(r); sh.append(((X > 3.5) & (Y > 3.5) & r).any()); mx.append(Y[i[np.argmax(X[i])]] > 3.5 and X[i[np.argmax(Y[i])]] > 3.5)
    o["fig3a-tongue-overlaps-articulation"] = grade(all(sh) and all(mx), all(sh)); z = Z["vowel", k]; g_ = {h: (inside(z, ["S-central"], h, 30, 50) > 0, inside(z, ["G-precentral"], h, 30, 50) > 0, inside(z, ["G-precentral", "G-and-S-subcentral"], h, -99, 29) > 0, inside(z, STG, h) > 0) for h in "LR"}; o["fig3a-vowel-regions"] = grade(all(all(x) for x in g_.values()), all((x[0] or x[1]) and x[2] for x in g_.values()))
    n = {c: max(top(cmap(c, h, k), h, CS[h])[0] for h in "LR") for c in ("articulation", "tongue", "lip")}; o["fig2b-articulation-overlap"] = grade(abs(n["articulation"] - 19) <= 2, False); t = (abs(n["tongue"] - 20) <= 2, abs(n["lip"] - 15) <= 2); o["fig3b-tongue-lip-overlap"] = grade(all(t) and n["tongue"] > n["lip"], any(t))
    f = {c: {h: regions_of(c, h, k) for h in "LR"} for c in ("vocalization", "vowel")}; ok = {c: all(x["both"] and x["separate"] for x in f[c].values()) for c in f}; ar = AREA[AREA.hrf == ("gamma" if k == "deposited" else k)].groupby(["h", "contrast"]).mm2.median().unstack(); less = all(top(cmap("vocalization", h, k), h, ST[h])[0] < top(cmap("articulation", h, k), h, ST[h])[0] for h in "LR") and bool((ar.vocalization < ar.articulation).all()); o["fig2b-vocalization-count-map"] = grade(ok["vocalization"] and less, less)
    d = f["vowel"]["R"]["dorsal"]; best = max(x[y] for x in f["vowel"].values() for y in ("dorsal", "ventral")); o["fig3b-vowel-count-map"] = grade(ok["vowel"] and d == best and abs(d - 11) <= 2, ok["vowel"])
    s = SMAOK[k]; order = all(x["anterior_and_dorsal_to_lip_and_tongue"] for x in s.values()); o["figs2-sma-larynx"] = grade(order and all(x["y_and_z_within"] for x in s.values()) and all(len(SIZES[c, k]) == 1 for c in ("vocalization", "vowel")), order); o["figs2-cerebellum-larynx (b)"] = grade(all(CBOK[k, c][0] and CBOK[k, c][1] for c in ("vocalization", "vowel")), all(CBOK[k, c][0] for c in ("vocalization", "vowel")))
    OUTC[k, "a"].update(o); OUTC[k, "b"].update(o)
OUTC = pd.DataFrame(OUTC); print(OUTC.to_string()); print("\\nClaims whose outcome on the raw BOLD is never as good as on the deposited map, reading by reading:"); rank = OUTC.replace({"reproduced": 2, "partial": 1, "not": 0}).astype(int)
for rd in "ab": print(f"  ({rd})", {k: list(rank.index[rank[k, rd] < rank["deposited", rd]]) for k in ("gamma", "dgamma")})''',['sanity'])]
out=[]
for i,c in enumerate(C): out.append(c); out+=ins.get(i,[])
nb['cells']=out; json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
E
head -c 300 entries/eichert-2020/reproduce_eichert_2020.ipynb; git diff --stat; python $TMPDIR/w/edit.py && git diff --stat
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Eichert et al. (2020) from OpenNeuro ds002634\n",
    "\n",
    "**Paper.** Eichert N, Papp D, Mars RB, Watkins KE (2020). Mapping Human Laryngeal Motor Cortex during Vocalization.\n", entries/eichert-2020/larynx.py                    |  14 +-
 entries/eichert-2020/reproduce_eichert_2020.ipynb | 185 +++++++++++++++++++---
 2 files changed, 177 insertions(+), 22 deletions(-)
```

**Agent**

Now a quick dev run of every cell. It processes 2 subjects for real, copies them to stand in for all 20, and caches the slow stage so I can fix errors quickly.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev.py <<'E'
import sys,os,json,pickle,time,traceback
sys.path.insert(0,'entries/eichert-2020'); os.environ["MPLBACKEND"]="Agg"
import larynx as L, pandas as pd
T=os.environ["TMPDIR"]+"/w/"
def main():
    P=T+"dev.pkl"; t=time.time()
    if not os.path.exists(P):
        m,b=L.template(); an,r=L.pool_all([1,6],m,b); A=L.atlas(b); ind=L.pool_individual(an,r,A,workers=2); pickle.dump((an,r,ind),open(P,"wb"))
    an,r,ind=pickle.load(open(P,"rb")); print("prep",time.time()-t,flush=True)
    pick=lambda s:6 if s==6 or s%2==0 else 1
    AN={s:an[pick(s)] for s in range(1,21)}; R={(s,k):r[pick(s),k] for s in range(1,21) for k in ("ArtVoc","Factorial")}
    IND=[pd.concat([d[d.s==pick(s)].assign(s=s) for s in range(1,21)],ignore_index=True) for d in ind[:3]]+[{k:v*10 for k,v in ind[3].items()}]
    L.pool_all=lambda *a,**k:(AN,R); L.pool_individual=lambda *a,**k:IND
    g={"__name__":"nb"}; nb=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb'))
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; nf=[0]
    def show(): nf[0]+=1; plt.savefig(T+f"fig{nf[0]}.png",dpi=60); plt.close()
    plt.show=show
    for i,c in enumerate(nb["cells"]):
        if c["cell_type"]!="code": continue
        t=time.time(); print(f"\n=== {i} {c['metadata'].get('tags','')}",flush=True)
        try: exec(compile(''.join(c["source"]),f"cell{i}","exec"),g)
        except Exception: print("ERROR",i); traceback.print_exc(file=sys.stdout)
        print(f"[{time.time()-t:.1f} s]",flush=True)
if __name__=="__main__": main()
E
time executed/eichert-2020/.venv/bin/python $TMPDIR/w/dev.py > $TMPDIR/w/dev.txt 2>&1; grep -n "ERROR\|Error" $TMPDIR/w/dev.txt; grep "^\[" $TMPDIR/w/dev.txt | sort -t[ -k2 -n -r | head -5
```

```
real	5m26.075s
user	9m16.671s
sys	0m37.080s
716:ERROR 83
722:IndexError: boolean index did not match indexed array along axis 0; size of axis is 138923 but size of corresponding boolean axis is 162407
[44.3 s]
[31.2 s]
[28.6 s]
[18.5 s]
[9.4 s]
```

**Agent**

The one error comes from the stand-in subjects: another subject's surface is used in the peak-spread cell, which I didn't change. Checking the new outputs and the figure:

**Agent calls Bash**

```bash
python - <<'E'
import os,re
t=open(os.environ["TMPDIR"]+"/w/dev.txt").read(); b=re.split(r"\n(?==== )",t)
for x in b:
    n=x.split()[1] if x.startswith("===") else ""
    tm=re.findall(r"\[([\d.]+) s\]",x)
    if tm and float(tm[-1])>8: print("SLOW",x[:70].strip(),tm[-1])
def show(k,a=0,z=7000):
    for x in b:
        if k in x[:90]: print(x[a:z]); print("-----")
for x in b:
    h=x.split("\n")[0]
    if "Boundary contrast" in x or "more than 10 mm from the deposited" in x: print(x[:1500])
show("figs2-sma",1300,6000); show("boundary-more",1200,5000); show("clean-no-interaction"); show("reliability",1500,4000)
for x in b:
    if "largest difference first" in x: print(x[:1800],"\n....\n",x[-3500:])
    if "Check of the model" in x or "whose outcome on the raw" in x: print(x[:5000])
E
```

```
SLOW === 2 
46 s
[44.3 s] 44.3
SLOW === 4 ['sanity']
Files per subject-level kind:
sub-XX.H.MT.native.func 9.4
SLOW === 14 ['finding-breathing-pickle']
Segments and conditions in the bre 28.6
SLOW === 17 ['finding-mpm-subject']
Columns of mpm_ROIs_zvals.csv: ['hemi', 31.2
SLOW === 133 ['claim:clean-no-interaction'] 18.5
=== 7 ['sanity']
Boundary contrast of the EPI registration (white against grey matter, higher is better), by subject:
              1      2      3      4      5      6      7      8      9      10     11     12     13     14     15     16     17     18     19     20
ArtVoc     0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182  0.267  0.182
Factorial  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178  0.258  0.178
[1.8 s]

=== 8 ['sanity']
Individual maxima more than 10 mm from the deposited patch (gamma), 10 of 160:
[... 186 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
import json
N='entries/eichert-2020/reproduce_eichert_2020.ipynb'; nb=json.load(open(N)); n=0
for c in nb['cells']:
    s=''.join(c['source']); a='''x.contour((template.get_fdata()[:, :, int(round(L.apply(np.linalg.inv(template.affine), np.array([[0, 0, 36.]]))[0, 2]))] > .5*np.percentile(template.get_fdata(), 98)).T, [.5], colors="r", linewidths=.4)'''
    if a in s:
        n+=1; s=s.replace(a,'x.contour((ref > np.percentile(ref[ref > 0], 50)).T, [.5], colors="r", linewidths=.4)').replace('fig, ax = plt.subplots(6, 10','ref = (template.get_fdata()*inb)[:, :, int(round(L.apply(np.linalg.inv(template.affine), np.array([[0, 0, 36.]]))[0, 2]))]; fig, ax = plt.subplots(6, 10').replace("with the template's outline","with the template's white matter outlined"); c['source']=s.splitlines(True)
assert n==1; json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
E
date -u; python tools/entry.py check entries/eichert-2020; cp -r executed/eichert-2020/reproduce_eichert_2020.ipynb $TMPDIR/w/old.ipynb
time python tools/entry.py all entries/eichert-2020 2>&1 | tail -15; date -u
```

```
Thu Dec 31 23:48:35 UTC 2026
0 error(s)
Installed kernelspec registry-eichert-2020 in executed/eichert-2020/.venv/share/jupyter/kernels/registry-eichert-2020
0 error(s)
pass  reproduce_eichert_2020.ipynb  (1562 s)

real	26m15.618s
user	88m26.943s
sys	3m55.053s
Fri Jan  1 00:15:01 UTC 2027
```

**Agent**

The full run passes in 26 minutes. I'll diff its outputs against the verified run and read the new ones.

**Agent calls Bash**

```bash
python - <<'E'
import json,os,difflib,base64
def outs(p):
    n=json.load(open(p)); d={}
    for i,c in enumerate(n['cells']):
        if c['cell_type']=='code':
            d[c['id']]=(i,c['metadata'].get('tags',''),''.join(''.join(x.get('text',[])) for x in c['outputs'] if 'text' in x),c)
    return d
T=os.environ["TMPDIR"]+"/w/"; a=outs(T+"old.ipynb"); b=outs("executed/eichert-2020/reproduce_eichert_2020.ipynb")
for k,(i,t,o,c) in b.items():
    if k in a:
        d=[l[:260] for l in difflib.unified_diff(a[k][2].splitlines(),o.splitlines(),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
        if d: print("##",i,t); print("\n".join(d[:45]))
    else:
        print("## NEW",i,t); print(o[:4500])
        for x in c['outputs']:
            if 'data' in x and 'image/png' in x['data']: open(T+"reg.png","wb").write(base64.b64decode(x['data']['image/png']))
E
```

```
## 1 
-anatomy of 20 subjects: 671 s
-40 runs: 1731 s
-memory of this process 2.87 GB, 1736 s
+anatomy of 20 subjects: 524 s
+40 runs: 1330 s
+memory of this process 2.88 GB, 1332 s
## 2 
-1876 s
+1433 s
## 4 ['sanity']
-   6    ArtVoc    480.0  574        12      2.30     1.24     6.14 5290.06         5.02      True
+   6    ArtVoc    480.0  574        12      2.30     1.24     6.14 5290.07         5.02      True
-  12    ArtVoc    480.0  586         0      0.57     0.75     5.97 6174.97         5.06      True
+  12    ArtVoc    480.0  586         0      0.57     0.75     5.97 6174.95         5.06      True
-  14    ArtVoc    480.0  575        11      0.61     0.62     5.89 7144.00         5.09      True
+  14    ArtVoc    480.0  575        11      0.61     0.62     5.89 7143.92         5.09      True
-  18    ArtVoc    480.0  586         0      1.77     1.78     6.31 6505.65         5.07      True
+  18    ArtVoc    480.0  586         0      1.77     1.78     6.31 6505.50         5.07      True
## 5 ['sanity']
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/eichert-2020/larynx.py'; t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
sub('''def process_run(s,task''','''def fit_diff(Y,ev,conds,H,shift):
    """the same check on the differences between conditions: 99th percentile of the variance explained by the four conditions
    beyond one regressor for all blocks. Breathing and its slow vascular response repeat with every block and cannot drive it"""
    e=ev.copy(); e["onset"]=e.onset+shift; T=len(Y); n=int(round(T*TR)); e=e[(e.onset>=0)&(e.onset+e.duration<=n)]; X,_=design(e,conds,T,"gamma",False); X=H@(X-X.mean(0)); X=X-X.mean(0); y=Y[:,::7]; a=X.sum(1,keepdims=True); a/=np.linalg.norm(a); y=y-a@(a.T@y); D=X[:,:3]-a@(a.T@X[:,:3]); Q,_=np.linalg.qr(D); return float(np.percentile(((Q.T@y)**2).sum(0)/np.maximum((y**2).sum(0),1e-9),99))
def process_run(s,task''')
sub('''for x in (-20,-10,-5,0,5,10)},"order"''','''for x in SHIFTS},"shift_diff":{x:fit_diff(Y,ev,CON[task][0],H,x) for x in SHIFTS},"order"''')
sub('''def fit_r2(''','''SHIFTS=(-20,-10,-5,0,5,10)
def fit_r2(''')
open(p,'w').write(t)
E
cat > $TMPDIR/w/clk.py <<'E'
import sys; sys.path.insert(0,'entries/eichert-2020')
import larynx as L, numpy as np
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
def go(s):
    g=L._G; an=L._anat(s)[1]; r=L.process_run(s,"Factorial",an,L.mni_grid(g["b"])[:5000],kinds=()); return s,r["shift"],r["shift_diff"]
if __name__=="__main__":
    m,b=L.template(); L.files()
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn"),initializer=L._init,initargs=(m,b,dict(L._F))) as ex:
        for s,a,d in ex.map(go,(3,14,18,7)): print(s,{k:round(v,3) for k,v in a.items()},"\n   diff",{k:round(v,3) for k,v in d.items()},flush=True)
E
time executed/eichert-2020/.venv/bin/python $TMPDIR/w/clk.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg.png"
}
```

```
3 {-20: 0.522, -10: 0.305, -5: 0.315, 0: 0.294, 5: 0.418, 10: 0.553} 
   diff {-20: 0.054, -10: 0.093, -5: 0.145, 0: 0.161, 5: 0.133, 10: 0.134}
14 {-20: 0.202, -10: 0.255, -5: 0.285, 0: 0.297, 5: 0.269, 10: 0.383} 
   diff {-20: 0.187, -10: 0.244, -5: 0.269, 0: 0.218, 5: 0.268, 10: 0.367}
18 {-20: 0.187, -10: 0.231, -5: 0.265, 0: 0.241, 5: 0.271, 10: 0.278} 
   diff {-20: 0.137, -10: 0.213, -5: 0.233, 0: 0.213, 5: 0.203, 10: 0.238}
7 {-20: 0.217, -10: 0.155, -5: 0.279, 0: 0.443, 5: 0.241, 10: 0.23} 
   diff {-20: 0.073, -10: 0.15, -5: 0.258, 0: 0.351, 5: 0.225, 10: 0.13}

real	3m2.178s
user	11m8.403s
sys	0m7.999s
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/prose.py <<'E'
import json,re,textwrap,yaml,uuid,copy
N='entries/eichert-2020/reproduce_eichert_2020.ipynb'; nb=json.load(open(N)); C=nb['cells']; src=lambda c:''.join(c['source'])
def put(c,s): c['source']=s.splitlines(True)
def find(k): r=[c for c in C if k in src(c)]; assert len(r)==1,(len(r),k[:60]); return r[0]
def rep(k,a,b): c=find(k); s=src(c); assert s.count(a)==1,(s.count(a),a[:60]); put(c,s.replace(a,b))
# code: clock on condition differences, label
rep('sh = pd.DataFrame({k: r["shift"]','print("README:", [l','''sd = pd.DataFrame({k: r["shift_diff"] for k, r in R.items()}).T; sd.columns = sh.columns; bd = sd.idxmax(axis=1); near0 = ["-5 s", "+0 s", "+5 s"]; print("\\nThe same for the differences between conditions only (variance beyond one regressor for all blocks):"); print(sd.groupby(level=1).mean().round(3).to_string()); print("Best shift, number of runs:", bd.value_counts().to_dict(), "| within 5 s of 0:", int(bd.isin(near0).sum()), "of", len(sd), "| 0 s above -20 s:", int((sd["+0 s"] > sd["-20 s"]).sum()), "of", len(sd))
bad = sorted(set(sh.index[~best.isin(near0)]) | set(sd.index[~bd.isin(near0)])); print("Runs whose best shift is more than 5 s from 0 in either check:"); print(pd.concat({"all": sh.loc[bad], "differences": sd.loc[bad]}, axis=1).round(3).to_string())
print("README:", [l''')
c=find('sh = pd.DataFrame({k: r["shift"]'); i=C.index(c)
C.insert(i+1,dict(cell_type='markdown',id=uuid.uuid4().hex[:8],metadata={},source='''The number of volumes and the README fix the origin for every run: the last event ends 25 volumes before the end of the file. The fit is a
weaker check. It has steps of 5 s, and a slow vascular response to instructed breathing repeats with every block, so the variance of all blocks can
peak at another shift. The differences between conditions are free of that. For a run listed in the last table under "differences" the fit
does not establish the clock by itself, and it rests on the volume count and the README.'''.splitlines(True)))
rep('def grade(full','whose outcome on the raw BOLD is never as good as on the deposited map, reading by reading:','whose outcome is worse on the raw BOLD than on the deposited map, by reading:')
# header
rep('**How claims are judged.**','`larynx.py` says where each parameter comes from.','''`larynx.py` says where each parameter comes from.
Agreement with a deposited map shows that the paper matches its own files, not that the raw data lead to the finding by themselves. Each conclusion
therefore says what the re-analysis gives, and a table before the summary applies every criterion to each source and reading.''')
ASS_B=" The outcome rests on an assumption: that a printed maximum is the local maximum nearest the printed coordinate (reading O2 b), because the paper reports a dorsal and a ventral peak within one strip and does not say how it bounded the search. This reading starts from the printed value and so favours a match."
RES={
"fig2a-vocalization-two-regions":("reproduced","In the authors' map both hemispheres have a suprathreshold dorsal peak (z 4.14 left, 3.89 right) and a more anterior ventral peak (4.86 and 4.58) in different clusters, with the peaks nearest the printed coordinates (reading b). With the highest voxel of the strip (reading a) the claim would be partially reproduced, as the right dorsal maximum is on the precentral gyrus at (54, 8, 48) and the ventral one is not anterior to it. From the raw BOLD alone, the gamma response gives the same two outcomes, and the double gamma gives partially reproduced under both readings, because the left peaks join.",ASS_B),
"tables1-vocalization-peaks":("reproduced","Under reading (b) the maxima are at (-40, -14, 38), (42, -12, 38), (-58, -2, 18) and (58, -4, 16), all within 5 mm on every axis, and all four are within tolerance in both re-analyses from the raw BOLD too. Under reading (a), the highest voxel of the strip, 3 of 4 match in the authors' map and 2 of 4 in each re-analysis, which would be partially reproduced. Limiting the dorsal search to the central sulcus, where the Results place the region, gives 4 of 4 in the authors' map, but in the re-analyses the right dorsal maximum is then 7 mm off.",ASS_B),
"fig2a-vocalization-auditory":("reproduced","The superior temporal gyrus holds 589 voxels above z 3.5 on the left and 958 on the right (highest z 5.68 and 6.81). The raw BOLD alone gives the same outcome, with about 620 and 750 voxels (gamma) and 690 and 810 (double gamma).",""),
"fig2a-articulation-midportion":("reproduced","The maxima of the authors' map are at (-50, -12, 32) and (54, -2, 32), z 6.45 and 6.83, exactly as printed, under both readings. The raw BOLD alone gives the same outcome, with maxima within 5 mm on every axis under both readings and responses.",""),
"fig2b-articulation-overlap":("reproduced","The highest count in the central sulcus is 19 subjects, on the left at (-50, -12, 28); the right reaches 16. The raw BOLD alone gives the same outcome, 19 and 15 with either response function.",""),
"fig2b-vocalization-count-map":("reproduced","In both hemispheres the deposited count map has a dorsal and a ventral cluster above n = 4 that do not touch (maxima 9 and 8 left, 10 and 10 right). The vocalization maximum is 9 and 10 against 19 and 16 for articulation. The median activated area, from the raw BOLD, is 134 against 610 mm2 on the left and 145 against 477 mm2 on the right; it is smaller for vocalization in 17 and 15 of 20 subjects. The raw BOLD alone gives the same outcome with either response function.",""),
"fig3a-lip-tongue-somatotopy":("reproduced","The tongue maximum is lower than the lip maximum in both hemispheres (z 28 against 40 left, 30 against 36 right), under both readings. The raw BOLD alone gives the same outcome in every case.",""),
"tables1-lip-tongue-peaks":("reproduced","The maxima are at (-46, -12, 40) and (50, -8, 36) for the lips and (-50, -10, 28) and (56, -4, 30) for the tongue, all within tolerance under both readings. From the raw BOLD alone the outcome is the same except with the gamma response and the highest voxel of the strip (reading a), where the left tongue maximum is 6 mm too high and 3 of 4 match, which would be partially reproduced.",""),
"fig3a-tongue-overlaps-articulation":("reproduced","In the strip the two maps share 1291 voxels on the left and 1013 on the right (Dice 0.74 and 0.73), and each maximum is suprathreshold in the other map (z 5.34 to 6.55). The raw BOLD alone gives the same outcome.",""),
"fig3a-vowel-regions":("reproduced","In both hemispheres vowel production has voxels above z 3.5 in the dorsal central sulcus (139 left, 41 right), the dorsal precentral gyrus (36, 87), the ventral precentral or subcentral gyrus (65, 139) and the superior temporal gyrus (699, 764). The raw BOLD alone gives the same outcome with either response function.",""),
"fig3a-vowel-connected":("reproduced","In the authors' map the dorsal and ventral vowel peaks are in one cluster in both hemispheres (reading a of the criterion, so b as well), whichever way the peaks are found, and the ventral central sulcus holds 130 and 67 voxels above z 3.5. The raw BOLD alone gives the same outcome, except with the double gamma response and the highest voxel of the strip, where the peaks are in different clusters in both hemispheres and the claim would not be reproduced.",""),
"tables1-vowel-peaks":("partially reproduced","Under reading (b) three of four maxima are within tolerance. The nearest local maximum on the left ventral side is at (-52, -6, 26), 9.4 mm from the printed (-58, -2, 20), where the authors' own map has z 4.74 and no maximum. Under reading (a), the highest voxel of the strip, only the left dorsal maximum matches and three of four are within 10 mm, which would be not reproduced. From the raw BOLD alone, reading (b) gives 4 of 4 with the gamma response and 3 of 4 with the double gamma, and reading (a) 1 of 4 with each.",ASS_B),
"fig3b-tongue-lip-overlap":("reproduced","The tongue map reaches 20 subjects in both hemispheres and the lip map 15 on the right and 14 on the left. The raw BOLD alone gives the same outcome, 19 and 15 with the gamma response and 18 and 13 with the double gamma.",""),
"fig3b-vowel-count-map":("reproduced","In the authors' count map the dorsal and ventral clusters are present and separate in both hemispheres, and the maximum over the strip is 10 subjects (paper 11), in the right dorsal region at (55, -4, 44). The left reaches 9. The raw BOLD alone does not support this as well. With the gamma response the clusters are separate, but the maximum is 9 on the left ventral side and the right dorsal region reaches 7, which would be partially reproduced. With the double gamma the right ventral region has no vertex above n = 4, which would be not reproduced. The outcome therefore shows that the paper matches its own count map.",""),
"figs1-breathing-dorsal-gyral":("partially reproduced","By subject counts (reading b) both contrasts activate the right dorsal precentral gyrus, with either response function. Breathing only reaches 8 or 9 subjects and covert speech 8 or 5. The breathing maximum is not within 5 mm of (55, 0, 43); it lies at about (46, 4, 50), with the ties settled by the group z. In the group map (reading a) breathing stays below z 3.5. Its maximum is z 2.6 at (50, 0, 44), within tolerance, with the gamma response, and z 3.49 at (48, 0, 44), 7 mm off on x, with the double gamma. The second value is too close to 3.5 to call the region inactive, but its place is outside the tolerance, so passing the threshold would not change the outcome. Covert speech passes 3.5 (z 4.47 and 4.63).",""),
"figs1-vowel-gyral-is-breathing":("not reproduced","The gyral activity does not go away when vowel production is compared with breathing only. In the group maps it is higher then than against rest (z 4.49 against 3.82 with the gamma response, 4.33 against 3.81 with the double gamma), the authors' deposited map has z 4.60 there, and their count map reaches 10 subjects on the gyrus and 9 in the sulcus. In the counts from the raw BOLD the gyrus reaches 7 subjects in both contrasts, over fewer vertices against breathing only (31 against 42). With the double gamma the count falls from 7 to 5 and the extent from 24 to 5 vertices, still above threshold, which would make the claim partially reproduced by the counts. The criterion does not say how to combine the two readings or whether weaker means height or extent. A sulcal count maximum within tolerance is there, at (45, -11, 40). This agrees with the paper's own Results and Table S1, which report the gyral peak for this contrast, and not with its Discussion."," The outcome rests on an assumption: FEAT's default gamma response with temporal derivative, the default of the software the paper names, and the height of the activity as its strength; the two responses fit the authors' deposited maps equally well (r 0.89 to 0.94 for both)."),
"figs2-sma-larynx":("partially reproduced","Both maxima are within tolerance, (2, 6, 66) for vocalization and (0, 4, 64) for the vowel, and both are anterior and dorsal to the lip (-4, -2, 58) and tongue (-6, 0, 54) maxima. Vocalization has one cluster at z > 2. The vowel has one of 113 voxels and a second of a single voxel at (-6, -6, 68), z 3.54. That voxel is a cluster of its own in the whole map as well, so it is not made by cutting the map at the edge of the label, and the criterion's single cluster fails by one voxel. From the raw BOLD alone the gamma response meets the criterion in full, and the double gamma puts the vowel maximum 6 mm too high, which is partially reproduced. The legend of Figure S2 gives maxima in the left hemisphere. At or left of the midline the vocalization maximum is at (0, 6, 64), z 2.48, also within tolerance; strictly left of it nothing passes z 2.",""),
"figs2-cerebellum-larynx":("reproduced","In the authors' maps both contrasts have local maxima exactly at the four printed places, all in left lobule VI, and the lip and tongue maxima (z -20) lie between them. The two maxima are in one cluster in every case, so the claim holds under reading (b) and not (a). The raw BOLD alone gives partially reproduced with either response function. All four maxima are within tolerance, but the lip or tongue maximum does not lie between them, by 2 mm or less."," The outcome rests on an assumption: that two representations means two local maxima in one cluster (reading b), because the authors' own maps have one cluster at the paper's threshold, so separate clusters cannot be what was meant."),
"fig4a-ventral-larynx-variable":("partially reproduced","By geodesic distance to the most central subject the left ventral larynx has the largest spread, 14.1 mm, before the left lip at 13.0 mm. This uses the authors' distances in the FreeSurfer registration. By distance to the centroid in MNI space the left hand is a little larger (7.90 against 7.84 mm). On the right the lip has the largest geodesic spread, 11.4 against 10.6 mm. The criterion asks for a central vertex on an average midthickness surface. The peaks can only be carried there through MNI space, and then the left hand is largest (11.2 mm) and the left ventral larynx third (9.6 mm). The outcome would still be partially reproduced, as the ventral larynx has the largest spread on the right by distance in MNI space.",""),
"maxima-below-threshold":("reproduced","The larynx maximum is below the corrected threshold in 6 and 4 subjects dorsally (left, right) and 5 and 3 ventrally, against 6, 5, 5 and 4 in the paper. With the double gamma the counts are 8, 5, 6 and 3, also within tolerance. These use the authors' own sulcal labels. With the Destrieux central sulcus the Methods name the counts are 7, 4, 5 and 3, and 8, 5, 6 and 3, which gives the same outcome. No lip or tongue maximum is below threshold with the gamma response; with the double gamma 2 right lip and 1 right tongue maxima are. The hand is not tested, as its task is not deposited.",""),
"reliability-across-tasks":("partially reproduced","Three of six medians are below 10 mm, dorsal larynx right 5.1, tongue left 8.5 and right 6.7. Dorsal larynx left is 17.6, ventral larynx left 12.0 and right 10.2 mm. The number is also three with the double gamma, and four (gamma) or three with the Destrieux sulcus the Methods name. Displaced maxima drive the two ventral medians. They fall to 7.7 and 5.5 mm without the subjects whose maximum here is more than 10 mm from the authors', and to 8.7 and 7.2 mm with only the maxima above the corrected threshold. The left dorsal larynx stays above 10 mm in both checks (17.7 and 14.7 mm), so the outcome would be partially reproduced in each.",""),
"fig4c-boundary-more-ventral-right":("partially reproduced","By the steepest gradient the right boundary is lower in 4 of 5 maps (MT 23 against 25 mm, R1 21 against 27, R2* 9 against 17, thickness 21 against 29) and higher in T1w/T2w (17 against 7 mm). By the half-way value it is lower in 2 of 5. The outcome depends on settings chosen here. Of 144 combinations of window width, labels, step, smoothing and upper limit, 99 give partially reproduced and 45 not reproduced, and none reproduced. With the window widened from the central 95% of the subcentral label to 97.5% or all of it, and nothing else changed, only 2 of 5 maps agree under each reading. Only R1 has the right boundary lower under (a) in every combination."," The outcome rests on an assumption: that the boundary is read from a profile over the central 95% of the subcentral region's extent, with the opercular cortex below it and, for thickness, without the precentral gyrus, because the paper places it by eye."),
"fig5a-dorsal-larynx-like-articulators":("not reproduced","The dorsal larynx is higher than the lip, by 0.36 z with adjusted p = 0.0006. The dorsal larynx and tongue (p = 0.46) and the lip and tongue (p = 0.07) do not differ. The authors' own deposited z-scores give the same, 0.34 z with p = 0.0008, so the difference is not due to this entry's values. Every variant has the dorsal larynx above the lip (p 0.0006 to 0.0031).",""),
"clean-no-interaction":("not reproduced","The interaction is still significant with the values the Methods describe, the mean of each deposited map in the deposited patch, F = 3.21, p = 0.023 (paper F = 2.26, p = 0.08). The result depends on the source of the values. The authors' own z-scores give F = 2.23, p = 0.083, as printed, and the value at the central vertex of each patch gives p = 0.063. The cause of the difference was traced. The same maxima are kept in both, and the one missing row does not matter. Weighting each map by a Gaussian around the centre of the patch, which is what a smoothed maximum does, raises the correlation with the authors' table from 0.993 to 0.998 at a sigma of 2.2 mm, and the interaction then has p = 0.067. At 2.4 mm the F values are close to all six the paper prints. So the printed result was probably made with weighted values and not with the plain mean in the patch. The width was fitted to the authors' table, so it does not decide the outcome. No few maxima drive the result: leaving out one at a time gives p 0.008 to 0.064, 0.05 or more in 2 of 128, and giving the 10 maxima that differ most the authors' values gives p = 0.067. The interaction is weaker than before exclusion in both sources.",""),
"lda-larynx-accuracy":("reproduced","On the data it was fitted to, the classifier is right for 57 of 67 maxima, 0.851, just inside the tolerance (0.846); one maximum fewer would miss it. Leaving one subject out gives 0.791, and 5-fold cross-validation 0.836 (0.803 to 0.836 over five seeds), both below it. The paper gives 0.5 as chance, and the majority class alone gives 0.552 here. The authors' z-scores give 0.851, 0.836 and 0.836. No reading reaches 0.94, and one model per hemisphere gives 0.84 and 0.89.",""),
}
for k,(o,t,a) in RES.items():
    i=[j for j,c in enumerate(C) if f"claim:{k}" in (c['metadata'].get('tags') or [])]; assert len(i)==1,k; c=C[i[0]+1]; assert src(c).startswith(f"**Result: {o}.**"),(k,src(c)[:50]); put(c,textwrap.fill(f"**Result: {o}.** "+t+a,110)+"\n")
# trace conclusion + boundary intro
c=find('def match(col)'); C.insert(C.index(c)+1,dict(cell_type='markdown',id=uuid.uuid4().hex[:8],metadata={},source=textwrap.fill("The difference is spread over whole maxima, in all four maps at once, and does not follow the size of the patch. A Gaussian with a sigma of 2.2 mm matches the authors' table best (mean r 0.998, against 0.993 for the plain mean). The table does not say where the authors centred it, so the rest of the gap may be the place of the maximum inside the patch.",110).splitlines(True)))
c=find("limits of the subcentral region. (a) is the steepest gradient"); put(c,src(c).rstrip()+" These settings (the 95% window, the opercular labels, the limits on z and leaving out the precentral gyrus)\nare assumptions: the paper and its code give none. The last table runs every combination of them.\n")
# summary
c=find('## Summary'); s=src(c)
def r2(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r2('| fig4c-boundary-more-ventral-right | deposited average maps | partially reproduced |','| fig4c-boundary-more-ventral-right | deposited average maps | partially reproduced (assumed) |')
r2("- The response function is not in the paper; both readings are run.","- Three outcomes read from deposited maps are weaker on the raw BOLD alone with both response functions or depend on it: `figs2-cerebellum-larynx` (partial) and\n  `fig3b-vowel-count-map` (partial or not reproduced), and `fig2a-vocalization-two-regions` with the double gamma (partial).\n- The response function is not in the paper; both readings are run.")
r2("the highest voxel of the strip is shown beside them.","the highest voxel of the strip is shown beside them. It would make\n  `fig2a-vocalization-two-regions` and `tables1-vocalization-peaks` partial and `tables1-vowel-peaks` not reproduced.\n- The individual central sulcus is the authors' own sulcal label; the Destrieux label of the Methods is run as a variant.\n- Count maps from the raw BOLD take the nearest vertex in MNI space and apply the threshold after projection, as the code does.")
r2("- The boundary, spread and breathing measures follow the criteria, as the paper judged these by eye.","- The boundary, spread and breathing measures follow the criteria, as the paper judged these by eye. The settings of the boundary profile are assumptions\n  that can change its outcome.")
NEWF=["Question to the authors. How were the files _max_s.txt made, from which the code reads the values at the maxima? They are not in the code or the dataset. The Methods take the mean in the circular patch, but that mean in the deposited patches correlates with the deposited value table at 0.993, and a Gaussian weighting of 2.2 mm sigma around the maximum at 0.998. The choice decides whether the interaction of ROI and hemisphere is significant after the thin maxima are excluded (p = 0.023 with the mean, 0.067 with the weights, 0.083 in the authors' table).",
"Question to the authors. How was the ventral boundary of somatomotor cortex placed in the myelin and thickness maps? The paper places it by eye and gives no rule. A profile over the central 95% of the subcentral region was assumed. Of 144 combinations of settings tried here, 99 give fig4c-boundary-more-ventral-right as partially reproduced and 45 as not reproduced."]
s=s.rstrip()+"\n"+"\n".join("- "+textwrap.fill(x,108).replace("\n","\n  ") for x in NEWF)+"\n"; put(c,s)
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
json.dump(dict(RES=RES,NEWF=NEWF),open(__file__.replace('prose.py','res.json'),'w'))
E
cp entries/eichert-2020/reproduce_eichert_2020.ipynb $TMPDIR/w/before_prose.ipynb
python $TMPDIR/w/prose.py && grep -c "—" entries/eichert-2020/reproduce_eichert_2020.ipynb; grep -n -w -i "rather" entries/eichert-2020/*.ipynb entries/eichert-2020/larynx.py | head; date -u
```

```
0
Fri Jan  1 00:19:53 UTC 2027
```

**Agent**

Two wording fixes: in the cerebellum the maxima tie at z = -18, and one summary line is clumsy. I'll also test the changed clock cell on its own, then do the final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import json,re
N='entries/eichert-2020/reproduce_eichert_2020.ipynb'; nb=json.load(open(N))
P=[(r"but the lip or tongue maximum does not lie between them, by 2 mm or less\.","but the tongue maximum, and with the double gamma the lip maximum too, is level with the dorsal larynx maximum (z -18) and not below it."),
(r"leaving out one at a time gives p 0\.008 to 0\.064, 0\.05","leaving out one at a time gives p 0.0085 to 0.0635, 0.05"),
(r"- Three outcomes read from deposited maps are weaker on the raw BOLD alone with both response functions or depend on it: `figs2-cerebellum-larynx` \(partial\) and\n  `fig3b-vowel-count-map` \(partial or not reproduced\), and `fig2a-vocalization-two-regions` with the double gamma \(partial\)\.","- On the raw BOLD alone, under the readings adopted, `figs2-cerebellum-larynx` would be partial, `fig3b-vowel-count-map` partial or not reproduced, and\n  `fig2a-vocalization-two-regions` partial with the double gamma.")]
def flex(p): return p.replace(" ",r"\s+")
import textwrap
done=[0]*3
for c in nb['cells']:
    if c['cell_type']!='markdown': continue
    s=''.join(c['source'])
    for i,(a,b) in enumerate(P):
        s2,n=re.subn(flex(a) if i<2 else a,b,s)
        if n: done[i]+=n; s=textwrap.fill(' '.join(s2.split()),110)+"\n" if s.startswith("**Result") else s2; c['source']=s.splitlines(True)
assert done==[1,1,1],done
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
R=json.load(open(__file__.replace('fix.py','res.json')))
for k,v in R["RES"].items():
    for i,(a,b) in enumerate(P[:2]): v[1]=re.sub(a,b,v[1])
json.dump(R,open(__file__.replace('fix.py','res.json'),'w'))
E
python $TMPDIR/w/fix.py
cat > $TMPDIR/w/t.py <<'E'
import sys,json; sys.path.insert(0,'entries/eichert-2020')
import larynx as L,pandas as pd,numpy as np
rng=np.random.default_rng(0); SUBS=range(1,21)
R={(s,t):dict(shift=dict(zip(L.SHIFTS,rng.random(6))),shift_diff=dict(zip(L.SHIFTS,rng.random(6))),dur=600 if t=="Factorial" else 480) for s in SUBS for t in("ArtVoc","Factorial")}
ev={t:{s:L.tsv(f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_events.tsv") for s in (1,2)} for t in("ArtVoc","Factorial")}
nb=json.load(open('entries/eichert-2020/reproduce_eichert_2020.ipynb')); exec([''.join(c['source']) for c in nb['cells'] if 'finding-events-clock' in (c['metadata'].get('tags') or [])][0])
import ast; [ast.parse(''.join(c['source'])) for c in nb['cells'] if c['cell_type']=='code']; print("syntax ok")
E
executed/eichert-2020/.venv/bin/python $TMPDIR/w/t.py | head -60; python tools/entry.py check entries/eichert-2020
```

```
99th percentile over voxels of the variance explained, by shift of the onsets. 0 s: event time 0 = volume 26; -20 s: event time 0 = volume 1, as BIDS defines it
           -20 s  -10 s   -5 s   +0 s   +5 s  +10 s
ArtVoc     0.555  0.563  0.587  0.520  0.553  0.432
Factorial  0.622  0.514  0.560  0.426  0.503  0.495

Best shift, number of runs: {'-20 s': 11, '-5 s': 9, '-10 s': 8, '+10 s': 5, '+5 s': 5, '+0 s': 2} | within 5 s of 0: 16 of 40
Runs best at +10 s: {(1, 'ArtVoc'): [0.017, 0.913], (3, 'Factorial'): [0.58, 0.672], (4, 'ArtVoc'): [0.425, 0.995], (10, 'Factorial'): [0.46, 0.79], (17, 'Factorial'): [0.397, 0.938]}
Runs where 0 s explains more than -20 s: 13 of 40
Volumes in the files: {'ArtVoc': {625}, 'Factorial': {775}} | last event ends after {'ArtVoc': {600}, 'Factorial': {750}} volumes; the difference is the 25 volumes to discard

The same for the differences between conditions only (variance beyond one regressor for all blocks):
           -20 s  -10 s   -5 s   +0 s   +5 s  +10 s
ArtVoc     0.589  0.585  0.482  0.598  0.580  0.448
Factorial  0.510  0.590  0.487  0.497  0.475  0.555
Best shift, number of runs: {'+0 s': 10, '-20 s': 8, '-5 s': 7, '-10 s': 6, '+5 s': 5, '+10 s': 4} | within 5 s of 0: 22 of 40 | 0 s above -20 s: 18 of 40
Runs whose best shift is more than 5 s from 0 in either check:
                all                                    differences                                   
              -20 s  -10 s   -5 s   +0 s   +5 s  +10 s       -20 s  -10 s   -5 s   +0 s   +5 s  +10 s
1  ArtVoc     0.637  0.270  0.041  0.017  0.813  0.913       0.607  0.729  0.544  0.935  0.816  0.003
3  Factorial  0.405  0.199  0.091  0.580  0.299  0.672       0.200  0.942  0.365  0.105  0.629  0.927
[... 39 more lines not kept]
```

**Agent**

The cell works (that test used random inputs). I'll update the README before the run, so the run stamp covers the final files, then run the whole entry.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/eichert-2020/README.md'; t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
sub('''re-analysis from the raw BOLD is shown beside it. The attempt record''','''re-analysis from the raw BOLD is shown beside it. Agreement with a deposited map shows that the paper
matches its own files. The notebook has a table of what the raw BOLD alone would give: it is weaker for
the two cerebellar larynx representations and for the vowel count map. The attempt record''')
sub('''the re-analysis against the authors'
group maps and peaks, and the authors' value table against the deposited maps.''','''the registration of every run
(figure), the re-analysis against the authors' group maps and peaks, and the authors' value table against
the deposited maps, where a plain mean in each patch does not give the authors' values exactly and a
Gaussian weighting comes closer.''')
sub("It takes about 34 minutes","It takes about 30 minutes")
open(p,'w').write(t)
p='entries/eichert-2020/entry.yaml'; t=open(p).read(); sub("runtime_minutes: 34","runtime_minutes: 30"); open(p,'w').write(t)
E
cp executed/eichert-2020/reproduce_eichert_2020.ipynb $TMPDIR/w/run1.ipynb
time python tools/entry.py all entries/eichert-2020 2>&1 | tail -4; date -u
```

```
Installed kernelspec registry-eichert-2020 in executed/eichert-2020/.venv/share/jupyter/kernels/registry-eichert-2020
0 error(s)
pass  reproduce_eichert_2020.ipynb  (1565 s)

real	26m17.348s
user	88m24.047s
sys	3m51.186s
Fri Jan  1 00:46:46 UTC 2027
```

**Agent calls Bash**

```bash
python - <<'E'
import json,os,difflib
def outs(p):
    n=json.load(open(p)); return {c['id']:(i,c['metadata'].get('tags',''),''.join(''.join(x.get('text',[])) for x in c['outputs'] if 'text' in x)) for i,c in enumerate(n['cells']) if c['cell_type']=='code'}
T=os.environ["TMPDIR"]+"/w/"; a=outs(T+"run1.ipynb"); b=outs("executed/eichert-2020/reproduce_eichert_2020.ipynb"); print(set(b)-set(a))
for k,(i,t,o) in b.items():
    d=[l[:330] for l in difflib.unified_diff(a[k][2].splitlines(),o.splitlines(),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
    if d: print("##",i,t); print("\n".join(d[:60]))
E
```

```
set()
## 1 
-anatomy of 20 subjects: 524 s
-40 runs: 1330 s
-memory of this process 2.88 GB, 1332 s
+anatomy of 20 subjects: 526 s
+40 runs: 1333 s
+memory of this process 2.87 GB, 1335 s
## 2 
-1433 s
+1435 s
## 10 ['finding-events-clock']
+
+The same for the differences between conditions only (variance beyond one regressor for all blocks):
+           -20 s  -10 s   -5 s   +0 s   +5 s  +10 s
+ArtVoc     0.109  0.201  0.318  0.323  0.222  0.142
+Factorial  0.095  0.156  0.219  0.211  0.171  0.145
+Best shift, number of runs: {'-5 s': 20, '+0 s': 15, '+5 s': 3, '+10 s': 2} | within 5 s of 0: 38 of 40 | 0 s above -20 s: 40 of 40
+Runs whose best shift is more than 5 s from 0 in either check:
+                all                                    differences                                   
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml,json,re,os
T=os.environ["TMPDIR"]+"/w/"; P='attempts/eichert-2020-01.yaml'; r=yaml.safe_load(open(P)); J=json.load(open(T+"res.json")); O={o["claim"]:o for o in r["outcomes"]}
Q=" The question is put to the authors in the findings."
for k,(out,t,a) in J["RES"].items(): O[k]["notes"]=t+(Q if k in("fig2a-vocalization-two-regions","tables1-vocalization-peaks","tables1-vowel-peaks","figs1-vowel-gyral-is-breathing","figs2-cerebellum-larynx","fig4c-boundary-more-ventral-right","clean-no-interaction") else "")
b=O["fig4c-boundary-more-ventral-right"]; b["assumed"]=True
b["deviations"]=["The paper places the boundary by eye. Assumed a profile along MNI z in 2 mm steps over the central 95% of the subcentral label's extent from front to back, with the opercular labels below it, the steepest gradient searched below z = 32, and the precentral gyrus left out for thickness. The criterion names the two measures and not these settings. They can change the outcome, so the notebook runs 144 combinations of them."]
O["figs1-vowel-gyral-is-breathing"]["deviations"].insert(1,"Assumed that weaker means a lower maximum (z or count). By the number of vertices above n = 4 the activity is smaller against breathing only (42 to 31, and 24 to 5 with the double gamma).")
O["figs2-sma-larynx"]["deviations"].append("The maxima are searched on both sides of the midline, where the legend of Figure S2 gives those of the left hemisphere. The maximum at or left of the midline is shown beside them and is within tolerance too.")
O["fig4a-ventral-larynx-variable"]["deviations"].append("The version on an average midthickness surface, which the criterion describes, needs the peaks carried over through MNI space and is shown as a variant; the outcome is the same.")
for k in ("maxima-below-threshold","reliability-across-tasks"): O[k]["deviations"]=[d for d in O[k]["deviations"] if "sulcal labels" not in d]+["The central sulcus is the authors' deposited sulcal label (cs_1 to cs_5), where the Methods name the Destrieux atlas; the Destrieux sulcus is run as a variant and gives the same outcome. The authors' ventral ROIs and dorsal mask are used."]
CM="The counts from the raw BOLD take the native vertex nearest in MNI space, as the FreeSurfer registration is not deposited, and apply the threshold after projection, the code's order."
for k in ("fig2b-articulation-overlap","fig2b-vocalization-count-map","fig3b-tongue-lip-overlap","fig3b-vowel-count-map","figs1-breathing-dorsal-gyral","figs1-vowel-gyral-is-breathing"): O[k]["deviations"].append(CM)
O["clean-no-interaction"]["deviations"][-1]="The values are plain means of the deposited native maps in the deposited patches, as the Methods say. The files the code reads them from (_max_s.txt) are not in the repository or the dataset, and the authors' values are matched better by a Gaussian weighting around each maximum, which is shown as a variant."
O["fig1c-breathing-shape"]["notes"]=O["fig1c-breathing-shape"]["notes"].rstrip()+" Neither difference holds under both readings, which the criterion asks for, so the claim is not partially reproduced either."
F=r["findings"]; n0=len(F)
a="in 35 of 40 runs the task explains more variance with the onsets taken this way than as BIDS defines them."
assert a in F[0]["statement"]; F[0]["statement"]=F[0]["statement"].replace(a,"in 35 of 40 runs the task explains more variance with the onsets taken this way than as BIDS defines them, and in all 40 when only the differences between conditions are used.")
F+= [dict(kind="methods_unavailable",about="paper",statement=J["NEWF"][0],notebook="reproduce_eichert_2020.ipynb",output="claim:clean-no-interaction"),dict(kind="methods_unavailable",about="paper",statement=J["NEWF"][1],notebook="reproduce_eichert_2020.ipynb",output="claim:fig4c-boundary-more-ventral-right")]
# verifier's table, in its own words
rep=open('transcripts/eichert-2020/verifier-1-report.md').read(); V={}
for l in rep.split("## B.")[0].splitlines():
    m=re.match(r"\| ([a-z0-9-]+) \| (.+?) \| (.+) \|$",l)
    if m and m[1] in O: V[m[1]]=(m[2],m[3].replace("`",""))
assert len(V)==41 and set(V)==set(O)
mp={"reproduced":"reproduced","partially_reproduced":"partially_reproduced","not_reproduced":"not_reproduced","blocked":"blocked"}
RE={"audio-compliance":"No change.","tables1-hand-peak":"No change.",
"fig1c-four-breathing-cycles":"No change.",
"fig1c-breathing-shape":"No change of outcome. The notes now say why it is not partially reproduced, as neither difference holds under both readings.",
"fig2a-vocalization-two-regions":"No change of outcome. The conclusion and notes now give the outcome under each reading, partially reproduced under (a), and for the raw BOLD alone, and say that reading (b) favours a match.",
"tables1-vocalization-peaks":"No change of outcome. Reading (a) is now stated as partially reproduced on the deposited map and on both re-analyses (2 of 4). The notes say that the search limited to the central sulcus helps only in the authors' map.",
"fig2a-vocalization-auditory":"No change of outcome. The result on the raw BOLD alone is stated.",
"tables1-vowel-peaks":"No change of outcome. The conclusion now says that reading (a) would be not reproduced, and corrects the counts of the re-analyses, 4 of 4 with the gamma response and 3 of 4 with the double gamma under (b).",
"tables1-lip-tongue-peaks":"No change of outcome. The miss with the gamma response is now tied to reading (a); under (b) all four match.",
"fig3a-vowel-connected":"No change of outcome. The exception is now stated as an outcome of its own, not reproduced with the double gamma under reading (a) of the peak search.",
"fig3b-vowel-count-map":"No change of outcome, as the criterion names the count map and the authors deposited it. The conclusion now says that the raw BOLD alone gives partially reproduced (gamma) or not reproduced (double gamma). The helper that printed a cluster of 32462 vertices for a region with no vertex above n = 4 is corrected.",
"figs1-breathing-dorsal-gyral":"No change of outcome. The notes said that the double gamma maximum at (48, 0, 44) is within tolerance; it is 7 mm off on x, and this is corrected. They now say that z 3.49 is too close to 3.5 to call inactive and that passing would not change the outcome.",
"figs1-vowel-gyral-is-breathing":"No change of outcome. The shrinking extent is now given for both response functions, and taking the height as the strength of the activity is stated as an assumption.",
"figs2-sma-larynx":"No change of outcome. The unmasked map was clustered as asked. The single voxel at (-6, -6, 68), z 3.54, is a cluster of its own there too, so it is not an artefact of the label edge. The maxima in the left hemisphere, which the legend of Figure S2 gives, are added.",
"figs2-cerebellum-larynx":"No change of outcome. The conclusion now says that the raw BOLD alone gives partially reproduced, as the tongue maximum is level with the dorsal larynx maximum.",
"fig4a-ventral-larynx-variable":"No change of outcome. The notes now explain why the average midthickness surface is a variant here, and that it leaves the outcome partial.",
"maxima-below-threshold":"No change of outcome. The counts with the Destrieux sulcus are now given beside the main ones, and the use of the authors' sulcal labels is a stated deviation.",
"reliability-across-tasks":"No change of outcome. A list of the 25 maxima more than 10 mm from the deposited patches, with both z values, is added. They do drive the ventral larynx medians, which fall from 12.0 and 10.2 mm to 7.7 and 5.5 mm without them. The left dorsal larynx stays at 17.7 mm, so the outcome would be partial either way.",
"fig4c-boundary-more-ventral-right":"No change of outcome, now marked as resting on an assumption. The settings are labelled as assumptions, and 144 combinations of them were run. Bin and smoothing variants keep it partial, as the verifier says, but the width of the window does not. 99 combinations give partially reproduced and 45 not reproduced. A question to the authors is added to the findings.",
"fig5a-ventral-larynx-lower-myelin":"No change of outcome. R was not available here either. As a check of the model, the authors' z-scores are compared with the printed F values (60.61 against 60.69), and p is given at the printed degrees of freedom too.",
"clean-no-interaction":"No change of outcome. A table of all 152 maxima with patch sizes is added and the mismatch is traced. Weighting the maps by a Gaussian of 2.2 mm sigma around each maximum raises the match with the authors' table from r 0.993 to 0.998 and gives p = 0.067. The plain mean in the patch, which the Methods describe, still decides, as the width was fitted to the authors' table. No few maxima drive the interaction. A question to the authors is added to the findings.",
"lda-larynx-accuracy":"No change of outcome. The conclusion now says that one maximum fewer would miss the limit.",}
SAME="No change of outcome. The conclusion now says what the raw BOLD alone gives, which is the same outcome."
for k in ("fig2a-articulation-midportion","fig2b-articulation-overlap","fig2b-vocalization-count-map","fig3a-lip-tongue-somatotopy","fig3a-tongue-overlaps-articulation","fig3a-vowel-regions","fig3b-tongue-lip-overlap"): RE[k]=SAME
res=[]
for o in r["outcomes"]:
    k=o["claim"]; vo=re.match(r"[a-z_]+",V[k][0])[0]; assert vo==o["outcome"],(k,vo); res.append(dict(claim=k,agrees=True,outcome=vo,reason=V[k][1],response=RE.get(k,"No change.")))
r["verifications"]=[dict(date="2026-12-31",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. The verifier tested helper functions on synthetic data and queried the file lists of the six snapshots. It did not download the data or re-run the notebook. It agreed with all 41 outcomes and found no misreading of the paper in the claims file that changes an outcome. Cell numbers in the reasons are those of the notebook handed over in this round. \"Dep\" is the authors' deposited map, and \"γ\" and \"dγ\" are the re-analyses from raw BOLD with the gamma and the double gamma response. Its points on single claims are answered under each. On the others, a table of the outcome by source and reading was added for every claim decided on deposited maps (problems 2 and 3). The clock check was repeated on the differences between conditions, where the stated origin beats the BIDS one in 40 of 40 runs, and the best shift is within 5 s of 0 in 38; the syllable runs of sub-14 and sub-18 fit best at +10 s, so for these two the clock rests on the volume counts and the README (problem 12). A figure of the registration of all 20 subjects and 40 runs, with the boundary contrast of each run, was added (section C). The software substitutions (problem 9) and the resampling of the count maps (problem 10) stay as they were, for lack of FSL and of the registration spheres, and are recorded as deviations. lmerTest and emmeans were not run, as R is not available; the authors' z-scores through the model here come within 3% of all six printed F values.",results=res)]
# order of keys: outcomes, verifications, findings as before
out={}
for k,v in r.items():
    if k=="verifications": continue
    if k=="findings": out["findings"]=v; out["verifications"]=r["verifications"]
    else: out[k]=v
yaml.safe_dump(out,open(P,'w'),sort_keys=False,width=108,allow_unicode=True)
print(n0,len(F))
E
python $TMPDIR/w/rec.py && git diff --stat && python tools/entry.py check entries/eichert-2020 && ls tools | head -60 && grep -n "—" attempts/eichert-2020-01.yaml | head; grep -n -w -i rather attempts/eichert-2020-01.yaml; git diff attempts | head -60
```

```
19 21
 attempts/eichert-2020-01.yaml                     | 1116 ++++++++++++++-------
 entries/eichert-2020/README.md                    |   12 +-
 entries/eichert-2020/entry.yaml                   |    2 +-
 entries/eichert-2020/larynx.py                    |   21 +-
 entries/eichert-2020/reproduce_eichert_2020.ipynb |  432 ++++++--
 5 files changed, 1086 insertions(+), 497 deletions(-)
0 error(s)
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
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
git checkout attempts/eichert-2020-01.yaml && sed -i 's/width=108/width=100/' $TMPDIR/w/rec.py && python $TMPDIR/w/rec.py && git diff --stat && python tools/entry.py all entries/eichert-2020 | tail -3
python - <<'E'
import json,re,yaml
nb=json.load(open('executed/eichert-2020/reproduce_eichert_2020.ipynb')); C=nb['cells']
r=yaml.safe_load(open('attempts/eichert-2020-01.yaml'))
allout=''.join(''.join(x.get('text',[])) for c in C if c['cell_type']=='code' for x in c['outputs'] if 'text' in x)
nums=set(re.findall(r"\d+\.\d+|\d+",allout)); fl=[float(x) for x in nums if len(x)<14]
for o in r['outcomes']:
    miss=[]
    for x in re.findall(r"(?<![\w.])\d+\.\d+",o['notes']):
        d=len(x.split('.')[1]); v=float(x)
        if not any(abs(f-v)<=.5*10**-d+1e-9 for f in fl): miss.append(x)
    if miss: print(o['claim'],miss)
for o in r['outcomes']: print(o['outcome'],end=' ')
print(); print(len(r['findings']),[f.get('severity') for f in r['findings']],len(r['verifications'][0]['results']))
E
git status --short; date -u
```

```
Updated 1 path from the index
19 21
 attempts/eichert-2020-01.yaml                     | 531 ++++++++++++++++++----
 entries/eichert-2020/README.md                    |  12 +-
 entries/eichert-2020/entry.yaml                   |   2 +-
 entries/eichert-2020/larynx.py                    |  21 +-
 entries/eichert-2020/reproduce_eichert_2020.ipynb | 432 ++++++++++++++----
 5 files changed, 813 insertions(+), 185 deletions(-)
0 error(s)
pass  reproduce_eichert_2020.ipynb  (1565 s, reused)
reused the executed copies of 2027-01-01 00:46 UTC: nothing the run reads has changed since (hash 63bc45449a7b). Nothing was executed and no environment was built; --fresh runs it again.
clean-ventral-larynx-lower-myelin ['0.0001']
lda-larynx-weights ['3.03']
blocked reproduced not_reproduced reproduced reproduced reproduced reproduced reproduced reproduced reproduced reproduced blocked reproduced reproduced reproduced partially_reproduced reproduced reproduced partially_reproduced not_reproduced partially_reproduced reproduced partially_reproduced reproduced partially_reproduced reproduced partially_reproduced reproduced reproduced not_reproduced reproduced reproduced reproduced reproduced reproduced reproduced reproduced not_reproduced reproduced reproduced partially_reproduced 
21 ['major', 'major', 'major', 'major', 'minor', 'minor', 'minor', 'minor', None, None, None, None, None, None, None, None, None, None, None, None, None] 41
 M attempts/eichert-2020-01.yaml
 M entries/eichert-2020/README.md
 M entries/eichert-2020/entry.yaml
 M entries/eichert-2020/larynx.py
 M entries/eichert-2020/reproduce_eichert_2020.ipynb
[... 13 more lines not kept]
```

**Agent**

The round-1 revision of `eichert-2020-01` is finished: no outcome changed. The verifier agreed with all 41, so it stays at 28 reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked. The full run passes in 26 minutes, the entry check gives 0 errors, and nothing is committed.

## What changed in the outcomes
`fig4c-boundary-more-ventral-right` stays partially reproduced but is now marked as resting on an assumption. I ran 144 combinations of the boundary settings I had chosen: 99 give partially reproduced and 45 not reproduced. The verifier had expected these settings not to matter.

## What I added
- **Mismatch with the authors' z-scores:** the cause is most likely how each patch is averaged.
  - Weighting each map by a Gaussian (sigma 2.2 mm) around the maximum raises the correlation with the authors' table from 0.993 to 0.998. The interaction in `clean-no-interaction` then has p = 0.067, against 0.023 with the plain mean.
  - I kept "not reproduced", because the Methods describe the plain mean and I fitted the width to the authors' own table.
- **Deposited maps against raw data:** a new table applies each criterion to every source and reading.
  - On the raw BOLD alone, `figs2-cerebellum-larynx` would be partial, and `fig3b-vowel-count-map` partial or not reproduced.
  - `fig2a-vocalization-two-regions` would be partial with the double gamma response.
- **Supplementary motor area:** the stray voxel is a separate cluster in the unmasked map too, so that outcome stays partial.
- **Reliability:** maxima far from the authors' own drive both ventral larynx medians, which fall to 7.7 and 5.5 mm without them. The left dorsal larynx stays at 17.7 mm.
- **Clock:** using only the differences between conditions, the stated time origin beats the BIDS one in all 40 runs. The syllable runs of sub-14 and sub-18 still fit best 10 s later, so their clocks rest on the volume counts and the README.
- **Registration:** a figure now shows all 20 subjects and 40 runs.
- **Findings:** two new questions to the paper's authors, on how the values at the maxima were made and how the boundary was placed.

## What I corrected
- The notes said the double gamma breathing maximum was within tolerance; it is 7 mm off.
- The re-analysis counts for the vowel peaks were wrong.
- The helper reported a false cluster size for a region with no active vertices.

## What I did not do
- **R check:** R is not available here, so I did not compare the models with lmerTest or emmeans. The authors' z-scores through my model come within 3% of the six F values the paper prints for the myelin models.
- **FSL and registration spheres:** these substitutions remain, because FSL cannot be installed and the spheres are not deposited.
- **Questions for a reader:** none, as the verifier found no misreading that changes an outcome.

## End of run

51 turns, 72 minutes, $4.57 at API prices, result: success.
