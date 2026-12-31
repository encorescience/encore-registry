# rockhill-2024 · author-revise-2 · run 52743611625

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R entries/rockhill-2024 transcripts/rockhill-2024 paper questions | head -150
```

**Agent calls Bash**

```bash
cat transcripts/rockhill-2024/verifier-2-report.md
```

```
# Verifier report, round 2: rockhill-2024-01

Cell numbers are those of the present notebook. The claims file and the attempt record both list 28 claims. The recorded outcomes are 14 reproduced, 5 partially reproduced and 9 not reproduced. They match cell 110, as do all the `assumed` flags (17) and `seed_sensitive` flags (6).

**Correction to round 1.** My opening sentence gave 14 / 6 / 8. My own table gave 13 / 5 / 10, and the record carries the table's outcomes correctly.

## 1. Outcomes and assumptions

I agree with all 28 outcomes. Two differ from my round-1 outcomes:

- **fig7b-arabic-top-three-contacts, now partially reproduced: agree.** Lateral occipital, fusiform and superior parietal contacts cover two of the three areas (cell 73). It is weak: seeds 1 and 2, M5 (b), and leaving out sub-72 all give not reproduced.
- **fig7b-arabic-spectral-features, reproduced: agree, given the rule that the claim's own seed decides.** I gave partial in round 1. Seeds 0 and 3 now meet the full criterion; the other three seeds, M5 (b) and M11 (c) give partial (cell 75). `docs/protocol.md` was not supplied, so I take the seed rule from the author's response.

All 17 `assumed: true` outcomes state their assumption, and each assumption is reasonable:

