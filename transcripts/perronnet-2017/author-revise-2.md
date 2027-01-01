# perronnet-2017 · author-revise-2 · run 53021577079

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/perronnet-2017 transcripts/perronnet-2017 paper questions; cat transcripts/perronnet-2017/verifier-2-report.md; wc docs/protocol.md entries/perronnet-2017/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141179fe-f71c-4055-baaa-4dad4beb4bc5/tool-results/brmz1be23.txt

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

```
Thu Dec 31 19:52:10 UTC 2026
.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 521 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,430p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 430,819p docs/protocol.md
```

```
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
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep perron; ls attempts/perron* ; cat entries/perronnet-2017/{README.md,entry.yaml}; cat questions/perronnet-2017.yaml; cat transcripts/perronnet-2017/author-revise-1-report.md; ls -la ~/.cache data 2>/dev/null; nproc; free -g; df -h .
```

```
perronnet-2017-01.yaml
attempts/perronnet-2017-01.yaml
# Perronnet et al. (2017) from OpenNeuro ds002336

Tests the findings of [Perronnet et al. (2017)](https://doi.org/10.3389/fnhum.2017.00193) on
[OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, which
holds the simultaneous EEG and fMRI of ten participants. They imagined moving their right hand
without neurofeedback (NF) and with EEG, fMRI and combined (bimodal) NF.

| Claim | Outcome |
|---|---|
| Clenching the hand activates M1, premotor cortex and cerebellum | Not reproduced (assumption) |
| Execution and imagery activate similar networks | Not reproduced (assumption) |
| All NF conditions activate premotor cortex and SMA on both sides | Not reproduced (assumption) |
| Conditions with fMRI feedback activate a right frontal and parietal network | Not reproduced (assumption) |
| fMRI-NF activates left insula and right visual cortex | Not reproduced (assumption) |
| Bimodal NF activates right M1, right MTG and left IPL | Not reproduced (assumption) |
| Activations are most widespread in bimodal NF | Not reproduced (assumption) |
| fMRI laterality is above zero in the first NF run | Reproduced |
| fMRI laterality is higher in the first NF run than in the third | Not reproduced |
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/perronnet-2017-01.yaml | head -c 60000
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141179fe-f71c-4055-baaa-4dad4beb4bc5/tool-results/bttg4kmk3.txt

Preview (first 2KB):
schema_version: 3
id: perronnet-2017-01
datasets:
- archive: openneuro
  id: ds002336
  version: 2.0.2
  doi: 10.18112/openneuro.ds002336.v2.0.2
  relation: primary
paper: doi:10.3389/fnhum.2017.00193
date: 2026-12-31
entry: perronnet-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R executed 2>/dev/null | head; git status --short | head; python3 - <<'E'
import json
nb=json.load(open('entries/perronnet-2017/reproduce_perronnet_2017.ipynb'))
for i,c in enumerate(nb['cells'][:30]): print(f"\n=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141179fe-f71c-4055-baaa-4dad4beb4bc5/tool-results/bd7jh1xik.txt

Preview (first 2KB):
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

=== 0 markdown c000 None
# Reproducing Perronnet et al. (2017) from OpenNeuro ds002336

Paper: Perronnet L, Lecuyer A, Mano M, Bannier E, Lotte F, Clerc M, Barillot C (2017). Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task. *Frontiers in Human Neuroscience* 11:193. [doi:10.3389/fnhum.2017.00193](https://doi.org/10.3389/fnhum.2017.00193). The claims file was written from the version of record in PubMed Central (PMC5397479).

[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 attempts/perronnet-2017-01.yaml
```

```
schema_version: 3
id: perronnet-2017-01
datasets:
- archive: openneuro
  id: ds002336
  version: 2.0.2
  doi: 10.18112/openneuro.ds002336.v2.0.2
  relation: primary
paper: doi:10.3389/fnhum.2017.00193
date: 2026-12-31
entry: perronnet-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 attempts/perronnet-2017-01.yaml
```

```
<persisted-output>
Output too large (57KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/141179fe-f71c-4055-baaa-4dad4beb4bc5/tool-results/b8gxee9t7.txt

Preview (first 2KB):
ts, or 7 with MI_pre, where the paper has 9 and 8.
  - Which participant was excluded is not stated (Methods, Offline analysis says one of the two without
    MI_pre and MI_post, for motion). xp101, who moved more, is left out; leaving out xp104 is shown.
  - 'Assumed: block timing from the EEG markers. Block onsets come from the EEG markers, as those in the
    events tables do not fit the recordings. The events tables'' onsets, and blocks counted from volume
    0, are shown as variants.'
  - 'Assumed: the criterion''s first readings, since the Methods call the averaged signal only registered.
    The paper leaves open the left motor area, the smoothing of the averaged signal and the scope of the
    z-scores. The main analysis takes the criterion''s first reading of each (left precentral gyrus, no
    smoothing, z-scores over all values, which leaves the tests as on the raw values), and the others
    are shown.'
- claim: fig6-fmri-nf-not-above-eeg-nf
  outcome: reproduced
  seed_sensitive: true
  notebook: reproduce_perronnet_2017.ipynb
  output: claim:fig6-fmri-nf-not-above-eeg-nf
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
nb=json.load(open('entries/perronnet-2017/reproduce_perronnet_2017.ipynb'))
for i,c in enumerate(nb['cells']):
  if a<=i<b: print(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
python3 $TMPDIR/d.py 0 24 | head -c 29900
```

```
=== 0 markdown None
# Reproducing Perronnet et al. (2017) from OpenNeuro ds002336

Paper: Perronnet L, Lecuyer A, Mano M, Bannier E, Lotte F, Clerc M, Barillot C (2017). Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a Motor Imagery Task. *Frontiers in Human Neuroscience* 11:193. [doi:10.3389/fnhum.2017.00193](https://doi.org/10.3389/fnhum.2017.00193). The claims file was written from the version of record in PubMed Central (PMC5397479).

Dataset: [OPENNEURO:ds002336](https://openneuro.org/datasets/ds002336/versions/2.0.2), snapshot 2.0.2, [doi:10.18112/openneuro.ds002336.v2.0.2](https://doi.org/10.18112/openneuro.ds002336.v2.0.2). The paper cites no dataset, so the most recent published snapshot is used. The authors deposited it for this paper and a later data descriptor. The `id` (checksum) of each file read is printed in the data check.

Method: The paper's fMRI software (AutoMRI, a proprietary wrapper of SPM8) cannot be run here. `xp1.py` writes the same steps in Python and says where each parameter comes from. The EEG analysis starts from the authors' own corrected EEG in `derivatives/`. Where the paper leaves a detail open, every reading named in the claims file is run by changing one detail at a time from the main analysis. The outcome is the main analysis's, and it is marked as resting on an assumption when a reading disagrees.

Seeds: ANTs picks random sample points when it registers the images, and this moves some regions and changes some fMRI outcomes. All fMRI claims share one registration, seeded from the first of them (fig4-motor-execution, reduced to 31 bits as ANTs needs), and it is repeated with that seed plus 1000, 2000, 3000 and 4000. The outcome is the one under the first seed, and every fMRI claim shows all five. The label shuffles that give the common spatial pattern (CSP) measure a reference take their own claim's seed.

| Claim | Status |
|---|---|
| fig4-motor-execution | tested |
| fig4-execution-imagery-similar | tested |
| fig4-all-nf-
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
F=attempts/perronnet-2017-01.yaml; tail -c +29501 $F | head -c 29000
```

```
ts, or 7 with MI_pre, where the paper has 9 and 8.
  - Which participant was excluded is not stated (Methods, Offline analysis says one of the two without
    MI_pre and MI_post, for motion). xp101, who moved more, is left out; leaving out xp104 is shown.
  - 'Assumed: block timing from the EEG markers. Block onsets come from the EEG markers, as those in the
    events tables do not fit the recordings. The events tables'' onsets, and blocks counted from volume
    0, are shown as variants.'
  - 'Assumed: the criterion''s first readings, since the Methods call the averaged signal only registered.
    The paper leaves open the left motor area, the smoothing of the averaged signal and the scope of the
    z-scores. The main analysis takes the criterion''s first reading of each (left precentral gyrus, no
    smoothing, z-scores over all values, which leaves the tests as on the raw values), and the others
    are shown.'
- claim: fig6-fmri-nf-not-above-eeg-nf
  outcome: reproduced
  seed_sensitive: true
  notebook: reproduce_perronnet_2017.ipynb
  output: claim:fig6-fmri-nf-not-above-eeg-nf
  notes: 'B is above A by 0.059% (SD 0.119), t(7) = 1.40, p = 0.20, not significant, and not a tendency
    at p < 0.1 as in the paper. No reading makes it significant. The outcome depends on the registration
    seed: the five give p = 0.205, 0.171, 0.289, 0.049 and 0.072, and the fourth would not be reproduced.
    B and C do not differ either (p = 0.29). The differences under the five seeds are 0.059, 0.087, 0.054,
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
F=attempts/perronnet-2017-01.yaml; tail -c +58501 $F
```

```
analysis uses 8 to 12 Hz, 1 s segments, a limit of 100 microvolt
    peak to peak (an assumption, set before any result was seen) and z-scores over all values. The other
    readings are shown.
- claim: questionnaire-one-task
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_perronnet_2017.ipynb
  output: finding-no-questionnaire
  notes: The dataset holds no questionnaire answers. No file name suggests one, participants.tsv has only
    age and sex, and the README does not mention it. The paper prints counts and names no deposit of the
    answers, so they are not public that this attempt could find.
- claim: questionnaire-fmri-easier
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_perronnet_2017.ipynb
  output: finding-no-questionnaire
  notes: The dataset holds no questionnaire answers. No file name suggests one, participants.tsv has only
    age and sex, and the README does not mention it. The paper prints counts and names no deposit of the
    answers, so they are not public that this attempt could find.
- claim: questionnaire-equal-attention
[... 422 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 24 85 | head -c 29900
```

