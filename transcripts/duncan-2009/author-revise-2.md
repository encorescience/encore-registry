# duncan-2009 · author-revise-2 · run 52869325625

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/duncan-2009/verifier-2-report.md; ls -R entries/duncan-2009 transcripts/duncan-2009 paper questions | head -80; wc entries/duncan-2009/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Thu Dec 31 00:39:13 UTC 2026
## 1. Outcomes

The claims file and the attempt record both have 32 claims. The record has 18 reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. **I agree with all 32 outcomes**, applying the claims file's criteria to the printed values. The README and Summary tables match the record, including the 15 "assumption" marks.

**Outcomes that changed since round 1**
- **inter-words-distance-to-group: reproduced.** I agree. 13.736 mm is inside the 13.7 limit, and all 24 readings and all 12 label-23 readings pass (cell 74). It is narrow: 56% of the choices of 45 subjects pass.
- **intra-peak-distance: not reproduced.** I agree under the adopted reading, with 8.57 and 7.43 mm (cell 88). It is the only one of 24 readings that gives this. 21 readings reproduce the claim. The 45 subjects with responses and the label-23 outline give partial.

**Agreed, but fragile**
- **group-ventral-objects-words-equal** (cell 49). It holds in 6 of 24 readings, all with the same Z of 2.71. At the printed peak Z is 4.56, which would fail.
- **inter-words-all-have-peak** (cell 65). It becomes partial (2.83) when Z is divided by its spread on noise.
- **fig3b-contiguous-highest-threshold** (cell 115). It becomes partial after the noise correction, both with the filter (0.126) and without it (0.162). The note gives only the first.
- **fig3a-overlap-highest-thresholds** (cell 103). It now passes only for objects. The region mean (0.401) and words (0.421) are outside the tolerance at Z > 4.
- **intra-peaks-same-place and intra-peaks-far-apart** (cells 91, 94). Readings span all three outcomes, and the label-23 outline gives not reproduced for both. The notes omit the label-23 result.

**Blocked: inter-words-peak-anatomy.** I agree. The approximation was run and failed its own check, with 30 of 48 subjects against the 80% asked (cell 71).

