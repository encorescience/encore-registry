# oosterwijk-2017 · author-revise-2 · run 53108839179

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/oosterwijk-2017/verifier-2-report.md; ls -R entries/oosterwijk-2017 transcripts/oosterwijk-2017 questions paper | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Fri Jan  1 08:12:13 UTC 2027
**Basis.** I read the three executed notebooks (code and printed outputs), `sharedstates.py`, the README, the claims file (33 claims) and the attempt record (33 outcomes, 17 findings). I also read my round-1 report, the relevant parts of the paper, and FSL's public `smoothest.cc`. I did not download the data or re-run anything.

Cell prefixes: W = `within_subject_decoding`, O = `optimization_set`, M = `standard_space_maps`. Indices are those of the current notebooks and differ from round 1.

## 1. Outcomes and assumptions

The record has 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked. The README table and all three notebook summary tables match it in outcome, assumption flag and seed flag. **I agree with all 33 outcomes, four of them with low confidence.**

| Claim | Outcome | Verdict |
|---|---|---|
| fig3-self-above-chance | reproduced | Agree (W19). |
| fig3-self-precision-values | reproduced | Agree (W22). Rests on the filter; without one it is partial. |
| fig3-cross-above-chance | reproduced | Agree (W25). |
| fig3-cross-precision-values | not reproduced | Agree (W28). Holds in every row. |
| figs5-self-recall | reproduced | Agree (W31). Rests on the filter. |
| figs5-cross-recall-action-situation | partial | Agree (W34). |
| figs5-cross-interoception-rarely-predicted | partial | Agree (W37). |
| figs6-self-cross-uncorrelated | **reproduced (was not reproduced)** | Agree that the criterion is met, **low confidence** (W40). See below. |
| figs6-cross-scores-two-groups | partial | Agree (W43). Without a filter it is reproduced. |
[... 182 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebdf4787-e5f8-45a0-9f67-39ed2b71b13f/tool-results/b1n07ibb5.txt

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
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebdf4787-e5f8-45a0-9f67-39ed2b71b13f/tool-results/b1n07ibb5.txt; wc -l $F; sed -n '40,420p' $F | head -c 29000
```

```
819 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebdf4787-e5f8-45a0-9f67-39ed2b71b13f/tool-results/b1n07ibb5.txt
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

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

[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl oosterwijk . --include=* 2>/dev/null | grep -v '^./.git/' | head -30; cat entries/oosterwijk-2017/README.md entries/oosterwijk-2017/entry.yaml; wc entries/oosterwijk-2017/*; python - <<'E'
import json
for n in ['within_subject_decoding','optimization_set','standard_space_maps']:
    d=json.load(open(f'entries/oosterwijk-2017/{n}.ipynb'));print(n,len(d['cells']),sum(c['cell_type']=='code' for c in d['cells']))
E
```

```
./papers/keys.yaml
./questions/oosterwijk-2017.yaml
./entries/oosterwijk-2017/sharedstates.py
./entries/oosterwijk-2017/optimization_set.ipynb
./entries/oosterwijk-2017/standard_space_maps.ipynb
./entries/oosterwijk-2017/within_subject_decoding.ipynb
./entries/oosterwijk-2017/README.md
./entries/oosterwijk-2017/entry.yaml
./executed/oosterwijk-2017/.clean-run.json
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/__init__.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/html.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/footnotes.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/__init__.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/table.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/plugins/__pycache__/formatting.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/__init__.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/links.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/emphasis.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/_inline/__pycache__/delimiters.cpython-313.pyc
./executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/mistune/__pycache__/__init__.cpython-313.pyc
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebdf4787-e5f8-45a0-9f67-39ed2b71b13f/tool-results/b1n07ibb5.txt; sed -n '420,640p' $F | head -c 29500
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
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebdf4787-e5f8-45a0-9f67-39ed2b71b13f/tool-results/b1n07ibb5.txt; sed -n '641,819p' $F | head -c 29500; cat questions/oosterwijk-2017.yaml; ls -la executed/oosterwijk-2017 executed; ls attempts/oosterwijk*; git status --short | head
```

```
Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
tested on the claims file, and a later attempt takes up any change.

After the first round, fix what it found, re-run, and hand over the full
executed notebook for the second round. Record each round under
`verifications`, saying what was reviewed. Give the verifier's reasons in its
own words, and what you changed in reply under `response`. An outcome the verifier disagrees
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/oosterwijk-2017-01.yaml; head -c 29000 attempts/oosterwijk-2017-01.yaml
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/oosterwijk-2017-01.yaml | head -c 29500
```

```
1511  17300 114171 attempts/oosterwijk-2017-01.yaml
schema_version: 3
id: oosterwijk-2017-01
datasets:
- archive: openneuro
  id: ds002547
  version: 1.1.0
  doi: 10.18112/openneuro.ds002547.v1.1.0
  relation: primary
paper: doi:10.1093/scan/nsx037
date: 2026-12-31
entry: oosterwijk-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 350 more lines not kept]
```

```
ods, with voxels
    grouped in 30 bins of autocorrelation. FSL was not run.
  - Assumed, a high-pass filter of 100 s, no confound regressors and no temporal derivatives (O1 and O2,
    reading a). The paper, supplement and code do not give them. 100 s is FEAT's default, and the Methods
    name FEAT and report no change to it; they word the design as one double gamma regressor per trial.
    Without a filter or with motion parameters the claim would be reproduced; with derivatives it is not.
  - 3000 iterations a subject for the claim's seed, 600 for the four other seeds and 1500 for the other
    readings, where the paper ran 100 000. The spread over five seeds gives the Monte Carlo error.
  - All claims on the self-to-other analysis use one analysis, with the seed of fig3-self-above-chance.
  assumed: true
- claim: tables3-no-optimization-set-effect
  outcome: not_reproduced
  notebook: within_subject_decoding.ipynb
  output: claim:tables3-no-optimization-set-effect
  notes: 'Held with little certainty. The criterion''s own split cannot be formed, and its result depends
    on who the thirteenth subject is: under the claim''s seed p runs from 0.004 to 0.125 over the eight
    candidates and is below 0.05 for six of them (three to six under the other seeds). The outcome is
    taken from 12 against 8, an assumption with two supports: it is the number the dataset''s files give,
    and the split the authors'' notebook used. The 12 subjects in the set score lower than the 8 outside
    it, by 0.138 (95% interval 0.031 to 0.245; t(18) = -2.71, p = 0.014), with the sign of the paper''s
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 attempts/oosterwijk-2017-01.yaml | head -c 29500
```

```
self-action-vs-interoception
  outcome: partially_reproduced
  notebook: standard_space_maps.ipynb
  output: claim:fig5-self-action-vs-interoception
  notes: 'Four of six regions are present (AG, SMG, lOC, temporo-occipital MTG), in 308 significant voxels;
    MFG and SFG are not. No other label is present. Eight of ten readings agree, and so do the variants.
    It rests on the assumed high-pass filter: without a filter no cluster survives (the largest has 177
    voxels where 234 would be significant), and the claim would be not reproduced. Question for the paper''s
    authors, what high-pass cutoff, confound regressors and derivatives did the first-level models have
    (O1 and O2)? A question on the combination of runs (O5) is among the findings.'
  deviations:
  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
    is done after it, as fMRIPrep was run without. What the distortion correction does to the results
    is not known.
  - FEAT's model and FILM's prewhitening are written in Python after FSL's published methods, with voxels
    grouped in 30 bins of autocorrelation. FSL was not run.
  - Standard space is reached with the dataset's own fMRIPrep transform to MNI152NLin2009cAsym and then
    TemplateFlow's transform from that template to FSL's MNI152 (MNI152NLin6Asym), on the 2 mm grid, where
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 attempts/oosterwijk-2017-01.yaml | head -c 29500
```

```
re 2 says 5000 iterations for the parameter search, the Methods 1000. The
    univariate voxel threshold is printed as 0.005 (z = 2.7), but a one-sided p of 0.005 is z = 2.58.
- kind: code_mismatch
  about: paper
  statement: main.py selects voxels before it standardizes them and scales each class mean by its standard
    deviation, where the Methods standardize first. permute_other_self_analysis.py as deposited fits on
    the self-focused data, so it does not show how the other-to-self permutations of Supplementary Figure
    7 were made.
- kind: methods_unavailable
  about: paper
  statement: Question for the authors, on the first-level models. What was the high-pass cutoff, were
    motion parameters or other confounds added, and were temporal derivatives used? The Methods, supplement
    and code do not say (O1 and O2). Sixteen outcomes change with the answer in this attempt, among them
    the three claims of absence about cross-analysis scores and whether every subject is above chance.
  notebook: within_subject_decoding.ipynb
  output: results
- kind: methods_unavailable
  about: paper
  statement: Question for the authors, on Figure 4. How many permuted runs, and of how many iterations,
    stand behind the average that is subtracted from the weights, and were absolute values taken before
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/d; cat > $TMPDIR/dump.py <<'E'
import json,sys
for n in ['within_subject_decoding','optimization_set','standard_space_maps']:
    a=json.load(open(f'entries/oosterwijk-2017/{n}.ipynb'));d=json.load(open(f'executed/oosterwijk-2017/{n}.ipynb'))
    print(n,all(''.join(x['source'])==''.join(y['source']) for x,y in zip(a['cells'],d['cells'])),len(d['cells']))
    with open(f"{sys.argv[1]}/{n}.txt",'w') as f:
        for i,c in enumerate(d['cells']):
            f.write(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source'])+'\n')
            for o in c.get('outputs',[]):
                t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
                f.write('--- out\n'+''.join(t)+'\n')
E
python3 $TMPDIR/dump.py $TMPDIR/d; wc -c $TMPDIR/d/*; cat executed/oosterwijk-2017/{.clean-run,result}.json; head -c 29000 $TMPDIR/d/within_subject_decoding.txt
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ebdf4787-e5f8-45a0-9f67-39ed2b71b13f/tool-results/bsvfrhl52.txt

Preview (first 2KB):
within_subject_decoding True 61
optimization_set True 18
standard_space_maps True 54
 69612 /tmp/claude-1001/d/optimization_set.txt
219324 /tmp/claude-1001/d/standard_space_maps.txt
146210 /tmp/claude-1001/d/within_subject_decoding.txt
435146 total
{
 "entry": "oosterwijk-2017",
 "hash": "b0bd24f2a9d247e09cc6871aa8c10fbffc175820f3ecf6712bc94c6016a2b9f5",
 "finished": 1798788406,
 "results": [
  {
   "notebook": "within_subject_decoding.ipynb",
   "ok": true,
   "seconds": 1438,
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/d/within_subject_decoding.txt | head -c 29500
```

```
brain_mask.nii.gz
MD5E-s203946214--ee700bb84065261981b1b688cbe9c821.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-other_space-T1w_desc-preproc_bold.nii.gz
3af7ffe754152c253e0f154676edadadc5e9bd6d derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-1_desc-confounds_regressors.tsv
MD5E-s443049--8149b40cf05a36abfd107e3cf272da7e.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-1_space-T1w_boldref.nii.gz
MD5E-s4017--25a29aa167dc7c783482c541c212a473.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-1_space-T1w_desc-brain_mask.nii.gz
MD5E-s117507376--7aefa1f2373a7e0e2d3c5787de3548c0.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz
2a0817e38ce5a5fd94e4831f05acebea202cfcb1 derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-2_desc-confounds_regressors.tsv
MD5E-s443984--cd430ee9bd71bc1d0fc71ccd48ab049c.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-2_space-T1w_boldref.nii.gz
MD5E-s4016--579f88887e041e6574522075b4d8dfa4.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-2_space-T1w_desc-brain_mask.nii.gz
MD5E-s117721641--d05342538b338eb76e7f40e410d2fbab.nii.gz derivatives/fmriprep/sub-16/ses-1/func/sub-16_ses-1_task-self_run-2_space-T1w_desc-preproc_bold.nii.gz
MD5E-s102374852--87d5a64b06f256d6dc8075f915fc404d.h5 derivatives/fmriprep/sub-17/anat/sub-17_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
ac29b4fa523b72736ecabe5c4b18fd9ffe4d0e59 derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_desc-confounds_regressors.tsv
MD5E-s477203--fe9c70744c96f4108e9dc18666f64208.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_space-T1w_boldref.nii.gz
MD5E-s4118--f94867bd7c3746f6d6f7e4af3b0ad090.nii.gz derivatives/fmriprep/sub-17/ses-1/func/sub-17_ses-1_task-other_space-T1w_desc-brain_mask.nii.gz
MD5E-s211340342--69b1647a02024d028416b5fa818c5a5c.nii.gz deriv
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/d/within_subject_decoding.txt | head -c 29500
```

```
e28 sub-20/ses-2/func/sub-20_ses-2_task-self_run-2_events.tsv
87c6177a87b99b610e6bc8bc2c855d883cbca228 sub-22/ses-1/func/sub-22_ses-1_task-other_bold.json
MD5E-s161333529--d2d3e7d1972e63812d53be7b7b3c95f1.nii.gz sub-22/ses-1/func/sub-22_ses-1_task-other_bold.nii.gz
b98ed94ba539f4358e9aa3dd9e9288c21ff48fe5 sub-22/ses-1/func/sub-22_ses-1_task-other_events.tsv
69fe21dcbf68413d7219aacbb21428a0f2685500 sub-22/ses-1/func/sub-22_ses-1_task-self_run-1_bold.json
MD5E-s92736348--7ac18f9e33fa09c793b2a4c2af12ecda.nii.gz sub-22/ses-1/func/sub-22_ses-1_task-self_run-1_bold.nii.gz
27856a4c273abfc99946ef0be438f8c8c5d0f83f sub-22/ses-1/func/sub-22_ses-1_task-self_run-1_events.tsv
bfaf6e291d8a46a4784a843763f2dce13563c376 sub-22/ses-1/func/sub-22_ses-1_task-self_run-2_bold.json
MD5E-s93100648--17b72794ceb1b551cd971657fd278980.nii.gz sub-22/ses-1/func/sub-22_ses-1_task-self_run-2_bold.nii.gz
6803030cb08b53e6fece097ea2e7af0b333e173f sub-22/ses-1/func/sub-22_ses-1_task-self_run-2_events.tsv
3bec887f8dc0b9d0573e0df720847b00cccd0824 sub-23/ses-2/func/sub-23_ses-2_task-other_bold.json
MD5E-s106242075--72d791cf5bd537b84faa5fddf026d267.nii.gz sub-23/ses-2/func/sub-23_ses-2_task-other_bold.nii.gz
f25911d788bb4a2891d15d0fe84be93ec407f712 sub-23/ses-2/func/sub-23_ses-2_task-other_events.tsv
2b4419a067fe26dc0222325f5b7fc8d47e93bf37 sub-23/ses-2/func/sub-23_ses-2_task-self_run-1_bold.json
MD5E-s60174192--72f4a1d83af0bd0ebaca35593909fb40.nii.gz sub-23/ses-2/func/sub-23_ses-2_task-self_run-1_bold.nii.gz
d93061c383c27e43171bd54a49b01de980dc3ab2 sub-23/ses-2/func/sub-23_ses-2_task-self_run-1_events.tsv
ed5d0d8d9c4bf00992dfa680aba07523dc374ef3 sub-23/ses-2/func/sub-23_ses-2_task-self_run-2_bold.json
MD5E-s60039578--7132f7696ea2090065c2586390452555.nii.gz sub-23/ses-2/func/sub-23_ses-2_task-self_run-2_bold.nii.gz
e91a598a3c58824da43493d0ec3aa9e6e5f5e0f3 sub-23/ses-2/func/sub-23_ses-2_task-self_run-2_events.tsv
a77545e8f97ffab2a72021d1c9e512e000fc69cb sub-24/ses-1/func/sub-24_ses-1_task-other_bold.json
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/d/within_subject_decoding.txt | head -c 29500
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/d/optimization_set.txt
```

```
ith the highest mean precision:", CL[x.mean(0).argmax()], "; it is highest in", (x.argmax(1) == 2).sum(), "of 20 subjects")
--- out
main, seed +0, 3000 iterations             0.582 0.565 0.661  within tolerance: [1 1 1]  -> reproduced
main, seed +1000, 600 iterations           0.573 0.554 0.654  within tolerance: [1 1 1]  -> reproduced
main, seed +2000, 600 iterations           0.574 0.559 0.658  within tolerance: [1 1 1]  -> reproduced
main, seed +3000, 600 iterations           0.577 0.560 0.669  within tolerance: [1 1 1]  -> reproduced
main, seed +4000, 600 iterations           0.575 0.562 0.667  within tolerance: [1 1 1]  -> reproduced
main, the five pooled, 5400 iterations     0.578 0.564 0.662  within tolerance: [1 1 1]  -> reproduced
reading O1 b: no high-pass                 0.605 0.610 0.710  within tolerance: [0 0 1]  -> partially reproduced
reading O2 b: motion                       0.577 0.543 0.659  within tolerance: [1 1 1]  -> reproduced
reading O2 c: derivatives                  0.554 0.543 0.671  within tolerance: [1 1 1]  -> reproduced
V1, order of the code                      0.576 0.573 0.689  within tolerance: [1 1 1]  -> reproduced
SE over subjects 0.037 0.032 0.030  class with the highest mean precision: situation ; it is highest in 16 of 20 subjects


=== [23] markdown None
**Result: reproduced.** Precision is 0.582, 0.565 and 0.661, where the paper has 0.55, 0.55 and 0.67. All three are within tolerance under the five seeds, the readings with motion parameters or derivatives, and the code's order of steps. Situation has the
highest mean precision, and it is highest in 16 of 20 subjects. This rests on the assumed high-pass filter: without a filter action (0.605) and interoception (0.610) are just outside their tolerance (0.605), which would make the claim partially reproduced.

=== [24] markdown None
[... 331 more lines not kept]
```

```
=== [0] markdown None
# Shared states (Oosterwijk et al. 2017): the optimization set

This notebook tests the claims on the 13 optimization sessions (Supplementary Figures 2 and 3).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-self-precision-values` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-precision-values` | tested | `within_subject_decoding.ipynb` |
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/d/optimization_set.txt| head -c 29500
```

```
vatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-1_space-T1w_boldref.nii.gz
MD5E-s4141--8e49bc0a90ff60d69e6d9cb1779c739d.nii.gz derivatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-1_space-T1w_desc-brain_mask.nii.gz
MD5E-s122645069--beefefa02276773049944e49cc8edc3b.nii.gz derivatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz
cf0323e04b0eaf2aa7a147981d62b74d86fed848 derivatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-2_desc-confounds_regressors.tsv
MD5E-s459668--584d744ec4f5c414424afbb29d4e22cf.nii.gz derivatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-2_space-T1w_boldref.nii.gz
MD5E-s4194--55a3b09bab4ef27f536a1ba21d5c0e14.nii.gz derivatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-2_space-T1w_desc-brain_mask.nii.gz
MD5E-s122913062--0f5ff2528214cde79d348eb93e355ec5.nii.gz derivatives/fmriprep/sub-26/ses-1/func/sub-26_ses-1_task-self_run-2_space-T1w_desc-preproc_bold.nii.gz
0395f6962452c08afa7d25ea94882492b61ebfdc sub-01/ses-2/func/sub-01_ses-2_task-other_bold.json
MD5E-s103606362--9f0b018feaf7e161ac373dfa93971175.nii.gz sub-01/ses-2/func/sub-01_ses-2_task-other_bold.nii.gz
7087c1990b861eecefdc0eb31ebecc7c6978474b sub-01/ses-2/func/sub-01_ses-2_task-other_events.tsv
4408cf4e2c35616975174dca891c0994255fbc00 sub-01/ses-2/func/sub-01_ses-2_task-self_run-1_bold.json
MD5E-s59773503--88e1d71f66d50378ae741a2cba35c87b.nii.gz sub-01/ses-2/func/sub-01_ses-2_task-self_run-1_bold.nii.gz
4bba91cd3a947000b797f4451102eed2f7f09342 sub-01/ses-2/func/sub-01_ses-2_task-self_run-1_events.tsv
dfc47d614a331f1f6bf0edd1cdf5b981a1a868c8 sub-01/ses-2/func/sub-01_ses-2_task-self_run-2_bold.json
MD5E-s60033533--7865d65716c3f6454d9b0f073dc6821c.nii.gz sub-01/ses-2/func/sub-01_ses-2_task-self_run-2_bold.nii.gz
4933e765cb2a409ab570f3896fb80fd8db8b8a69 sub-01/ses-2/func/sub-01_ses-2_task-self_run-2_events.tsv
08807f6f4a142325d533082ac034ed71cb26fed5 sub-02/ses-2/func/sub-02_ses-2_task-
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/d/standard_space_maps.txt
```

```
=== [0] markdown None
# Shared states (Oosterwijk et al. 2017): maps in standard space and decoding between subjects

This notebook tests the univariate contrasts (Figure 5), the classifier weights (Figure 4) and the condition-average decoding (Supplementary Figure 8).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-self-precision-values` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-precision-values` | tested | `within_subject_decoding.ipynb` |
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/d/standard_space_maps.txt| head -c 29500
```

```
2_task-other_space-T1w_desc-brain_mask.nii.gz
MD5E-s202751944--5cbd3685e005303417dc1bfc9483e2e4.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-other_space-T1w_desc-preproc_bold.nii.gz
4d65a4557b09dc47d53b6ffdb5cb5151d217a046 derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-1_desc-confounds_regressors.tsv
MD5E-s435919--9a25aec21bbebcaddf670bb47132f352.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-1_space-T1w_boldref.nii.gz
MD5E-s3905--74a9c1feb232010dab7b2e4cc50f5ffa.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-1_space-T1w_desc-brain_mask.nii.gz
MD5E-s117514692--3311a6b527ab05a0dc93d14e66f18348.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz
0a05f05fb78506acfa559f7ce34a5c2d4c31a308 derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-2_desc-confounds_regressors.tsv
MD5E-s441241--109fa87a927c374400c5cc07e4bc1746.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-2_space-T1w_boldref.nii.gz
MD5E-s3951--80ee30dd81383e72a5b193685248d777.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-2_space-T1w_desc-brain_mask.nii.gz
MD5E-s117757464--eff6711b413a04d67fbba5553b2f81fb.nii.gz derivatives/fmriprep/sub-08/ses-2/func/sub-08_ses-2_task-self_run-2_space-T1w_desc-preproc_bold.nii.gz
MD5E-s12427862--5a00dcb3fb5a9b8ce57a4b9973cffd46.nii.gz derivatives/fmriprep/sub-09/anat/sub-09_desc-preproc_T1w.nii.gz
MD5E-s102374852--114937a9b2669f0e3b261bc2a2ba6256.h5 derivatives/fmriprep/sub-09/anat/sub-09_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
fdd572a02875fe6fbcbbaf6453cd3850609c15d8 derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-other_desc-confounds_regressors.tsv
MD5E-s364098--e9386d7452e10f8b9877c75608356ce6.nii.gz derivatives/fmriprep/sub-09/ses-1/func/sub-09_ses-1_task-other_space-T1w_boldref.nii.gz
MD5E-s3395--43a7b0110ef23d6c2d4b38d3231afc3d.nii.gz derivative
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/d/standard_space_maps.txt| head -c 29500
```

```
ii.gz derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-self_run-1_space-T1w_desc-brain_mask.nii.gz
MD5E-s111843161--17b23851446a328ab57b06f4d8b10e2b.nii.gz derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-self_run-1_space-T1w_desc-preproc_bold.nii.gz
78cbe3bb1901aca0834f87a8375931f2031d6fa2 derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-self_run-2_desc-confounds_regressors.tsv
MD5E-s421208--f46f765affc72b7ad59631a41b5d9934.nii.gz derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-self_run-2_space-T1w_boldref.nii.gz
MD5E-s3973--b915a051dbdc8938366c96bfc212ef0c.nii.gz derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-self_run-2_space-T1w_desc-brain_mask.nii.gz
MD5E-s111725950--12ff6436557961cfa2126fb9a5921d4d.nii.gz derivatives/fmriprep/sub-19/ses-2/func/sub-19_ses-2_task-self_run-2_space-T1w_desc-preproc_bold.nii.gz
MD5E-s14472941--fc808caa10d16923b24d7ab31a346d47.nii.gz derivatives/fmriprep/sub-20/anat/sub-20_desc-preproc_T1w.nii.gz
MD5E-s102374852--104478d996da3dba83cfd580aada03a1.h5 derivatives/fmriprep/sub-20/anat/sub-20_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm.h5
76052330604c16a6335bcc1e07ca3fe77e8d18cc derivatives/fmriprep/sub-20/ses-1/func/sub-20_ses-1_task-other_desc-confounds_regressors.tsv
MD5E-s473372--43a70f133fa7717da08f2feb96e9a328.nii.gz derivatives/fmriprep/sub-20/ses-1/func/sub-20_ses-1_task-other_space-T1w_boldref.nii.gz
MD5E-s4197--e50c750f802887e9b6ac5114048f8d05.nii.gz derivatives/fmriprep/sub-20/ses-1/func/sub-20_ses-1_task-other_space-T1w_desc-brain_mask.nii.gz
MD5E-s212364863--166a438db66f7cdb7f5649bc39bffa95.nii.gz derivatives/fmriprep/sub-20/ses-1/func/sub-20_ses-1_task-other_space-T1w_desc-preproc_bold.nii.gz
09ad8d26f51fcf8436429be717a8fedaae7f1174 derivatives/fmriprep/sub-20/ses-1/func/sub-20_ses-1_task-self_run-1_desc-confounds_regressors.tsv
MD5E-s474691--35ad53ad1afbe2b17c6c47c2f2dde6ac.nii.gz derivatives/fmriprep/sub-20/ses-1/func/sub-20_ses-1_task-self_run-1_space-T1w_boldref.nii.gz
MD5E-s
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/d/standard_space_maps.txt| head -c 29500
```

```
/sub-06_ses-2_task-self_run-1_bold.nii.gz
ab40d2a5c0b29bcc2711563a4785fd570807a256 sub-06/ses-2/func/sub-06_ses-2_task-self_run-1_events.tsv
2b53fe918ffbaa8a503954fc5dd126abf0968b7c sub-06/ses-2/func/sub-06_ses-2_task-self_run-2_bold.json
MD5E-s61397545--809c022bbb5733691f05e07e0b596012.nii.gz sub-06/ses-2/func/sub-06_ses-2_task-self_run-2_bold.nii.gz
3b71e045ae0721b1b3f25edefbba0520c27950f6 sub-06/ses-2/func/sub-06_ses-2_task-self_run-2_events.tsv
05c3d773c1a402e9fd6dadf59fba6dac5e2fac4f sub-07/ses-1/func/sub-07_ses-1_task-other_bold.json
MD5E-s112541740--bb3845778af511b7a052cf656013d73c.nii.gz sub-07/ses-1/func/sub-07_ses-1_task-other_bold.nii.gz
a7decdd40b11a72973ed4093a3110858f1bba7e5 sub-07/ses-1/func/sub-07_ses-1_task-other_events.tsv
f093cb5c7f3a60e37d33fff3665e1f94bd9db35b sub-07/ses-1/func/sub-07_ses-1_task-self_run-1_bold.json
MD5E-s65966117--346823163972e2ff42e2ad90d2dbd0b5.nii.gz sub-07/ses-1/func/sub-07_ses-1_task-self_run-1_bold.nii.gz
384d23b756a59ca7caeecbadc2f079178e9181f2 sub-07/ses-1/func/sub-07_ses-1_task-self_run-1_events.tsv
cd1199cde134bda60f570db7dca53f9199da0528 sub-07/ses-1/func/sub-07_ses-1_task-self_run-2_bold.json
MD5E-s65708728--a4434628fdc1b8eeb716bc82582ecedf.nii.gz sub-07/ses-1/func/sub-07_ses-1_task-self_run-2_bold.nii.gz
ee741adc372932ba0de6671ba1613629221695ce sub-07/ses-1/func/sub-07_ses-1_task-self_run-2_events.tsv
82062764db346d5680b1c6d5c5945e5a35427f34 sub-07/ses-2/func/sub-07_ses-2_task-other_bold.json
MD5E-s119287898--414e7a92f00e33ae603815fd6341ebe9.nii.gz sub-07/ses-2/func/sub-07_ses-2_task-other_bold.nii.gz
735d416f97e76dc76fbaa2a61d6910f24780d11d sub-07/ses-2/func/sub-07_ses-2_task-other_events.tsv
d6d82ab0cb291ebedb81def47fb693f2ff90e61a sub-07/ses-2/func/sub-07_ses-2_task-self_run-1_bold.json
MD5E-s68522769--4d58256c12fabdf6fdc298d49285c1b8.nii.gz sub-07/ses-2/func/sub-07_ses-2_task-self_run-1_bold.nii.gz
cf60d3c58083783ca514a4a97c5b24de2e8c79cd sub-07/ses-2/func/sub-07_ses-2_task-self_run-1_events.tsv
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; awk '/^=== \[46\]/{p=1} p' $TMPDIR/d/within_subject_decoding.txt | head -c 29500
```

```
Fri Jan  1 08:12:39 UTC 2027
=== [46] code ['claim:tables3-all-subjects-above-chance-self']
T = pd.DataFrame(dict(subject=[r["sub"] for r in R], session=[int(r["ses"][-1]) for r in R], optimization=[r["sub"] in optimization for r in R]))
T["self"], T["cross"] = score(main["self"][0]), score(main["cross"][0])
for w in ("self", "cross"):
    q = prec(null[S.MAIN][w]).mean(2)                    # subjects x permutations
    T["p_" + w] = [(q[i] > T[w][i]).mean() for i in range(len(T))]
T["voxels"] = [round(r["main"][0]["voxels"][0]) for r in R]
print(T.round(3).to_string(index=False))
for name, C in [(k, v["self"]) for k, v in ROWS]:
    x = score(C)
    print(f"{name:42s} lowest {x.min():.3f} ({R[x.argmin()]['sub']}), second lowest {np.sort(x)[1]:.3f}; above 0.374: {(x > .374).sum()}, above 0.333: {(x > 1 / 3).sum()} of 20  -> {outcome((x > .374).all(), (x > 1 / 3).all())}")
print("subjects with their own permutation p below 0.05:", (T.p_self < .05).sum(), "of 20")
--- out
subject  session  optimization  self  cross  p_self  p_cross  voxels
 sub-01        1          True 0.531  0.522   0.000    0.000      23
 sub-02        1          True 0.700  0.651   0.000    0.000     346
 sub-03        1         False 0.650  0.588   0.000    0.000      71
 sub-04        1         False 0.540  0.621   0.000    0.000      65
 sub-05        1         False 0.591  0.785   0.000    0.000      16
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^=== \[15\]/{p=1} p' $TMPDIR/d/optimization_set.txt | tail -c +3500 | head -c 29500
```

```
:", {o: round(hits.count(o) / 2000, 3) for o in sorted(set(hits))})
d = {a: grid[max(grid, key=lambda k: grid[k][2].mean())][2] - grid[a][2] for a in [(5, 2.25)]}[5, 2.25]
print(f"best cell less the paper's, over subjects: mean {d.mean():.4f}, SE {d.std(ddof=1) / len(d) ** .5:.4f}")
--- out
step 1, self: kernel (rows, mm) by threshold
     1.50   1.75   2.00   2.25   2.50   2.75   3.00
0   0.574  0.584  0.591  0.586  0.586  0.552  0.534
2   0.573  0.583  0.590  0.589  0.585  0.551  0.532
5   0.593  0.594  0.605  0.590  0.584  0.540  0.484
10  0.576  0.564  0.567  0.560  0.541  0.448  0.362
step 1, cross: kernel (rows, mm) by threshold
     1.50   1.75   2.00   2.25   2.50   2.75   3.00
0   0.466  0.467  0.474  0.484  0.480  0.455  0.449
2   0.468  0.466  0.459  0.484  0.477  0.457  0.451
5   0.466  0.461  0.472  0.488  0.479  0.490  0.441
10  0.449  0.472  0.508  0.519  0.496  0.410  0.350
step 1, average: kernel (rows, mm) by threshold
     1.50   1.75   2.00   2.25   2.50   2.75   3.00
0   0.520  0.525  0.533  0.535  0.533  0.504  0.491
2   0.521  0.525  0.525  0.537  0.531  0.504  0.492
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^=== \[5\]/{p=1} p' $TMPDIR/d/standard_space_maps.txt | head -c 14000; echo; echo ......; awk '/^=== \[36\]/{p=1} /^=== \[45\]/{p=0} p' $TMPDIR/d/standard_space_maps.txt | head -c 15000
```

```
=== [5] code ['sanity']
ev = {n.split("/")[-1].replace("_events.tsv", ""): S.read_tsv(files, n) for n in sorted(files) if n.endswith("_events.tsv") and not n.startswith("derivatives")}
E = Parallel(4)(delayed(S.job_events)(files, n, {k: e for k, e in ev.items() if k.split("task-")[1][:4] == n.split("task-")[1][:4]}) for n in ev)
rank, margin = {}, {}
for n, r in E:
    v = np.array([x for k, x in r.items() if k != n])
    rank[n], margin[n] = 1 + int((v >= r[n]).sum()), r[n] / v.max()
print("runs tested:", len(E), " own event file ranks first in:", sum(v == 1 for v in rank.values()))
print(f"variance explained by the own file over the best other file: smallest ratio {min(margin.values()):.2f} ({min(margin, key=margin.get)}), median {np.median(list(margin.values())):.2f}")
print("subjects in the maps:", len(R), " voxels in the MNI brain:", int(BRAIN.sum()), " in the gray-matter mask:", int(GM.sum()))
print("normalization, correlation of each subject's T1w image with FSL's MNI152 brain, over brain voxels:")
print(pd.DataFrame({r["sub"]: r["t1_r"] for r in R}).round(3).to_string())
print("   mean:", {k: round(np.mean([r["t1_r"][k] for r in R]), 3) for k in R[0]["t1_r"]}, "; subjects in whom nonlinear is above direct:", sum(r["t1_r"]["nonlinear"] > r["t1_r"]["direct"] for r in R))
assert np.mean([r["t1_r"]["nonlinear"] - r["t1_r"]["direct"] for r in R]) > 0      # the template transform is used in the right direction
d = np.linalg.norm(PTS["brain"] - PTS["brain_direct"], axis=1)
print(f"distance between the same coordinate in the two templates, mm: median {np.median(d):.1f}, 95th percentile {np.percentile(d, 95):.1f}, largest {d.max():.1f}")
print("rigid registration of functional reference to raw volume, lowest of each subject's runs:", {r["sub"]: round(r["registration_r"], 3) for r in R})
for t in ("self", "other"):
    m = np.array([r["maps"][S.MAIN, "nonlinear", t][2] for r in R])
    print(f"{t}: voxels covered in every subject {m.all(0).sum()}, by subject {m.sum(1
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^=== \[49\]/{p=1} p' $TMPDIR/d/standard_space_maps.txt | head -c 29500; grep -n "^def \|^class " entries/oosterwijk-2017/sharedstates.py
```

```
=== [49] markdown None
**Result: partially reproduced.** Action and situation are significant in precision and recall, and recall of interoception (0.035) is not, as claimed. Precision of interoception is significant, where the legend says it is not. It is 0.600 as a mean over folds and
1.000 on summed counts, and it rests on 7 of 600 predictions. The authors' notebook also prints p = 0.000 for this score. Three of six values are outside the printed intervals, action recall most of all (0.810 against 0.475). All seeds and both ways of scoring agree. It rests on the assumed design:
without a filter (p = 0.048) or with motion parameters (p = 1) precision of interoception is not significant as a mean over folds, and the claim would be reproduced on that score; on summed counts every reading gives partially reproduced.

=== [50] markdown None
## fig4-weight-regions

> Regions displaying high and consistent feature weights across subjects were frontal pole ..., orbitofrontal cortex (OFC), inferior frontal gyrus (IFG), superior frontal gyrus (SFG), middle frontal gyrus (MFG), insular
> cortex, precentral gyrus, postcentral gyrus, posterior cingulate cortex/precuneus, superior parietal lobule (SPL), supramarginal gyrus (SMG), angular gyrus (AG), middle temporal gyrus (MTG), temporal pole (TP), lateral
> occipital cortex (lOC) and occipital pole

The t-value compares each voxel's absolute weight, averaged over iterations with its sign, with the same quantity from runs with permuted labels. The signed average of a permuted weight tends to zero as iterations are
added, so the map depends on the number of iterations in both runs. The legend subtracts "the mean permuted absolute weight across all iterations", and the Methods run "the main classification analysis again with permuted labels". Both fit a permuted run as long as the true one, so the first reading takes equal
lengths, at three lengths. One permuted run per subject is behind the average, as in the authors' notebook. 
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def job_group" -A95 entries/oosterwijk-2017/sharedstates.py; grep -n "weights" entries/oosterwijk-2017/sharedstates.py
```

```
870:def job_group(files, sub, ses, pts, n):
871-    """Condition contrasts in standard space under every reading, condition t-values for Supplementary Figure 8, and SVM weights."""
872-    w, gm = subject_space(files, sub, ses, pts)
873-    specs = [dict(name=("trial", k), kind="trial", **v) for k, v in READINGS.items()] + [dict(name=k, kind="condition", **v) for k, v in READINGS.items()]
874-    o, infos, grid = session(files, sub, ses, specs, gm)
875-    A = grid["affine"]
876-    P = {"nonlinear": w(pts["brain"]), "linear": w(pts["brain_linear"], True), "direct": w(pts["brain_direct"])}
877-    R = dict(sub=sub, maps={}, cond={}, registration_r=min(i["registration_r"] for i in infos))
878-    t1, _, ta = nifti(read_bytes(files, f"derivatives/fmriprep/{sub}/anat/{sub}_desc-preproc_T1w.nii.gz"))
879-    R["t1_r"] = {k: float(np.corrcoef(sample(t1, ta, p), pts["template"])[0, 1]) for k, p in P.items()}      # the subject's T1w against FSL's MNI152 brain
880-    del t1
881-    for k, warp in [(k, "nonlinear") for k in READINGS] + [(MAIN, "linear"), (MAIN, "direct")]:
882-        for task, runs in (("self", RUNS[:2]), ("other", RUNS[2:])):
883-            c = [to_mni(o[k][r][0][3:], o[k][r][2], A, P[warp]) for r in runs]
884-            v = [to_mni(o[k][r][1][3:], o[k][r][2], A, P[warp]) for r in runs]
885-            m = [to_mni(np.ones((1, o[k][r][2].sum())), o[k][r][2], A, P[warp])[0] > .95 for r in runs]
886-            # O5: fixed-effects average over the two SF runs
887-            R["maps"][k, warp, task] = (np.mean(c, 0), np.sum(v, 0) / len(runs) ** 2, np.all(m, 0))
888-    g = w(pts["gm"])
889-    for k in READINGS:
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "64 ?[×x]|matrix|3 ?mm|field of view|FOV|exclu|optimization.set" paper/10.1093-scan-nsx037.txt | cut -c1-900 | head -40; echo ----; head -150 claims/oosterwijk-2017.yaml; grep -n -i "64\b\|80 x\|matrix" claims/oosterwijk-2017.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 536,640p entries/oosterwijk-2017/sharedstates.py; sed -n 1,62p entries/oosterwijk-2017/sharedstates.py; grep -n -A45 "id: fig4-weight-regions" claims/oosterwijk-2017.yaml; grep -n -B3 -A40 "agrees" docs/../tools/entry.py | head -120
```

```
return np.diagonal(C, axis1=-2, axis2=-1) / C.sum(-1)


def mvpa(Xs, ys, Xo, yo, iterations, rng, n_test=4, thresholds=(2.3,), order="methods", n_perm=0, weights=False,
         full_train=False, perm_whole=False, halves=False,
         perm_weights=0, classify=True, snapshots=()):
    """The bagged pipeline of one subject: trained on (Xs, ys), tested on held-out trials of it and on trials of (Xo, yo).

    n_perm > 0 adds the permutation scheme of the code (ArrayPermuter): after voxel selection the rows of the pattern matrix are
    shuffled, anew in every iteration, for training and for test trials. All permutations share an iteration's split and selection,
    which saves computation and leaves each permutation's shuffles independent of the others'.
    perm_whole: the labels given are shuffled once before the pipeline (variant V3).
    snapshots: numbers of iterations after which the running averages of the weights are kept too.
    full_train: fit on all trials (variant of the other-to-self claims; no within-task test).
    Returns a dict of raw confusion matrices (thresholds x 3 x 3; permutations x 3 x 3) and the mean number of voxels."""
    if perm_whole:
        ys, yo = rng.permutation(ys), rng.permutation(yo)
    S = Selector(Xs, ys)
    Vo = np.ascontiguousarray(Xo.T, dtype="f4")
    nt = len(thresholds)
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re
t=zipfile.ZipFile('paper/10.1093-scan-nsx037.supp-nsx037_supp.docx').read('word/document.xml').decode()
t=re.sub(r'</w:p>','\n',t);t=re.sub(r'<[^>]+>','',t)
for l in t.split('\n'):
    if re.search(r'matrix|3 ?mm|optimization|permut',l,re.I):print('-',l[:900])
E
python - <<'E'
import yaml,glob,collections
c=collections.Counter()
for f in glob.glob('attempts/*.yaml'):
    d=yaml.safe_load(open(f))
    for v in d.get('verifications',[]):
        c[tuple(sorted(v.keys()))]+=1
print(c)
E
python tools/entry.py --help | head -40; git diff --stat; ls transcripts/oosterwijk-2017
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/nulltest.py <<'E'
import os,sys,time
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
from joblib import Parallel,delayed
files=S.list_files(); _,_,val,_=S.sessions(files)
GM=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
PTS=S.standard_points(GM)
def one(s):
    t=time.time()
    w,gm=S.subject_space(files,s,val[s],PTS)
    o,_,g=S.session(files,s,val[s],[dict(name=("trial",S.MAIN),kind="trial",**S.READINGS[S.MAIN])],gm)
    D=S.merge(o["trial",S.MAIN]); t1=time.time()
    r=S.mvpa(*D,1000,S.rng_for("fig4-weight-regions",s,0),weights=True,perm_weights=2,classify=False,snapshots=(62,250,1000))
    return s,t1-t,time.time()-t1,{m:{q:np.abs(x).mean(0) for q,x in W.items()} for m,W in r["weights"].items()},r["chosen"]
for s,a,b,W,c in Parallel(2)(delayed(one)(s) for s in ("sub-03","sub-19")):
    print(s,"load %.0f s, weights %.0f s"%(a,b),"ever chosen",int((c>0).sum()),"of",len(c))
    ms=sorted(W); base=W[ms[0]]["absolute"]>0
    for i,m in enumerate(ms):
        sel=W[m]["absolute"]>0
        new=sel&~(W[ms[i-1]]["absolute"]>0) if i else sel
        print("  ",m,"all %.2e share %.3f | selected %.2e | fixed set perm %.2e true %.2e | new %.2e n %d"%(W[m]["perm1_signed"].mean(),sel.mean(),W[m]["perm1_signed"][sel].mean(),W[m]["perm1_signed"][base].mean(),W[m]["signed"][base].mean(),W[m]["perm1_signed"][new].mean(),new.sum()))
E
time timeout 600 executed/oosterwijk-2017/.venv/bin/python $TMPDIR/nulltest.py 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/two.py <<'E'
import re,os,numpy as np
from scipy import stats
rows=[l.split() for l in open(os.environ['TMPDIR']+'/d/within_subject_decoding.txt') if re.match(r' sub-\d\d +[12] +(True|False) +0',l)]
s=np.array([int(r[1]) for r in rows]);o=np.array([r[2]=='True' for r in rows]);x=np.array([float(r[4]) for r in rows])
print(len(rows))
for a in(1,2):
  for b in(True,False):
    m=(s==a)&(o==b);print(a,b,m.sum(),x[m].mean() if m.any() else None)
X=np.c_[np.ones(20),s==1,o].astype(float)
b,rss,_,_=np.linalg.lstsq(X,x,rcond=None);df=17;se=np.sqrt(rss[0]/df*np.diag(np.linalg.inv(X.T@X)));t=b/se
print(b,t,2*stats.t.sf(abs(t),df));print(stats.ttest_ind(x[(s==1)&o],x[(s==1)&~o]))
E
executed/oosterwijk-2017/.venv/bin/python $TMPDIR/two.py
```

```
sub-03 load 25 s, weights 10 s ever chosen 671 of 44784
   62 all 1.51e-03 share 0.008 | selected 1.95e-01 | fixed set perm 1.95e-01 true 1.82e-01 | new 1.95e-01 n 348
   250 all 2.02e-03 share 0.011 | selected 1.83e-01 | fixed set perm 1.17e-01 true 1.72e-01 | new 3.39e-01 n 147
   1000 all 2.34e-03 share 0.015 | selected 1.56e-01 | fixed set perm 6.69e-02 true 1.68e-01 | new 2.94e-01 n 176
sub-19 load 26 s, weights 8 s ever chosen 850 of 46939
   62 all 5.96e-04 share 0.012 | selected 4.85e-02 | fixed set perm 4.85e-02 true 3.83e-02 | new 4.85e-02 n 577
   250 all 6.50e-04 share 0.015 | selected 4.36e-02 | fixed set perm 2.92e-02 true 3.79e-02 | new 1.11e-01 n 123
   1000 all 7.39e-04 share 0.018 | selected 4.08e-02 | fixed set perm 1.67e-02 true 3.76e-02 | new 1.07e-01 n 150

real	0m52.101s
user	0m49.262s
sys	0m5.199s
Fri Jan  1 08:14:54 UTC 2027
```

```
20
1 True 5 0.575
1 False 8 0.629375
2 True 7 0.4318571428571429
2 False 0 None
[ 0.48623214  0.14314286 -0.054375  ] [ 7.24461594  2.49138827 -0.972044  ] [1.37053423e-06 2.33556600e-02 3.44657350e-01]
TtestResult(statistic=np.float64(-1.04421436921675), pvalue=np.float64(0.31879131325755344), df=np.float64(11.0))
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_maps.py <<'E'
import json
p='entries/oosterwijk-2017/standard_space_maps.ipynb'
d=json.load(open(p)); C=d['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:60]); C[i]['source']=s.replace(a,b).splitlines(True)
rep(51,'print("mean size of the averaged weight by iterations: permuted",','print("mean size of the averaged weight over all brain voxels (zero where never selected), by iterations: permuted",')
rep(51,'f = (last / 1e5) ** .5\nprint(f"UNEQUAL LENGTH, the null of {last} iterations multiplied by {f:.2f}, its expected size at 100 000 iterations (the size falls with the square root)")',
'''# Averages are taken over the iterations that selected a voxel. A longer run shrinks the permuted average of a voxel it selects again and adds voxels selected once or a few times.
chosen = {m: [r["w"][A][m]["absolute"] > 0 for r in R] for m in IT}
def inside(m, q, masks):
    """Mean size of one average in a set of voxels of each subject, averaged over subjects."""
    return np.mean([r["w"][A][m][q][v].mean() for r, v in zip(R, masks)])
print("share of brain voxels selected at least once, mean over subjects:", {m: f"{np.mean([v.mean() for v in chosen[m]]):.4f}" for m in IT})
fixed = {q: {m: inside(m, q, chosen[IT[0]]) for m in IT} for q in ("perm1_signed", "signed")}
print(f"mean size in the voxels already selected at {IT[0]} iterations: permuted", {m: f"{v:.2e}" for m, v in fixed["perm1_signed"].items()}, " true", {m: f"{v:.2e}" for m, v in fixed["signed"].items()})
print(f"   permuted, {last} over {IT[0]} iterations: {fixed['perm1_signed'][last] / fixed['perm1_signed'][IT[0]]:.2f}; independent draws in every iteration would give {(IT[0] / last) ** .5:.2f}")
print("mean size of the permuted average in the voxels first selected after the previous length:", {m: f"{inside(m, 'perm1_signed', [v & ~u for v, u in zip(chosen[m], chosen[k])]):.2e}" for k, m in zip(IT, IT[1:])})
f = (last / 1e5) ** .5
print(f"SCALED NULL, an extrapolation: the null of {last} iterations multiplied by {f:.2f}, the factor by which an average of independent draws shrinks between {last} and 100 000 iterations. No run of 100 000 was made")''')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git show HEAD:entries/oosterwijk-2017/standard_space_maps.ipynb | head -c 300; python3 $TMPDIR/edit_maps.py; git diff --stat
cat > $TMPDIR/full.py <<'E'
import os,sys,json
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
sys.path.insert(0,'entries/oosterwijk-2017')
import numpy as np, sharedstates as S
from joblib import Parallel,delayed
files=S.list_files(); _,_,val,_=S.sessions(files)
GM=S.nifti(S.get(S.SKBOLD+"GrayMatter.nii.gz"))[0]>0
MNI=S.nifti(S.get(S.SKBOLD+"MNI152_2mm.nii.gz"))[0]; BRAIN=MNI>0
PTS=S.standard_points(GM,BRAIN,MNI); IT=(250,1000,4000)
def one(s):
    w,gm=S.subject_space(files,s,val[s],PTS)
    o,_,g=S.session(files,s,val[s],[dict(name=("trial",S.MAIN),kind="trial",**S.READINGS[S.MAIN])],gm)
    D=S.merge(o["trial",S.MAIN])
    r=S.mvpa(*D,4000,S.rng_for("fig4-weight-regions",s,0),weights=True,perm_weights=2,classify=False,snapshots=IT)
    P=w(PTS["brain"])
    return dict(w={(S.MAIN,0):{m:{q:np.abs(S.to_mni(W[q],g["vox"],g["affine"],P)).mean(0) for q in("signed","absolute","perm1_signed")} for m,W in r["weights"].items()}})
R=Parallel(4)(delayed(one)(s) for s in sorted(val))
A,last=(S.MAIN,0),4000
src=''.join(json.load(open('entries/oosterwijk-2017/standard_space_maps.ipynb'))['cells'][51]['source'])
exec(src[src.index('size = {m: np.mean'):src.index('line(f"true run of {last} iterations"')])
E
time timeout 1500 executed/oosterwijk-2017/.venv/bin/python $TMPDIR/full.py 2>&1 | tail -20; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c3-00",
   "metadata": {},
   "source": [
    "# Shared states (Oosterwijk et al. 2017): maps in standard space and decoding between subjects\n",
    "\n",
    "This notebook tests the univariate contrasts (Figure 5), the classifier weights (Fi entries/oosterwijk-2017/standard_space_maps.ipynb | 14 ++++++++++++--
 1 file changed, 12 insertions(+), 2 deletions(-)
mean size of the averaged weight over all brain voxels (zero where never selected), by iterations: permuted {250: '1.10e-03', 1000: '1.35e-03', 4000: '1.57e-03'}  true {250: '1.27e-03', 1000: '1.74e-03', 4000: '2.26e-03'}
share of brain voxels selected at least once, mean over subjects: {250: '0.0477', 1000: '0.0616', 4000: '0.0764'}
mean size in the voxels already selected at 250 iterations: permuted {250: '2.43e-02', 1000: '2.08e-02', 4000: '1.80e-02'}  true {250: '2.95e-02', 1000: '3.26e-02', 4000: '3.56e-02'}
   permuted, 4000 over 250 iterations: 0.74; independent draws in every iteration would give 0.25
mean size of the permuted average in the voxels first selected after the previous length: {1000: '2.86e-02', 4000: '2.84e-02'}
SCALED NULL, an extrapolation: the null of 4000 iterations multiplied by 0.20, the factor by which an average of independent draws shrinks between 4000 and 100 000 iterations. No run of 100 000 was made

real	7m5.396s
user	19m21.620s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
p='entries/oosterwijk-2017/sharedstates.py'; s=open(p).read()
a='''def ovo_weights(m, Z):'''
assert s.count(a)==1
s=s.replace(a,'''def weight_sizes(weights):
    """How the size of the averaged weights changes with the iterations, before any interpolation. weights: iterations -> weight_averages.
    Per length: the share of voxels selected at least once, the mean size of the permuted and of the true signed average in the voxels
    already selected at the shortest length, and of the permuted one in the voxels first selected since the length before."""
    r, first, before = {}, None, None
    for m in sorted(weights):
        size = {q: np.abs(weights[m][q]).mean(0) for q in ("signed", "perm1_signed")}
        v = weights[m]["absolute"].any(0)
        first, before = (v, np.zeros_like(v)) if first is None else (first, before)
        new = v & ~before
        r[m] = dict(share=v.mean(), permuted=size["perm1_signed"][first].mean(), true=size["signed"][first].mean(),
                    new=size["perm1_signed"][new].mean() if new.any() else np.nan)
        before = v
    return r


def ovo_weights(m, Z):''')
a='''            R["w"][k, off] = {m:'''
assert s.count(a)==1
s=s.replace(a,'''            if (k, off) == (MAIN, 0):
                R["sizes"] = weight_sizes(r["weights"])
'''+a)
open(p,'w').write(s)
p='entries/oosterwijk-2017/standard_space_maps.ipynb'
d=json.load(open(p)); C=d['cells']; s=''.join(C[51]['source'])
i=s.index('# Averages are taken over'); j=s.index('f = (last / 1e5)')
s=s[:i]+'''# Averages are taken over the iterations that selected a voxel. A longer run shrinks the permuted average of a voxel it selects again and adds voxels selected once or a few times.
part = lambda q: {m: np.nanmean([r["sizes"][m][q] for r in R]) for m in IT}
print("before interpolation, in each subject's own space, mean over subjects:")
print("   share of gray-matter voxels selected at least once:", {m: f"{v:.4f}" for m, v in part("share").items()})
print(f"   size in the voxels already selected at {IT[0]} iterations: permuted", {m: f"{v:.2e}" for m, v in part("permuted").items()}, " true", {m: f"{v:.2e}" for m, v in part("true").items()})
q = [r["sizes"][last]["permuted"] / r["sizes"][IT[0]]["permuted"] for r in R]
print(f"   permuted, {last} over {IT[0]} iterations: median over subjects {np.median(q):.2f}, range {min(q):.2f} to {max(q):.2f}; independent draws in every iteration would give {(IT[0] / last) ** .5:.2f}")
print("   permuted, in the voxels first selected since the length before:", {m: f"{v:.2e}" for m, v in part("new").items()})
'''+s[j:]
C[51]['source']=s.splitlines(True)
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/edit2.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/full.py'; s=open(p).read()
i=s.index('    P=w('); j=s.index('R=Parallel')
s=s[:i]+'    return dict(sizes=S.weight_sizes(r["weights"]))\n'+s[j:]
s=s.replace("src.index('size = {m: np.mean')","src.index('part = lambda')")
open(p,'w').write(s)
E
time timeout 1500 executed/oosterwijk-2017/.venv/bin/python $TMPDIR/full.py 2>&1 | tail; date -u
```

```
before interpolation, in each subject's own space, mean over subjects:
   share of gray-matter voxels selected at least once: {250: '0.0148', 1000: '0.0194', 4000: '0.0245'}
   size in the voxels already selected at 250 iterations: permuted {250: '1.14e-01', 1000: '6.89e-02', 4000: '3.98e-02'}  true {250: '1.33e-01', 1000: '1.26e-01', 4000: '1.23e-01'}
   permuted, 4000 over 250 iterations: median over subjects 0.35, range 0.31 to 0.38; independent draws in every iteration would give 0.25
   permuted, in the voxels first selected since the length before: {250: '1.14e-01', 1000: '1.97e-01', 4000: '1.99e-01'}
SCALED NULL, an extrapolation: the null of 4000 iterations multiplied by 0.20, the factor by which an average of independent draws shrinks between 4000 and 100 000 iterations. No run of 100 000 was made

real	6m52.604s
user	19m55.743s
sys	0m53.723s
Fri Jan  1 08:29:43 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import yaml,os,re,numpy as np
from scipy import stats
s=open('attempts/oosterwijk-2017-01.yaml').read(); d=yaml.safe_load(s)
for w in range(98,112):
    for kw in ({},):
        t=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
        a,b=s.splitlines(),t.splitlines(); print(w,t==s,len(a),len(b),sum(x!=y for x,y in zip(a,b)))
T=os.environ['TMPDIR']
def tab(head):
    L=open(T+'/d/optimization_set.txt').read(); L=L[L.index(head+"']"):]; L=L[L.index('by subject:'):].splitlines()
    return L[1].split(),np.array([[float(v) for v in l.split()[1:]] for l in L[2:5]])
for h in('claim:figs3-optimization-self','claim:figs3-optimization-cross'):
    n,x=tab(h); k=[i for i,v in enumerate(n) if v not in('sub-06','sub-26')]
    for z in(x,x[:,k]): r=stats.ttest_1samp(z.T,.333); print(h,z.shape,z.mean(1).round(4),r.statistic.round(2),r.pvalue)
E
python3 $TMPDIR/chk.py
cat >> $TMPDIR/two.py <<'E'
print('within set, session',stats.ttest_ind(x[(s==1)&o],x[s==2]),x[(s==1)&o].mean()-x[s==2].mean())
E
executed/oosterwijk-2017/.venv/bin/python $TMPDIR/two.py | tail -1
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/chk.py", line 1, in <module>
    import yaml,os,re,numpy as np
ModuleNotFoundError: No module named 'numpy'
within set, session TtestResult(statistic=np.float64(2.364364129528229), pvalue=np.float64(0.03965684323428639), df=np.float64(10.0)) 0.14314285714285707
```

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import yaml
s=open('attempts/oosterwijk-2017-01.yaml').read(); d=yaml.safe_load(s)
for w in (98,99,100,101,102,103,104,105,106,110):
    t=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    a,b=s.splitlines(),t.splitlines(); print(w,t==s,len(a),len(b),sum(x!=y for x,y in zip(a,b)))
import difflib
t=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
print('\n'.join(list(difflib.unified_diff(s.splitlines(),t.splitlines(),lineterm='',n=0))[:16]))
E
python3 $TMPDIR/y.py
sed -i '1s/.*/import os,re,numpy as np/; /^s=open/d; /^for w in/,/print(w/d' $TMPDIR/chk.py; executed/oosterwijk-2017/.venv/bin/python $TMPDIR/chk.py
```

```
98 False 1511 1561 1443
99 False 1511 1557 1433
100 False 1511 1548 1430
101 False 1511 1514 1448
102 False 1511 1509 1377
103 False 1511 1487 1416
104 False 1511 1473 1405
105 False 1511 1472 1414
106 False 1511 1469 1417
110 False 1511 1439 1399
--- 
+++ 
@@ -71 +71,4 @@
-  measured: [0.582, 0.565, 0.661]
+  measured:
+  - 0.582
+  - 0.565
+  - 0.661
@@ -131 +134,4 @@
-  measured: [0.546, 0.553, 0.541]
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import json
D='entries/oosterwijk-2017/'
def edit(nb,reps,inserts=()):
    p=D+nb+'.ipynb'; d=json.load(open(p)); C=d['cells']
    for i,a,b in reps:
        s=''.join(C[i]['source']); assert s.count(a)==1,(nb,i,s.count(a),a[:70]); C[i]['source']=s.replace(a,b).splitlines(True)
    for after,cells in sorted(inserts,reverse=True):
        C[after+1:after+1]=cells
    assert len({c['id'] for c in C})==len(C)
    json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
ALLC=("a design with nothing added are assumed, and every claim is also run under the other readings.","a design with nothing added are assumed, and every tested claim is also run under the other readings.\n- Other assumptions are that session 2 of sub-21 is the thirteenth optimization session, that the test on the optimization set takes 12 subjects against 8, that the two self-focused runs are combined with fixed effects before the group level, and, for the weight map, that the true and permuted runs are equally long and weights are averaged with their sign.")
cells=[dict(cell_type='code',id='c1-set-session',metadata=dict(tags=['session-and-set']),execution_count=None,outputs=[],source='''# Session and set are not independent groups: every subject tested in session 2 is also in the optimization set
s1, inset = (T.session == 1).values, T.optimization.values
x = score(main["cross"][0])
for name, g in (("session 1, not in the set", s1 & ~inset), ("session 1, in the set", s1 & inset), ("session 2, in the set", ~s1 & inset), ("session 2, not in the set", ~s1 & ~inset)):
    print(f"{name:27s} {g.sum()} subjects" + (f", mean cross score {x[g].mean():.3f}" if g.any() else ""))
for name, a, b in (("set, within session 1", s1 & inset, s1 & ~inset), ("session, within the set", s1 & inset, ~s1 & inset)):
    t = stats.ttest_ind(x[a], x[b])
    print(f"{name:27s} difference {x[a].mean() - x[b].mean():+.3f}, t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
print("both in one linear model, each adjusted for the other (session 1 less 2; in the set less not in it):")
X = np.c_[np.ones(len(x)), s1, inset].astype(float)
for name, v in ROWS:
    y = score(v["cross"])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    df = len(y) - X.shape[1]
    se = np.sqrt(((y - X @ b) ** 2).sum() / df * np.diag(np.linalg.inv(X.T @ X)))
    p = 2 * stats.t.sf(np.abs(b / se), df)
    print(f"{name:42s} session {b[1]:+.3f}, p = {p[1]:.3f};  set {b[2]:+.3f}, p = {p[2]:.3f}")'''.splitlines(True)),
 dict(cell_type='markdown',id='c1-set-session-text',metadata={},source='''The two group effects should not be read as two separate failures. All 7 subjects tested in their second session are also in the optimization set, so the two groupings overlap. In the main reading the mean cross score is 0.43 for those 7, 0.58 for the 5 subjects of the set
tested in their first session, and 0.63 for the 8 outside it. Within the first session the set makes a difference of -0.05 (p = 0.32), and with both factors in one model the effect of the set is -0.05 (p = 0.34) and that of the session 0.14 (p = 0.02). Much of the difference
between the sets may therefore be the difference between the sessions. The paper tests each factor alone, and so does the criterion, so this changes neither outcome.'''.splitlines(True))]
edit('within_subject_decoding',[
 (4,"and movement under 3 mm within runs for the subjects kept.","and in-plane resolution 64 x 64 with a field of view of 240 mm and voxels of 3 mm. It excluded a subject from the validation set for movement over 3 mm within runs."),
 (6,"so\nevents and volumes share a clock.","so\nevents and volumes share a clock. No validation run has a translation range over 3 mm (the largest is 2.00 mm), in line with the paper's exclusion. Two runs of the optimization sessions do, which the second notebook shows.\n\nThe raw images have a matrix of 80 x 80, where the Methods print 64 x 64. The Methods' own field of view and voxel size give 80 (240 mm / 3 mm), as in the files, so the printed 64 appears to be an error in the paper.\n\n"),
 (41,"with derivatives 0.033, the last two of which would be not reproduced.","with derivatives 0.033, the last two of which would be not reproduced. The code's order of steps (V1) gives 0.027, also not reproduced."),
 (41,"they do not settle it.","they do not settle it. The result is undecided at the 0.05 threshold. It is not evidence that the two scores are uncorrelated."),
 (46,'print(T.round(3).to_string(index=False))','''shown = T.round(3).astype({"p_self": object, "p_cross": object})
for w in ("self", "cross"):
    n = null[S.MAIN][w].shape[1]
    shown["p_" + w] = [fmtp(v, n) for v in T["p_" + w]]          # none of n permutations above the score is printed as below 1/n
print(shown.to_string(index=False))'''),
 (53,"candidate splits under each of them.","candidate splits under each of them. The code's order of steps (V1) gives p = 0.071 with 12 against 8, which would also reproduce it."),
 (60,*ALLC),
 (60,"Two fail in the main reading and hold in some others;","Two fail in the main reading and hold in some others, and these two are not independent, because every subject tested in session 2 is also in the optimization set;"),
 (60,"at the threshold, and fails in some others.","at the threshold, and fails in some others, so it is undecided."),
 (60,"- Blocks of the other-focused task","- The raw images have a matrix of 80 x 80, where the Methods print 64 x 64.\n- Blocks of the other-focused task"),
],[(53,cells)])
edit('optimization_set',[
 (4,"This is an inference from the files.","This is an inference from the files.\n\nTwo runs have a translation range over 3 mm, self run 2 of sub-06 (3.48 mm) and self run 1 of sub-26 (4.21 mm). The paper excluded a subject for movement over 3 mm from the validation set and states no such rule for the optimization set, so both sessions are kept. A variant of the two\nclaims on the final parameters leaves these two subjects out."),
 (7,'def table(w, expected','still = np.array([r["sub"] not in set(I[I.range_mm > 3]["sub"]) for r in R])\nrows += [(f"variant, {still.sum()} without over 3 mm", {w: rows[0][1][w][still] for w in both})]\ndef table(w, expected'),
 (7,"t(12) {fmt(","t({len(x) - 1}) {fmt("),
 (10,"the T1w-space variant agree.","the T1w-space variant agree, and so does the variant without the two subjects who moved more than 3 mm."),
 (13,"The five seeds and all four readings give this outcome.","The five seeds and all four readings give this outcome, and so does the variant without the two subjects who moved more than 3 mm. The pattern of significance is not the same in all of them: with motion parameters interoception (0.524, p = 0.017) is also below 0.05/3, against the claim, though not below 0.05/6."),
 (17,*ALLC),
 (17,"- The dataset does not mark","- Two optimization runs of retained subjects have a translation range over 3 mm (sub-06 and sub-26). Leaving the two out changes neither outcome on the final parameters.\n- The dataset does not mark"),
])
edit('standard_space_maps',[
 (40,"which would be not reproduced. In the SF-task","which would be not reproduced. Without a filter none is at z = 2.7, but at z = 2.58 167 voxels are significant over action. In the SF-task"),
 (50,'''The signed average of a permuted weight tends to zero as iterations are
added, so the map depends on the number of iterations in both runs.''','''Averages are taken over the iterations that selected a voxel. In a
voxel that is selected again and again the signed average of the permuted weights shrinks as iterations are added, while each longer run also adds voxels selected only once or a few times, with large averages. The map therefore depends on the number of iterations in both runs.'''),
 (50,"The last part shows what unequal lengths do: the null is multiplied by the factor by which it would shrink at 100 000 iterations, while the true weights stay as they are.",
  "The last part shows what a null scaled down by calculation does, as in the first version of this notebook. The null of 4000 iterations is multiplied by 0.20, the factor by which an average of independent draws would shrink between 4000 and 100 000 iterations, while the true weights stay as they are. This is an extrapolation, not a run, and it leaves out the voxels that a longer run adds."),
 (52,'''That result was produced by the unequal lengths. With such a null the true run gives 14 regions, but a run with permuted labels in its place gives 10, which would also count as partially reproduced. With
equal lengths a permuted run gives no voxel.''','''That result was produced by the scaling of the null. With the null of 4000 iterations multiplied by 0.20 the true run gives 14 regions, but a run with permuted labels in its place gives 10, which would also count as partially reproduced. Unequal lengths
alone do not do this: permuted runs of 250 and 1000 iterations against the unscaled null of 4000 give no voxel, and neither do permuted runs of equal length.

Nor is 0.20 the size the null would have at 100 000 iterations. In the voxels already selected at 250 iterations the permuted average does shrink, to 0.35 of its size at 4000 iterations (median; 0.31 to 0.38 over subjects), less than the 0.25 of independent draws. But the voxels first selected later have larger
averages (0.20 against 0.11 at the start), and the mean size over the brain rises, from 1.10e-03 to 1.35e-03 and 1.57e-03 at 250, 1000 and 4000 iterations. The scaled null is thus smaller than these runs give reason to expect.'''),
 (53,*ALLC),
 (53,"A null from a longer run than the true one makes regions appear in permuted data.","A null scaled down by calculation to 100 000 iterations makes regions appear in permuted data (10 of 16). A null that comes from a longer run than the true one (4000 iterations against 250 or 1000) does not."),
])
p=D+'README.md'; s=open(p).read()
a=s[s.index('The assumptions are about details'):s.index('The attempt record, with the reasons')]
s=s.replace(a,'''Most assumptions are about details of the first-level model that the paper does not give: a high-pass filter
at FEAT's default of 100 s, no confound regressors and no temporal derivatives. The notebooks show the other
readings for every tested claim. Some outcomes rest on other assumptions, alone or as well: session 2 of sub-21
as the thirteenth optimization session (the three claims on the optimization set), 12 subjects against 8 in the
test on the optimization set (`tables3-no-optimization-set-effect`), a fixed-effects average of the two
self-focused runs (the five `fig5-self` claims), and, for the weight map of Figure 4, true and permuted runs of
equal length and weights averaged with their sign.

Two outcomes sit at a threshold. The correlation between self- and cross-analysis scores is undecided
(p = 0.071, 0.011 to 0.071 over five seeds, and 0.049 with the iterations of all five together), and the best
analysis settings differ by less than the subjects do. The two group differences in cross-analysis scores are
not separate failures, because every subject tested in session 2 is also in the optimization set. ''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit3.py && git diff --stat && sed -n 50,85p entries/oosterwijk-2017/README.md; grep -n "every claim\|five .fig5-self" -r entries/oosterwijk-2017
```

```
entries/oosterwijk-2017/README.md                  | 15 +++--
 entries/oosterwijk-2017/optimization_set.ipynb     | 17 ++++--
 entries/oosterwijk-2017/sharedstates.py            | 18 ++++++
 entries/oosterwijk-2017/standard_space_maps.ipynb  | 32 +++++++----
 .../oosterwijk-2017/within_subject_decoding.ipynb  | 66 +++++++++++++++++++---
 5 files changed, 121 insertions(+), 27 deletions(-)
readings for every tested claim. Some outcomes rest on other assumptions, alone or as well: session 2 of sub-21
as the thirteenth optimization session (the three claims on the optimization set), 12 subjects against 8 in the
test on the optimization set (`tables3-no-optimization-set-effect`), a fixed-effects average of the two
self-focused runs (the five `fig5-self` claims), and, for the weight map of Figure 4, true and permuted runs of
equal length and weights averaged with their sign.

Two outcomes sit at a threshold. The correlation between self- and cross-analysis scores is undecided
(p = 0.071, 0.011 to 0.071 over five seeds, and 0.049 with the iterations of all five together), and the best
analysis settings differ by less than the subjects do. The two group differences in cross-analysis scores are
not separate failures, because every subject tested in session 2 is also in the optimization set. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/oosterwijk-2017-01.yaml`](../../attempts/oosterwijk-2017-01.yaml).

Checks of the data that were made: volumes, slices and repetition time of every run used against the paper;
trials per class and durations in every events file; the clock shared by events and volumes, by moving the
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/oosterwijk-2017/README.md'; s=open(p).read()
s=s.replace("optimization set. The attempt record, with the reasons and the differences from the paper's method, is\n[`att","optimization set.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`att")
open(p,'w').write(s)
p='entries/oosterwijk-2017/optimization_set.ipynb'; s=open(p).read()
assert s.count('{still.sum()} without over 3 mm')==1
open(p,'w').write(s.replace('{still.sum()} without over 3 mm','{still.sum()} subjects under 3 mm'))
E
cat > $TMPDIR/smoke.py <<'E'
import json,re,os,sys,types
import numpy as np,pandas as pd
from scipy import stats
sys.path.insert(0,'entries/oosterwijk-2017'); import sharedstates as S
g=np.random.default_rng(0)
def src(nb,f): return next(''.join(c['source']) for c in json.load(open(f'entries/oosterwijk-2017/{nb}.ipynb'))['cells'] if f(c))
tag=lambda t:(lambda c:t in (c['metadata'].get('tags') or []))
W='within_subject_decoding'
subs=['sub-%02d'%i for i in(1,2,3,4,5,6,7,8,9,12,13,15,16,17,19,20,22,23,24,26)]
opt={s:0 for s in subs if s in'sub-01 sub-02 sub-06 sub-07 sub-08 sub-13 sub-15 sub-17 sub-19 sub-20 sub-23 sub-26'}
ses2={6,7,8,19,20,23,26}
R=[dict(sub=s,ses='ses-%d'%(1+(int(s[4:]) in ses2)),main=[dict(voxels=[5.])]) for s in subs]
C=lambda *k:g.integers(1,20,(*k,3,3))+np.eye(3,dtype=int)*8
main={w:[C(20)]*5 for w in('self','cross')}; null={S.MAIN:{w:C(20,400)-np.eye(3,dtype=int)*7 for w in main}}
ROWS=[("main",{w:main[w][0] for w in main}),("x",{w:C(20) for w in main})]
E=dict(R=R,S=S,np=np,pd=pd,stats=stats,main=main,null=null,ROWS=ROWS,optimization=opt,prec=S.precision,score=lambda c:S.precision(c).mean(1))
r=src(W,tag('results')); exec(r[r.index('def fmtp'):r.index('print("mean precision')],E)
exec(src(W,tag('claim:tables3-all-subjects-above-chance-self')),E); exec(src(W,tag('session-and-set')),E)
O='optimization_set'
R=[dict(sub=s,main=[dict(self=C(1),cross=C(1),voxels=[3.])]*5,readings={k:dict(self=C(1),cross=C(1)) for k in S.READINGS},native=dict(self=C(1),cross=C(1),voxels=[2.])) for s in subs[:13]]
E=dict(R=R,S=S,np=np,pd=pd,stats=stats,I=pd.DataFrame(dict(sub=subs[:13],range_mm=[1.]*11+[4.,5.])))
exec(src(O,lambda c:'def table(w' in ''.join(c['source'])),E); exec(src(O,tag('claim:figs3-optimization-cross')),E)
E
executed/oosterwijk-2017/.venv/bin/python $TMPDIR/smoke.py | cut -c1-190; python tools/entry.py check entries/oosterwijk-2017; date -u
```

```
subject  session  optimization  self  cross p_self p_cross  voxels
 sub-01        1          True 0.593  0.461 0.0100  0.1125       5
 sub-02        1          True 0.425  0.432 0.2425  0.1700       5
 sub-03        1         False 0.516  0.405 0.0550  0.3025       5
 sub-04        1         False 0.394  0.544 0.3425  0.0200       5
 sub-05        1         False 0.530  0.606 0.0300  0.0025       5
 sub-06        2          True 0.540  0.668 0.0200 <0.0025       5
 sub-07        2          True 0.469  0.512 0.1150  0.0325       5
 sub-08        2          True 0.437  0.470 0.1750  0.1150       5
 sub-09        1         False 0.381  0.483 0.4200  0.0875       5
 sub-12        1         False 0.487  0.478 0.1000  0.0625       5
 sub-13        1          True 0.574  0.440 0.0100  0.1775       5
 sub-15        1          True 0.436  0.466 0.1875  0.1025       5
 sub-16        1         False 0.515  0.629 0.0525  0.0050       5
 sub-17        1          True 0.375  0.428 0.4450  0.2075       5
 sub-19        2          True 0.503  0.454 0.0500  0.1525       5
 sub-20        2          True 0.507  0.431 0.0500  0.1975       5
 sub-22        1         False 0.470  0.503 0.1050  0.0550       5
 sub-23        2          True 0.521  0.439 0.0425  0.1725       5
 sub-24        1         False 0.450  0.416 0.1400  0.2725       5
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/oosterwijk-2017 > $TMPDIR/run.log 2>&1; tail -15 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/oosterwijk-2017-01.yaml'
s=open(P).read(); d=yaml.safe_load(s)
O={o['claim']:o for o in d['outcomes']}
def rep(c,a,b):
    assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def dev(c,a,b):
    h=[i for i,x in enumerate(O[c]['deviations']) if a in x]; assert len(h)==1,(c,a,h); O[c]['deviations'][h[0]]=O[c]['deviations'][h[0]].replace(a,b)
c='figs6-self-cross-uncorrelated'
rep(c,"the last two of which would be not reproduced.","the last two of which would be not reproduced. The code's order of steps (V1) gives 0.027, also not reproduced.")
rep(c,"they do not settle it.","they do not settle it. The result is undecided at the 0.05 threshold, and is not evidence that the two scores are uncorrelated.")
OV=(" This failure and that of {} should not be read as two separate ones. All 7 subjects tested in session 2 are also in the optimization set. The mean cross score is 0.43 for them, 0.58 for the 5 subjects of the set tested in session 1 and 0.63 for the 8 outside it. With both factors in one model the session makes a difference of 0.14 (p = 0.02) and the set of -0.05 (p = 0.34), so much of the difference between the sets may be that between the sessions.")
rep('tables3-no-session-effect',"The code's order of steps gives p = 0.047.","The code's order of steps gives p = 0.047."+OV.format('tables3-no-optimization-set-effect'))
rep('tables3-no-optimization-set-effect',"candidate splits under each of them.","candidate splits under each of them. The code's order of steps (V1) gives p = 0.071 with 12 against 8, which would also reproduce it."+OV.format('tables3-no-session-effect'))
rep('figs3-optimization-self',"the T1w-space variant agree.","the T1w-space variant agree, and so does a variant without the two subjects who moved more than 3 mm.")
rep('figs3-optimization-cross',"The five seeds and all four readings give this outcome.","The five seeds and all four readings give this outcome, and so does a variant without the two subjects who moved more than 3 mm. The pattern of significance is not the same in all of them: with motion parameters interoception (0.524, p = 0.017) is also below 0.05/3, against the claim, though not below 0.05/6.")
for c in ('figs3-optimization-self','figs3-optimization-cross','figs2-optimal-parameters'):
    i=[k for k,x in enumerate(O[c]['deviations']) if 'sub-21' in x][0]
    O[c]['deviations'].insert(i+1,"Two runs of the optimization sessions have a translation range over 3 mm (sub-06, 3.48 mm, and sub-26, 4.21 mm) and are kept. The paper excluded a subject for such movement from the validation set (Methods, Subjects) and states no rule for the optimization set."+("" if 'figs2' in c else " A variant leaves both subjects out."))
rep('fig5-other-interoception-no-insula',"which would be not reproduced. In the SF-task","which would be not reproduced. Without a filter none is at z = 2.7, but at z = 2.58 167 voxels are significant over action. In the SF-task")
c='fig4-weight-regions'
rep(c,"That result was produced by the unequal lengths. With such a null the true run gives 14 regions, but a run with permuted labels in its place gives 10, which would also count as partially reproduced. With equal lengths a permuted run gives no voxel.",
"That result was produced by the scaling of the null. With the null of 4000 iterations multiplied by 0.20 the true run gives 14 regions, but a run with permuted labels in its place gives 10, which would also count as partially reproduced. Unequal lengths alone do not do this: permuted runs of 250 and 1000 iterations against the unscaled null of 4000 give no voxel, and neither do permuted runs of equal length. Nor is 0.20 what these runs lead one to expect at 100 000 iterations. In voxels selected again the permuted average shrinks (to 0.35 of its size from 250 to 4000 iterations, where independent draws would give 0.25), but longer runs add voxels with large averages, and the mean size over the brain rises (1.10e-03, 1.35e-03 and 1.57e-03 at 250, 1000 and 4000).")
dev(c,"With a null shrunk to its expected size at 100 000 iterations the true run gives 14 regions, and a permuted run in its place gives 10, so that comparison is not used.",
"A null scaled down by calculation to 100 000 iterations (the null of 4000 multiplied by 0.20) gives 14 regions for the true run and 10 for a permuted run in its place, so that comparison is not used.")
F=d['findings']
a="With signed averaging the size of the null falls as iterations are added, so the map cannot be repeated without this number. A null from a longer run than the true one also makes regions appear in permuted data (10 of 16 here)."
assert F[13]['statement'].count(a)==1
F[13]['statement']=F[13]['statement'].replace(a,"With signed averaging the permuted average of a voxel that is selected again shrinks as iterations are added, while longer runs add voxels with large averages, so the map depends on this number and cannot be repeated without it. A null scaled down by calculation to 100 000 iterations makes regions appear in permuted data (10 of 16 here). A null of 4000 iterations, longer than the run it is compared with, does not.")
F.append(dict(kind='paper_inconsistency',about='paper',statement="The Methods print an in-plane resolution of 64 x 64 for the functional images, with a field of view of 240 x 240 mm and voxels of 3 x 3 x 3 mm. The last two imply a matrix of 80 x 80, and the raw images have 80 x 80 voxels of 3 mm.",notebook='within_subject_decoding.ipynb',output='sanity'))
# round 2: the report's own words
NC="No change."
A=lambda o,r,p=NC:(o,r,p)
R,Q,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
V={
'fig3-self-above-chance':A(R,"Agree (W19)."),
'fig3-self-precision-values':A(R,"Agree (W22). Rests on the filter; without one it is partial."),
'fig3-cross-above-chance':A(R,"Agree (W25)."),
'fig3-cross-precision-values':A(N,"Agree (W28). Holds in every row. The high cross-analysis precision has no established cause.","No change. The text already says that the cause is not established."),
'figs5-self-recall':A(R,"Agree (W31). Rests on the filter."),
'figs5-cross-recall-action-situation':A(Q,"Agree (W34)."),
'figs5-cross-interoception-rarely-predicted':A(Q,"Agree (W37)."),
'figs6-self-cross-uncorrelated':A(R,"Agree that the criterion is met, low confidence (W40). The claim's seed gives p = 0.071, and the criterion asks only for p ≥ 0.05. The run with the least Monte Carlo error, the five seeds pooled, gives r = 0.45 and p = 0.049, on the other side. Motion parameters, derivatives and V1 are also below 0.05. This is an undecided result, not evidence of no correlation. W41 and its note list the readings below 0.05 but omit V1 (p = 0.027, not reproduced, W40).","The conclusion, the summary and the notes now say that the result is undecided at the threshold and is not evidence of no correlation, and they give V1 (p = 0.027). Outcome unchanged."),
'figs6-cross-scores-two-groups':A(Q,"Agree (W43). Without a filter it is reproduced."),
'tables3-all-subjects-above-chance-self':A(N,"Agree (W46). sub-08 is now below 1/3 under all five seeds. The per-subject p columns in W46 still print 0.000.","The p columns now print a value that no permutation reaches as below one over their number (<0.0025). Outcome unchanged."),
'tables3-no-session-effect':A(N,"Agree under reading (a) (W49). Two other readings reverse it. The two Table 3 group effects are not independent, and the text does not say so. Much of the \"set\" effect may be the session effect. This changes neither outcome under its criterion, but they should not be read as two separate failures.","A cell after the two tests now gives the mean of each group, each effect within one level of the other factor, and both in one model, under every seed and reading. The notebook, README and notes say that the two are not separate failures. Outcome unchanged."),
'tables3-no-optimization-set-effect':A(N,"Agree, low confidence (W52). It depends on the unidentified thirteenth subject. W53 and its note omit that V1 gives p = 0.071 on the 12/8 split, which would be reproduced (W52). The two Table 3 group effects are not independent, and the text does not say so. From W46, all 7 session-2 subjects are also in the optimization set. Mean cross scores are about 0.43 for them, 0.58 for session-1 subjects in the set, and 0.63 for those outside it. Much of the \"set\" effect may be the session effect.","V1 is now in the conclusion and the notes. The overlap with the session is shown in a new cell. In the main reading the effect of the set is -0.05 (p = 0.34) once the session is in the model. Outcome unchanged, as the criterion tests the factor alone."),
'figs7-other-to-self-precision':A(Q,"Agree (W55). With motion parameters it is reproduced."),
'figs7-other-to-self-recall':A(Q,"Agree (W58)."),
'figs8-condition-average-self':A(R,"Agree (M45)."),
'figs8-condition-average-cross':A(Q,"Agree (M48)."),
'figs3-optimization-self':A(R,"Agree (O9). Two optimization runs of retained subjects exceed 3 mm (sub-06, 3.48 mm; sub-26, 4.21 mm). W4 gives \"movement under 3 mm within runs for the subjects kept\" as the paper's description.","The first notebook now gives the paper's rule as the Methods do, an exclusion from the validation set. The second names the two runs, and a variant without the two subjects gives the same outcome. Outcome unchanged."),
'figs3-optimization-cross':A(Q,"Agree (O12). \"The five seeds and all four readings give this outcome.\" This is true of the outcome, but it hides a change in the pattern. With motion parameters interoception is significant at 0.05/3 (O12, flags [1 1 1], p printed as 1.7e-02).","The conclusion and the notes now say that interoception is significant at 0.05/3 with motion parameters. A variant without the two subjects who moved more than 3 mm is added and gives the same outcome. Outcome unchanged."),
'figs2-optimal-parameters':A(N,"Agree, low confidence (O15)."),
'figs1-self-success-no-difference':A(B,"Agree (W10). \"The notebooks show the other readings for every claim\", and the same in the summaries. This does not apply to the two blocked claims. Trivial.","The README and the summaries now say every tested claim."),
'figs1-other-success-interoception-lower':A(B,"Agree (W10). \"The notebooks show the other readings for every claim\", and the same in the summaries. This does not apply to the two blocked claims. Trivial.","The README and the summaries now say every tested claim."),
'fig4-weight-regions':A(N,"Agree, low confidence (M51). 4 of 16 regions with equal lengths, where 8 are needed. It is untested at 100 000 iterations. The region count is still rising (1, 1, 4). Permuted runs of 250 and 1000 iterations against a null of 4000 give 0 voxels and 0 regions. The 10 regions appear only when the 4000-iteration null is multiplied by 0.20, an extrapolation to 100 000. \"With signed averaging the size of the null falls as iterations are added.\" The only sizes printed rise: 1.10e-03, 1.35e-03 and 1.57e-03 at 250, 1000 and 4000 iterations (M51). The likely reason is in the code. Averages are taken over the iterations that selected a voxel, so longer runs add rarely selected voxels with large averages. The fall may hold for a single voxel, but no output shows it and the text does not explain the conflict.","The report is right on both points. The notebook, the notes and finding 14 now say that the 10 regions come from a null scaled down by calculation, and that longer null runs alone give none. A new output shows both effects in each subject's own space. In the voxels already selected at 250 iterations the permuted average shrinks to 0.35 of its size at 4000 (0.31 to 0.38 over subjects), and the voxels added later have larger averages. The text therefore no longer calls 0.20 the expected size of the null at 100 000 iterations. Runs of that length were not made. Outcome unchanged."),
'fig5-self-action-vs-interoception':A(Q,"Agree, 4/6 (M9)."),
'fig5-self-action-vs-situation':A(Q,"Agree, 11/12 (M12)."),
'fig5-self-interoception-vs-action':A(Q,"Agree, 3/4 (M15). It rests only on assumptions other than those about the first-level model, which the README does not name.","The README and the summaries now name the other assumptions, among them the fixed-effects average of the two runs (O5). Outcome unchanged."),
'fig5-self-interoception-vs-situation':A(R,"Agree, 12/12 (M18). It rests only on assumptions other than those about the first-level model, which the README does not name.","The README and the summaries now name the other assumptions, among them the fixed-effects average of the two runs (O5). Outcome unchanged."),
'fig5-self-situation-vs-others':A(Q,"Agree, 12/13 (M21). It rests only on assumptions other than those about the first-level model, which the README does not name.","The README and the summaries now name the other assumptions, among them the fixed-effects average of the two runs (O5). Outcome unchanged."),
'fig5-other-action-vs-interoception':A(R,"Agree, 10/10 (M24)."),
'fig5-other-action-vs-situation':A(R,"Agree, 10/10 (M27)."),
'fig5-other-interoception-vs-action':A(R,"Agree (M30)."),
'fig5-other-interoception-vs-situation':A(R,"Agree, 7/7 (M33)."),
'fig5-other-situation-vs-others':A(Q,"Agree, 10/11 (M36)."),
'fig5-other-interoception-no-insula':A(R,"Agree, fragile (M39). M40 and its note omit that without a filter, at z > 2.58, 167 insula voxels are significant over action (M39).","Added to the conclusion and the notes. Outcome unchanged."),
}
assert list(V)==[o['claim'] for o in d['outcomes']]
for o in d['outcomes']: assert V[o['claim']][0]==o['outcome'],o['claim']
d['verifications']=d['verifications'][:1]+[dict(date='2027-01-01',kind='agent',by=d['verifications'][0]['by'],
 reviewed="Round 2. The three executed notebooks with their conclusions, sharedstates.py, the README, the claims file and the attempt record, with the round 1 report, the relevant parts of the paper and FSL's smoothest.cc. The verifier did not download the data or re-run anything. Its report is transcripts/oosterwijk-2017/verifier-2-report.md. It agreed with all 33 outcomes, four of them with low confidence, and found every assumption stated and reasonable. It found no misreading of the paper that changes a criterion. No finding is rated critical, so there was none to check, and it would not raise any to critical.",
 results=[dict(claim=c,agrees=True,outcome=o,reason=r,response=p) for c,(o,r,p) in V.items()])]
class D(yaml.SafeDumper): pass
D.add_representer(list,lambda y,x:y.represent_sequence('tag:yaml.org,2002:seq',x,flow_style=bool(x) and all(isinstance(v,(int,float)) for v in x)))
def dump(x,w): return yaml.dump(x,Dumper=D,sort_keys=False,width=w,allow_unicode=True)
best=min(range(98,112),key=lambda w:sum(a!=b for a,b in zip(s.splitlines(),dump(yaml.safe_load(s),w).splitlines())))
print('width',best,dump(yaml.safe_load(s),best)==s)
t=dump(d,best); assert '\u2014' not in t and 'rather' not in t
open(P,'w').write(t)
E
python3 $TMPDIR/rec.py && git diff --stat attempts && git diff attempts | grep '^-' | head -60; python tools/entry.py check entries/oosterwijk-2017
```

```
real	70m54.290s
user	237m9.816s
sys	6m50.918s
Installed kernelspec registry-oosterwijk-2017 in executed/oosterwijk-2017/.venv/share/jupyter/kernels/registry-oosterwijk-2017
0 error(s)
pass  within_subject_decoding.ipynb  (1456 s)
pass  optimization_set.ipynb  (1529 s)
pass  standard_space_maps.ipynb  (1253 s)
Fri Jan  1 09:42:23 UTC 2027
```

```
width 100 True
 attempts/oosterwijk-2017-01.yaml | 347 ++++++++++++++++++++++++++++++++++-----
 1 file changed, 304 insertions(+), 43 deletions(-)
--- a/attempts/oosterwijk-2017-01.yaml
-    of which would be not reproduced. One subject carries much of the correlation. Without sub-08, the
-    lowest in both analyses, r is 0.23 (p = 0.337). The rank correlation has p = 0.086. More iterations
-    than in the first round of this attempt (3000 against 400, which gave p = 0.033) moved p across 0.05;
-    they do not settle it. Under the five seeds r is 0.41, 0.44, 0.56, 0.44 and 0.41. Question for the
-    paper''s authors, what high-pass cutoff, confound regressors and derivatives did the first-level models
-    have (O1 and O2)?'
-    gives p = 0.047. Under the five seeds the difference is 0.177, 0.186, 0.151, 0.184 and 0.179 (p 0.001,
-    0.001, 0.010, 0.001, 0.001). Question for the paper''s authors, what high-pass cutoff, confound regressors
-    and derivatives did the first-level models have (O1 and O2)? The reader''s answer (questions/oosterwijk-2017.yaml)
-    as would six or seven of the eight candidate splits under each of them. Under the five seeds the difference
-    of the 12 against 8 split is -0.138, -0.134, -0.125, -0.138 and -0.125 (p 0.014, 0.020, 0.033, 0.017,
-    0.025). Question for the paper''s authors, what high-pass cutoff, confound regressors and derivatives
-    did the first-level models have (O1 and O2)?'
-    The five seeds, the reading with motion parameters and the T1w-space variant agree. It rests on two
-    assumptions. The first is reading (a) of O1 and O2: without a filter situation is 0.700 and with derivatives
-    0.678, above the limit of 0.671, and either would make the claim partially reproduced. The second
[... 28 more lines not kept]
```

**Agent**

The clean run passed in 71 minutes and the record checks with 0 errors. Now I'm comparing the new outputs line by line with the previous run, and the new numbers with the text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/n; python3 $TMPDIR/dump.py $TMPDIR/n
for n in within_subject_decoding optimization_set standard_space_maps; do echo "##### $n"; diff <(grep -v '^--- out$' $TMPDIR/d/$n.txt | grep -v '^$' | grep -v '^=== ') <(grep -v '^--- out$' $TMPDIR/n/$n.txt | grep -v '^$' | grep -v '^=== ') | grep '^[<>]' | cut -c1-330; done
```

```
within_subject_decoding True 63
optimization_set True 18
standard_space_maps True 54
##### within_subject_decoding
< 20 subjects, 23.0 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}
> 20 subjects, 23.4 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}
< 30 in the OF run, and movement under 3 mm within runs for the subjects kept.
> 30 in the OF run, and in-plane resolution 64 x 64 with a field of view of 240 mm and voxels of 3 mm. It excluded a subject from the validation set for movement over 3 mm within runs.
< events and volumes share a clock. The third notebook makes a stricter test, run by run, against every session's event file, and checks the normalization of each subject.
> events and volumes share a clock. No validation run has a translation range over 3 mm (the largest is 2.00 mm), in line with the paper's exclusion. Two runs of the optimization sessions do, which the second notebook shows.
> The raw images have a matrix of 80 x 80, where the Methods print 64 x 64. The Methods' own field of view and voxel size give 80 (240 mm / 3 mm), as in the files, so the printed 64 appears to be an error in the paper.
>  The third notebook makes a stricter test, run by run, against every session's event file, and checks the normalization of each subject.
< parameters 0.010 and with derivatives 0.033, the last two of which would be not reproduced. One subject carries much of the correlation. Without sub-08, the lowest in both analyses, r is 0.23 (p = 0.337). The rank correlation has p = 0.086. More iterations
< than in the first round of this attempt (3000 against 400, which gave p = 0.033) moved p across 0.05; they do not settle it.
> parameters 0.010 and with derivatives 0.033, the last two of which would be not reproduced. The code's order of 
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/oosterwijk-2017-01.yaml'
import yaml
d=yaml.safe_load(open(p).read()); r={x['claim']:x for x in d['verifications'][1]['results']}
print([ (o['claim'],o['outcome']) for o in d['outcomes'] if o['outcome']!=r[o['claim']]['outcome']])
import collections; print(collections.Counter(o['outcome'] for o in d['outcomes']),len(d['findings']))
E
grep -rnE "—|\brather\b" entries/oosterwijk-2017/*.ipynb entries/oosterwijk-2017/*.py entries/oosterwijk-2017/README.md attempts/oosterwijk-2017-01.yaml; git status --short | grep -v '^??'
```

```
[]
Counter({'reproduced': 13, 'partially_reproduced': 12, 'not_reproduced': 6, 'blocked': 2}) 18
 M attempts/oosterwijk-2017-01.yaml
 M entries/oosterwijk-2017/README.md
 M entries/oosterwijk-2017/optimization_set.ipynb
 M entries/oosterwijk-2017/sharedstates.py
 M entries/oosterwijk-2017/standard_space_maps.ipynb
 M entries/oosterwijk-2017/within_subject_decoding.ipynb
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
import json,yaml
D='entries/oosterwijk-2017/'
def edit(nb,reps):
    p=D+nb+'.ipynb'; d=json.load(open(p)); C=d['cells']
    for i,a,b in reps:
        s=''.join(C[i]['source']); assert s.count(a)==1,(nb,i,s.count(a),a[:70]); C[i]['source']=s.replace(a,b).splitlines(True)
    json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
edit('within_subject_decoding',[
 (6,"\n\n The third notebook","\n\nThe third notebook"),
 (55,"may therefore be the difference between the sessions. The paper tests","may therefore be the difference between the sessions.\n\nThis is not settled either. With both factors in the model the effect of the set is not significant in any row (p from 0.21 to 0.60). That of the session is below 0.05 in four of the five seeds (p = 0.098 in the other) and not in the three other readings (p from 0.077 to 0.899) or in V1 (0.253). The paper tests"),
])
edit('standard_space_maps',[
 (52,"Nor is 0.20 the size the null would have at 100 000 iterations.","Nor do these runs give reason to expect a null that small at 100 000 iterations."),
 (52,"(median; 0.31 to 0.38 over subjects), less than the 0.25 of independent draws.","(median; 0.31 to 0.38 over subjects). Independent draws would take it further, to 0.25."),
 (52," The scaled null is thus smaller than these runs give reason to expect.",""),
])
P='attempts/oosterwijk-2017-01.yaml'; d=yaml.safe_load(open(P).read())
a="so much of the difference between the sets may be that between the sessions."
n=0
for o in d['outcomes']:
    if o['claim'] in('tables3-no-session-effect','tables3-no-optimization-set-effect'):
        assert o['notes'].count(a)==1; n+=1
        o['notes']=o['notes'].replace(a,a+" This is not settled: in that model the set is not significant in any seed, reading or variant (p from 0.21 to 0.60), and the session is below 0.05 in four of the five seeds and in none of the three other readings.")
assert n==2
for r in d['verifications'][1]['results']:
    if r['claim']=='figs3-optimization-cross':
        r['reason']+=" It rests only on assumptions other than those about the first-level model, which the README does not name."
        r['response']=r['response'].replace(" Outcome unchanged."," The README and the summaries now name sub-21 as an assumption. Outcome unchanged.")
class Y(yaml.SafeDumper): pass
Y.add_representer(list,lambda y,x:y.represent_sequence('tag:yaml.org,2002:seq',x,flow_style=bool(x) and all(isinstance(v,(int,float)) for v in x)))
open(P,'w').write(yaml.dump(d,Dumper=Y,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/edit4.py && python tools/entry.py check entries/oosterwijk-2017 && git diff --stat && date -u
```

**Agent calls Bash**

```bash
sleep 5; python tools/entry.py all entries/oosterwijk-2017 > $TMPDIR/run.log 2>&1; tail -6 $TMPDIR/run.log; date -u
```

```
0 error(s)
 attempts/oosterwijk-2017-01.yaml                   | 350 ++++++++++++++++++---
 entries/oosterwijk-2017/README.md                  |  17 +-
 entries/oosterwijk-2017/optimization_set.ipynb     |  17 +-
 entries/oosterwijk-2017/sharedstates.py            |  18 ++
 entries/oosterwijk-2017/standard_space_maps.ipynb  |  32 +-
 .../oosterwijk-2017/within_subject_decoding.ipynb  |  68 +++-
 6 files changed, 433 insertions(+), 69 deletions(-)
Fri Jan  1 09:43:07 UTC 2027
```

```
Installed kernelspec registry-oosterwijk-2017 in executed/oosterwijk-2017/.venv/share/jupyter/kernels/registry-oosterwijk-2017
0 error(s)
pass  within_subject_decoding.ipynb  (1473 s)
pass  optimization_set.ipynb  (1537 s)
pass  standard_space_maps.ipynb  (1173 s)
Fri Jan  1 10:53:09 UTC 2027
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/n2; python3 $TMPDIR/dump.py $TMPDIR/n2
for n in within_subject_decoding optimization_set standard_space_maps; do echo "##### $n"; diff <(grep -v -e '^--- out$' -e '^$' $TMPDIR/n/$n.txt) <(grep -v -e '^--- out$' -e '^$' $TMPDIR/n2/$n.txt) | grep '^[<>]' | cut -c1-240; done; sed -n '/^=== \[52\]/,/^=== \[53\]/p' $TMPDIR/n2/standard_space_maps.txt
```

```
within_subject_decoding True 63
optimization_set True 18
standard_space_maps True 54
##### within_subject_decoding
< 20 subjects, 23.4 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}
> 20 subjects, 23.7 min; {'main': 3000, 'main_seed': 600, 'reading': 1500, 'V1': 600, 'perm_iter': 20, 'perm': 400, 'perm_reading': 80, 'perm_whole': 40, 'o2s': 300, 'o2s_perm': 300}
<  The third notebook makes a stricter test, run by run, against every session's event file, and checks the normalization of each subject.
> The third notebook makes a stricter test, run by run, against every session's event file, and checks the normalization of each subject.
< between the sets may therefore be the difference between the sessions. The paper tests each factor alone, and so does the criterion, so this changes neither outcome.
> between the sets may therefore be the difference between the sessions.
> This is not settled either. With both factors in the model the effect of the set is not significant in any row (p from 0.21 to 0.60). That of the session is below 0.05 in four of the five seeds (p = 0.098 in the other) and not in the thre
##### optimization_set
< 13 subjects, 25.2 min; {'main': 500, 'main_seed': 200, 'grid': 300, 'grid_seed': 30, 'grid_reading': 30}
> executed/oosterwijk-2017/.venv/lib/python3.13/site-packages/joblib/externals/loky/process_executor.py:787: UserWarning: A worker stopped while some jobs were given to the executor. This ca
>   warnings.warn(
> 13 subjects, 25.3 min; {'main': 500, 'main_seed': 200, 'grid': 300, 'grid_seed': 30, 'grid_reading': 30}
##### standard_space_maps
< 20 subjects, 12.7 min; {'weights': (250, 1000, 4000), 'weights_short': 500}
> 20 subjects, 12.0 min; {'weights': (250, 1000, 4000), 'weights_short': 500}
< permutations: {'self': [1000, 400, 400, 400, 400], 'cross': [1000, 160, 160, 160, 160]} {'O1 b: no high-pass': 500, 'O2 b: motion
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/oosterwijk-2017; grep -rnE "—|\brather\b" entries/oosterwijk-2017/*.ipynb entries/oosterwijk-2017/*.py entries/oosterwijk-2017/README.md attempts/oosterwijk-2017-01.yaml; git status --short | grep -v '^??'; git diff --stat -- claims questions; date -u
```

```
0 error(s)
 M attempts/oosterwijk-2017-01.yaml
 M entries/oosterwijk-2017/README.md
 M entries/oosterwijk-2017/optimization_set.ipynb
 M entries/oosterwijk-2017/sharedstates.py
 M entries/oosterwijk-2017/standard_space_maps.ipynb
 M entries/oosterwijk-2017/within_subject_decoding.ipynb
Fri Jan  1 10:53:24 UTC 2027
```

**Agent**

The round-2 revision is finished, and no outcome changed or is proposed for change. The verifier agreed with all 33 outcomes, four of them with low confidence. The record stays at 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked.

The final clean run passed all three notebooks in about 70 minutes, and the entry check gives 0 errors. Every number from the previous version came out the same. In the last run `optimization_set` printed a joblib warning that a worker had stopped, but its results are identical to the run before.

**Corrected**
- **Figure 4 null:** the verifier was right. The 10 regions in permuted data come from a null scaled down by calculation, not from a longer null run.
    - A new output shows that the permuted average shrinks in voxels that are selected again, to 0.35 of its size from 250 to 4000 iterations. Longer runs also add voxels with large averages, so the brain-wide mean rises.
    - The text no longer calls the scaled null its "expected size" at 100 000 iterations. The notes, a deviation and finding 14 are corrected too.
- **Self/cross correlation:** now described as undecided at the 0.05 threshold and not as evidence of no correlation. The result with the code's order of steps (p = 0.027) is added.
- **Omitted results:** these are now in the text:
    - the code-order result for the optimization-set test;
    - the significant interoception score with motion parameters in the optimization set;
    - the 167 insula voxels without a filter.
- **README and summaries:** they now name all the assumptions, and say "every tested claim".
- **Per-subject p-values:** values no permutation reached now print as below 1/400.

**Added**
- **Session and optimization-set effects:** a new analysis of how the two overlap. In the main reading much of the set effect may be the session effect (adjusted p = 0.34 for set, 0.02 for session). The session part does not hold in one seed or in the other readings, and the text says so.
- **Movement over 3 mm:** a variant without the two optimization subjects who moved more than 3 mm. Both outcomes tested with it stay the same.
- **Finding 18:** the paper prints a 64 × 64 matrix, but its own field of view and voxel size imply 80 × 80, as in the files.

**Not done**
- Figure 4 was not run at 100 000 iterations, which is 25 times the longest run here.
- The effect of fMRIPrep's distortion correction was not tested, because that needs preprocessing again from the raw images.
- The filter, confounds and derivatives, and who the thirteenth subject was, remain questions for the paper's authors.
- No question for a reader was added, as the verifier found no misreading that changes a criterion.
- No finding is rated critical, so round 2 has no `findings` block.

## End of run

45 turns, 161 minutes, $9.54 at API prices, result: success.