```
=== 24 markdown None
The corrected EEG is in microvolts at 200 Hz, with the expected blocks. No marker flags bad segments, so reading (a) for the removal of motion segments does not exist and reading (b) is the main one: a segment is dropped when the 8 to 30 Hz signal exceeds 100 microvolt peak to peak in a channel the measure uses. The limit was set before any result was seen. It is an assumption, and 50, 200 and no limit are shown.

=== 25 code None
print("\nHow far the registration seed moves the regions: largest distance (mm) between the five peaks")
span = lambda s, k, f: max(np.linalg.norm(np.subtract(a[s]["roi"][k][f], b[s]["roi"][k][f])) for a in RS for b in RS)
print(pd.DataFrame({s: {"left M1 peak": span(s, "lat-pre", "left"), "strongest left motor voxel": span(s, "post-pre", "mni")} for s in SUBJECTS}).T.round(1).to_string())

# --- tables of the measures (participants x runs) and the rules of the criteria ---
def with_order(d):
    for i in range(3):
        d[f"NF{i + 1}"] = [d.loc[s, order[s][i]] for s in d.index]
    return d
def fmri_table(fn, exclude):
    return with_order(pd.DataFrame({k: {s: fn(s, t) if t in R[s]["shapes"] else np.nan for s in SUBJECTS if s != exclude} for k, t in RUNS.items()}))
def lat(images="raw", mirror="grid", area="pre", avg3=False, timing="markers", exclude="xp101", part=0, R=R):
    return fmri_table(lambda s, t: xp1.laterality(R[s]["runs"][f"lat-left-{area}", images, t], R[s]["runs"][f"lat-right-{mirror}-{area}", images, t], onsets(s, t, timing), avg3)[part], exclude)
def post(images="raw", area="pre", timing="markers", exclude="xp101", zscore=False, R=R):
    d = fmri_table(lambda s, t: xp1.psc(R[s]["runs"][f"post-{area}", images, t], onsets(s, t, timing)), exclude)
    return with_order(xp1.zscore_rows(d[list(RUNS)])) if zscore else d
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 24 85 | tail -c +29901| head -c 29900
```

```
, f"left {show(test(L, 'A'))} | right {show(test(Rt, 'A'))} | laterality A {I['A'].mean():.3f}, C {I['C'].mean():.3f}, paired A-C {test(I, 'A', 'C')['mean']:+.3f} (with matched participants: {matched})"
rn = [{n: right_negative(n, q) for n in LAT} for q in range(5)]
summary["fig5-eeg-nf-right-m1-negative"] = {n: v[0] for n, v in rn[0].items()}
for n, (o, text) in rn[0].items():
    print(f"{n:30s} {text} -> {o}")
by_seed("fig5-eeg-nf-right-m1-negative", [{n: v[0] for n, v in q.items()} for q in rn], [q["main"][1] for q in rn])

=== 65 markdown None
**Result: partially reproduced, resting on an assumption.** In A the right region's mean is negative (-0.078%, p = 0.40) and laterality is higher than in C (0.282 against 0.207), but the left mean (+0.204%, p = 0.17) is farther from zero than the right one. When the peak is searched in the precentral and postcentral gyri, all three conditions hold and the claim would be reproduced. Neither region differs significantly from zero. The outcome is the same under all five registration seeds (right -0.106 to -0.077%, left 0.168 to 0.204%). The laterality comparison takes every participant with a value, 8 for A and 9 for C. With the same participants in both, A is higher by 0.026% and the outcome is the same. With xp104 excluded in place of xp101, A is lower by 0.029% on matched participants, and that reading would then not be reproduced.

=== 66 markdown None
### fig9-fmri-laterality-nf1-above-mipre

> (no sentence states it) Read from the cell of the table in Figure 9; no sentence of the text states this comparison.

The fMRI laterality index is significantly higher in the first NF run than in the motor imagery run before neurofeedback. (Figure 9 (fMRI online, NF1 vs MI_pre))

=== 67 code ['claim:fig9-fmri-laterality-nf1-above-mipre']
readings("fig9-fmri-laterality-nf1-above-mipre", TL, [("NF1", "pre")], lambda r: one(r[0]))

[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 85 140 | head -c 29900
```

```
=== 85 markdown None
**Result: not reproduced, resting on an assumption.** C is above MI_post by 0.165% (SD 0.329), t(7) = 1.42, p = 0.20. The wider motor area (p = 0.024) and the smoothed images (p = 0.034) would give reproduced. Without xp106, whose MI_post stops after 55 volumes, p = 0.16. The outcome is the same under all five registration seeds (difference 0.122 to 0.186%, p at least 0.15). Together the two changes give p = 0.0046, and the wider area, the smoothing and the two together give reproduced under every seed. The result therefore depends on the region and the smoothing, and is not a clear failure.

=== 86 markdown None
### fig6-first-runs-above-mipre

> NF1 activations were significantly higher than MI_pre activations [ t (7) = 3.4530, p = 0.0106]. NF2 activations were significantly higher than MI_pre activations [ t (7) = 3.8277

Motor fMRI activation is significantly higher in the first and in the second NF run than during motor imagery before neurofeedback. (Results, fMRI data analysis, paragraph 4; Figure 6 (right))

=== 87 code ['claim:fig6-first-runs-above-mipre']
readings("fig6-first-runs-above-mipre", TP, [("NF1", "pre"), ("NF2", "pre")], several)
print("\nNF3 against MI_pre, main:", show(test(TP["main"], "NF3", "pre")))

=== 88 markdown None
**Result: not reproduced.** NF1 is above MI_pre by 0.036% (p = 0.45, 7 participants) and NF2 by 0.034% (p = 0.61, 8 participants). No reading gives p < 0.05 for either run. NF3 is not above MI_pre either (p = 0.32). The outcome is the same under all five registration seeds (NF1 p at least 0.082, NF2 p at least 0.48). The wider motor area with 8 mm smoothing gives p = 0.10 for NF1 and 0.35 for NF2, and is not reproduced under any seed.

=== 89 markdown None
### fig9-posthoc-fmri-nf-above-zero

[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/d.py 85 140 | tail -c +29901 | head -c 29900
```

```
ing-block-onsets`).
- The motion file of xp101's MI_pre is a copy of the localizer's, and that run does not exist (`finding-motion-copy`).
- The stored BOLD scores use a region found anew in each run, which moves by more than 10 mm in 6 of 10 participants. The stored EEG scores use a Laplacian around C3, where the README says C1 (`finding-stored-scores`).
- There are no questionnaire answers (`finding-no-questionnaire`).
```

**Agent calls Bash**

```bash
cat transcripts/perronnet-2017/verifier-1-report.md | head -c 29000
```

```
**Round 1 verification: Perronnet et al. 2017, ds002336 v2.0.2**

The claims file has 35 claims; the notebook tests 31 and marks 4 as blocked. No attempt record was among my materials, so all outcomes below are my own.

## A. Outcomes

"Seeds" are the five registration seeds. "Main" is the first-listed reading of each open detail, as the claims file prescribes.

| Claim | My outcome | Reason |
|---|---|---|
| fig4-motor-execution | not_reproduced | Main has 0 surviving voxels under all 5 seeds. 7 voxels exceed t = 14.1, but none are in a cluster of more than 10. The cluster-level reading gives reproduced, so this rests on the FWE-level assumption. |
| fig4-execution-imagery-similar | not_reproduced | Main maps are empty (cell 29). Cluster-level gives reproduced. The rule is itself an assumption. |
| fig4-all-nf-premotor-sma | not_reproduced | 0 of 12 cases in main (cell 31). Cluster-level gives reproduced in 4 of 5 seeds, partial in the other. |
| fig4-fmri-feedback-right-network | not_reproduced | 0 of 10 cases in main (cell 33). Cluster-level gives partial. EEG-NF also activates all five regions there. |
| fig4-fmri-nf-insula-visual | not_reproduced | 0 of 2 in main (cell 35). Cluster-level is partial or reproduced, depending on seed. |
| fig4-bimodal-m1-mtg-ipl | not_reproduced | 0 of 3 in main (cell 37). Cluster-level gives reproduced. |
| fig4-bimodal-more-widespread | not_reproduced | A, B and C are all 0 voxels, so C exceeds neither (cell 39). This is a floor effect, not contrary evidence. Cluster-level gives C 5951 against A 2186 and B 2286, and the order C largest also holds with the same 8 participants. |
| fig5-fmri-laterality-nf1 | reproduced | +0.314, t(7) = 3.84, p = 0.0064. All readings and seeds agree. |
| fig5-fmri-laterality-declines | not_reproduced | NF1 − NF3 = +0.060, p = 0.42. No reading or seed reaches p < 0.1. |
| fig5-fmri-laterality-no-condition-difference | reproduced | Main p = 0.69, 0.93, 0.71. SD exceeds the mean in C only, not in A or
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,130p entries/perronnet-2017/xp1.py; grep -n "^def \|post-held\|concat\|ru_maxrss" entries/perronnet-2017/xp1.py
```

```
"""Loading and measures for OPENNEURO:ds002336 (dataset XP1), snapshot 2.0.2, as used by
Perronnet et al. (2017), doi:10.3389/fnhum.2017.00193.

Everything is streamed from the snapshot's version-pinned addresses into memory.

Where each parameter comes from is written next to it, as one of
  [paper]       the claim's criterion, which cites the Methods, or a Methods passage quoted here
  [dataset]     read from the dataset's files
  [assumption]  the paper leaves it open and it could matter; the notebook shows the other readings
  [standard]    a standard choice for a detail the paper does not give (mostly SPM8's default)

The paper's fMRI pipeline is AutoMRI, a proprietary wrapper of SPM8, which cannot be run here. The
same steps are written in Python: Fourier slice-time correction, rigid least-squares realignment,
rigid coregistration to the T1 and nonlinear normalization to MNI with ANTs, Gaussian smoothing, a
GLM with the canonical HRF and its two derivatives, and random field theory (RFT) thresholds.
"""
import gzip
import importlib.util
import io
import json
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import os; print(os.listdir('schemas'))
if s: print(json.dumps(s['properties']['verifications'],indent=1)[:5000])
E
cat tools/blind.sh | head -5; which uv python3; cd $TMPDIR; curl -sS -m 30 "https://s3.amazonaws.com/openneuro.org/ds002336/README" | head -c 9000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 440,550p entries/perronnet-2017/xp1.py; sed -n 618,636p entries/perronnet-2017/xp1.py; sed -n 724,735p entries/perronnet-2017/xp1.py; cat entries/perronnet-2017/requirements.in; python3 -c "import h5py,numpy,scipy" ; ls ~/.cache executed 2>&1; python tools/entry.py --help | head -30
curl -sS -m 30 "https://s3.amazonaws.com/openneuro.org/ds002336/README" | tail -c +9000 | head -c 4000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v --python 3.13 && (time uv pip install -q --python v/bin/python -r $OLDPWD/entries/perronnet-2017/requirements.lock.txt) 2>&1 | tail -5
cd - ; cat > $TMPDIR/t.py <<'E'
import sys,io,re,time; sys.path.insert(0,'entries/perronnet-2017')
import xp1,h5py,numpy as np
from concurrent.futures import ThreadPoolExecutor
f=xp1.list_files()
t0=time.time()
def g(a):
    s,t=a
    b=xp1.read(f,f"derivatives/sub-{s}/NF_eeg/d_sub-{s}_task-{t}_NFeeg_scores.mat")
    if a==("xp102","eegNF"):
        h=h5py.File(io.BytesIO(b)); print(len(b)); h.visititems(lambda n,o: print(n,getattr(o,'shape','')) if not n.startswith('#') else None)
    w=xp1.load_mat73(b,"method/lapC3_filter").ravel()
    hd=xp1.read(f,f"derivatives/sub-{s}/eeg_pp/sub-{s}_task-{t}_eeg_pp.vhdr").decode("utf8","replace")
    names=re.findall(r"^Ch\d+=([^,\r\n]+),[^,]*,[^,]*,\S*V",hd,re.M)
    return s,t,len(w),len(names),{names[i]:round(float(w[i]),3) for i in np.nonzero(w)[0]}
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,[(s,t) for s in xp1.SUBJECTS for t in xp1.COND.values()]): print(r)
print(time.time()-t0)
r=xp1.read(f,"README").decode()
for l in r.splitlines():
    if re.search(r"first two TRs|in C1\)|laplacian|maximum of activation|320 s",l): print("README:",l.strip())