**Assumptions.** All 15 outcomes marked `assumed: true` state their assumption.
- *Rates of 0 and 1, M6(a), M7, p < 
[... 161 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95e7466f-8816-4afa-b518-4b2027461d27/tool-results/bbycr620n.txt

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
sed -n 45,330p docs/protocol.md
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
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md; ls; ls attempts* targets claims 2>/dev/null | grep -i duncan; git ls-files | grep duncan-2009; cat questions/duncan-2009.yaml
```

```
Exit code 1
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 385,520p docs/protocol.md
```

```
supports but does not prove is reported as consistent with the data, not as
shown. Where they disagree, trust the data, say so in the notebook,
and record it as a finding. A check that passed is not a finding: the
notebook shows it, and the entry's README says which checks were made.

Show each problem in the data with code. Give it a cell of its own, tagged
`finding-<short-name>`, that loads only what it needs and prints the values
that show the problem (the two recordings' correlation, the timestamps that
are not seconds, the counts that differ), in a few lines that a reader could
copy and run. The finding in the attempt record names that cell, and the
dataset's page links to it, as a claim's outcome links to the cell that
tests it.

### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,690p docs/protocol.md
```

**Agent calls Bash**

```bash
wc attempts/duncan-2009-01.yaml; head -c 30000 attempts/duncan-2009-01.yaml; ls transcripts/duncan-2009* executed | head -40; ls questions | grep duncan
```

```
- `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
  - `not_reproduced`: the analysis ran and the result differs.
  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
    When the paper states a chance level or false-positive rate for a
    selection, compute it with your procedure. If yours is far from the
    paper's, the procedures differ, and the outcome is `blocked` with
    `methods_underspecified` even though the analysis ran.

  The criterion decides the outcome. Where the claim's statement says more
  than the criterion tests (a p-value, a second condition), the notes say
  whether that part holds.
- **`deviations`**: every way the test differed from the paper's method or
  data. One session of four, a substituted model, a threshold the paper does
  not state. A method detail taken from the paper cites its passage (step
  1.6).
- **`assumed`**: `true` on an outcome that rests on an assumption about a
  method the paper leaves open (step 1.6); a deviation says what was assumed
  and why.
[... 151 more lines not kept]
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95e7466f-8816-4afa-b518-4b2027461d27/tool-results/bpzv2uq4a.txt

Preview (first 2KB):
  970 10234 64900 attempts/duncan-2009-01.yaml
schema_version: 3
id: duncan-2009-01
datasets:
- archive: openneuro
  id: ds000107
  version: '00001'
  doi: 10.18112/openneuro.ds000107.v00001
  relation: primary
paper: doi:10.1016/j.neuroimage.2009.03.014
date: '2026-12-30'
entry: duncan-2009
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 34,330p attempts/duncan-2009-01.yaml
```

```
names; the labels bring in no measurements.
  source: https://templateflow.s3.amazonaws.com/tpl-fsaverage/, files tpl-fsaverage_hemi-L_den-164k_white.surf.gii
    (version id AA_medONXBi0Hdml4a6rvtCcbwgkO5p1), _pial.surf.gii (MypxH_gR5jc8Wxr0Ird.LfegEiTWP207), _atlas-Destrieux2009_dseg.label.gii
    (EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm) and _atlas-Desikan2006_seg-aparc_desc-original_dseg.label.gii (2imFnYak.24iOxhT3.MIDo2USOv9aXKK)
outcomes:
- claim: behav-accuracy
  outcome: reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:behav-accuracy
  measured:
  - 0.833
  - 0.011
  notes: The hit rate is 0.833 (0.791 +/- 0.079) and the false alarm rate 0.0110 (0.011 +/- 0.0011), over 45
    subjects. The two readings of which press belongs to which trial give the same assignment for every trial,
    and could not differ, as no recorded time is later than 999 ms. Hit rates run from 0.51 to 0.98 over subjects.
  deviations:
  - The 45 subjects with responses in both runs are used. The paper had 39. sub-41's second run is cut off
    after 339 of 384 trials.
- claim: behav-dprime-category
  outcome: reproduced
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,620p attempts/duncan-2009-01.yaml
```

```
- claim: inter-objects-all-have-peak
  outcome: reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:inter-objects-all-have-peak
  measured: 3.2
  notes: The lowest peak over 49 subjects is Z = 3.20 (sub-28), above the 2.43 allowed. The mean is 8.1 and
    the SD 2.4 (paper 7.1 and 2.4). All 24 readings (12 different ones in the lateral mask) agree, with a lowest
    peak of 3.05 or more, and so do the corrections of Z for its spread on noise (2.79 or more).
  deviations:
  - FSL 4.0 is replaced by its published algorithms written in Python, with ANTs for registration (localiser.py).
    First level Z values on simulated noise are 11 to 15% too spread with the filter and 4 to 7% without, so
    absolute Z values and counts above a threshold are approximate. The notebook shows each imaging claim with
    Z brought down for this.
  - All 49 subjects of the dataset are used. The paper reports 45 and does not say which. For sub-43, whose
    events files hold two passes, the pass that fits the images better is used, set to its own start.
- claim: inter-objects-peak-anatomy
  outcome: partially_reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:inter-objects-peak-anatomy
  measured:
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,970p attempts/duncan-2009-01.yaml; ls -la executed executed/duncan-2009 transcripts/duncan-2009; git status --short | head
```

```
notebook: reproduce_duncan_2009.ipynb
  output: claim:active-voxels-threshold-effect
  notes: Threshold has F(4,192) = 446.5 for words and 328.3 for objects, with p of 1.2e-84 or less. Every reading
    gives p below 1e-73. The number of voxels cannot rise with the threshold, so this result was to be expected.
  deviations:
  - FSL 4.0 is replaced by its published algorithms written in Python, with ANTs for registration (localiser.py).
    First level Z values on simulated noise are 11 to 15% too spread with the filter and 4 to 7% without, so
    absolute Z values and counts above a threshold are approximate. The notebook shows each imaging claim with
    Z brought down for this.
  - All 49 subjects of the dataset are used. The paper reports 45 and does not say which. For sub-43, whose
    events files hold two passes, the pass that fits the images better is used, set to its own start.
- claim: active-voxels-no-run-effect
  outcome: reproduced
  notebook: reproduce_duncan_2009.ipynb
  output: claim:active-voxels-no-run-effect
  assumed: true
  notes: 'Run has p = 0.293 for words and 0.654 for objects, and Run by Threshold p = 0.670 and 0.060. The
    lowest p of any reading is 0.060, for the interaction for objects, and correcting Z for its spread on noise
    does not lower it. For words run 2 has fewer active voxels at every threshold (241 fewer of about 3000
    at Z > 2.33), for objects the sign varies. If the runs are numbered by list and not by time, this compares
[... 372 more lines not kept]
```

**Agent**

Now the notebook, with its executed outputs.

**Agent calls Bash**

```bash
cat executed/duncan-2009/result.json executed/duncan-2009/.clean-run.json; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- out:',t)
E
python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
{
 "entry": "duncan-2009",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_duncan_2009.ipynb",
   "ok": true,
   "seconds": 2669,
   "error": null
  }
 ]
}
{
 "entry": "duncan-2009",
 "hash": "057f932f4b2178b1d85bf2428f3e633a55813371c952f6724ab722be2c00fc27",
 "finished": 1798675568,
 "results": [
  {
   "notebook": "reproduce_duncan_2009.ipynb",
   "ok": true,
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58000 $TMPDIR/nb.txt | tail -c 29000
```

```
mask = loc.brain_mask_epi(d.mean(-1))
        d, motion = loc.realign(d, mask)
        Y = loc.smooth(d, mask)[mask].astype(float)
        own, other = (loc.clock_profile(Y, ev[q], n_vols, motion, loc.SHIFTS) for q in (r, 3 - r))
        print(f"{sub} images of run {r}: variance explained by events of run {r} {own.max():.2f} (best shift {loc.SHIFTS[own.argmax()]:+.1f} s), "
              f"by events of run {3 - r} {other.max():.2f} ({loc.SHIFTS[other.argmax()]:+.1f} s)")
--- out: sub-42 images of run 1: variance explained by events of run 1 0.23 (best shift +4.5 s), by events of run 2 0.55 (-1.5 s)

--- out: sub-42 images of run 2: variance explained by events of run 2 0.28 (best shift -4.5 s), by events of run 1 0.51 (+0.0 s)

--- out: sub-49 images of run 1: variance explained by events of run 1 0.30 (best shift +1.5 s), by events of run 2 0.59 (-1.5 s)

--- out: sub-49 images of run 2: variance explained by events of run 2 0.34 (best shift -4.5 s), by events of run 1 0.54 (-1.5 s)

--- out: sub-44 images of run 1: variance explained by events of run 1 0.56 (best shift +0.0 s), by events of run 2 0.45 (+0.0 s)

--- out: sub-44 images of run 2: variance explained by events of run 2 0.57 (best shift +0.0 s), by events of run 1 0.47 (+0.0 s)


=== [12] code ['sanity'] c011
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 87000 $TMPDIR/nb.txt | tail -c 29000
```

**Agent calls Bash**

```bash
head -c 116000 $TMPDIR/nb.txt | tail -c 29000
```

```
place of FLAME, in the 45 subjects with responses, and with Z corrected for its spread on noise.

=== [45] markdown  c044
### group-objects-ventral-peak

> At the group level, objects relative to scrambled objects also activate the ventral occipito-temporal region, with a peak at MNI (-40, -58, -20), Z = 7.9.

Results, Group effects, paragraph 1; Figure 2B and 2D.

=== [46] code ['claim:group-objects-ventral-peak'] c045
print("Peak x, y, z (mm) and Z")
summary("group-objects-ventral-peak")
--- out: Peak x, y, z (mm) and Z
ADOPTED: partially_reproduced [-39.  , -48.  , -19.  ,   9.65]
  partially_reproduced: 24 readings, values from [-39.  , -48.  , -20.  ,   9.55] to [-38.  , -48.  , -18.  ,   9.84]
  45 subjects with responses: partially_reproduced [-39.  , -48.  , -19.  ,   9.08]
  ordinary least squares: partially_reproduced [-39.  , -47.  , -19.  ,   9.57]
  ventral outline with label 23 (12 readings): {'partially_reproduced': 12} ; with the rest as adopted: partially_reproduced [-39.  , -48.  , -19.  ,   9.65]
  Z corrected, 100 s filter, standard errors times the SD of Z on noise: partially_reproduced [-39.  , -48.  , -19.  ,   9.65]
  Z corrected, 100 s filter, degrees of freedom less those of the filter: partially_reproduced [-39.  , -48.  , -19.  ,   9.65]
[... 354 more lines not kept]
```

```
45 subjects with responses: reproduced [3.196]
  ventral outline with label 23 (12 readings): {'reproduced': 12} ; with the rest as adopted: reproduced [3.196]
  Z corrected, 100 s filter, standard errors times the SD of Z on noise: reproduced [2.788]
  Z corrected, 100 s filter, degrees of freedom less those of the filter: reproduced [3.151]
  Z corrected, no filter, standard errors times the SD of Z on noise: reproduced [3.21]
mean 8.1, SD 2.4, highest 13.5 (paper 7.1, 2.4, 13.9)
five lowest: [('sub-28', 3.2), ('sub-26', 5.16), ('sub-27', 5.26), ('sub-35', 5.37), ('sub-25', 5.45)]


=== [78] markdown  c077
**Result: Reproduced.** The lowest peak over 49 subjects is Z = 3.20 (sub-28), above the 2.43 allowed. The mean is 8.1 and the SD 2.4 (paper 7.1 and 2.4). All 24 readings (12 different ones in this mask) agree, with a lowest peak of 3.05 or more, and so do the corrections of Z (2.79 or more).

=== [79] markdown  c078
### inter-objects-peak-anatomy

> Of the 45 individual peaks for objects, 26 lie in lateral occipital cortex and 19 in posterior fusiform cortex.

Results, Inter-subject variability, paragraph 2; Figure 2C, right.

The labels are those of the Harvard-Oxford atlas fitted to each subject's own scan (reading b with another atlas; see inter-words-peak-anatomy for why not FreeSurfer). sub-21 has no scan of their own and takes the template's labels. FreeSurfer's gyral atlas (Desikan), which has regions of the two names, is shown beside it.
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116001 $TMPDIR/nb.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +145501 $TMPDIR/nb.txt | head -c 29500; cat entries/duncan-2009/README.md
```

```
d from 0.93 to 0.61, and the centers of the two runs' voxels move apart, from 1.8 to 4.0 mm and from 1.6 to 5.5 mm. Both measures give this under all 24 readings.

=== [111] markdown  c110
### fig3b-contiguous-lowest-threshold

> With regions defined as the active voxels contiguous with the peak and within 9 mm of it, overlap is again highest at the lowest threshold, with mean consistency ratios of 0.50 for words and 0.45 for objects.

Results, Intra-subject variability, paragraph 3; Figure 3B.

=== [112] code ['claim:fig3b-contiguous-lowest-threshold'] c111
print("Mean consistency ratio of the contiguous region at Z > 1.64, words and objects")
summary("fig3b-contiguous-lowest-threshold", m7=True, m6=True)
print(pd.DataFrame({(n, k): f(main[n]["C"]) for n in ("ventral", "lateral") for k, f in (("mean", lambda r: np.nanmean(r, 0)), ("SEM", sem))}, index=loc.THRESHOLDS).round(3).to_string())
--- out: Mean consistency ratio of the contiguous region at Z > 1.64, words and objects
ADOPTED: reproduced [0.441, 0.528]
  reproduced: 48 readings, values from [0.441, 0.43 ] to [0.551, 0.528]
  M7 ('cluster', True, 26) M6a reproduced [0.441, 0.528] M6b reproduced [0.441, 0.528]
  M7 ('cluster', True, 6) M6a reproduced [0.441, 0.527] M6b reproduced [0.441, 0.527]
  M7 ('cluster', False, 26) M6a reproduced [0.419, 0.486] M6b reproduced [0.419, 0.486]
  M7 ('cluster', False, 6) M6a reproduced [0.419, 0.486] M6b reproduced [0.419, 0.486]
[... 362 more lines not kept]
```

```
907698a9d4
  sub-24_T1w.nii.gz MD5E-s6932841--92f8e5cb27d8ddbdb0b2b93b6b578ba9.nii.gz
  sub-24_task-onebacktask_run-01_bold.nii.gz MD5E-s32308515--45b715ebf5edc573062e9f16ccd9540c.nii.gz
  sub-24_task-onebacktask_run-01_events.tsv e5f89eea96985e3d9382063a75640e071b7aa603
  sub-24_task-onebacktask_run-02_bold.nii.gz MD5E-s32543577--fe45c612db56acbab39120c9f1caf867.nii.gz
  sub-24_task-onebacktask_run-02_events.tsv c4cba0323d9fd28945a22c3e42bf4f3f73b3cff9
  sub-25_T1w.nii.gz MD5E-s7147859--75eb1f73edbd6966f5c2444b2d5f90ee.nii.gz
  sub-25_task-onebacktask_run-01_bold.nii.gz MD5E-s32580828--ade65e0ad12b675b82f45696b0f427e2.nii.gz
  sub-25_task-onebacktask_run-01_events.tsv 9e680e4b566cb7498558523c11398c6a365b4c01
  sub-25_task-onebacktask_run-02_bold.nii.gz MD5E-s32769136--38fc78953b65035660d0342a4d891587.nii.gz
  sub-25_task-onebacktask_run-02_events.tsv 773e81f660d6243b8724c43e4929fc2a37abe416
  sub-26_T1w.nii.gz MD5E-s5637394--7345a2cd91709054da55e2c0683941f9.nii.gz
  sub-26_task-onebacktask_run-01_bold.nii.gz MD5E-s30873759--94afb48f5f148465046b39a401de5307.nii.gz
  sub-26_task-onebacktask_run-01_events.tsv d471d16f14a8594beb86ccb51c6db40ebb7502cc
  sub-26_task-onebacktask_run-02_bold.nii.gz MD5E-s31078626--5332845ece1a7bc0ad8057e38249034b.nii.gz
  sub-26_task-onebacktask_run-02_events.tsv 2bdb76dd2ca3b070930d1cac9d05d7715b42d7c7
  sub-27_T1w.nii.gz MD5E-s6155751--15985252f66adf0bc64ac8127dbbcbf0.nii.gz
  sub-27_task-onebacktask_run-01_bold.nii.gz MD5E-s31558454--851e5ef1598cb247cdd972b9b05a4d89.nii.gz
  sub-27_task-onebacktask_run-01_events.tsv 3e1f065bfba7727f28374c070a85b484d2ca591e
  sub-27_task-onebacktask_run-02_bold.nii.gz MD5E-s31311842--6d0ee8778ee704fb171d2d42fcce1235.nii.gz
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/duncan-2009; grep -n "^def\|^class\|^    def\|^[A-Z_]* = " localiser.py; sed -n 1,60p localiser.py
```

**Agent calls Bash**

```bash
cd entries/duncan-2009; sed -n 700,1244p localiser.py
```

```
33:TR = 3.0                    # s; task-onebacktask_bold.json and the paper (Methods, Functional imaging)
34:N_DISCARD = 2               # M1: first two images of each run discarded
35:FWHM = 6.0                  # mm; M1
36:HIGHPASS_S = 100.0          # s; M1 reading (b), the FSL default cut-off
37:CONDITIONS = ["words", "consonants", "objects", "scrambled"]
40:CODE_TO_CONDITION = {"1": "words", "2": "consonants", "3": "objects", "4": "scrambled"}
41:LABEL_TO_CODE = {"Words": "1", "Objects": "2", "Scrambled objects": "3", "Consonant strings": "4"}
42:CONTRASTS = {               # weights on CONDITIONS
49:WHOLE_BRAIN = ["objects_words", "words_consonants"]     # also kept over the brain, at 2 mm
50:FILTERS = ["none", "hp100"]                 # M1 readings (a) and (b)
53:BOXES = {"ventral": ((-54, -30), (-70, -45), (-30, -4)), "lateral": ((-56, -33), (-89, -67), (-20, 4))}
57:TEMPLATEFLOW = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"
62:def _get(url, headers=None):
74:def list_files():
86:def read_bytes(record):
96:def gunzip(content):
110:def read_nifti(record):
114:def read_bold(record):
127:def read_template(name, version_id):
131:def bold_name(sub, run):
[... 150 more lines not kept]
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95e7466f-8816-4afa-b518-4b2027461d27/tool-results/be4ajh13s.txt

Preview (first 2KB):
    roi = nib.affines.apply_affine(to_epi, ROI_XYZ)
    brain = nib.affines.apply_affine(to_epi, template.grid2[template.brain2].astype(float))
    w_roi, w_brain = sample(mask, im.affine, roi), sample(mask, im.affine, brain)
    whole = [list(CONTRASTS).index(c) for c in WHOLE_BRAIN]
    for f in FILTERS:
        H = np.eye(len(X)) if f == "none" else highpass_matrix(len(X))
        cope, var, dof = film(Y @ H.T, H @ X, mask, C)
        maps = np.zeros((2,) + mask.shape + (C.shape[0],), np.float32)
        maps[0][mask], maps[1][mask] = cope, var
        with np.errstate(all="ignore"):
            get = lambda v, pts, w: np.where(w > 0.5, sample(v, im.affine, pts) / w, np.nan).astype(np.float32)
            out[f] = {"roi": np.stack([[get(maps[q][..., c], roi, w_roi) for c in range(C.shape[0])] for q in (0, 1)]),
                      "brain": np.stack([[get(maps[q][..., c], brain, w_brain) for c in whole] for q in (0, 1)]), "dof": dof}
    return out


[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 581,756p localiser.py; cd ../..
```

```
def anatomy(files, sub, template):
    """T1 to MNI (12 DOF), the T1's brain, and its grey matter probability."""
    a = read_nifti(files[f"{sub}/anat/{sub}_T1w.nii.gz"])
    A = np.asarray(a.dataobj, np.float32)
    small = lambda v, aff, k: shrink(v, aff, k)
    head = register(small(template.head, template.affine, 3), small(A, a.affine, 3), "Affine")
    m = register(small(template.head, template.affine, 2), small(A, a.affine, 2), "Affine",
                 fixed_mask=(small(template.near, template.affine, 2)[0] > 0.5).astype(np.float32), init=head)
    g = np.indices(A.shape).reshape(3, -1).T
    mm = nib.affines.apply_affine(np.linalg.inv(m) @ a.affine, g)
    brain = sample(template.mask, template.affine, mm).reshape(A.shape) > 0.5
    return {"T1": A, "affine": a.affine, "to_t1": m, "brain": brain}


def template_events(files):
    """The condition of each of the 384 trials of runs 1 and 2, which is the same for every subject."""
    return {run: read_events(files[events_name("sub-01", run)]) for run in (1, 2)}


def repair_events(events, model):
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 868,1090p entries/duncan-2009/localiser.py
```

```
# ---------------------------------------------------------------- one reading of M1 to M4, all measures

READINGS = [(f, v, o, g) for f in ("hp100", "none") for v in (1, 2) for o in ("gyri", "box")
            for g in ("template", "mean", "own")]
OUTLINE_VARIANT = [(f, v, "gyri+23", g) for f in ("hp100", "none") for v in (1, 2) for g in ("template", "mean", "own")]
REGION_CONTRAST = {"ventral": "words", "lateral": "objects"}


class Study:
    """The results of load_all, with the maps of every subject at the ROI voxels stacked."""

    def __init__(self, results, template):
        self.results, self.template = results, template
        self.subjects = [r["sub"] for r in results]
        self.names = list(CONTRASTS)
        self.maps = {f: np.array([[run[f]["roi"] for run in r["runs"]] for r in results], np.float64) for f in FILTERS}
        self.dof = {f: np.array([[run[f]["dof"] for run in r["runs"]] for r in results]) for f in FILTERS}
        gm = segment(template.head * template.mask, template.mask, template.affine)
        self.gm = {"template": sample(gm, template.affine, ROI_XYZ)}
        own_t1 = np.array([r["own_t1"] for r in results])
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1090,1244p entries/duncan-2009/localiser.py; nproc; free -g; cat entries/duncan-2009/entry.yaml; ls entries/duncan-2009 -la; sed -n 1,60p claims/duncan-2009.yaml
```

```
# ---------------------------------------------------------------- single claims

OCCIPITAL = (22, 23, 24, 32, 36, 40, 47, 48)       # Harvard-Oxford numbers of the occipital lobe's parts
INFERIOR_TEMPORAL = (14, 15, 16, 37, 38, 39)       # inferior temporal gyrus and temporal fusiform cortex


def whole_brain(study, f, contrast, chunk=20000):
    """Group Z of a contrast kept by WHOLE_BRAIN, on the 2 mm grid of the brain (FLAME stage 1)."""
    k = WHOLE_BRAIN.index(contrast)
    runs = np.array([[run[f]["brain"][:, k] for run in r["runs"]] for r in study.results], np.float64)
    c, v, _ = fixed_effects(np.moveaxis(runs[:, :, 0], 1, 0), np.moveaxis(runs[:, :, 1], 1, 0), 0)
    enough = np.isfinite(c).sum(0) >= len(c) / 2
    z = np.full(c.shape[1], np.nan)
    idx = np.where(enough)[0]
    for i in range(0, len(idx), chunk):
        j = idx[i:i + chunk]
        z[j] = flame1(c[:, j], v[:, j])[1]
    vol = np.full(study.template.brain2.shape, np.nan)
    vol[study.template.brain2] = z
    return vol
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*'):
    if 'attempt' in f:
        s=open(f).read(); i=s.find('verifications'); print(f,s[i-200:i+5000])
E
sed -n 757,866p entries/duncan-2009/localiser.py
```

```
Thu Dec 31 00:40:20 UTC 2026
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json            "outcome": {
                  "not": {
                    "const": "blocked"
                  }
                }
              }
            }
          }
        ]
      }
    },
    "verifications": {
      "type": "array",
      "items": {
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/duncan-2009/verifier-1-report.md; grep -n -A45 "id: inter-objects-peak-anatomy\|id: group-lateral-objects\|id: words-over-cons" claims/duncan-2009.yaml; cat transcripts/duncan-2009/author-revise-1-report.md
```

```
## A. Outcomes

The claims file has 32 claims. My outcomes are 17 reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. "Adopted" means the notebook's main reading: 100 s filter, 1 mm voxels, named gyri, template grey matter, M6(a).

| Claim | My outcome | Reason |
|---|---|---|
| behav-accuracy | reproduced | Hit rate is 0.833 (limit 0.870) and false alarm rate 0.0110, both within tolerance (cell 24). |
| behav-dprime-category | reproduced | F(3,132) = 156.9 and scrambled is lowest. Words against objects gives p = 0.756 under (a), and 0.586 and 0.967 under (b) and (c). |
| behav-dprime-no-run-effect | reproduced, conditional | Run p = 0.841 and interaction p = 0.813, and all variants are non-significant. This holds only if run number is scan order (B1). |
| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004, in 42 subjects. |
| behav-rt-no-run-effect | reproduced, conditional | p = 0.870 and 0.364. Same condition as above (B1). |
| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 against a limit of 8.47. It holds in all 24 readings. |
| group-objects-ventral-peak | partially_reproduced | (-39, -48, -19), Z 9.54. Y is 10 mm off and Z is too high, but the peak is significant. |
| group-ventral-objects-words-equal | reproduced, fragile | Z = 2.67 at the objects peak, with objects 77.0 against words 61.5. All 12 no-filter readings give Z 3.50 to 3.62, which is not reproduced (B5). |
| group-objects-lateral-peak | partially_reproduced | (-41, -77, -3) is within 6 mm, but Z 8.67 exceeds 8.25. |
| group-words-lateral-peak | partially_reproduced | (-35, -89, -5), Z 8.56. Z is outside tolerance, and the peak sits on the mask's Y = -89 edge. |
| group-lateral-objects-over-words | partially_reproduced | Z is 7.93 under (a) and 7.11 under (b), against 5.31 to 6.49. It is significant, and the cluster is bilateral. |
| words-over-consonants-group-only | reproduced | Group Z is 5.23. At Z > 3.09, 20 of 49 subjects have no active voxel, agai
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p tools/entry.py; grep -n "def \|verified\|proposed" tools/entry.py | head -80; ls tools; which uv python3; ls ~/.cache 2>/dev/null; ls executed/duncan-2009/.venv/bin | head -30
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/duncan-2009 && python3 - <<'E'
p='localiser.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('def repair_events(events, model):\n','def repair_events(events, model, passes="other"):\n')
r('''    notebook's cell finding-broken-events shows both). sub-41's''','''    notebook's cell finding-broken-events shows both); passes="first" takes the one from 0 instead, as the first
    version of the analysis did, for comparison only. sub-41's''')
r('''        return other, f"{len(events)} rows''','''        if passes == "first":
            return first, f"{len(events)} rows, {len(first)} kept: the pass that starts at 0"
        return other, f"{len(events)} rows''')
r('def process_run(files, sub, run, anat, template, model, own_t1=None):','def process_run(files, sub, run, anat, template, model, own_t1=None, passes="other"):')
r('both = [repair_events(read_events(files[events_name(sub, q)]), model[q]) for q in (run, 3 - run)]','both = [repair_events(read_events(files[events_name(sub, q)]), model[q], passes) for q in (run, 3 - run)]')
r('''    files, sub, template, model = args
''','''    files, sub, template, model, passes = args
''')
r('one = process_run(files, sub, 1, anat, template, model)','one = process_run(files, sub, 1, anat, template, model, passes=passes)')
r('template, model, own_t1=one["own_t1"])','template, model, own_t1=one["own_t1"], passes=passes)')
r('''    """Every subject through process_subject, in parallel; also the template and the file list."""''','''    """The file list, the template, every subject through process_subject, in parallel, and sub-43 once more with the
    pass of its events files that the first version of the analysis used."""''')
r('''        results = list(pool.map(process_subject, [(files, s, template, model) for s in subs]))
    return files, template, results
''','''        *results, earlier = pool.map(process_subject, [(files, s, template, model, "other") for s in subs]
                                     + [(files, "sub-43", template, model, "first")])
    return files, template, results, earlier
''')
r('def whole_brain(study, f, contrast, chunk=20000):\n    """Group Z of a contrast kept by WHOLE_BRAIN, on the 2 mm grid of the brain (FLAME stage 1)."""','def whole_brain(study, f, contrast, chunk=20000, factor=1.0):\n    """Group Z of a contrast kept by WHOLE_BRAIN, on the 2 mm grid of the brain (FLAME stage 1). `factor` multiplies the\n    first level standard errors, as in Study.rescaled."""')
r('np.moveaxis(runs[:, :, 1], 1, 0), 0)\n    enough','np.moveaxis(runs[:, :, 1], 1, 0) * factor ** 2, 0)\n    enough')
open(p,'w').write(s)
E
grep -n "repair_events\|load_all\|process_subject" *.ipynb *.py
cat > $TMPDIR/cache.py <<'E'
import sys,pickle,time,os
sys.path.insert(0,'entries/duncan-2009'); sys.dont_write_bytecode=True
import localiser as loc
if __name__=="__main__":
    t=time.time(); x=loc.load_all(); print((time.time()-t)/60)
    pickle.dump(x,open(os.environ['TMPDIR']+'/res.pkl','wb'),protocol=5)
E
df -h $TMPDIR; cd ../..; time executed/duncan-2009/.venv/bin/python $TMPDIR/cache.py; ls -la $TMPDIR; date -u
```

```
reproduce_duncan_2009.ipynb:79:    "files, template, results = loc.load_all()\n",
reproduce_duncan_2009.ipynb:308:    "    ev = {r: loc.repair_events(loc.read_events(files[loc.events_name(sub, r)]), model[r])[0] for r in (1, 2)}\n",
localiser.py:600:def repair_events(events, model, passes="other"):
localiser.py:692:    both = [repair_events(read_events(files[events_name(sub, q)]), model[q], passes) for q in (run, 3 - run)]
localiser.py:719:def process_subject(args):
localiser.py:748:def load_all(workers=4):
localiser.py:749:    """The file list, the template, every subject through process_subject, in parallel, and sub-43 once more with the
localiser.py:755:        *results, earlier = pool.map(process_subject, [(files, s, template, model, "other") for s in subs]
localiser.py:882:    """The results of load_all, with the maps of every subject at the ROI voxels stacked."""
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       145G   61G   84G  43% /tmp/claude-1001
25.080500249067942

real	25m7.003s
user	91m27.611s
sys	1m58.209s
total 1277656
drwx------  3 runner runner        4096 Dec 31 00:39 -home-runner-work--temp
drwx------  3 runner runner        4096 Dec 31 00:39 -home-runner-work-encore-registry-encore-registry
drwx------  6 runner runner        4096 Dec 31 01:05 .
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/duncan-2009 && python3 - <<'E'
p='localiser.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('''    Every one of the 211,876 choices is taken, so nothing is drawn at random. Only claims about individuals are covered;
    the group peak is that of all 49 subjects. The rules are those of judge(), M6 reading (a).
    """
    from itertools import combinations
    V, L, n = m["ventral"], m["lateral"], m["n"]
    out4 = np.array(list(combinations(range(n), n - 45)))
    total = lambda x: np.nansum(x) - np.nansum(np.asarray(x, float)[out4], 1)
''','''    Every one of the 211,876 choices is taken, so nothing is drawn at random. Only claims about individuals are covered;
    the group peak is that of all 49 subjects (leave_four_out_group has the claims on group maps, count_choices the
    labels of the peaks and anova_choices the numbers of active voxels). The rules are those of judge(), M6 reading (a).
    """
    V, L, n = m["ventral"], m["lateral"], m["n"]
    out4 = left_out(n)
    total = lambda x: np.nansum(x) - np.nansum(np.asarray(x, float)[out4], 1)
''')
r('''    res = {}
    s = [sd(V["peak_xyz"]''','''    res = {}
    res["inter-words-all-have-peak"], res["inter-objects-all-have-peak"] = total(V["peak_z"] < 3.15) == 0, total(L["peak_z"] < 2.43) == 0
    s = [sd(V["peak_xyz"]''')
r('''& (cv[4] < cv[0]) & (cl[4] < cl[0])
    return {k: float(np.mean(v)) for k, v in res.items()}
''','''& (cv[4] < cv[0]) & (cl[4] < cl[0])
    gap = [np.abs(a[t] - b[t]) for a, b in ((rv, cv), (rl, cl)) for t in (0, 4)]
    res["fig3b-similar-to-fig3a"] = np.all([top(r) for r in (rv, rl, cv, cl)], 0) & (np.max(gap, 0) <= .165)
    for tag, sign in (("a", -1), ("b", 1)):
        hold = []
        for q in (V, L):
            x = q["Vij"] / np.maximum(q["V"].min(1), 1) if tag == "a" else q["centre_distance"]
            x = np.where((q["both"][:, 0] & q["both"][:, 4])[:, None], x, np.nan)
            hold.append(sign * (mean(x[:, 4]) - mean(x[:, 0])) > 0)
        res["fig4-fewer-and-separate-voxels:" + tag] = hold[0] & hold[1]
    return {k: float(np.mean(v)) for k, v in res.items()}


def left_out(n):
    """Every choice of the subjects to leave out so that 45 of n stay."""
    from itertools import combinations
    return np.array(list(combinations(range(n), n - 45)))


def count_choices(*counts):
    """Share of the choices of 45 subjects in which every count is within tolerance: (one bool per subject, expected, tolerance)."""
    out4 = left_out(len(counts[0][0]))
    return float(np.mean(np.all([np.abs(np.sum(x) - np.asarray(x, int)[out4].sum(1) - e) <= t + 1e-9 for x, e, t in counts], 0)))


def anova_choices(table):
    """{effect: p for every choice of 45 subjects}, for a table of sub, run, threshold, n: the F tests of anova(), written
    with orthonormal contrasts so that all the choices are computed at once."""
    y = table.pivot(index="sub", columns=["run", "threshold"], values="n").sort_index(axis=1).values.astype(float)
    out4, helmert = left_out(len(y)), lambda k: np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :-1]]))[0][:, 1:]
    one = lambda k: np.full((k, 1), k ** -0.5)
    res = {}
    for name, c in (("run", np.kron(helmert(2), one(5))), ("threshold", np.kron(one(2), helmert(5))), ("run:threshold", np.kron(helmert(2), helmert(5)))):
        x = y @ c
        s, ss = x.sum(0) - x[out4].sum(1), (x ** 2).sum() - (x[out4] ** 2).sum((1, 2))
        between = (s ** 2).sum(1) / 45
        df = c.shape[1]
        res[name] = stats.f.sf((between / df) / ((ss - between) / (44 * df)), df, 44 * df)
    return res


def _group_choices(job):
    """For every choice of 45 subjects, the group peak of a contrast in a region, and mean and Z of some contrasts there."""
    name, contrast, read, idx = job
    fe, var = _STUDY.fe[MAIN[0]]
    k = _STUDY.names.index(contrast)
    c = fe[:, k][:, idx]
    ok = np.isfinite(c).astype(float)
    c = np.nan_to_num(c)
    out4 = left_out(len(c))
    keep = np.ones((len(out4), len(c)))
    keep[np.arange(len(out4))[:, None], out4] = 0
    at = np.empty(len(out4), int)
    for i in range(0, len(out4), 1000):
        w = keep[i:i + 1000]
        n, s = w @ ok, w @ c
        t = s / np.sqrt(n * (w @ c ** 2 - s ** 2 / n) / (n - 1))
        at[i:i + 1000] = (np.sign(t) * np.sqrt((n - 1) * np.log1p(t ** 2 / (n - 1)))).argmax(1)     # rises with Z, whatever n is
    who = np.where(keep > 0)[1].reshape(-1, 45).T
    got = {}
    for q in read:
        a, b = (x[:, _STUDY.names.index(q)][:, idx] for x in (fe, var))
        parts = [flame1(a[who[:, i:i + 20000], at[i:i + 20000]], b[who[:, i:i + 20000], at[i:i + 20000]]) for i in range(0, len(at), 20000)]
        got[q] = tuple(np.concatenate(x) for x in zip(*parts))
    return ROI_XYZ[idx[at]], got


def leave_four_out_group(study, m, workers=4):
    """{claim: (share of all choices of 45 subjects that would reproduce it, lowest and highest Z)} for the claims on group maps.

    The place of the peak is found with ordinary least squares, as FLAME over the whole mask is too slow for 211,876
    choices; Z there is FLAME's. The extent of the cluster (group-lateral-objects-over-words) is not computed again.
    """
    import multiprocessing
    global _STUDY
    _STUDY = study
    jobs = [("ventral", "objects", ["objects", "objects_words", "objects_fix", "words"]), ("ventral", "words", ["words"]), ("ventral", "words_consonants", ["words_consonants"]),
            ("lateral", "objects", ["objects", "objects_words"]), ("lateral", "words", ["words"]), ("lateral", "objects_words", ["objects_words"])]
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        r = dict(zip([j[:2] for j in jobs], pool.map(_group_choices, [(*j, m[j[0]]["group_voxels"]) for j in jobs])))
    res = {}
    for claim, key, xyz, z, tol in (("group-words-ventral-peak", ("ventral", "words"), (-42, -50, -20), 7.7, .77), ("group-objects-ventral-peak", ("ventral", "objects"), (-40, -58, -20), 7.9, .79),
                                    ("group-objects-lateral-peak", ("lateral", "objects"), (-41, -78, -9), 7.5, .75), ("group-words-lateral-peak", ("lateral", "words"), (-37, -84, -11), 6.9, .69)):
        at, got = r[key]
        zs = got[key[1]][1]
        res[claim] = np.all(np.abs(at - np.array(xyz)) <= 6, 1) & (np.abs(zs - z) <= tol + 1e-9), zs
    got = r["ventral", "objects"][1]
    zs = got["objects_words"][1]
    res["group-ventral-objects-words-equal"] = (zs <= 3.09) & (got["objects_fix"][0] >= got["words"][0]), zs
    a, b = r["lateral", "objects_words"][1]["objects_words"][1], r["lateral", "objects"][1]["objects_words"][1]
    res["group-lateral-objects-over-words"] = (np.abs(a - 5.9) <= .59 + 1e-9) | (np.abs(b - 5.9) <= .59 + 1e-9), np.concatenate([a, b])
    v, out4 = m["ventral"], left_out(m["n"])
    left = lambda x: np.nansum(x) - np.nansum(np.asarray(x, float)[out4], 1)
    some, every = left(v["wc_peak"] <= 3.09) > 0, left(v["peak_z"] <= 3.09) == 0
    less = left(v["wc_R"][:, 2]) / left(np.isfinite(v["wc_R"][:, 2])) < left(v["R"][:, 2]) / left(np.isfinite(v["R"][:, 2]))
    zs = r["ventral", "words_consonants"][1]["words_consonants"][1]
    res["words-over-consonants-group-only"] = (zs > 3.09) & ((some & every) | less), zs
    return {k: (float(np.mean(ok)), float(z.min()), float(z.max())) for k, (ok, z) in res.items()}
''')
open(p,'w').write(s)
E
cat > $TMPDIR/t1.py <<'E'
import sys,pickle,time,os
sys.path.insert(0,'entries/duncan-2009'); sys.dont_write_bytecode=True
import localiser as loc, numpy as np, pandas as pd
if __name__=="__main__":
    T=time.time(); tick=lambda s: print(f"[{time.time()-T:.0f}s] {s}",flush=True)
    files,template,results,earlier=pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb')); tick("load")
    st=loc.Study(results,template); tick("study")
    m=loc.measure(st,loc.MAIN); v=loc.judge(m); tick("measure")
    w=[k for k in v if v[k]!=0]
    print({k:v[k] for k in ("inter-words-distance-to-group","intra-peak-distance","inter-words-all-have-peak")})
    print(loc.leave_four_out(m)); tick("l4o")
    print(loc.leave_four_out_group(st,m)); tick("group l4o")
    # check a few choices against measure()
    out4=loc.left_out(49); rng=np.random.default_rng(0)
    loc._STUDY=st
    at,got=loc._group_choices(("ventral","objects",["objects","objects_words"],m["ventral"]["group_voxels"])); tick("one job")
    for i in rng.integers(0,len(out4),3):
        keep=np.ones(49,bool); keep[out4[i]]=False
        a=loc.measure(st,loc.MAIN,keep=keep); b=loc.measure(st,loc.MAIN,keep=keep,ols=True)
        print(i,"ols peak",b["ventral"]["objects"]["xyz"],"choice",at[i],"flame peak",a["ventral"]["objects"]["xyz"],a["ventral"]["objects"]["z"],got["objects"][1][i], got["objects_words"][1][i], loc.judge(a)["group-ventral-objects-words-equal"])
    z=st.run_z["hp100"][:,:,st.names.index("words")]; M=st.masks("ventral",loc.MAIN)
    d=pd.DataFrame([(s,r+1,t,int(((z[i,r]>t)&M[i]).sum())) for i,s in enumerate(st.subjects) for r in (0,1) for t in (1.64,2.33,3.09,4.0,5.0)],columns=["sub","run","threshold","n"])
    p=loc.anova_choices(d); tick("anova")
    drop=[st.subjects[j] for j in out4[777]]
    print({k:x[777] for k,x in p.items()}, loc.anova(d[~d["sub"].isin(drop)],"n","sub",["run","threshold"]).p.to_dict())
    print({k:(x.min(),x.max()) for k,x in p.items()})
    st2=loc.Study([earlier if r["sub"]=="sub-43" else r for r in results],template); b=loc.judge(loc.measure(st2,loc.MAIN)); tick("before")
    for k in v:
        if v[k][0]!=b[k][0] or k in ("inter-words-distance-to-group","intra-peak-distance"): print(k,"before",b[k],"now",v[k])
    print([x["events"] for x in earlier["runs"]],[x["swapped"] for x in earlier["runs"]])
E
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/t1.py; cd ../..
```

```
[1s] load
[25s] study
[28s] measure
{'inter-words-distance-to-group': ('reproduced', [np.float64(12.196), np.float64(13.736)]), 'intra-peak-distance': ('not_reproduced', [np.float64(8.57), np.float64(7.43)]), 'inter-words-all-have-peak': ('reproduced', [3.241])}
{'inter-words-all-have-peak': 1.0, 'inter-objects-all-have-peak': 1.0, 'inter-words-rostrocaudal-spread': 0.09238894447695822, 'inter-words-distance-to-group': 0.5576186071098189, 'inter-objects-distance-to-group': 0.06439143650059469, 'intra-peak-distance': 0.03980630179916555, 'intra-peaks-same-place': 0.0, 'intra-peaks-far-apart': 0.0, 'fig3a-overlap-lowest-threshold': 0.0, 'fig3a-overlap-falls-with-threshold': 1.0, 'fig3a-overlap-highest-thresholds': 0.8804583813173743, 'froi-missing-at-highest-threshold': 0.0, 'fig3b-contiguous-lowest-threshold': 0.9565547773225849, 'fig3b-contiguous-highest-threshold': 0.8980252600577696, 'fig3b-similar-to-fig3a': 0.0, 'fig4-fewer-and-separate-voxels:a': 1.0, 'fig4-fewer-and-separate-voxels:b': 1.0}
[29s] l4o
{'group-words-ventral-peak': (0.6998763427665238, 7.771875797819575, 9.113082136548154), 'group-objects-ventral-peak': (0.0, 8.930006735053057, 9.864311136450588), 'group-objects-lateral-peak': (0.000575808491759331, 8.22587836241225, 9.50555463284504), 'group-words-lateral-peak': (0.0, 7.803688731063004, 9.57942138559386), 'group-ventral-objects-words-equal': (0.8786507202325888, -0.8989310762804174, 7.51424186218197), 'group-lateral-objects-over-words': (0.08005625932148992, 5.196318456255607, 8.680083586938697), 'words-over-consonants-group-only': (1.0, 3.576719323081551, 6.183860448954272)}
[162s] group l4o
[204s] one job
180226 ols peak [-39. -48. -19.] choice [-39. -48. -19.] flame peak [-39. -48. -19.] 9.20988408027306 9.20988408027306 2.546944788635322 ('reproduced', [2.55])
134956 ols peak [-39. -45. -19.] choice [-39. -45. -19.] flame peak [-39. -47. -19.] 9.22761179197596 9.160764074192679 1.7481414813725014 ('reproduced', [2.38])
108297 ols peak [-38. 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/duncan-2009 && python3 - <<'E'
p='localiser.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('''    """For every choice of 45 subjects, the group peak of a contrast in a region, and mean and Z of some contrasts there."""''','''    """For every choice of 45 subjects, the group peak of a contrast in a region, and mean and Z of some contrasts there.

    FLAME is run at the eight voxels that ordinary least squares ranks highest, and the peak is the highest of those.
    """''')
r('    at = np.empty(len(out4), int)\n','    top = np.empty((len(out4), 8), int)\n')
r('''        at[i:i + 1000] = (np.sign(t) * np.sqrt((n - 1) * np.log1p(t ** 2 / (n - 1)))).argmax(1)     # rises with Z, whatever n is
''','''        z = np.sign(t) * np.sqrt((n - 1) * np.log1p(t ** 2 / (n - 1)))          # rises with Z, whatever n is
        top[i:i + 1000] = np.argpartition(-z, 7, axis=1)[:, :8]
''')
r('''    got = {}
    for q in read:
        a, b = (x[:, _STUDY.names.index(q)][:, idx] for x in (fe, var))
        parts = [flame1(a[who[:, i:i + 20000], at[i:i + 20000]], b[who[:, i:i + 20000], at[i:i + 20000]]) for i in range(0, len(at), 20000)]
        got[q] = tuple(np.concatenate(x) for x in zip(*parts))
    return''','''
    def flame(q, at):
        a, b = (x[:, _STUDY.names.index(q)][:, idx] for x in (fe, var))
        parts = [flame1(a[who[:, i:i + 5000], at[i:i + 5000]], b[who[:, i:i + 5000], at[i:i + 5000]]) for i in range(0, len(at), 5000)]
        return tuple(np.concatenate(x) for x in zip(*parts))
    rank = np.argmax([flame(contrast, top[:, j])[1] for j in range(8)], 0)
    at = top[np.arange(len(top)), rank]
    got = {q: flame(q, at) for q in read}
    return''')
r('''    The place of the peak is found with ordinary least squares, as FLAME over the whole mask is too slow for 211,876
    choices; Z there is FLAME's.''','''    FLAME is run at the eight voxels that ordinary least squares ranks highest, as FLAME over the whole mask is too slow
    for 211,876 choices.''')
open(p,'w').write(s)
E
cat > $TMPDIR/t2.py <<'E'
import sys,pickle,time,os
sys.path.insert(0,'entries/duncan-2009'); sys.dont_write_bytecode=True
import localiser as loc, numpy as np
if __name__=="__main__":
    files,template,results,earlier=pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb'))
    st=loc.Study(results,template); m=loc.measure(st,loc.MAIN)
    T=time.time(); print(loc.leave_four_out_group(st,m)); print("group",time.time()-T)
    # against FLAME over the whole mask, for 12 choices
    out4=loc.left_out(49); pick=np.random.default_rng(0).integers(0,len(out4),12); full=loc.left_out; loc.left_out=lambda n: out4[pick]
    idx=m["ventral"]["group_voxels"]; at,got=loc._group_choices(("ventral","objects",["objects","objects_words"],idx))
    for i,p in enumerate(pick):
        keep=np.ones(49,bool); keep[out4[p]]=False
        z=st.group("hp100","objects",idx,keep)[1]; j=np.nanargmax(z); zz=st.group("hp100","objects_words",idx[[j]],keep)[1][0]
        print(at[i],loc.ROI_XYZ[idx[j]],np.isclose(z[j],got["objects"][1][i],atol=1e-3),round(zz,2),round(got["objects_words"][1][i],2))
E
time ../../executed/duncan-2009/.venv/bin/python $TMPDIR/t2.py; cd ../..; date -u
```

```
{'group-words-ventral-peak': (0.6256584039721347, 7.790934883817185, 9.113082136548154), 'group-objects-ventral-peak': (0.0, 8.997348348909442, 9.970940577240736), 'group-objects-lateral-peak': (0.0, 8.255217371543257, 9.511517384101774), 'group-words-lateral-peak': (0.0, 7.858410046170295, 9.57942138559386), 'group-ventral-objects-words-equal': (0.6662387434159602, -0.8989310762804174, 7.724002862731846), 'group-lateral-objects-over-words': (0.044039910136117355, 5.148764972819774, 8.683420643168127), 'words-over-consonants-group-only': (1.0, 3.990891367458251, 6.21827518975491)}
group 225.26659512519836
[-39. -48. -19.] [-39. -48. -19.] True 2.55 2.55
[-39. -47. -19.] [-39. -47. -19.] True 2.38 2.38
[-38. -48. -19.] [-38. -48. -19.] True 3.28 3.28
[-40. -48. -19.] [-40. -48. -19.] True 1.54 1.54
[-39. -48. -19.] [-39. -48. -19.] True 2.01 2.01
[-39. -48. -19.] [-39. -48. -19.] True 2.58 2.58
[-38. -45. -20.] [-38. -45. -20.] True 3.09 3.09
[-39. -48. -19.] [-39. -48. -19.] True 2.57 2.57
[-39. -48. -19.] [-39. -48. -19.] True 2.19 2.19
[-38. -48. -19.] [-38. -48. -19.] True 3.24 3.24
[-39. -48. -19.] [-39. -48. -19.] True 2.26 2.26
[-39. -48. -19.] [-38. -48. -19.] False 3.62 2.67

real	4m16.910s
user	10m49.547s
sys	1m39.615s
Thu Dec 31 01:15:44 UTC 2026
```

**Agent**

The peak search now matches full-mask FLAME in 11 of 12 spot checks. I'll print that check in the notebook and call the group-map shares approximate. Next, the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import re
import nbformat
P='entries/duncan-2009/'
s=open(P+'localiser.py').read()
a='''    return {k: (float(np.mean(ok)), float(z.min()), float(z.max())) for k, (ok, z) in res.items()}
'''
if s.count(a):
    s=s.replace(a,'''    return {k: (float(np.mean(ok)), float(z.min()), float(z.max())) for k, (ok, z) in res.items()}, got["objects_words"][1]
''')
    s=s.replace('''    """{claim: (share of all choices of 45 subjects that would reproduce it, lowest and highest Z)} for the claims on group maps.
''','''    """{claim: (share of all choices of 45 subjects that would reproduce it, lowest and highest Z)} for the claims on group maps,
    and for each choice Z of [objects > words] at the ventral peak for objects.
''')
    open(P+'localiser.py','w').write(s)
nb=nbformat.read(P+'reproduce_duncan_2009.ipynb',4)
C={c.id:c for c in nb.cells}
def r(i,a,b,n=1):
    c=C[i]; assert c.source.count(a)==n,(i,a,c.source.count(a)); c.source=c.source.replace(a,b)
r('c000','''Checks added after the first verification. For each imaging claim: the first level Z brought down for its inflation on noise, the ventral outline with the inferior lateral occipital
region (label 23) added, and every choice of 45 of the 49 subjects. None of them decides an outcome.''','''Checks added after the two verifications. For each imaging claim: the first level Z brought down for its inflation on noise, the ventral outline with the inferior lateral occipital
region (label 23) added (the lateral outline holds it already), and every choice of 45 of the 49 subjects. For the group maps the choices of 45 are approximate, as FLAME is run only at the
eight voxels that least squares ranks highest. The analysis with the events first used for sub-43 is shown beside the present one. None of these decides an outcome.''')
r('c001','files, template, results = loc.load_all()','files, template, results, earlier = loc.load_all()')
r('c006','''print("Voxels that the outline 'box' adds''','''print("The lateral mask is the same with and without label 23 added:", all((loc.region("lateral", "gyri", v, template) == loc.region("lateral", "gyri+23", v, template)).all() for v in (1, 2)))
print("Voxels that the outline 'box' adds''')
C['c011'].metadata['tags']=['sanity','swapped-runs-all-subjects']
r('c015','''    print("   intervals between successive onsets under 0.9 s:", int((d.onset.sort_values().diff() < 0.9).sum()))
model = loc.template_events(files)
''','''    print("   intervals between successive onsets under 0.9 s:", int((d.onset.sort_values().diff() < 0.9).sum()))
model = loc.template_events(files)
for r in (1, 2):
    d = loc.read_events(files[loc.events_name("sub-43", r)])
    print(f"sub-43 run {r}: first onset of each pass (s):", [float(d.onset[p.index].min()) for p in loc.split_passes(d, model[r])])
''')
r('c016','The first version of this notebook used the pass from 0.','The first version of this notebook used the pass from 0; what that changes is shown under "What the events of sub-43 change".')
# scoring cell
r('c039','corrected, corrected_anova = {}, {}','corrected, corrected_anova, corrected_main = {}, {}, {}')
r('c039','    corrected[name] = loc.judge(loc.measure(st, reading))\n','    corrected_main[name] = loc.measure(st, reading)\n    corrected[name] = loc.judge(corrected_main[name])\n')
r('c039','''of45 = loc.leave_four_out(main)               # every choice of 45 of the 49 subjects
''','''of45 = loc.leave_four_out(main)               # every choice of 45 of the 49 subjects
of45_group, equal_z = loc.leave_four_out_group(study, main)
''')
r('c039','''        print(f"  choices of 45 of the 49 subjects that reproduce the claim: {of45[claim]:.0%}")''','''        print(f"  choices of 45 of the 49 subjects that reproduce the claim: {of45[claim]:.0%}")
    if claim in of45_group:
        print("  choices of 45 of the 49 subjects that reproduce the claim (approximate): %.0f%%, with Z from %.2f to %.2f" % (100 * of45_group[claim][0], *of45_group[claim][1:]))


# How good the approximation is: FLAME over the whole mask for 12 choices spread evenly over the list of all choices
left_out, idx, agree, pairs = loc.left_out(len(results)), main["ventral"]["group_voxels"], 0, []
for i in range(0, len(left_out), len(left_out) // 11):
    keep = ~np.isin(np.arange(len(results)), left_out[i])
    j = int(np.nanargmax(study.group(loc.MAIN[0], "objects", idx, keep)[1]))
    pairs.append((round(float(study.group(loc.MAIN[0], "objects_words", idx[[j]], keep)[1][0]), 2), round(float(equal_z[i]), 2)))
print("[objects > words] at the ventral peak for objects, for", len(pairs), "choices of 45: (FLAME over the whole mask, approximation)", pairs)''')
def cells_after(i,new):
    k=[c.id for c in nb.cells].index(i)+1
    nb.cells[k:k]=new; C.update({c.id:c for c in new})
if 'e043a' not in C:
    m=nbformat.v4.new_markdown_cell('''### What the events of sub-43 change

The first version of this notebook took the pass that starts at 0 in sub-43's events files. sub-43 is processed with it again here, and everything else is as in the adopted reading.''',id='e043a')
    c=nbformat.v4.new_code_cell('''st = loc.Study([earlier if r["sub"] == "sub-43" else r for r in results], template)
before = loc.judge(loc.measure(st, loc.MAIN))
del st
print("sub-43's events in this comparison:", [x["events"] for x in earlier["runs"]])
print("Claims whose outcome differs:", [q for q in verdict if before[q][0] != verdict[q][0]])
for q in ("inter-words-distance-to-group", "intra-peak-distance"):
    print(f"{q}: pass from 0 {before[q][0]} {nums(before[q][1])}; pass used {verdict[q][0]} {nums(verdict[q][1])}")''',id='e043b',metadata={'tags':['sub-43-events']})
    t=nbformat.v4.new_markdown_cell('''With the pass from 0 the two distances are those of the first version (13.695 mm; 8.67 and 7.51 mm). With the other pass, which fits the images better, they are 13.736 mm, and 8.57 and 7.43 mm. The outcomes of these two imaging claims change, and no other.''',id='e043c')
    cells_after('c039',[m,c,t])
# group-lateral
r('c057','''for f in loc.FILTERS:
    vol = loc.whole_brain''','''for name, q in corrected_main.items():
    ow, ob = q["lateral"]["objects_words"], q["lateral"]["objects"]
    print(f"Z corrected, {name}: (a) {ow['z']:.2f}, (b) {ow['map'][np.nanargmax(ob['map'])]:.2f}")
print("choices of 45 of the 49 subjects with Z within tolerance under (a) or (b) (approximate): %.0f%%, with Z from %.2f to %.2f" % (100 * of45_group["group-lateral-objects-over-words"][0], *of45_group["group-lateral-objects-over-words"][1:]))
for f in loc.FILTERS:
    vol = loc.whole_brain''')
C['c057'].source+='''
k = study.names.index("objects_words")
vol = loc.whole_brain(study, "hp100", "objects_words", factor=noise_sd["hp100"][k])
print("filter hp100, standard errors times the SD of Z on noise, nearest the (a) voxel:", {k: round(float(x), 2) for k, x in loc.cluster_extent(study, vol, 3.09, main["lateral"]["objects_words"]["xyz"]).items()})'''
C['c060'].source+='''
print("45 subjects with responses:", {t: row[-1] for t, row in zip(loc.THRESHOLDS, judged[32]["a"]["words-over-consonants-group-only"][1])})
print("Ventral outline with label 23 (12 readings), by threshold:", {t: dict(collections.Counter(j["a"]["words-over-consonants-group-only"][1][i][-1] for j in judged[34:46])) for i, t in enumerate(loc.THRESHOLDS)})
print("choices of 45 of the 49 subjects that reproduce the claim at Z > 3.09 (approximate): %.0f%%, with group Z from %.2f to %.2f" % (100 * of45_group["words-over-consonants-group-only"][0], *of45_group["words-over-consonants-group-only"][1:]))'''
# anatomy words
r('c069','these limits were set before the counts were seen.','the author reported setting these limits before the counts were seen, and no dated record shows that.')
r('c070','''def word_places(reading, xyz=fitted, among=(SULCUS, FUSIFORM, TEMPORAL)):
    """Subjects per 45 whose peak is nearest the sulcus, the fusiform gyrus and the inferior temporal gyrus; the outcome."""
    i = loc.peaks(study.fe_z[reading[0]][:, study.names.index("words")], study.masks("ventral", reading))[0]
''','''def word_places(reading, xyz=fitted, among=(SULCUS, FUSIFORM, TEMPORAL), i=None):
    """Subjects per 45 whose peak is nearest the sulcus, the fusiform gyrus and the inferior temporal gyrus; the outcome."""
    if i is None:
        i = loc.peaks(study.fe_z[reading[0]][:, study.names.index("words")], study.masks("ventral", reading))[0]
''')
r('c070','''spread = collections.defaultdict(list)
for r in loc.READINGS:
    o, c = word_places(r)[:2]
    spread[o].append(c)
print("24 readings:", {o: (len(v), "from", np.min(v, 0).tolist(), "to", np.max(v, 0).tolist()) for o, v in spread.items()})''','''for what, readings in (("24 readings", loc.READINGS), ("ventral outline with label 23 (12 readings)", loc.OUTLINE_VARIANT)):
    spread = collections.defaultdict(list)
    for r in readings:
        o, c = word_places(r)[:2]
        spread[o].append(c)
    print(what + ":", {o: (len(v), "from", np.min(v, 0).tolist(), "to", np.max(v, 0).tolist()) for o, v in spread.items()})
for name, q in corrected_main.items():
    print(f"Z corrected, {name}:", *word_places(loc.MAIN, i=q["ventral"]["peak_index"])[:2])
lab = word_places(loc.MAIN)[2]
print("choices of 45 of the 49 subjects whose three counts are within tolerance: %.0f%%" % (100 * loc.count_choices(*[(lab == q, e, t) for q, e, t in ((SULCUS, 20, 2), (FUSIFORM, 18, 1.8), (TEMPORAL, 7, .7))])))''')
# anatomy objects
C['c079'].source+='''
for name, q in corrected_main.items():
    lab = loc.peak_labels(study, q, "lateral")
    print(f"Z corrected, {name}: (lateral occipital, fusiform) counts", (sum(x in lat for x in lab), sum(x in fus for x in lab)))
lab = np.array(loc.peak_labels(study, main, "lateral"))
print("choices of 45 of the 49 subjects whose two counts are within tolerance: %.0f%%" % (100 * loc.count_choices((np.isin(lab, lat), 26, 2.6), (np.isin(lab, fus), 19, 1.9))))
print("The lateral mask is the same with label 23 added (data check), so that variant gives the same counts.")'''
# M6b rise
C['c099'].source+='''
print("Steps at which the mean ratio rises, M6 reading (b), over the 24 readings:")
rises = collections.defaultdict(list)
for r, j in zip(loc.READINGS, judged):
    up = [(n, f"{loc.THRESHOLDS[i]} to {loc.THRESHOLDS[i + 1]}") for n, v in zip(("words", "objects"), j["b"]["fig3a-overlap-falls-with-threshold"][1]) for i in np.where(np.diff(v) >= 0)[0]]
    rises[r[0], tuple(up)].append(r)
for (f, up), rows in rises.items():
    print(f"  filter {f}: {len(rows)} readings, rises:", list(up) or "none")'''
# active voxels
C['c120'].source+='''
va23 = {r: voxel_anova(r, "ventral") for r in loc.OUTLINE_VARIANT}
print("ventral outline with label 23 (12 readings), words: largest p of Threshold %.2g" % max(a.loc["threshold", "p"] for _, a in va23.values()))
d45 = {n: va[loc.MAIN, n][0].pipe(lambda d: d[d["sub"].isin(full)]) for n in ("ventral", "lateral")}
a45 = {n: loc.anova(d45[n], "n", "sub", ["run", "threshold"]).p.to_dict() for n in d45}
print("45 subjects with responses, p of Threshold:", {n: f"{a['threshold']:.1g}" for n, a in a45.items()})
p45 = {n: loc.anova_choices(va[loc.MAIN, n][0]) for n in ("ventral", "lateral")}
print("largest p of Threshold over all choices of 45 of the 49 subjects:", {n: f"{p['threshold'].max():.1g}" for n, p in p45.items()})'''
C['c123'].source+='''
print("ventral outline with label 23 (12 readings), words: smallest p of Run %.3f, interaction %.3f" % tuple(min(a.loc[e, "p"] for _, a in va23.values()) for e in ("run", "run:threshold")))
print("45 subjects with responses: p of Run and interaction", {n: (round(a["run"], 3), round(a["run:threshold"], 3)) for n, a in a45.items()})
for n, p in p45.items():
    print(f"all choices of 45 of the 49 subjects, {loc.REGION_CONTRAST[n]}: smallest p of Run {p['run'].min():.3f}, of the interaction {p['run:threshold'].min():.4f}; share below 0.05: Run {np.mean(p['run'] < .05):.1%}, interaction {np.mean(p['run:threshold'] < .05):.1%}")
print("choices with no effect of Run or interaction in either region: %.0f%%" % (100 * np.mean(np.all([p[e] >= .05 for p in p45.values() for e in ("run", "run:threshold")], 0))))'''
r('c126','print("Files read','''import resource
print("Peak memory: this process %.1f GB, the largest of the four workers %.1f GB" % tuple(resource.getrusage(w).ru_maxrss / 1e6 for w in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)))
print("Files read''')
nbformat.write(nb,P+'reproduce_duncan_2009.ipynb')
E
cp entries/duncan-2009/reproduce_duncan_2009.ipynb $TMPDIR/orig.ipynb
python3 $TMPDIR/edit.py && git diff --stat
cat > $TMPDIR/dev.py <<'E'
# runs the notebook's code cells with the cached preprocessing, in this process
import sys,os,pickle,time
sys.path.insert(0,'entries/duncan-2009'); sys.dont_write_bytecode=True
import matplotlib; matplotlib.use("Agg")
import nbformat, localiser as loc
want=set(sys.argv[1].split(','))
loc.load_all=lambda: pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb'))
nb=nbformat.read(loc.__file__.replace('localiser.py','reproduce_duncan_2009.ipynb'),4)
if __name__=="__main__":
    g={}
    for c in nb.cells:
        if c.cell_type=='code' and c.id in want:
            t=time.time(); print("=====",c.id,flush=True); exec(compile(c.source,c.id,'exec'),g); print(f"({time.time()-t:.0f} s)",flush=True)
E
date -u
time executed/duncan-2009/.venv/bin/python $TMPDIR/dev.py c001,c003,c006,c024,c039,e043b,c057,c060,c070,c079,c099,c120,c123,c126,c015 2>&1 | grep -v "^  sub-.*MD5E\|events.tsv " | tee $TMPDIR/dev.txt; date -u
```

```
entries/duncan-2009/localiser.py                | 143 +++++++++++++++++++---
 entries/duncan-2009/reproduce_duncan_2009.ipynb | 150 ++++++++++++++++++++----
 2 files changed, 252 insertions(+), 41 deletions(-)
Thu Dec 31 01:16:39 UTC 2026
===== c001
49 subjects from ds000107, snapshot 00001, in 0.0 min
(1 s)
===== c003
Files: {'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'task-onebacktask_bold.json': 1, 'bold.nii.gz': 98, 'events.tsv': 98, 'T1w.nii.gz': 49, '.datalad/.gitattributes': 1, '.datalad/config': 1}

Trials per condition (named from the stimuli) and run, mean over the 48 subjects with stimulus names:
run            1      2
condition              
consonants  96.0  95.67
objects     96.0  95.73
scrambled   96.0  95.67
words       96.0  96.00
Targets (a repeat of the item before):
run            1      2
condition              
[... 253 more lines not kept]
```

**Agent**

Everything I added runs, and no outcome moves. One bug to fix: my new check for where the ratio rises compares rounded values, so it counted ties as rises. I'll fix that, then update the conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat
P='entries/duncan-2009/'
nb=nbformat.read(P+'reproduce_duncan_2009.ipynb',4); C={c.id:c for c in nb.cells}
def r(i,a,b):
    c=C[i]; assert c.source.count(a)==1,(i,a,c.source.count(a)); c.source=c.source.replace(a,b)
r('c099','np.where(np.diff(v) >= 0)[0]]','np.where(np.diff(v) > 0)[0]]')
r('c007','The claims below are therefore also shown with Z brought down.','The imaging claims below are therefore also shown with Z brought down.')
r('c012','The analysis gives each run the events that fit it.','The analysis gives each run the events that fit it. The table above covers all 98 runs; the cell of the finding covers the two subjects and one other for comparison.')
r('c009','The conditions are named from the stimuli everywhere below.','The stimulus column shows the error to a user who reads it, but its header is only "0" and no file describes it. The conditions are named from the stimuli everywhere below.')
r('c043','and with Z corrected for its spread on noise.','and with Z corrected for its spread on noise. About 63% of the choices of 45 of the 49 subjects reproduce the claim.')
r('c046','All 24 readings give this outcome.','All 24 readings give this outcome, and no choice of 45 of the 49 subjects reproduces the claim.')
r('c049','In most other places objects do exceed words.','So objects do exceed words on average over the mask and at the printed peak. About two thirds of the choices of 45 of the 49 subjects reproduce the claim. That share is approximate: in one of the 12 choices checked against FLAME over the whole mask, the approximation took another peak and gave Z = 2.28 in place of 3.63.')
r('c052','(12 different ones in this mask) give this outcome.','(12 different ones in this mask) give this outcome, and no choice of 45 of the 49 subjects reproduces the claim.')
r('c055','All 24 readings (12 different ones in this mask) give this outcome.','All 24 readings (12 different ones in this mask) give this outcome, and no choice of 45 of the 49 subjects reproduces the claim.')
r('c058','give Z of 7.03 or more.','give Z of 7.03 or more, and Z brought down for its spread on noise is 7.99 and 7.23. About 4% of the choices of 45 of the 49 subjects bring Z within the tolerance.')
r('c061','At Z > 5 the group map is not active under 12 of them.','At Z > 5 the group map is not active under 12 of them. The outline with label 23, the 45 subjects with responses and every choice of 45 subjects (approximate) give the same outcome at p < 0.001.')
r('c071','and the surface moved by up to 4 mm, would fail','the outline with label 23, Z brought down, every choice of 45 subjects, and the surface moved by up to 4 mm, would fail')
r('c074',"The first version of this notebook found 13.695 mm and did not reproduce the claim; the difference is sub-43's events.","The first version of this notebook found 13.695 mm and did not reproduce the claim; the difference is sub-43's events, as the comparison before the group maps shows (13.695 mm with the pass from 0).")
r('c077','and so do the corrections of Z (2.79 or more).','and so do the corrections of Z (2.79 or more) and every choice of 45 subjects.')
r('c080','with the first atlas and 7 or 8 with the second.','with the first atlas and 7 or 8 with the second. Z brought down leaves the counts as they are, and no choice of 45 subjects brings both within tolerance.')
r('c088','Both are just outside. The','Objects miss the tolerance by 0.04 mm and words by 0.43 mm. The')
r('c088',"The first version of this notebook had 7.51 mm for objects and a partial outcome; the difference is sub-43's events.","The 45 subjects with responses and the outline with label 23 give a partial outcome. The first version of this notebook had 7.51 mm for objects and a partial outcome; the difference is sub-43's events, as the comparison before the group maps shows (8.67 and 7.51 mm with the pass from 0).")
r('c091','9 do so in part and 11 do not.','9 do so in part and 11 do not. With label 23 in the ventral outline and the rest as adopted, words are at 20.2 and the claim is not reproduced.')
r('c094','The 45 subjects with responses (14 and 8) do not either.','The 45 subjects with responses (14 and 8) do not either, nor does the outline with label 23 with the rest as adopted (9.2 and 7.3).')
r('c100','and in the 12 without there is a rise at one step for one region.','and in the 12 without there is a rise at one step for one region, objects from Z > 4 to Z > 5.')
r('c103','just outside at Z > 4.','just outside at Z > 4, and words are at 0.421 and 0.284, outside at Z > 4 too.')
r('c109','Both measures give this under all 24 readings.','Both measures give this under all 24 readings and every choice of 45 of the 49 subjects.')
r('c115','it is 0.126, and the claim would be partially reproduced.','it is 0.126 with the filter and 0.162 without it, and the claim would be partially reproduced under both.')
r('c118','All readings give this outcome.','All readings give this outcome, and no choice of 45 of the 49 subjects reproduces the claim.')
r('c121','Every reading gives p below 1e-73.','Every reading, and every choice of 45 of the 49 subjects, gives p below 1e-73.')
r('c124','That interaction, for objects, is close to 0.05.','That interaction, for objects, is close to 0.05, and it depends on the subjects: it falls below 0.05 in 34% of the choices of 45 of the 49, and 65% of the choices show no effect of Run or interaction in either region. The 45 subjects with responses show none (p of 0.243 or more).')
r('c125','the outcome rests on the one adopted at the start.','the outcome rests on the adopted one; no dated record shows when it was chosen.')
r('c125','Two outcomes turn on hundredths of a millimetre: inter-words-distance-to-group is just inside its tolerance, and intra-peak-distance just outside, where 21 of\n24 readings reproduce it.','inter-words-distance-to-group is 0.04 mm inside its tolerance. intra-peak-distance is outside by 0.43 mm for words and 0.04 mm for objects, so hundredths of a millimetre decide between not reproduced and partially reproduced; 21 of\n24 readings reproduce it.')
r('c125','The three claims of no change between runs assume that run 1 came first.','The three claims of no change between runs assume that run 1 came first, and for active voxels about a third of the choices of 45 subjects would show an interaction for objects.')
nbformat.write(nb,P+'reproduce_duncan_2009.ipynb')
E
python3 $TMPDIR/edit2.py; ls entries/duncan-2009; grep -c "—\|rather" entries/duncan-2009/*
(cd entries/duncan-2009; ls __pycache__ 2>/dev/null); python tools/entry.py check entries/duncan-2009 | tail -3
date -u; python tools/entry.py all entries/duncan-2009 2>&1 | tail -15; date -u
```

```
README.md
entry.yaml
localiser.py
reproduce_duncan_2009.ipynb
requirements.in
requirements.lock.txt
entries/duncan-2009/README.md:0
entries/duncan-2009/entry.yaml:0
entries/duncan-2009/localiser.py:0
entries/duncan-2009/reproduce_duncan_2009.ipynb:0
entries/duncan-2009/requirements.in:0
entries/duncan-2009/requirements.lock.txt:0
0 error(s)
Thu Dec 31 01:25:36 UTC 2026
Installed kernelspec registry-duncan-2009 in executed/duncan-2009/.venv/share/jupyter/kernels/registry-duncan-2009
0 error(s)
pass  reproduce_duncan_2009.ipynb  (2585 s)
Thu Dec 31 02:09:08 UTC 2026
```

**Agent**

The clean run passed in 43 minutes. Next I'm comparing its numbers with the previous executed copy and with the dev run.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb > $TMPDIR/new.txt
python3 - <<'E'
import json,os,difflib
T=os.environ['TMPDIR']
def outs(f):
    import re
    x=open(f).read(); d={}
    for b in x.split('\n=== [')[1:]:
        h=b.split('\n')[0].split()[-1]
        d[h]=[l for o in b.split('--- out:')[1:] for l in o.split('\n') if l.strip()]
    return d
a,b=outs(T+'/nb.txt'),outs(T+'/new.txt')
for k in b:
    if k in a or k:
        A=[l.strip() for l in a.get(k,[])]; B=[l.strip() for l in b[k]]
        for l in difflib.unified_diff(A,B,lineterm='',n=0):
            if not l.startswith(('---','+++','@@')): print(k,l[:420])
E
```

```
c001 -49 subjects from ds000107, snapshot 00001, in 38.7 min
c001 +49 subjects from ds000107, snapshot 00001, in 33.2 min
c006 +The lateral mask is the same with and without label 23 added: True
c015 +sub-43 run 1: first onset of each pass (s): [0.0, 336.0]
c015 +sub-43 run 2: first onset of each pass (s): [0.0, -75.1]
c039 +[objects > words] at the ventral peak for objects, for 12 choices of 45: (FLAME over the whole mask, approximation) [(2.59, 2.59), (2.32, 2.32), (2.33, 2.33), (2.5, 2.5), (3.53, 3.53), (3.63, 2.28), (2.6, 2.6), (2.32, 2.32), (3.5, 3.5), (2.24, 2.24), (2.52, 2.52), (2.69, 2.69)]
e043b +sub-43's events in this comparison: ['768 rows, 384 kept: the pass that starts at 0', '768 rows, 384 kept: the pass that starts at 0']
e043b +Claims whose outcome differs: ['inter-words-distance-to-group', 'intra-peak-distance']
e043b +inter-words-distance-to-group: pass from 0 not_reproduced [12.166, 13.695]; pass used reproduced [12.196, 13.736]
e043b +intra-peak-distance: pass from 0 partially_reproduced [8.67, 7.51]; pass used not_reproduced [8.57, 7.43]
c042 +choices of 45 of the 49 subjects that reproduce the claim (approximate): 63%, with Z from 7.79 to 9.11
c045 +choices of 45 of the 49 subjects that reproduce the claim (approximate): 0%, with Z from 9.00 to 9.97
c048 +choices of 45 of the 49 subjects that reproduce the claim (approximate): 67%, with Z from -0.90 to 7.72
c051 +choices of 45 of the 49 subjects that reproduce the claim (approximate): 0%, with Z from 8.26 to 9.51
c054 +choices of 45 of the 49 subjects that reproduce the claim (approximate): 0%, with Z from 7.86 to 9.58
c057 +Z corrected, 100 s filter, standard errors times the SD of Z on noise: (a) 7.99, (b) 7.23
c057 +Z corrected, 100 s filter, degrees of freedom less those of the filter: (a) 7.99, (b) 7.21
c057 +Z corrected, no filter, standard errors times the SD of Z on noise: (a) 8.09, (b) 7.04
c057 +choices of 45 of the 49 subjects with Z within tolerance under (a) or (b) (approximate): 
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 425,460p tools/entry.py; git log --oneline | head -3; ls attempts | head -400 | xargs -I{} sh -c 'grep -l "finding: 1" attempts/{} 2>/dev/null' | head -3; grep -n "summar" docs/protocol.md | head
```

```
for rnd in (attempt.get("verifications") or [])[1:]:
            for r in rnd["results"]:
                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
        kinds = lookup(kinds_by_target, attempt) or {}
        for outcome in attempt.get("outcomes", []):
            # A claim on data in another archive names where they are, so it is never blocked for missing data,
            # and when it is tested the archive is an input. Only the latest attempt is held to this: the
            # claims file is shared, and an earlier attempt may predate the claim's `elsewhere`.
            if kinds.get(outcome.get("claim")) == "elsewhere" and path == mine[-1]:
                if outcome.get("blocked_by") == "data_missing":
                    report.error(where, f"claim {outcome.get('claim')!r} has its data in another archive "
                                        "(`elsewhere`); test it there, or block it for the reason it cannot be "
                                        "tested, not `data_missing`")
                if outcome.get("outcome") != "blocked" and not attempt.get("inputs"):
                    report.error(where, f"claim {outcome.get('claim')!r} was tested on data in another archive; "
                                        "list them under `inputs`")
            if outcome.get("blocked_by") == "dataset_missing" and not attempt.get("missing_datasets"):
                report.error(where, f"claim {outcome.get('claim')!r} is blocked for a missing dataset; list the "
                                    "dataset under `missing_datasets`, with why it could not be used")
            verified = agreed.get(outcome.get("claim"))
[... 25 more lines not kept]
```

**Agent**

All earlier numbers are unchanged, and the new conclusions match the outputs. Before touching the README, I'm checking whether an edit there would trigger another full run.

**Agent calls Bash**

```bash
sed -n 596,632p tools/entry.py; cat attempts/agarwal-2018-01.yaml | grep -n -B3 -A25 "Round 2" | cut -c1-600 | head -60; cat > $TMPDIR/scan.py <<'E'
import sys,re
E
grep -n "M1/M2/M4\|M1, M2 and M4" attempts/duncan-2009-01.yaml | wc -l
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 18 more lines not kept]
```

**Agent**

The README is part of the hash, so it needs one more full run. I'll write the record first, so any wording problems surface before then.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,sys
P='attempts/duncan-2009-01.yaml'
raw=open(P).read(); d=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,width=110,allow_unicode=True)
print("round trip same:",dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}
def r(o,k,a,b):
    assert o[k].count(a)==1,(a,o[k].count(a)); o[k]=o[k].replace(a,b)
n=lambda c,a,b: r(O[c],'notes',a,b)
add=lambda c,t: O[c].__setitem__('notes',O[c]['notes']+' '+t)
add('group-words-ventral-peak','About 63% of the choices of 45 of the 49 subjects reproduce the claim.')
for c in ('group-objects-ventral-peak','group-objects-lateral-peak','group-words-lateral-peak'):
    add(c,'No choice of 45 of the 49 subjects reproduces the claim.')
n('group-ventral-objects-words-equal',"The criterion judges it at the peak found here, 10 mm from the printed one.","The criterion judges it at the peak found here, 10 mm from the printed one. About two thirds of the choices of 45 of the 49 subjects reproduce the claim. That share is approximate, as FLAME was run only at the eight voxels that least squares ranks highest.")
add('group-lateral-objects-over-words','With Z brought down for its spread on noise it is 7.99 and 7.23. About 4% of the choices of 45 of the 49 subjects bring Z within the tolerance.')
n('words-over-consonants-group-only','At Z > 5 the group map','The outline with label 23, the 45 subjects with responses and every choice of 45 subjects give the same outcome at p < 0.001. At Z > 5 the group map')
add('inter-words-all-have-peak','Every choice of 45 of the 49 subjects reproduces the claim.')
add('inter-objects-all-have-peak','So does every choice of 45 of the 49 subjects.')
n('inter-words-peak-anatomy','All 24 readings would fail the criterion,','All 24 readings, the outline with label 23, Z brought down and every choice of 45 subjects would fail the criterion,')
n('inter-words-distance-to-group',"the change comes from sub-43's events.","the change comes from sub-43's events, as the notebook shows by processing that subject both ways (cell tagged sub-43-events).")
n('inter-objects-peak-anatomy','give 2 or 3 fusiform peaks.','give 2 or 3 fusiform peaks. Z brought down leaves the counts as they are, and no choice of 45 of the 49 subjects brings both within tolerance.')
n('intra-peak-distance','Both are just outside.','Objects miss the tolerance by 0.04 mm and words by 0.43 mm.')
n('intra-peak-distance','under the adopted reading. The first','under the adopted reading. The 45 subjects with responses and the outline with label 23 give a partial outcome. The first')
n('intra-peak-distance',"the change comes from sub-43's events.","the change comes from sub-43's events, as the notebook shows by processing that subject both ways (cell tagged sub-43-events).")
n('intra-peaks-same-place','9 do so in part and 11 do not.','9 do so in part and 11 do not. With label 23 in the ventral outline and the rest as adopted the claim is not reproduced (20.2 for words and 16.5 for objects).')
n('intra-peaks-far-apart','(14 and 8) do not either.','(14 and 8) do not either, nor does the outline with label 23 with the rest as adopted (9.2 and 7.3).')
n('fig3a-overlap-falls-with-threshold','have a rise at one step for one region.','have a rise at one step for one region, objects from Z > 4 to Z > 5.')
add('fig4-fewer-and-separate-voxels','So does every choice of 45 of the 49 subjects.')
n('fig3b-contiguous-highest-threshold','the value for words is 0.126 and the claim would be partially reproduced.','the value for words is 0.126 with the filter and 0.162 without it, and the claim would be partially reproduced under both.')
add('fig3b-similar-to-fig3a','No choice of 45 of the 49 subjects reproduces the claim.')
n('active-voxels-threshold-effect','Every reading gives p below 1e-73.','Every reading, and every choice of 45 of the 49 subjects, gives p below 1e-73.')
n('active-voxels-no-run-effect','does not lower it.','does not lower it. That interaction depends on the subjects. It falls below 0.05 in 34% of the choices of 45 of the 49, and 65% of the choices show no effect in either region. The 45 subjects with responses show none (p of 0.243 or more).')
F=d['findings']
r(F[0],'statement','An analysis that uses trial_type gets the wrong contrasts.','An analysis that uses trial_type gets the wrong contrasts. The stimulus column shows the error to a user who reads it, but its header is only "0" and no file describes it.')
r(F[1],'statement','In the other 47 subjects both runs fit their own events best.','In the other 47 subjects both runs fit their own events best (cell tagged swapped-runs-all-subjects). In sub-23 run 1 the margin is only 0.010, but that subject\'s run 2 fits its own events by 0.204.')
r(F[8],'statement','The outcomes of seven claims depend on them.','The outcomes of six claims depend on them.')
r(F[10],'statement','The mean ratios at Z > 4 and Z > 5 match the paper under the second and not under the first.','Under the adopted reading the mean ratios at Z > 4 and Z > 5 match the paper under the second for objects, while words and the mean of the regions miss at Z > 4. Under the first none of them matches.')
V=d['verifications'][0]
r(V,'reviewed','Added output: each imaging claim with Z corrected for its spread on noise (problem 4), with label 23 in the ventral outline (problem 2) and over all choices of 45 of the 49 subjects,','Added output: most imaging claims with Z corrected for its spread on noise (problem 4), with label 23 in the ventral outline (problem 2) and over all choices of 45 of the 49 subjects (round 2 found the claims without them, and they were then added),')
V['reviewed']+=' In this round `agrees` means agreement with the outcomes the record had then. The outcomes of inter-words-distance-to-group and intra-peak-distance changed afterwards and were reviewed in round 2.'
R={x['claim']:x for x in V['results']}
r(R['inter-words-distance-to-group'],'reason','It misses by 0.005 mm, and 22 of 24 readings reproduce (B2). It misses by 0.005 mm. The adopted','It misses by 0.005 mm, and 22 of 24 readings reproduce (B2). The claims file\'s stated rule, 1.96 x 5.2 / sqrt(45), gives 1.52, not the printed 1.5. With 1.52 the limit is 13.68 and the adopted 13.695 passes. The adopted')
r(R['inter-words-distance-to-group'],'reason','A "not reproduced"','All 12 box readings reproduce. A "not reproduced"')
R['froi-missing-at-highest-threshold']['reason']+=' Inflation also pushes missing-fROI counts down, and probably overlap up. Both deviate from the paper in that direction (B4).'
r(R['group-ventral-objects-words-equal'],'response','calls the outcome fragile and says that objects exceed words in most other places.','calls the outcome fragile.')
r(R['inter-words-peak-anatomy'],'response','A check whose limits were set before the counts were seen showed','A check, whose limits the author reported setting before the counts were seen, showed')
base="I agree with all 32 outcomes, applying the claims file's criteria to the printed values."
none='No change.'
Z='No change of outcome. '
sp={
'behav-dprime-no-run-effect':(base+' Run 1 acquired first is stated, but weakly supported. Cell 20 shows one fixed list per run number, where the paper describes counterbalancing. The three no-run-effect outcomes are conditional on it.',Z+'Nothing in the files can settle the order of the runs. The outcome stays marked as resting on that assumption, and the authors are asked in the findings.'),
'group-ventral-objects-words-equal':('Agreed, but fragile (cell 49). It holds in 6 of 24 readings, all with the same Z of 2.71. At the printed peak Z is 4.56, which would fail. The sentence "In most other places objects do exceed words" is contradicted or overstated. Cell 49 shows only 36% of mask voxels above 3.09, and Z = 0.22 at the words peak. "On average over the mask, and at the printed peak" would be supported.',Z+'The sentence now says that objects exceed words on average over the mask and at the printed peak, and the response of round 1 no longer repeats it. The choices of 45 subjects are added. About two thirds reproduce the claim.'),
'group-lateral-objects-over-words':(base+' Cell 58 prints no corrected result, no choices of 45 and no label-23 outline.',Z+'Z corrected (7.99 and 7.23), the extent of the cluster with Z corrected, and the choices of 45 (about 4% within tolerance) are added. The lateral outline already holds label 23, which the data check now shows.'),
'words-over-consonants-group-only':(base+' The label-23 outline and the choices of 45 are not printed.',Z+'Both are added and give the same outcome at p < 0.001.'),
'inter-words-all-have-peak':('Agreed, but fragile (cell 65). It becomes partial (2.83) when Z is divided by its spread on noise. The choices of 45 are not printed.',Z+'The conclusion already says so. The choices of 45 are added, and all reproduce the claim.'),
'inter-words-peak-anatomy':('I agree. The approximation was run and failed its own check, with 30 of 48 subjects against the 80% asked (cell 71). For "these limits were set before the counts were seen" there is no dated record. The cell prints no corrected result, no label-23 outline and no choices of 45.','Kept blocked. The text now says that no dated record shows when the limits were set. The three missing variants are added, and all would fail the criterion.'),
'inter-words-distance-to-group':('Outcome changed since round 1. I agree. 13.736 mm is inside the 13.7 limit, and all 24 readings and all 12 label-23 readings pass (cell 74). It is narrow, as 56% of the choices of 45 subjects pass. That the difference is sub-43\'s events is plausible, but the notebook prints no before-and-after comparison.',Z+'The comparison is added. With the events first used for sub-43 the distance is 13.695 mm and the claim is not reproduced, and with nothing else changed it is 13.736 mm.'),
'inter-objects-all-have-peak':(base+' The choices of 45 are not printed.',Z+'They are added, and all reproduce the claim.'),
'inter-objects-peak-anatomy':(base+' Cell 80 prints no corrected result, no choices of 45 and no label-23 outline.',Z+'Z corrected leaves the counts as they are, and no choice of 45 brings both counts within tolerance. The lateral outline already holds label 23.'),
'intra-peak-distance':('Outcome changed since round 1. I agree under the adopted reading, with 8.57 and 7.43 mm (cell 88). It is the only one of 24 readings that gives this. 21 readings reproduce the claim. The 45 subjects with responses and the label-23 outline give partial. "Both are just outside" is true of objects (0.04 mm). Words are 0.43 mm outside. The hundredths decide between not reproduced and partial, not whether the claim is reproduced. The notebook prints no before-and-after comparison for sub-43\'s events.',Z+'The conclusion and the summary now give both distances from the limits, and the conclusion names the two partial variants. The comparison is added. With the events first used for sub-43 the distances are 8.67 and 7.51 mm and the outcome partial.'),
'intra-peaks-same-place':('Agreed, but fragile (cell 91). Readings span all three outcomes, and the label-23 outline gives not reproduced. The notes omit the label-23 result.',Z+'The notes and the conclusion now give the label-23 result.'),
'intra-peaks-far-apart':('Agreed, but fragile (cell 94). Readings span all three outcomes, and the label-23 outline gives not reproduced. The notes omit the label-23 result.',Z+'The notes and the conclusion now give the label-23 result.'),
'fig3a-overlap-falls-with-threshold':(base+' That "there is a rise at one step for one region" is not shown. Cell 100 prints only outcomes and elementwise ranges for those 12 readings.',Z+'The cell now prints where the ratio rises. In all 12 readings it is objects, from Z > 4 to Z > 5.'),
'fig3a-overlap-highest-thresholds':('Agreed, but fragile (cell 103). It now passes only for objects. The region mean (0.401) and words (0.421) are outside the tolerance at Z > 4.',Z+'The conclusion now gives the values for words too, and finding 11 is corrected.'),
'fig4-fewer-and-separate-voxels':(base+' The choices of 45 are not printed.',Z+'They are added, and all reproduce the claim.'),
'fig3b-contiguous-highest-threshold':('Agreed, but fragile (cell 115). It becomes partial after the noise correction, both with the filter (0.126) and without it (0.162). The note gives only the first.',Z+'The note and the conclusion now give both.'),
'fig3b-similar-to-fig3a':(base+' The choices of 45 are not printed.',Z+'They are added, and none reproduces the claim.'),
'active-voxels-threshold-effect':(base+' The choices of 45 and the label-23 outline are not printed.',Z+'Both are added and give the same outcome.'),
}
sp['behav-rt-no-run-effect']=sp['behav-dprime-no-run-effect']
sp['active-voxels-no-run-effect']=(sp['behav-dprime-no-run-effect'][0]+' The choices of 45 and the label-23 outline are not printed.',Z+'Both are added. With label 23 every p is 0.149 or more. In 34% of the choices of 45 subjects the interaction for objects falls below 0.05, which the conclusion now says. The outcome stays marked as resting on the order of the runs.')
for c,t in (('group-words-ventral-peak','about 63% reproduce the claim'),('group-objects-ventral-peak','none reproduces the claim'),('group-objects-lateral-peak','none reproduces the claim'),('group-words-lateral-peak','none reproduces the claim')):
    sp[c]=(base+' The choices of 45 are not printed for the group claims.',Z+f'They are added, and {t}.')
sp['froi-missing-at-highest-threshold']=(base+' The scale of first-level Z decides it.',Z+'The conclusion already says so. The reason of round 1 now includes the point on Z inflation that it had left out.')
res=[]
for o in d['outcomes']:
    a,b=sp.get(o['claim'],(base,none))
    res.append({'claim':o['claim'],'agrees':True,'outcome':o['outcome'],'reason':a,'response':b})
d['verifications']=[V,{'date':'2026-12-31','kind':'agent','by':V['by'],
'reviewed':'Round 2. The full executed notebook with its conclusions, the README and the attempt record after the first revision. The report is transcripts/duncan-2009/verifier-2-report.md, and its cell numbers are those of the notebook it was given. It agreed with all 32 outcomes and with the three critical ratings, and found no misreading of the paper in the claims file, so no question was added for a reader. No outcome changed in reply and none is proposed to change. In reply to its list of sentences the outputs did not support, the text was corrected (cells 0, 50, 70, 89 and 126 of that notebook, and findings 9 and 11), and output was added. The checks of round 1 (Z corrected, label 23, choices of 45 subjects) now cover every imaging claim. The choices of 45 are approximate for the group maps, where FLAME was run at the eight voxels that least squares ranks highest. For the ventral peak for objects this matched FLAME over the whole mask in 11 of 12 choices checked. The notebook also prints a comparison of the two passes of sub-43\'s events, the steps at which the overlap rises, the start of each pass and the memory used. Not done, as no file can show it, were the order of the runs, the 45 subjects the paper used and the time at which the adopted reading was chosen.',
'results':res,
'findings':[
{'finding':1,'agrees':True,'reason':'Shown. The crosstab has no exceptions. `critical` is right, with a caveat. An analysis that uses `trial_type` silently gets the wrong contrasts. The stimulus column does reveal the error to someone who reads it, but that column is undocumented (finding 8). The finding should say so.','response':'The finding now says so.'},
{'finding':2,'agrees':True,'reason':'Shown for the two subjects. The other run\'s events explain 0.51 to 0.59 of the variance, against 0.23 to 0.34. The sentence on the other 47 subjects is shown in cell 12, not in the named cell. One of those runs, sub-23 run 1, is decided by only 0.010. The finding should cite cell 12 and mention this. `critical` is right. Only a comparison with the images reveals it.','response':'The finding now names the cell that shows the other 47 subjects, which has a tag of its own, and gives the margin of sub-23 run 1.'},
{'finding':3,'agrees':True,'reason':'Shown. The MD5 is identical. Mutual information against the mirror image is 0.240 to 0.135 for sub-16 and 0.109 to 0.102 for sub-21. That sub-21\'s own scan is missing is a sound inference. `critical` is right. One recording is deposited as two subjects, and nothing in the files flags it.','response':'No change.'}]}]
s=dump(d)
assert '—' not in s and 'rather' not in s
open(P,'w').write(s)
E
cp attempts/duncan-2009-01.yaml $TMPDIR/rec-orig.yaml; python3 $TMPDIR/rec.py && git diff --stat && grep -n "about 9 GB\|30 to 45" entries/duncan-2009/README.md
python3 - <<'E'
p='entries/duncan-2009/README.md'; s=open(p).read()
a='''preprocessing of 98 runs, and about 9 GB of memory.'''
assert a in s
s=s.replace(a,'''preprocessing of 98 runs. Its last cell prints the peak memory: about 6 GB in the main process, and 4 GB in the largest of four workers.''')
a='runs (with images of four subjects), the image headers for acquisition times, and the first level on simulated noise.'
assert a in s
s=s.replace(a,a+' The imaging claims are\nalso shown with the first level Z corrected for its spread on noise, with a wider ventral outline, over every choice of 45 of the 49 subjects (approximate\nfor the group maps), and the effect of choosing between the two passes in one subject\'s events files is shown.')
open(p,'w').write(s)
E
python tools/entry.py check entries/duncan-2009 | tail -5
```

```
round trip same: False
 attempts/duncan-2009-01.yaml                    | 1194 ++++++++++++++---------
 entries/duncan-2009/localiser.py                |  143 ++-
 entries/duncan-2009/reproduce_duncan_2009.ipynb |  204 +++-
 3 files changed, 1008 insertions(+), 533 deletions(-)
50:- `reproduce_duncan_2009.ipynb`: the analysis. It takes 30 to 45 minutes on four cores, most of it the
51:  preprocessing of 98 runs, and about 9 GB of memory.
0 error(s)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,os
raw=open(os.environ['TMPDIR']+'/rec-orig.yaml').read(); d=yaml.safe_load(raw)
for w in range(100,121):
    s=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    print(w, sum(a!=b for a,b in zip(s.split('\n'),raw.split('\n'))), len(s.split('\n'))-len(raw.split('\n')))
E
sed -n 1,60p entries/duncan-2009/README.md | tail -20; date -u
```

```
100 929 21
101 916 20
102 926 16
103 917 14
104 916 12
105 0 0
106 854 -2
107 850 -8
108 860 -10
109 843 -13
110 844 -14
111 855 -17
112 853 -20
113 836 -49
114 867 -52
115 862 -53
116 861 -54
117 861 -55
118 861 -58
119 861 -58
[... 22 more lines not kept]
```

**Agent**

Width 105 reproduces the original formatting exactly, so I'll regenerate the record with it, read the changed text once more, and start the final run.

**Agent calls Bash**

```bash
sed -i 's/width=110/width=105/' $TMPDIR/rec.py; cp $TMPDIR/rec-orig.yaml attempts/duncan-2009-01.yaml; python3 $TMPDIR/rec.py; git diff --stat; git diff attempts/duncan-2009-01.yaml | grep '^[-+]' | head -150; git diff entries/duncan-2009/reproduce_duncan_2009.ipynb | grep '^+' | grep -n "Result" | cut -c1-900; python tools/entry.py check entries/duncan-2009 | tail -5
```

```
round trip same: True
 attempts/duncan-2009-01.yaml                    | 389 ++++++++++++++++++++----
 entries/duncan-2009/README.md                   |   6 +-
 entries/duncan-2009/localiser.py                | 143 ++++++++-
 entries/duncan-2009/reproduce_duncan_2009.ipynb | 204 +++++++++----
 4 files changed, 617 insertions(+), 125 deletions(-)
--- a/attempts/duncan-2009-01.yaml
+++ b/attempts/duncan-2009-01.yaml
-    subjects with responses, and with Z corrected for its spread on noise.
+    subjects with responses, and with Z corrected for its spread on noise. About 63% of the choices of 45 of
+    the 49 subjects reproduce the claim.
-    outcome.
+    outcome. No choice of 45 of the 49 subjects reproduces the claim.
-    it at the peak found here, 10 mm from the printed one. Question for the authors: what test gave no significant
-    difference, and where in the region?'
+    it at the peak found here, 10 mm from the printed one. About two thirds of the choices of 45 of the 49
+    subjects reproduce the claim. That share is approximate, as FLAME was run only at the eight voxels that
+    least squares ranks highest. Question for the authors: what test gave no significant difference, and where
+    in the region?'
-    where both outlines hold the same voxels) give this outcome.
[... 159 more lines not kept]
```

**Agent**

The record reads correctly and passes the checks. Now the final clean run, needed because the README changed; it takes about 43 minutes on four cores and can't be split.

**Agent calls Bash**

```bash
rm -f $TMPDIR/res.pkl; cp $TMPDIR/new.txt $TMPDIR/new1.txt; date -u; python tools/entry.py all entries/duncan-2009 2>&1 | tail -5; date -u
python3 $TMPDIR/dump.py executed/duncan-2009/reproduce_duncan_2009.ipynb > $TMPDIR/new2.txt; diff $TMPDIR/new1.txt $TMPDIR/new2.txt; git status --short | grep -v "^??"; git diff --quiet HEAD -- claims questions && echo claims-questions-untouched
```

```
Thu Dec 31 02:11:11 UTC 2026
Installed kernelspec registry-duncan-2009 in executed/duncan-2009/.venv/share/jupyter/kernels/registry-duncan-2009
0 error(s)
pass  reproduce_duncan_2009.ipynb  (2586 s)
Thu Dec 31 02:54:37 UTC 2026
70c70
< --- out: 49 subjects from ds000107, snapshot 00001, in 33.2 min
---
> --- out: 49 subjects from ds000107, snapshot 00001, in 33.4 min
300c300,301
< Noise, white, filter hp100: SD of Z over contrasts 1.11 to 1.13 (1 is exact); share above 1.64 0.070 (0.05)
---
> 
> --- out: Noise, white, filter hp100: SD of Z over contrasts 1.11 to 1.13 (1 is exact); share above 1.64 0.070 (0.05)
693d693
< --- out: 
940,941c940
< 
< --- out: at the printed objects peak (-40, -58, -20), filter none: effect of objects 114.8, of words 67.4, [objects > words] Z = 4.71
---
[... 22 more lines not kept]
```

**Agent**

The round 2 revision of `duncan-2009-01` is finished. The final clean run passed in 43 minutes, the entry check gives 0 errors, and every number printed in round 1 is unchanged. Nothing is committed.

## Outcomes
**No outcome changed, and none is proposed to change.** The verifier agreed with all 32: 18 reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. It also agreed with the three `critical` ratings.

## Added
- **sub-43's events:** that subject is now processed with both passes of its events files. With the pass used first, the distances return to the first version's values (13.695 mm, and 8.67 and 7.51 mm). This confirms that those events alone changed `inter-words-distance-to-group` and `intra-peak-distance`.
- **Robustness checks:** corrected Z, the wider ventral outline and the choices of 45 of the 49 subjects now cover every imaging claim. Two results matter:
  - **`active-voxels-no-run-effect`:** the interaction for objects falls below 0.05 in 34% of the choices of 45. The conclusion now says so.
  - **`group-ventral-objects-words-equal`:** about two thirds of the choices of 45 reproduce it.
- **Smaller outputs:** the notebook now prints where the overlap rises, when each of sub-43's passes starts, and the peak memory.

## Corrected
- **Conclusions:** I fixed the sentences the verifier listed, including "in most other places objects do exceed words" and "both are just outside".
- **Dates of choices:** the text now says that no dated record shows when the adopted reading or the anatomy limits were set.
- **Findings:** 1, 2, 9 and 11 are corrected. For example, six claims depend on the open mask and filter details, not seven.
- **Round 1 record:** the verifier's reasons that had been left out are restored.

## Limits and not done
- **Group-map choices of 45 are approximate:** the full group model over the whole mask is too slow for 211,876 choices, so it ran only at the eight best voxels. For objects in the ventral region this matched the full model in 11 of 12 choices checked. The twelfth would have changed the outcome for `group-ventral-objects-words-equal`.
- **Cannot be settled from the files:** the order of the runs, which 45 subjects the paper used, and when the adopted reading was chosen.
- **Reader questions:** none added, because the verifier found no misreading of the paper in the claims file.

## End of run

37 turns, 136 minutes, $3.37 at API prices, result: success.
