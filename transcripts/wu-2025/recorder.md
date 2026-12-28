# wu-2025 · recorder · run 52230919366

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py wu-2025; ls transcripts/wu-2025 summaries; head -20 docs/pilot-notes/knierim-2000-02.md | cut -c1-300
```

```
<persisted-output>
Output too large (51.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/brzqebrjt.txt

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
cat attempts/wu-2025-01.yaml; grep -n -A25 '001063' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/wu-2025.yaml
```

```
<persisted-output>
Output too large (69.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/bxd676vy2.txt

Preview (first 2KB):
schema_version: 3
id: wu-2025-01
datasets:
- archive: dandi
  id: "001063"
  version: 0.250125.0601
  doi: 10.48324/dandi.001063/0.250125.0601
  relation: primary
paper: doi:10.1073/pnas.2410768122
date: 2026-12-28
entry: wu-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (57.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/b5uoum2l2.txt

Preview (first 2KB):
# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
# detection", PNAS, doi:10.1073/pnas.2410768122.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
# has to be given to the quote checker with the main text.
#
# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/wu-2025; for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/bain52rdp.txt

Preview (first 2KB):
=== author-report.md
The attempt on wu-2025 is finished: 33 of 38 claims reproduced, 4 partially, 1 not reproduced and none blocked. The entry passes its checks with 0 errors, ran from a clean environment, and the verifier package is in `executed/wu-2025/handover/`. I did not commit or push anything.

**No network was trained here.** The nine claims on Figures 6 and 7 are tested on the authors' stored network outputs, so they check the paper's conclusions from those networks, not the training.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| stimulus-label-link (added by me) | reproduced |
| fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | reproduced |
| **fig1e** (sinusoid obeys the symmetry) | **not reproduced**, seed sensitive |
| fig3, figs3, fig4a, fig4b, fig4-s2-s20 | reproduced |
| fig5a-many, fig5a-s14, fig5b-many, fig5c, fig5e, fig5f (2), figs4c, figs4cf | reproduced |
| **fig5a-contrast-symmetric** | **partial**: S14 holds; S4 does not (corrected p = 0.092) |
| **fig5b-strongest** | **partial**: the first five of six hold |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/bain52rdp.txt",
 "allow_large": true
}
```

```
1	=== author-report.md
2	The attempt on wu-2025 is finished: 33 of 38 claims reproduced, 4 partially, 1 not reproduced and none blocked. The entry passes its checks with 0 errors, ran from a clean environment, and the verifier package is in `executed/wu-2025/handover/`. I did not commit or push anything.
3	
4	**No network was trained here.** The nine claims on Figures 6 and 7 are tested on the authors' stored network outputs, so they check the paper's conclusions from those networks, not the training.
5	
6	## 1. Outcomes
7	
8	| Claims | Outcome |
9	|---|---|
10	| stimulus-label-link (added by me) | reproduced |
11	| fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | reproduced |
12	| **fig1e** (sinusoid obeys the symmetry) | **not reproduced**, seed sensitive |
13	| fig3, figs3, fig4a, fig4b, fig4-s2-s20 | reproduced |
14	| fig5a-many, fig5a-s14, fig5b-many, fig5c, fig5e, fig5f (2), figs4c, figs4cf | reproduced |
15	| **fig5a-contrast-symmetric** | **partial**: S14 holds; S4 does not (corrected p = 0.092) |
16	| **fig5b-strongest** | **partial**: the first five of six hold |
17	| **fig5d** | **partial**: the weight agrees; r2 is 0.210 against 0.252 ± 0.025 |
18	| fig6 (4), fig7bc, fig7ef, fig7dg, fig7k | reproduced, on stored outputs |
19	| **fig7ij** | **partial**: part 1 holds in 8 of 8 cases, part 2 in 31 of 32 |
20	| appendix1, appendix2 (2) | reproduced |
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/bxd676vy2.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: wu-2025-01
3	datasets:
4	- archive: dandi
5	  id: "001063"
6	  version: 0.250125.0601
7	  doi: 10.48324/dandi.001063/0.250125.0601
8	  relation: primary
9	paper: doi:10.1073/pnas.2410768122
10	date: 2026-12-28
11	entry: wu-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1183 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/brzqebrjt.txt",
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
[... 1258 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ca875896-db62-43da-b6bf-0ca6f9b0fb00/tool-results/b5uoum2l2.txt",
 "allow_large": true
}
```

```
1	# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
2	# detection", PNAS, doi:10.1073/pnas.2410768122.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
7	# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
8	# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
9	# has to be given to the quote checker with the main text.
10	#
11	# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
12	# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
13	# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
14	# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
15	# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
16	# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
17	# figures folder; they may differ in detail from the printed panels. On the archive, only the dataset's
18	# title and description were read.
19	#
20	# Dataset version the paper cites: DANDI:001063/0.250125.0601 (Data Availability; SI Methods, Data and code
[... 955 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat summaries/README.md summaries/abramson-2023-01.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md; grep -n '(+' -B2 -A2 README.md | grep -v '^[0-9]*[:-]| \[' | head -30; sed -n 1,60p tools/readme_row.py; git status --short | head
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants 
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'EOF'
import textwrap
paras = ["""Fourteen claims reproduced on the dataset and three partially, with none not
reproduced and none blocked; the claim that also uses the paper's networks
(`with_inputs`), `fig6-models-same-direction-as-flies`, is counted apart and
reproduced. The 19 claims on data elsewhere are left out of these counts: 17
reproduced, `fig7ij-depth-restores-symmetry` partially and
`fig1e-sinusoid-obeys-symmetry` not reproduced. So is the link claim
`stimulus-label-link`, which the author added to tie the files' epochs to the
paper's S1 to S24, and which reproduced. No outcome rests on an assumption, and
one, `fig1e-sinusoid-obeys-symmetry`, is marked seed sensitive. The first
verification round agreed with 37 of the 38 outcomes and gave that claim as
reproduced, open to dispute; the author kept not reproduced, as the protocol
lets the claim's own seed decide, and the second round agreed with all 38.
Nothing was proposed after it, so there was no third round. It pins version
0.250125.0601, the version the paper cites and the only published one. The
paper, Wu, Zhou, Agrochao and Clark, "Broken time-reversal symmetry in visual
motion detection" (PNAS, doi:10.1073/pnas.2410768122), measures the turning of
tethered flies walking on a ball and reports that many stimuli elicit turning
that is not inverted when the stimulus is played backward, that this is not
only a difference between light and dark processing, and that small networks
trained on natural scenes break the symmetry too, in a way that depends on the
contrast distribution of the training scenes. The claims were written from the
version of record, the SI Appendix and the paper's code. Every claim could be
tested, but the dataset holds only the 24 edge-tile stimuli: the claims on
Figures 1 and S2 were tested on recordings in the paper's code repository, and
the nine on Figures 6 and 7 on the authors' stored network outputs, so the
training itself was not checked, as the training images are closed to outside
access until 4 January 2027. On the edge tiles, 10 of 32 measurements break time
reversal symmetry (9 in the paper) and 9 break contrast-time symmetry (8 in the
paper), S16 being the extra one in both. The time count and `fig4b-s20-time` (p =
0.036) hold only under the correction for multiple comparisons in the code: with
the six comparisons of the Figure 5 legend the count is 7, outside tolerance, and
S20 has p = 0.144. The contrast-time count falls to 5, outside tolerance, when
the two values of a fly are averaged first. The three partial outcomes on the
dataset are `fig5d-symmetry-model-time`, with r2 0.210 against 0.252 +/- 0.025,
which the runs missing from the dataset explain, as the published values give
0.2524; `fig5a-contrast-symmetric-stimuli-break-time`, where S14 breaks the
symmetry and S4 does not (corrected p = 0.092); and
`fig5b-strongest-contrast-time-net-zero`, where the sixth response is S8, with
net edges, by a near tie with S6 (7.27 against 7.09 degrees/s). The sinusoid test
splits each fly's trials at random: the claim's seed gives p = 0.046, the four
others 0.095 to 0.69, and 4.2% of 1000 further splits fall below 0.05, about
what chance gives, so the record does not count it as evidence against the
paper; the metric's expected value is 0 whatever the fly does.
`figs2a-drifting-sawtooth` reproduces only with a selection of flies that is in
the code and not in the paper (p = 0.0088 with 17 flies, 0.17 with all 20), and
one dropped fly makes the difference. `fig7ij-depth-restores-symmetry` is partial
because one of 32 cases fails, Gaussian training with 4 channels and 1 layer on
the sawtooth. Round 1 found that the network claims should each say they rest on
stored outputs, that the choice of flies and of correction should be stated and
that the missing runs explain the r2 of `fig5d-symmetry-model-time`. Round 2
found sentences that went slightly beyond the outputs, among them that the paper
pooled two runs for every fly of S15 and S16, when it did so for 8 of 9; these
were corrected or the missing output was printed. The author asked a reader no
questions. The author's run took about 45 minutes, and the notebook ran in about
2 minutes at first and 224 s at the end. One development scan timed out, and the
first draft of the attempt file was invalid YAML; both were fixed.""",
"""Every recording is in the dataset twice, once in a folder named after the fly and
once in a folder named after the stimulus group and the fly (critical): the 220
files are 110 recordings, and an analysis that takes every file counts each fly
twice. Both files of a pair carry the same fly number and session time, so keeping
one for each leaves the 110. The first of two runs is missing for the group
C,XT,XCT, stimuli S15 and S16, for 8 of their 9 flies (major), which changes a
fly's responses by up to 17.6 degrees/s; the conversion code names a file without
the time of the run, so a second run would overwrite the first, which would
explain it. The other 22 stimuli give the published per-fly values exactly. The
recordings of Figures 1 and S2 are not in the dataset, although the paper says the
behavioural data are deposited there (major). The files do not say what the
patterns are or which of S1 to S24 they show: the epochs are named Stim1 and Stim2
in every group and `/stimulus` is empty, so the names and patterns come from the
paper's code (major). The 74 flies appear as 110 subject ids and 184 subject
folders, as the subject id includes the stimulus group (minor). In the paper and
its code, the selection of flies in `GetResponsiveFlies.m` is not mentioned in the
Methods; the Methods name one strain, Oregon R, where the repository files the
recordings under other names, and give gray periods of 2 to 3 s where the files
have 1 s between the edge tiles; and the script of Figure 4 keeps the first
stimulus of each recording, which the code behind Figures 5, S3 and S4 drops. The
paper's text and figures differ on S4, on S20 and on the sixth strongest
contrast-time response, and two of its sentences disagree on whether networks
trained on Gaussian scenes break the symmetry for S14, which all 500 do in the
stored outputs. Two questions are put to the paper's authors: which flies are in
Figures 1 and S2, where the code gives 10, 12, 14 and 17 flies and the legends
state 9 or 8, and whether the correction is for 6 comparisons or for the fewer
left after pooling.""",
"""The author's points on the protocol: it is unclear whether a code repository counts
as another public archive, and the eight claims on Figures 1 and S2 were set to
`data: elsewhere`; the author may only add link claims, yet `data`, `where` and
`depends_on` depend on what the dataset holds, and only those fields were changed;
it does not say that link criteria are written after seeing the data, which the
criterion and the record state; it does not say whether an authors' stored model
outputs can stand in for a rerun, and they were used with the deviation recorded
on every network claim; no block reason fits inputs that are public but
temporarily closed, as the training images are; the fixed seed decides claims of
absence tested with a random split, so about 1 in 20 such claims fails by chance,
and the rule was applied as written; and it is unclear whether files that disagree
with the Methods are a finding about the data or the paper, and the 1 s gray
periods were filed under the paper."""]
w=lambda p: textwrap.fill(" ".join(p.split()),80,break_long_words=False,break_on_hyphens=False)
open("docs/pilot-notes/wu-2025-01.md","w").write("# wu-2025, Wu et al. 2025\n\n"+"\n\n".join(map(w,paras))+"\n")
s="""The paper's main finding held up in this data: flies' turning to many edge patterns is not simply inverted when the pattern is played backward, even for one with no net light or dark edges. Pattern symmetries predicted the strength of this effect slightly less well than reported, because some runs are missing from the dataset. The opening examples were tested on recordings from the authors' code repository: sawtooth and edge stimuli broke the symmetry as reported, but the check that drifting sinusoids obey it failed, most likely by chance in a random split of trials. Networks trained on natural scenes also broke the symmetry, judged from the authors' stored outputs without retraining. Deeper networks matched the reported pattern in all but one case."""
print(len(s.split()))
open("summaries/wu-2025-01.md","w").write(s+"\n")
EOF
python $TMPDIR/n.py; grep -nE '—|–|rather|\*\*' docs/pilot-notes/wu-2025-01.md summaries/wu-2025-01.md; git status --short docs summaries; cat docs/pilot-notes/wu-2025-01.md summaries/wu-2025-01.md
```

```
124
?? docs/pilot-notes/wu-2025-01.md
?? summaries/wu-2025-01.md
# wu-2025, Wu et al. 2025

Fourteen claims reproduced on the dataset and three partially, with none not
reproduced and none blocked; the claim that also uses the paper's networks
(`with_inputs`), `fig6-models-same-direction-as-flies`, is counted apart and
reproduced. The 19 claims on data elsewhere are left out of these counts: 17
reproduced, `fig7ij-depth-restores-symmetry` partially and
`fig1e-sinusoid-obeys-symmetry` not reproduced. So is the link claim
`stimulus-label-link`, which the author added to tie the files' epochs to the
paper's S1 to S24, and which reproduced. No outcome rests on an assumption, and
one, `fig1e-sinusoid-obeys-symmetry`, is marked seed sensitive. The first
verification round agreed with 37 of the 38 outcomes and gave that claim as
reproduced, open to dispute; the author kept not reproduced, as the protocol
lets the claim's own seed decide, and the second round agreed with all 38.
Nothing was proposed after it, so there was no third round. It pins version
0.250125.0601, the version the paper cites and the only published one. The
paper, Wu, Zhou, Agrochao and Clark, "Broken time-reversal symmetry in visual
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/ Deeper networks matched the reported pattern in all but one case\.//' summaries/wu-2025-01.md; wc -w summaries/wu-2025-01.md; cat summaries/wu-2025-01.md; git status --short docs summaries attempts claims entries
```

```
113 summaries/wu-2025-01.md
The paper's main finding held up in this data: flies' turning to many edge patterns is not simply inverted when the pattern is played backward, even for one with no net light or dark edges. Pattern symmetries predicted the strength of this effect slightly less well than reported, because some runs are missing from the dataset. The opening examples were tested on recordings from the authors' code repository: sawtooth and edge stimuli broke the symmetry as reported, but the check that drifting sinusoids obey it failed, most likely by chance in a random split of trials. Networks trained on natural scenes also broke the symmetry, judged from the authors' stored outputs without retraining.
?? docs/pilot-notes/wu-2025-01.md
?? summaries/wu-2025-01.md
```

**Agent**

I've written the notes to `docs/pilot-notes/wu-2025-01.md` and the summary to `summaries/wu-2025-01.md` (113 words). I changed no other files and didn't commit or push anything. The `catalystneuro` field for this dataset is empty, so the notes leave out the conversion sentence.

# wu-2025, Wu et al. 2025

Fourteen claims reproduced on the dataset and three partially, with none not reproduced and none blocked; the claim that also uses the paper's networks (`with_inputs`), `fig6-models-same-direction-as-flies`, is counted apart and reproduced. The 19 claims on data elsewhere are left out of these counts: 17 reproduced, `fig7ij-depth-restores-symmetry` partially and `fig1e-sinusoid-obeys-symmetry` not reproduced. So is the link claim `stimulus-label-link`, which the author added to tie the files' epochs to the paper's S1 to S24, and which reproduced. No outcome rests on an assumption, and one, `fig1e-sinusoid-obeys-symmetry`, is marked seed sensitive. The first verification round agreed with 37 of the 38 outcomes and gave that claim as reproduced, open to dispute; the author kept not reproduced, as the protocol lets the claim's own seed decide, and the second round agreed with all 38. Nothing was proposed after it, so there was no third round. It pins version 0.250125.0601, the version the paper cites and the only published one. The paper, Wu, Zhou, Agrochao and Clark, "Broken time-reversal symmetry in visual motion detection" (PNAS, doi:10.1073/pnas.2410768122), measures the turning of tethered flies walking on a ball and reports that many stimuli elicit turning that is not inverted when the stimulus is played backward, that this is not only a difference between light and dark processing, and that small networks trained on natural scenes break the symmetry too, in a way that depends on the contrast distribution of the training scenes. The claims were written from the version of record, the SI Appendix and the paper's code. Every claim could be tested, but the dataset holds only the 24 edge-tile stimuli: the claims on Figures 1 and S2 were tested on recordings in the paper's code repository, and the nine on Figures 6 and 7 on the authors' stored network outputs, so the training itself was not checked, as the training images are closed to outside access until 4 January 2027. On the edge tiles, 10 of 32 measurements break time reversal symmetry (9 in the paper) and 9 break contrast-time symmetry (8 in the paper), S16 being the extra one in both. The time count and `fig4b-s20-time` (p = 0.036) hold only under the correction for multiple comparisons in the code: with the six comparisons of the Figure 5 legend the count is 7, outside tolerance, and S20 has p = 0.144. The contrast-time count falls to 5, outside tolerance, when the two values of a fly are averaged first. The three partial outcomes on the dataset are `fig5d-symmetry-model-time`, with r2 0.210 against 0.252 +/- 0.025, which the runs missing from the dataset explain, as the published values give 0.2524; `fig5a-contrast-symmetric-stimuli-break-time`, where S14 breaks the symmetry and S4 does not (corrected p = 0.092); and `fig5b-strongest-contrast-time-net-zero`, where the sixth response is S8, with net edges, by a near tie with S6 (7.27 against 7.09 degrees/s). The sinusoid test splits each fly's trials at random: the claim's seed gives p = 0.046, the four others 0.095 to 0.69, and 4.2% of 1000 further splits fall below 0.05, about what chance gives, so the record does not count it as evidence against the paper; the metric's expected value is 0 whatever the fly does. `figs2a-drifting-sawtooth` reproduces only with a selection of flies that is in the code and not in the paper (p = 0.0088 with 17 flies, 0.17 with all 20), and one dropped fly makes the difference. `fig7ij-depth-restores-symmetry` is partial because one of 32 cases fails, Gaussian training with 4 channels and 1 layer on the sawtooth. Round 1 found that the network claims should each say they rest on stored outputs, that the choice of flies and of correction should be stated and that the missing runs explain the r2 of `fig5d-symmetry-model-time`. Round 2 found sentences that went slightly beyond the outputs, among them that the paper pooled two runs for every fly of S15 and S16, when it did so for 8 of 9; these were corrected or the missing output was printed. The author asked a reader no questions. The author's run took about 45 minutes, and the notebook ran in about 2 minutes at first and 224 s at the end. One development scan timed out, and the first draft of the attempt file was invalid YAML; both were fixed.

Every recording is in the dataset twice, once in a folder named after the fly and once in a folder named after the stimulus group and the fly (critical): the 220 files are 110 recordings, and an analysis that takes every file counts each fly twice. Both files of a pair carry the same fly number and session time, so keeping one for each leaves the 110. The first of two runs is missing for the group C,XT,XCT, stimuli S15 and S16, for 8 of their 9 flies (major), which changes a fly's responses by up to 17.6 degrees/s; the conversion code names a file without the time of the run, so a second run would overwrite the first, which would explain it. The other 22 stimuli give the published per-fly values exactly. The recordings of Figures 1 and S2 are not in the dataset, although the paper says the behavioural data are deposited there (major). The files do not say what the patterns are or which of S1 to S24 they show: the epochs are named Stim1 and Stim2 in every group and `/stimulus` is empty, so the names and patterns come from the paper's code (major). The 74 flies appear as 110 subject ids and 184 subject folders, as the subject id includes the stimulus group (minor). In the paper and its code, the selection of flies in `GetResponsiveFlies.m` is not mentioned in the Methods; the Methods name one strain, Oregon R, where the repository files the recordings under other names, and give gray periods of 2 to 3 s where the files have 1 s between the edge tiles; and the script of Figure 4 keeps the first stimulus of each recording, which the code behind Figures 5, S3 and S4 drops. The paper's text and figures differ on S4, on S20 and on the sixth strongest contrast-time response, and two of its sentences disagree on whether networks trained on Gaussian scenes break the symmetry for S14, which all 500 do in the stored outputs. Two questions are put to the paper's authors: which flies are in Figures 1 and S2, where the code gives 10, 12, 14 and 17 flies and the legends state 9 or 8, and whether the correction is for 6 comparisons or for the fewer left after pooling.

The author's points on the protocol: it is unclear whether a code repository counts as another public archive, and the eight claims on Figures 1 and S2 were set to `data: elsewhere`; the author may only add link claims, yet `data`, `where` and `depends_on` depend on what the dataset holds, and only those fields were changed; it does not say that link criteria are written after seeing the data, which the criterion and the record state; it does not say whether an authors' stored model outputs can stand in for a rerun, and they were used with the deviation recorded on every network claim; no block reason fits inputs that are public but temporarily closed, as the training images are; the fixed seed decides claims of absence tested with a random split, so about 1 in 20 such claims fails by chance, and the rule was applied as written; and it is unclear whether files that disagree with the Methods are a finding about the data or the paper, and the 1 s gray periods were filed under the paper.

**Summary**

The paper's main finding held up in this data: flies' turning to many edge patterns is not simply inverted when the pattern is played backward, even for one with no net light or dark edges. Pattern symmetries predicted the strength of this effect slightly less well than reported, because some runs are missing from the dataset. The opening examples were tested on recordings from the authors' code repository: sawtooth and edge stimuli broke the symmetry as reported, but the check that drifting sinusoids obey it failed, most likely by chance in a random split of trials. Networks trained on natural scenes also broke the symmetry, judged from the authors' stored outputs without retraining.

## End of run

12 turns, 1 minutes, $1.20 at API prices, result: success.