E
(time $TMPDIR/v/bin/python $TMPDIR/t.py) 2>&1
```

```
real	0m8.162s
user	0m1.726s
sys	0m2.304s

8633963
NF_eeg 
NF_eeg/eegdata (400, 200, 64)
NF_eeg/filtpower_left (1600, 1)
NF_eeg/filtpower_right (1600, 1)
NF_eeg/method 
NF_eeg/method/freq_band_nf (2, 1)
NF_eeg/method/freq_band_nf_laterality (2, 1)
NF_eeg/method/lapC3_filter (64, 1)
NF_eeg/nf (1600, 1)
NF_eeg/nf_laterality (1600, 1)
NF_eeg/smoothnf (1600, 1)
('xp101', 'eegNF', 64, 64, {'C3': 8.0, 'FC1': -1.0, 'CP1': -1.0, 'FC5': -1.0, 'CP5': -1.0, 'C1': -1.0, 'FC3': -1.0, 'CP3': -1.0, 'C5': -1.0})
('xp101', 'fmriNF', 64, 64, {'C3': 8.0, 'FC1': -1.0, 'CP1': -1.0, 'FC5': -1.0, 'CP5': -1.0, 'C1': -1.0, 'FC3': -1.0, 'CP3': -1.0, 'C5': -1.0})
('xp101', 'eegfmriNF', 64, 64, {'C3': 8.0, 'FC1': -1.0, 'CP1': -1.0, 'FC5': -1.0, 'CP5': -1.0, 'C1': -1.0, 'FC3': -1.0, 'CP3': -1.0, 'C5': -1.0})
('xp102', 'eegNF', 64, 64, {'C3': 8.0, 'FC1': -1.0, 'CP1': -1.0, 'FC5': -1.0, 'CP5': -1.0, 'C1': -1.0, 'FC3': -1.0, 'CP3': -1.0, 'C5': -1.0})
[... 36 more lines not kept]
```

**Agent**

All 30 stored EEG score files hold the same Laplacian around C3, so that statement can cover the whole dataset instead of one file. Now I'm adding the new outputs and re-running.

**Agent calls Bash**

```bash
cat > $TMPDIR/code.py <<'E'
import json
P='entries/perronnet-2017/reproduce_perronnet_2017.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def rep(i,a,b,n=1):
    s=''.join(C[i]['source']); assert s.count(a)==n,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(True)
def app(i,t): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+t).splitlines(True)
app(7,'''print("\\nREADME:", *(x.strip() for x in xp1.read(files, "README").decode().splitlines() if "first two TRs" in x), sep="\\n  ")''')
rep(10,'print("Registration seeds:", SEEDS)','import resource\nprint("Registration seeds:", SEEDS)')
app(10,'''print(f"Largest memory of one participant's process: {resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1e6:.1f} GB")''')
rep(14,'''               "% of template covered": 100 * both.sum() / brain.sum(),
''','''               "% of template covered": 100 * both.sum() / brain.sum(),
               "top of image brain, mm": zmm[np.nonzero(m)[2].max()], "top of laterality boxes, mm": zmm[np.nonzero(box["lat-left-pre"] | box["lat-right-grid-pre"])[2].max()],
               "% of template covered above z = 60 mm": 100 * both[..., zmm > 60].sum() / brain[..., zmm > 60].sum(),
''')
rep(14,'brain = tpl > 0.05\n','brain = tpl > 0.05\nzmm = tA[2, 2] * np.arange(tpl.shape[2]) + tA[2, 3]\n')
app(14,'''print("Top of the template's brain:", zmm[np.nonzero(brain)[2].max()], "mm")''')
C[19]['metadata']['tags'].append('score-match')
s=''.join(C[21]['source']); k=s.index('w = xp1.load_mat73(')
C[21]['source']=(s[:k]+'''# The filter stored with the EEG scores of every NF run, and the scores themselves
def stored_eeg(k):
    b = xp1.read(files, f"derivatives/sub-{k[0]}/NF_eeg/d_sub-{k[0]}_task-{k[1]}_NFeeg_scores.mat")
    hdr = xp1.read(files, f"derivatives/sub-{k[0]}/eeg_pp/sub-{k[0]}_task-{k[1]}_eeg_pp.vhdr").decode("utf8", "replace")
    names, w = re.findall(r"^Ch\\d+=([^,\\r\\n]+),[^,]*,[^,]*,\\S*V", hdr, re.M), xp1.load_mat73(b, "method/lapC3_filter").ravel()
    return k, " ".join(f"{names[i]} {w[i]:+.0f}" for i in np.nonzero(w)[0]), xp1.load_mat73(b, "nf_laterality").ravel()
with ThreadPoolExecutor(4) as ex:
    es = list(ex.map(stored_eeg, [(s, t) for s in SUBJECTS for t in COND.values()]))
print("\\nSpatial filter stored with the EEG scores | number of runs:", *(f"{f} | {n}" for f, n in pd.Series([f for _, f, _ in es]).value_counts().items()), sep="\\n  ")
es = {k: v for k, _, v in es}
print("\\nREADME:", *(x.strip() for x in xp1.read(files, "README").decode().splitlines() if "signal in C1)" in x or "nf_laterality (" in x or "maximum of activation" in x), sep="\\n  ")''').splitlines(True)
rep(1,'from concurrent.futures import ProcessPoolExecutor','from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor')
rep(93,'''eblob = xp1.read_many(files, [f"derivatives/sub-{s}/NF_eeg/d_sub-{s}_task-{t}_NFeeg_scores.mat" for s in SUBJECTS for t in COND.values()], n=4)
es = {key(p): xp1.load_mat73(b, "nf_laterality").ravel() for p, b in eblob.items()}
del eblob
''','')
app(25,'''def without_xp102(tests, rule=None):
    """The main analysis under the five registration seeds without xp102, whose post-hoc region is picked without its missing EEG-NF run."""
    print("\\nWithout xp102, main analysis under each registration seed:")
    for a, q in zip((0, 1000, 2000, 3000, 4000), TPS):
        rs = [test(q["main"].drop("xp102"), *t) for t in tests]
        print(f"  seed +{a:<5d} {' | '.join(f'{chr(32).join(t)} {show(r)}' for t, r in zip(tests, rs))}{' -> ' + rule(rs) if rule else ''}")''')
rep(25,"f'{chr(32).join(t)} {show(r)}'","' - '.join(t) + ' ' + show(r)") 
rep(25,"{' | '.join(' - '.join","{' | '.join(' - '.join") if 0 else None
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/code.py'; s=open(p).read()
# clean the last lines: write the helper plainly
a=s.index("app(25,"); s=s[:a]+'''app(25,\'\'\'def without_xp102(tests, rule=None):
    """The main analysis under the five registration seeds without xp102, whose post-hoc region is picked without its missing EEG-NF run."""
    print("\\\\nWithout xp102, main analysis under each registration seed:")
    for a, q in zip((0, 1000, 2000, 3000, 4000), TPS):
        rs = [test(q["main"].drop("xp102"), *t) for t in tests]
        print(f"  seed +{a:<5d}", " | ".join(f"{' - '.join(t)} {show(r)}" for t, r in zip(tests, rs)), f"-> {rule(rs)}" if rule else "")\'\'\')
app(81,'without_xp102([("B", "pre"), ("C", "pre")], several)')
app(84,'without_xp102([("C", "post")], lambda r: one(r[0]))')
app(87,'without_xp102([("NF1", "pre"), ("NF2", "pre")], several)')
app(90,'without_xp102([("A",), ("B",), ("C",)], several)')
app(130,'without_xp102([("pre",), ("post",)], lambda f: rule(f, E0["main"]))')
out=json.dumps(nb,indent=1,ensure_ascii=False)+("\\n" if raw.endswith("\\n") else "")
open(P,'w').write(out)
'''
open(p,'w').write(s)
E
python3 $TMPDIR/code.py && git diff --stat -- entries && git diff entries | grep '^[-+]' | cut -c1-260; date -u
(time python tools/entry.py all entries/perronnet-2017) > $TMPDIR/run1.log 2>&1; tail -20 $TMPDIR/run1.log; date -u; ls executed/perronnet-2017
```

```
.../perronnet-2017/reproduce_perronnet_2017.ipynb  | 58 +++++++++++++++-------
 1 file changed, 41 insertions(+), 17 deletions(-)
--- a/entries/perronnet-2017/reproduce_perronnet_2017.ipynb
+++ b/entries/perronnet-2017/reproduce_perronnet_2017.ipynb
-    "from concurrent.futures import ProcessPoolExecutor\n",
+    "from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor\n",
-    "print(pd.read_csv(files[\"task-eegNF_events.tsv\"][\"urls\"][0], sep=\"\\t\").head(2).to_string(index=False))"
+    "print(pd.read_csv(files[\"task-eegNF_events.tsv\"][\"urls\"][0], sep=\"\\t\").head(2).to_string(index=False))\n",
+    "print(\"\\nREADME:\", *(x.strip() for x in xp1.read(files, \"README\").decode().splitlines() if \"first two TRs\" in x), sep=\"\\n  \")"
+    "import resource\n",
-    "print(f\"fMRI of {len(R)} participants in {(time.time() - started) / 60:.0f} min\")"
+    "print(f\"fMRI of {len(R)} participants in {(time.time() - started) / 60:.0f} min\")\n",
+    "print(f\"Largest memory of one participant's process: {resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1e6:.1f} GB\")"
+    "zmm = tA[2, 2] * np.arange(tpl.shape[2]) + tA[2, 3]\n",
+    "               \"top of image brain, mm\": zmm[np.nonzero(m)[2].max()], \"top of laterality boxes, mm\": zmm[np.nonzero(box[\"lat-left-pre\"] | box[\"lat-right-grid-pre\"])[2].max()],\n",
+    "               \"% of template covered above z = 60 mm\": 100 * both[..., zmm > 60].sum() / brain[..., zmm > 60].sum(),\n",
-    "print(pd.DataFrame(rows).T.round(2).to_string())\n"
+    "print(pd.DataFrame(rows).T.round(2).to_string())\n",
+    "print(\"Top of the template's brain:\", zmm[np.nonzero(brain)[2].max()], \"mm\")"
-     "sanity"
[... 53 more lines not kept]
```

**Agent**

The full run passed in 22 minutes. Next I'm checking the new outputs, and every number in the conclusions against what's printed.

**Agent calls Bash**

```bash
cat > $TMPDIR/o.py <<'E'
import json,sys
nb=json.load(open('executed/perronnet-2017/reproduce_perronnet_2017.ipynb'))
w=set(map(int,sys.argv[1].split(',')))
for i,c in enumerate(nb['cells']):
  if i in w:
    print(f"\n=== {i} {c['metadata'].get('tags')}")
    for o in c.get('outputs',[]):
      print(''.join(o.get('text',[])) if 'text' in o else '['+o['output_type']+']')
