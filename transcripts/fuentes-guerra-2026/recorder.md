# fuentes-guerra-2026 · recorder · run 52706357890

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== 02"; head -3 docs/pilot-notes/knierim-2000-02.md; echo "=== row"; python tools/readme_row.py fuentes-guerra-2026; ls -la transcripts/fuentes-guerra-2026 summaries | head -40; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds007180' in v for v in o.values()): print(json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if 'ds007180' in k: print(k,json.dumps(v,indent=1)[:4000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat attempts/fuentes-guerra-2026-01.yaml
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/b1eokbl00.txt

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

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/bac02q5v3.txt

Preview (first 2KB):
schema_version: 3
id: fuentes-guerra-2026-01
datasets:
- archive: openneuro
  id: ds007180
  version: 1.0.0
  doi: 10.18112/openneuro.ds007180.v1.0.0
  relation: primary
paper: doi:10.1523/eneuro.0076-26.2026
date: 2026-12-29
entry: fuentes-guerra-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fuentes-guerra-2026.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/fuentes-guerra-2026/*-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/b9ohydfke.txt

Preview (first 2KB):
# Claims for Fuentes-Guerra Toral et al. (2026), "Exogenously Driven Neural Reactivation of Spatially
# Matching Visual Working-Memory Contents", eNeuro, doi:10.1523/eneuro.0076-26.2026.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read: the full text served by PubMed Central (PMC13075773, open access JATS), with its
# Methods, legends and Table 1. No PDF was supplied, so Figures 1 to 4 were read through their
# legends only. The paper's "Supplementary Materials" are one figure in its OSF project (animacy
# decoding run separately for left and right cue trials), read there.
#
# Code read: the OSF project the paper links (osf.io/e3gxj, view-only link in the paper; it has no
# commits, files dated 2025-12-11 to 2026-03-04), read 2026-12-29. Files named in the criteria, with
# the start of their SHA-256:
#   get_1_prd_eeg_cutOutAndPreprocess_adapted.m (6fb53357a0f5) and its probe twin get_1_1 (3a3cf90a64bb)
#   get_2_prs_eeg_ica_adapted.m (01a448e08e46)
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/bgzra85jc.txt

Preview (first 2KB):
=== transcripts/fuentes-guerra-2026/author-report.md
The attempt on Fuentes-Guerra Toral et al. (2026) is finished and handed over. All 13 claims were tested and none is blocked: 7 reproduced, 5 partially reproduced and 1 not reproduced. Both notebooks run cleanly and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## 1. Outcomes

| Claim | Outcome | Result here (paper) |
|---|---|---|
| `behaviour-eeg-link` (added by me) | reproduced | 25 of 25 participants match over 804 trials; sub-05 agrees on 99.0% |
| `fig2ab-rt-cueing-effect` | reproduced | 677 and 715 ms, effect -38.1 ms (-37) |
| `fig2cd-accuracy-no-cueing-effect` | reproduced, assumed, fragile | p = 0.057 (0.145) |
| `accuracy-bayes-factor` | partially reproduced | BF10 0.052 (0.28) |
| `fig2ef-drift-rate` | partially reproduced | 0.344 (0.313 ± 0.028) |
| `table1-hddm-model-selection` | partially reproduced | same order, DICs about 950 lower |
| `fig3a-animacy-decoding` | partially reproduced, assumed | 168 to 520 ms (128 to 520) |
| `fig3a-preprobe-decoding` | not reproduced, assumed | p = 0.070 (0.040) |
| `suppl-decoding-by-cue-side` | partially reproduced, assumed | three clusters between 88 and 1,000 ms (one, 200 to 1,000) |
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/b1eokbl00.txt"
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
[... 542 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/bac02q5v3.txt"
}
```

```
1	schema_version: 3
2	id: fuentes-guerra-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds007180
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds007180.v1.0.0
8	  relation: primary
9	paper: doi:10.1523/eneuro.0076-26.2026
10	date: 2026-12-29
11	entry: fuentes-guerra-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 523 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/b9ohydfke.txt"
}
```

```
1	# Claims for Fuentes-Guerra Toral et al. (2026), "Exogenously Driven Neural Reactivation of Spatially
2	# Matching Visual Working-Memory Contents", eNeuro, doi:10.1523/eneuro.0076-26.2026.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
6	#
7	# Text read: the full text served by PubMed Central (PMC13075773, open access JATS), with its
8	# Methods, legends and Table 1. No PDF was supplied, so Figures 1 to 4 were read through their
9	# legends only. The paper's "Supplementary Materials" are one figure in its OSF project (animacy
10	# decoding run separately for left and right cue trials), read there.
11	#
12	# Code read: the OSF project the paper links (osf.io/e3gxj, view-only link in the paper; it has no
13	# commits, files dated 2025-12-11 to 2026-03-04), read 2026-12-29. Files named in the criteria, with
14	# the start of their SHA-256:
15	#   get_1_prd_eeg_cutOutAndPreprocess_adapted.m (6fb53357a0f5) and its probe twin get_1_1 (3a3cf90a64bb)
16	#   get_2_prs_eeg_ica_adapted.m (01a448e08e46)
17	#   get_3_prs_eeg_usableTrialsEEG_adapted.m (2158e716dfd3) and its probe twin get_3_1 (2ed70003be68)
18	#   get_6_cr_decoding_animatevsinanimate_adapted.m (0e97287a11bf), GA_6_cr_decoding (7f3d1ff28e1e)
19	#   get_6_cr_topography_decoding (9ac2771c7726), GA_6_cr_topography_decoding (fd01d23d672a)
20	#   get_prs_eeg_ERP_adapted.m (65b9b1d34365), GA_prs_eeg_ERP_adapted.m (c7497cda33db)
[... 497 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ba6ef3a1-c339-44d0-81a6-c144ea0a8b24/tool-results/bgzra85jc.txt"
}
```

```
1	=== transcripts/fuentes-guerra-2026/author-report.md
2	The attempt on Fuentes-Guerra Toral et al. (2026) is finished and handed over. All 13 claims were tested and none is blocked: 7 reproduced, 5 partially reproduced and 1 not reproduced. Both notebooks run cleanly and `entry.py check` gives 0 errors. Nothing was committed or pushed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Result here (paper) |
7	|---|---|---|
8	| `behaviour-eeg-link` (added by me) | reproduced | 25 of 25 participants match over 804 trials; sub-05 agrees on 99.0% |
9	| `fig2ab-rt-cueing-effect` | reproduced | 677 and 715 ms, effect -38.1 ms (-37) |
10	| `fig2cd-accuracy-no-cueing-effect` | reproduced, assumed, fragile | p = 0.057 (0.145) |
11	| `accuracy-bayes-factor` | partially reproduced | BF10 0.052 (0.28) |
12	| `fig2ef-drift-rate` | partially reproduced | 0.344 (0.313 ± 0.028) |
13	| `table1-hddm-model-selection` | partially reproduced | same order, DICs about 950 lower |
14	| `fig3a-animacy-decoding` | partially reproduced, assumed | 168 to 520 ms (128 to 520) |
15	| `fig3a-preprobe-decoding` | not reproduced, assumed | p = 0.070 (0.040) |
16	| `suppl-decoding-by-cue-side` | partially reproduced, assumed | three clusters between 88 and 1,000 ms (one, 200 to 1,000) |
17	| `suppl-preprobe-decoding-by-cue-side` | reproduced, assumed, seed-sensitive | p = 0.033 (0.021); significant under 3 of 5 seeds |
18	| `fig3b-searchlight-posterior` | reproduced, assumed | the five highest electrodes are all posterior |
19	| `fig4b-early-congruency-erp` | reproduced, assumed | 136 to 276 ms (136 to 284) |
20	| `fig4b-late-congruency-erp` | reproduced, assumed | 544 to 768 ms (536 to 756) |
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py; grep -n -i -B3 -A25 'ds007180' targets/dandisets.json | head -80; ls targets; grep -rl ds007180 targets | head; cat summaries/README.md; for f in abramson-2023-01 aksenov-2026-01 alatorre-cruz-2022-01; do echo "== $f"; cat summaries/$f.md; done; grep -n -i 'elsewhere\|with_labels' docs/protocol.md README.md | head -20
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
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v=='ds007180' for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if k=='ds007180': print(k,json.dumps(v,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
D=json.load(open('targets/dandisets.json')); print(type(D), 'ds007180' in json.dumps(D))
E
grep -c catalystneuro targets/openneuro.json targets/dandisets.json; cat docs/agents/recorder.md; for r in alatorre-cruz-2022 ; do head -60 docs/pilot-notes/$r-01.md; done
```

```
{
 "id": "ds007180",
 "name": "Exo-EEG Experiment",
 "url": "https://openneuro.org/datasets/ds007180/versions/1.0.0",
 "doi": "10.18112/openneuro.ds007180.v1.0.0",
 "published_version": "1.0.0",
 "git_commit": "09d246025ccae9846273d796ca53227e4b52f603",
 "versions": 1,
 "latest": true,
 "published": "2026-01-07",
 "license": "CC0",
 "bids_version": "1.4.0",
 "modalities": [
  "eeg"
 ],
 "subjects": 25,
 "sessions": [],
 "tasks": [
  "exo"
 ],
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/fuentes-guerra-2026-01.md <<'E'
# fuentes-guerra-2026, Fuentes-Guerra Toral et al. 2026

Two claims reproduced on the dataset, none partially, none not reproduced and
none blocked; the five decoding claims, which also take the animacy of the cued
image from the trial tables in the paper's OSF project (e3gxj, `with_inputs`),
are counted apart, with two reproduced, two partially and one not reproduced.
Left out of these counts are the five behavioural claims, tested on the OSF
tables alone (`data: elsewhere`), with three reproduced and two partially, and
the link claim `behaviour-eeg-link`, which the author added to show that those
tables describe the recorded trials, and which reproduced: all 25 participants
have 804 trials in both, and every trial agrees in 24 of them and 800 of 804 in
sub-05. The seven outcomes of the paper's EEG claims rest on an assumption: the
authors removed eye components and trials by eye and give no list, so rules
stand in for them, with the trial threshold set to leave the paper's mean
numbers of trials. The first verification round gave the same outcomes as the
record then had, though two conclusions on the potentials had been left in the
notebook by mistake, so it was not blind for those. The author then changed
`fig2ef-drift-rate` from partially reproduced to reproduced; the second round
agreed with that and with the other 12 outcomes, and nothing was proposed after
it, so there was no third round. It pins version 1.0.0. The paper,
Fuentes-Guerra Toral et al., "Exogenously Driven Neural Reactivation of
Spatially Matching Visual Working-Memory Contents" (eNeuro,
doi:10.1523/eneuro.0076-26.2026), records 63-channel EEG in 25 participants who
hold an animate and an inanimate image in memory while a retro-cue marks one
location, and reports faster responses and a higher drift rate when the probe
tests the item at the cued location, no significant change in accuracy,
decoding of that item's animacy from posterior electrodes 128 to 520 ms after
the cue, and two clusters of smaller posterior positivity to congruent probes.
The claims were written from the full text, with the figures read through their
legends only, and from the OSF scripts. Every claim could be tested. Responses
are 38.10 ms faster on congruent trials (paper 37), in 25 of 25 participants.
The absence of an effect on accuracy is fragile (p = 0.0575 against 0.145), and
BF10 is 0.051 against 0.28, strong evidence for the null model by convention
where the paper reports moderate. The drift effect is 0.337 against 0.313 plus
or minus 0.028, 0.004 inside the bound; this comes from chains given extra moves
between the two modes of the posterior, made after the first outcome was known,
as HDDM's own sampler does not reach the R-hat asked for and gives 0.345, which
would be partial. The drift-only model has the DIC closest to zero, as in Table
1, but all three DICs are about 1,100 lower than the paper's, which is
unexplained. The animacy cluster runs from 168 to 520 ms, so its start is 40 ms
late; which trials are drawn for balancing decides the start, and curves
averaged over 100 draws give 128 to 504 ms, which would be reproduced. The mean
from 0 to 250 ms is above zero without significance (p = 0.0701 against
0.0398), a borderline result that is not evidence of no effect: 39% of 100
draws are significant. With the two cue sides decoded separately there are
three clusters between 88 and 1,000 ms where the paper has one from 200 to
1,000 ms, and the test from 0 to 250 ms reproduces (p = 0.0331) but is seed
sensitive, significant under three of five seeds. The searchlight is highest at
posterior electrodes, by a measure that the claims file chose because the paper
gives none. The two clusters on the probe run from 136 to 276 ms and 544 to 768
ms (paper 136 to 284 and 536 to 756); they hold at rejection thresholds from 5
to 15 (robust z) and are lost at 30 and more or with no rejection. Round 1 found
that the drift models had not converged, that the trials did not match the
paper's BIC, that the null result for accuracy was fragile and that the EEG
outcomes depend on the rejection rule; in reply the author found that the
paper's script also reads practice trials, and added the 100 draws and more
variants. Round 2 found sentences the outputs did not support, among them that
decoding holds within each cue side, which had not been shown, and that the
order of the DICs changes when trials at the 1.2 s deadline are kept, which came
from chains that had not converged; the models were fitted again and the order
holds. The author asked a reader no questions. HDDM and R could not be
installed, so their models were written out in Python. The first runs took about
30 minutes for behaviour and 8 for EEG, and the last 47 and 19 minutes; in the
first revision the full run hit a one-hour command limit after the behaviour
notebook, and the EEG notebook was run separately.

The dataset holds no responses, response times or accuracy, and does not say
which image was shown on which side, so neither the behaviour nor the decoding
of animacy can be analysed from it alone (major); the tables are in the paper's
OSF project and match the triggers trial by trial. The trigger codes 11 to 126
in the events files have no key (major): neither the README nor the sidecars say
which are encoding, cue, probe or catch trials, which are congruent, incongruent
or neutral, or which are left or right, and the key is only in the OSF scripts.
Code 255, three times in each of the 25 recordings, is explained nowhere. The
other two findings on the dataset are minor. The EEG sidecars name the amplifier
BrainAmp and the stimulus software Presentation, where the Methods name an
actiCHamp and PsychoPy v2021.2.3. By the triggers the cue to probe interval is
264 to 426 ms, over 350 ms in 20.5% of regular trials, and the encoding to cue
interval about 1,532 ms, where the Methods give 250 to 350 ms and 1,500 ms. The
OSF trial tables have irregular values, among them a response accuracy of 11 in
one trial of participant 27 and, in participants 5, 12 and 27, a stored correct
key opposite to the responses scored correct. In the paper's code, the mixed
models include practice trials of participants 31 to 35, although the Methods
say the practice was "without retro-cues"; with them the paper's means, SDs and
SE for response times are recovered, on 12,720 correct trials against 12,595,
and without them the test on accuracy gives p = 0.058 in place of 0.145. In the
paper, the drift-only model is selected because its DIC is closest to zero, but
the DICs are negative, so it is the highest and the worst of the three, and the
authors' script picks the lowest; in the model with both effects the effect on
drift is -0.004 (HDI -0.071 to 0.068) and that on nondecision time 39 ms. The
BF10 of 0.28 does not follow from the reported chi-square of 2.12 and 14,000
trials, which give about 0.024. The questions put to the paper's authors are
which components and trials were removed, what measure is behind "predominantly"
posterior, over which window the supplementary cluster test was run, what the
smoothing width of 3 means, how the BF10 was computed, whether the practice
trials were meant to be analysed and were given to HDDM, whether all drift
parameters reached the R-hat of 1.05 and the HDDM table and traces could be
shared, whether the reversed keys are intended, and whether replacing only FT9
of the three channels listed as noisy in participant 28 was.

The author's points on the protocol: it is unclear whether the author may set
`data`, `where` and `depends_on` in the claims file, and they were added; the
author's right to add a link claim is only implied; the OSF project is both the
paper's own data and outside the dataset, and was treated as `elsewhere` for
behaviour, `with_inputs` for decoding and `with_labels` for the potentials; the
five-seed rule does not fit long MCMC runs, and the four extra seeds got shorter
chains; it does not cover deterministic steps such as an ICA with a fixed start,
which was not reseeded; `assumed` can be read as not needed when all readings
agree, and it was set wherever an unpublished choice by eye underlies the
result; the claim's own seed decides even when only three of five agree, which
was followed with the flag set; `fig2ef-drift-rate` has two expected values with
different tolerances for one quantity, and the narrower one decides; it does not
say which of several clusters to give as `measured`, and the strongest was
given; there is no guidance for software that cannot be installed, here R and
HDDM; it is unclear whether the rule of no files on disk covers development,
where temporary copies of the OSF files were kept outside the repository; and
correcting notebook prose changes the entry's hash and forces a full re-run,
which cost 38 minutes.
E
cat > summaries/fuentes-guerra-2026-01.md <<'E'
Most of the paper's main findings held up, with the behaviour tested on the authors' separately shared trial tables because the dataset has none. People responded faster when the probe tested the memory at the cued location, accuracy did not differ significantly, and posterior brain responses to the probe showed both reported congruency effects. The cued item's animacy could be decoded after the cue, but the effect began at 168 ms, not 128 ms, and was not significant before the probe, most likely because the authors removed trials and eye components by eye without listing them. Faster evidence accumulation also reproduced, narrowly, but disappears in a model where cueing may also change nondecision time.
E
wc -w summaries/fuentes-guerra-2026-01.md; grep -n -i 'rather\|—\|–\|\*\*' docs/pilot-notes/fuentes-guerra-2026-01.md summaries/fuentes-guerra-2026-01.md; awk 'length>80' docs/pilot-notes/fuentes-guerra-2026-01.md; git status --short
```

```
114 summaries/fuentes-guerra-2026-01.md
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
?? docs/pilot-notes/fuentes-guerra-2026-01.md
?? scripts
?? summaries/fuentes-guerra-2026-01.md
```

**Agent**

I took the CatalystNeuro field from `targets/openneuro.json`, where it is empty, because this dataset has no entry in `targets/dandisets.json`. Both files are written, and nothing is committed.

# fuentes-guerra-2026, Fuentes-Guerra Toral et al. 2026

Two claims reproduced on the dataset, none partially, none not reproduced and none blocked; the five decoding claims, which also take the animacy of the cued image from the trial tables in the paper's OSF project (e3gxj, `with_inputs`), are counted apart, with two reproduced, two partially and one not reproduced. Left out of these counts are the five behavioural claims, tested on the OSF tables alone (`data: elsewhere`), with three reproduced and two partially, and the link claim `behaviour-eeg-link`, which the author added to show that those tables describe the recorded trials, and which reproduced: all 25 participants have 804 trials in both, and every trial agrees in 24 of them and 800 of 804 in sub-05. The seven outcomes of the paper's EEG claims rest on an assumption: the authors removed eye components and trials by eye and give no list, so rules stand in for them, with the trial threshold set to leave the paper's mean numbers of trials. The first verification round gave the same outcomes as the record then had, though two conclusions on the potentials had been left in the notebook by mistake, so it was not blind for those. The author then changed `fig2ef-drift-rate` from partially reproduced to reproduced; the second round agreed with that and with the other 12 outcomes, and nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Fuentes-Guerra Toral et al., "Exogenously Driven Neural Reactivation of Spatially Matching Visual Working-Memory Contents" (eNeuro, doi:10.1523/eneuro.0076-26.2026), records 63-channel EEG in 25 participants who hold an animate and an inanimate image in memory while a retro-cue marks one location, and reports faster responses and a higher drift rate when the probe tests the item at the cued location, no significant change in accuracy, decoding of that item's animacy from posterior electrodes 128 to 520 ms after the cue, and two clusters of smaller posterior positivity to congruent probes. The claims were written from the full text, with the figures read through their legends only, and from the OSF scripts. Every claim could be tested. Responses are 38.10 ms faster on congruent trials (paper 37), in 25 of 25 participants. The absence of an effect on accuracy is fragile (p = 0.0575 against 0.145), and BF10 is 0.051 against 0.28, strong evidence for the null model by convention where the paper reports moderate. The drift effect is 0.337 against 0.313 plus or minus 0.028, 0.004 inside the bound; this comes from chains given extra moves between the two modes of the posterior, made after the first outcome was known, as HDDM's own sampler does not reach the R-hat asked for and gives 0.345, which would be partial. The drift-only model has the DIC closest to zero, as in Table 1, but all three DICs are about 1,100 lower than the paper's, which is unexplained. The animacy cluster runs from 168 to 520 ms, so its start is 40 ms late; which trials are drawn for balancing decides the start, and curves averaged over 100 draws give 128 to 504 ms, which would be reproduced. The mean from 0 to 250 ms is above zero without significance (p = 0.0701 against 0.0398), a borderline result that is not evidence of no effect: 39% of 100 draws are significant. With the two cue sides decoded separately there are three clusters between 88 and 1,000 ms where the paper has one from 200 to 1,000 ms, and the test from 0 to 250 ms reproduces (p = 0.0331) but is seed sensitive, significant under three of five seeds. The searchlight is highest at posterior electrodes, by a measure that the claims file chose because the paper gives none. The two clusters on the probe run from 136 to 276 ms and 544 to 768 ms (paper 136 to 284 and 536 to 756); they hold at rejection thresholds from 5 to 15 (robust z) and are lost at 30 and more or with no rejection. Round 1 found that the drift models had not converged, that the trials did not match the paper's BIC, that the null result for accuracy was fragile and that the EEG outcomes depend on the rejection rule; in reply the author found that the paper's script also reads practice trials, and added the 100 draws and more variants. Round 2 found sentences the outputs did not support, among them that decoding holds within each cue side, which had not been shown, and that the order of the DICs changes when trials at the 1.2 s deadline are kept, which came from chains that had not converged; the models were fitted again and the order holds. The author asked a reader no questions. HDDM and R could not be installed, so their models were written out in Python. The first runs took about 30 minutes for behaviour and 8 for EEG, and the last 47 and 19 minutes; in the first revision the full run hit a one-hour command limit after the behaviour notebook, and the EEG notebook was run separately.

The dataset holds no responses, response times or accuracy, and does not say which image was shown on which side, so neither the behaviour nor the decoding of animacy can be analysed from it alone (major); the tables are in the paper's OSF project and match the triggers trial by trial. The trigger codes 11 to 126 in the events files have no key (major): neither the README nor the sidecars say which are encoding, cue, probe or catch trials, which are congruent, incongruent or neutral, or which are left or right, and the key is only in the OSF scripts. Code 255, three times in each of the 25 recordings, is explained nowhere. The other two findings on the dataset are minor. The EEG sidecars name the amplifier BrainAmp and the stimulus software Presentation, where the Methods name an actiCHamp and PsychoPy v2021.2.3. By the triggers the cue to probe interval is 264 to 426 ms, over 350 ms in 20.5% of regular trials, and the encoding to cue interval about 1,532 ms, where the Methods give 250 to 350 ms and 1,500 ms. The OSF trial tables have irregular values, among them a response accuracy of 11 in one trial of participant 27 and, in participants 5, 12 and 27, a stored correct key opposite to the responses scored correct. In the paper's code, the mixed models include practice trials of participants 31 to 35, although the Methods say the practice was "without retro-cues"; with them the paper's means, SDs and SE for response times are recovered, on 12,720 correct trials against 12,595, and without them the test on accuracy gives p = 0.058 in place of 0.145. In the paper, the drift-only model is selected because its DIC is closest to zero, but the DICs are negative, so it is the highest and the worst of the three, and the authors' script picks the lowest; in the model with both effects the effect on drift is -0.004 (HDI -0.071 to 0.068) and that on nondecision time 39 ms. The BF10 of 0.28 does not follow from the reported chi-square of 2.12 and 14,000 trials, which give about 0.024. The questions put to the paper's authors are which components and trials were removed, what measure is behind "predominantly" posterior, over which window the supplementary cluster test was run, what the smoothing width of 3 means, how the BF10 was computed, whether the practice trials were meant to be analysed and were given to HDDM, whether all drift parameters reached the R-hat of 1.05 and the HDDM table and traces could be shared, whether the reversed keys are intended, and whether replacing only FT9 of the three channels listed as noisy in participant 28 was.

The author's points on the protocol: it is unclear whether the author may set `data`, `where` and `depends_on` in the claims file, and they were added; the author's right to add a link claim is only implied; the OSF project is both the paper's own data and outside the dataset, and was treated as `elsewhere` for behaviour, `with_inputs` for decoding and `with_labels` for the potentials; the five-seed rule does not fit long MCMC runs, and the four extra seeds got shorter chains; it does not cover deterministic steps such as an ICA with a fixed start, which was not reseeded; `assumed` can be read as not needed when all readings agree, and it was set wherever an unpublished choice by eye underlies the result; the claim's own seed decides even when only three of five agree, which was followed with the flag set; `fig2ef-drift-rate` has two expected values with different tolerances for one quantity, and the narrower one decides; it does not say which of several clusters to give as `measured`, and the strongest was given; there is no guidance for software that cannot be installed, here R and HDDM; it is unclear whether the rule of no files on disk covers development, where temporary copies of the OSF files were kept outside the repository; and correcting notebook prose changes the entry's hash and forces a full re-run, which cost 38 minutes.

**Summary** (`summaries/fuentes-guerra-2026-01.md`)

Most of the paper's main findings held up, with the behaviour tested on the authors' separately shared trial tables because the dataset has none. People responded faster when the probe tested the memory at the cued location, accuracy did not differ significantly, and posterior brain responses to the probe showed both reported congruency effects. The cued item's animacy could be decoded after the cue, but the effect began at 168 ms, not 128 ms, and was not significant before the probe, most likely because the authors removed trials and eye components by eye without listing them. Faster evidence accumulation also reproduced, narrowly, but disappears in a model where cueing may also change nondecision time.

## End of run

12 turns, 1 minutes, $0.99 at API prices, result: success.
