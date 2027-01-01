# poppenk-2017 · recorder · run 53064465705

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py poppenk-2017; ls -la transcripts/poppenk-2017 summaries | head -60; cat attempts/poppenk-2017-01.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds002311' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds002311' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"
```

**Agent calls Bash**

```bash
cat claims/poppenk-2017.yaml
```

```
<persisted-output>
Output too large (108.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d2fd778a-db6d-4c7c-818c-5e528ad7b9fb/tool-results/bit92l85d.txt

Preview (first 2KB):
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/aksenov-2026-01.md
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/poppenk-2017 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (54.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d2fd778a-db6d-4c7c-818c-5e528ad7b9fb/tool-results/b823sb2jv.txt

Preview (first 2KB):
# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
# supplied, so no figure image was read and no value is taken from a figure. The text cites no
# supplement. The figure numbers of the legends are not printed in the extracted text; they are
# assigned here from the citations in the Results.
#
# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
[... 13 more lines not kept]
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d2fd778a-db6d-4c7c-818c-5e528ad7b9fb/tool-results/b3y814i9y.txt

Preview (first 2KB):
=== author-report.md
The reproduction attempt on Poppenk & Norman (2017) is finished: of 31 claims, 13 are reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. The final clean run passed with 0 errors. The record, entry and handover folder are written, and nothing is committed.

## 1. Outcome per claim

BSR is the paper's bootstrap ratio; above 1.96 in size counts as significant.

| Claim | Outcome | Here (paper) |
|---|---|---|
| fig2a-localizer-accuracy-at-goal | reproduced | BSR 0.83 (0.83) |
| fig2b-phase5-accuracy-at-goal | reproduced | 1.64 (1.52); 2.27 if trials without a response are left out |
| fig2a-localizer-one-target-more-accurate | reproduced | 3.25 (3.31) |
| fig2b-phase5-one-target-more-accurate | reproduced, `assumed` | 6.35 (6.28); 7.05 with trials pooled |
| phase5-one-target-faster | partially reproduced | -1.98 (-2.41) |
| localizer-rt-load-no-difference | reproduced | -1.48 (-1.03) |
| fig2-cue-lure-accuracy-no-difference | reproduced | -0.29, 1.27, -0.30 (-0.28, 1.26, -0.30) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d2fd778a-db6d-4c7c-818c-5e528ad7b9fb/tool-results/b3y814i9y.txt"
}
```

```
1	=== author-report.md
2	The reproduction attempt on Poppenk & Norman (2017) is finished: of 31 claims, 13 are reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. The final clean run passed with 0 errors. The record, entry and handover folder are written, and nothing is committed.
3	
4	## 1. Outcome per claim
5	
6	BSR is the paper's bootstrap ratio; above 1.96 in size counts as significant.
7	
8	| Claim | Outcome | Here (paper) |
9	|---|---|---|
10	| fig2a-localizer-accuracy-at-goal | reproduced | BSR 0.83 (0.83) |
11	| fig2b-phase5-accuracy-at-goal | reproduced | 1.64 (1.52); 2.27 if trials without a response are left out |
12	| fig2a-localizer-one-target-more-accurate | reproduced | 3.25 (3.31) |
13	| fig2b-phase5-one-target-more-accurate | reproduced, `assumed` | 6.35 (6.28); 7.05 with trials pooled |
14	| phase5-one-target-faster | partially reproduced | -1.98 (-2.41) |
15	| localizer-rt-load-no-difference | reproduced | -1.48 (-1.03) |
16	| fig2-cue-lure-accuracy-no-difference | reproduced | -0.29, 1.27, -0.30 (-0.28, 1.26, -0.30) |
17	| cue-lure-rt-no-difference | reproduced | 0.41, 0.67, -0.38 (0.73, 0.78, -0.88) |
18	| classifier-above-chance | partially reproduced | accuracy 0.65, BSR 7.10 (0.58, 3.18) |
19	| classifier-insensitive-to-load-on-lures | reproduced | 0.05 (1.14); 2.15 in the onset-normalized variant |
20	| fig3b-classifier-load | not reproduced, `seed_sensitive` | 1.17 (2.05); at most 1.72 over 24 readings |
[... 392 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d2fd778a-db6d-4c7c-818c-5e528ad7b9fb/tool-results/b823sb2jv.txt"
}
```

```
1	# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
2	# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
3	# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
8	# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
9	# supplied, so no figure image was read and no value is taken from a figure. The text cites no
10	# supplement. The figure numbers of the legends are not printed in the extracted text; they are
11	# assigned here from the citations in the Results.
12	#
13	# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
14	# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
15	# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
16	# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
17	# it fixes how a ridge classifier is fitted and scored by default, not which options were used.
18	# The Methods also say the classifier was run "in the same manner as described in" Poppenk &
19	# Norman (2014), a separate paper that was not supplied and was not read.
20	#
[... 951 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d2fd778a-db6d-4c7c-818c-5e528ad7b9fb/tool-results/bit92l85d.txt",
 "allow_large": true
}
```

```
1	docs/pilot-notes/abramson-2023-01.md
2	docs/pilot-notes/adams-2017-01.md
3	docs/pilot-notes/agarwal-2018-01.md
4	docs/pilot-notes/aimon-2019-01.md
5	docs/pilot-notes/aksenov-2026-01.md
6	== docs/pilot-notes/abramson-2023-01.md
7	# abramson-2023, Abramson et al. 2023
8	
9	Ten claims reproduced on the dataset, three partially and three not
10	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
11	keeping cells, which the paper leaves open: all 12 combinations of its readings
12	were run, and where they differ the one whose counts are closest to the paper's
13	444 and 235 cells (acb) decides, as the claims file directs. Both verification
14	rounds agreed with all 16 outcomes and nothing was proposed after the second,
15	so there was no third round. It pins version 288013. The paper, Abramson,
16	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
17	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
18	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
19	fixed distance, and reports that distance cells are the majority in
20	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
[... 1668 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B12 -A25 '002311' targets/dandisets.json | head -80; python -c "
import json
d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])"; grep -rl ds002311 targets | head; cat summaries/README.md summaries/alagapan-2016-01.md summaries/ali-2023-01.md summaries/aminoff-2015-01.md; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source']
targets/openneuro.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, that the effect of 10 Hz cortical stimulation on brain oscillations depends on the patient's state, held up in this data for all three patients. The tests count every trial and electrode pair as independent, and no state difference holds with trials as the unit. The deposited model simulations also behave as reported. The shift of one patient's oscillation toward 10 Hz during stimulation in the task did not reproduce, most likely because the paper does not give the frequency range searched; afterwards it held only under some ranges. Artifact removal and the role of the network model's feedback loops could not be tested, for lack of raw recordings and model settings.
The paper's central finding, that the Sympathetic Index rises during rectal distension and changes more than any other heart rate variability parameter, held up in this data for the first visit, though part of the rise comes from comparing recordings of unequal length. The response was also largest in the first visit, but that depends on one patient. SDNN and SD2 fell in the first visit but not significantly in the five-visit average, and the falls in SD2/SD1 did not reproduce, most likely because the paper does not describe its R peak detection. Frequency-domain parameters showed about as many significant changes as chance gives. The link to pain scores could not be tested, as its method is not described.
The paper's central finding largely holds up in this data: learned associations between shapes raise activity in scene-selective brain regions, and their activity patterns resemble those for scenes. Identity associations also raised activity in some regions, where the paper found no signif
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__) for k,v in d.items()})
def w(o):
    if isinstance(o,dict):
        if 'ds002311' in [v for v in o.values() if isinstance(v,str)]: print(json.dumps(o,indent=1)[:4000])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -c catalystneuro targets/openneuro.json; ls -la scripts | head -3