E
python3 $TMPDIR/o.py 7,10,14,16,17,21,78,81,84,87
```

```
=== 7 ['finding-block-onsets']
Start of the first rest block after the first scanner trigger, s (events.tsv says 2.0 in every task):
           count   min   50%   max
task                              
MIpost       7.0  2.76  2.80  3.05
MIpre        7.0  2.76  3.00  3.25
eegNF       10.0  0.04  0.05  0.07
eegfmriNF   10.0  2.65  2.80  2.97
fmriNF      10.0  2.70  2.79  2.84
motorloc    10.0  0.10  0.11  0.90

Drift: last task onset from the markers minus the events table's, s:
            min  median   max
task                         
MIpost     1.24    1.42  1.60
MIpre      1.13    1.59  1.84
eegNF     -0.87   -0.69 -0.38
eegfmriNF  1.64    2.31  2.75
fmriNF     1.18    1.25  1.39
motorloc  -1.58   -1.54 -0.76
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/o.py 90,93,95,109,130,133,135
```

```
=== 90 ['claim:fig9-posthoc-fmri-nf-above-zero']
main                           -> reproduced
      A vs 0         +0.431 (SD 0.228) t(7)=5.35 p=0.0011
      B vs 0         +0.532 (SD 0.292) t(8)=5.47 p=0.0006
      C vs 0         +0.600 (SD 0.290) t(8)=6.21 p=0.0003
xp104 excluded                 -> reproduced
      A vs 0         +0.484 (SD 0.224) t(7)=6.12 p=0.0005
      B vs 0         +0.585 (SD 0.249) t(8)=7.03 p=0.0001
      C vs 0         +0.646 (SD 0.242) t(8)=8.00 p=0.0000
wider motor area               -> reproduced
      A vs 0         +0.453 (SD 0.213) t(7)=6.00 p=0.0005
      B vs 0         +0.488 (SD 0.299) t(8)=4.89 p=0.0012
      C vs 0         +0.575 (SD 0.272) t(8)=6.35 p=0.0002
8 mm smoothed                  -> reproduced
      A vs 0         +0.256 (SD 0.127) t(7)=5.70 p=0.0007
      B vs 0         +0.311 (SD 0.164) t(8)=5.69 p=0.0005
      C vs 0         +0.366 (SD 0.174) t(8)=6.31 p=0.0002
joint: wider area + 8 mm       -> reproduced
      A vs 0         +0.294 (SD 0.122) t(7)=6.80 p=0.0003
      B vs 0         +0.329 (SD 0.171) t(8)=5.76 p=0.0004
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/o.py 11,19,27,29,32,35,38,41,44,47,50 | cut -c1-330 | head -c 29000
```

```
=== 11 ['sanity']
Volumes per run (paper: 160, 100, 200, 200, 200, 100 plus a few):
       motorloc  MIpre  eegNF  fmriNF  eegfmriNF  MIpost
xp101       163   <NA>    205     210        210    <NA>
xp102       166    108   <NA>     210        210     106
xp103       166    106    210     210        210     106
xp104       166   <NA>    210     210        210    <NA>
xp105       166    106    210     210        210     106
xp106       166    106    210     210        210      55
xp107       166    106    210     210        210     106
xp108       166    106    210     210        210     106
xp109       166    106    210     210        210     106
xp110       166    106    210     210        210     106

Volumes in the image | scanner triggers in the raw EEG of the same run:
        motorloc      MIpre      eegNF     fmriNF  eegfmriNF     MIpost
xp101  163 | 163      - | -  205 | 206  210 | 210  210 | 210      - | -
xp102  166 | 166  108 | 109    - | 206  210 | 210  210 | 209  106 | 106
xp103  166 | 166  106 | 106  210 | 210  210 | 206  210 | 210  106 | 106
xp104  166 | 166      - | -  210 | 210  210 | 206  210 | 206      - | -
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/o.py 53,55,58,61,64,67,72,75,98,101,104,112,115,118,121,124,127 | head -c 29900
```

```
=== 53 None
Main analysis, percent:
           A      B      C    pre   post    NF1    NF2    NF3
xp102    NaN -0.042 -0.180 -0.184 -0.002    NaN -0.180 -0.042
xp103  0.268  0.384  0.154  0.273  0.080  0.384  0.268  0.154
xp104  0.199  0.297  0.175    NaN    NaN  0.297  0.175  0.199
xp105  0.058  0.267  0.221  0.299  0.226  0.221  0.267  0.058
xp106 -0.021 -0.039 -0.026  0.000 -0.115 -0.026 -0.021 -0.039
xp107  0.480  0.552  0.755  0.113  0.401  0.480  0.552  0.755
xp108  0.155 -0.001 -0.215  0.046 -0.208  0.155 -0.001 -0.215
xp109  0.275  0.250  0.231  0.263 -0.047  0.250  0.231  0.275
xp110  0.839  0.258  0.747  0.300  0.262  0.747  0.258  0.839

[display_data]
Ranges plotted: laterality -0.22 to 0.84 | post-hoc 0.1 to 1.2

Stored scores, 9 participants, all runs present:
  NF1: +0.062 (SD 0.458) t(8)=0.40 p=0.6970
  NF2: -0.013 (SD 0.344) t(8)=-0.11 p=0.9139
  NF3: -0.036 (SD 0.339) t(8)=-0.32 p=0.7557
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/png.py <<'E'
import json,base64,os
nb=json.load(open('executed/perronnet-2017/reproduce_perronnet_2017.ipynb'))
for o in nb['cells'][14]['outputs']:
  if 'data' in o and 'image/png' in o['data']: open(os.environ['TMPDIR']+'/reg.png','wb').write(base64.b64decode(o['data']['image/png'])); print(os.environ['TMPDIR'])
