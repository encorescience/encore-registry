# dunn-2025 · recorder · run 52375686045

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== knierim"; head -n 3 docs/pilot-notes/knierim-2000-02.md; echo "=== ROW"; python tools/readme_row.py dunn-2025; ls -la transcripts/dunn-2025 attempts/dunn* summaries docs/pilot-notes/dunn*; wc -c claims/dunn-2025.yaml attempts/dunn-2025-02.yaml
```

```
<persisted-output>
Output too large (86.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/b0vafg8ni.txt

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
cat attempts/dunn-2025-02.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '001623' in str([v for v in o.values() if isinstance(v,str)]): print(json.dumps(o,indent=1)); return
        for k,v in o.items():
            if k=='001623': print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (94.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/bz2e4mgoi.txt

Preview (first 2KB):
schema_version: 3
id: dunn-2025-02
datasets:
- archive: dandi
  id: '001623'
  version: 0.251015.0312
  doi: 10.48324/dandi.001623/0.251015.0312
  relation: primary
paper: doi:10.1016/j.cub.2025.10.018
date: 2026-12-28
entry: dunn-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/dunn-2025.yaml
```

```
<persisted-output>
Output too large (63.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/boel5nz3e.txt

Preview (first 2KB):
# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current
# Biology 35, "Short-term memory by distributed neural network oscillators in a simple nervous
# system" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),
# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The
# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its
# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every
# statistical comparison, with exact p-values and n). Figure-internal text that the extraction
# kept (S1B "84 worms, 945 turns", S1C "worms 124, total V 927, total D 403", the S6A counts
# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF
# renderer was available) and is settled below from the counts. Table S1 numbers the figures as
# an earlier draft did (FC121 "Figure 4" is the SMD/RIV stimulation of Figure 5, FC128 "Figure
# 3" the RIA stimulation of Figure 5, FC134 "Figure 1b, Figure 2" the AWA strain of Figures 1B
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/dunn-2025 && for f in *report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (44.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/b1117jmev.txt

Preview (first 2KB):
=== author-report.md
The blind repeat attempt on `dunn-2025` is finished. Of 30 claims, 15 are reproduced, 7 partially reproduced, 7 not reproduced and 1 blocked. The entry, the record `attempts/dunn-2025-02.yaml` and the handover are written, and `entry.py check` gives 0 errors. I did not verify my own work or commit anything, and I met no earlier attempt's results.

## 1. Outcomes

| Claim | Outcome | Main result |
|---|---|---|
| `zenodo-recordings-link` (added by me) | reproduced | 95 of 95 names and frame counts match; pixels against dF/F r 0.990 to 0.999 in 4 recordings |
| `awa-recording-sample` | reproduced | 39 worms with curated trials |
| `fig1b-directed-turns` | blocked, `data_missing` | freely crawling recordings are in neither deposit |
| `figs1-ventral-turn-bias` | reproduced | ventral share 0.669; also holds without FC121 |
| `fig2c-command-projection` | reproduced | 50 of 50 recordings |
| `fig2d-command-complex` | reproduced | 9 and 11 classes (paper: 10) |
| `fig2f-headswing-complex` | partially | 3 classes above 0.45 (paper: 6) |
| `fig2h-turn-split` | reproduced | AUROC 0.09 and 0.16 against 0.52 for the command projection |
| `fig2j-period-nesting` | reproduced | D 0.162, but much of the enrichment appears without nesting |
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/b0vafg8ni.txt",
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
[... 1286 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/bz2e4mgoi.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: dunn-2025-02
3	datasets:
4	- archive: dandi
5	  id: '001623'
6	  version: 0.251015.0312
7	  doi: 10.48324/dandi.001623/0.251015.0312
8	  relation: primary
9	paper: doi:10.1016/j.cub.2025.10.018
10	date: 2026-12-28
11	entry: dunn-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1492 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/boel5nz3e.txt",
 "allow_large": true
}
```

```
1	# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current
2	# Biology 35, "Short-term memory by distributed neural network oscillators in a simple nervous
3	# system" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),
8	# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The
9	# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its
10	# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every
11	# statistical comparison, with exact p-values and n). Figure-internal text that the extraction
12	# kept (S1B "84 worms, 945 turns", S1C "worms 124, total V 927, total D 403", the S6A counts
13	# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF
14	# renderer was available) and is settled below from the counts. Table S1 numbers the figures as
15	# an earlier draft did (FC121 "Figure 4" is the SMD/RIV stimulation of Figure 5, FC128 "Figure
16	# 3" the RIA stimulation of Figure 5, FC134 "Figure 1b, Figure 2" the AWA strain of Figures 1B
17	# and 3). Table S2 likewise labels the Figure 5I regression "4 I" and the Figure 4J/K tests "4 J",
18	# "4 K".
19	#
20	# Code read. github.com/focolab/2025-dunn-et-al-curr-biol at commit
[... 1006 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4670c878-a948-47a2-baf2-5b5372814a67/tool-results/b1117jmev.txt",
 "allow_large": true
}
```

```
1	=== author-report.md
2	The blind repeat attempt on `dunn-2025` is finished. Of 30 claims, 15 are reproduced, 7 partially reproduced, 7 not reproduced and 1 blocked. The entry, the record `attempts/dunn-2025-02.yaml` and the handover are written, and `entry.py check` gives 0 errors. I did not verify my own work or commit anything, and I met no earlier attempt's results.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Main result |
7	|---|---|---|
8	| `zenodo-recordings-link` (added by me) | reproduced | 95 of 95 names and frame counts match; pixels against dF/F r 0.990 to 0.999 in 4 recordings |
9	| `awa-recording-sample` | reproduced | 39 worms with curated trials |
10	| `fig1b-directed-turns` | blocked, `data_missing` | freely crawling recordings are in neither deposit |
11	| `figs1-ventral-turn-bias` | reproduced | ventral share 0.669; also holds without FC121 |
12	| `fig2c-command-projection` | reproduced | 50 of 50 recordings |
13	| `fig2d-command-complex` | reproduced | 9 and 11 classes (paper: 10) |
14	| `fig2f-headswing-complex` | partially | 3 classes above 0.45 (paper: 6) |
15	| `fig2h-turn-split` | reproduced | AUROC 0.09 and 0.16 against 0.52 for the command projection |
16	| `fig2j-period-nesting` | reproduced | D 0.162, but much of the enrichment appears without nesting |
17	| `figs1d-nesting-correct-trials` | not reproduced | p 0.102 and 0.085; near the threshold |
18	| `fig3c-awa-response` | reproduced | t -8.123 |
19	| `fig3ef-awa-shifts-rev-timing` | partially | D 0.206 and 0.237 (paper: 0.29) |
20	| `fig3g-turn-delay` | reproduced | median 47 s |
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/knierim-2000-02.md; echo; for f in docs/pilot-notes/*-0[2-9].md; do head -n1 $f; done | head -40; echo; cat docs/pilot-notes/azcorra-2023-02.md; echo ----; cat summaries/README.md; for s in abramson-2023-01 kim-2023-05 azcorra-2023-02 atanas-2023-01; do echo "- $s"; cat summaries/$s.md; done; git status --short | head
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
and three before; both rounds agreed with every outcome and nothing was
proposed, so there was no third round.

The one change of outcome, `fd4-abnormal-selectivity` from not reproduced to
reproduced (one-sided p 0.024 against 0.055), comes from the data, not the
analysis: the draft drops every copy of each group of identical rate maps,
which removes three near-empty Rat2 maps the first attempt counted, and a
notebook cell runs the same test on the earlier maps to show it. Dropping
every copy instead of keeping one also removed six maps from the dandiset.
`flight-spatial-code` stays not reproduced (Rat1 10 of 25 significant on
flight day 9, Rat2 2 of 28); the rounds added tests of the shuffle null on
real spike trains cut off from position, which give fewer false positives
than the 0.05 the test assumes, and the record now calls a low fraction weak
evidence against a spatial code, since the test's power is unmeasured.
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Fifteen claims reproduced on the dataset, four partially and eight not reproduced, and one is blocked for missing data. Two claims are counted apart: the link claim `zenodo-recordings-link`, which the author added to show that the authors' processed recordings on Zenodo (17353307) are those of the dandiset, reproduced, and `fig6c-model-nesting`, which runs the paper's model from its code (`data: elsewhere`), not reproduced. Two outcomes rest on an assumption: `fig5l-no-turn-bias`, that the turns are the manually labelled ones, and `fig5i-termination-loading`, that the size of the standardized loading is meant and a neuron class needs at least 20 trials. `fig3i-decode-at-stim` is marked seed sensitive. The first verification round agreed with 25 of the 30 outcomes; the author took its view on `fig4d-fwd-rev-phase-uncorrelated`, `fig4jk-phase-stratifies-turn` and `fig6c-model-nesting`, now not reproduced, and kept `fig2f-headswing-complex` and `fig3ef-awa-shifts-rev-timing` as partially reproduced. The second round agreed with 29, holding that `fig2f-headswing-complex` is not reproduced, a disagreement that stands; no outcome changed after it, so there was no third round. It pins version 0.251015.0312. The paper, Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile and Kato, "Short-term memory by distributed neural network oscillators in a simple nervous system" (Current Biology, doi:10.1016/j.cub.2025.10.018), images whole-brain activity in immobilized C. elegans with optogenetic stimulation, and reports a slow command state oscillation and a faster headswing oscillation nested in it, whose phase carries a turn decision across the intervening reversal. The claims were written from the accepted manuscript, the supplement's extracted text and the authors' code (commit 98016334). Every claim on whole-brain imaging could be tested, but on the processed recordings from Zenodo, as the dandiset has only the images; `fig1b-directed-turns` could not, as the freely crawling recordings are in neither deposit. The command projection is higher in reversals than in forward states in 50 of 50 recordings, 9 or 11 neuron classes follow it above 0.77 against 10 in the paper, and the headswing projection separates ventral from dorsal turns at their onset (AUROC 0.092 or 0.155) where the command projection does not (0.517). Period nesting reproduces with D 0.158 against 0.15, but much of the enrichment also arises when the headswing peaks are shifted in time, and it is not significant on correctly decoded trials alone (p 0.099 and 0.085). The two decoding claims of Figure 3 match only on the paper's own trial table. No reading of `fig3h-phase-biases-turn` gives both the paper's coefficient and p < 0.05. The sine-fit claims of Figure 4 depend on unpublished fitting code and on where the fit starts: forward and reversal phase correlate in the claims file's reading (r 0.356 and 0.246) where the paper finds no correlation, and reversal phase separates the turns in every setting but by less than reported (1.31 to 1.75 against 2.11). Stimulation of SMDV, SMDD, nrV and nrD ends reversals with all four D values equal to the paper's, but 73 of the listed halts begin when the stored turn state has already started, and without them only SMDV ends more reversals within 5 s than the control. `fig5g-riv-terminates-rev` is not reproduced because the D the paper prints, 0.248, looks like a slip for the 0.368 of its notebook, which the data give. The ramp time constant of Figure 5K does not grow with reversal duration (r -0.08 against 0.62). In the model of Figure 6 the state durations avoid integer multiples of the fast period, and D is within tolerance (0.343) only with an offset of 0.5 that the code adds to the uncoupled ratios. Round 1 found that a fitted frequency had been frozen at its start value, that the loadings of Figure 5I had not been computed with the scaling the code implies and that the code's rounding of the frame rate had not been run; in reply the fits were repaired and the other two run, which changed `fig5i-termination-loading` from not reproduced and `fig5cg-stimulation-terminates-rev` from partially reproduced to reproduced. Round 2 found nine statements the outputs did not support and five omissions, which were corrected, and in reply the half-brain files were read at more time points. The author asked a reader nothing at first; after the rounds, questions on Figures 2F, 5K and 6C were put in `questions/dunn-2025.yaml`. The attempt was blind. Against the first attempt eight outcomes changed: `fig2j-period-nesting`, `fig4bc-fwd-rev-amplitude-frequency` and `fig5m-headswing-predicts-turn` from a choice of reading, `rev-headswing-internalized` and `fig5ij-command-neurons-predict-halt` from errors in the first attempt, and `fig4jk-phase-stratifies-turn`, `fig5i-termination-loading` and `fig6c-model-nesting` from how close results were labelled. The first full run missed the 60-minute limit by one minute because Zenodo was slow, and after a change to the loader the author's final run took 1895 s; the runs after the two rounds took 16 and 22 minutes. At the end `entry.py check` still gave one error, as the first attempt's record has no outcome for the link claim added here, and the reconciliation notes that the first attempt has no verification rounds.

In the 27 half-brain recordings the last axis of the image series, which should be z, holds 12 consecutive volumes in time, so the time axis is 12 times too short and a recording of 960 or 1440 s appears to last 80 or 120 s (critical). Brightness at a neuron's position follows the deposited dF/F at r 0.941 to 0.999 with the axis read as time, against a median of -0.047 as labelled; the one sign of it in the files is a `dimension` field that says 4 planes where the array has 12. The 95 files hold only images, with no traces, neuron identities, command states or stimulation times, though 1443 stimulations were delivered, so none of the paper's analyses can be run from the dandiset alone (major). Subject metadata are template values in all 95 files, with strain Unknown, sex O and date of birth 2000-01-01, and the strain, which decides the experiment a file belongs to, can only be found from the paper's code or the Zenodo files (major). In the authors' Zenodo files, the stored turn states of strain FC121 do not hold the turn direction: 14 of 15 recordings have turns of one direction only, and 26 of 27 turns labelled dorsal by hand are stored as ventral. The acquisition notes of seven recordings there name another strain than the paper's code, while the strain field agrees with it in all 95 (minor); this finding of the first attempt was added at the reconciliation. All eight findings of the first attempt are still present, and the blind attempt corrects its reading of the half-brain axis. Three tables that the paper's notebooks read, among them the phases of Figure 3H, are not deposited, and the turn direction of 6 of the 132 curated trials of Figure 3 differs between two of the paper's tables; with the directions of the curation table AWA alone no longer beats shuffled labels. In the paper's code, the headswing projection is formed from reversal segments where the Methods use forward ones, 73 of 147 stimulations in the manual halt list begin in the stored turn state, the 0.5 added to the model's ratios makes the integer peaks of Figure 6C, the rounding of the frame rate decides whether SMDD passes p < 0.05, and the permutation test of Figure 1B pools angles with bin counts, without effect on its result. In the paper, the shuffled control of Figure 2J does not isolate nesting, and the rotation search of Figure 4H gives p < 0.05 in 100% of random pairings. The questions put to the paper's authors are which windows, box widths, bounds and rule for removing recordings the sine fits used, how the phase of Figure 3H was computed, which stimulations Figure S6A counts, which exponential and which 167 reversals Figure 5K used, which trials Figure S4A holds, whether the size of the loading is meant in Figure 5I and how many trials a neuron needed, in which recordings neurons were first filtered by covariance to SMDV, how the listed halts were timed against the end of the reversal, which turn directions of the 6 trials are right, and what the 0.5 stands for.

The author's points on the protocol: the claims need the Zenodo deposit, but `papers/datasets/dunn-2025.yaml` lists only the dandiset, so it was put under `inputs`; findings about an unlisted deposit have no place, and they were recorded as findings about the paper without a severity; one combination for Figures 3E and 3F falls within tolerance but uses the variant control and uncurated trials, and the claim was recorded as partial; several criteria name no partial level, and the protocol's general definition was used; the protocol says to use the paper's test as written for claims of absence, but the fits behind Figure 4D are not specified, and step 1.6 was followed; some criteria give seed 0 where the protocol gives a seed per claim, and the protocol's were used; and "the REV test alone holds" in the criterion of Figures 4J and 4K does not say whether the statistic must also be within tolerance, which was first read as the p-value only.
E
cat > summaries/dunn-2025-02.md <<'E'
The paper's two nested brain oscillations largely held up in this data, but most evidence that headswing phase carries a turn decision did not. The slow command oscillation tracked reversals in all 50 recordings and nested with the faster headswing oscillation, though much of that pattern also appears without nesting. Headswing phase at stimulation did not predict turns as reported, and its reset at reversal onset did not reproduce, most likely because the phase and fitting code is unpublished. Stimulating headswing neurons ended reversals without biasing the next turn, but the effect was robust for only one target. The model's nesting depended on an undescribed offset, and directed turns in crawling worms could not be tested because those recordings are not deposited.
E
python - <<'E'
import os,textwrap,re
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
o='# dunn-2025, Dunn et al. 2025, second attempt\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n'
open('docs/pilot-notes/dunn-2025-02.md','w').write(o)
s=open('summaries/dunn-2025-02.md').read()
for x in(o,s): print(len(x.split()),'—' in x,'rather' in x, '**' in x)
E
git status --short docs summaries attempts claims entries; cat docs/pilot-notes/dunn-2025-02.md
```

```
1512 False False False
122 False False False
?? docs/pilot-notes/dunn-2025-02.md
?? summaries/dunn-2025-02.md
# dunn-2025, Dunn et al. 2025, second attempt

Fifteen claims reproduced on the dataset, four partially and eight not
reproduced, and one is blocked for missing data. Two claims are counted apart:
the link claim `zenodo-recordings-link`, which the author added to show that
the authors' processed recordings on Zenodo (17353307) are those of the
dandiset, reproduced, and `fig6c-model-nesting`, which runs the paper's model
from its code (`data: elsewhere`), not reproduced. Two outcomes rest on an
assumption: `fig5l-no-turn-bias`, that the turns are the manually labelled
ones, and `fig5i-termination-loading`, that the size of the standardized
loading is meant and a neuron class needs at least 20 trials.
`fig3i-decode-at-stim` is marked seed sensitive. The first verification round
agreed with 25 of the 30 outcomes; the author took its view on
`fig4d-fwd-rev-phase-uncorrelated`, `fig4jk-phase-stratifies-turn` and
`fig6c-model-nesting`, now not reproduced, and kept `fig2f-headswing-complex`
and `fig3ef-awa-shifts-rev-timing` as partially reproduced. The second round
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/dunn-2025-02.md <<'E'
The paper's two nested brain oscillations largely held up in this data, but much of the evidence that headswing phase carries a turn decision did not. The slow command oscillation tracked reversals in all 50 recordings and nested with the faster headswing oscillation, though much of that pattern also appears without nesting. Headswing phase at stimulation did not predict turns as reported, and its reset at reversal onset did not reproduce, most likely because the phase and fitting code is unpublished. Stimulating headswing neurons ended reversals without biasing the next turn, but robustly for only one target. The model's nesting depended on an undescribed offset, and directed turns in crawling worms could not be tested because those recordings are missing.
E
wc -w summaries/dunn-2025-02.md
python - <<'E'
import textwrap
p='docs/pilot-notes/dunn-2025-02.md'
h,*ps=open(p).read().strip().split('\n\n')
ps=[' '.join(x.split('\n')) for x in ps]
a="The author asked a reader nothing at first; after the rounds, questions"
assert a in ps[0]
ps[0]=ps[0].replace(a,"The author asked a reader nothing at first; in reply to the rounds, questions")
open(p,'w').write(h+'\n\n'+'\n\n'.join(textwrap.fill(x,79,break_long_words=False,break_on_hyphens=False) for x in ps)+'\n')
E
grep -n -A2 "asked a reader" docs/pilot-notes/dunn-2025-02.md; git status --short docs summaries attempts claims entries targets
```

```
120 summaries/dunn-2025-02.md
60:files were read at more time points. The author asked a reader nothing at
61-first; in reply to the rounds, questions on Figures 2F, 5K and 6C were put in
62-`questions/dunn-2025.yaml`. The attempt was blind. Against the first attempt
?? docs/pilot-notes/dunn-2025-02.md
?? summaries/dunn-2025-02.md
```

**Agent**

Under 120 words means 119 at most, so I'm trimming the summary slightly.

**Agent calls Bash**

```bash
sed -i 's/, but much of the evidence that headswing phase/, but much evidence that headswing phase/; s/could not be tested because those recordings are missing/could not be tested, as those recordings are missing/' summaries/dunn-2025-02.md; wc -w summaries/dunn-2025-02.md; cat summaries/dunn-2025-02.md; cat docs/pilot-notes/dunn-2025-02.md | wc -l
```

```
118 summaries/dunn-2025-02.md
The paper's two nested brain oscillations largely held up in this data, but much evidence that headswing phase carries a turn decision did not. The slow command oscillation tracked reversals in all 50 recordings and nested with the faster headswing oscillation, though much of that pattern also appears without nesting. Headswing phase at stimulation did not predict turns as reported, and its reset at reversal onset did not reproduce, most likely because the phase and fitting code is unpublished. Stimulating headswing neurons ended reversals without biasing the next turn, but robustly for only one target. The model's nesting depended on an undescribed offset, and directed turns in crawling worms could not be tested, as those recordings are missing.
128
```

**Agent**

# dunn-2025, Dunn et al. 2025, second attempt

Fifteen claims reproduced on the dataset, four partially and eight not reproduced, and one is blocked for missing data. Two claims are counted apart: the link claim `zenodo-recordings-link`, which the author added to show that the authors' processed recordings on Zenodo (17353307) are those of the dandiset, reproduced, and `fig6c-model-nesting`, which runs the paper's model from its code (`data: elsewhere`), not reproduced. Two outcomes rest on an assumption: `fig5l-no-turn-bias`, that the turns are the manually labelled ones, and `fig5i-termination-loading`, that the size of the standardized loading is meant and a neuron class needs at least 20 trials. `fig3i-decode-at-stim` is marked seed sensitive. The first verification round agreed with 25 of the 30 outcomes; the author took its view on `fig4d-fwd-rev-phase-uncorrelated`, `fig4jk-phase-stratifies-turn` and `fig6c-model-nesting`, now not reproduced, and kept `fig2f-headswing-complex` and `fig3ef-awa-shifts-rev-timing` as partially reproduced. The second round agreed with 29, holding that `fig2f-headswing-complex` is not reproduced, a disagreement that stands; no outcome changed after it, so there was no third round. It pins version 0.251015.0312. The paper, Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile and Kato, "Short-term memory by distributed neural network oscillators in a simple nervous system" (Current Biology, doi:10.1016/j.cub.2025.10.018), images whole-brain activity in immobilized C. elegans with optogenetic stimulation, and reports a slow command state oscillation and a faster headswing oscillation nested in it, whose phase carries a turn decision across the intervening reversal. The claims were written from the accepted manuscript, the supplement's extracted text and the authors' code (commit 98016334). Every claim on whole-brain imaging could be tested, but on the processed recordings from Zenodo, as the dandiset has only the images; `fig1b-directed-turns` could not, as the freely crawling recordings are in neither deposit. The command projection is higher in reversals than in forward states in 50 of 50 recordings, 9 or 11 neuron classes follow it above 0.77 against 10 in the paper, and the headswing projection separates ventral from dorsal turns at their onset (AUROC 0.092 or 0.155) where the command projection does not (0.517). Period nesting reproduces with D 0.158 against 0.15, but much of the enrichment also arises when the headswing peaks are shifted in time, and it is not significant on correctly decoded trials alone (p 0.099 and 0.085). The two decoding claims of Figure 3 match only on the paper's own trial table. No reading of `fig3h-phase-biases-turn` gives both the paper's coefficient and p < 0.05. The sine-fit claims of Figure 4 depend on unpublished fitting code and on where the fit starts: forward and reversal phase correlate in the claims file's reading (r 0.356 and 0.246) where the paper finds no correlation, and reversal phase separates the turns in every setting but by less than reported (1.31 to 1.75 against 2.11). Stimulation of SMDV, SMDD, nrV and nrD ends reversals with all four D values equal to the paper's, but 73 of the listed halts begin when the stored turn state has already started, and without them only SMDV ends more reversals within 5 s than the control. `fig5g-riv-terminates-rev` is not reproduced because the D the paper prints, 0.248, looks like a slip for the 0.368 of its notebook, which the data give. The ramp time constant of Figure 5K does not grow with reversal duration (r -0.08 against 0.62). In the model of Figure 6 the state durations avoid integer multiples of the fast period, and D is within tolerance (0.343) only with an offset of 0.5 that the code adds to the uncoupled ratios. Round 1 found that a fitted frequency had been frozen at its start value, that the loadings of Figure 5I had not been computed with the scaling the code implies and that the code's rounding of the frame rate had not been run; in reply the fits were repaired and the other two run, which changed `fig5i-termination-loading` from not reproduced and `fig5cg-stimulation-terminates-rev` from partially reproduced to reproduced. Round 2 found nine statements the outputs did not support and five omissions, which were corrected, and in reply the half-brain files were read at more time points. The author asked a reader nothing at first; in reply to the rounds, questions on Figures 2F, 5K and 6C were put in `questions/dunn-2025.yaml`. The attempt was blind. Against the first attempt eight outcomes changed: `fig2j-period-nesting`, `fig4bc-fwd-rev-amplitude-frequency` and `fig5m-headswing-predicts-turn` from a choice of reading, `rev-headswing-internalized` and `fig5ij-command-neurons-predict-halt` from errors in the first attempt, and `fig4jk-phase-stratifies-turn`, `fig5i-termination-loading` and `fig6c-model-nesting` from how close results were labelled. The first full run missed the 60-minute limit by one minute because Zenodo was slow, and after a change to the loader the author's final run took 1895 s; the runs after the two rounds took 16 and 22 minutes. At the end `entry.py check` still gave one error, as the first attempt's record has no outcome for the link claim added here, and the reconciliation notes that the first attempt has no verification rounds.

In the 27 half-brain recordings the last axis of the image series, which should be z, holds 12 consecutive volumes in time, so the time axis is 12 times too short and a recording of 960 or 1440 s appears to last 80 or 120 s (critical). Brightness at a neuron's position follows the deposited dF/F at r 0.941 to 0.999 with the axis read as time, against a median of -0.047 as labelled; the one sign of it in the files is a `dimension` field that says 4 planes where the array has 12. The 95 files hold only images, with no traces, neuron identities, command states or stimulation times, though 1443 stimulations were delivered, so none of the paper's analyses can be run from the dandiset alone (major). Subject metadata are template values in all 95 files, with strain Unknown, sex O and date of birth 2000-01-01, and the strain, which decides the experiment a file belongs to, can only be found from the paper's code or the Zenodo files (major). In the authors' Zenodo files, the stored turn states of strain FC121 do not hold the turn direction: 14 of 15 recordings have turns of one direction only, and 26 of 27 turns labelled dorsal by hand are stored as ventral. The acquisition notes of seven recordings there name another strain than the paper's code, while the strain field agrees with it in all 95 (minor); this finding of the first attempt was added at the reconciliation. All eight findings of the first attempt are still present, and the blind attempt corrects its reading of the half-brain axis. Three tables that the paper's notebooks read, among them the phases of Figure 3H, are not deposited, and the turn direction of 6 of the 132 curated trials of Figure 3 differs between two of the paper's tables; with the directions of the curation table AWA alone no longer beats shuffled labels. In the paper's code, the headswing projection is formed from reversal segments where the Methods use forward ones, 73 of 147 stimulations in the manual halt list begin in the stored turn state, the 0.5 added to the model's ratios makes the integer peaks of Figure 6C, the rounding of the frame rate decides whether SMDD passes p < 0.05, and the permutation test of Figure 1B pools angles with bin counts, without effect on its result. In the paper, the shuffled control of Figure 2J does not isolate nesting, and the rotation search of Figure 4H gives p < 0.05 in 100% of random pairings. The questions put to the paper's authors are which windows, box widths, bounds and rule for removing recordings the sine fits used, how the phase of Figure 3H was computed, which stimulations Figure S6A counts, which exponential and which 167 reversals Figure 5K used, which trials Figure S4A holds, whether the size of the loading is meant in Figure 5I and how many trials a neuron needed, in which recordings neurons were first filtered by covariance to SMDV, how the listed halts were timed against the end of the reversal, which turn directions of the 6 trials are right, and what the 0.5 stands for.

The author's points on the protocol: the claims need the Zenodo deposit, but `papers/datasets/dunn-2025.yaml` lists only the dandiset, so it was put under `inputs`; findings about an unlisted deposit have no place, and they were recorded as findings about the paper without a severity; one combination for Figures 3E and 3F falls within tolerance but uses the variant control and uncurated trials, and the claim was recorded as partial; several criteria name no partial level, and the protocol's general definition was used; the protocol says to use the paper's test as written for claims of absence, but the fits behind Figure 4D are not specified, and step 1.6 was followed; some criteria give seed 0 where the protocol gives a seed per claim, and the protocol's were used; and "the REV test alone holds" in the criterion of Figures 4J and 4K does not say whether the statistic must also be within tolerance, which was first read as the p-value only.

---

The paper's two nested brain oscillations largely held up in this data, but much evidence that headswing phase carries a turn decision did not. The slow command oscillation tracked reversals in all 50 recordings and nested with the faster headswing oscillation, though much of that pattern also appears without nesting. Headswing phase at stimulation did not predict turns as reported, and its reset at reversal onset did not reproduce, most likely because the phase and fitting code is unpublished. Stimulating headswing neurons ended reversals without biasing the next turn, but robustly for only one target. The model's nesting depended on an undescribed offset, and directed turns in crawling worms could not be tested, as those recordings are missing.

## End of run

13 turns, 2 minutes, $1.74 at API prices, result: success.
