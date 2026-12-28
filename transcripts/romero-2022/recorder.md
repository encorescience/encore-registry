# romero-2022 · recorder · run 52159283971

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py romero-2022; ls -la transcripts/romero-2022 summaries | head -60; for f in $(ls summaries/*.md | tail -3); do echo "== $f"; cat $f; done; grep -n -B12 -A25 'ns1rn8pvr' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/romero-2022-01.yaml
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/bcbhct95m.txt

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
Output too large (71.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/bvxtv62oo.txt

Preview (first 2KB):
schema_version: 3
id: romero-2022-01
datasets:
  - archive: dryad
    id: ns1rn8pvr
    version: '203399'
    doi: 10.5061/dryad.ns1rn8pvr
    relation: primary
paper: doi:10.7554/elife.65536
date: '2026-12-27'
entry: romero-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/romero-2022.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/romero-2022/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (54.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/b964u6bf4.txt

Preview (first 2KB):
# Claims for Romero, Merken, Janssen & Davare (2022), "Neural effects of continuous theta-burst
# stimulation in macaque parietal neurons", eLife, doi:10.7554/elife.65536.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text (PubMed Central JATS XML, PMC9470151, flattened),
# with the Results, Methods, Tables 1 and 2, all legends and the legend of Figure 4 - figure
# supplement 1. That figure supplement is the only supplement the text cites. No PDF was
# supplied, so no figure image was seen. Whatever only a figure shows (which epochs carry
# asterisks, axis ranges) is not used here and is said to be unseen where it matters.
# The dataset's title and description on Dryad were read, and none of its files. The
# description says the files used to build the final graphs are there, and that the filtered
# continuous raw signal is not, for its size, and can be shared on demand.
#
# Code: the paper links to no repository. The Methods say only "code availability: DRYAD
# database", so the code, if any, is among the files of the dataset, which a reader may not
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/b2sj10bfu.txt

Preview (first 2KB):
== transcripts/romero-2022/author-report.md
The attempt is recorded and handed over, but it is mostly blocked: 26 of 30 claims are blocked and 4 are not reproduced. **Only 100 of the version's 226 files had been staged, although the task said all were there.** The 126 missing files are all monkey Y's; Dryad lists them, so this is a fault of the run, not of the dataset. The cause is probably Dryad's limit of 100 downloads an hour. I did not try to fetch them.

**Stage the remaining files and re-run the author step before verification.** The notebook groups neurons by what is staged, so it will then cover both monkeys. The conclusions and the record would still need rewriting.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `stms-responsive-neurons` | Not reproduced | 22 of monkey A's 35 recordings pass (16 to 22 over the readings); at least 31.5 needed |
| `fig2a-immediate-reduction-recovery` | Not reproduced, on an assumption | Drop and recovery are there, but the 60 min response is above pre (p = 0.042). Without baseline subtraction it is reproduced |
| `fig2b-delayed-reduction-hyperexcitability` | Not reproduced | The 40 min increase is not significant under any of six readings (p = 0.14 to 0.47) |
| `figs4-effect-similar-in-both-monkeys` | Not reproduced | Monkey A's largest reduction is 51.2% at 20 min; the paper gives 29% at 40 min. No reading is within tolerance |
| `fig3b-waveform-stable` | Blocked, `data_missing` | The raw signal was not deposited |
| The other 25 claims | Blocked, `other` | Monkey Y not staged; monkey A's partial results are given for all but `fig3a-growing-reduction-no-recovery` |

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results; wc -c $D/*; head -c 28000 $D/bcbhct95m.txt
```

```
32478 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/b2sj10bfu.txt
 55967 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/b964u6bf4.txt
 44785 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/bcbhct95m.txt
 73355 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results/bvxtv62oo.txt
206585 total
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
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results; tail -c +28001 $D/bcbhct95m.txt
```

```
h the S1 Data sheet under `paper/`, which was streamed from the
journal by its DOI; the entry check flags `tifffile.imread` as reading an image
when the file is a data volume, so only its shape was read; it does not cover
the paper's code fixing a visual judgement for one fly only, and those labels
were taken as an assumption; it gives no rule for how far below 60 min a
`too_large` estimate must be, when the estimate varied from 55 to 75 min between
runs; and it has no category for an outside source the paper needs, the
template, when the paired files that would make it usable are missing, so those
claims were blocked as `metadata_insufficient`.
== docs/pilot-notes/alasfour-2024-01.md
# alasfour-2024, Alasfour et al. 2024

One claim reproduced on the dataset and one not reproduced; the 28 claims that
also use the electrode-to-ROI projection matrices of Peterson et al. (2021a) on
Figshare (`with_inputs`) are counted apart, with 19 reproduced and 9 partially
reproduced, and the link claim `roi-projection-link`, which the author added,
is partially reproduced. No claim is blocked. 28 outcomes rest on an
assumption, the main reading of the details the paper leaves open, and many on
a criterion met under few of the readings. The first verification round agreed
with all 31 outcomes but raised problems that bore on them; in reply three
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results; head -c 28000 $D/b2sj10bfu.txt
```

```
== transcripts/romero-2022/author-report.md
The attempt is recorded and handed over, but it is mostly blocked: 26 of 30 claims are blocked and 4 are not reproduced. **Only 100 of the version's 226 files had been staged, although the task said all were there.** The 126 missing files are all monkey Y's; Dryad lists them, so this is a fault of the run, not of the dataset. The cause is probably Dryad's limit of 100 downloads an hour. I did not try to fetch them.

**Stage the remaining files and re-run the author step before verification.** The notebook groups neurons by what is staged, so it will then cover both monkeys. The conclusions and the record would still need rewriting.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `stms-responsive-neurons` | Not reproduced | 22 of monkey A's 35 recordings pass (16 to 22 over the readings); at least 31.5 needed |
| `fig2a-immediate-reduction-recovery` | Not reproduced, on an assumption | Drop and recovery are there, but the 60 min response is above pre (p = 0.042). Without baseline subtraction it is reproduced |
| `fig2b-delayed-reduction-hyperexcitability` | Not reproduced | The 40 min increase is not significant under any of six readings (p = 0.14 to 0.47) |
| `figs4-effect-similar-in-both-monkeys` | Not reproduced | Monkey A's largest reduction is 51.2% at 20 min; the paper gives 29% at 40 min. No reading is within tolerance |
| `fig3b-waveform-stable` | Blocked, `data_missing` | The raw signal was not deposited |
| The other 25 claims | Blocked, `other` | Monkey Y not staged; monkey A's partial results are given for all but `fig3a-growing-reduction-no-recovery` |

I decided `stms-responsive-neurons` and `figs4-effect-similar-in-both-monkeys` on monkey A alone. Their criteria need each monkey's value to match, so monkey Y's files cannot change them.

## 2. The dataset, assumptions and questions

[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c17ebd80-6ae1-402f-a009-fdb45c8dbdaa/tool-results; tail -c +28001 $D/b2sj10bfu.txt
```

```
"Figure 2A's is reproduced if the baseline is not subtracted".
   - This holds in only one of the six unsubtracted readings: 12 ms alignment, 0 to 40 ms (cell 21). The other five give three "partially" and two "not reproduced".
   - The Figure 2B sentences in the README and cell 48, and "Epochs per file with a response not net of baseline would make the claim partially reproduced" in the record, also omit the 12 ms alignment they need (cell 26).
   - The net response in 12 to 40 ms also gives "partially" with epochs per file. Missing subtraction is therefore not the only route.
3. **figs4, omission.** The record and cell 36 give 31.6% for the 32 neurons with every epoch, without saying that this is within 26.1 to 31.9% (cell 34).
   - Cell 36 also says "no reading puts it within 26.1 to 31.9%". That is true only for the 34-neuron set.
   - The outcome need not change, as this is one non-adopted reading in a subset.
4. **README:** "A run with every file staged can test them, with the same notebook."
   - Not supported. No cell tests fig3a, no blocked claim has verdict code, and the normalised response that fig8 needs is not computed (cell 46 prints unnormalised rates).
5. **README, checks made:** "file clocks against the times in the file names." No cell prints this comparison. Cell 17 prints only the two clock restarts.
6. **Clock restart finding (finding 10).** "The clock restarts within two of monkey A's recordings in the hour after cTBS".
   - For 21_03_18 the restart falls between the pre-cTBS file and the first post-cTBS file (cell 17), not within the hour after cTBS.
7. **Missing epochs finding (finding 4).** "has 23 min of recording after cTBS" is not printed. Cell 13 prints trial counts only. The "about 27" min can be derived from cells 14 and 17.
8. **Pulse time finding (finding 11).** "spikes are absent from about 4 ms before to 7 ms after light onset, apart from a few near 4 ms".
   - The empty bins are -3 to 3 ms and 6 ms (cell 7). The 4 ms bin holds 11 
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,2000p attempts/romero-2022-01.yaml | head -c 28000
```

```
schema_version: 3
id: romero-2022-01
datasets:
  - archive: dryad
    id: ns1rn8pvr
    version: '203399'
    doi: 10.5061/dryad.ns1rn8pvr
    relation: primary
paper: doi:10.7554/elife.65536
date: '2026-12-27'
entry: romero-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/romero-2022-01.yaml | head -c 28000
```

```
ndow is placed at the pre-cTBS
      peak, so part of the fall is expected from selecting the peak.
  - claim: fig7b-task-neurons-stms-reduced
    outcome: blocked
    blocked_by: other
    notebook: reproduce_romero_2022.ipynb
    output: partial-task
    notes: Not tested. 126 of the version's 226 files, all monkey Y's, had not been staged for this run, although
      Dryad lists them, so this is a limit of the run and not of the dataset. Partial result, which decides
      nothing. In monkey A's 12 neurons named for Figure 7 the sTMS response is 22.7 before and 7.6 spikes/s
      at 30 min (rank sum p = 0.100, signed rank p < 0.001).
  - claim: fig8-most-neurons-reduced-at-90-min
    outcome: blocked
    blocked_by: other
    notebook: reproduce_romero_2022.ipynb
    output: partial-beyond-1h
    notes: Not tested. 126 of the version's 226 files, all monkey Y's, had not been staged for this run, although
      Dryad lists them, so this is a limit of the run and not of the dataset. Partial result, which decides
      nothing. In monkey A 3 of 18 neurons are significantly reduced at 80 to 90 min (adopted reading), and
      3 to 5 over the twelve readings.
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/romero-2022-01.yaml
```

```
account, so nothing could be tested. Outcome unchanged; the block stays recorded as a limit
          of the run.
      - claim: no-recovery-at-2-hr
        agrees: true
        outcome: blocked
        reason: Not staged, like the other claims that need the pooled neurons. Monkey Y's files are on Dryad.
        response: The files were still not staged for this revision (100 of 226), and Dryad gives them only
          to an account, so nothing could be tested. Outcome unchanged; the block stays recorded as a limit
          of the run.
  - date: '2026-12-27'
    kind: agent
    by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
    reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary,
      and the attempt record, README and claims file. The verifier worked from the printed outputs and re-ran
      nothing. Its report is transcripts/romero-2022/verifier-2-report.md. It found no misreading of the paper
      in the claims file that changes a tested claim. No finding is rated critical, so the round has none to
      record, and it would raise none to critical. It rates finding 3 (a file listed for two neurons) major,
      as the record does, and would rate finding 8 (condition code) major once corrected, because following
      the README literally swaps the trial type; finding 8 is now corrected and major. It listed sentences
      the outputs do not support. Those on a claim are answered under it. The others are answered here. Finding
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/romero-2022.yaml
```

```
# Claims for Romero, Merken, Janssen & Davare (2022), "Neural effects of continuous theta-burst
# stimulation in macaque parietal neurons", eLife, doi:10.7554/elife.65536.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text (PubMed Central JATS XML, PMC9470151, flattened),
# with the Results, Methods, Tables 1 and 2, all legends and the legend of Figure 4 - figure
# supplement 1. That figure supplement is the only supplement the text cites. No PDF was
# supplied, so no figure image was seen. Whatever only a figure shows (which epochs carry
# asterisks, axis ranges) is not used here and is said to be unseen where it matters.
# The dataset's title and description on Dryad were read, and none of its files. The
# description says the files used to build the final graphs are there, and that the filtered
# continuous raw signal is not, for its size, and can be shared on demand.
#
# Code: the paper links to no repository. The Methods say only "code availability: DRYAD
# database", so the code, if any, is among the files of the dataset, which a reader may not
# open. It was NOT read. Details called open below are open in the text. Where the deposited
# code settles one of them, the code is the paper's own and comes next after the Methods, so
# the author follows it and cites it.
#
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/romero-2022.yaml
```

```
s. The three shares do not fit the 47% exactly. 47% of 86 is 40
    neurons, and no whole numbers adding to 40 round to 91, 6 and 3% (32 to 35 neurons would), so
    the number of neurons behind them is unclear and is reported.
- id: baseline-hyperexcitable-at-least-once
  statement: In 44% of the neurons baseline activity was significantly increased in at least one epoch
    after cTBS.
  source: Results, Population analysis, paragraph 5
  quote: Significant increases in baseline activity were also not uncommon, since 44% of the neurons
    showed hyperexcitability in at least one epoch post-cTBS
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with a significantly increased baseline in at least one epoch
    value: 44
    tolerance: 4.4
    unit: percent
  criterion: As table1-hyperexcitability-baseline, over the six 10 min epochs, a significant increase
    in at least one. Whether the count is corrected is not said; the readings are uncorrected p <
    0.05 (best supported, as for the counts in the text) and Bonferroni (O6). Reproduced when the
    percentage is within tolerance under one reading, with O4.
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -n -i -A25 'ns1rn8pvr\|romero' targets/dandisets.json | cut -c1-600 | head -60; grep -rli 'ns1rn8pvr' targets | head; python3 -I -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d),list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-1500; cat summaries/README.md; ls docs/pilot-notes | grep -i romero; grep -l "126\|staged" docs/pilot-notes/*.md | head
```

```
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
reuse_datasets.json
sparc.json
zenodo.json
targets/dryad.json
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B8 -A25 'ns1rn8pvr' targets/dryad.json | cut -c1-500; grep -c catalystneuro targets/dryad.json targets/dandisets.json; cat summaries/armstrong-2026-01.md summaries/bouchard-2013-01.md; grep -n "staged" docs/pilot-notes/{armstrong-2026,azimi-2020,brudner-2026}-01.md; git status --short
```

```
5891-     "relation": "primary_article",
5892-     "resource_type": "JournalArticle",
5893-     "preprint": false
5894-    }
5895-   ],
5896-   "catalystneuro": []
5897-  },
5898-  {
5899:   "id": "ns1rn8pvr",
5900-   "name": "Neural effects of continuous theta-burst stimulation in macaque parietal neurons",
5901:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.ns1rn8pvr",
5902:   "doi": "10.5061/dryad.ns1rn8pvr",
5903-   "published_version": "203399",
5904-   "version_number": 6,
5905-   "published": "2022-10-27",
5906-   "license": "https://spdx.org/licenses/CC0-1.0.html",
5907-   "asset_count": 100,
5908-   "size_gb": 0.0569,
5909-   "data_standards": [
5910-    "mat"
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I -c "
import json
t=[x for x in json.load(open('targets/dryad.json'))['targets'] if x['id']=='ns1rn8pvr'][0]
print({k:v for k,v in t.items() if k!='files'}, len(t['files']), {f['path'][:4] for f in t['files']}, sum(f['path'].startswith('Yetti') for f in t['files']), sum(f['size'] for f in t['files']))"
cat > docs/pilot-notes/romero-2022-01.md <<'E'
# romero-2022, Romero et al. 2022

No claim reproduced on the dataset, none partially, four not reproduced and 26
blocked, 25 of them because of the run and not the dataset: only 100 of the
version's 226 files had been staged, and the 126 missing are all monkey Y's,
which Dryad lists. The other, `fig3b-waveform-stable`, is blocked for missing
data, as the raw signal was not deposited. Two outcomes rest on an assumption,
`fig2a-immediate-reduction-recovery` and
`fig2b-delayed-reduction-hyperexcitability`, on how the response is measured,
aligned and, for the second, cut into epochs. Both verification rounds agreed
with all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 203399. The paper, Romero, Merken, Janssen and
Davare, "Neural effects of continuous theta-burst stimulation in macaque
parietal neurons" (eLife, doi:10.7554/elife.65536), records 86 neurons in
parietal area PFG of two monkeys (51 in Y, 35 in A) before and after continuous
theta-burst stimulation (cTBS), and reports that the response to single-pulse
TMS (sTMS) falls by 24% on average in the first 10 min and by 32% at 30 to 50
min, that nearly all neurons are affected by 60 min, that almost half are
hyperexcitable at some point, and that the reduction lasts to 90 min and beyond.
The claims were written from the version of record without its figures, and the
paper's code, said to be in the deposit, is not there. The claims that pool the
two monkeys could not be tested; what could be were the example neurons of
Figure 2 and two claims that monkey A's value settles alone, as their criteria
need each monkey's value to match. Of monkey A's 35 recordings, 22 respond
significantly to sTMS (15 to 22 over twelve readings), where at least 31.5 are
needed. The deposited recordings before cTBS are shorter than described, which
lowers the power, but 19 of the 25 with 20 or more stimulation trials pass. The
Figure 2A neuron shows the drop and the recovery, and fails because its response
at 60 min is above the level before cTBS (p = 0.042); without subtracting the
baseline, in the same window and alignment, the claim is reproduced. The Figure
2B neuron is not significantly hyperexcitable at 40 min (p = 0.22, printed
0.025). Its claim is partially reproduced in 5 of 72 combinations of reading and
epochs, one of them the nearest to the printed values, and the outcome rests on
the net response the Methods define. Monkey A's largest reduction is 51.2% at 20
min against 29% at 40 min, and none of 168 combinations is within tolerance for
its 34 neurons with data after cTBS, though one reading is in two subsets of
them (31.6 and 31.2%). Partial results for monkey A are recorded for 24 of the
blocked claims and decide nothing, though the 99% of neurons changed at 60 min
is already out of reach, as the pooled share could be at most 79.1% against the
89.1% needed. Round 1 found that the adopted alignment, 12 ms after light onset
as in the deposit's README, conflicts with the gap the removed pulse artifact
leaves around light onset, that epoch boundaries had not been varied for Figure
2B and that "cannot change the outcome" was too strong for the comparison of the
monkeys; in reply the readings went from 6 to 12, five other ways of cutting
epochs were run and the Figure 2B outcome was marked as assumed. Round 2 found
that the evidence against the adopted epochs was understated, that the Figure 2A
neuron's file is also listed as recorded after cTBS for another neuron, and that
the finding on the condition code was wrong; all were corrected and no outcome
changed. The author asked a reader no questions. The notebook ran in about 21 s
at first and 30 s after round 1. Nothing failed apart from the staging, which
was still at 100 files in both revisions; testing the 25 claims needs the other
126 files and additional code in a new attempt.

No file records when cTBS was given, although every result is by minutes from it
(major): the gap between the last trial before and the first after is 1.2 to
52.3 min in monkey A (median 10.9), so the 10 min epochs may be misplaced. The
README defines the condition as the stored code plus 1, with 1 for stimulation,
but the files hold codes 2 and 0, so following it selects the 36,038
no-stimulation trials and none of the 7,220 stimulation trials; the stimulator
type field shows which are which (major). AbuStim_70C_10_04_18_17h18 is listed
both as a post-cTBS file of one neuron and as the pre-cTBS file of another
(major). The README names four files that the version does not hold, one of them
the only post-cTBS file of a monkey A neuron (major). The files hold spike times
only, so the waveforms of Figures 3B and 8B cannot be checked (major). In
monkey A 7 to 15 of 33 neurons have a changed sTMS response at 60 min, where
Table 1 prints 35 of 35; the method or trials behind the table may differ from
those described, or the attempt's reading of them may (major). The other
findings on the data are minor. Monkey A's pre-cTBS files last a median of 10.3
min, where the paper describes 20, and four of its 35 pre-cTBS recordings were
made after a post-cTBS recording of the same day, so their starting level may
carry over from an earlier cTBS. Two neurons lack part of the hour after cTBS,
and the clock restarts between two files of two neurons with nothing in the
files to say so. The README's lists do not give the paper's counts of neurons,
with 52 pre-cTBS recordings of monkey Y against 51. It puts the effective
stimulation 12 ms after light onset, which is about the end of the removed
artifact and not the time of the pulse, and it does not say which of three
recordings is which panel of Figures 2 and 3; the one nearest to Figure 2A's
values responds to light, where the paper says its neuron did not. In the paper,
z = -2.61 for Figure 2B at 60 min is printed with p = 0.08, where that z gives
0.009. The questions put to the paper's authors are which window, alignment and
baseline subtraction gave the z values of the example neurons, whether the 10
min epochs were counted from cTBS or from the start of each file, and whether
the p of 0.08 is a misprint.

The author's points on the protocol: incomplete staging has no block reason, and
`other` was used, as `data_missing` would wrongly blame the dataset; it does not
say what to do when part of the data settles a claim, and a claim was decided
only when no value of the missing data could change its outcome; `measured`
needs one value per expected value, and was left out where monkey Y's were not
obtained; a threshold the paper does not state can decide a claim that is mostly
there, as in Figure 2A, where the criterion was applied as written; the claims
file did not foresee the README's 12 ms realignment, which was adopted as the
paper's own code with light onset as the other reading; the rule of the nearest
z values picked a neuron the README does not name for Figure 2B, and the
README's was used with the other as a variant, which fails too; and a mismatch
between the files and the paper has no finding kind of its own, so `other`,
about the data, was used.
E
cat > summaries/romero-2022-01.md <<'E'
Whether theta-burst stimulation lowers the excitability of parietal neurons for an hour or more could not be tested as the paper reports it, because this run had only one of the two monkeys' files. The missing files are on Dryad, so this is a limit of the run and not of the dataset. In the monkey available, the response to single TMS pulses did fall, but by 51% at most against the reported 29%. One example neuron showed the reported drop and recovery but overshot its starting level at one hour, and another's later hyperexcitability was not significant at 40 min; both results depend on analysis details the paper leaves open. Claims about baseline activity, object responses and effects beyond an hour remain untested.
E
wc -w summaries/romero-2022-01.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/romero-2022-01.md summaries/romero-2022-01.md; grep -c 'output: partial' attempts/romero-2022-01.yaml; awk 'length>80' docs/pilot-notes/romero-2022-01.md; git status --short docs summaries
```

```
{'id': 'ns1rn8pvr', 'name': 'Neural effects of continuous theta-burst stimulation in macaque parietal neurons', 'url': 'https://datadryad.org/dataset/doi:10.5061/dryad.ns1rn8pvr', 'doi': '10.5061/dryad.ns1rn8pvr', 'published_version': '203399', 'version_number': 6, 'published': '2022-10-27', 'license': 'https://spdx.org/licenses/CC0-1.0.html', 'asset_count': 100, 'size_gb': 0.0569, 'data_standards': ['mat'], 'readme': True, 'code': [], 'species': [], 'approaches': [], 'keywords': ['cTBS', 'single unit', 'monkey'], 'papers': [{'doi': '10.1101/2020.12.07.414482', 'title': 'Neural effects of continuous theta-burst stimulation in macaque parietal neurons', 'relation': 'preprint', 'resource_type': 'Preprint', 'preprint': True}, {'doi': '10.7554/elife.65536', 'title': 'Neural effects of continuous theta-burst stimulation in macaque parietal neurons', 'relation': 'primary_article', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []} 100 {'READ', 'Yett', 'AbuS'} 4 16257949
124 summaries/romero-2022-01.md
25
?? docs/pilot-notes/romero-2022-01.md
?? summaries/romero-2022-01.md
```

**Agent**

Both files are written. The summary is a few words over the limit, so I'm trimming it, then I'll print both.

**Agent calls Bash**

```bash
cat > summaries/romero-2022-01.md <<'E'
Whether theta-burst stimulation lowers the excitability of parietal neurons for an hour or more could not be tested as the paper reports it, because this run lacked nearly all of one monkey's files. Those files are on Dryad, so this is a limit of the run, not of the dataset. In the other monkey the response to single TMS pulses did fall, but by 51.2% at most against the reported 29%. One example neuron showed the reported drop and recovery but overshot its starting level at one hour, and another's later hyperexcitability was not significant; both results depend on analysis details the paper leaves open. Findings on baseline activity and object responses remain untested.
E
wc -w summaries/romero-2022-01.md; cat docs/pilot-notes/romero-2022-01.md; git status --short docs summaries
```

```
114 summaries/romero-2022-01.md
# romero-2022, Romero et al. 2022

No claim reproduced on the dataset, none partially, four not reproduced and 26
blocked, 25 of them because of the run and not the dataset: only 100 of the
version's 226 files had been staged, and the 126 missing are all monkey Y's,
which Dryad lists. The other, `fig3b-waveform-stable`, is blocked for missing
data, as the raw signal was not deposited. Two outcomes rest on an assumption,
`fig2a-immediate-reduction-recovery` and
`fig2b-delayed-reduction-hyperexcitability`, on how the response is measured,
aligned and, for the second, cut into epochs. Both verification rounds agreed
with all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 203399. The paper, Romero, Merken, Janssen and
Davare, "Neural effects of continuous theta-burst stimulation in macaque
parietal neurons" (eLife, doi:10.7554/elife.65536), records 86 neurons in
parietal area PFG of two monkeys (51 in Y, 35 in A) before and after continuous
theta-burst stimulation (cTBS), and reports that the response to single-pulse
TMS (sTMS) falls by 24% on average in the first 10 min and by 32% at 30 to 50
min, that nearly all neurons are affected by 60 min, that almost half are
hyperexcitable at some point, and that the reduction lasts to 90 min and beyond.
[... 80 more lines not kept]
```

**Agent**

# romero-2022, Romero et al. 2022

No claim reproduced on the dataset, none partially, four not reproduced and 26 blocked, 25 of them because of the run and not the dataset: only 100 of the version's 226 files had been staged, and the 126 missing are all monkey Y's, which Dryad lists. The other, `fig3b-waveform-stable`, is blocked for missing data, as the raw signal was not deposited. Two outcomes rest on an assumption, `fig2a-immediate-reduction-recovery` and `fig2b-delayed-reduction-hyperexcitability`, on how the response is measured, aligned and, for the second, cut into epochs. Both verification rounds agreed with all 30 outcomes and nothing was proposed after the second, so there was no third round. It pins version 203399. The paper, Romero, Merken, Janssen and Davare, "Neural effects of continuous theta-burst stimulation in macaque parietal neurons" (eLife, doi:10.7554/elife.65536), records 86 neurons in parietal area PFG of two monkeys (51 in Y, 35 in A) before and after continuous theta-burst stimulation (cTBS), and reports that the response to single-pulse TMS (sTMS) falls by 24% on average in the first 10 min and by 32% at 30 to 50 min, that nearly all neurons are affected by 60 min, that almost half are hyperexcitable at some point, and that the reduction lasts to 90 min and beyond. The claims were written from the version of record without its figures, and the paper's code, said to be in the deposit, is not there. The claims that pool the two monkeys could not be tested; what could be were the example neurons of Figure 2 and two claims that monkey A's value settles alone, as their criteria need each monkey's value to match. Of monkey A's 35 recordings, 22 respond significantly to sTMS (15 to 22 over twelve readings), where at least 31.5 are needed. The deposited recordings before cTBS are shorter than described, which lowers the power, but 19 of the 25 with 20 or more stimulation trials pass. The Figure 2A neuron shows the drop and the recovery, and fails because its response at 60 min is above the level before cTBS (p = 0.042); without subtracting the baseline, in the same window and alignment, the claim is reproduced. The Figure 2B neuron is not significantly hyperexcitable at 40 min (p = 0.22, printed 0.025). Its claim is partially reproduced in 5 of 72 combinations of reading and epochs, one of them the nearest to the printed values, and the outcome rests on the net response the Methods define. Monkey A's largest reduction is 51.2% at 20 min against 29% at 40 min, and none of 168 combinations is within tolerance for its 34 neurons with data after cTBS, though one reading is in two subsets of them (31.6 and 31.2%). Partial results for monkey A are recorded for 24 of the blocked claims and decide nothing, though the 99% of neurons changed at 60 min is already out of reach, as the pooled share could be at most 79.1% against the 89.1% needed. Round 1 found that the adopted alignment, 12 ms after light onset as in the deposit's README, conflicts with the gap the removed pulse artifact leaves around light onset, that epoch boundaries had not been varied for Figure 2B and that "cannot change the outcome" was too strong for the comparison of the monkeys; in reply the readings went from 6 to 12, five other ways of cutting epochs were run and the Figure 2B outcome was marked as assumed. Round 2 found that the evidence against the adopted epochs was understated, that the Figure 2A neuron's file is also listed as recorded after cTBS for another neuron, and that the finding on the condition code was wrong; all were corrected and no outcome changed. The author asked a reader no questions. The notebook ran in about 21 s at first and 30 s after round 1. Nothing failed apart from the staging, which was still at 100 files in both revisions; testing the 25 claims needs the other 126 files and additional code in a new attempt.

No file records when cTBS was given, although every result is by minutes from it (major): the gap between the last trial before and the first after is 1.2 to 52.3 min in monkey A (median 10.9), so the 10 min epochs may be misplaced. The README defines the condition as the stored code plus 1, with 1 for stimulation, but the files hold codes 2 and 0, so following it selects the 36,038 no-stimulation trials and none of the 7,220 stimulation trials; the stimulator type field shows which are which (major). AbuStim_70C_10_04_18_17h18 is listed both as a post-cTBS file of one neuron and as the pre-cTBS file of another (major). The README names four files that the version does not hold, one of them the only post-cTBS file of a monkey A neuron (major). The files hold spike times only, so the waveforms of Figures 3B and 8B cannot be checked (major). In monkey A 7 to 15 of 33 neurons have a changed sTMS response at 60 min, where Table 1 prints 35 of 35; the method or trials behind the table may differ from those described, or the attempt's reading of them may (major). The other findings on the data are minor. Monkey A's pre-cTBS files last a median of 10.3 min, where the paper describes 20, and four of its 35 pre-cTBS recordings were made after a post-cTBS recording of the same day, so their starting level may carry over from an earlier cTBS. Two neurons lack part of the hour after cTBS, and the clock restarts between two files of two neurons with nothing in the files to say so. The README's lists do not give the paper's counts of neurons, with 52 pre-cTBS recordings of monkey Y against 51. It puts the effective stimulation 12 ms after light onset, which is about the end of the removed artifact and not the time of the pulse, and it does not say which of three recordings is which panel of Figures 2 and 3; the one nearest to Figure 2A's values responds to light, where the paper says its neuron did not. In the paper, z = -2.61 for Figure 2B at 60 min is printed with p = 0.08, where that z gives 0.009. The questions put to the paper's authors are which window, alignment and baseline subtraction gave the z values of the example neurons, whether the 10 min epochs were counted from cTBS or from the start of each file, and whether the p of 0.08 is a misprint.

The author's points on the protocol: incomplete staging has no block reason, and `other` was used, as `data_missing` would wrongly blame the dataset; it does not say what to do when part of the data settles a claim, and a claim was decided only when no value of the missing data could change its outcome; `measured` needs one value per expected value, and was left out where monkey Y's were not obtained; a threshold the paper does not state can decide a claim that is mostly there, as in Figure 2A, where the criterion was applied as written; the claims file did not foresee the README's 12 ms realignment, which was adopted as the paper's own code with light onset as the other reading; the rule of the nearest z values picked a neuron the README does not name for Figure 2B, and the README's was used with the other as a variant, which fails too; and a mismatch between the files and the paper has no finding kind of its own, so `other`, about the data, was used.

---

Whether theta-burst stimulation lowers the excitability of parietal neurons for an hour or more could not be tested as the paper reports it, because this run lacked nearly all of one monkey's files. Those files are on Dryad, so this is a limit of the run, not of the dataset. In the other monkey the response to single TMS pulses did fall, but by 51.2% at most against the reported 29%. One example neuron showed the reported drop and recovery but overshot its starting level at one hour, and another's later hyperexcitability was not significant; both results depend on analysis details the paper leaves open. Findings on baseline activity and object responses remain untested.

---

Two things for you that are not in either file:

- **Staging:** this dataset's entry in `targets/dryad.json` lists only 100 files (4 of monkey Y's), 16.3 MB in total against the 56.9 MB it gives for the version. If staging reads that list, a list cut off at 100 is a likelier cause than the download limit the author suspected. It should be fixed before a new attempt.
- **CatalystNeuro field:** the dataset has no entry in `targets/dandisets.json`, so I read the field from `targets/dryad.json`. It is empty, so the notes have no conversion sentence.

## End of run

18 turns, 1 minutes, $1.08 at API prices, result: success.