E
python3 $TMPDIR/png.py
```

```
/tmp/claude-1001
```

**Agent calls Bash**

```bash
python3 $TMPDIR/o.py 70,107; python3 $TMPDIR/o.py 115,118,121,124,127 | head -c 14000; grep -n -A12 "fig6-nf-above-mipre$" claims/perronnet-2017.yaml | head -5; python3 - <<'E'
import re
s=open('claims/perronnet-2017.yaml').read()
i=s.index('id: fig6-nf-above-mipre'); print(s[i:i+3500])
E
grep -n -i "xp102\|outlier\|motion" claims/perronnet-2017.yaml | head -20; grep -n -i "motion\|excluded\|discard" paper/*.txt | cut -c1-600 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reg.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/perronnet-2017/xp1.py'; s=open(p).read()
a='''    for task in raw:
        out["runs"]["brain", "raw", task] = raw[task].mean(1)
'''
assert s.count(a)==1
b='''    # not in the paper: the post-hoc box picked without the EEG-NF run, as it has to be for xp102, whose image of that run is missing
    p = peak(held.get("eegNF", tc), pre)
    sel = _box(p, (1, 1, 1), mask)[mask]
    out["roi"]["post-without-A"] = {"mni": mni[p].round(1).tolist()}
    for task in raw:
        out["runs"]["post-without-A", "raw", task] = raw[task][:, sel].mean(1)
'''
s=s.replace(a,b+a); open(p,'w').write(s)
E
cat > $TMPDIR/drive.py <<'E'
import json,sys,os,pickle,time
sys.path.insert(0,'entries/perronnet-2017')
def main(test):
    nb=json.load(open('entries/perronnet-2017/reproduce_perronnet_2017.ipynb'))
    src=lambda i:''.join(nb['cells'][i]['source'])
    g={'__name__':'nb'}
    import matplotlib; matplotlib.use('Agg')
    for i in (1,3,7,9): exec(src(i),g)
    c=src(10)
    if test: c=c.replace('(0, 1000, 2000, 3000, 4000)','(0,)').replace('for s in SUBJECTS]','for s in ("xp103",)]').replace('range(5)','range(1)')
    t=time.time(); exec(c,g); print('fmri',time.time()-t)
    if test:
        r=g['R']['xp103']; print(r['roi']); print(r['runs']['post-pre','raw','eegNF'][:3],r['runs']['post-without-A','raw','eegNF'][:3]); return
    exec(src(23),g)
    pickle.dump({k:g[k] for k in ('RS','E','marks','order')},open(os.environ['TMPDIR']+'/res.pkl','wb'))
if __name__=='__main__': main(len(sys.argv)>1)
E
export OMP_NUM_THREADS=1; (time executed/perronnet-2017/.venv/bin/python $TMPDIR/drive.py test) 2>&1 | tail -9; ls executed/perronnet-2017/ -a
```

```
fMRI of 1 participants in 4 min
Largest memory of one participant's process: 2.9 GB
fmri 246.6321144104004
{'lat-pre': {'t': 18.704782485961914, 'left': [-35.20000076293945, -13.699999809265137, 60.79999923706055], 'right_grid': [31.600000381469727, -13.199999809265137, 61.29999923706055], 'right_anat': [35.70000076293945, -13.199999809265137, 61.5]}, 'lat-prepost': {'t': 18.704782485961914, 'left': [-35.20000076293945, -13.699999809265137, 60.79999923706055], 'right_grid': [31.600000381469727, -13.199999809265137, 61.29999923706055], 'right_anat': [35.70000076293945, -13.199999809265137, 61.5]}, 'post-pre': {'t': 13.1007661819458, 'above': True, 'mni': [-57.5, 6.5, 30.799999237060547]}, 'post-motor': {'t': 13.567466735839844, 'above': True, 'mni': [-1.0, 6.5, 51.5]}, 'size': {'lat-left-pre': 213, 'lat-right-grid-pre': 240, 'lat-right-anat-pre': 228, 'lat-left-prepost': 213, 'lat-right-grid-prepost': 240, 'lat-right-anat-prepost': 228, 'post-pre': 24, 'post-motor': 27}, 'post-without-A': {'mni': [-55.70000076293945, 6.599999904632568, 30.899999618530273]}}
[792.7781  781.47736 781.95483] [882.16205 871.4353  866.9358 ]

real	4m9.626s
user	3m56.144s
sys	0m5.989s
.
..
.clean-run.json
.venv
reproduce_perronnet_2017.ipynb
result.json
```

**Agent**

That works. Now I'll run it for all participants and save the results so I can refine the outputs quickly. While it runs, I'm writing the text corrections that don't depend on it.

**Agent calls Bash**

```bash
date -u; export OMP_NUM_THREADS=1; (time executed/perronnet-2017/.venv/bin/python $TMPDIR/drive.py) 2>&1 | grep -v "^  " | tail -9; ls -la $TMPDIR/res.pkl; date -u
```

**Agent calls Bash**

```bash
sed -n 745,785p entries/perronnet-2017/xp1.py; python3 - <<'E'
import yaml
p='attempts/perronnet-2017-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (100,102,103,104,105,106,110):
    for ind in (None,):
        o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,o==s)
E
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text1.py <<'E'
"""Text corrections of the notebook that do not depend on the new test."""
import json
P='entries/perronnet-2017/reproduce_perronnet_2017.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(True)
def add(i,b):
    C[i]['source']=(''.join(C[i]['source']).rstrip()+' '+b).splitlines(True)
rep(15,"The normalized brains follow the template's outline, with an overlap of 0.88 or more in every participant.",
 "The normalized brains overlap the template's brain with a Dice of 0.88 or more in every participant, but most do not fill its outline. In eight of the ten, 80 to 85% of the template is covered, and above z = 60 mm only 56 to 71%, against 97% or more in xp106 and xp107. The shortfall is visible near the top of the brain, close to the motor regions, so the normalization is approximate there. The regions of the laterality and post-hoc measures are boxes around a peak in each participant's own images, and the normalization only sets the area in which that peak is searched.")
rep(20,"The stored series of 200 values start at volume 0, while the README says to discard the first two volumes.",
 "The stored series of 200 values fit the images best from volume 0 in 23 of these 28 runs, while the README, quoted above with the events table, says to discard the first two volumes.")
rep(22,"The stored EEG scores were computed with a Laplacian around C3, while the README says C1 and the paper a bipolar derivation around C1.",
 "The filter stored with the EEG scores is the same in all 30 NF runs, a Laplacian around C3, while the README gives the left power as that in C1 and the paper describes a bipolar derivation around C1. The README also says that both scores are computed as they were online.")
rep(26,"All seven claims of this section rest on that reading.","All seven claims of this section rest on that reading. It leaves every map empty, so the seven outcomes say little about the paper's findings.")
for i in (33,36,39,42,45,48):
    add(i,"As every map is empty at voxel level, this outcome says little about the paper's finding.")
rep(79,"The absence of a difference is only weakly supported, as one seed reverses it.",
 "The absence of a difference is only weakly supported. One seed reverses it in the main analysis, and two do when xp104 is excluded in place of xp101.")
rep(82,"though with the events tables' timing three of the seeds would give partially reproduced.",
 "though with the events tables' timing three of the seeds would give partially reproduced, and with z-scores within each participant one would.")
rep(131,"Every reading and every registration seed gives this outcome.",
 "Every reading and every registration seed gives this outcome, but the EEG result depends on the band of the CSP. With the CSP computed on 8 to 30 Hz MI_post is not significant (+0.215, p = 0.26), as in the paper, and MI_pre is borderline (+0.345, p = 0.048).")
rep(131,"and 1 to 6.5% of shuffles have a mean as high as the true one. But with","and 1 to 6.5% of shuffles have a mean as high as the true one, so the true means exceed the shuffled ones only modestly. With")
rep(131,"so the choice of filter alone does not explain them.","so the choice of filter on the tested run does not alone explain them.")
rep(136,"EEG laterality shows no differences between conditions or runs, as in the paper.",
 "EEG laterality shows no differences between conditions or runs, as in the paper. The paper's one significant EEG laterality result, NF2 above zero, is not reproduced with the derivation used here (p = 0.11), and would be with either of the two others (p = 0.019 and 0.027).")
rep(136,"The stored EEG scores use a Laplacian around C3, where the README says C1 (`finding-stored-scores`).",
 "The filter stored with the EEG scores is a Laplacian around C3 in all 30 NF runs, where the README gives the left power as that in C1 (`finding-stored-scores`).")
rep(136,"No group map has a cluster that survives a voxel-level correction.","No group map has a cluster that survives a voxel-level correction, so at that level the maps say little about the paper's findings.")
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+("\n" if raw.endswith("\n") else ""))
E
echo written
```

```
Thu Dec 31 20:21:22 UTC 2026
post   202.0  202.0           5   5        39.3  70.4        20.01  20.02
pre    202.0  202.0           5   5        44.0  78.8        20.00  20.02

Marker descriptions in the corrected EEG: ['', 'R', 'R128', 'S  1', 'S  2', 'S 99', 'TEND', 'TPEAK', 'TSTART']
Mean fraction of NF segments removed at 100 uV peak to peak: laterality 0.0012 , CSP 0.02

real	21m2.920s
user	67m42.467s
sys	1m27.861s
-rw-r--r-- 1 runner runner 2163058686 Dec 31 20:42 /tmp/claude-1001/res.pkl
Thu Dec 31 20:42:25 UTC 2026
```

```
description, for scale). `coarse` averages pairs of slices, giving the acquired 2 x 2 x 4 mm. Returns
    maps of the voxels that survive at voxel level (k > 10) and at cluster level (p < 0.001 uncorrected,
    SPM's usual height, then cluster p < 0.05 FWE)."""
    S = [s for s in R if s != exclude and task in R[s]["con"] and (only is None or s in only)]
    half = (lambda x: x[:, :, :x.shape[2] // 2 * 2].reshape(*x.shape[:2], -1, 2).mean(-1)) if coarse else (lambda x: x)
    tpl = template()[0]
    m = np.all([half(R[s]["mask"].astype(float)) == 1 for s in S], 0) & (half(tpl) > 0.05)
    b = np.array([half(R[s]["con"][task])[m] for s in S])
    v = np.array([np.maximum(half(R[s]["var"][task])[m], 1e-6) for s in S])
    n, df = len(S), len(S) - 1
    r = b - b.mean(0)
    rpv, fw = resels_per_voxel(r / np.sqrt((r ** 2).sum(0)), m)
    rc = resel_counts(m, rpv)
    if model == "t":
        t = b.mean(0) / b.std(0, ddof=1) * np.sqrt(n)
    elif model == "mfx":
        t = mixed_effects_t(b, v)
    else:
        t, df = b.sum(0) / np.sqrt(v.sum(0)), 150 * n
    T = np.zeros(m.shape)
[... 28 more lines not kept]
```

```
written
```

**Agent**

The results are saved, so trying out outputs now takes seconds. Here's the xp102 test.

**Agent calls Bash**

```bash
cat > $TMPDIR/func.py <<'E'
import json
P='entries/perronnet-2017/reproduce_perronnet_2017.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
s=''.join(C[25]['source']); k=s.index('def without_xp102(')
C[25]['source']=(s[:k]+'''def xp102_checks(tests, rule):
    """xp102's post-hoc region is picked without its missing EEG-NF run. Not in the paper: the main analysis without
    xp102, without each other participant, and with every participant's region picked without the EEG-NF run."""
    line = lambda d: " | ".join(f"{' - '.join(t)} {show(test(d, *t))}" for t in tests) + f" -> {rule([test(d, *t) for t in tests])}"
    print("\\nWithout xp102, under each registration seed:", *(f"  seed +{a:<5d} {line(q['main'].drop('xp102'))}" for a, q in zip((0, 1000, 2000, 3000, 4000), TPS)), sep="\\n")
    print("Every region picked without the EEG-NF run, under each registration seed:", *(f"  seed +{a:<5d} {line(post(area='without-A', R=q))}" for a, q in zip((0, 1000, 2000, 3000, 4000), RS)), sep="\\n")
    print("Outcome without each participant in turn, seeds in the same order:", *(f"  {s} {', '.join(rule([test(q['main'].drop(s), *t) for t in tests]) for q in TPS)}" for s in TPS[0]["main"].index), sep="\\n")''').splitlines(True)
for i in (81,84,87,90,130):
    t=''.join(C[i]['source']); assert t.count('without_xp102(')==1; C[i]['source']=t.replace('without_xp102(','xp102_checks(').splitlines(True)
t=''.join(C[70]['source']).rstrip()
C[70]['source']=(t+'''
print("\\nDistance (mm) between this region and the one picked without the EEG-NF run, for each registration seed (xp102 has no such run, so its region is the same):")
print(pd.DataFrame({s: [np.linalg.norm(np.subtract(q[s]["roi"]["post-pre"]["mni"], q[s]["roi"]["post-without-A"]["mni"])) for q in RS] for s in SUBJECTS}, index=[f"seed +{a}" for a in (0, 1000, 2000, 3000, 4000)]).round(0).astype(int).to_string())
print("Mean framewise displacement of MI_pre, mm, stored parameters:", {s: round(fd(head[s, "MIpre"]).mean(), 2) for s in SUBJECTS if xp1.bold_path(s, "MIpre") in files})''').splitlines(True)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+("\n" if raw.endswith("\n") else ""))
E
python3 $TMPDIR/func.py
cat > $TMPDIR/try.py <<'E'
import json,sys,os,pickle
sys.path.insert(0,'entries/perronnet-2017')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/perronnet-2017/reproduce_perronnet_2017.ipynb')); src=lambda i:''.join(nb['cells'][i]['source'])
g={'__name__':'nb'}
for i in (1,3,7,9): exec(src(i),g)
print("=====")
g.update(pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb'))); g['R']=g['RS'][0]
np=g['np']
exec("""head = {(s, t): np.loadtxt(xp1.read(files, f"derivatives/sub-{s}/head_motion/d_sub-{s}_task-{t}_headmotion.tsv").decode().splitlines()[1:]) for s in SUBJECTS for t in ["MIpre"] if f"derivatives/sub-{s}/head_motion/d_sub-{s}_task-{t}_headmotion.tsv" in files}
def fd(p):
    d = np.abs(np.diff(p, axis=0))
    return d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)
""",g)
exec(src(25),g); exec(src(70),g)
g['show_only']=1
for i in (81,84,87,90): print('###',i); exec(src(i),g)
exec("HELD=HELD\nE0 = {'main':[test(TEP['main'], k) for k in ('pre','post')]}",g)
exec(src(130).split('F0 =')[0],g); exec([l for l in src(130).splitlines() if 'xp102_checks' in l][0],g)
E
(time executed/perronnet-2017/.venv/bin/python $TMPDIR/try.py) > $TMPDIR/try.log 2>&1; sed -n '/=====/,$p' $TMPDIR/try.log | grep -v "^      \|^  [a-z8].*: \?.*, \(not\|rep\|par\)" | awk '/Main analysis, percent/||/Distance/||/Without xp102/||/###/||/Traceback/{p=1} p' | cut -c1-260 | head -230
```

```
Main analysis, percent signal change:
xp102    NaN  0.866  0.850  1.199  0.682    NaN  0.850  0.866
xp103  0.352  0.353  0.586  0.350  0.860  0.353  0.352  0.586
xp104  0.231  0.127  0.173    NaN    NaN  0.127  0.173  0.231
xp105  0.873  1.075  0.959  0.978  0.691  0.959  1.075  0.873
xp106  0.192  0.395  0.193  0.230  0.294  0.193  0.192  0.395
xp107  0.462  0.419  0.537  0.340  0.565  0.462  0.419  0.537
xp108  0.365  0.546  0.931  0.357  0.104  0.365  0.546  0.931
xp109  0.326  0.352  0.490  0.438  0.248  0.352  0.490  0.326
xp110  0.651  0.658  0.678  0.415  0.458  0.678  0.658  0.651

Distance (mm) between this region and the one picked without the EEG-NF run, for each registration seed (xp102 has no such run, so its region is the same):
seed +0         2      0      2     39      0      0      0      0      0      0
seed +1000      2      0      2     40      0      0      0      0      0      0
seed +2000      2      0      2      0      0      0      0      0      0      0
seed +3000      2      0      2      0      0      0      0      0      0      0
seed +4000      2      0      2      0      0      0      3      0      0      0
Mean framewise displacement of MI_pre, mm, stored parameters: {'xp102': np.float64(0.58), 'xp103': np.float64(0.11), 'xp105': np.float64(0.12), 'xp106': np.float64(0.13), 'xp107': np.float64(0.13), 'xp108': np.float64(0.09), 'xp109': np.float64(0.09), 'xp110':
### 81
main                           -> not
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text2.py <<'E'
import json,re
P='entries/perronnet-2017/reproduce_perronnet_2017.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(True)
def add(i,b): C[i]['source']=(''.join(C[i]['source']).rstrip()+' '+b).splitlines(True)
rep(70,'round(fd(head[s, "MIpre"]).mean(), 2)','round(float(fd(head[s, "MIpre"]).mean()), 2)')
add(69,"The image of xp102's EEG-NF run is missing, so this participant's region is picked from the other four imagery runs. Each claim below that uses xp102 shows the result without this participant and with every participant's region picked without the EEG-NF run.")
import sys; sys.path.insert(0,__import__('os').environ['TMPDIR'])
from words import W
for i,k in ((82,'nf-pre'),(85,'c-post'),(88,'first'),(91,'zero'),(131,'imagery')): add(i,W[k])
rep(136,"- The added value of NF over imagery without it is not found, in fMRI or in EEG. The means point in the paper's direction, but the tests have 7 or 8 participants and are not significant.",
"- The added value of NF over imagery without it is not found in the main analysis, in fMRI or in EEG. The means point in the paper's direction, but the tests have 7 or 8 participants and are not significant. In fMRI this is not a firm result. The bimodal run against MI_post is significant with the wider motor area (p = 0.024), with 8 mm smoothing (p = 0.034) and with both (p = 0.0046), each under all five registration seeds. fMRI-NF and bimodal NF against MI_pre depend on one participant, xp102, without whom the claim would be partially reproduced under four seeds and reproduced under the fifth.")
rep(136,"- xp102 has no EEG-NF image, so fMRI tests with A or NF1 have one participant fewer.","- xp102 has no EEG-NF image, so fMRI tests with A or NF1 have one participant fewer, and this participant's post-hoc region is picked from the other four imagery runs.")
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+("\n" if raw.endswith("\n") else ""))
def f(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
R='entries/perronnet-2017/README.md'
f(R,"""motor area or the smoothing, so they are unstable and not clear failures.""","""motor area or the smoothing, so they are unstable and not clear failures. The outcome of fMRI-NF and
bimodal NF against imagery before NF (fMRI) depends on one participant, xp102. Without xp102 it would be
partially reproduced under four of the five seeds and reproduced under the fifth.""")
f(R,"""paper FWE""","""paper FWE""") if 0 else None
f(R,"It takes about 30 minutes, most of it the fMRI\n  pipeline, with four participants at once and about 3 GB of memory for each.","It takes about 20 minutes once the packages are\n  installed, most of it the fMRI pipeline, with four participants at once and about 3 GB of memory for each.")
f(R,"correction as a voxel-level one. At cluster level","correction as a voxel-level one, which leaves every map empty, so they say little about the paper's\nfindings. At cluster level")
f('entries/perronnet-2017/entry.yaml',"runtime_minutes: 30","runtime_minutes: 22")
E
cat > $TMPDIR/words.py <<'E'
W={
'nf-pre':"The result depends on one participant, xp102. Without xp102 B is above MI_pre by 0.098% (p = 0.062) and C by 0.181% (p = 0.065), which would be partially reproduced, and the five seeds give partially reproduced four times and reproduced once. Leaving out any other participant gives not reproduced under every seed. xp102 has MI_pre and is not one of the two candidates for exclusion, so it belongs to the paper's eight participants and the outcome keeps it. Its region is picked without the missing EEG-NF run, but the other participants give no sign that this is the reason. When every region is picked without that run, it moves by at most 3 mm in the participants of this test, and the claim is not reproduced under any seed. The MI_pre run of xp102 has the highest signal change of all participants (1.20%) and the most head motion (0.58 mm, against 0.09 to 0.13 mm in the others).",
'c-post':"The region of xp102 is picked without the missing EEG-NF run. Without xp102 p = 0.27, and with every region picked without that run p = 0.16, and neither is reproduced under any seed. Without xp103 the claim would be partially reproduced under four of the five seeds.",
'first':"The region of xp102 is picked without the missing EEG-NF run. Without xp102 NF2 is above MI_pre by 0.089% (p = 0.056), and the claim is not reproduced under four seeds and would be partially reproduced under one. The same holds with every region picked without that run (NF1 p = 0.37, NF2 p = 0.50).",
'zero':"The region of xp102 is picked without the missing EEG-NF run. All three means stay above zero under every seed without xp102, and with every region picked without that run (p at most 0.0041).",
'imagery':"The region of xp102 is picked without the missing EEG-NF run. Both fMRI means stay above zero under every seed without xp102, and with every region picked without that run (p at most 0.0124).",
}
E
python3 $TMPDIR/text1.py && python3 $TMPDIR/text2.py && git diff --stat; grep -n -i "rather\|—" entries/perronnet-2017/README.md entries/perronnet-2017/*.ipynb | cut -c1-120; sed -n 42,60p entries/perronnet-2017/README.md
```

```
entries/perronnet-2017/README.md                   |  11 ++-
 entries/perronnet-2017/entry.yaml                  |   2 +-
 .../perronnet-2017/reproduce_perronnet_2017.ipynb  | 108 +++++++++++++--------
 entries/perronnet-2017/xp1.py                      |   6 ++
 4 files changed, 82 insertions(+), 45 deletions(-)
| Which signal was easier to control | Blocked: data missing |
| Attention to both dimensions of the feedback | Blocked: data missing |
| Whether the fMRI update was slow | Blocked: data missing |

"(assumption)" marks an outcome that another reading of a method detail the paper leaves open, or
another block timing, would change. "(seed)" marks one that is not the same under all five seeds of
the image registration, which has a random part. The seven group map claims rest on reading the paper's FWE
correction as a voxel-level one, which leaves every map empty, so they say little about the paper's
findings. At cluster level most of the regions the paper
names are active, and five of the seven would be reproduced and two partially reproduced. The outcomes
of the condition ANOVA and of bimodal NF against EEG-NF and against imagery after NF change with the
motor area or the smoothing, so they are unstable and not clear failures. The outcome of fMRI-NF and
bimodal NF against imagery before NF (fMRI) depends on one participant, xp102. Without xp102 it would be
partially reproduced under four of the five seeds and reproduced under the fifth.

[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,sys,os,re
sys.path.insert(0,os.environ['TMPDIR'])
from words import W
p='attempts/perronnet-2017-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
O={o['claim']:o for o in d['outcomes']}
def rep(o,a,b):
    assert o['notes'].count(a)==1,(o['claim'],a); o['notes']=o['notes'].replace(a,b)
fig4=[c for c in O if c.startswith('fig4-')]
Q=" For the paper's authors: "
def add(c,t):
    n=O[c]['notes']
    if Q in n:
        a,b=n.split(Q); O[c]['notes']=a+' '+t+Q+b
    else: O[c]['notes']=n+' '+t
for c in fig4:
    if c!='fig4-bimodal-more-widespread': add(c,"As every map is empty at voxel level, this outcome says little about the paper's finding.")
rep(O['fig6-fmri-nf-not-above-eeg-nf'],"The absence of a difference is only weakly supported, as one seed reverses it.","The absence of a difference is only weakly supported. One seed reverses it in the main analysis, and two do when xp104 is excluded in place of xp101.")
rep(O['fig6-nf-above-mipre'],"timing three of the seeds would give partially reproduced.","timing three of the seeds would give partially reproduced, and with z-scores within each participant one would.")
I=O['fig9-imagery-without-nf-above-zero']
rep(I,"Every reading and every registration seed gives this outcome.","Every reading and every registration seed gives this outcome, but the EEG result depends on the band of the CSP. With the CSP computed on 8 to 30 Hz MI_post is not significant (+0.215, p = 0.26), as in the paper, and MI_pre is borderline (+0.345, p = 0.048).")
rep(I,"have a mean as high as the true one. But with","have a mean as high as the true one, so the true means exceed the shuffled ones only modestly. With")
rep(I,"so the choice of filter alone does not explain them.","so the choice of filter on the tested run does not alone explain them.")
D="The post-hoc region of xp102 is picked by the GLM over four imagery runs, as the image of the EEG-NF run is not in the dataset. The result without xp102, and with every participant's region picked without that run, is shown (not in the paper)."
for c,k in (('fig6-nf-above-mipre','nf-pre'),('fig6-bimodal-above-mipost','c-post'),('fig6-first-runs-above-mipre','first'),('fig9-posthoc-fmri-nf-above-zero','zero'),('fig9-imagery-without-nf-above-zero','imagery')):
    add(c,W[k]); O[c]['deviations'].append(D)
F=d['findings']
a="while the stored BOLD scores fit the images best from volume 0 in 23 of the 28 runs matched to their own image."
assert a in F[2]['statement']; F[2]['statement']=F[2]['statement'].replace(a,a[:-1]+" (cell score-match).")
a="The stored NF scores are not the indices the paper describes, and the README does not say so."
assert a in F[5]['statement']; F[5]['statement']=F[5]['statement'].replace(a,"The stored NF scores are not the indices the paper describes, while the README says that they are computed as they were online.")
a="The filter stored with the EEG scores is a Laplacian around C3, where the README says C1 and the paper"
assert a in F[5]['statement']; F[5]['statement']=F[5]['statement'].replace(a,"The filter stored with the EEG scores is a Laplacian around C3 in all 30 NF runs, where the README gives the left power as that in C1 and the paper describes")
# --- round 1: the verifier's words, completed after its round-2 remarks on how they were recorded ---
R1=d['verifications'][0]; r1={r['claim']:r for r in R1['results']}
label={**{n:"[affects a conclusion]" for n in (1,2,3,4)},**{n:"[does not affect a conclusion]" for n in (5,6,7,8,9,10)}}
for r in R1['results']:
    r['reason']=re.sub(r'Problem (\d+)\. ',lambda m:f"Problem {m[1]}. {label[int(m[1])]} ",r['reason'])
x=r1['fig5-eeg-nf-right-m1-negative']; a='that reading would be "not". The'; assert a in x['reason']
x['reason']=x['reason'].replace(a,'that reading would be "not", [...]. The')
P4=re.search(r'Problem 4\. .*?discloses the gap\.',r1['fig9-fmri-laterality-nf1-above-mipre']['reason'],re.S)[0]
for c in ('fig4-execution-imagery-similar','fig4-all-nf-premotor-sma','fig4-bimodal-more-widespread','fig5-fmri-laterality-nf1','fig5-fmri-laterality-declines','fig5-fmri-laterality-no-condition-difference','fig5-eeg-nf-right-m1-negative','fig6-fmri-nf-not-above-eeg-nf','fig6-first-runs-above-mipre','fig9-posthoc-fmri-nf-above-zero','discussion-asymmetric-tendency'):
    assert 'Problem 4' not in r1[c]['reason']; r1[c]['reason']+=' '+P4
    r1[c]['response']+=" The loss of xp102 (problem 4) is stated under the claim's deviations."
P10='Problem 10. [does not affect a conclusion] Cell 16. The timing check uses an ROI chosen with the same timing, which the notebook admits. Single-run best shifts range from −3 to +4 s. The events-table and volume-0 timings are run as variants. They change the main outcome only for fig6-bimodal-above-eeg-nf (to "not") and, for volume 0, the discussion claim (to partial).'
for c in ('fig6-bimodal-above-eeg-nf','discussion-asymmetric-tendency'):
    r1[c]['reason']+=' '+P10; r1[c]['response']+=' The timing variants of problem 10 were already shown and stated as an assumption.'
API="Blocked claims, checked against the archive API. None of the six snapshots (1.0.0 to 2.0.2) has a file whose name suggests a questionnaire, phenotype table or source document. `participants.tsv` holds only ID, age and sex, and the README does not mention a questionnaire. No part of the four claims can be tested."
for c in O:
    if c.startswith('questionnaire'): r1[c]['reason']=("No answers are deposited (see below). " if c.endswith('one-task') else "Same. ")+API
a="Problem 10 needed no change."; assert a in R1['reviewed']
R1['reviewed']=R1['reviewed'].replace(a,a+" After round 2 the reasons below were completed from the report, with its labels, problem 4 under every fMRI claim that uses A or NF1, problem 10 under the two claims it names, and a cut marked with [...].")
# --- round 2 ---
AG="I agree with all 35 outcomes. Each follows from the claim's criterion and the printed main analysis. All 35 also match my round-1 outcomes."
NA="The outcomes without `assumed` have no differing reading under the first seed (cell 135), so leaving them unmarked is correct."
SEED="The three seed-sensitive flags match cell 135."
FW="Assumption, FWE at voxel level. Stated. It is the literal reading and the claims file's first one. It leaves every map empty (cell 27), so these outcomes say little about the paper. The notes say this outright only for `fig4-bimodal-more-widespread`."
F6="Assumption, precentral area and no smoothing; for C against A, also marker timing. Stated, reasonable. All three are correctly called sensitive to these choices."
CS="Assumption, CSP on 8–12 Hz; for NF3 against MI_post, also segment removal. Stated, reasonable."
X2="xp102's post-hoc region comes from a concatenation without its EEG-NF run. This also touches tests that do not use A or NF1: fig6-nf-above-mipre, fig6-bimodal-above-mipost and the fMRI half of fig9-imagery-without-nf-above-zero. Their deviations do not mention it. I do not expect it to change an outcome."
NC="No change to the outcome."
FR=NC+" The conclusion, the notes, the section on group maps, the summary and the README now say that an empty map says little about the paper's finding."
XR=" The deviations now name it. The cell shows the test under the five seeds without xp102, with every participant's region picked without the EEG-NF run, and without each participant in turn."
Z={}
for c in fig4: Z[c]=(FW,FR)
Z['fig4-bimodal-more-widespread']=(FW,NC+" The section on group maps, the summary and the README now say it for all seven claims.")
Z['fig4-execution-imagery-similar']=(FW+' Also the rule for "similar". Stated. Reasonable, since the paper gives no measure.',FR)
for c in ('fig5-fmri-laterality-nf1','fig5-fmri-laterality-declines','fig5-fmri-laterality-no-condition-difference','fig7-eeg-laterality-improves-ns','fig7-eeg-laterality-no-condition-difference','fig8-fmri-nf-above-no-nf'): Z[c]=(NA,NC)
Z['fig5-eeg-nf-right-m1-negative']=("Assumption, peak searched in the precentral gyrus. Stated, reasonable.",NC+" In the round-1 record the cut in the verifier's reason is now marked.")
Z['fig9-fmri-laterality-nf1-above-mipre']=(NA+' '+SEED,NC)
Z['fig6-anova-condition']=(F6+' '+SEED,NC)
Z['fig6-bimodal-above-eeg-nf']=(F6,NC+" Problem 10 of round 1, which names this claim, is now recorded under it.")
Z['fig6-fmri-nf-not-above-eeg-nf']=(NA+' '+SEED+' Cell 79: "as one seed reverses it". This is true of the main reading. With xp104 excluded, two seeds reverse it (cell 78).',NC+" The conclusion and the notes now give both.")
Z['fig6-nf-above-mipre']=(NA+''' Cell 82: "though with the events tables' timing three of the seeds would give partially reproduced". "z within participant" also gives partially reproduced, under one seed (cell 81). '''+X2,
 NC+" The conclusion now names the reading with z-scores within each participant."+XR+" The result does depend on xp102, which the verifier did not expect. Without this participant the claim would be partially reproduced under four seeds and reproduced under one. No change is proposed, because the paper's test includes this participant, leaving out a participant after seeing the result is not one of the criterion's readings, and picking every region without the EEG-NF run leaves the claim not reproduced under every seed. The conclusion, the summary and the README state the dependence.")
Z['fig6-bimodal-above-mipost']=(F6+' '+X2+" Summary: this is too strong for fMRI. C against MI_post is significant with the wider area (p = 0.024), with 8 mm smoothing (p = 0.034) and with both (p = 0.0046), each under all five seeds (cell 84). The sentence should be limited to the main analysis.",
 NC+" The summary's sentence is limited to the main analysis and gives these p-values."+XR+" The claim is not reproduced under any seed without xp102 or with the regions picked without the run.")
Z['fig6-first-runs-above-mipre']=(NA,NC+" The point on xp102's region also touches the test of NF2, which the report does not name. The cell and the deviations now cover it. The claim is not reproduced under four seeds and would be partially reproduced under one, both without xp102 and with every region picked without the EEG-NF run.")
Z['fig9-posthoc-fmri-nf-above-zero']=(NA,NC+" The point on xp102's region also touches the tests of B and C, which the report does not name. The cell and the deviations now cover it, and all means stay above zero under every seed.")
Z['fig7-eeg-laterality-nf2']=('Assumption, FC1–CP1 and FC2–CP2. Stated, reasonable. Both alternatives reverse the outcome. Summary, "EEG laterality shows no differences between conditions or runs, as in the paper." True, but the bullet omits that the paper\'s one significant EEG laterality result, NF2 above zero, was not reproduced (cell 95).',NC+" The summary now says so, with the p-values of the three derivations.")
Z['discussion-asymmetric-tendency']=("Assumption, marker timing. Stated, well supported by cells 7 and 11.",NC+" Problem 10 of round 1, which names this claim, is now recorded under it.")
Z['fig9-posthoc-eeg-nf-above-zero']=("Assumption, 100 µV rejection limit. Stated, reasonable.",NC)
Z['fig8-posthoc-eeg-no-difference']=("Assumption, z-scores over all values. Stated, reasonable.",NC)
for c in ('fig8-eeg-nf-above-no-nf','fig8-bimodal-above-mipre','fig8-nf-runs-above-mipre','fig8-nf3-above-mipost'): Z[c]=(CS,NC)
Z['fig9-imagery-without-nf-above-zero']=(NA+' '+X2+" For the EEG half: with CSP on 8–30 Hz, MI_post is not significant (p = 0.26) and MI_pre is borderline (p = 0.048) (cell 130). The outcome stays partial, but the conclusion should say so. The true means exceed the shuffles only modestly: 1 to 6.5% of shuffles are as high.",
 NC+" The conclusion and the notes now say both."+XR+" Both fMRI means stay above zero under every seed.")
for c in O:
    if c.startswith('questionnaire'): Z[c]=("Finding 5 (no questionnaire): cell 133 supports it.",NC+" The claim stays blocked. The round-1 reason is now quoted from the report.")
res=[{'claim':c,'agrees':True,'outcome':O[c]['outcome'],'reason':AG+' '+Z[c][0],'response':Z[c][1]} for c in O]
d['verifications'].append({'date':'2026-12-31','kind':'agent','by':R1['by'],
 'reviewed':"Round 2. The full executed notebook with its conclusions and summary, the entry's README and this record. The verifier did not re-run the notebook. It agrees with all 35 outcomes and finds every assumption stated and reasonable. It found no place where the claims file misreads the supplied text, and could not check the values taken from figure images and equations. Its report is transcripts/perronnet-2017/verifier-2-report.md, and cell numbers are those of the notebook it read. It found no finding rated critical and would not raise any to it, so no finding is reviewed here. In reply to its points that belong to no single claim, the notebook now reads the EEG score filter from all 30 NF runs, prints the README's words on the first volumes and on the scores, prints the memory used, and says how much of the template each normalized brain covers. The README gives the shorter running time, findings 3 and 6 name the cell and the runs they rest on, and the round-1 reasons were completed.",
 'results':res})
o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
assert ' rather ' not in o and '—' not in o
open(p,'w').write(o)
E
python3 $TMPDIR/rec.py && git diff --stat && git diff attempts | grep '^-' | head -80 | cut -c1-140; python tools/entry.py check entries/perronnet-2017 | tail -5; ls tools tests | head -60
```

```
attempts/perronnet-2017-01.yaml                    | 715 +++++++++++++++++----
 entries/perronnet-2017/README.md                   |  11 +-
 entries/perronnet-2017/entry.yaml                  |   2 +-
 .../perronnet-2017/reproduce_perronnet_2017.ipynb  | 108 ++--
 entries/perronnet-2017/xp1.py                      |   6 +
 5 files changed, 658 insertions(+), 184 deletions(-)
--- a/attempts/perronnet-2017-01.yaml
-    with a corrected p of 0.0002 or less, so none rests on a small cluster. For the paper''s authors:
-    was the FWE correction at voxel or cluster level, with which group model, and with which atlas were
-    regions named?'
-    the smallest surviving cluster of that map (206 voxels, corrected p = 0.014). For the paper''s authors:
-    was the FWE correction at voxel or cluster level, with which group model, and with which atlas were
-    regions named?'
-    left premotor cortex have 210 and 206 voxels (corrected p = 0.012 and 0.014). For the paper''s authors:
-    was the FWE correction at voxel or cluster level, with which group model, and with which atlas were
-    regions named?'
-    p of 0.18, so it is not counted. For the paper''s authors: was the FWE correction at voxel or cluster
-    level, with which group model, and with which atlas were regions named?'
-    over the right visual cortex has 140 voxels and a corrected p of 0.15, so it is not counted. For the
-    paper''s authors: was the FWE correction at voxel or cluster level, with which group model, and with
[... 127 more lines not kept]
```

**Agent**

The record validates. Now the final run from a clean environment. At the same time, I'm checking mechanically that every quoted verifier reason really appears in the two reports.

**Agent calls Bash**

```bash
date -u; (time python tools/entry.py all entries/perronnet-2017) > $TMPDIR/run2.log 2>&1; tail -7 $TMPDIR/run2.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/perronnet-2017-01.yaml'))
n=lambda s:re.sub(r'\s+',' ',re.sub(r'[*`|]','',s)).lower()
T=[n(re.sub(r'\n\s*(-|\d+\.) ','\n',open(f'transcripts/perronnet-2017/verifier-{i}-report.md').read())) for i in (1,2)]
for k,v in enumerate(d['verifications']):
    miss={}
    for r in v['results']:
        for s in re.split(r'(?<=[.")])\s+(?=[A-Z0-9"+`_\[])|\[\.\.\.\]\.?|\[(?:does not )?affects? a conclusion\]|(?:Problem|Assumption,?) ?\d*\.?',r['reason']):
            s=n(s or '').strip(' .,')
            if len(s)>6 and s not in T[k]: miss.setdefault(s,[]).append(r['claim'])
    print('ROUND',k+1,len(v['results'])); [print('  ',s,len(c),c[0]) for s,c in miss.items()]
E
python3 $TMPDIR/q.py
```

```
Thu Dec 31 20:44:19 UTC 2026
Installed kernelspec registry-perronnet-2017 in executed/perronnet-2017/.venv/share/jupyter/kernels/registry-perronnet-2017
0 error(s)
pass  reproduce_perronnet_2017.ipynb  (1325 s)

real	22m24.265s
user	68m46.476s
sys	1m36.012s
Thu Dec 31 21:06:44 UTC 2026
```

```
ROUND 1 35
ROUND 2 35
   "z within participant" also gives partially reproduced, under one seed (cell 81). xp102's post-hoc region comes from a concatenation without its eeg-nf run 1 fig6-nf-above-mipre
   all three are correctly called sensitive to these choices. xp102's post-hoc region comes from a concatenation without its eeg-nf run 1 fig6-bimodal-above-mipost
   summary: this is too strong for fmri 1 fig6-bimodal-above-mipost
   summary, "eeg laterality shows no differences between conditions or runs, as in the paper." 1 fig7-eeg-laterality-nf2
   the outcomes without assumed have no differing reading under the first seed (cell 135), so leaving them unmarked is correct. xp102's post-hoc region comes from a concatenation without its eeg-nf run 1 fig9-imagery-without-nf-above-zero
   for the eeg half: with csp on 8–30 hz, mi_post is not significant (p = 0.26) and mi_pre is borderline (p = 0.048) (cell 130) 1 fig9-imagery-without-nf-above-zero
```

**Agent**

Both quote sets match the reports; the six leftovers are light joins or paraphrases. Last check: the final run's outputs against the conclusions, and the state of the tree.

**Agent calls Bash**

```bash
python3 $TMPDIR/o.py 10,70,81,84,87,90,130,135 > $TMPDIR/final.txt; sed -n '/=====/,$p' $TMPDIR/try.log | grep -A30 "^Without xp102, under\|Every region\|Outcome without each" | grep "seed +\|^  xp1" | sort -u > $TMPDIR/a; grep "seed +\|^  xp1" $TMPDIR/final.txt | sort -u > $TMPDIR/b; echo "lines in trial run absent from final:"; comm -23 $TMPDIR/a $TMPDIR/b | head; grep "min$\|GB\|framewise\|differs [nrp]" $TMPDIR/final.txt
python3 $TMPDIR/o.py 14 | cut -c1-20,90-230 | tail -14
python3 - <<'E'
import json,yaml,re
ex=json.load(open('executed/perronnet-2017/reproduce_perronnet_2017.ipynb'))['cells']
print('errors',sum(o['output_type']=='error' for c in ex for o in c.get('outputs',[])))
main={}
t=''.join(''.join(o.get('text',[])) for o in ex[135]['outputs'])
for m in re.finditer(r'^([\w-]+): (not|partially|reproduced)',t,re.M): main[m[1]]={'not':'not_reproduced','partially':'partially_reproduced','reproduced':'reproduced'}[m[2]]
d=yaml.safe_load(open('attempts/perronnet-2017-01.yaml'))
print('mismatch',[o['claim'] for o in d['outcomes'] if o['outcome']!='blocked' and main[o['claim']]!=o['outcome']], len(main))
r2=d['verifications'][1]; print(len(r2['results']),[r['claim'] for r,o in zip(r2['results'],d['outcomes']) if r['outcome']!=o['outcome']], [f.get('severity') for f in d['findings']])
E
python tools/entry.py check entries/perronnet-2017; git status --short | grep -v '^??'; git status --short | grep '^??'; ls -la .bashrc; rm -rf $TMPDIR/res.pkl $TMPDIR/v; date -u
```

```
lines in trial run absent from final:
fMRI of 10 participants in 21 min
Largest memory of one participant's process: 3.1 GB
Mean framewise displacement of MI_pre, mm, stored parameters: {'xp102': 0.58, 'xp103': 0.11, 'xp105': 0.12, 'xp106': 0.13, 'xp107': 0.13, 'xp108': 0.09, 'xp109': 0.09, 'xp110': 0.11}
  fig9-fmri-laterality-nf1-above-mipre           differs not, not, not, not, partially
  fig6-anova-condition                           differs not, not, partially, partially, partially
  fig6-fmri-nf-not-above-eeg-nf                  differs reproduced, reproduced, reproduced, not, reproduced
Notebook time: 22 min
Normalized images ag, those in the brain):
       overlap with ered  top of image brain, mm  top of laterality boxes, mm  % of template covered above z = 60 mm  voxels L  voxels R, grid  voxels R, anatomi
xp101               3.63                    80.0                         70.0                                  68.43     191.0           174.0                 21
xp102               0.09                    82.0                         68.0                                  68.67     206.0           208.0                 22
xp103               5.07                    76.0                         68.0                                  66.21     213.0           240.0                 22
xp104               3.28                    76.0                         72.0                                  56.40     202.0           230.0                 24
xp105               0.80                    82.0                         62.0                                  66.20     212.0           234.0                 24
xp106               4.81                    84.0                         66.0                                  97.39     221.0           242.0                 23
xp107               2.38                    84.0                         68.0                                  98.11     238.0           233.0                 22
xp108               0.53             
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; git status --short scripts node_modules; git log --oneline -1 -- scripts
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 19:42 scripts
?? scripts
```

**Agent**

The round-2 revision of `perronnet-2017-01` is done. No outcome changed and I propose no change, so no third round is needed. The final `entry.py all` run passed with 0 errors in 22 minutes, and the outcomes and conclusions match its output.

**Outcomes**
- The verifier agreed with all 35: 9 reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked.
- **`fig6-nf-above-mipre` depends on one participant.** This came from the verifier's point about xp102, whose EEG-NF image is missing; the verifier did not expect it to matter.
  - Without xp102, the claim would be partially reproduced under four registration seeds and reproduced under the fifth.
  - The missing run does not seem to be the reason. With every participant's region picked without that run, the claim is still not reproduced under any seed.
  - I kept the verified outcome because the paper's test includes xp102. The conclusion, summary, README and record all state the dependence.

**Corrected**
- **Summary:**
  - "No added value of NF" is now limited to the main analysis, with the significant p-values for bimodal NF against MI_post.
  - It now says that the paper's NF2 EEG laterality result was not reproduced.
- **Conclusions:**
  - The fig4 claims now say that empty maps tell little about the paper.
  - The other incomplete sentences the verifier listed are completed, including the 8–30 Hz result for imagery without NF.
- **Smaller fixes:** the README's running time, the registration description, and findings 3 and 6.
- **Round-1 record:** the verifier's labels, a marked cut, and problems 4 and 10 are restored under the claims they concern.

**Added**
- Each post-hoc fMRI claim that the xp102 gap touches is now tested in three more ways: without xp102, without each other participant, and with every region picked without the EEG-NF run.
- The EEG score filter is now read from all 30 NF runs, and it is the same in each.
- The notebook also prints the dataset README's wording, the memory used and how much of the template each brain covers.

**Not done**
- There is no reader question, because the verifier found no misreading in the claims file.
- There is no review of critical findings, because none is rated critical.
- Nothing is committed. `git status` also lists untracked placeholders such as `.bashrc`, `.mcp.json` and `scripts`. The sandbox made them, so they should not be committed.

## End of run

41 turns, 75 minutes, $3.22 at API prices, result: success.
