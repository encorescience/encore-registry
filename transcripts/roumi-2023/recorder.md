# roumi-2023 · recorder · run 52997775681

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py roumi-2023; ls -la transcripts/roumi-2023 summaries | tail -n 40; wc attempts/roumi-2023-01.yaml claims/roumi-2023.yaml transcripts/roumi-2023/*.md
```

**Agent calls Bash**

```bash
cat attempts/roumi-2023-01.yaml; grep -n -B12 -A25 'ds004483' targets/dandisets.json
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bcilg771t.txt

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
cat claims/roumi-2023.yaml
```

**Agent calls Bash**

```bash
cat transcripts/roumi-2023/author-report.md; for f in transcripts/roumi-2023/*-report.md; do [ $f != transcripts/roumi-2023/author-report.md ] && echo "=== $f" && cat $f; done
```

```
<persisted-output>
Output too large (152.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bnoyv2oqm.txt

Preview (first 2KB):
schema_version: 3
id: roumi-2023-01
datasets:
- archive: openneuro
  id: ds004483
  version: 1.0.0
  doi: 10.18112/openneuro.ds004483.v1.0.0
  relation: primary
- archive: openneuro
  id: ds004482
  version: 1.0.0
  doi: 10.18112/openneuro.ds004482.v1.0.0
  relation: primary
paper: doi:10.7554/elife.84376
date: 2026-12-30
entry: roumi-2023
[... 30 more lines not kept]
```

```
<persisted-output>
Output too large (117.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bsfvglwrc.txt

Preview (first 2KB):
# Claims for Al Roumi, Planton, Wang and Dehaene (2023), "Brain-imaging evidence for compression of
# binary sound sequences in human memory", eLife, doi:10.7554/elife.84376.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md. No data were looked at.
#
# TEXT READ. The full text as served by PubMed Central (PMC10619979, the version of record), with its
# Methods, legends and Supplementary files 1 to 3 (LoT expressions; fMRI peaks on standard and on
# deviant trials). There was no PDF. The text lacks the figures, so Figures 1, 2, 6, 7 and 8 and
# Figure 6, figure supplements 1 and 3, were viewed on the publisher's image server. The LoT
# complexity values and deviant positions are printed only in Figure 1A.
#
# CODE READ. The text links no code. The author Fosca Al Roumi's repository, "MEG analyses scripts for
# Compression of binary sound sequences in human memory" (https://github.com/Fosca/Binary_Sequences,
# commit 9528a5a749f707861aff91eedc3fe9f05c806ca3), was found by a web search and is used as the
# paper's code. It holds the MEG epoching, regression, cluster, decoding and figure scripts. It does
# not hold the preprocessing scripts, their settings (resampling, filters, ICA), the contrast of
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (51.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bnj3landh.txt

Preview (first 2KB):
The attempt on roumi-2023 is finished: of 54 claims, 25 reproduced, 4 partially reproduced, 5 did not reproduce and 20 are blocked. The locked notebook ran clean, `check` gives 0 errors and the handover is written to `executed/roumi-2023/handover`. I did not verify my own work, commit or push.

## 1. Outcomes

`*` means the outcome changes with the seed. "(a)" means it rests on a recorded assumption.

| Outcome | Claims |
|---|---|
| **Reproduced (25)** | fig6a-gfp-habituation, fig6a-gfp-standard-no-effect, fig6a-gfp-deviant, fig6b-regression-habituation, fig6b-regression-standard\*, fig6b-regression-deviant\*, fig6b-opposite-sign-deviants\*, fig6s1-gfp-deviant-minus-standard, fig6s1-regression-deviant-minus-standard, fig6s2-complexity-controlled-standard\*, fig6s2-complexity-controlled-deviant\*, fig6s4-transition-regressor-latencies\*, fig7a-decoding-by-sequence\*, fig7a-early-peak-simple-sequences\*, fig7a-decoding-correlates-with-complexity, fig7b-habituation-projection, fig8a-alternate-two-peaks, fig8b-gat-by-sequence\*, behav-detection-above-chance (a), fig2a-dprime-complexity (a), fig2a-rt-complexity, behav-false-alarms (a), behav-surprise-and-complexity, behav-quadratic-term, fig2b-lot-best-model (a) |
| **Partially reproduced (4)** | fig6s2-complexity-controlled-habituation, fig6s3-complexity-on-residuals\*, fig7b-delay-with-complexity\*, fig8b-gat-repeat-alternate-shape\* |
| **Not reproduced (5)** | fig8a-individual-deviants, fig8a-chunk-number-violations, fig8a-pairsalt-nested-context\*, fig8a-habituation-deviant-like, fig2b-surprise-improves-fit (a) |
| **Blocked, `data_missing` (3)** | fig6b-sources-temporal-precentral (no T1 images), fig2c-bracketing-lot and behav-bracketing-surprise (no questionnaires) |
...
</persisted-
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bcilg771t.txt",
 "allow_large": true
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
[... 557 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bnj3landh.txt",
 "allow_large": true
}
```

```
1	The attempt on roumi-2023 is finished: of 54 claims, 25 reproduced, 4 partially reproduced, 5 did not reproduce and 20 are blocked. The locked notebook ran clean, `check` gives 0 errors and the handover is written to `executed/roumi-2023/handover`. I did not verify my own work, commit or push.
2	
3	## 1. Outcomes
4	
5	`*` means the outcome changes with the seed. "(a)" means it rests on a recorded assumption.
6	
7	| Outcome | Claims |
8	|---|---|
9	| **Reproduced (25)** | fig6a-gfp-habituation, fig6a-gfp-standard-no-effect, fig6a-gfp-deviant, fig6b-regression-habituation, fig6b-regression-standard\*, fig6b-regression-deviant\*, fig6b-opposite-sign-deviants\*, fig6s1-gfp-deviant-minus-standard, fig6s1-regression-deviant-minus-standard, fig6s2-complexity-controlled-standard\*, fig6s2-complexity-controlled-deviant\*, fig6s4-transition-regressor-latencies\*, fig7a-decoding-by-sequence\*, fig7a-early-peak-simple-sequences\*, fig7a-decoding-correlates-with-complexity, fig7b-habituation-projection, fig8a-alternate-two-peaks, fig8b-gat-by-sequence\*, behav-detection-above-chance (a), fig2a-dprime-complexity (a), fig2a-rt-complexity, behav-false-alarms (a), behav-surprise-and-complexity, behav-quadratic-term, fig2b-lot-best-model (a) |
10	| **Partially reproduced (4)** | fig6s2-complexity-controlled-habituation, fig6s3-complexity-on-residuals\*, fig7b-delay-with-complexity\*, fig8b-gat-repeat-alternate-shape\* |
11	| **Not reproduced (5)** | fig8a-individual-deviants, fig8a-chunk-number-violations, fig8a-pairsalt-nested-context\*, fig8a-habituation-deviant-like, fig2b-surprise-improves-fit (a) |
12	| **Blocked, `data_missing` (3)** | fig6b-sources-temporal-precentral (no T1 images), fig2c-bracketing-lot and behav-bracketing-surprise (no questionnaires) |
13	| **Blocked, `too_large` (17)** | All fMRI imaging claims: fig3a-habituation-positive-network, table1-habituation-negative-network, fig3s1-standard-trials-network, fig4-deviant-negative-network, fig4-detected-deviants, f
[... 519 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bnoyv2oqm.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: roumi-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004483
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004483.v1.0.0
8	  relation: primary
9	- archive: openneuro
10	  id: ds004482
11	  version: 1.0.0
12	  doi: 10.18112/openneuro.ds004482.v1.0.0
13	  relation: primary
14	paper: doi:10.7554/elife.84376
15	date: 2026-12-30
16	entry: roumi-2023
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 2168 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/26be4515-93df-4d98-ae0b-a6410c088bbf/tool-results/bsfvglwrc.txt",
 "allow_large": true
}
```

```
1	# Claims for Al Roumi, Planton, Wang and Dehaene (2023), "Brain-imaging evidence for compression of
2	# binary sound sequences in human memory", eLife, doi:10.7554/elife.84376.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md. No data were looked at.
5	#
6	# TEXT READ. The full text as served by PubMed Central (PMC10619979, the version of record), with its
7	# Methods, legends and Supplementary files 1 to 3 (LoT expressions; fMRI peaks on standard and on
8	# deviant trials). There was no PDF. The text lacks the figures, so Figures 1, 2, 6, 7 and 8 and
9	# Figure 6, figure supplements 1 and 3, were viewed on the publisher's image server. The LoT
10	# complexity values and deviant positions are printed only in Figure 1A.
11	#
12	# CODE READ. The text links no code. The author Fosca Al Roumi's repository, "MEG analyses scripts for
13	# Compression of binary sound sequences in human memory" (https://github.com/Fosca/Binary_Sequences,
14	# commit 9528a5a749f707861aff91eedc3fe9f05c806ca3), was found by a web search and is used as the
15	# paper's code. It holds the MEG epoching, regression, cluster, decoding and figure scripts. It does
16	# not hold the preprocessing scripts, their settings (resampling, filters, ICA), the contrast of
17	# deviants with matched standards (figure supplement 1), the sensor analysis of Figure 7C, or anything
18	# for fMRI or behaviour. Below, "code" means this repository.
19	#
20	# DATA THE PAPER USED. Two experiments on separate groups.
[... 1895 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py | head -120; grep -n "Blocked\|with_inputs" README.md | head; python - <<'E'
import json,collections,re
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and re.search('ds00448[23]',v) for v in o.values()): print(json.dumps(o,indent=1)[:2500])
        for k,v in o.items():
            if re.search('ds00448[23]',k): print(k,json.dumps(v)[:2500])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
import yaml
a=yaml.safe_load(open('attempts/roumi-2023-01.yaml'));c={x['id']:x.get('data','this') for x in yaml.safe_load(open('claims/roumi-2023.yaml'))['claims']}
print(collections.Counter((c[o['claim']],o['outcome']) for o in a['outcomes']))
for k in('assumed','seed_sensitive'): print(k,[(o['claim'],c[o['claim']]) for o in a['outcomes'] if o.get(k)])
E
git status --short; head -5 docs/pilot-notes/knierim-2000-02.md; cat summaries/zheng-2026-01.md summaries/zhu-2026-01.md summaries/zhang-2022-01.md; ls questions/roumi-2023.yaml; grep -ln "elsewhere" docs/pilot-notes/*.md | tail -5
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "" targets/dandisets.json; grep -n -i "ds00448\|roumi\|elife.84376" -r targets | cut -c1-1500; grep -n "openneuro\|OPENNEURO" -i targets/dandisets.json | cut -c1-200 | head -5; ls targets; cat questions/roumi-2023.yaml; grep -l -i "openneuro" docs/pilot-notes/*.md | tail -4; grep -h -A4 "elsewhere" docs/pilot-notes/zhong-2026-01.md docs/pilot-notes/zheng-2026-01.md | head -30
```

```
11862
targets/openneuro.json:28717:   "id": "ds004483",
targets/openneuro.json:28719:   "url": "https://openneuro.org/datasets/ds004483/versions/1.0.0",
targets/openneuro.json:28720:   "doi": "10.18112/openneuro.ds004483.v1.0.0",
targets/openneuro.json:28851:     "doi": "10.7554/elife.84376",
targets/contributors.yaml:3249:  - name: Demetris Roumis
3725:     "doi": "10.18112/openneuro.ds003374.v1.1.1",
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "minutes\|runtime\|min\b" entries/roumi-2023/entry.yaml | head -20; wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)
```

```
17:  runtime_minutes: 71
20:  runtime_minutes: 28
 1312 docs/pilot-notes/abramson-2023-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1227 docs/pilot-notes/agarwal-2018-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 6325 total
```

**Agent calls Bash**

```bash
sed -n 28710,28870p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json; head -12 docs/pilot-notes/wimmer-2023-01.md; cat entries/roumi-2023/entry.yaml | head -30
```

```
"pmid": "33870193",
     "pmcid": "PMC8042248"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds004483",
   "name": "ABSeqMEG",
   "url": "https://openneuro.org/datasets/ds004483/versions/1.0.0",
   "doi": "10.18112/openneuro.ds004483.v1.0.0",
   "published_version": "1.0.0",
   "git_commit": "28bf34182e3d90bedcb80e9d05859d08730aa1c4",
   "versions": 1,
   "latest": true,
   "published": "2023-02-13",
   "license": "CC0",
   "bids_version": "1.6.0",
   "modalities": [
    "meg"
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Seventeen claims reproduced on the dataset, five partially and four not reproduced, and one is blocked for missing data; the two bracketing claims, which pool the participants of both experiments (`with_inputs`), are counted apart and are blocked for missing data as well. The 25 claims on the fMRI participants, whose data are in OPENNEURO:ds004482 (`data: elsewhere`), are also counted apart, with 11 reproduced, eight partially, two not reproduced and four blocked as `other`. Eighteen outcomes rest on an assumption, all on ds004482: which presses count as false alarms, maximum likelihood for `fig2b-lot-best-model`, and for the 13 imaging claims that sub-09 is the participant the paper left out for movement. Ten MEG outcomes are marked seed sensitive. The first verification round agreed with all 34 outcomes tested by then, but not with `too_large` as the reason for blocking the 17 fMRI claims; the author then processed the images with Python tools in place of SPM12 and TOPUP and tested 13 of them. The second round agreed with all 54 outcomes. The author's re-run after it, on another processor, gave slightly different numbers and four proposed changes, and a third round agreed with three: `fig6s2-complexity-controlled-standard` to partially reproduced, and `fig3s1-standard-trials-network` and `fig3b-ips-chunk-number` to reproduced. It did not agree that `fig7b-delay-with-complexity` is reproduced, which stays partially reproduced with the proposal recorded. Both datasets are pinned at version 1.0.0, the version the paper cites. The paper, Al Roumi, Planton, Wang and Dehaene, "Brain-imaging evidence for compression of binary sound sequences in human memory" (eLife, doi:10.7554/elife.84376), plays 16-tone sequences of two sounds to 19 participants in MEG and 23 others in fMRI, and reports that brain responses grow with a sequence's LoT complexity during habituation, that responses to deviant tones fall with it, and that deviants are detected less well and more slowly in complex sequences. The claims were written from the version of record, with seven figures viewed as images, and from the first author's MEG scripts, which the text does not link and which hold neither the preprocessing settings nor any code for fMRI or behaviour. The MEG sensor, decoding, behavioural and most fMRI claims could be tested; the MEG sources, the bracketing task and the four claims on language and mathematics regions could not, the last because no public copy of the region masks was found. Global field power correlates with complexity positively during habituation (116 to 176 ms, p = 0.0046), not on standard sounds, and negatively for deviants (104 to 328 and 360 to 600 ms, p = 0.0002 each), under all five seeds. Decoding of deviants falls with complexity (84 to 544 ms, p = 0.0002). The regressions on standard and deviant sounds reproduce, but the start of the ICA changes their outcome. The four claims on single deviants within whole sequences (Figure 8A) are not reproduced: at most 3 of the 20 cells of the simpler sequences are significant, against 15 with a baseline just before each deviant, so the failure looks like slow drift and not like absent responses. Epoch rejection lost 15.8% of the sounds where the paper lost 4.6%, for an unknown reason, and the `autoreject` package lost 26.1%. In behaviour, sensitivity and response time follow complexity with the printed values (R squared 0.952 and 0.846), the first only under the assumed count of false alarms, which goes against the Methods for 128 second presses and rests on its match with the printed statistics. `fig2b-surprise-improves-fit` is not reproduced, as adding surprise lowers the AIC of d' for at most four of six metrics. In fMRI the habituation network is found in all its regions, though any voxel counts, and the slopes in the nine regions of interest hold in seven during habituation and five for deviants. `fig3s1-standard-trials-network` is reproduced by the letter only, with 2529 or 2375 voxels against 2748 in habituation, where the paper has about a quarter, and `fig5a-overlap-math` reverses when only the 16 participants with complete recordings are used. Round 1 also found that the MEG claims share their ICA starts and that the run with a 0.1 Hz high-pass was not graded; in reply the two kinds of seed were varied apart and every variant was graded. Round 2 named 16 sentences that the numbers did not support, all corrected, and round 3 noted an uncertainty of about 10% in the size of the fMRI networks. Five questions went to a reader in `questions/roumi-2023.yaml`, four on the fMRI networks and one on how the delay in Figure 7B is measured. The author's attempt took about 4 h 42 min, and the notebook ran in 42.5 min at first. After round 2 the MEG notebook hit the one-hour limit on a single cell, and in the last run it took 72 minutes against the limit of 60, so `entry.py all` marks the entry as failed although every cell ran without error; the fMRI notebook passed in 28 minutes. A faster version of the MEG code crashed in a full run and was withdrawn.

The onsets in all 257 events tables of ds004483 are wrong (major): in 176 tables every onset is the same number, and in the others sounds that are 250 ms apart in the trigger channel are about 62 ms apart. The row labels are in the right order, so the tables can be repaired from the trigger channel STI008, as was done here. Six first runs (sub-04, 05, 10, 15, 16 and 17) have no events table and twelve tables have fewer rows than the 736 sounds of their run, and the positions of the deviants in the missing trials cannot be recovered (major). ds004483 has no T1 images, which source reconstruction needs (major), and the answers to the bracketing questionnaire are in neither dataset (major). In ds004482, 18 image files end before the content their headers state, 13 of them recordings, with the T1 image of sub-16 and both field maps of sub-16 and sub-19 (major); sub-16 cannot be used, so 21 participants were analysed where the paper has 22. The other findings on the data are minor. `participants.tsv` of ds004483 lists 14 of the 19 participants, and its 263 recordings give a high-pass of 0.03 Hz where the Methods give 0.1 Hz. The field maps of ds004482 are named for the opposite direction to the one in their JSON files for all 23 participants, and the JSON files are to be used. In the paper, the AIC values for d' with surprise and their mean gain of 18.54 are matched closely (18.48) when models with surprise are fitted to 227 participant and sequence cells and those without to all 230, which cannot be compared; on the same cells the gain is 3.77 and only two of six metrics gain. That the paper compared them this way is inferred from the match. Four questions are put to the paper's authors: whether the AIC models were compared on the same cells, whether second presses after a deviant were counted as false alarms, whether and at what frequency the recordings were high-pass filtered before the projections on whole sequences, and which ICA components were removed, with the lists or the cleaned epochs if they can be shared.

The author's points on the protocol: it has no rule for random steps that several claims share, and the seeds of one named claim per group were used; the claim's own seed decides even when most seeds disagree, which was followed and flagged; no field exists for outcomes that change with package versions, so this went in the notes; listing the id of every file is impractical for hundreds of files, and a digest of both listings was printed; any change of wording forces a new clean run, which cost a second run of 43 min; dataset names in findings must be folder names, which only the check's error says; the 60 min limit is tight for heavy preprocessing with five seeds; MNE takes the calibration and crosstalk files only as paths, against the rule not to download to disk, so they were written as temporary files; it is unclear which `relation` to give a dataset the registry does not list for the paper, and `primary` was used; it does not say how several open readings combine under an "under either reading" criterion, and the best one was taken with all printed; and choosing a reading because it matches the printed statistics is not addressed, and was recorded as an assumption.
E
python - <<'E'
import os,textwrap
ps=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/roumi-2023-01.md','w').write('# roumi-2023, Al Roumi et al. 2023\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in ps)+'\n')
s="""Most of the paper's main MEG and behavioural findings held up in this data: brain responses grew with sequence complexity during habituation and shrank with it for deviant sounds, which people also detected less well and more slowly. In fMRI, the network that becomes more active with complexity was found, but the effects in single regions and the overlap with mental calculation held only in part. Decoding each single deviant within whole sequences did not reproduce, probably because of slow signal drift, as the authors' filtering is not described. The brain sources of the MEG effects, how people bracket the sequences, and the effects in predefined language and mathematics regions could not be tested, because anatomical images, questionnaires and region masks are not available."""
open('summaries/roumi-2023-01.md','w').write(s+'\n')
print(len(s.split()))
E
wc -w docs/pilot-notes/roumi-2023-01.md; grep -n "—\|rather\|\*\*" docs/pilot-notes/roumi-2023-01.md summaries/roumi-2023-01.md; git status --short docs summaries; cat docs/pilot-notes/roumi-2023-01.md summaries/roumi-2023-01.md; grep -rn "seven figures\|viewed" transcripts/roumi-2023/claims-report.md
```

```
124
1415 docs/pilot-notes/roumi-2023-01.md
?? docs/pilot-notes/roumi-2023-01.md
?? summaries/roumi-2023-01.md
# roumi-2023, Al Roumi et al. 2023

Seventeen claims reproduced on the dataset, five partially and four not
reproduced, and one is blocked for missing data; the two bracketing claims,
which pool the participants of both experiments (`with_inputs`), are counted
apart and are blocked for missing data as well. The 25 claims on the fMRI
participants, whose data are in OPENNEURO:ds004482 (`data: elsewhere`), are
also counted apart, with 11 reproduced, eight partially, two not reproduced and
four blocked as `other`. Eighteen outcomes rest on an assumption, all on
ds004482: which presses count as false alarms, maximum likelihood for
`fig2b-lot-best-model`, and for the 13 imaging claims that sub-09 is the
participant the paper left out for movement. Ten MEG outcomes are marked seed
sensitive. The first verification round agreed with all 34 outcomes tested by
then, but not with `too_large` as the reason for blocking the 17 fMRI claims;
the author then processed the images with Python tools in place of SPM12 and
TOPUP and tested 13 of them. The second round agreed with all 54 outcomes. The
[... 100 more lines not kept]
```

**Agent**

Two fixes: the Figure 8A sentence overgeneralises, since one of its five claims reproduced, and the summary is over 120 words.

**Agent calls Bash**

```bash
python - <<'E'
import os,textwrap
p=os.environ['TMPDIR']+'/n.txt'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("The four claims on single deviants within whole sequences (Figure 8A) are not reproduced: at most 3 of the 20 cells of the simpler sequences are significant, against 15 with","Four of the five claims on projections over whole sequences (Figure 8A) are not reproduced: for `fig8a-individual-deviants` at most 3 of the 20 cells of the simpler sequences are significant, against 15 with")
r("hit the one-hour limit on a single cell, and in the last run it took 72 minutes","hit the one-hour limit on a single cell; a later run passed in 58 minutes, but the last one took 72 minutes")
ps=t.strip().split('\n\n')
open('docs/pilot-notes/roumi-2023-01.md','w').write('# roumi-2023, Al Roumi et al. 2023\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in ps)+'\n')
s="""Most of the paper's main MEG and behavioural findings held up in this data: brain responses grew with sequence complexity during habituation and shrank with it for deviant sounds, which people also detected less well and more slowly. In fMRI, the network that becomes more active with complexity was found, but the effects in single regions and the overlap with mental calculation held only in part. Decoding each single deviant within whole sequences did not reproduce, probably because of slow signal drift, as the authors' filter settings are not published. The sources of the MEG effects, how people bracket the sequences, and effects in predefined language and mathematics regions could not be tested, for lack of anatomical images, questionnaires and region masks."""
print(len(s.split()))
open('summaries/roumi-2023-01.md','w').write(s+'\n')
E
sed -n 40,85p docs/pilot-notes/roumi-2023-01.md; git status --short docs summaries
```

```
122
regressions on standard and deviant sounds reproduce, but the start of the ICA
changes their outcome. Four of the five claims on projections over whole
sequences (Figure 8A) are not reproduced: for `fig8a-individual-deviants` at
most 3 of the 20 cells of the simpler sequences are significant, against 15
with a baseline just before each deviant, so the failure looks like slow drift
and not like absent responses. Epoch rejection lost 15.8% of the sounds where
the paper lost 4.6%, for an unknown reason, and the `autoreject` package lost
26.1%. In behaviour, sensitivity and response time follow complexity with the
printed values (R squared 0.952 and 0.846), the first only under the assumed
count of false alarms, which goes against the Methods for 128 second presses
and rests on its match with the printed statistics.
`fig2b-surprise-improves-fit` is not reproduced, as adding surprise lowers the
AIC of d' for at most four of six metrics. In fMRI the habituation network is
found in all its regions, though any voxel counts, and the slopes in the nine
regions of interest hold in seven during habituation and five for deviants.
`fig3s1-standard-trials-network` is reproduced by the letter only, with 2529 or
2375 voxels against 2748 in habituation, where the paper has about a quarter,
and `fig5a-overlap-math` reverses when only the 16 participants with complete
recordings are used. Round 1 also found that the MEG claims share their ICA
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/roumi-2023-01.md'; t=open(p).read()
h,*ps=[' '.join(x.split()) for x in t.strip().split('\n\n')]
a="so `entry.py all` marks the entry as failed although"; assert a in ps[0]
ps[0]=ps[0].replace(a,"so the entry's run is marked as failed although")
open(p,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in ps)+'\n')
p='summaries/roumi-2023-01.md'; s=open(p).read()
for a,b in [("Most of the paper's main MEG and behavioural findings held up in this data","Most main MEG and behavioural findings held up in this data"),("the network that becomes more active with complexity was found","the network more active with complexity was found"),("Decoding each single deviant","Decoding every single deviant")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s); print(len(s.split()))
E
cat docs/pilot-notes/roumi-2023-01.md summaries/roumi-2023-01.md
```

```
117
# roumi-2023, Al Roumi et al. 2023

Seventeen claims reproduced on the dataset, five partially and four not
reproduced, and one is blocked for missing data; the two bracketing claims,
which pool the participants of both experiments (`with_inputs`), are counted
apart and are blocked for missing data as well. The 25 claims on the fMRI
participants, whose data are in OPENNEURO:ds004482 (`data: elsewhere`), are
also counted apart, with 11 reproduced, eight partially, two not reproduced and
four blocked as `other`. Eighteen outcomes rest on an assumption, all on
ds004482: which presses count as false alarms, maximum likelihood for
`fig2b-lot-best-model`, and for the 13 imaging claims that sub-09 is the
participant the paper left out for movement. Ten MEG outcomes are marked seed
sensitive. The first verification round agreed with all 34 outcomes tested by
then, but not with `too_large` as the reason for blocking the 17 fMRI claims;
the author then processed the images with Python tools in place of SPM12 and
TOPUP and tested 13 of them. The second round agreed with all 54 outcomes. The
author's re-run after it, on another processor, gave slightly different numbers
and four proposed changes, and a third round agreed with three:
`fig6s2-complexity-controlled-standard` to partially reproduced, and
[... 97 more lines not kept]
```

**Agent**

# roumi-2023, Al Roumi et al. 2023

Seventeen claims reproduced on the dataset, five partially and four not reproduced, and one is blocked for missing data; the two bracketing claims, which pool the participants of both experiments (`with_inputs`), are counted apart and are blocked for missing data as well. The 25 claims on the fMRI participants, whose data are in OPENNEURO:ds004482 (`data: elsewhere`), are also counted apart, with 11 reproduced, eight partially, two not reproduced and four blocked as `other`. Eighteen outcomes rest on an assumption, all on ds004482: which presses count as false alarms, maximum likelihood for `fig2b-lot-best-model`, and for the 13 imaging claims that sub-09 is the participant the paper left out for movement. Ten MEG outcomes are marked seed sensitive. The first verification round agreed with all 34 outcomes tested by then, but not with `too_large` as the reason for blocking the 17 fMRI claims; the author then processed the images with Python tools in place of SPM12 and TOPUP and tested 13 of them. The second round agreed with all 54 outcomes. The author's re-run after it, on another processor, gave slightly different numbers and four proposed changes, and a third round agreed with three: `fig6s2-complexity-controlled-standard` to partially reproduced, and `fig3s1-standard-trials-network` and `fig3b-ips-chunk-number` to reproduced. It did not agree that `fig7b-delay-with-complexity` is reproduced, which stays partially reproduced with the proposal recorded. Both datasets are pinned at version 1.0.0, the version the paper cites. The paper, Al Roumi, Planton, Wang and Dehaene, "Brain-imaging evidence for compression of binary sound sequences in human memory" (eLife, doi:10.7554/elife.84376), plays 16-tone sequences of two sounds to 19 participants in MEG and 23 others in fMRI, and reports that brain responses grow with a sequence's LoT complexity during habituation, that responses to deviant tones fall with it, and that deviants are detected less well and more slowly in complex sequences. The claims were written from the version of record, with seven figures viewed as images, and from the first author's MEG scripts, which the text does not link and which hold neither the preprocessing settings nor any code for fMRI or behaviour. The MEG sensor, decoding, behavioural and most fMRI claims could be tested; the MEG sources, the bracketing task and the four claims on language and mathematics regions could not, the last because no public copy of the region masks was found. Global field power correlates with complexity positively during habituation (116 to 176 ms, p = 0.0046), not on standard sounds, and negatively for deviants (104 to 328 and 360 to 600 ms, p = 0.0002 each), under all five seeds. Decoding of deviants falls with complexity (84 to 544 ms, p = 0.0002). The regressions on standard and deviant sounds reproduce, but the start of the ICA changes their outcome. Four of the five claims on projections over whole sequences (Figure 8A) are not reproduced: for `fig8a-individual-deviants` at most 3 of the 20 cells of the simpler sequences are significant, against 15 with a baseline just before each deviant, so the failure looks like slow drift and not like absent responses. Epoch rejection lost 15.8% of the sounds where the paper lost 4.6%, for an unknown reason, and the `autoreject` package lost 26.1%. In behaviour, sensitivity and response time follow complexity with the printed values (R squared 0.952 and 0.846), the first only under the assumed count of false alarms, which goes against the Methods for 128 second presses and rests on its match with the printed statistics. `fig2b-surprise-improves-fit` is not reproduced, as adding surprise lowers the AIC of d' for at most four of six metrics. In fMRI the habituation network is found in all its regions, though any voxel counts, and the slopes in the nine regions of interest hold in seven during habituation and five for deviants. `fig3s1-standard-trials-network` is reproduced by the letter only, with 2529 or 2375 voxels against 2748 in habituation, where the paper has about a quarter, and `fig5a-overlap-math` reverses when only the 16 participants with complete recordings are used. Round 1 also found that the MEG claims share their ICA starts and that the run with a 0.1 Hz high-pass was not graded; in reply the two kinds of seed were varied apart and every variant was graded. Round 2 named 16 sentences that the numbers did not support, all corrected, and round 3 noted an uncertainty of about 10% in the size of the fMRI networks. Five questions went to a reader in `questions/roumi-2023.yaml`, four on the fMRI networks and one on how the delay in Figure 7B is measured. The author's attempt took about 4 h 42 min, and the notebook ran in 42.5 min at first. After round 2 the MEG notebook hit the one-hour limit on a single cell; a later run passed in 58 minutes, but the last one took 72 minutes against the limit of 60, so the entry's run is marked as failed although every cell ran without error; the fMRI notebook passed in 28 minutes. A faster version of the MEG code crashed in a full run and was withdrawn.

The onsets in all 257 events tables of ds004483 are wrong (major): in 176 tables every onset is the same number, and in the others sounds that are 250 ms apart in the trigger channel are about 62 ms apart. The row labels are in the right order, so the tables can be repaired from the trigger channel STI008, as was done here. Six first runs (sub-04, 05, 10, 15, 16 and 17) have no events table and twelve tables have fewer rows than the 736 sounds of their run, and the positions of the deviants in the missing trials cannot be recovered (major). ds004483 has no T1 images, which source reconstruction needs (major), and the answers to the bracketing questionnaire are in neither dataset (major). In ds004482, 18 image files end before the content their headers state, 13 of them recordings, with the T1 image of sub-16 and both field maps of sub-16 and sub-19 (major); sub-16 cannot be used, so 21 participants were analysed where the paper has 22. The other findings on the data are minor. `participants.tsv` of ds004483 lists 14 of the 19 participants, and its 263 recordings give a high-pass of 0.03 Hz where the Methods give 0.1 Hz. The field maps of ds004482 are named for the opposite direction to the one in their JSON files for all 23 participants, and the JSON files are to be used. In the paper, the AIC values for d' with surprise and their mean gain of 18.54 are matched closely (18.48) when models with surprise are fitted to 227 participant and sequence cells and those without to all 230, which cannot be compared; on the same cells the gain is 3.77 and only two of six metrics gain. That the paper compared them this way is inferred from the match. Four questions are put to the paper's authors: whether the AIC models were compared on the same cells, whether second presses after a deviant were counted as false alarms, whether and at what frequency the recordings were high-pass filtered before the projections on whole sequences, and which ICA components were removed, with the lists or the cleaned epochs if they can be shared.

The author's points on the protocol: it has no rule for random steps that several claims share, and the seeds of one named claim per group were used; the claim's own seed decides even when most seeds disagree, which was followed and flagged; no field exists for outcomes that change with package versions, so this went in the notes; listing the id of every file is impractical for hundreds of files, and a digest of both listings was printed; any change of wording forces a new clean run, which cost a second run of 43 min; dataset names in findings must be folder names, which only the check's error says; the 60 min limit is tight for heavy preprocessing with five seeds; MNE takes the calibration and crosstalk files only as paths, against the rule not to download to disk, so they were written as temporary files; it is unclear which `relation` to give a dataset the registry does not list for the paper, and `primary` was used; it does not say how several open readings combine under an "under either reading" criterion, and the best one was taken with all printed; and choosing a reading because it matches the printed statistics is not addressed, and was recorded as an assumption.

---

Most main MEG and behavioural findings held up in this data: brain responses grew with sequence complexity during habituation and shrank with it for deviant sounds, which people also detected less well and more slowly. In fMRI, the network more active with complexity was found, but the effects in single regions and the overlap with mental calculation held only in part. Decoding every single deviant within whole sequences did not reproduce, probably because of slow signal drift, as the authors' filter settings are not published. The sources of the MEG effects, how people bracket the sequences, and effects in predefined language and mathematics regions could not be tested, for lack of anatomical images, questionnaires and region masks.

## End of run

16 turns, 2 minutes, $2.01 at API prices, result: success.