| Assumption | Assessment |
|---|---|
| M5 (a), mirrored inter-trial window | Reasonable. The claims file prefers it, and (b) overlaps the previous stimulus window after 602 of 707 sounds (cell 19). It changes six outcomes. |
| M11 (a), one-sample cluster test | Reasonable from the Methods. The record says that the only script is an older one and that the final code uses (c). It changes six outcomes. |
| M8 (a), best label of an area | Reasonable, as the maps colour single parcels. Its bias towards large areas is stated. |
[... 87 more lines not kept]
```

```
<persisted-output>
Output too large (51.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b14c1028-1752-407e-bcfa-e78c7cd8ff34/tool-results/brut96mcd.txt

Preview (first 2KB):
Wed Dec 30 11:57:21 UTC 2026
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
[... 19 more lines not kept]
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
sed -n 420,1200p docs/protocol.md; git ls-files | grep -v '^entries/[^r]' | grep rockhill; ls . tools; wc entries/rockhill-2024/* questions/rockhill-2024.yaml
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
[... 504 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/rockhill-2024-01.yaml; ls -la executed/rockhill-2024 executed/rockhill-2024/* paper; cat questions/rockhill-2024.yaml
```

```
<persisted-output>
Output too large (74.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b14c1028-1752-407e-bcfa-e78c7cd8ff34/tool-results/b9gdelesb.txt

Preview (first 2KB):
schema_version: 3
id: rockhill-2024-01
datasets:
- archive: openneuro
  id: ds005415
  version: 1.0.0
  doi: 10.18112/openneuro.ds005415.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0313155
date: 2026-12-30
entry: rockhill-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/rockhill-2024/README.md; cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if a<=i<=b:
        print(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('--> '+''.join(t)[:6000])
E
ls executed/rockhill-2024/; python $TMPDIR/show.py executed/rockhill-2024/reproduce_rockhill_2024.ipynb 0 24 > $TMPDIR/a.txt; python $TMPDIR/show.py executed/rockhill-2024/reproduce_rockhill_2024.ipynb 25 120 > $TMPDIR/b.txt; wc $TMPDIR/*.txt
```

```
# Rockhill et al. (2024) from OpenNeuro ds005415

Tests the findings of [Rockhill et al. (2024)](https://doi.org/10.1371/journal.pone.0313155) on
[OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0:
depth electrode (sEEG) recordings of 13 participants who saw or heard numbers as Arabic numerals,
dots, spoken numbers and beeps. One recording is truncated, so 12 participants are analysed.

| Claim | Outcome |
|---|---|
| Counts of significant contacts per format (Figure 3) | Not reproduced |
| Mean accuracy above chance in every format | Reproduced |
| 74 contacts significant for all four formats | Not reproduced |
| All formats: left parietal and lingual cortex highest | Not reproduced |
| All formats: parietal cortex on both sides, left inferior parietal | Not reproduced |
| All formats: areas of the three best contacts | Not reproduced |
| All formats: frontal, parietal and temporal contacts | Reproduced |
| Beeps: superior temporal and right inferior parietal cortex | Reproduced |
| Beeps and spoken: left putamen best subcortical area | Not reproduced |
| Spoken: putamen similar to superior temporal cortex | Not reproduced |
| Beeps: areas of the three best contacts | Not reproduced |
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p attempts/rockhill-2024-01.yaml
```

**Agent calls Bash**

```bash
sed -n 331,700p attempts/rockhill-2024-01.yaml
```

```
- 270
  - 792
  - 213
  - 2403
  notes: Of 2,403 contacts, 336 (14.0%) are significant for Arabic numerals, 270 (11.2%) for beeps, 792
    (33.0%) for spoken numbers and 213 (8.9%) for dots. Only Arabic numerals match, and beeps do not exceed
    Arabic numerals. Over the five seeds Arabic 320 to 336, beeps 270 to 288, spoken 788 to 806, dots
    206 to 226. With M5 (b) the counts are 493, 404, 920 and 433 and only spoken numbers match. With the
    sounds taken from their onset, spoken numbers reach 972 (40.4%) and beeps 681 (28.3%), three of four
    formats match, and the outcome would be partially reproduced. With the event times as filed 1.2% to
    4.4% of contacts are significant. With 20 components (the code's final value) 323, 313, 678 and 242.
    A contact without signal passes the threshold of 27 of 40 with probability 0.8%; the classifier passes
    it on noise in 1.4% of data sets with 20 trials per class, 0.9% with 30 and 0.1% with 39. Without
    sub-83 or without the contacts the paper's code lists as epileptogenic the outcome is the same; without
    sub-72, sub-90 or sub-92 it is partially reproduced. Open for the paper's authors are how the inter-trial
    window was built, whether the published counts have time zero at the end of the sound, and which event
    times were used. The reader's answer (questions/rockhill-2024.yaml) keeps the end of the sound as
    time zero and the claim as written, so the outcome is unchanged and the onset stays a variant.
  deviations:
  - Event times are corrected before use (three corrections, see the findings). Whether the paper's analysis
[... 273 more lines not kept]
```

```
notebook: reproduce_rockhill_2024.ipynb
  output: claim:fig6a-spoken-superior-temporal-best
  notes: Left 0.910 (0.910 to 0.919 over the five seeds) and right 0.897 (0.874 to 0.904), median label
    0.736. Four labels rank above the right side, among them left Heschl's gyrus (up to 1.000) and the
    banks of the left superior temporal sulcus (0.948). Pooling, joining Heschl's gyrus and taking sounds
    from their onset give the same outcome. The reader's answer (questions/rockhill-2024.yaml) keeps the
    end of the sound as time zero and the claim as written, so the outcome is unchanged.
  deviations:
  - The deviations of fig3-significant-contact-counts on event times, participants, trials, sampling and
    components apply.
  - Assumed for M5, the inter-trial window, is 0.5 s of the inter-trial interval mirrored to 2 s, as the
    claims file calls best supported. The other reading, an unrepeated 2 s window, is shown. It begins
    inside the previous trial's stimulus window after 602 of 707 sounds, a further reason not to adopt
    it.
  - Assumed for M8, the value of an area, is the highest value among its atlas labels, each label being
    the mean over its significant contacts. This favours areas of many labels. The other reading, pooling,
    is shown.
  - Time zero of the auditory formats is the end of the sound, as the claims file sets it (M4; Results,
    Classification of auditory representation formats, paragraph 1). A reader confirmed it; the sound's
    onset is shown as a variant.
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 701,1300p attempts/rockhill-2024-01.yaml; cat questions/rockhill-2024.yaml; ls paper
```

**Agent calls Bash**

```bash
sed -n 1,330p $TMPDIR/a.txt
```

```
inside the previous trial's stimulus window after 602 of 707 sounds, a further reason not to adopt
    it.
  - Assumed for M11, a significant time-frequency point, is the one-sample cluster test over trials, which
    the Methods describe (Classification, "validated using a one sample cluster permutation test") and
    whose only script on these spectrograms is an older one (PCA_SVM_classifier_old.py at cb58c09). The
    final version of the published code draws the maps of Figure 9 from a cut on the image, |image| >
    0.025 (M11 c), and marks clusters of a two-sample test (M11 b) on single contacts. Both are shown,
    the two-sample test with M5 (a) only.
findings:
- kind: metadata_error
  about: data
  severity: critical
  statement: Event times in events.tsv are not on the clock of the EDF recordings in 11 of the 12 participants
    whose recording can be read (all but sub-84). The first fixation is at about 5.0 s in each of these
    files, while the photodiode channel in the recording shows it 10.2 to 487.6 s later, depending on
    the participant. The photodiode samples in the behaviour tables of sub-85, 86, 90, 91 and 92, and
    the response of auditory cortex to the sounds, agree with the photodiode channel. The times appear
    to come from a cropped copy of each recording, as the paper's preprocessing code writes them. With
    the times as filed 1.2% to 4.4% of contacts classify a format, against 8.9% to 33.0% with them corrected.
    Sub-80 could not be checked. The cell shows sub-73 and sub-92; the notebook's sanity cell gives the
[... 367 more lines not kept]
```

```
##### [0] markdown 
# Reproducing Rockhill et al. (2024) from OpenNeuro ds005415

Paper: Rockhill AP, et al. (2024). Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography. *PLOS ONE*.
[doi:10.1371/journal.pone.0313155](https://doi.org/10.1371/journal.pone.0313155). The claims file was written from the version of record (PMC11614211), the response to reviewers and the code the
paper links ([alexrockhill/numbers](https://github.com/alexrockhill/numbers), commit ccbf710).

Dataset: [OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0,
[doi:10.18112/openneuro.ds005415.v1.0.0](https://doi.org/10.18112/openneuro.ds005415.v1.0.0). It is the only published snapshot, so there was no choice to make. Files are read at their pinned
addresses, in memory; their checksums are printed in section 1.

What it holds: depth electrode (sEEG) recordings of the paper's 13 participants during its number task, with event and behaviour tables, contact positions and FreeSurfer
reconstructions. All 28 claims can be tested on it, on 12 participants, since one recording is cut off.

The event times in the files do not match the recordings, in three ways shown in section 1. The analysis corrects them, using the photodiode channel and the photodiode samples in the behaviour tables. With the
times as they are filed almost nothing can be classified.

| Claim | Status |
|---|---|
| `fig3-significant-contact-counts` | tested |
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,640p $TMPDIR/a.txt
```

```
if held < announced:
        print(f"sub-{s} left out: truncated recording")
        continue
    info, contacts = ns.participant(s)
    INFO.append(info)
    CONTACTS += contacts
    print(f"sub-{s}: {info['contacts']} contacts, {sum(info['seconds']):.0f} s", flush=True)
res = ct.Results(CONTACTS)
--> sub-72: 174 contacts, 149 s

--> sub-73: 189 contacts, 190 s

--> sub-78: 180 contacts, 173 s

--> sub-79: 186 contacts, 199 s

--> sub-80 left out: truncated recording

--> sub-82: 248 contacts, 244 s

[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 1,420p $TMPDIR/b.txt | cut -c1-900
```

```
Wed Dec 30 11:57:36 UTC 2026

##### [25] code 
fig, ax = plt.subplots(1, 4, figsize=(12, 2.6), sharey=True, layout="constrained")
b = np.arange(0.15, 1.026, 0.025)
for a, f in zip(ax, ns.FORMATS):
    s = res.score(f, View())
    a.hist(s[s <= ns.THRESH], b, color=GREY, rwidth=0.9, label="not significant")
    a.hist(s[s > ns.THRESH], b, color=BLUE, rwidth=0.9, label="significant (above 0.675)")
    a.axvline(0.5, color="black", lw=0.8)
    a.set(title=f, xlabel="Accuracy")
    print(f, "accuracy from", round(s.min(), 3), "to", round(s.max(), 3), "; outside the axis:", int(((s < b[0]) | (s > b[-1])).sum()))
ax[0].set_ylabel("Contacts")
ax[0].legend(frameon=False, fontsize=7)
plt.show()
--> arabic accuracy from 0.265 to 0.967 ; outside the axis: 0
dots accuracy from 0.274 to 0.983 ; outside the axis: 0
spoken accuracy from 0.357 to 1.0 ; outside the axis: 0
beeps accuracy from 0.242 to 0.958 ; outside the axis: 0

[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 421,800p $TMPDIR/b.txt | cut -c1-900
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b14c1028-1752-407e-bcfa-e78c7cd8ff34/tool-results/bc4eqvzlo.txt

Preview (first 2KB):
    left superiortemporal: 0.787 to 0.797
    right superiortemporal: 0.762 to 0.804
    right inferiorparietal: 0.713 to 0.733
    median: 0.709 to 0.725
  right inferior parietal and median under five seeds: [(0.732, 0.725), (0.733, 0.719), (0.713, 0.709), (0.714, 0.714), (0.719, 0.719)]
  significant contacts, contacts, participants: {'left superiortemporal': (59, 193, 11), 'right superiortemporal': (36, 94, 9), 'right inferiorparietal': (3, 23, 5)}
  sounds from onset: ('reproduced', {'left superiortemporal': 0.8872250017741821, 'right superiortemporal': 0.8744615800865801, 'right inferiorparietal': 0.8709776334776336, 'median': 0.7774470899470899})

beeps, highest labels (M8 a)
                          value  significant  contacts  participants
region                                                              
wm-lh-superiorparietal    0.891          1.0        27           1.0
wm-lh-transversetemporal  0.870         10.0        12           4.0
wm-lh-supramarginal       0.795          4.0        17           1.0
ctx-lh-superiorparietal   0.792          1.0        10           1.0
wm-lh-superiortemporal    0.789         40.0       103           8.0
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 801,1180p $TMPDIR/b.txt | cut -c1-900
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b14c1028-1752-407e-bcfa-e78c7cd8ff34/tool-results/bx9z83ild.txt

Preview (first 2KB):
   sub-86 RSTG6 (ctx-rh-superiortemporal) 1.000 {'high-frequency broadband': '1265 points, 1.00 positive', 'theta': '860 points, 0.00 positive', 'alpha': '1566 points, 0.00 positive'}
   sub-90 RSTGPH13 (ctx-rh-superiortemporal) 1.000 {'high-frequency broadband': '1213 points, 1.00 positive', 'theta': '0 points, nan positive', 'alpha': '0 points, nan positive'}
   sub-90 RSTGPH14 (ctx-rh-superiortemporal) 1.000 {'high-frequency broadband': '1306 points, 1.00 positive', 'theta': '0 points, nan positive', 'alpha': '0 points, nan positive'}
   sub-91 RSTGPH10 (ctx-rh-superiortemporal) 1.000 {'high-frequency broadband': '448 points, 1.00 positive', 'theta': '129 points, 0.00 positive', 'alpha': '499 points, 0.00 positive'}
   sub-92 LPH11 (wm-lh-superiortemporal) 1.000 {'high-frequency broadband': '850 points, 1.00 positive', 'theta': '407 points, 0.05 positive', 'alpha': '1768 points, 0.00 positive'}
   sub-92 LPH13 (wm-lh-superiortemporal) 1.000 {'high-frequency broadband': '872 points, 1.00 positive', 'theta': '472 points, 0.00 positive', 'alpha': '1665 points, 0.00 positive'}
   sub-92 LPH14 (wm-lh-superiortemporal) 1.000 {'high-frequency broadband': '898 points, 1.00 positive', 'theta': '687 points, 0.00 positive', 'alpha': '1612 points, 0.00 positive'}
LSTG-PHIP6: image from -0.013 to 0.045; 0.0% of points beyond the colour scale; 3475 points in clusters
LSTG-PHIP9: image from -0.009 to 0.043; 0.0% of points beyond the colour scale; 4522 points in clusters
LSTG-PHIP12: image from -0.011 to 0.044; 0.0% of points beyond the colour scale; 5003 points in clusters

--> <Figure size 1200x300 with 4 Axes>

##### [67] markdown 
**Result: Reproduced.** All 22 superior temporal contacts tied for the best accuracy have high-frequency broadband p
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1181,1480p $TMPDIR/b.txt | cut -c1-900
```

```
choices: 1
  every reading:
    m5 a: partially_reproduced
    m5 b: not_reproduced
  five seeds: partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced, partially_reproduced
  values under the five seeds (range, or one per seed):
    choices_by_outcome, partially_reproduced: 1 to 1
    contacts 1: sub-72 LPLS1 (wm-lh-superiorparietal) 0.983 | sub-72 LPLS1 (wm-lh-superiorparietal) 0.981 | sub-92 LOLES2 (wm-lh-lateraloccipital) 0.970 | sub-72 LPLS1 (wm-lh-superiorparietal) 0.981 | sub-72 LPLS1 (wm-lh-superiorparietal) 0.981
    contacts 2: sub-92 LOLES2 (wm-lh-lateraloccipital) 0.956 | sub-91 LITGFUS7 (wm-lh-fusiform) 0.972 | sub-72 LPLS1 (wm-lh-superiorparietal) 0.965 | sub-91 LITGFUS7 (wm-lh-fusiform) 0.952 | sub-83 LTPO2 (ctx-lh-supramarginal) 0.960
    contacts 3: sub-83 LTPO2 (ctx-lh-supramarginal) 0.934 | sub-92 LOLES2 (wm-lh-lateraloccipital) 0.971 | sub-83 LTPO2 (ctx-lh-supramarginal) 0.946 | sub-92 LOLES2 (wm-lh-lateraloccipital) 0.941 | sub-92 LOLES2 (wm-lh-lateraloccipital) 0.957
    choices: 1 to 1
  M5 (b): ['sub-91 RITGFUS6 (wm-rh-inferiortemporal) 0.976', 'sub-84 LITG2 (ctx-lh-parahippocampal) 0.956', 'sub-92 LOLES2 (wm-lh-lateraloccipital) 0.956']


##### [87] markdown 
**Result: Partially reproduced.** The three best contacts for dots are under left superior parietal cortex (0.983), under left lateral occipital cortex and in left supramarginal cortex: in and around the superior parietal lobule, but only on the left. All
five seeds agree. With the unrepeated window two of the three are in temporal cortex and the claim fails.

##### [88] code ['claim:fig8b-dots-spectral-features']
sweep(res, "fig8b-dots-spectral-features", lambda r, v: ct.over_sets(r, v, "dots", ct.s_dots), ("m5", "m11"))
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1481,1811p $TMPDIR/b.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b14c1028-1752-407e-bcfa-e78c7cd8ff34/tool-results/bj5qvconi.txt

Preview (first 2KB):
**Result: Reproduced.** Theta, alpha and beta have significant points in every format, in contacts whose mean accuracy is 0.768 to 0.898. The maps hold only contacts already above the threshold of 0.675, so the test shows that these bands take part in
significant contacts, not that they would classify alone. No classifier was run on them alone, here or in the paper.

##### [104] markdown 
## 4. What the outcomes rest on

Four comparisons over all claims: the readings that matter most (M5, M11), the sounds' onset as time zero, one participant left out at a time, and the contacts that the paper's code lists as epileptogenic left out.

`params.py` in the linked code lists 298 contacts under `EXCLUDE_CH`, in seven participants. The step of `09_plot_classifier.py` that would remove them ("exclude epileptogenic contacts") is commented out, and the paper
reports no exclusion, so the analysis keeps them.

##### [105] code ['dependence']
views = {"adopted": View(), "M5 (b)": View(m5="b"), "M11 (b)": View(m11="b"), "M11 (c)": View(m11="c"), "onset": View(onset=True)}
table_ = pd.DataFrame({k: ct.outcomes(res, v) for k, v in views.items()})
adopted = table_["adopted"]
assert all(adopted[c] == x["outcome"] for c, x in ct.OUT.items() if c in adopted), "the table and the sections above disagree"
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 445,620p $TMPDIR/b.txt | cut -c1-700
```

```
**Result: Reproduced.** Left (0.789) and right (0.772) superior temporal and right inferior parietal cortex (0.732) are above the median of all labels (0.725), under every reading. The parietal part is
marginal: it rests on 3 of 23 contacts and falls just below the median in one of the five seeds, which then gives a partial result.

##### [50] markdown 
`fig5a-6a-left-putamen-best-subcortical`: For both auditory formats, the left putamen had the best classification value of all subcortical structures.

> for auditory number representation formats, the left putamen had the best classification value of all subcortical structures

(Discussion, Brain regions encoding number processing, paragraph 4; Figures 5A and 6A)

`fig6a-putamen-similar-to-superior-temporal`: For spoken numbers, the left putamen's classification value was similar to that of the superior temporal cortices.

> Within the subcortex, the left putamen demonstrated a robust classification value similar to that of the superior temporal cortices

(Results, Classification of auditory representation formats, paragraph 2; Figure 6A)

##### [51] code ['claim:fig5a-6a-left-putamen-best-subcortical']
sweep(res, "fig5a-6a-left-putamen-best-subcortical", ct.putamen_first, ("m5", "m8"))
for name, v in (("M5 (b)", View(m5="b")), ("sounds from onset", View(onset=True))):
    print(" ", name, ct.putamen_first(res, v)[1])
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,740p $TMPDIR/b.txt | cut -c1-1000
```

```
-->   sounds from onset (0 s is then the sound's start): ('partially_reproduced', {'LTPO2': 'gamma 4614 points, 1.00 positive; theta to low beta 1908, 1.00; positive before 0 s 0.02', 'LSTG-PHIP8': 'gamma 15 points, 1.00 positive; theta to low beta 2771, 1.00; positive before 0 s 0.08', 'LSTG-PHIP9': 'gamma 1987 points, 1.00 positive; theta to low beta 2306, 1.00; positive before 0 s 0.05', 'contacts': ['sub-73 LTPO2 (ctx-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP8 (wm-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000'], 'choices': 7770, 'choices_by_outcome': {'partially_reproduced': 680, 'not_reproduced': 7090}})
LHESCHL1: image from -0.013 to 0.042; 0.0% of points beyond the colour scale; 4560 points in clusters
LPH8: image from -0.012 to 0.024; 0.0% of points beyond the colour scale; 1991 points in clusters

--> LHESCHL3: image from -0.013 to 0.037; 0.0% of points beyond the colour scale; 3471 points in clusters

--> <Figure size 1200x300 with 4 Axes>

##### [59] markdown 
**Result: Partially reproduced.** In all three best contacts the significant theta to low beta points are increases, and 77% to 85% of the positive points come before the end of the sound. Gamma has significant points in one
contact only, and only two of them, so all three parts hold in one contact. The outcome is weak: one of the five seeds gives not reproduced, as does the cut on the image (M11 c), and the final code's alpha of 0.05 gives reproduced. With sounds taken from their onset, a variant, the result is also partial: in the choice of tied contacts that agrees best, gamma and theta to low beta increase in all three, nearly all of it after the sound starts.

##### [60] markdown 
`fig6a-spoken-superior-temporal-best`: For spoken numbers, the superior temporal cortices of both hemispheres had the best classification value.

> spoken number trials demonstrated the best classification value in the bilateral superior temporal cortices

(Results, Classification
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 740,860p $TMPDIR/b.txt | cut -c1-1000
```

```
##### [66] code ['claim:fig6b-spoken-spectral-features']
t = lambda r, v: ct.over_sets(r, v, "spoken", ct.s_spoken, prefer="superiortemporal")
m, _, _ = sweep(res, "fig6b-spoken-spectral-features", t, ("m5", "m11"))
print("  sounds from onset:", t(res, View(onset=True)))
print("\nEvery contact tied for the best accuracy that lies in superior temporal cortex:")
for i in tied(View())[0]:
    if res.parcel[i] == "superiortemporal":
        sig, pos = res.points(i, "spoken", View())
        print("  ", res.show(i, res.score("spoken", View())), {b: "%d points, %.2f positive" % ct.share(sig, pos, b) for b in ("high-frequency broadband", "theta", "alpha")})
images("spoken", [i for i in tied(View())[0] if res.parcel[i] == "superiortemporal"][:3])
--> fig6b-spoken-spectral-features: reproduced
    LSTG-PHIP6: high-frequency 1013 points, 1.00 positive; theta 511, 1.00; alpha 384, 1.00; decreases none
    RSTG-PHIP10: high-frequency 696 points, 1.00 positive; theta 774, 0.00; alpha 907, 0.00; decreases -0.91 to 0.02 s, 0.93 s in all
    LHG1: high-frequency 1084 points, 1.00 positive; theta 466, 0.22; alpha 958, 0.00; decreases -0.82 to 0.23 s, 1.06 s in all
    superior_temporal: 3
    contacts: ['sub-83 LSTG-PHIP6 (wm-lh-superiortemporal) 1.000', 'sub-83 RSTG-PHIP10 (ctx-rh-superiortemporal) 1.000', 'sub-84 LHG1 (wm-lh-superiortemporal) 1.000']
    choices: 1540
    choices_by_outcome: {'reproduced': 880, 'partially_reproduced': 660}
  every reading:
    m5 a, m11 a: reproduced
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 860,1010p $TMPDIR/b.txt | cut -c1-900
```

```
significant contacts, contacts, participants: {'left frontal': (39, 262, 10), 'right frontal': (34, 194, 7), 'left parietal': (30, 143, 10), 'left inferiortemporal': (20, 91, 11), 'right inferiortemporal': (5, 58, 10)}

arabic, highest labels (M8 a)
                           value  significant  contacts  participants
region                                                               
ctx-lh-parahippocampal     0.931          2.0        19           1.0
wm-lh-lateraloccipital     0.908          2.0         3           1.0
wm-rh-parstriangularis     0.899          3.0        27           1.0
ctx-lh-lateraloccipital    0.883          1.0         1           1.0
wm-lh-medialorbitofrontal  0.841          2.0         4           1.0
ctx-lh-supramarginal       0.835          7.0        48           1.0
wm-lh-isthmuscingulate     0.833          4.0        11           1.0
ctx-lh-superiorparietal    0.820          3.0        10           1.0
wm-lh-parsorbitalis        0.816          1.0         4           1.0
wm-lh-lingual              0.802          1.0         1           1.0
  how easily an area passes by its best label: labels with a value, those above the median, chance that as many random labels hold one above it
    {'left frontal': (11, 7, 1.0), 'right frontal': (11, 4, 1.0), 'left parietal': (7, 5, 0.99), 'left inferiortemporal': (2, 2, 0.75), 'right inferiortemporal': (2, 2, 0.75)}


##### [71] markdown 
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1010,1070p $TMPDIR/b.txt | cut -c1-900; echo =======; sed -n 1505,1640p $TMPDIR/b.txt
```

**Agent calls Bash**

```bash
sed -n 1640,1811p $TMPDIR/b.txt
```

```
print("  pooled mean over the significant contacts of each lobe:")
print(pd.DataFrame([dict(m5=v.m5, postcentral=v.postcentral, seed=v.seed, outcome=ct.dots_lobes(res, v)[0], **ct.lobe_means(res, v, "dots").sort_index().round(3))
                    for v in [View(m5=a, postcentral=p, seed=k) for a in "ab" for p in (False, True) for k in (range(5) if a == "a" else (0,))]]).to_string(index=False))
print("  M8 (b):", ct._short(ct.dots_left_parietal(res, View(m8="b"))[1]))
s, lb = res.score("dots", View()), res.lobe(View())
print("  contacts per lobe:", {f"{h} {l}": int(((lb == l) & (res.hemi == h)).sum()) for l in ("frontal", "parietal", "temporal") for h in ("left", "right")})
print("  left parietal: significant contacts, contacts, participants", res.count(s, PARIETAL, "left"))
table("dots")
--> fig8a-dots-left-parietal-best: partially_reproduced
    left_parietal: 0.852
    best_other: wm-lh-lateraloccipital 0.890
    above: 4
    median: 0.725
  every reading:
    m5 a, m8 a, postcentral False: partially_reproduced
    m5 a, m8 a, postcentral True: partially_reproduced
    m5 a, m8 b, postcentral False: partially_reproduced
    m5 a, m8 b, postcentral True: partially_reproduced
    m5 b, m8 a, postcentral False: partially_reproduced
    m5 b, m8 a, postcentral True: partially_reproduced
[... 177 more lines not kept]
```

```
-->   beeps, all contacts: sub-83 LHESCHL1 (wm-lh-transversetemporal) 0.958; sub-92 LPH8 (wm-lh-transversetemporal) 0.953; sub-83 LHESCHL3 (wm-lh-transversetemporal) 0.944 | choices 1
      labels: wm-lh-superiorparietal 0.891 (1), wm-lh-transversetemporal 0.870 (10), wm-lh-supramarginal 0.795 (4), ctx-lh-superiorparietal 0.792 (1), wm-lh-superiortemporal 0.789 (40)
  beeps, without sub-83: sub-92 LPH8 (wm-lh-transversetemporal) 0.953; sub-92 LPH7 (wm-lh-transversetemporal) 0.939; sub-84 LHG3 (wm-lh-superiortemporal) 0.936 | choices 1
      labels: wm-lh-superiorparietal 0.891 (1), wm-lh-transversetemporal 0.842 (6), wm-lh-supramarginal 0.795 (4), ctx-lh-superiorparietal 0.792 (1), wm-lh-superiortemporal 0.784 (31)
  beeps, without listed: sub-83 LHESCHL1 (wm-lh-transversetemporal) 0.958; sub-92 LPH8 (wm-lh-transversetemporal) 0.953; sub-92 LPH7 (wm-lh-transversetemporal) 0.939 | choices 1
      labels: wm-lh-superiorparietal 0.891 (1), wm-lh-transversetemporal 0.858 (7), wm-lh-supramarginal 0.795 (4), ctx-lh-superiorparietal 0.792 (1), wm-lh-superiortemporal 0.784 (28)
  all formats, all contacts: sub-83 LTPO2 (ctx-lh-supramarginal) 0.833; sub-83 LTPO5 (ctx-lh-supramarginal) 0.811; sub-83 LTPO1 (ctx-lh-superiortemporal) 0.801 | choices 1
      labels: ctx-lh-superiortemporal 0.801 (1), ctx-lh-supramarginal 0.759 (7), wm-rh-fusiform 0.744 (1), ctx-lh-superiorfrontal 0.714 (3), wm-rh-parstriangularis 0.707 (3)
  all formats, without sub-83: sub-91 RITGFUS4 (wm-rh-fusiform) 0.744; sub-86 RIFGACC12 (wm-rh-parstriangularis) 0.737; sub-86 RIFGACC11 (wm-rh-parstriangularis) 0.693 | choices 1
      labels: wm-rh-fusiform 0.744 (1), wm-rh-parstriangularis 0.707 (3), wm-rh-superiortemporal 0.686 (1), ctx-rh-bankssts 0.678 (1)
  all formats, without listed: sub-83 LTPO2 (ctx-lh-supramarginal) 0.833; sub-83 LTPO5 (ctx-lh-supramarginal) 0.811; sub-83 LTPO1 (ctx-lh-superiortemporal) 0.801 | choices 1
      labels: ctx-lh-superiortemporal 0.801 (1), ctx-lh-supramarginal 0.759 (7)
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/rockhill-2024/claim_tests.py
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b14c1028-1752-407e-bcfa-e78c7cd8ff34/tool-results/bsbveukw3.txt

Preview (first 2KB):
"""The criteria of claims/rockhill-2024.yaml, applied to the results of numbers_seeg.participant.

A run of the tests is described by `View`: a seed (0 to 4), a reading of M5 (inter-trial window, "a" or "b"), of M8 (value
of an area, "a" each label by itself, "b" cortex and white matter pooled), of M9 (all formats, "a" lowest accuracy, "b"
all trials together), of M11 (significant points, "a" one-sample cluster test, "b" two-sample cluster test, "b05" the
same at alpha 0.05, "c" image above 0.025) and of the parietal lobe (with or without postcentral). The defaults are the
readings the claims file calls best supported. Lobes, bands and rules are those of M8, M11 and the criteria.
Band edges are taken as 4 <= theta < 8 <= alpha < 13 <= beta <= 30 < gamma (standard choice).
"""
from dataclasses import dataclass, replace
from itertools import combinations, permutations

import numpy as np
import pandas as pd

from numbers_seeg import FORMATS, FREQS, IGNORE, THRESH, TIMES
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p entries/rockhill-2024/numbers_seeg.py
```

```
"""Loading and measures for OpenNeuro ds005415 (snapshot 1.0.0), the "Numbers" sEEG dataset of Rockhill et al. (2024).

Where the parameters come from. M1 to M11 are the method items at the top of claims/rockhill-2024.yaml, which cite the
paper's Methods or its code (github.com/alexrockhill/numbers at ccbf710). In this file:
- channels, average reference, 1000 Hz: M1. Trials, rejection epochs of -2.5 to 2 s, linear detrend, the
  rule for channels that cause many rejections: M2 (utils.reject_epochs).
- 50 Morlet frequencies with 7 cycles, the 0.1 to 40 Hz voltage row, median and standard deviation over -2.5 to 2 s: M3.
- stimulus and inter-trial windows: M4, M5. Time zero of a sound is its end (M4; Results, Classification of auditory
  representation formats, paragraph 1; confirmed in questions/rockhill-2024.yaml), its onset a variant. Sound durations: 00_ieeg_preprocessing.py, BEEP_DURATIONS, SOUND_DURATIONS.
- six shuffled folds, 50 whitened components, linear SVC with C = 1: M6. Threshold 27/40: M7. Labels: M8.
- images and cluster tests: M11, with MNE's cluster definition (4-neighbour lattice, positive and negative apart, the
  cluster's sum of t compared with the largest absolute sum of each permutation, the observed data counted as one).
Standard choices that do not come from the paper:
- the spectrograms are read every 4 ms (DECIM), not every 1 ms, for the PCA and the cluster tests, and the median and
  standard deviation every 4 ms too; window edges and event times are rounded to that grid (2 ms at most). The
  notebook compares accuracies at 1 and 4 ms.
- a trial whose amplitude equals the rejection threshold is kept (the code rejects amplitudes above it). autoreject often
  returns the amplitude of one trial as the threshold, so the comparison allows a relative rounding error of 1e-6.
- PCA is computed from the trial by trial Gram matrix, which gives the exact components; the code uses a randomized
  solver. With fewer than 51 training spectrograms the com
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "venv\|uv \|def \|TMPDIR\|cache" tools/entry.py | head -80; ls -a ~/.cache 2>/dev/null; which uv python; grep -ln "verifier-2\|Round 2" attempts/*.yaml | head; grep -n "findings\|severity\|agrees" -A12 schemas/attempt*.json | sed -n 1,140p
```

```
Wed Dec 30 11:58:02 UTC 2026
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
121:@functools.cache
122:def schema(name: str) -> Draft202012Validator:
132:@functools.cache
133:def _parsed(text: str):
140:@functools.cache
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/rockhill-2024/reproduce_rockhill_2024.ipynb'))
for i in (6,7,8,9,10,11,13,80,83,84,85,87,88,89): 
    c=nb['cells'][i]; print(f"[{i}] {c['cell_type']} id={c.get('id')} outputs={len(c.get('outputs',[]))}"); 
    if i in(80,83,84,85): print(''.join(c['source']))
E
grep -n "right parietal\|postcentral" $TMPDIR/b.txt | cut -c1-260 | tail -30; grep -n "single contact\|every trial\|much closer\|5\.0 s\|5 s before" -r entries/rockhill-2024/*.ipynb entries/rockhill-2024/README.md entries/rockhill-2024/*.py attempts/rockhill-2024-01.yaml | cut -c1-300
```

```
[6] markdown id=c006 outputs=0
[7] code id=c007 outputs=0
[8] markdown id=c008 outputs=0
[9] code id=c009 outputs=0
[10] markdown id=c010 outputs=0
[11] code id=c011 outputs=0
[13] code id=c013 outputs=0
[80] markdown id=c075 outputs=0
**Result: Partially reproduced.** The best left parietal label (superior parietal, 0.852) is well above the median (0.725) but fifth of all labels, behind lateral occipital, parahippocampal and right postcentral labels with one to three significant contacts each. Compared lobe
by lobe, every lobe pooled, the left parietal lobe is first (0.759, next 0.743 for the left temporal lobe), in four of the five seeds and with the unrepeated window. That depends on the lobe: with postcentral cortex counted as parietal the right parietal lobe is first (0.762)
and the result of this comparison is partial too, under both windows. The left parietal lobe has fewer contacts (143) than the temporal (605 left, 395 right) and frontal lobes (262, 194), as the paper says, but more than the right parietal lobe (75).
[83] code id=c078 outputs=0
def both(r, v):
    a, b = ct.dots_right_lower(r, v, "a"), ct.dots_right_lower(r, v, "b")
    return a[0] if a[0] == b[0] else a[0] + " (a) " + b[0] + " (b)", dict(significant_contacts=a[1], all_contacts=b[1])
sweep(res, "fig8a-dots-right-parietal-lower", both, ("m5", "postcentral"))
print("  with postcentral:", ct._short(both(res, View(postcentral=True))[1]))
s, lb = res.score("dots", View()), res.lobe(View())
for h in ("left", "right"):
    m = (lb == "parietal") & (res.hemi == h)
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 633,690p tools/entry.py; ls -a executed/ executed/rockhill-2024; cd $TMPDIR && uv venv -q --python $(grep -oP "python: *['\"]?\K[0-9.]+" ~/work/encore-registry/encore-registry/entries/rockhill-2024/entry.yaml) v && uv pip install -q --python v/bin/python -r ~/work/encore-registry/encore-registry/entries/rockhill-2024/requirements.lock.txt; echo $?
cat > t.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2024')
import numbers_seeg as ns, numpy as np
print("first FixationOnset in events.tsv, s:", {s: round(float(ns.tables(s)["events"].query("trial_type == 'FixationOnset'").onset.iloc[0]), 3) for s in ns.SUBJECTS})
for s in ns.SUBJECTS:
    t=ns.tables(s); tr=ns.trials(s,t); c=tr['catch'].values
    g=(tr.onset-tr.fixation).values
    print(s, 'plain',g[~c].min().round(3),g[~c].max().round(3),'catch',g[c].min().round(3),np.median(g[c]).round(3),g[c].max().round(3))
t = ns.tables("84")
row = t["beh"][t["beh"].pd_parser_sample.notna()]
print(t["events"].head(12)); print(row.head(4)); print(list(row.columns))
E
v/bin/python t.py
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; H='import sys; sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np
from concurrent.futures import ThreadPoolExecutor'
cat > m.py <<E
$H
with ThreadPoolExecutor(8) as ex: T=dict(zip(ns.SUBJECTS, ex.map(ns.tables, ns.SUBJECTS)))
gap,late,iti=[],[],[]
for s,t in T.items():
    ev,tr=t["events"],ns.trials(s,t); ok=~tr["catch"].values
    g=(tr.onset-tr.fixation).values; gap+=list(g[ok]); late+=list(g[~ok])
    off=ev[ev.trial_type=="ISI Onset"].onset.values
    v=(tr.fixation.values[1:]-off[:len(tr)-1])[ok[1:]&ok[:-1]]; iti+=list(v)
    if s=="84": print("84 iti", np.percentile(v,[5,50,95]))
print(len(gap),np.percentile(gap,[0,5,50,95,100]).round(3)); print(len(late),np.percentile(late,[0,5,50,95,100]).round(3)); print(len(iti),np.percentile(iti,[5,25,50,75,90]).round(3))
t=T["84"]; row=t["beh"][t["beh"].pd_parser_sample.notna()]
a,b=row.iloc[:-1],row.iloc[1:]
print(row.to_string()[:1500])
snd=[ns.duration(k,n) for k,n in zip(row.trial_type,row.number)] if False else None
print(row.number.unique(), T["72"]["beh"].number.unique())
ev=t["events"]; fix=ev[ev.trial_type=="FixationOnset"].onset.values; cue=ev[ev.trial_type=="Cue"].onset.values; st=ev[ev.trial_type=="Cue Start"].onset.values
has=np.array([((st>f)&(st<=c)).any() for f,c in zip(fix,cue)])
k=row.trial_type.isin(["spoken","beeps"]).values
print("events with a sound start:",has.sum(),"same rank row is a sound",(has&k).sum(),"next row", (has[:-1]&k[1:]).sum())
r=row.response_time.values; print("response differs", (row.correct.values[1:]!=row.correct.values[:-1]).sum(), (row.response_trial.values[1:]!=row.response_trial.values[:-1]).sum(), "number", (row.number.values[1:]!=row.number.values[:-1]).sum())
E
cat > p.py <<E
$H
s=sys.argv[1]; t=ns.tables(s)
x,aux,fs=ns.load_recording(s,t,ns.used_channels(t)[0][:2]); c=ns.clock_offset(s,t,aux,fs); y=aux[c["channel"]]
tr=ns.trials(s,t,c["photodiode"]); f=np.round(tr.fixation[~tr["catch"]].values*1000).astype(int); f=f[(f>3000)&(f<len(y)-3000)]
W=np.stack([y[i-1600:i+1600] for i in f]); g=[-1.4,-1.2,-1.0,-.6,-.1,-.05,-.03,0,.03,.05,.1,.3,.6,1.0,1.2,1.4]
print(s,c["channel"],"median",{k:int(np.median(W,0)[1600+round(k*1000)]) for k in g}); print("   mean",{k:int(W.mean(0)[1600+round(k*1000)]) for k in g}); print("   ",c["before"],c["after"],c["late"], "saturated share", (np.abs(W)>=32767).mean().round(2))
E
(time v/bin/python m.py) 2>&1 & for s in 78 79 92; do v/bin/python p.py $s > p$s.txt 2>&1 & done; wait; cat p7*.txt p92.txt
```

```
84 iti [2.404   2.425   2.45215]
2116 [1.093 1.094 1.099 1.11  1.121]
241 [ 1.093  1.095  2.287  4.749 16.291]
1876 [2.411 2.423 2.429 2.44  2.453]
    number  response_trial  correct  response_time  fixation_start  stimulus_start  iti_start  pd_parser_sample trial_type
2    eight           False    False            NaN       4719.3245          1.0951     2.0989          -30761.0    written
9        4           False    False            NaN       4751.0680          1.0980     2.1044             968.0       dots
10       3           False    False            NaN       4755.5982          1.0944     2.0967            5509.0     arabic
11       5           False    False            NaN       4760.1166          1.0949     2.1067           10010.0     spoken
13       8           False    False            NaN       4769.1797          1.0972     2.1081           19080.0     spoken
14    nine           False    False            NaN       4773.7114          1.0948     2.0995           23625.0    written
15       3           False    False            NaN       4778.2319          1.0982     2.1039           28137.0       dots
16       3           False    False            NaN       4782.7597          1.0944     2.1062           32654.0     spoken
17       4           False    False            NaN       4787.2902          1.0972     2.1031           37183.0       dots
18       2            True    False          3.026       4791.8189          1.0941     4.6697           41710.0      beeps
20       7           False    False            NaN       4803.4418          1.0979     2.1092           53354.0     spoken
21       7           Fal
<StringArray>
['eight',     '4',     '3',     '5',     '8',  'nine',     '2',     '7',
     '1',  'four',     '9',     '6', 'three',   'two', 'seven',  'five',
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "more than half\|half of" claims/rockhill-2024.yaml | head; grep -n "def share" -A8 entries/rockhill-2024/claim_tests.py; grep -n "def s_dots" -A14 entries/rockhill-2024/claim_tests.py
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/rockhill-2024/reproduce_rockhill_2024.ipynb'
raw=open(P).read(); nb=json.loads(raw)
dump=lambda n: json.dumps(n,indent=1,ensure_ascii=False)+"\n"
assert dump(nb)==raw, "round trip"
def sub(i,*pairs):
    s=''.join(nb['cells'][i]['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    nb['cells'][i]['source']=s.splitlines(True)
sub(7,('for s, contact in (("73", "LHG3")','''print("first FixationOnset in events.tsv (s):", {s: round(float(ns.tables(s)["events"].query("trial_type == 'FixationOnset'").onset.iloc[0]), 3) for s in ns.SUBJECTS})
for s, contact in (("73", "LHG3")'''))
sub(6,("In the events files the first fixation is at 5.0 s for every participant but sub-84.","In the events files the first fixation is at 5.0 s for every participant but sub-84 (first line below)."))
sub(8,("pulse begins. In sub-82","pulse begins (below, sub-79, whose trace is saturated around the mark except for the brief dip just before it, and sub-92, whose trace is not). In sub-82"),
      ("so every event of those participants is about 1.1 s late.","so every event of those participants is about 1.1 s late (below, sub-84)."))
sub(9,('for s in ("79", "84"):','for s in ("79", "92", "84"):'),
      ('(-1.4, -1.2, -1.0, -0.6, -0.1, 0.1, 0.6, 1.0, 1.2, 1.4)})','(-1.4, -1.2, -1.0, -0.6, -0.1, -0.03, 0.0, 0.03, 0.1, 0.6, 1.0, 1.2, 1.4)})'))
sub(10,("The sound durations added to the auditory events went to the wrong trials too.","The sound starts and durations added to the auditory events went to the wrong trials too: they follow the row of the same rank (last lines below)."))
nb['cells'][11]['source']=(''.join(nb['cells'][11]['source'])+'''
cue, start = (t["events"].query("trial_type == @k").onset.values for k in ("Cue", "Cue Start"))
has = np.array([((start > f) & (start <= c)).any() for f, c in zip(fix, cue)])       # events filed with the start of a sound
sound, response = row.trial_type.isin(["spoken", "beeps"]).values, row.response_trial.values.astype(bool)
print("events filed with the start of a sound:", has.sum(), "; the row of the same rank is a sound:", (has & sound).sum(), "; the next row is:", (has[:-1] & sound[1:]).sum())
print("rows whose response_trial flag changes when paired by the photodiode sample:", (response[1:] != response[:-1]).sum(), "of", len(kind) - 1)''').splitlines(True)
sub(13,('gap, iti = [], []','gap, catch_gap, iti = [], [], []'),
 ('''    ev, tr = t["events"], ns.trials(s, t, as_filed=True)
    ok = ~tr["catch"].values
    if s != "84":
        gap += list((tr.onset - tr.fixation)[ok])
        off = ev[ev.trial_type == "ISI Onset"].onset.values
        iti += list((tr.fixation.values[1:] - off[:-1])[ok[1:] & ok[:-1]])
''','''    ev, tr = t["events"], ns.trials(s, t)          # times as filed; the rows of sub-84 paired as shown above
    ok = ~tr["catch"].values
    gap += list((tr.onset - tr.fixation)[ok])
    catch_gap += list((tr.onset - tr.fixation)[~ok])
    off = ev[ev.trial_type == "ISI Onset"].onset.values[:len(tr) - 1]
    iti += list((tr.fixation.values[1:] - off)[ok[1:] & ok[:-1]])
'''),
 ('print("fixation to stimulus, s, percentiles 0, 5, 50, 95, 100:", np.percentile(gap, [0, 5, 50, 95, 100]).round(3), "(paper: uniform, 0.5 to 1.5)")',
  '''print("all 13 participants, trials:", len(gap), "and", len(catch_gap), "catch trials")
print("fixation to stimulus, s, percentiles 0, 5, 50, 95, 100:", np.percentile(gap, [0, 5, 50, 95, 100]).round(3), "(paper: uniform, 0.5 to 1.5)")
print("the same in catch trials, to the event named Cue:", np.percentile(catch_gap, [0, 5, 50, 95, 100]).round(3))'''))
sub(71,("only pooled values with the unrepeated window drop one (right inferior temporal).","only pooled values with the unrepeated window drop one (right inferior temporal). Without sub-91 the result would be partial (section 4)."))
sub(74,("give not reproduced, as does the unrepeated window.","give not reproduced, as does the unrepeated window. Leaving out sub-72, whose contact is the superior parietal one, gives not reproduced too (section 4)."))
sub(76,("with the cut on the image (M11 c).","with the cut on the image (M11 c), and without sub-72 or without sub-91 (section 4)."))
sub(80,("""That depends on the lobe: with postcentral cortex counted as parietal the right parietal lobe is first (0.762)
and the result of this comparison is partial too, under both windows.""","""That depends on the lobe, and then on the seed: with postcentral cortex counted as parietal the right parietal lobe is first under the claim's own seed (0.762) and the second and fourth, and the result of this comparison is partial.
In the third and fifth seeds the left lobe stays first and it is reproduced. With the unrepeated window, run under the claim's own seed only, the right lobe is first too (0.774 against 0.768)."""))
sub(83,('''print("  with postcentral:", ct._short(both(res, View(postcentral=True))[1]))''','''for k in range(5):
    o, i = both(res, View(seed=k, postcentral=True))
    print(f"  with postcentral, seed {k}: {o}", ct._short(i))'''))
sub(84,("Both reverse when postcentral cortex is counted as parietal (0.762 against 0.759, and 0.583 against 0.573), and the claim would then fail.",
 "Both reverse when postcentral cortex is counted as parietal (0.762 against 0.759, and 0.583 against 0.573), and the claim would then fail. Among significant contacts that reversal depends on the seed: in the third and fifth the right side stays lower (0.761 against 0.763, and 0.753 against 0.761)."))
nb['cells'][88]['source']=(''.join(nb['cells'][88]['source'])+'''
print("By contact, with the claims file's rule (a band decreases when more than half of its significant points are negative):")
for i in ct.top_three(res, View(), "dots", ct.t_dots)[1]["idx"]:
    n, up = zip(*(ct.share(*res.points(i, "dots", View()), b) for b in ("alpha", "beta", "high-frequency broadband")))
    print(f"  {res.name[i]}: alpha decreases {n[0] > 0 and up[0] < 0.5} ({n[0]} points), beta decreases {n[1] > 0 and up[1] < 0.5} ({n[1]}), high-frequency broadband increases {n[2] > 0 and up[2] > 0.5} ({n[2]})")''').splitlines(True)
sub(89,("No single contact shows all three.","One of the three contacts, LOLES2 of sub-92, shows all three by the claims file's rule, though its beta part rests on 24 points, 38% of them positive. LPLS1 has no significant alpha point and LTPO2 no high-frequency one."))
sub(108,("""The fractions of contacts for beeps and spoken numbers (28.3% and 40.4%) are
then much closer to the paper's (30.4% and 37.5%) than from the end of the sound (11.2% and 33.0%).""","""The fraction of contacts for beeps is
then much closer to the paper's (28.3%, against 11.2% from the end of the sound; paper 30.4%). For spoken numbers the gain is modest (40.4% against 33.0%; paper 37.5%)."""))
sub(109,("With it the comparison of the right and left parietal lobes for dots reverses.","With it the comparison of the right and left parietal lobes for dots reverses under the claims' own seeds; among significant contacts it does so in three of the five seeds."),
 ("It fits the paper's counts better and would","It fits the paper's counts better, for beeps above all, and would"),
 ("in almost every trial; the paper","in almost every trial, catch trials aside; the paper"))
open(P,'w').write(dump(nb))
E
python $TMPDIR/edit.py && git diff --stat
```

```
128:# A band is said to "increase" ("decrease") in a contact when more than half of its significant points
258:    least one of them and together hold more than half; partially reproduced when only one of these
324:    beta (4 to 20 Hz) each have significant points, more than half of them positive, and (iii) more
325:    than half of the positive points of the two bands lie before 0 s. Reproduced when all three
499:    significant 70 to 150 Hz points exist, more than half are positive, and the mean map value there
279:def share(sig, pos, band):
280-    """Significant points of a band and the share of them that are positive."""
281-    m = sig[BANDS[band]]
282-    return int(m.sum()), (pos[BANDS[band]][m].mean() if m.any() else np.nan)
283-
284-
285-class Points(tuple):
286-    """The (significant, positive) masks of one contact, with the measures the tests take from them kept, as a contact
287-    occurs in many of the choices among tied contacts."""
--
295:    def share(self, band):
296-        return self.keep(band, lambda: share(*self, band))
297-
298-
299-def over_sets(res, v, fmt, test, prefer=None):
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; R=
python - <<E
import json
nb=json.load(open('$R/entries/rockhill-2024/reproduce_rockhill_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        s=''.join(c['source']); compile(s,str(i),'exec')
        if i in(7,9,11,13): open(f'c{i}.py','w').write("import sys; sys.path.insert(0,'$R/entries/rockhill-2024')\n"+s)
E
for i in 7 9 11 13; do v/bin/python c$i.py > o$i.txt 2>&1 & done
cat > mock.py <<E
import sys; sys.path.insert(0,'$R/entries/rockhill-2024')
import claim_tests as ct, numpy as np
class R:
    name={1:"X"}
    def points(s,i,f,v): r=np.random.default_rng(0); return ct.Points((r.random((51,501))>.9, r.random((51,501))>.6))
res=R()
for i in (1,):
    n, up = zip(*(ct.share(*res.points(i, "dots", ct.View()), b) for b in ("alpha", "beta", "high-frequency broadband")))
    print(n,up, n[0]>0 and up[0]<.5)
E
v/bin/python mock.py; time wait; for i in 7 9 11 13; do echo "== $i"; cat o$i.txt; done; date -u
```

```
(296, 513, 443) (np.float64(0.3885135135135135), np.float64(0.38596491228070173), np.float64(0.3905191873589165)) True

real	0m13.974s
user	0m28.098s
sys	0m10.792s
== 7
first FixationOnset in events.tsv (s): {'72': 5.0, '73': 5.0, '78': 5.0, '79': 5.0, '80': 5.0, '82': 5.0, '83': 5.0, '84': 0.968, '85': 5.0, '86': 5.0, '90': 5.0, '91': 5.0, '92': 4.999}
sub-73: photodiode step at the fixation times as filed 0.7, shifted by 10.24 s 111.7 (channel EKG+RES4)
   LHG3 (Heschl's gyrus), auditory minus visual high-gamma power, as filed: peak t 1.5 at +0.64 s
   LHG3 (Heschl's gyrus), auditory minus visual high-gamma power, shifted: peak t 7.9 at +0.27 s
sub-92: photodiode step at the fixation times as filed 2.6, shifted by 68.03 s 19.8 (channel EKG+Res3)
   shift from pd_parser_sample in the behaviour table: 68.018 s
   LPH9 (Heschl's gyrus), auditory minus visual high-gamma power, as filed: peak t 1.3 at -0.94 s
   LPH9 (Heschl's gyrus), auditory minus visual high-gamma power, shifted: peak t 9.2 at +0.22 s
== 9
sub-79, median photodiode (EKG+RES6) at times from the marked FixationOnset: {-1.4: 32767, -1.2: 32767, -1.0: 32767, -0.6: 32767, -0.1: 32767, -0.03: 4857, 0.0: 32767, 0.03: 32767, 0.1: 32767, 0.6: 12165, 1.0: 658, 1.2: -32768, 1.4: -26053}
   step 1.1 s before the mark 0.02, 1.1 s after 1.04 (share of the step at the mark, opposite sign); mark is the end of the pulse: False
sub-92, median photodiode (EKG+Res3) at times from the marked FixationOnset: {-1.4: 4677, -1.2: 4604, -1.0: 4418, -0.6: 4415, -0.1: 4341, -0.03: 3471, 0.0: 2026, 0.03: -1514, 0.1: 609, 0.6: 2892, 1.0: 3917, 1.2: 7982, 1.4: 7284}
   step 1.1 s before the mark -0.00, 1.1 s after 0.88 (share of the step at the mark, opposite sign); mark is the end of the pulse: False
sub-84, median photodiode (EKG+Res4) at times from the marked FixationOnset: {-1.4: -3965, -1.2: -4488, -1.0: 28041, -0.6: 13242, -0.1: 1440, -0.03: 210, 0.0: -26056, 0.03: -32768, 0.1: -32768, 0.6: -4814, 1.0: 4351, 1.2: 2657, 1.4: 
[... 31 more lines not kept]
```

**Agent**

The changed data cells work and support the revised wording. While the full run is still ahead, I'll update the record first so the check can catch any problem before the long execution.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/rockhill-2024-01.yaml'; raw=open(P).read(); d=yaml.safe_load(raw)
def dump(d,w): return yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
w=next((w for w in range(80,130) if dump(d,w)==raw),None); print("width",w)
assert w
O={o['claim']:o for o in d['outcomes']}
def sub(c,a,b,f='notes'):
    s=O[c][f]; assert s.count(a)==1,(c,a); O[c][f]=s.replace(a,b)
sub('fig8b-dots-spectral-features',"No single contact shows all three.","One contact, sub-92 LOLES2, shows all three by the claims file's rule, its beta part on 24 points only, 38% of them positive. sub-72 LPLS1 has no significant alpha point and sub-83 LTPO2 no high-frequency one.")
sub('fig6b-spoken-spectral-features',"by 855 of 3,710 choices.","by 4,902 of 11,480 choices.")
sub('fig8b-dots-top-three-contacts',"0.934 to 0.957","0.934 to 0.971")
sub('fig6a-putamen-similar-to-superior-temporal',"0.922 and 0.932","0.922 and 0.931")
sub('fig8a-dots-left-parietal-best',"With postcentral cortex the right parietal lobe is first (0.762) and this form gives partially reproduced, under both windows.","With postcentral cortex the right parietal lobe is first (0.762) under the claim's own seed and the second and fourth, and this form gives partially reproduced; in the third and fifth seeds the left lobe stays first and it gives reproduced. With M5 (b), run under the claim's own seed only, the right lobe is first too (0.774 against 0.768).")
sub('fig8a-dots-right-parietal-lower',"0.583 against 0.573), not reproduced.","0.583 against 0.573), not reproduced. Among significant contacts the right side then stays lower in the third and fifth seeds (0.761 against 0.763, 0.753 against 0.761).")
sub('fig7a-arabic-regions',"partially reproduced. Open","partially reproduced. Without sub-91 the outcome would be partially reproduced. Open")
sub('fig7b-arabic-top-three-contacts',"M5 (b) gives not reproduced.","M5 (b) gives not reproduced. Without sub-72 the outcome would be not reproduced.")
sub('fig7b-arabic-spectral-features',"M5 (b) and M11 (c) give partially reproduced too.","M5 (b) and M11 (c) give partially reproduced too. Without sub-72 or without sub-91 the outcome would be partially reproduced.")
F=d['findings']
def fs(n,a,b):
    s=F[n-1]['statement']; assert s.count(a)==1,(n,a); F[n-1]['statement']=s.replace(a,b)
fs(1,"The first fixation is at about 5.0 s in each of these files,","The first fixation is at 5.0 s in each of these files (the cell prints it for all 13),")
fs(2,"The cell shows one participant of each kind, sub-79 and sub-84;","The cell shows sub-79 and sub-92, where the mark is the start, and sub-84, where it is the end;")
fs(3,"so sounds, formats and responses are given to the wrong trials.","so formats, sounds and responses are given to the wrong trials. 71 events are filed with the start of a sound, all by the row of the same rank, and for 29 of them the row they belong to is a sound.")
fs(6,"The stimulus follows the fixation by 1.09 to 1.12 s in every trial, where","The stimulus follows the fixation by 1.09 to 1.12 s in all 2,116 trials that are not catch trials, in all 13 participants, where")
fs(14,"With it, right parietal contacts are no longer less accurate than left ones, and the right parietal lobe, not the left, has the highest pooled accuracy for dots.","With it, significant right parietal contacts are no longer less accurate than left ones, and the right parietal lobe, not the left, has the highest pooled accuracy for dots, under the claims' own seed and two of the four others.")
A="I agree with all 28 outcomes."
B=A+" All 17 `assumed: true` outcomes state their assumption, and each assumption is reasonable."
M5=' M5 (a), mirrored inter-trial window: "Reasonable. The claims file prefers it, and (b) overlaps the previous stimulus window after 602 of 707 sounds (cell 19). It changes six outcomes."'
M11=' M11 (a), one-sample cluster test: "Reasonable from the Methods. The record says that the only script is an older one and that the final code uses (c). It changes six outcomes."'
M8=' M8 (a), best label of an area: "Reasonable, as the maps colour single parcels. Its bias towards large areas is stated."'
M9=' M9 (a), lowest of four accuracies: "Reasonable."'
LO=' Cell 108: the onset fractions for beeps and spoken numbers are "much closer" to the paper\'s. True for beeps (28.3% against 11.2%; paper 30.4%). For spoken numbers the gain is modest (40.4% against 33.0%; paper 37.5%).'
NC="No change."
S={
'fig3-significant-contact-counts':(A+LO,"No change of outcome. Section 4 and the summary of the notebook now say that the gain is large for beeps and modest for spoken numbers."),
'results-all-four-formats-74':(B+M5,NC),
'fig4a-left-parietal-lingual-highest':(B+M9,NC),
'fig4a-parietal-bilateral-left-inferior':(B+M5+M9,NC),
'fig5a-6a-left-putamen-best-subcortical':(B+M5,NC),
'fig6a-putamen-similar-to-superior-temporal':(A+' The note says "0.763 against 0.922 and 0.932." Cell 53 prints 0.93145, which is 0.931.',"No change of outcome. The note now says 0.931."),
'fig5b-beeps-spectral-features':(B+M11,NC),
'fig6b-spoken-spectral-features':(B+M11+' The note says "It is reproduced too, by 855 of 3,710 choices." Cell 66 prints 4,902 of 11,480. 3,710 is printed nowhere. It looks like a leftover from the incomplete list of tied choices, which was corrected for fig6b-spoken-top-three-contacts only.',"No change of outcome. The note now gives 4,902 of 11,480 choices. The old count was such a leftover."),
'fig7a-arabic-regions':(B+M8+" The note omits single-participant effects that other notes give (cell 106). Without sub-91, fig7a becomes partial.","No change of outcome. The note and the conclusion now say it."),
'fig7b-arabic-top-three-contacts':("Now partially reproduced: agree. Lateral occipital, fusiform and superior parietal contacts cover two of the three areas (cell 73). It is weak: seeds 1 and 2, M5 (b), and leaving out sub-72 all give not reproduced. The note omits the single-participant effect: without sub-72, the best contacts become not reproduced.","No change of outcome. The note and the conclusion now give the result without sub-72."),
'fig7b-arabic-spectral-features':("Reproduced: agree, given the rule that the claim's own seed decides. I gave partial in round 1. Seeds 0 and 3 now meet the full criterion; the other three seeds, M5 (b) and M11 (c) give partial (cell 75). `docs/protocol.md` was not supplied, so I take the seed rule from the author's response. The note omits single-participant effects: without sub-72 or sub-91, the spectral features become partial.","No change of outcome. The disagreement of round 1 is settled. The seed rule is in docs/protocol.md, Author, step 3 (\"The outcome is the one under the claim's own seed\"). The note and the conclusion now give the results without sub-72 and without sub-91."),
'fig8a-dots-left-parietal-best':(B+' On cell 80, the note and finding 14, with postcentral cortex "the right parietal lobe is first (0.762)": this holds for the claim\'s own seed. In seeds 2 and 4 the left lobe stays first and the form gives reproduced (cell 79). The lobe comparison with postcentral cortex should say that it depends on the seed.',"No change of outcome. The conclusion, the note and finding 14 now say in which seeds each lobe is first."),
'fig8a-dots-frontal-robust':(B+M8,NC),
'fig8a-dots-right-parietal-lower':(B+' Parietal lobe without postcentral cortex: "Reasonable, but it alone decides fig8a-dots-right-parietal-lower. The record says so."',"No change of outcome. The point on seeds raised for fig8a-dots-left-parietal-best bears on this claim too, so the notebook now prints the comparison with postcentral cortex under all five seeds, and the conclusion and the note give it."),
'fig8b-dots-top-three-contacts':(B+M5+' The note says "The third is 0.934 to 0.957 over the five seeds." Cell 86 gives 0.971 for seed 1, so the range is 0.934 to 0.971.',"No change of outcome. The range in the note is corrected."),
'fig8b-dots-spectral-features':(B+M11+' Cell 89 and the note say "No single contact shows all three." Cell 88 prints LOLES2 with alpha 465/0.00, beta 24/0.38 and high-frequency 950/1.00. By the claims file\'s rule (more than half negative is a decrease), LOLES2 shows all three. Its beta part rests on 24 points. The false sentence in cell 89 is the only error inside a "Result" conclusion.',"No change of outcome. The sentence is corrected in the conclusion and the note, and the notebook now prints for each of the three contacts which parts it shows."),
}
for c in ('fig9-theta-to-beta-well-represented','fig9-auditory-high-frequency-increases','fig9-high-frequency-highest-accuracy'): S[c]=(B+M11,NC)
res=[]
for o in d['outcomes']:
    r,a=S.get(o['claim'],(B if o.get('assumed') else A,NC))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=r,response=a))
d['verifications'].append(dict(date='DATE',kind='agent',by=d['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebook after the first revision, with its conclusions and summary, the README, the attempt record and the claims file, against the paper's text. The verifier checked the conclusions, the summary, the README and the notes against the printed outputs and found nine points to correct, none of which changes an outcome; all are corrected. It found no misreading in the claims file that changes a criterion, so no question was added, and it calls no assumption unreasonable. It corrected its round-1 report, whose opening sentence gave other totals than its own table; this record carries the table's outcomes. It did not have docs/protocol.md, the questions file or the published figures, so it could not check the statements about what the reader answered. Points under no claim, the scope of findings 1 and 6 (the first fixation of each file, and which trials the 1.1 s covers), are answered with new outputs in the cells of those findings. No outcome changed in this round and none is proposed for change. Cell numbers in its reasons are those of the notebook it was given, whose numbering has not changed. Its report is transcripts/rockhill-2024/verifier-2-report.md.",
 results=res,
 findings=[
 dict(finding=1,agrees=True,reason="Shown, `critical` is right. Cell 7 shows sub-73 (10.24 s) and sub-92 (68.03 s). At the filed times the photodiode step and the auditory response are absent; after the shift both appear. Cell 16 gives the other participants, shifts of 10.2 to 487.6 s in 11 of 12, and agreement with the behaviour table's samples in sub-85, 86, 90, 91 and 92. Cell 24 gives the 1.2% to 4.4% against 8.9% to 33.0%. The 5.0 s first fixation is not printed. The cropped-copy origin is an inference, and is worded as one.",response="The finding's cell now prints the first fixation of every file. It is at 5.0 s in all but sub-84 (0.968 s)."),
 dict(finding=2,agrees=True,reason="Shown, `critical` is right. Cell 9 shows one participant of each kind. In sub-84 the opposite step comes 1.1 s before the mark (0.86); in sub-79 it comes 1.1 s after (1.04). For sub-79 the printed trace is saturated on both sides of the mark, so only the step ratio shows it. Cell 16 supports all seven, whose auditory response peaks at -0.84 to -0.91 s with the clock correction only and at +0.15 to +0.26 s after both corrections. It also supports sub-72 and 73.",response="The cell now also prints the trace within 30 ms of the mark, where that of sub-79 dips, and adds sub-92, whose trace is not saturated."),
 dict(finding=3,agrees=True,reason="Shown, `critical` is acceptable. Cell 11 prints 0 of 175 events matching the row of the same rank, 174 matching the next row, and 137 of 174 rows changing format. That sounds and responses are misassigned too follows from the pairing; it is not printed. This is the least clear of the three ratings, because the behaviour table's `pd_parser_sample` column reveals the error and allows the repair. I would keep `critical`, as the two tables have equal counts (175 and 175), nothing flags the shift, and pairing them in order silently gives most trials the wrong format.",response="Rating kept. The cell now prints that all 71 events filed with the start of a sound follow the row of the same rank, that the row they belong to is a sound for 29 of them, and that the flag of a catch trial changes in 34 of 174 rows."),
 ]))
d['verifications'][-1]['date']=d['verifications'][0]['date']
open(P,'w').write(dump(d,w))
E
cp attempts/rockhill-2024-01.yaml $TMPDIR/rec0.yaml; python $TMPDIR/rec.py && python tools/entry.py check entries/rockhill-2024; grep -n "3,\?710\|0\.932\|—\|\brather\b" attempts/rockhill-2024-01.yaml entries/rockhill-2024/{README.md,*.py,*.ipynb}
```

```
width 100
0 error(s)
attempts/rockhill-2024-01.yaml:1141:    reason: I agree with all 28 outcomes. The note says "0.763 against 0.922 and 0.932." Cell 53 prints
attempts/rockhill-2024-01.yaml:1173:      outcomes." The note says "It is reproduced too, by 855 of 3,710 choices." Cell 66 prints 4,902 of
attempts/rockhill-2024-01.yaml:1174:      11,480. 3,710 is printed nowhere. It looks like a leftover from the incomplete list of tied choices,
```

**Agent**

The record passes the check. Next is the full re-run the protocol requires. The notebook already uses all four CPUs, so splitting it further would only overload the machine. I'll do it once.

**Agent calls Bash**

```bash
date -u; cp executed/rockhill-2024/reproduce_rockhill_2024.ipynb $TMPDIR/old.ipynb; python tools/entry.py all entries/rockhill-2024; date -u
```

```
Wed Dec 30 12:01:09 UTC 2026
Installed kernelspec registry-rockhill-2024 in executed/rockhill-2024/.venv/share/jupyter/kernels/registry-rockhill-2024
0 error(s)
pass  reproduce_rockhill_2024.ipynb  (2687 s)
Wed Dec 30 12:46:15 UTC 2026
```

**Agent**

The run passed in 45 minutes. I'll diff its outputs against the previous run to see whether any number moved.

**Agent calls Bash**

```bash
N=executed/rockhill-2024/reproduce_rockhill_2024.ipynb
cat > $TMPDIR/out.py <<'E'
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']):
    t=''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
    for l in t.splitlines():
        if l.strip(): print(f"[{i}] {l}")
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print('ERROR',i)
E
python $TMPDIR/out.py $TMPDIR/old.ipynb > $TMPDIR/o1; python $TMPDIR/out.py $N > $TMPDIR/o2; diff $TMPDIR/o1 $TMPDIR/o2 | cut -c1-700
python - <<'E'
import json,yaml
t=[l for l in open(__import__('os').environ['TMPDIR']+'/o2') if l.startswith('[110]')]
d=yaml.safe_load(open('attempts/rockhill-2024-01.yaml')); o={x['claim']:x for x in d['outcomes']}
n=0
for l in t[1:]:
    p=l.split()[1:]
    assert o[p[0]]['outcome']==p[1] and bool(o[p[0]].get('seed_sensitive'))==(p[3]=='True'),l; n+=1
print(n,'outcomes and seed flags match')
E
git status --short
```

```
60a61
> [7] first FixationOnset in events.tsv (s): {'72': 5.0, '73': 5.0, '78': 5.0, '79': 5.0, '80': 5.0, '82': 5.0, '83': 5.0, '84': 0.968, '85': 5.0, '86': 5.0, '90': 5.0, '91': 5.0, '92': 4.999}
68c69
< [9] sub-79, median photodiode (EKG+RES6) at times from the marked FixationOnset: {-1.4: 32767, -1.2: 32767, -1.0: 32767, -0.6: 32767, -0.1: 32767, 0.1: 32767, 0.6: 12165, 1.0: 658, 1.2: -32768, 1.4: -26053}
---
> [9] sub-79, median photodiode (EKG+RES6) at times from the marked FixationOnset: {-1.4: 32767, -1.2: 32767, -1.0: 32767, -0.6: 32767, -0.1: 32767, -0.03: 4857, 0.0: 32767, 0.03: 32767, 0.1: 32767, 0.6: 12165, 1.0: 658, 1.2: -32768, 1.4: -26053}
70c71,73
< [9] sub-84, median photodiode (EKG+Res4) at times from the marked FixationOnset: {-1.4: -3965, -1.2: -4488, -1.0: 28041, -0.6: 13242, -0.1: 1440, 0.1: -32768, 0.6: -4814, 1.0: 4351, 1.2: 2657, 1.4: 1663}
---
> [9] sub-92, median photodiode (EKG+Res3) at times from the marked FixationOnset: {-1.4: 4677, -1.2: 4604, -1.0: 4418, -0.6: 4415, -0.1: 4341, -0.03: 3471, 0.0: 2026, 0.03: -1514, 0.1: 609, 0.6: 2892, 1.0: 3917, 1.2: 7982, 1.4: 7284}
> [9]    step 1.1 s before the mark -0.00, 1.1 s after 0.88 (share of the step at the mark, opposite sign); mark is the end of the pulse: False
> [9] sub-84, median photodiode (EKG+Res4) at times from the marked FixationOnset: {-1.4: -3965, -1.2: -4488, -1.0: 28041, -0.6: 13242, -0.1: 1440, -0.03: 210, 0.0: -26056, 0.03: -32768, 0.1: -32768, 0.6: -4814, 1.0: 4351, 1.2: 2657, 1.4: 1663}
76a80,81
> [11] events filed with the start of a sound: 71 ; the row of the same rank is a sound: 71 ; the next row is: 29
> [11] rows whose response_trial flag changes when paired by the photodiode sample: 34 of 174
90,95c95,102
< [13] fixation to stimulus, s, percentiles 0, 5, 50, 95, 100: [1.093 1.094 1.1   1.11  1.121] (paper: uniform, 0.5 to 1.5)
< [13] end of stimulus to next fixation, s, percentiles 5, 25, 50, 75, 90: [2.412 2.423 2.429 2.44  2.454] (paper: uniform, 1.5 to 3.5)
< 
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
lscpu | grep -E "Model name|Flags" | cut -c1-90; sed -n 395,739p entries/rockhill-2024/numbers_seeg.py; ls -la scripts .idea | head; git status --short --ignored | head -30
```

```
Model name:                              AMD EPYC 9V74 80-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr 

def spectrograms(x, xf, tables_, want=(ALL,), step=DECIM):
    """Normalised spectrograms (float32, trials x 51 x time) for each table of kept trials, a dict per table.
    stim: -1 to 1 s around `cue`; stim_onset: around stimulus onset; iti_a: M5 reading (a); iti_b: M5 reading (b);
    stim_code, iti_code: the final code's windows."""
    plan = []
    for tr, w in zip(tables_, want):
        fix, cue, on = tr.fixation.values, tr.cue.values, tr.onset.values
        base = index(fix, -510, -10, step)
        n = base.shape[1]
        ix = {"stim": index(cue, -1000, 1000, step), "stim_onset": index(on, -1000, 1000, step),
              "iti_a": base[:, mirror(n, 4)[:2000 // step + 1]], "iti_b": index(fix, -2010, -10, step)[:, -(2000 // step + 1):],
              "stim_code": index(cue, -250, 750, step), "iti_code": base[:, mirror(n, 2)[:1000 // step + 1]]}
        ix = {k: ix[k] for k in w}
        plan.append((index(fix, -2500, 2000, step), ix, {k: np.empty((len(fix), 51, v.shape[1]), "float32") for k, v in ix.items()}))
    for r, y in Spectrogram(x, xf, step).rows():
        for norm, ix, out in plan:
            z = y[norm]
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > det.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/rockhill-2024')
import numbers_seeg as ns, numpy as np
from threadpoolctl import threadpool_info
info,res=ns.participant("72",only=-7,processes=1)
np.save(sys.argv[1],np.stack([r["acc"] for r in res])); print(sys.argv[1],[ (i.get('internal_api'),i.get('architecture')) for i in threadpool_info()])
E
v/bin/python det.py a.npy & v/bin/python det.py b.npy & OPENBLAS_CORETYPE=Haswell v/bin/python det.py c.npy & time wait
v/bin/python - <<'E'
import numpy as np
a,b,c=(np.load(k+'.npy') for k in 'abc'); ok=~np.isnan(a)
print(a.shape,'accuracies',ok.sum(),'| repeat, same kernel: changed',(a!=b)[ok].sum(),'| other kernel: changed',(np.abs(a-c)>1e-12)[ok].sum(),'largest',np.abs(a-c)[ok].max(), '| crossing 0.675',((a>.675)!=(c>.675))[ok].sum())
E
```

```
c.npy [('openblas', 'Haswell'), ('openmp', None), ('openblas', 'Haswell')]
a.npy [('openblas', 'SkylakeX'), ('openblas', 'SkylakeX'), ('openmp', None)]
b.npy [('openmp', None), ('openblas', 'SkylakeX'), ('openblas', 'SkylakeX')]

real	1m35.968s
user	4m9.753s
sys	0m17.849s
(25, 5, 2, 5) accuracies 650 | repeat, same kernel: changed 0 | other kernel: changed 3 largest 0.01851851851851849 | crossing 0.675 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > det2.py <<'E'
import sys; sys.path.insert(0,'entries/rockhill-2024')
import numbers_seeg as ns, numpy as np, mne
def mine(i):
    s=ns._shared; x=s["x"][i]; tr=s["tr"]; xf=mne.filter.filter_data(x.astype(float),1000,.1,40,verbose=False).astype("float32")
    sp,=ns.spectrograms(x,xf,[tr],(("stim","iti_a"),)); ok=~tr["catch"].values; acc=[]
    for f,n in enumerate(ns.FORMATS):
        m=ok&(tr.format.values==n); G,y=ns.gram(sp["iti_a"][m],sp["stim"][m]); acc.append(ns.classify(G,y,50,ns._rng(ns.SEEDS[0],s["sub"],i,f)))
    return dict(name=s["names"][i],acc=acc)
ns._contact=mine
info,res=ns.participant(sys.argv[1],processes=2)
a=np.array([r["acc"] for r in res]); print(sys.argv[1:], dict(zip(ns.FORMATS,(100*(a>ns.THRESH).mean(0)).round(1))))
E
(OPENBLAS_CORETYPE=Haswell v/bin/python det2.py 72 Haswell & OPENBLAS_CORETYPE=Haswell v/bin/python det2.py 90 Haswell & time wait)
echo "verified run / new run:"; grep -hE "^\[24\] (72|90) " o1 o2; date -u
```

```
['72', 'Haswell'] {'arabic': np.float64(10.9), 'dots': np.float64(14.4), 'spoken': np.float64(21.8), 'beeps': np.float64(9.2)}
['90', 'Haswell'] {'arabic': np.float64(3.9), 'dots': np.float64(0.4), 'spoken': np.float64(9.1), 'beeps': np.float64(1.7)}

real	2m3.906s
user	5m57.418s
sys	0m25.638s
verified run / new run:
[24] 72    10.9  14.4    21.8    9.8       174
[24] 90     3.9   0.4     9.1    1.7       230
[24] 72    10.9  14.9    21.8    9.2       174
[24] 90     4.3   0.4     9.1    1.7       230
Wed Dec 30 12:50:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -c "
import numpy as np; from numpy._core._multiarray_umath import __cpu_features__ as f, __cpu_dispatch__ as d; print([k for k in d if f.get(k)])"
sed -i 's/todo_only=None//; s/processes=2)/processes=2)/' det2.py
sed 's/for f,n in enumerate(ns.FORMATS):/for f,n in enumerate(ns.FORMATS):\n        if n not in ("dots","beeps"): acc.append(0); continue/' det2.py > det3.py
F=$(v/bin/python -c "
from numpy._core._multiarray_umath import __cpu_features__ as f, __cpu_dispatch__ as d; print(' '.join(k for k in d if f.get(k) and ('512' in k or k=='X86_V4')))"); echo "disable: $F"
(OPENBLAS_CORETYPE=Zen v/bin/python det3.py 72 Zen & OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="$F" v/bin/python det3.py 72 Haswell noAVX512 & time wait) 2>&1
```

```
['X86_V3', 'X86_V4', 'AVX512_ICL']
disable: X86_V4 AVX512_ICL
['72', 'Zen'] {'arabic': np.float64(0.0), 'dots': np.float64(14.4), 'spoken': np.float64(0.0), 'beeps': np.float64(9.2)}
['72', 'Haswell', 'noAVX512'] {'arabic': np.float64(0.0), 'dots': np.float64(14.4), 'spoken': np.float64(0.0), 'beeps': np.float64(9.2)}

real	1m33.717s
user	5m5.967s
sys	0m18.639s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
import json,re
nb=json.load(open('entries/rockhill-2024/reproduce_rockhill_2024.ipynb'))
pat=r'\b(336|213|270|493|920|972|40\.4%|4\.4%|67|0\.725|0\.96|0\.028|sub-78|1,086|182|518|0\.738|0\.739|0\.741|0\.931|0\.721|0\.720|fifth of|seven)\b'
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    for m in re.finditer(pat,s): print(i,c['cell_type'],m.group(),'|',s[max(0,m.start()-70):m.end()+50].replace('\n',' '))
print(''.join(nb['cells'][82]['source']))
E
python - <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/rockhill-2024-01.yaml'))
pat=r'\b(336|213|270|493|404|920|433|972|681|40\.4%|4\.4%|67|58|323|313|678|242|0\.725|0\.96|0\.028|sub-78|1,086|182|518|0\.738|0\.739|0\.741|0\.922|0\.931|0\.721|0\.720|1\.0e|2\.9e-117|0\.6430|0\.747|788|0\.743|0\.7[0-9]{2}|p at)\b'
for o in d['outcomes']:
    for m in re.finditer(pat,o['notes']): print(o['claim'][:28],m.group(),'|',o['notes'][max(0,m.start()-60):m.end()+30])
for k,f in enumerate(d['findings'],1):
    for m in re.finditer(pat,f['statement']): print('F',k,m.group(),'|',f['statement'][max(0,m.start()-60):m.end()+30])
E
```

```
8 markdown seven | ### In seven participants the event called FixationOnset is th
8 markdown sub-78 | diode is lit from the fixation cross to the stimulus, about 1.1 s. In sub-78, 79 and 92 the marked fixation is where the pulse
26 markdown 336 | **Result: Not reproduced.** Under the adopted readings 336 contacts (14.0% of 2,403) classify Arabic numeral
26 markdown 213 | pted readings 336 contacts (14.0% of 2,403) classify Arabic numerals, 213 (8.9%) dots, 792 (33.0%) spoken numbers and 270 (
26 markdown 270 | sify Arabic numerals, 213 (8.9%) dots, 792 (33.0%) spoken numbers and 270 (11.2%) beeps, where the paper has 14.0%, 13.3%, 
32 markdown 67 | 22 in sub-83. With the unrepeated inter-trial window (M5 b) there are 67, which matches, so the outcome rests on the claim
38 markdown seven |  one ranks between second and last or has no significant contact. All seven left contacts are in sub-83 (section 4).
49 markdown 0.725 |  inferior parietal cortex (0.732) are above the median of all labels (0.725), under every reading. The parietal part is margi
80 markdown 0.725 | t parietal label (superior parietal, 0.852) is well above the median (0.725) but fifth of all labels, behind lateral occipita
80 markdown fifth of | label (superior parietal, 0.852) is well above the median (0.725) but fifth of all labels, behind lateral occipital, parahippoca
82 markdown 0.725 | tal lobes, each valued by its best label, are above the median label (0.725). This is easy to meet: as many labels drawn at r
82 markdown 0.720 | ility 0.99 or more. Pooled over their significant contacts (0.731 and 0.720 against a median of 0.721) only the left one is a
82 markdown 0.721 |  over their significant contacts (0.731 and 0.720 against a median of 0.721) only the left one is above it and the result is 
84 markdown 0.96 | against 0.575). The second difference is negligible (Mann-Whitney p = 0.96), so over all contacts the result is only the sig
94 markdown 0.028 | ed code draws Figure 9, it holds for 
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "^\[(24|28|31|37|43|48|70|79|81|83|92|100|106|107)\]" $TMPDIR/o2 | grep -E "seeds|0\.0|median|M8 \(b\)|M5 \(b\)|without sub|Mann|spoken|fig8a|network|frontal" | cut -c1-420 | sed -n 1,110p
```

```
233:[24]     spoken: 792
241:[24]   five seeds: not_reproduced, not_reproduced, not_reproduced, not_reproduced, not_reproduced
242:[24]   values under the five seeds (range, or one per seed):
245:[24]     spoken: 787 to 806
250:[24] seeds, contacts per format: [[337, 215, 792, 269], [334, 206, 787, 287], [320, 218, 791, 288], [320, 217, 800, 285], [325, 226, 806, 285]] ['arabic', 'dots', 'spoken', 'beeps']
252:[24]                             analysis      arabic        dots       spoken       beeps               match              outcome
255:[24]                               M5 (b) 491 (20.4%) 433 (18.0%)  919 (38.2%) 404 (16.8%)              spoken       not_reproduced
256:[24]                    sounds from onset 337 (14.0%)  215 (8.9%)  973 (40.5%) 681 (28.3%) arabic spoken beeps partially_reproduced
264:[24]     arabic  dots  spoken  beeps  contacts
285:[28]     spoken: mean 0.6429, t 52.8, p 0.0e+00
290:[28]   five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
291:[28]   values under the five seeds (range, or one per seed):
294:[28]     spoken: mean 0.6429, t 52.8, p 0.0e+00 | mean 0.6425, t 52.2, p 0.0e+00 | mean 0.6428, t 52.8, p 0.0e+00 | mean 0.6425, t 52.5, p 0.0e+00 | mean 0.6432, t 52.7, p 0.0e+00
295:[28]     beeps: mean 0.5591, t 29.3, p 7.1e-162 | mean 0.5601, t 29.3, p 3.8e-161 | mean 0.5604, t 30.0, p 5.4e-168 | mean 0.5596, t 29.6, p 3.8e-164 | mean 0.5602, t 29.7, p 3.1e-165
297:[28]     arabic   dots  spoken  beeps
312:[31]     fraction: 0.009
318:[31]   five seeds: not_reproduced, not_reproduced, not_reproduced, not_reproduced, not_reproduced
319:[31]   values under the five seeds (range, or one per seed):
321:[31]     fraction: 0.009 to 0.011
324:[31]   contacts under five seeds: [22, 23, 26, 24, 24] ; M5 (b): 66
[... 90 more lines not kept]
```

**Agent**

The stale numbers are all located. I'm applying them to the notebook, README and record, along with a plain statement of the machine dependence.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,yaml
P='entries/rockhill-2024/reproduce_rockhill_2024.ipynb'; nb=json.load(open(P))
def sub(i,*pairs):
    s=''.join(nb['cells'][i]['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    nb['cells'][i]['source']=s.splitlines(True)
sub(26,("336 contacts","337 contacts"),("213 (8.9%)","215 (8.9%)"),("270 (11.2%)","269 (11.2%)"),("40.4% of","40.5% of"),("1.2% to 4.4%","1.2% to 4.3%"))
sub(32,("there are 67, which matches,","there are 66 (2.7%), which matches as a fraction (within 10% of 2.9%),"))
sub(49,("(0.725)","(0.726)")); sub(80,("(0.725)","(0.722)")); sub(82,("(0.725)","(0.722)")); sub(84,("p = 0.96","p = 0.95")); sub(94,("0.028 against","0.029 against"))
sub(108,("40.4% against","40.5% against"),("sub-78, 79, 90 or 92 one each, and the other five none.","sub-79, 90 or 92 one each, and the other six none."))
s=''.join(nb['cells'][108]['source'])+"""

**Rounding.** On one machine a repeated run gives the same numbers. On another processor the linear-algebra library rounds differently, and a few trials that lie almost on the classifier's boundary change side. In a check not run here (25 contacts of sub-72, the library's code for two processor types), 3 of
650 accuracies changed, each by one trial or two. The run reviewed in round 2 of the verification was made before this one with the same analysis code, and its counts of significant contacts under the adopted readings differ from those above by at most two. All outcomes and all seed flags were the same. One comparison of this section was not: without
sub-78 the frontal lobes for dots were partially reproduced there and are reproduced here."""
nb['cells'][108]['source']=s.splitlines(True)
sub(109,("- Six outcomes change with the random folds","- Counts of significant contacts can differ by one or two between processors, through rounding (section 4). No outcome changed between the two runs compared.\n- Six outcomes change with the random folds"))
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
R='entries/rockhill-2024/README.md'; r=open(R).read(); a="  classification of every contact.\n"; assert r.count(a)==1
open(R,'w').write(r.replace(a,a+"  On another processor, counts of significant contacts can differ by one or two, through rounding.\n"))

A='attempts/rockhill-2024-01.yaml'; d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
def n(c,*pairs):
    for a,b in pairs:
        s=O[c]['notes']; assert s.count(a)==1,(c,a,s.count(a)); O[c]['notes']=s.replace(a,b)
f='fig3-significant-contact-counts'
O[f]['measured']=[337,269,792,215,2403]
n(f,("336 (14.0%)","337 (14.0%)"),("270 (11.2%)","269 (11.2%)"),("213 (8.9%)","215 (8.9%)"),("320 to 336","320 to 337"),("270 to 288","269 to 288"),("788 to 806","787 to 806"),("493, 404, 920 and 433","491, 404, 919 and 433"),("972 (40.4%)","973 (40.5%)"),("4.4% of contacts","4.3% of contacts"),("323, 313, 678","324, 313, 678"))
O[f]['deviations'].append("Rounding in the linear algebra depends on the processor, and a few trials lie almost on the classifier's boundary, so counts of significant contacts can differ by one or two between machines. The run reviewed in round 2 of the verification gave 336, 270, 792 and 213; no outcome differs between the two runs.")
n('fig3-accuracy-above-chance',("0.6430","0.6429"),("2.9e-117","2.3e-117"))
n('results-all-four-formats-74',("gives 67, which matches,","gives 66 (2.7%), which matches as a fraction,"))
n('fig4-frontoparietotemporal-network',("182, 101 and 518 of 1,086","183, 101 and 519 of 1,087"))
n('fig5a-beeps-temporal-parietal',("median label 0.725","median label 0.726"),("0.709 to 0.725","0.709 to 0.726"))
n('fig6a-putamen-similar-to-superior-temporal',("0.922 and 0.931","0.922 and 0.932"))
n('fig8a-dots-left-parietal-best',("median of 0.725","median of 0.722"),("with seven above","with six above"))
n('fig8a-dots-frontal-robust',("label of 0.725","label of 0.722"),("and 0.723 to 0.736","and 0.722 to 0.736"),("Without sub-78 the outcome would be partially reproduced.","Without sub-78 the outcome is the same in this run and was partially reproduced in the run reviewed in round 2, a difference of rounding between processors."))
n('fig8a-dots-right-parietal-lower',("p 0.96","p 0.95"),("0.753 against 0.761).","0.753 against 0.761), and over all contacts it does in the third to fifth (0.564 to 0.575 against 0.576 to 0.579), so the claim is then reproduced in the third and fifth seeds."))
n('fig9-theta-to-beta-well-represented',("0.028 against","0.029 against"))
F=d['findings']
for k,a,b in ((1,"1.2% to 4.4%","1.2% to 4.3%"),(7,"22 to 67","22 to 66"),(8,"792 and 270","792 and 269"),(8,"972 and 681","973 and 681")):
    s=F[k-1]['statement']; assert s.count(a)==1,(k,a); F[k-1]['statement']=s.replace(a,b)
v=d['verifications'][-1]; a="No outcome changed in this round"; assert v['reviewed'].count(a)==1
v['reviewed']=v['reviewed'].replace(a,"The re-run, on another machine, moved some numbers slightly through rounding (counts of significant contacts under the adopted readings by at most two), and the text follows the new outputs. "+a)
V={x['claim']:x for x in v['results']}
V['fig6a-putamen-similar-to-superior-temporal']['response']="No change of outcome. The verifier was right for the output it read. In the re-run the value is 0.9322, through rounding on another processor, so the note's 0.932 now matches the output and stays."
V['fig8a-dots-frontal-robust']['response']="No change of outcome. The note's result without sub-78 is revised, as it differs between the two runs."
open(A,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python $TMPDIR/edit2.py && grep "all_contacts" $TMPDIR/o2 | cut -c1-260 | head -7; grep -n "^\[24\] .*filed\|^\[107\] .*dots" $TMPDIR/o2 | head; python tools/entry.py check entries/rockhill-2024; date -u
```

```
[43]     share_of_all_contacts: 0.697
[43]     share_of_all_contacts: 0.697 to 0.697
[43]   sounds from onset: ['reproduced', {'frontal': 13, 'parietal': 10, 'temporal': 25, 'contacts': 58, 'share': 0.828, 'share_of_all_contacts': 0.697, 'participants': {'83': 25, '91': 10, '86': 8, '79': 7, '92': 3, '84': 2, '72': 1, '78': 1, '82': 1}}]
[43]     share_of_all_contacts: 0.697
[83]     all_contacts: {'left': 0.575, 'right': 0.572, 'n': [143, 75]}
[83]     all_contacts, left: 0.575 to 0.583
[83]     all_contacts, right: 0.551 to 0.572
260:[24]                             as filed   62 (2.6%)   36 (1.5%)   104 (4.3%)   28 (1.2%)                none       not_reproduced
1186:[107] dots       215 (8.9%)     170 (7.7%)     193 (9.0%)
1197:[107]   dots, all contacts: sub-72 LPLS1 (wm-lh-superiorparietal) 0.983; sub-92 LOLES2 (wm-lh-lateraloccipital) 0.956; sub-83 LTPO2 (ctx-lh-supramarginal) 0.934 | choices 1
1199:[107]   dots, without sub-83: sub-72 LPLS1 (wm-lh-superiorparietal) 0.983; sub-92 LOLES2 (wm-lh-lateraloccipital) 0.956; sub-72 LPLS2 (ctx-lh-superiorparietal) 0.928 | choices 1
1201:[107]   dots, without listed: sub-72 LPLS1 (wm-lh-superiorparietal) 0.983; sub-92 LOLES2 (wm-lh-lateraloccipital) 0.956; sub-83 LTPO2 (ctx-lh-supramarginal) 0.934 | choices 1
1254:[107]   fig8a-dots-left-parietal-best
1258:[107]   fig8a-dots-frontal-robust
1262:[107]   fig8a-dots-right-parietal-lower
0 error(s)
Wed Dec 30 12:53:20 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/changed, each by one trial or two\. The run/changed, each by one trial. The run/' entries/rockhill-2024/reproduce_rockhill_2024.ipynb; grep -c "each by one trial\. The run" entries/rockhill-2024/reproduce_rockhill_2024.ipynb
python tools/entry.py all entries/rockhill-2024; date -u
python $TMPDIR/out.py executed/rockhill-2024/reproduce_rockhill_2024.ipynb > $TMPDIR/o3; diff $TMPDIR/o2 $TMPDIR/o3
```

```
1
Installed kernelspec registry-rockhill-2024 in executed/rockhill-2024/.venv/share/jupyter/kernels/registry-rockhill-2024
0 error(s)
pass  reproduce_rockhill_2024.ipynb  (2678 s)
Wed Dec 30 13:38:24 UTC 2026
99,102c99,102
< [15] sub-72: 174 contacts, 151 s
< [15] sub-73: 189 contacts, 194 s
< [15] sub-78: 180 contacts, 179 s
< [15] sub-79: 186 contacts, 205 s
---
> [15] sub-72: 174 contacts, 166 s
> [15] sub-73: 189 contacts, 212 s
> [15] sub-78: 180 contacts, 178 s
> [15] sub-79: 186 contacts, 202 s
104,110c104,110
< [15] sub-82: 248 contacts, 252 s
< [15] sub-83: 195 contacts, 320 s
< [15] sub-84: 171 contacts, 173 s
< [15] sub-85: 222 contacts, 192 s
[... 11 more lines not kept]
```

**Agent**

The final run matches the previous one in every result; only the timings differ. Last quick checks:

**Agent calls Bash**

```bash
python tools/entry.py check entries/rockhill-2024 & python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/rockhill-2024-01.yaml')); import os
b=yaml.safe_load(open(os.environ['TMPDIR']+'/rec0.yaml'))
print("outcomes changed:",[x['claim'] for x,y in zip(a['outcomes'],b['outcomes']) if x['outcome']!=y['outcome']], "| findings", len(a['findings']),len(b['findings']), [f['severity'] for f in a['findings'][:6]])
v=a['verifications']; print(len(v),len(v[1]['results']),all(r['agrees'] for r in v[1]['results']),[(f['finding'],f['agrees']) for f in v[1]['findings']]); print("proposed:",sum('proposed' in o for o in a['outcomes']), "| round 1 unchanged:", v[0]==b['verifications'][0])
E
wait; git diff --stat; git diff | grep '^+' | grep -nE "—|\brather\b"; date -u
```

```
outcomes changed: [] | findings 14 14 ['critical', 'critical', 'critical', 'major', 'minor', 'minor']
2 28 True [(1, True), (2, True), (3, True)]
proposed: 0 | round 1 unchanged: True
0 error(s)
 attempts/rockhill-2024-01.yaml                     | 401 +++++++++++++++++----
 entries/rockhill-2024/README.md                    |   1 +
 .../rockhill-2024/reproduce_rockhill_2024.ipynb    |  93 +++--
 3 files changed, 395 insertions(+), 100 deletions(-)
Wed Dec 30 13:38:41 UTC 2026
```

**Agent**

Round 2 is finished: no outcome changed and none is proposed for change, so no third round is needed. The totals stay at 14 reproduced, 5 partially reproduced and 9 not reproduced. The verifier agreed with all 28 outcomes and all three `critical` ratings, and called no assumption unreasonable. The full re-run passed, the entry's check gives 0 errors, and nothing is committed.

**Corrected from the report**
- **Dots spectral features:** the conclusion and note wrongly said no single contact shows all three features. One does (sub-92 LOLES2), though its beta part rests on only 24 points.
- **Numbers in notes:** two are fixed, 4,902 of 11,480 choices for spoken numbers and a range of 0.934 to 0.971 for the dots contacts.
- **Putamen value:** the verifier read 0.931 where the note said 0.932. The re-run gives 0.9322, so the note stays, and the response says why.
- **Parietal lobe with postcentral cortex:** the text now says which seeds put the right lobe first. The same applies to the claim comparing right and left parietal cortex, so I added that too.
- **Sound onset:** the text now says the gain is large for beeps and modest for spoken numbers.
- **Single participants:** the three Arabic numeral claims now say what happens without sub-72 or sub-91.

**Added outputs**
- The first fixation time in every file.
- Fixation-to-stimulus timing for all 13 participants, with catch trials shown apart.
- A clearer photodiode trace, with sub-92 added.
- The wrongly assigned sounds in sub-84: of 71 events filed with a sound, only 29 belong to a sound trial.
- Which spectral features each of the three best dots contacts shows.

**Small differences between machines**
- **What moved:** counts of significant contacts shifted by at most two from the reviewed run, with the analysis code unchanged. A subset test points to rounding that depends on the processor. Two full runs on this machine gave identical results.
- **Effect:** all outcomes and seed flags held. One side result differs: without sub-78, the frontal claim for dots is now reproduced, where it was partial before.
- **What I did:** I updated the text to the new numbers and stated this in the notebook, README and record. I didn't force one processor setting, because the ones I tried did not fully restore the earlier numbers.

**Not done**
- I added no reader question, because the verifier found no misreading that changes a criterion.
- The inter-trial window, the test for significant points and time zero of the sounds can only be settled by the paper's authors. The record asks them.

## End of run

43 turns, 102 minutes, $3.41 at API prices, result: success.