```

```
{'schema_version': 1, 'archive': 'openneuro', 'generated': '2026-12-28T16:22:09+00:00', 'source': 'https://openneuro.org/crn/graphql, chosen by hand (tools/build_openneuro_targets.py)', 'note': 'BIDS datasets whose metadata names a paper in PubMed Central, chosen by hand, favouring the smaller ones. The first three, one each of scalp EEG, intracranial EEG and fMRI, were chosen to test the pipeline on OpenNeuro. ds004504 names five papers; it keeps the one research paper in PubMed Central (10.3390/diagnostics11081437). 38 more were added on 2026-12-27: datasets linked to an open-access research paper by their own metadata or by the paper. 101 more were added on 2026-12-28: datasets whose own record or whose paper links them to a research paper with a readable full text.', 'counts': 'dict', 'targets': 'list'}
{
 "id": "ds002311",
 "name": "Multiple-object tracking as atool for parametrically modulating memory reactivation",
 "url": "https://openneuro.org/datasets/ds002311/versions/1.1.0",
 "doi": "10.18112/openneuro.ds002311.v1.1.0",
 "published_version": "1.1.0",
 "git_commit": "b77b0bb509f9a1770587b4fe660d04fe789070cd",
 "versions": 2,
 "latest": true,
 "published": "2019-11-12",
 "license": "CC0",
 "bids_version": "1.2.0",
 "modalities": [
  "mri"
 ],
 "subjects": 23,
 "sessions": [],
 "tasks": [
  "Post-MOT memory test",
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/poppenk-2017-01.md <<'E'
# poppenk-2017, Poppenk et al. 2017

Thirteen claims reproduced on the dataset, five partially and two not
reproduced, and 11 are blocked for missing data. One outcome,
`fig2b-phase5-one-target-more-accurate`, rests on an assumption, that accuracy
with 5 targets is the mean of the cue and familiar lure conditions, which was
adopted after the pooled result had been seen, and `fig3b-classifier-load` is
marked seed sensitive. Both verification rounds agreed with all 31 outcomes, no
outcome changed in either, and nothing was proposed after the second, so there
was no third round. It pins version 1.1.0. The paper, Poppenk and Norman,
"Multiple-object Tracking as a Tool for Parametrically Modulating Memory
Reactivation" (Journal of Cognitive Neuroscience, doi:10.1162/jocn_a_01132),
has 23 participants track 1 or 5 moving dots in the scanner while a word cues a
learned scene, and reports that tracking 5 dots lowers both the rated
visualization of the scene and a classifier's evidence for recall, and that
reactivated scenes are later recalled more slowly, with weaker classifier
evidence after 5 targets. The claims were written from the full text in PubMed
Central without the figure images; the paper links only a general toolbox, and
the 2014 paper it cites for the classifier was not read. The dot-tracking,
classifier and final memory test claims could be tested; the nine on
visualization ratings and the two on dot speed calibration and learning could
not. Dot tracking is close to the paper: the bootstrap ratio (BSR, significant
above 1.96 in size) for 1 against 5 targets is 3.25 in the localizer (paper
3.31) and 6.35 in the reactivation phase (6.28; 7.05 with trials pooled).
`phase5-one-target-faster` is partial at -1.98 against -2.41; medians taken
within each run give -2.41, but the criterion takes them over the three runs,
and a reader is asked in `questions/poppenk-2017.yaml` whether it should list
that reading. The classifier is above chance but more accurate than in the paper
(0.645 against 0.58), which makes that claim partial. Its evidence is lower on
lures than on cues in all 24 combinations of readings, but never with both
ratios within tolerance. The load effect on the classifier gives BSR 1.51
against 2.05, at most 1.66 under the claim's seed; two of the five registration
seeds would give reproduced, as did two full runs made before the registration
was seeded. Reduced evidence after 5 targets in the final test gives -1.24
against -2.58, with no reading below -1.96 under any seed. The record calls both
weak evidence against the paper, because the recall mask is carried over from
FreeSurfer's fsaverage in place of each participant's own segmentation and only
21 participants, 20 in the final test, have readable files. Slower responses to
reactivated cues reproduce at 2.50 and 2.60 (paper 2.51 and 2.62).
`fig4-weakening-greatest-five-targets` holds for response time and, in 6 of 12
readings, for classifier evidence but not for accuracy, and would be reproduced
if answers after 2.5 s counted as wrong. The normality claim is partial, and a
simulation shows that its test has almost no power against a mixture of two
normals two standard deviations apart. Round 1 found that the masks were
unstable across seeds and that the rule for filling labels dropped voxels; in
reply the alignment of the functional images, which moved by up to 11.6 mm with
the seed, was replaced and the rule, which had dropped 12 to 20% of the mask,
was corrected. Round 2 found that the notebook and README left out the two
earlier runs and that the seed ranges leave out the error of that alignment,
which is now stated. The final run took 47 minutes at first and 46 at the end;
one registration method was abandoned after 44 minutes on a test.

23 of the 184 image files cannot be decompressed, as no byte 0x20 is left in
them, and their checksums are those the archive lists, so they were damaged
before the archive computed them (major). They include the localizer runs of
sub-12 and sub-17, which removes both from every classifier claim, five runs of
the reactivation phase, five of the memory tests, the T1w images of sub-02 and
sub-16 and nine fieldmaps; no repair was attempted. The visualization ratings
and all data of Phases 1 and 2, the calibration and learning outside the
scanner, are not in the dataset, which blocks 11 claims (major). The sidecars of
three of the four tasks, and the headers of those runs, give a repetition time
of 1 s where the paper gives 2 s and the event onsets run to 794 s in runs of
405 volumes (major). There is no README and no description of the events
columns, and the onset is that of the dot probe, 18 s after the word, or of the
picture choice, about 8 s after the cue, so a user who takes it as the start of
the trial would model the wrong part (major). The other findings on the data are
minor. Response times in the memory tests are in milliseconds up to 2.5 s and in
microseconds above it (74 of 1,245). The picture choice is given as 2.5 s long
where the paper says 3 s, and `acc` scores the answers given later (31 in Phase
6, 19 of them correct); the paper's accuracy ratios for Phase 6 (-1.47, -0.95,
-0.29) are obtained only when those count as wrong (-1.45, -0.94, -0.30). The
BOLD files have been resampled, which the dataset does not say, and have 36
slices 3.9 mm apart where the paper gives 34 slices of 3 mm, and the fieldmaps
have no unit, echo times or phase-encoding polarity. The post-reactivation runs
of sub-02 and sub-04 hold 334 volumes in place of 335. In the paper, the
bootstrap ratio of classifier accuracy is 3.11 in the Methods and 3.18 in the
Results. The questions put to the paper's authors are how voxels were scaled,
which FreeSurfer labels made the recall mask and which volume is TR 0; whether
5-target accuracy is the mean of the two conditions and the median response time
was taken within each run; and whether answers after 2.5 s were counted as wrong
for accuracy but kept for response times.

The author's points on the protocol: the seed rule is per claim, but one
registration serves eight claims, and the seed of `classifier-above-chance` was
used with the five offsets, each paired with the matching bootstrap seed; it
does not ask for a check that a repeat run is identical, though ANTsPy 0.6.3
ignores its `random_seed` argument, and its deterministic setting was used; the
rule for `measured` covers only several matching readings, not none, and the
first reading listed was recorded for most such claims and the closest for
`phase5-one-target-faster`; claims of absence have no expected value, so
`measured` was left out and the numbers put in the notes; the reading that best
matches the paper's accuracy changes with the seed, as the readings are nearly
tied, and was chosen separately under each; it does not address an assumption
adopted after seeing results, which was marked `assumed` with the order of
events stated; no rule says how to treat participants whose files cannot be
read, and every participant with a readable localizer was kept; and the runtime
and conclusions are in the hashed entry, so correcting either forces a full
rerun, and the conclusions were written from a cached run and confirmed by the
clean one.
E
cat > summaries/poppenk-2017-01.md <<'E'
The paper's main findings hold up only in part in this data. Scenes reactivated during dot tracking were later recalled more slowly, as reported, and a brain-activity classifier told cued scenes from familiar lures. Evidence for recall was not significantly lower when people tracked five dots instead of one, nor in the later memory test for scenes reactivated under five dots; both differences pointed the paper's way, and the likeliest reason is a substitute brain mask combined with unreadable files for some participants. The effect of tracking load on how vividly people reported seeing the scenes could not be tested, because the ratings are not in the dataset. Dot-tracking accuracy matched the paper closely.
E
wc -w summaries/poppenk-2017-01.md docs/pilot-notes/poppenk-2017-01.md
grep -nE '—|–|rather|\*\*' summaries/poppenk-2017-01.md docs/pilot-notes/poppenk-2017-01.md; awk 'length>80' docs/pilot-notes/poppenk-2017-01.md; git status --short docs summaries
```

```
114 summaries/poppenk-2017-01.md
1238 docs/pilot-notes/poppenk-2017-01.md
1352 total
?? docs/pilot-notes/poppenk-2017-01.md
?? summaries/poppenk-2017-01.md
```

**Agent**

Both files are written. `ds002311` has no entry in `targets/dandisets.json`, so I read its entry in `targets/openneuro.json` instead. The `catalystneuro` field there is empty, so the notes have no conversion sentence. I changed no other files and committed nothing.

`docs/pilot-notes/poppenk-2017-01.md`:

# poppenk-2017, Poppenk et al. 2017

Thirteen claims reproduced on the dataset, five partially and two not reproduced, and 11 are blocked for missing data. One outcome, `fig2b-phase5-one-target-more-accurate`, rests on an assumption, that accuracy with 5 targets is the mean of the cue and familiar lure conditions, which was adopted after the pooled result had been seen, and `fig3b-classifier-load` is marked seed sensitive. Both verification rounds agreed with all 31 outcomes, no outcome changed in either, and nothing was proposed after the second, so there was no third round. It pins version 1.1.0. The paper, Poppenk and Norman, "Multiple-object Tracking as a Tool for Parametrically Modulating Memory Reactivation" (Journal of Cognitive Neuroscience, doi:10.1162/jocn_a_01132), has 23 participants track 1 or 5 moving dots in the scanner while a word cues a learned scene, and reports that tracking 5 dots lowers both the rated visualization of the scene and a classifier's evidence for recall, and that reactivated scenes are later recalled more slowly, with weaker classifier evidence after 5 targets. The claims were written from the full text in PubMed Central without the figure images; the paper links only a general toolbox, and the 2014 paper it cites for the classifier was not read. The dot-tracking, classifier and final memory test claims could be tested; the nine on visualization ratings and the two on dot speed calibration and learning could not. Dot tracking is close to the paper: the bootstrap ratio (BSR, significant above 1.96 in size) for 1 against 5 targets is 3.25 in the localizer (paper 3.31) and 6.35 in the reactivation phase (6.28; 7.05 with trials pooled). `phase5-one-target-faster` is partial at -1.98 against -2.41; medians taken within each run give -2.41, but the criterion takes them over the three runs, and a reader is asked in `questions/poppenk-2017.yaml` whether it should list that reading. The classifier is above chance but more accurate than in the paper (0.645 against 0.58), which makes that claim partial. Its evidence is lower on lures than on cues in all 24 combinations of readings, but never with both ratios within tolerance. The load effect on the classifier gives BSR 1.51 against 2.05, at most 1.66 under the claim's seed; two of the five registration seeds would give reproduced, as did two full runs made before the registration was seeded. Reduced evidence after 5 targets in the final test gives -1.24 against -2.58, with no reading below -1.96 under any seed. The record calls both weak evidence against the paper, because the recall mask is carried over from FreeSurfer's fsaverage in place of each participant's own segmentation and only 21 participants, 20 in the final test, have readable files. Slower responses to reactivated cues reproduce at 2.50 and 2.60 (paper 2.51 and 2.62). `fig4-weakening-greatest-five-targets` holds for response time and, in 6 of 12 readings, for classifier evidence but not for accuracy, and would be reproduced if answers after 2.5 s counted as wrong. The normality claim is partial, and a simulation shows that its test has almost no power against a mixture of two normals two standard deviations apart. Round 1 found that the masks were unstable across seeds and that the rule for filling labels dropped voxels; in reply the alignment of the functional images, which moved by up to 11.6 mm with the seed, was replaced and the rule, which had dropped 12 to 20% of the mask, was corrected. Round 2 found that the notebook and README left out the two earlier runs and that the seed ranges leave out the error of that alignment, which is now stated. The final run took 47 minutes at first and 46 at the end; one registration method was abandoned after 44 minutes on a test.

23 of the 184 image files cannot be decompressed, as no byte 0x20 is left in them, and their checksums are those the archive lists, so they were damaged before the archive computed them (major). They include the localizer runs of sub-12 and sub-17, which removes both from every classifier claim, five runs of the reactivation phase, five of the memory tests, the T1w images of sub-02 and sub-16 and nine fieldmaps; no repair was attempted. The visualization ratings and all data of Phases 1 and 2, the calibration and learning outside the scanner, are not in the dataset, which blocks 11 claims (major). The sidecars of three of the four tasks, and the headers of those runs, give a repetition time of 1 s where the paper gives 2 s and the event onsets run to 794 s in runs of 405 volumes (major). There is no README and no description of the events columns, and the onset is that of the dot probe, 18 s after the word, or of the picture choice, about 8 s after the cue, so a user who takes it as the start of the trial would model the wrong part (major). The other findings on the data are minor. Response times in the memory tests are in milliseconds up to 2.5 s and in microseconds above it (74 of 1,245). The picture choice is given as 2.5 s long where the paper says 3 s, and `acc` scores the answers given later (31 in Phase 6, 19 of them correct); the paper's accuracy ratios for Phase 6 (-1.47, -0.95, -0.29) are obtained only when those count as wrong (-1.45, -0.94, -0.30). The BOLD files have been resampled, which the dataset does not say, and have 36 slices 3.9 mm apart where the paper gives 34 slices of 3 mm, and the fieldmaps have no unit, echo times or phase-encoding polarity. The post-reactivation runs of sub-02 and sub-04 hold 334 volumes in place of 335. In the paper, the bootstrap ratio of classifier accuracy is 3.11 in the Methods and 3.18 in the Results. The questions put to the paper's authors are how voxels were scaled, which FreeSurfer labels made the recall mask and which volume is TR 0; whether 5-target accuracy is the mean of the two conditions and the median response time was taken within each run; and whether answers after 2.5 s were counted as wrong for accuracy but kept for response times.

The author's points on the protocol: the seed rule is per claim, but one registration serves eight claims, and the seed of `classifier-above-chance` was used with the five offsets, each paired with the matching bootstrap seed; it does not ask for a check that a repeat run is identical, though ANTsPy 0.6.3 ignores its `random_seed` argument, and its deterministic setting was used; the rule for `measured` covers only several matching readings, not none, and the first reading listed was recorded for most such claims and the closest for `phase5-one-target-faster`; claims of absence have no expected value, so `measured` was left out and the numbers put in the notes; the reading that best matches the paper's accuracy changes with the seed, as the readings are nearly tied, and was chosen separately under each; it does not address an assumption adopted after seeing results, which was marked `assumed` with the order of events stated; no rule says how to treat participants whose files cannot be read, and every participant with a readable localizer was kept; and the runtime and conclusions are in the hashed entry, so correcting either forces a full rerun, and the conclusions were written from a cached run and confirmed by the clean one.

`summaries/poppenk-2017-01.md`:

The paper's main findings hold up only in part in this data. Scenes reactivated during dot tracking were later recalled more slowly, as reported, and a brain-activity classifier told cued scenes from familiar lures. Evidence for recall was not significantly lower when people tracked five dots instead of one, nor in the later memory test for scenes reactivated under five dots; both differences pointed the paper's way, and the likeliest reason is a substitute brain mask combined with unreadable files for some participants. The effect of tracking load on how vividly people reported seeing the scenes could not be tested, because the ratings are not in the dataset. Dot-tracking accuracy matched the paper closely.

## End of run

10 turns, 1 minutes, $1.08 at API prices, result: success.
