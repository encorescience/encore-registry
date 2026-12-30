# xiao-2024 · recorder · run 52530812248

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; python tools/readme_row.py xiao-2024; ls -la transcripts/xiao-2024 summaries entries/xiao-2024 attempts/xiao* ; wc attempts/xiao-2024-02.yaml claims/xiao-2024.yaml transcripts/xiao-2024/*.md
```

```
<persisted-output>
Output too large (91.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/010c4d82-a101-41cd-bc55-aa70db7ca102/tool-results/bfpn30j58.txt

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
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '000628' in json.dumps([v for v in o.values() if isinstance(v,(str,int))]): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if k.endswith('000628'): print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)
E
cat claims/xiao-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/xiao-2024-02.yaml"
}
```

```
<persisted-output>
Output too large (50.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/010c4d82-a101-41cd-bc55-aa70db7ca102/tool-results/b4fw94aek.txt

Preview (first 2KB):
{
 "dandiset": "000628",
 "name": "Extracellular recording along macaque ventral visual pathway during natural image free viewing",
 "published_version": "0.240501.1912",
 "asset_count": 2037,
 "size_gb": 52.74,
 "data_standards": [
  "Neurodata Without Borders (NWB)"
 ],
 "species": [
  "Macaca mulatta - Rhesus monkey",
  "Macaca nemestrina - Pigtail macaque"
 ],
 "approaches": [
  "behavioral approach"
 ],
[... 30 more lines not kept]
```

```
1	schema_version: 3
2	id: xiao-2024-02
3	datasets:
4	  - archive: dandi
5	    id: "000628"
6	    version: 0.240501.1912
7	    doi: 10.48324/dandi.000628/0.240501.1912
8	    relation: primary
9	paper: doi:10.1038/s41593-024-01631-5
10	date: 2026-12-28
11	entry: xiao-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1214 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; git log --diff-filter=A --name-only --format= -- . | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- . | head -n 3|xargs -n1 basename); do echo "=== $f"; cat $f; done
```

```
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/aksenov-2026-01.md
=== abramson-2023-01.md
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
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in $(git log --diff-filter=A --name-only --format= -- . | sed -n 4,5p|xargs -n1 basename) knierim-2000-02.md; do echo "=== $f"; cat $f; done; ls | grep -- '-02\|xiao'
```

```
/bin/bash: line 1: cd: docs/pilot-notes: No such file or directory
=== aimon-2019-01.md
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
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py xiao-2024; ls transcripts/xiao-2024 summaries entries/xiao-2024; wc transcripts/xiao-2024/*.md claims/xiao-2024.yaml; cat transcripts/xiao-2024/author-report.md
```

```
Exit code 1
python: can't open file 'docs/pilot-notes/tools/readme_row.py': [Errno 2] No such file or directory
ls: cannot access 'transcripts/xiao-2024': No such file or directory
ls: cannot access 'summaries': No such file or directory
ls: cannot access 'entries/xiao-2024': No such file or directory
wc: 'transcripts/xiao-2024/*.md': No such file or directory
wc: claims/xiao-2024.yaml: No such file or directory
0 0 0 total
cat: transcripts/xiao-2024/author-report.md: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "claims/xiao-2024.yaml"
}
```

```
1	# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
2	# responses in macaque visual cortex follow eye movements during natural vision",
3	# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
8	# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
9	# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
10	# result rests on it. No PDF was provided and no figure page was opened; no number below is read
11	# from a figure.
12	#
13	# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3
14	# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with
15	# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared
16	# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed
17	# tables (db/: per-unit latency and RF, unit lists, array regions, eye-tracker lags, face ROIs per
18	# image) and one summary notebook per figure panel (Summary/). Its test_data folder holds dataset
19	# files; they were not opened.
20	#
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/readme_row.py xiao-2024; ls -R transcripts/xiao-2024 summaries entries/xiao-2024 | head -80; wc transcripts/xiao-2024/*.md; cat transcripts/xiao-2024/author-report.md; head -3 docs/pilot-notes/{yang-2026-flexible,zhu-2023,yu-2016,zaki-2024,tang-2025}-02.md; git status --short
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/zaki-2024-02.md; ls -t summaries | head -4; for f in $(ls summaries | head -3); do cat summaries/$f; echo; done; cat docs/pilot-notes/xiao-2024-01.md
```

```
| [000628](https://dandiarchive.org/dandiset/000628) | [Xiao et al. 2024](https://doi.org/10.1038/s41593-024-01631-5) | 8 (+5) | 7 (+2) | 1 | 0 (+5) | [`xiao-2024`](entries/xiao-2024) |
entries/xiao-2024:
01_claims.ipynb
02_seeds.ipynb
03_models.ipynb
README.md
earlier_findings.ipynb
entry.yaml
freeview.py
passes.py
population.py
requirements.in
requirements.lock.txt
vit.py

summaries:
README.md
abramson-2023-01.md
adams-2017-01.md
agarwal-2018-01.md
[... 186 more lines not kept]
```

```
# zaki-2024, Zaki et al. 2024, second attempt

Three claims reproduced, one partially, one not reproduced and 20 blocked,
all for missing data, plus one claim linking the dandiset to the paper's
per-mouse source data, reproduced (the freezing of both mice within
tolerance, 64.09, 8.82, 17.40 and 15.06% against 63.87, 8.46, 16.90 and
14.60); two outcomes rest on an assumption. The first verification round
agreed with all 26 outcomes and the second with all 26; the second would
rate the clock finding critical where the record had major, the author
changed the rating, and nothing else was proposed, so there was no third
round. It pins version 0.261122.2159, where the claims were written
against 0.260825.1902. The paper, Zaki et al., "Offline ensemble
co-reactivation links memories across days" (Nature 637, 145-155),
reports that fear of an aversive context spreads to a neutral context
experienced two days before, more after a strong shock, that this needs
the hippocampus in the hours after aversive encoding, that the neutral
ensemble is recruited into offline population bursts, and that the
ensemble shared by both experiences co-bursts more with the neutral than
with the aversive ensemble during offline wake. The claims were written
from the full text (PMC11666460); the analysis code the paper names is not
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/xiao-2024; for f in author-revise-1 reconcile author-revise-2 verifier-2; do echo "=== $f"; cat $f-report.md; done
```

```
=== author-revise-1
The round-1 revision of `xiao-2024-02` is finished, and no outcome changed. The verifier's outcome matches the record on all 29 claims: 15 reproduced, 8 partially reproduced, 1 not reproduced and 5 blocked. The full entry was re-run (45, 19 and 41 minutes for the three notebooks), and the entry check gives 0 errors.

**The verifier's 11 points**
1. **Nonface rule:** the claims file follows the paper's code where the Methods differ. I added a question for a reader in `questions/xiao-2024.yaml`. The affected conclusions now give the result under the Methods' rule. Under it, the `fig2b-fsi-correlated` r is 0.51, which would fail.
2. **Fixation-dot trials:** these are now left out of `fig5c`, using the event files on OSF. The count is 1,772 neurons and r is 0.342, against 1,869 and 0.335 with all trials. This explains little of the mismatch.
3. **`fig6b`:** the new `03_models.ipynb` tests it on one session per area.
   - Models beat shuffled responses for nonzeroth fixations in all six areas, but for zeroth fixations only in CIT and AIT.
   - With 126 to 270 zeroth fixations per area, that is too little to judge the claim, so it stays blocked.
4. **`fig5hi`:** I added P values, pair counts, five seeds and the 10-ms grid for all V2 and V4 sessions. Between 7 and 28 neurons are significant before onset under each seed, and 5 under all five.
5. **Monkeys per area:** the paper's rule for rare monkeys, applied to its code's own unit list, gives exactly its 8 and 7.
6. **Cost text:** it no longer contradicts the notebook's output.
7. **Undefined null draws:** fixed; no printed result changed.
8. **`fig1g` windows:** fixed. CIT no longer passes, which leaves V2 and PIT.
9. **`fig4c` drop:** it is now also reported from first to last bin, as the criterion words it.
10. **`fig5f` alignment:** no change needed.
11. **4-dva match rule:** no change needed.

I also added the other outputs the verifier asked for on `fig2b`, `ed2bc` and `fig6d`. There are four new 
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/xiao-2024/verifier-1-report.md; cat summaries/zhu-2026-01.md; ls summaries | grep -c .; ls summaries/xiao*; cat summaries/README.md
```

```
Exit code 1
cat: transcripts/xiao-2024/verifier-1-report.md: No such file or directory
cat: summaries/zhu-2026-01.md: No such file or directory
ls: cannot access 'summaries': No such file or directory
0
ls: cannot access 'summaries/xiao*': No such file or directory
cat: summaries/README.md: No such file or directory
```

**Agent calls Bash**

```bash
cd 
cat > docs/pilot-notes/xiao-2024-02.md <<'E'
# xiao-2024, Xiao et al. 2024, second attempt

Eight claims reproduced on the dataset, seven partially, one not reproduced and
none blocked; the twelve claims that also use outside inputs (`with_inputs`)
are counted apart, with five reproduced, two partially and five blocked as
`too_large`, and the link claim `code-db-link` is reproduced (all 679 sessions
and 66,745 units match the tables of the paper's code). Two outcomes rest on an
assumption: `fig3c-gaze-specific`, that the test divides its pairs as the
paper's code does, and `fig5hi-no-individual-feature-prediction`, that the FDR
is corrected per time bin and area, as in the code. Both verification rounds
agreed with all 29 outcomes and nothing was proposed after the second, so there
was no third round. It pins version 0.240501.1912. The paper, Xiao, Sharma,
Kreiman and Livingstone, "Feature-selective responses in macaque visual cortex
follow eye movements during natural vision" (Nature Neuroscience, 2024),
records from V1, V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural
images, and reports that face neurons and visually selective neurons respond to
what lies at the current fixation, with no integration across fixations and
limited evidence for predictive remapping, and that image-computable models
predict the responses and map retinotopic RFs. The claims were written from the
version of record without its figures or supplementary file, with the code read
at commit 8b0c4af. Every claim could be tested except the five on the models,
which need vision transformer features for 1,123,412 image patches, 102 h at
the measured speed against 5 h for a run. The gaze-specificity results hold:
26,448 of 63,735 units (41.5%) are visually selective, 96.3% of them have
higher return than same-image self-consistency and 62.7% significantly so
(75.5%, outside tolerance, with up to 10,000 pairs of each kind), and
current-return exceeds previous-return self-consistency after fixation onset,
and the reverse before it, in every area. Face neurons follow the fixation
category in all three monkeys, with differences significant from -375 ms in M1
and M2 and -95 ms in M3, and with matched saccades none of the three exceeds
chance before onset when the lower CI bound is the measure.
`fig5hi-no-individual-feature-prediction` is not reproduced, as 24 of 19,158
neurons are significant before fixation onset, in four V2 and V4 sessions; none
is when each time bin is corrected over all neurons and 385 are over all
neurons and bins, the neurons of a session share its matched pairs, and the
record calls this weak evidence against the claim. Among the partial claims,
`fig4a-spatial-precision` holds down to 0.25 dva in V2, V4 and AIT and to 0.5
dva in the other areas; `fig4c-no-integration` keeps the expected order in 23
to 29 of 30 bins, with all CIs apart in at most 12; `fig5ab-latency` misses
only the V2 negative latencies (-9.4 ms against -32 ms); and
`fig5c-fixation-faster-than-image` gives a difference of 22.7 ms against 19 ms
but 1,772 neurons against 787, a mismatch that stays unexplained.
`fig2b-face-neurons` finds 2,901 face neurons (38.25%) of 7,584, against 2,683
of 6,312, and the 127 sessions the code used give 6,329 neurons. Round 1 found
that the claims file takes nonface fixations by the code's rule where the
Methods take them only from images containing faces, that trials with a fixation
dot were kept in `fig5c`, that the windows of `fig1g` were too wide and that a
reduced test of `fig6b` was feasible; in reply the rule went to a reader in
`questions/xiao-2024.yaml`, the dot trials were left out, which explains little
of the excess, the windows were narrowed, which leaves V2 and PIT as the areas
that pass, and models were fitted on one session per area, too few to decide
the claim. Under the Methods' rule `fig2b-fsi-correlated` (r 0.512 against
0.642) and `fig2e-face-adaptation` would miss their criteria. Round 2 found a
model cost in the record that no output supported and hits of `fig5hi` closer to
onset that the notes left out, which were corrected, and would have rated the
eye tracker finding critical if the delay was shown to be in the files; the
author added that comparison and raised the rating, on output the verifier has
not seen. The reconciliation with xiao-2024-01 found the attempt blind and all
seven earlier findings still present, five of which it had not reported and
were added. Thirteen outcomes differ: ten claims were blocked earlier for time
and are tested now, and three (`areas-per-monkey`, `fig1g` and `fig4c`) went
from not reproduced to partially reproduced on much the same numbers, as their
criteria have no partial case. An early version ran out of memory on the
longest recordings and was restructured; the two notebooks took 48 and 13 min
at first, and the last run of all four took 73 min.

Fixation times still carry the delay of the eye tracker, 5 to 46 ms depending
on the session, and nothing in the files says so or gives the delay (critical):
in array 1 of monkey Pa, recorded with all four trackers, firing is lowest 65,
43, 28 and 16 ms after the fixation times where the delay is 5, 24, 37 and 46
ms, and 62 to 70 ms from all four once it is subtracted, so latencies taken
from the files as they are come out up to 46 ms too short. The `_behavior` file
names the tracker of each session and the paper gives the delay of each, so the
times can be corrected. The files do not give the brain area, array or
electrode of a unit, and the description of the unit names is TODO, so every
analysis by area needs the table in the paper's code (major). The other
findings on the data are minor. Presentations that followed a fixation dot are
not marked, though the code leaves them out of the image-onset latencies; the
times are in the TTL events on OSF. All 21,265 images are put in one folder,
where the code chooses the sessions of the face analysis by image folder, so
that choice cannot be repeated from the files. Sessions are named by date and
time where the code uses the date with a suffix, and 14 sessions can be matched
only by assuming that the suffixes follow time order. In 22 sessions 877
saccades exceed 100 dva, up to 15,497 dva. The presentation positions carry no
unit and the images are listed by file name only. The spike rasters give a rate
of 0.001, the row spacing in seconds, where NWB's rate is in Hz. In three
sessions of monkey Re (Re200908, Re200911 and Re200923, 374 min) neither image
onsets nor fixations evoke a clear response at any offset from -10 to 10 s, and
the files do not show whether the arrays were unresponsive or the clocks
differ. In the paper's code, the match responses of Fig. 5f are aligned to the
first fixation and the template responses to the second, the 4 dva rule of Fig.
5h and 5i is never checked, unit stability, ROI dilation, the time step and the
nonface rule differ from the Methods, image patches are misplaced on images
that are not square, and the model's pixel normalisation is built but not
applied. In the paper, CIT is counted in 8 monkeys and AIT in 7 where the code's
tables give 9 and 8, which match once monkeys with few selective units are left
out, and the V2 latency of -32 ms is the mean of 2 of 28 neurons in the code's
published table. Four questions are put to the paper's authors: which neurons
and time bins form one analysis for the FDR of Fig. 5h and 5i, whether the
60.7% of Fig. 3c is meant to depend on how the code divides the pairs, whether
there was a minimum number of zeroth-fixation pairs for Extended Data Fig. 2b
and 2c, and whether the 787 neurons of Fig. 5c were obtained without the
fixation dot trials.

The author's points on the protocol: the five-seed rule does not fit an
analysis that takes 45 minutes per seed, so the per-session analysis was run
under five seeds on every fifteenth session only; the entry check rejects any
code that opens an image file, though the face outlines are image masks, which
were decoded with OpenCV; the `fig5hi` criterion fails on any significant
neuron but names no FDR family, and three were reported; the `fig2b` criterion
selects images by folder, which excludes nothing here, and the Methods' rule
was run as well; the `fig4c` criterion includes the bin at image onset, before
any response, so its strict reading fails in every area, and the claim was
called partial; changing any text in an entry invalidates its clean run, and
one wrong word cost a second run of 61 minutes; and `entries/xiao-2024/` did
not exist beforehand and was created.
E
cat > summaries/xiao-2024-02.md <<'E'
The paper's central finding held up in this data: during free viewing, neurons in all six visual areas responded to what lay at the current point of gaze, and face neurons did the same. The claim that no individual neuron predicts the features of the next fixation did not reproduce, with 24 of 19,158 neurons significant beforehand, but this depends on a multiple-comparison correction the paper does not specify. For faces, matched saccades showed no such prediction. The lack of integration across fixations, the 0.25-degree spatial precision and the response latencies held only in part. The image-computable models and the receptive fields mapped with them could not be tested, because computing the image features exceeded the agent's time limit.
E
wc -w summaries/xiao-2024-02.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/xiao-2024-02.md summaries/xiao-2024-02.md; git status --short docs summaries; wc -w docs/pilot-notes/xiao-2024-02.md docs/pilot-notes/a{gar,im,ks}*; grep -n "transcripts/xiao\|conditions" /dev/null; sed -n 1,79p transcripts/xiao-2024/verifier-1-report.md
```

```
119 summaries/xiao-2024-02.md
?? docs/pilot-notes/xiao-2024-02.md
?? summaries/xiao-2024-02.md
 1467 docs/pilot-notes/xiao-2024-02.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 5346 total
**Scope.** I read both executed notebooks, the three helper modules, the claims file and the paper. I ran the statistical helpers on synthetic data, read the paper's code at the pinned commit, and queried the DANDI and OSF APIs. I did not re-run the notebook or download the dataset.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| code-db-link | reproduced | All 679 sessions and 66,745 of 66,745 units match. The stability rule returns exactly `db/units.csv.gz`. 94.8 to 98.8% of the code's selective units are selected here (needs 90%). |
| dataset-scale | reproduced | 679 sessions, 883.4 h, 13 subjects, and 4,564,834 fixations overlapping a presentation. The post-selection count, 3.72 M, is outside tolerance, but the criterion accepts either. |
| areas-per-monkey | partially_reproduced | V1, V2, V4 and PIT match exactly. CIT has 9 monkeys (paper 8) and AIT has 8 (paper 7), with zero tolerance. |
| presentation-design | reproduced | 418 sessions at 1.5 s (410 ± 41) and 487 at 16 x 16 dva (487). |
| fig1cde-eye-movements | reproduced | 275.8 ± 48.5 ms, 49.7 ± 4.7 ms and 5.42 ± 0.93 dva, all within tolerance. |
| fig1g-fr-follows-presentation | partially_reproduced | The mean rises in all six areas, but CIs separate only in V2 and PIT, plus CIT in 2 of 5 seeds. V1, V4 and AIT fail, and V1 does not return to baseline. |
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/xiao-2024-02.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""the measured speed against 5 h for a run. The gaze""","""the measured speed against 5 h for a run; `fig6d-example-rf` also lacks
sessions of small flashed stimuli in the dataset. The gaze""")
r("""but 1,772 neurons against 787, a mismatch that stays unexplained.
""","""but 1,772 neurons against 787, a mismatch that stays unexplained, as does the
same-image r of `ed2bc-zeroth-vs-nonzeroth` (0.256 against 0.35).
""")
r("one session per area, too few to decide\nthe claim.","one session per area, which does not\ndecide the claim.")
open(p,'w').write(s)
E
git status --short docs summaries attempts claims entries; cat docs/pilot-notes/xiao-2024-02.md
```

```
?? docs/pilot-notes/xiao-2024-02.md
?? summaries/xiao-2024-02.md
# xiao-2024, Xiao et al. 2024, second attempt

Eight claims reproduced on the dataset, seven partially, one not reproduced and
none blocked; the twelve claims that also use outside inputs (`with_inputs`)
are counted apart, with five reproduced, two partially and five blocked as
`too_large`, and the link claim `code-db-link` is reproduced (all 679 sessions
and 66,745 units match the tables of the paper's code). Two outcomes rest on an
assumption: `fig3c-gaze-specific`, that the test divides its pairs as the
paper's code does, and `fig5hi-no-individual-feature-prediction`, that the FDR
is corrected per time bin and area, as in the code. Both verification rounds
agreed with all 29 outcomes and nothing was proposed after the second, so there
was no third round. It pins version 0.240501.1912. The paper, Xiao, Sharma,
Kreiman and Livingstone, "Feature-selective responses in macaque visual cortex
follow eye movements during natural vision" (Nature Neuroscience, 2024),
records from V1, V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural
images, and reports that face neurons and visually selective neurons respond to
what lies at the current fixation, with no integration across fixations and
limited evidence for predictive remapping, and that image-computable models
[... 100 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else. The summary is 119 words, and nothing is committed.

**`docs/pilot-notes/xiao-2024-02.md`**

# xiao-2024, Xiao et al. 2024, second attempt

Eight claims reproduced on the dataset, seven partially, one not reproduced and
none blocked; the twelve claims that also use outside inputs (`with_inputs`)
are counted apart, with five reproduced, two partially and five blocked as
`too_large`, and the link claim `code-db-link` is reproduced (all 679 sessions
and 66,745 units match the tables of the paper's code). Two outcomes rest on an
assumption: `fig3c-gaze-specific`, that the test divides its pairs as the
paper's code does, and `fig5hi-no-individual-feature-prediction`, that the FDR
is corrected per time bin and area, as in the code. Both verification rounds
agreed with all 29 outcomes and nothing was proposed after the second, so there
was no third round. It pins version 0.240501.1912. The paper, Xiao, Sharma,
Kreiman and Livingstone, "Feature-selective responses in macaque visual cortex
follow eye movements during natural vision" (Nature Neuroscience, 2024),
records from V1, V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural
images, and reports that face neurons and visually selective neurons respond to
what lies at the current fixation, with no integration across fixations and
limited evidence for predictive remapping, and that image-computable models
predict the responses and map retinotopic RFs. The claims were written from the
version of record without its figures or supplementary file, with the code read
at commit 8b0c4af. Every claim could be tested except the five on the models,
which need vision transformer features for 1,123,412 image patches, 102 h at
the measured speed against 5 h for a run; `fig6d-example-rf` also lacks
sessions of small flashed stimuli in the dataset. The gaze-specificity results hold:
26,448 of 63,735 units (41.5%) are visually selective, 96.3% of them have
higher return than same-image self-consistency and 62.7% significantly so
(75.5%, outside tolerance, with up to 10,000 pairs of each kind), and
current-return exceeds previous-return self-consistency after fixation onset,
and the reverse before it, in every area. Face neurons follow the fixation
category in all three monkeys, with differences significant from -375 ms in M1
and M2 and -95 ms in M3, and with matched saccades none of the three exceeds
chance before onset when the lower CI bound is the measure.
`fig5hi-no-individual-feature-prediction` is not reproduced, as 24 of 19,158
neurons are significant before fixation onset, in four V2 and V4 sessions; none
is when each time bin is corrected over all neurons and 385 are over all
neurons and bins, the neurons of a session share its matched pairs, and the
record calls this weak evidence against the claim. Among the partial claims,
`fig4a-spatial-precision` holds down to 0.25 dva in V2, V4 and AIT and to 0.5
dva in the other areas; `fig4c-no-integration` keeps the expected order in 23
to 29 of 30 bins, with all CIs apart in at most 12; `fig5ab-latency` misses
only the V2 negative latencies (-9.4 ms against -32 ms); and
`fig5c-fixation-faster-than-image` gives a difference of 22.7 ms against 19 ms
but 1,772 neurons against 787, a mismatch that stays unexplained, as does the
same-image r of `ed2bc-zeroth-vs-nonzeroth` (0.256 against 0.35).
`fig2b-face-neurons` finds 2,901 face neurons (38.25%) of 7,584, against 2,683
of 6,312, and the 127 sessions the code used give 6,329 neurons. Round 1 found
that the claims file takes nonface fixations by the code's rule where the
Methods take them only from images containing faces, that trials with a fixation
dot were kept in `fig5c`, that the windows of `fig1g` were too wide and that a
reduced test of `fig6b` was feasible; in reply the rule went to a reader in
`questions/xiao-2024.yaml`, the dot trials were left out, which explains little
of the excess, the windows were narrowed, which leaves V2 and PIT as the areas
that pass, and models were fitted on one session per area, which does not
decide the claim. Under the Methods' rule `fig2b-fsi-correlated` (r 0.512 against
0.642) and `fig2e-face-adaptation` would miss their criteria. Round 2 found a
model cost in the record that no output supported and hits of `fig5hi` closer to
onset that the notes left out, which were corrected, and would have rated the
eye tracker finding critical if the delay was shown to be in the files; the
author added that comparison and raised the rating, on output the verifier has
not seen. The reconciliation with xiao-2024-01 found the attempt blind and all
seven earlier findings still present, five of which it had not reported and
were added. Thirteen outcomes differ: ten claims were blocked earlier for time
and are tested now, and three (`areas-per-monkey`, `fig1g` and `fig4c`) went
from not reproduced to partially reproduced on much the same numbers, as their
criteria have no partial case. An early version ran out of memory on the
longest recordings and was restructured; the two notebooks took 48 and 13 min
at first, and the last run of all four took 73 min.

Fixation times still carry the delay of the eye tracker, 5 to 46 ms depending
on the session, and nothing in the files says so or gives the delay (critical):
in array 1 of monkey Pa, recorded with all four trackers, firing is lowest 65,
43, 28 and 16 ms after the fixation times where the delay is 5, 24, 37 and 46
ms, and 62 to 70 ms from all four once it is subtracted, so latencies taken
from the files as they are come out up to 46 ms too short. The `_behavior` file
names the tracker of each session and the paper gives the delay of each, so the
times can be corrected. The files do not give the brain area, array or
electrode of a unit, and the description of the unit names is TODO, so every
analysis by area needs the table in the paper's code (major). The other
findings on the data are minor. Presentations that followed a fixation dot are
not marked, though the code leaves them out of the image-onset latencies; the
times are in the TTL events on OSF. All 21,265 images are put in one folder,
where the code chooses the sessions of the face analysis by image folder, so
that choice cannot be repeated from the files. Sessions are named by date and
time where the code uses the date with a suffix, and 14 sessions can be matched
only by assuming that the suffixes follow time order. In 22 sessions 877
saccades exceed 100 dva, up to 15,497 dva. The presentation positions carry no
unit and the images are listed by file name only. The spike rasters give a rate
of 0.001, the row spacing in seconds, where NWB's rate is in Hz. In three
sessions of monkey Re (Re200908, Re200911 and Re200923, 374 min) neither image
onsets nor fixations evoke a clear response at any offset from -10 to 10 s, and
the files do not show whether the arrays were unresponsive or the clocks
differ. In the paper's code, the match responses of Fig. 5f are aligned to the
first fixation and the template responses to the second, the 4 dva rule of Fig.
5h and 5i is never checked, unit stability, ROI dilation, the time step and the
nonface rule differ from the Methods, image patches are misplaced on images
that are not square, and the model's pixel normalisation is built but not
applied. In the paper, CIT is counted in 8 monkeys and AIT in 7 where the code's
tables give 9 and 8, which match once monkeys with few selective units are left
out, and the V2 latency of -32 ms is the mean of 2 of 28 neurons in the code's
published table. Four questions are put to the paper's authors: which neurons
and time bins form one analysis for the FDR of Fig. 5h and 5i, whether the
60.7% of Fig. 3c is meant to depend on how the code divides the pairs, whether
there was a minimum number of zeroth-fixation pairs for Extended Data Fig. 2b
and 2c, and whether the 787 neurons of Fig. 5c were obtained without the
fixation dot trials.

The author's points on the protocol: the five-seed rule does not fit an
analysis that takes 45 minutes per seed, so the per-session analysis was run
under five seeds on every fifteenth session only; the entry check rejects any
code that opens an image file, though the face outlines are image masks, which
were decoded with OpenCV; the `fig5hi` criterion fails on any significant
neuron but names no FDR family, and three were reported; the `fig2b` criterion
selects images by folder, which excludes nothing here, and the Methods' rule
was run as well; the `fig4c` criterion includes the bin at image onset, before
any response, so its strict reading fails in every area, and the claim was
called partial; changing any text in an entry invalidates its clean run, and
one wrong word cost a second run of 61 minutes; and `entries/xiao-2024/` did
not exist beforehand and was created.

**`summaries/xiao-2024-02.md`**

The paper's central finding held up in this data: during free viewing, neurons in all six visual areas responded to what lay at the current point of gaze, and face neurons did the same. The claim that no individual neuron predicts the features of the next fixation did not reproduce, with 24 of 19,158 neurons significant beforehand, but this depends on a multiple-comparison correction the paper does not specify. For faces, matched saccades showed no such prediction. The lack of integration across fixations, the 0.25-degree spatial precision and the response latencies held only in part. The image-computable models and the receptive fields mapped with them could not be tested, because computing the image features exceeded the agent's time limit.

## End of run

14 turns, 1 minutes, $1.21 at API prices, result: success.
