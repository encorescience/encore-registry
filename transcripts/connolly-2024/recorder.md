# connolly-2024 · recorder · run 52231665879

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py connolly-2024; ls -la transcripts/connolly-2024 summaries | head -60; wc attempts/connolly-2024-01.yaml claims/connolly-2024.yaml transcripts/connolly-2024/*report.md; python - <<E
import json
d=json.load(open('targets/dandisets.json'))
def f(o):
  if isinstance(o,dict):
    if any('001054' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1))
    for k,v in o.items():
      if '001054' in k: print(k,json.dumps(v,indent=1))
      f(v)
  elif isinstance(o,list):
    for v in o: f(v)
f(d)
E
```

**Agent calls Bash**

```bash
cat attempts/connolly-2024-01.yaml
```

**Agent calls Bash**

```bash
cat claims/connolly-2024.yaml
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/717024f1-87e4-4bc9-9944-53c2e6efa4b5/tool-results/b307stnol.txt

Preview (first 2KB):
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
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/717024f1-87e4-4bc9-9944-53c2e6efa4b5/tool-results/bf9o11dok.txt

Preview (first 2KB):
schema_version: 3
id: connolly-2024-01
datasets:
- archive: dandi
  id: '001054'
  version: 0.240701.1903
  doi: 10.48324/dandi.001054/0.240701.1903
  relation: primary
paper: doi:10.1016/j.heliyon.2024.e34257
date: '2026-12-28'
entry: connolly-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

```
<persisted-output>
Output too large (43.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/717024f1-87e4-4bc9-9944-53c2e6efa4b5/tool-results/b2r3g2ka3.txt

Preview (first 2KB):
# Claims for Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas & Gross (2024),
# "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
# lobe seizures", Heliyon, doi:10.1016/j.heliyon.2024.e34257, tested on DANDI:001054.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as flattened from Europe PMC JATS (PMC11296028), in full, and
# the supplement mmc1.docx: Supplementary Figure 1 and Tables S1 to S5. The docx is the authors'
# manuscript with tracked changes; it was read with insertions kept and deletions left out, and its
# Methods and Results match the article. Figures 3 and 4 were read from the images in the docx.
# Each is there twice: the image under a tracked deletion has other significance marks and was
# not used. No PDF was supplied. Of the dataset, only the archive's title and description were read.
#
# Code. The paper links none. It says only that all analyses were run in SPSS v.27. Where the
# Methods name a procedure and no option, SPSS 27's documented default is the first reading
# (IBM, GENLIN, MODEL and REPEATED subcommands: normal distribution, identity link, independent
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/connolly-2024/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/717024f1-87e4-4bc9-9944-53c2e6efa4b5/tool-results/b6qz2pb2s.txt

Preview (first 2KB):
== transcripts/connolly-2024/author-report.md
I finished steps 1 to 6 for connolly-2024: the entry is written, locked, checked (0 errors) and run, and the handover package is built. All 20 claims are blocked as `data_missing`, because the version the paper cites holds raw traces from only one of the paper's four animals.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `epc-sessions-blocks` | blocked, `data_missing` (partial count below) |
| `gin-sessions-blocks`, `suppfig1-ring-admes-artifact-fluctuation` | blocked: no GIN recordings |
| `table1-gin-seizure-metrics`, four `fig3d-gin-*`, `tables2-gin-other-phase-effects-absent`, `tables4-gin-settings-do-not-differ` | blocked: no GIN recordings, no seizure marks |
| `table2-epc-seizure-metrics`, two `fig4d-epc-*`, `tables2-epc-other-phase-effects-absent`, `tables4-epc-settings-do-not-differ` | blocked: no seizure marks, one of two animals |
| `post-stimulation-decrease-both-cohorts`, `no-therapeutic-effect` | blocked: rest on the claims above |
| `pcn-volume`, `seizure-behaviour`, `fig3c-fig4c-electrode-placement` | blocked: no volumes, behaviour or histology |

**Partial count for `epc-sessions-blocks`:**
- I found the stimulation blocks from their artifacts. The one animal, taken to be EPC 2, has 26 blocks on 8 of 18 recording days.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/717024f1-87e4-4bc9-9944-53c2e6efa4b5/tool-results/b307stnol.txt | head -c 29000
```

```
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
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/717024f1-87e4-4bc9-9944-53c2e6efa4b5/tool-results/b307stnol.txt | tail -c +29001
```

**Agent calls Bash**

```bash
head -c 29000 attempts/connolly-2024-01.yaml
```

```
schema_version: 3
id: connolly-2024-01
datasets:
- archive: dandi
  id: '001054'
  version: 0.240701.1903
  doi: 10.48324/dandi.001054/0.240701.1903
  relation: primary
paper: doi:10.1016/j.heliyon.2024.e34257
date: '2026-12-28'
entry: connolly-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 471 more lines not kept]
```

```
column, so that the README's
band order applies, is counted apart and reproduced. One outcome,
`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an
iteration of the MUA model the same 90 surrogates and weights serve every
sample size. Two are marked seed sensitive. The first verification round
agreed with all 19 outcomes, as did the second; after the second the author
proposed changing `lfp-delta-exceeds-chance` from not reproduced to
reproduced, and a third round reviewed that one claim and agreed. It pins
version 0.251225.2239, the version the paper cites and the only published
one. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,
Drobyshevsky and Linsenmeier, "Assessing chance in neuro-vascular
interactions" (NeuroImage, 2026, 121676), records tissue PO2, single units
and LFP in 43 ten-minute resting state experiments in the barrel cortex of
11 awake rabbits, tests rolling window correlations with PO2 against AAFT
surrogate experiments and a Bayesian estimate of the chance rate, and
reports that 15 of 43 experiments have a Bonferroni-correlated neuron
against about 5 by chance (p_null 0.124), that of seven LFP bands only delta
exceeds chance, that surrogates correlate in every band, that bulk activity
does not track PO2, that a model of MUA needs about 30% or 50% of units
synchronized, and that clusters of participating neurons predict PO2 better
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/connolly-2024-01.yaml; echo; echo =====; head -c 22000 claims/connolly-2024.yaml
```

```
- claim: table2-epc-seizure-metrics
    agrees: true
    outcome: blocked
    reason: No seizure marks (cell 8), and one of two animals is missing (cell 7).
    response: No change.
  - claim: fig3d-gin-ring-time-stim-above-post
    agrees: true
    outcome: blocked
    reason: No GIN recordings and no seizure marks (cells 7, 8).
    response: No change to the outcome. The search for other deposits of the GIN recordings, which the
      notes cited without an output, is now in the notebook (cell finding-animals-missing).
  - claim: fig3d-gin-ring-frequency-stim-above-post
    agrees: true
    outcome: blocked
    reason: No GIN recordings and no seizure marks (cells 7, 8).
    response: No change to the outcome. The search for other deposits of the GIN recordings, which the
      notes cited without an output, is now in the notebook (cell finding-animals-missing).
  - claim: fig3d-gin-ring-frequency-post-below-pre
    agrees: true
    outcome: blocked
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +22001 claims/connolly-2024.yaml
```

```
: mean seizure duration, 31 Hz Wide Ring, pre, mean
    value: 39.57
    tolerance: 3.957
    unit: s
  - quantity: mean seizure duration, 31 Hz Wide Ring, stim, mean
    value: 50.17
    tolerance: 5.017
    unit: s
  - quantity: mean seizure duration, 31 Hz Wide Ring, post, mean
    value: 59.33
    tolerance: 5.933
    unit: s
  - quantity: mean seizure duration, 31 Hz Dual Ring, pre, mean
    value: 39.33
    tolerance: 3.933
    unit: s
  - quantity: mean seizure duration, 31 Hz Dual Ring, stim, mean
    value: 36.69
    tolerance: 3.669
    unit: s
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/connolly-2024/*report.md | head -c 28000
```

```
I finished steps 1 to 6 for connolly-2024: the entry is written, locked, checked (0 errors) and run, and the handover package is built. All 20 claims are blocked as `data_missing`, because the version the paper cites holds raw traces from only one of the paper's four animals.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `epc-sessions-blocks` | blocked, `data_missing` (partial count below) |
| `gin-sessions-blocks`, `suppfig1-ring-admes-artifact-fluctuation` | blocked: no GIN recordings |
| `table1-gin-seizure-metrics`, four `fig3d-gin-*`, `tables2-gin-other-phase-effects-absent`, `tables4-gin-settings-do-not-differ` | blocked: no GIN recordings, no seizure marks |
| `table2-epc-seizure-metrics`, two `fig4d-epc-*`, `tables2-epc-other-phase-effects-absent`, `tables4-epc-settings-do-not-differ` | blocked: no seizure marks, one of two animals |
| `post-stimulation-decrease-both-cohorts`, `no-therapeutic-effect` | blocked: rest on the claims above |
| `pcn-volume`, `seizure-behaviour`, `fig3c-fig4c-electrode-placement` | blocked: no volumes, behaviour or histology |

**Partial count for `epc-sessions-blocks`:**
- I found the stimulation blocks from their artifacts. The one animal, taken to be EPC 2, has 26 blocks on 8 of 18 recording days.
- 23 blocks have a pulse interval of one of the paper's settings: 6 Full ADMES, 4 Ring ADMES and 13 at 31 Hz.
- Each setting has at least 3 blocks if the groups among the 31 Hz blocks are Wide Ring and Dual Ring.
- Adding the other EPC animal from the unpublished draft gives 57 blocks on 18 days, or 45 with the paper's intervals. The paper reports 48 blocks in 16 sessions. This variant decides nothing.

## 2. The dataset
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/connolly-2024/*report.md | tail -c +28001; ls transcripts/connolly-2024 summaries; for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done; git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5
```

```
my own text. The summary of my 12 problems is fair.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Period fixed near 10.5 s | Resolved. Periods of 9 to 12 s are searched, all 26 blocks are at 10.5 s, and the share at 10.0 s is 0.04. The ainp1 trains give the same 26 files (cell 13). |
| 2. 2020-10-30-004 | Resolved. It has 57 trains, 22.0 s start to start, with mixed pulse rates (cell 18). It is not a block of the paper's design. |
| 3. 2021-03-01-006 | Resolved. 21.6 min at 144 pulses per s (cell 18). |
| 4. Days as sessions | Resolved. Stated as an assumption. |
| 5. The 7.0 ms blocks | Resolved as far as the data allow. Measured at 144 per s, plotted, and put to the authors. |
| 6. Groups at 31 Hz | Resolved. Profiles and silhouettes are printed, and the statement is limited to three or four groups. |
| 7. Fragile setting assignment | Resolved. In my synthetic trains with pulses reduced by up to 90%, `pulse_rate` returned 84, 28 and 62 per s in every run. |
| 8. Artifact on all 24 contacts | Resolved. The lowest ratio is 10, on chan36 (cell 14). |
| 9. Duplicates from one chunk | Resolved. All 2505 chunk sizes match in 78 pairs, and all stored bytes match in 10 pairs (cell 10). |
| 10. `snippet` start time | Resolved in the code. |
| 11. Criterion wording | Open. It is a matter for the claims file and is acknowledged in the record. |
| 12. pcn-volume has no criterion | Answered by reference to `docs/protocol.md`, which I was not given. |

**What remains that bears on a conclusion:** nothing that bears on an outcome. For the count of the female, two questions stay open and are stated as open: which 31 Hz blocks are Wide and which Dual, and which days were penicillin sessions. Items 4 and 5 of section 2 should be corrected in the text.
[... 778 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/connolly-2024-01.md <<'E'
# connolly-2024, Connolly et al. 2024

No claim reproduced on the dataset, none partially, none not reproduced and 20
blocked, all for missing data. No outcome rests on an assumption. Both
verification rounds agreed with all 20 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 0.240701.1903, the
version the paper cites and the only published one. The paper, Connolly,
Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas and Gross, "Effects of
acute hippocampal stimulation in the nonhuman primate penicillin model of
temporal lobe seizures" (Heliyon, doi:10.1016/j.heliyon.2024.e34257),
stimulates the hippocampus of four rhesus macaques in two cohorts, GIN (2
animals, 43 blocks) and EPC (2 animals, 48 blocks), during penicillin-induced
seizures, and reports no therapeutic effect of any setting, a lower seizure
frequency after 7 Hz Ring ADMES in both cohorts and a higher one during 7 Hz
Full ADMES in the EPC cohort. The claims were written from the version of
record and the supplement; the paper links no code. The seizure claims could not
be tested, as the version holds only the female of the EPC cohort and no file
marks a seizure; the paper had seizures marked by hand and gives no detection
rule, so no detector was run. The claims on penicillin volume, behaviour and
histology have no data either. Only `epc-sessions-blocks` could be computed in
part, from the stimulation artifact: the female, taken to be EPC 2, has 26
blocks on 8 of 18 recording days, 23 of them at the pulse rate of one of the
paper's settings (6 of 7 Hz Full ADMES, 4 of 7 Hz Ring ADMES and 13 at 31 Hz),
where the paper's tables imply between 21 and 25 for that animal. Which 31 Hz
blocks are Wide Ring and which Dual Ring cannot be told, nor which days had
penicillin. With the male of the unpublished draft there are 57 blocks on 18
days, or 45 at the paper's pulse rates, against 48 blocks in 16 sessions; this
variant decides nothing. Round 1 found that the block finder saw only train
periods near 10.5 s, that some stimulation was not explained or listed, that
settings were assigned by a fragile measure and that the draft's duplicates
rested on one stored chunk per file; in reply periods of 9 to 12 s were
searched, settings were assigned by pulse rate and all chunk sizes were
compared, and the counts did not change. Round 2 found sentences the outputs did
not support or that were too broad, among them a search of DANDI and Zenodo for
the GIN recordings that no cell showed and a statement on the analog inputs that
holds only for some files, which were corrected. The author asked a reader no
questions. The author's work ran from 01:21 to 01:54 UTC, and the notebook ran in
311 s at first and 325 s at the end. Two exploratory scripts failed on files that
split the recording into several series, which the helper now handles.

In the draft, 78 recordings are deposited twice, as subject Dory and as subject
EPCNHP2, with the same start time, length and stored size of every chunk, and
with all stored bytes the same in the 10 pairs read whole, so counting subjects
by name gives three animals where there are two (critical); the published version
has no copies. The recordings of the GIN cohort are in neither the published
version nor the draft, though the dandiset's description covers both cohorts
(major). The published version has one of the two EPC animals; the draft adds the
male, with 107 files from 14 days (major). No file holds seizure onsets and
offsets, the start and end of stimulation, the setting or penicillin injections,
and the session descriptions are empty, so the seizure results cannot be computed
from the dandiset (major). Electrode locations are all unknown and nothing maps
channels to the contacts and rings of the two electrodes or says what the other
channels recorded (major). The files do not say which recordings the paper used
(major): 10 of the 18 days have no block of the paper's design, and some files
hold stimulation the paper does not describe, among it three blocks with 144
pulses per s, four files with stimulation that runs without a pause for 11 to 28
min, and trains that start every 22 s or every 20 s. Trains start every 10.5 s,
where the paper says 5 s on and 5 s off, so 120 trains take 21 min and not 20
(minor), and the dandiset's metadata does not name the paper (minor). In the
paper, the headings of time spent in seizure and of mean seizure duration are
swapped in Table S5, whose 2.20 seizures per min for EPC 1 does not fit the
pooled 0.18 of Table 2, and the abstract gives the rise in seizure frequency with
7 Hz Full ADMES against post-stimulation where the Results give it against
pre-stimulation. The questions put to the paper's authors are what the cluster
and working correlation of the GEE were, how seizures that cross a period
boundary and periods with no seizure were counted, which days were the 16 EPC
penicillin sessions and which blocks the 48 analysed, which 31 Hz blocks were
Wide Ring and which Dual Ring, what the stimulation with 144 pulses per s and the
mixed trains of 2020-10-30 were, and what the analog inputs record.

The author's points on the protocol: a count criterion read literally gives not
reproduced when an animal is missing from the deposit, and the claim was blocked
with the partial count recorded; it does not say whether `data_missing` applies
when an unpublished draft has the data, and the published version was pinned with
the draft as a variant only; `versions` and `fixed_in` expect version names, and
`draft` was written; the severity rules do not cover a problem found only in a
draft, and the duplicates were rated critical by the listed example; there is no
field for partial results on a blocked claim, so they are in the notes; and it
does not say whether to build a detector when hand-made event marks are missing,
and none was run, as the claims file says the marks are needed.
E
cat > summaries/connolly-2024-01.md <<'E'
None of the paper's main findings could be tested in this data. They are that no hippocampal stimulation setting had a therapeutic effect on penicillin-induced seizures in macaques, that seizures became less frequent after 7 Hz Ring ADMES in both cohorts, and that they became more frequent during 7 Hz Full ADMES in the EPC cohort. The published dataset holds recordings from only one of the paper's four animals, and no file marks when seizures occurred. The paper had seizures marked by hand and gives no detection rule, so the agent did not substitute its own detector. Stimulation blocks could be counted for the one animal, but that does not test any effect on seizures.
E
wc -w summaries/connolly-2024-01.md; awk 'length>81' docs/pilot-notes/connolly-2024-01.md; grep -nE '—|rather|\*\*' docs/pilot-notes/connolly-2024-01.md summaries/connolly-2024-01.md; git status --short
```

```
115 summaries/connolly-2024-01.md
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
?? docs/pilot-notes/connolly-2024-01.md
?? scripts
?? summaries/connolly-2024-01.md
```

**Agent**

# connolly-2024, Connolly et al. 2024

No claim reproduced on the dataset, none partially, none not reproduced and 20 blocked, all for missing data. No outcome rests on an assumption. Both verification rounds agreed with all 20 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 0.240701.1903, the version the paper cites and the only published one. The paper, Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas and Gross, "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal lobe seizures" (Heliyon, doi:10.1016/j.heliyon.2024.e34257), stimulates the hippocampus of four rhesus macaques in two cohorts, GIN (2 animals, 43 blocks) and EPC (2 animals, 48 blocks), during penicillin-induced seizures, and reports no therapeutic effect of any setting, a lower seizure frequency after 7 Hz Ring ADMES in both cohorts and a higher one during 7 Hz Full ADMES in the EPC cohort. The claims were written from the version of record and the supplement; the paper links no code. The seizure claims could not be tested, as the version holds only the female of the EPC cohort and no file marks a seizure; the paper had seizures marked by hand and gives no detection rule, so no detector was run. The claims on penicillin volume, behaviour and histology have no data either. Only `epc-sessions-blocks` could be computed in part, from the stimulation artifact: the female, taken to be EPC 2, has 26 blocks on 8 of 18 recording days, 23 of them at the pulse rate of one of the paper's settings (6 of 7 Hz Full ADMES, 4 of 7 Hz Ring ADMES and 13 at 31 Hz), where the paper's tables imply between 21 and 25 for that animal. Which 31 Hz blocks are Wide Ring and which Dual Ring cannot be told, nor which days had penicillin. With the male of the unpublished draft there are 57 blocks on 18 days, or 45 at the paper's pulse rates, against 48 blocks in 16 sessions; this variant decides nothing. Round 1 found that the block finder saw only train periods near 10.5 s, that some stimulation was not explained or listed, that settings were assigned by a fragile measure and that the draft's duplicates rested on one stored chunk per file; in reply periods of 9 to 12 s were searched, settings were assigned by pulse rate and all chunk sizes were compared, and the counts did not change. Round 2 found sentences the outputs did not support or that were too broad, among them a search of DANDI and Zenodo for the GIN recordings that no cell showed and a statement on the analog inputs that holds only for some files, which were corrected. The author asked a reader no questions. The author's work ran from 01:21 to 01:54 UTC, and the notebook ran in 311 s at first and 325 s at the end. Two exploratory scripts failed on files that split the recording into several series, which the helper now handles.

In the draft, 78 recordings are deposited twice, as subject Dory and as subject EPCNHP2, with the same start time, length and stored size of every chunk, and with all stored bytes the same in the 10 pairs read whole, so counting subjects by name gives three animals where there are two (critical); the published version has no copies. The recordings of the GIN cohort are in neither the published version nor the draft, though the dandiset's description covers both cohorts (major). The published version has one of the two EPC animals; the draft adds the male, with 107 files from 14 days (major). No file holds seizure onsets and offsets, the start and end of stimulation, the setting or penicillin injections, and the session descriptions are empty, so the seizure results cannot be computed from the dandiset (major). Electrode locations are all unknown and nothing maps channels to the contacts and rings of the two electrodes or says what the other channels recorded (major). The files do not say which recordings the paper used (major): 10 of the 18 days have no block of the paper's design, and some files hold stimulation the paper does not describe, among it three blocks with 144 pulses per s, four files with stimulation that runs without a pause for 11 to 28 min, and trains that start every 22 s or every 20 s. Trains start every 10.5 s, where the paper says 5 s on and 5 s off, so 120 trains take 21 min and not 20 (minor), and the dandiset's metadata does not name the paper (minor). In the paper, the headings of time spent in seizure and of mean seizure duration are swapped in Table S5, whose 2.20 seizures per min for EPC 1 does not fit the pooled 0.18 of Table 2, and the abstract gives the rise in seizure frequency with 7 Hz Full ADMES against post-stimulation where the Results give it against pre-stimulation. The questions put to the paper's authors are what the cluster and working correlation of the GEE were, how seizures that cross a period boundary and periods with no seizure were counted, which days were the 16 EPC penicillin sessions and which blocks the 48 analysed, which 31 Hz blocks were Wide Ring and which Dual Ring, what the stimulation with 144 pulses per s and the mixed trains of 2020-10-30 were, and what the analog inputs record.

The author's points on the protocol: a count criterion read literally gives not reproduced when an animal is missing from the deposit, and the claim was blocked with the partial count recorded; it does not say whether `data_missing` applies when an unpublished draft has the data, and the published version was pinned with the draft as a variant only; `versions` and `fixed_in` expect version names, and `draft` was written; the severity rules do not cover a problem found only in a draft, and the duplicates were rated critical by the listed example; there is no field for partial results on a blocked claim, so they are in the notes; and it does not say whether to build a detector when hand-made event marks are missing, and none was run, as the claims file says the marks are needed.

## Summary

None of the paper's main findings could be tested in this data. They are that no hippocampal stimulation setting had a therapeutic effect on penicillin-induced seizures in macaques, that seizures became less frequent after 7 Hz Ring ADMES in both cohorts, and that they became more frequent during 7 Hz Full ADMES in the EPC cohort. The published dataset holds recordings from only one of the paper's four animals, and no file marks when seizures occurred. The paper had seizures marked by hand and gives no detection rule, so the agent did not substitute its own detector. Stimulation blocks could be counted for the one animal, but that does not test any effect on seizures.

## End of run

13 turns, 1 minutes, $0.85 at API prices, result: success.
