# emmorey-2025 · recorder · run 52559075133

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; head -n 5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py emmorey-2025; ls -la transcripts/emmorey-2025 summaries | head -60; grep -n -B3 -A25 'ds005296' targets/dandisets.json
```

**Agent calls Bash**

```bash
wc attempts/emmorey-2025-01.yaml claims/emmorey-2025.yaml; cat claims/emmorey-2025.yaml
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d5ce1e7-4fce-4e75-9b9c-af9d0fda9004/tool-results/bvy498gjf.txt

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

**Agent calls Read**

```json
{
 "file_path": "attempts/emmorey-2025-01.yaml"
}
```

**Agent calls Bash**

```bash
for f in transcripts/emmorey-2025/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (60.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d5ce1e7-4fce-4e75-9b9c-af9d0fda9004/tool-results/bli001iwk.txt

Preview (first 2KB):
  1754  17531 116360 attempts/emmorey-2025-01.yaml
  1091   9367  61710 claims/emmorey-2025.yaml
  2845  26898 178070 total
# Claims for Emmorey, Akers, Martinez, Midgley & Holcomb (2025), Neuropsychologia,
# doi:10.1016/j.neuropsychologia.2025.109171, on OpenNeuro ds005296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the full text in PubMed Central (PMC12302020, the NIH author manuscript
# NIHMS2096386): main text, Methods, figure legends and Tables 1 to 7. The text cites no
# supplement. No PDF and no figure image was available, so nothing below is read from a plot.
# Figure 2, which marks the 15 analysed sites, could not be seen (see "Sites").
#
# Code: the paper links none. Its data statement names only the stimuli and raw EEG on
# OpenNeuro (ds005296, v1.0.0).
#
[... 15 more lines not kept]
```

```
1	schema_version: 3
2	id: emmorey-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005296
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005296.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neuropsychologia.2025.109171
10	date: '2026-12-29'
11	entry: emmorey-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1735 more lines not kept]
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d5ce1e7-4fce-4e75-9b9c-af9d0fda9004/tool-results/b8t0s2slk.txt

Preview (first 2KB):
== transcripts/emmorey-2025/author-report.md
The attempt on emmorey-2025 is finished: 41 of the 43 claims were tested and 2 are blocked. The entry passes its checks and runs from a clean environment. The verifier's package is built, and I have not verified my own work or committed anything.

## 1. Outcomes

30 claims were reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. An asterisk marks an outcome that rests on an assumption, because the readings of the method the claims file allows disagree.

| Claim | Outcome |
|---|---|
| table1-groups-reading-matched | reproduced |
| table3-accuracy (all ten means within 10%) | reproduced |
| fig3-hearing-better-dprime | reproduced* |
| fig3-agreement-dprime-no-group-difference | not reproduced* (one-tailed p = 0.047) |
| dprime-agreement-lowest | reproduced |
| dprime-semantic-double-no-difference | not reproduced* |
| dprime-hearing-word-order-highest | reproduced* |
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d5ce1e7-4fce-4e75-9b9c-af9d0fda9004/tool-results/bvy498gjf.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 562 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d5ce1e7-4fce-4e75-9b9c-af9d0fda9004/tool-results/b8t0s2slk.txt"
}
```

```
1	== transcripts/emmorey-2025/author-report.md
2	The attempt on emmorey-2025 is finished: 41 of the 43 claims were tested and 2 are blocked. The entry passes its checks and runs from a clean environment. The verifier's package is built, and I have not verified my own work or committed anything.
3	
4	## 1. Outcomes
5	
6	30 claims were reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. An asterisk marks an outcome that rests on an assumption, because the readings of the method the claims file allows disagree.
7	
8	| Claim | Outcome |
9	|---|---|
10	| table1-groups-reading-matched | reproduced |
11	| table3-accuracy (all ten means within 10%) | reproduced |
12	| fig3-hearing-better-dprime | reproduced* |
13	| fig3-agreement-dprime-no-group-difference | not reproduced* (one-tailed p = 0.047) |
14	| dprime-agreement-lowest | reproduced |
15	| dprime-semantic-double-no-difference | not reproduced* |
16	| dprime-hearing-word-order-highest | reproduced* |
17	| table4-reading-dprime-semantic-double-overall | reproduced |
18	| table4-reading-dprime-agreement-none | not reproduced (hearing r = .45) |
19	| table4-reading-dprime-word-order-deaf-only | reproduced* |
20	| fig4-semantic-n400 | reproduced |
[... 388 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d5ce1e7-4fce-4e75-9b9c-af9d0fda9004/tool-results/bli001iwk.txt"
}
```

```
1	  1754  17531 116360 attempts/emmorey-2025-01.yaml
2	  1091   9367  61710 claims/emmorey-2025.yaml
3	  2845  26898 178070 total
4	# Claims for Emmorey, Akers, Martinez, Midgley & Holcomb (2025), Neuropsychologia,
5	# doi:10.1016/j.neuropsychologia.2025.109171, on OpenNeuro ds005296.
6	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
7	# 2026-12-29, protocol pilot-20 as stated in docs/protocol.md.
8	#
9	# Text read: the full text in PubMed Central (PMC12302020, the NIH author manuscript
10	# NIHMS2096386): main text, Methods, figure legends and Tables 1 to 7. The text cites no
11	# supplement. No PDF and no figure image was available, so nothing below is read from a plot.
12	# Figure 2, which marks the 15 analysed sites, could not be seen (see "Sites").
13	#
14	# Code: the paper links none. Its data statement names only the stimuli and raw EEG on
15	# OpenNeuro (ds005296, v1.0.0).
16	#
17	# Data the paper used: 66 participants recorded, 62 analysed: 31 deaf ASL signers (mean age
18	# 33.1 years) and 31 hearing monolingual English speakers (mean age 32.0 years). Two hearing
19	# and two deaf participants were excluded (artifact rates in three, one deaf participant
20	# misunderstood the task); the paper does not identify them. Each participant has scores on
[... 1075 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -n -A25 -B8 -i 'ds005296' targets/dandisets.json | cut -c1-600; grep -c catalystneuro targets/dandisets.json; grep -rn -i 'emmorey' --include=* targets papers* datasets* 2>/dev/null | cut -c1-600 | head; cat summaries/README.md; for f in abramson-2023 aimon-2019 aksenov-2026 bech-2026; do echo; echo "== $f"; cat summaries/$f-01.md; done; head -n 3 docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Bash**

```bash
head -c 7000 entries/emmorey-2025/README.md; ls entries/emmorey-2025 questions 2>/dev/null | grep -i -A8 emmorey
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
460
papers/keys.yaml:143:  10.1016/j.neuropsychologia.2025.109171: emmorey-2025
# Attempt summaries

[... 17 more lines not kept]
```

```
# Emmorey et al. (2025) from OpenNeuro ds005296

Tests the findings of [Emmorey, Akers, Martinez, Midgley and Holcomb (2025)](https://doi.org/10.1016/j.neuropsychologia.2025.109171)
on [OpenNeuro ds005296](https://openneuro.org/datasets/ds005296/versions/1.0.1), snapshot 1.0.1: EEG,
responses and reading scores of 31 deaf signers and 31 hearing readers who judged sentences with
semantic, verb agreement, double and word order violations.

| Claim | Outcome |
|---|---|
| The deaf and hearing groups did not differ significantly in English vocabulary, passage comprehension or reading fluency. | Reproduced |
| Mean accuracy in the acceptability judgment task was 79 to 92% for control, semantic, double and word order sentences in both groups, and much lower for agreement violations (37% in deaf and 46% in hearing readers). | Reproduced |
| Hearing readers were more sensitive (higher d') than deaf readers to semantic, double and word order violations, and to violations overall. | Reproduced (assumption) |
| Deaf and hearing readers did not differ in sensitivity (d') to verb agreement violations, which both groups detected poorly. | Not reproduced (assumption) |
| In both groups d' was lower for agreement violations than for semantic, double or word order violations. | Reproduced |
| In neither group did d' differ between semantic and double violations, and in deaf readers word order violations did not differ from semantic or double violations. | Not reproduced (assumption) |
| Hearing readers were more sensitive to word order violations than to semantic or double violations. | Reproduced (assumption) |
| In both groups better reading comprehension went with higher sensitivity (d') to semantic violations, to double violations and to violations overall. | Reproduced |
| Reading comprehension did not correlate with sensitivity (d') to agreement violations in either group. | Not reproduced |
| Sensitivity (d') to word order violations was correlated with reading comprehension 
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Thirty claims reproduced on the dataset, three partially and eight not reproduced, and two blocked for missing data. Seventeen outcomes rest on an assumption: ten on the channels searched for artifacts and the reference, five on the d' formula (two of them also on the error term of the Tukey tests) and two on the names of the frontal sites. Both verification rounds agreed with all 43 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.1. The paper, Emmorey, Akers, Martinez, Midgley and Holcomb (Neuropsychologia, 2025, 109171), records EEG while 31 deaf ASL signers and 31 hearing English speakers read sentences word by word and judge their acceptability, and reports that semantic violations give a larger N400 in deaf readers, that verb agreement violations give a P600 in hearing readers only, that word order violations give a P600 in both groups, and that ERP effects go with reading comprehension in hearing readers only. The claims were written from the author manuscript in PubMed Central, without the figure images, so the six prefrontal and frontal sites, named only in Figure 2, are a reading; the paper links no code. Every claim could be tested but the two on the multiple regressions of Tables 6 and 7, which need years of education. The semantic N400 is larger in deaf readers (-1.53 uV against -0.30 uV, p = 0.0070), the word order P600 is 1.39 uV across groups (p = 0.0001), and the final word is more negative after all four violation types, with no group difference. Hearing readers show the agreement P600 (+1.00 uV, p = 0.0119) and deaf readers do not, but the interaction between the groups has p = 0.0610 against .0234 in the paper; the other three named readings give p = 0.0209 to 0.0464. The hearing group's correlation of the semantic N400 with reading comprehension is r = .102 against .374, and no reading or variant makes it significant. Sensitivity to agreement violations differs between the groups (one-tailed p = 0.0471, t = 1.70 against 0.43) and correlates with reading in hearing readers (r = .452, p = 0.0106), where the paper has neither. The artifact threshold of 100 uV on the eye and scalp channels rejects 8.1% of deaf and 8.8% of hearing trials, the reverse of the paper's order (9.3% and 7.8%); 70 uV on the eye channels alone comes closer (9.6% and 7.5%) and would change nine outcomes, four for the better and five for the worse, but the wider set was kept because the paper speaks of artifact including eye movements and blinks. Round 1 found that this mismatch was not mentioned, that the Tukey error term, chosen after the results were tabulated, alone decides `dprime-semantic-double-no-difference` under the adopted d', and that variants were missing for the two late recordings, the frontal sites and a minimum number of trials; in reply these were run, F7 and F8 in place of F3 and F4 changing five outcomes, and the statement that most readings were fixed before any comparison was seen was withdrawn, as no dated record shows it. Round 2 found that the text understated how many variants change two of the absence claims (five and six of the twelve do) and that the summary left out the nine critical-word outcomes that a minimum number of trials changes, which were corrected. The author asked a reader no questions. The author's run took about 30 minutes, and the notebook takes about 90 seconds and streams about 8.6 GB. No notebook run failed; a few of the author's own scripts crashed during development and were fixed.

Years of education are not in the dataset, which gives only the highest degree, and this blocks the two regression claims (major). The paper calls the deposited EEG raw, but the processing history in all 62 .set files shows a band-pass filter of 0.01 to 30 Hz applied before deposit, the JSON sidecars give another pass band, .1-30Hz, and the unfiltered recording is not available (major). The ASL-SRT scores of the deaf group have a mean of 13.67 (SD 3.61) in 30 participants where the paper's Table 1 gives 23.6 (SD 5.3), and the column has no description, so which version or scoring it holds cannot be told (major). The other findings on the data are minor. The events JSON file is empty, seven columns of participants.tsv have an empty description, among them all scores, the Group codes 1 and 2 are not explained, the channels files give no type or unit, and the README describes a keyboard and a headset where the paper has a gamepad. Of 136580 events, 188 have codes defined nowhere in the dataset, eighteen sentences have no usable response code, sub-14 and sub-50 each lack a final-word code and sub-35 lacks one sentence. The dataset holds the 62 participants analysed and does not mention the four excluded, and the original file names mark four deaf participants with the letter N that all hearing participants have. Two deaf-group means differ slightly from Table 1, PPVT 197.81 against 198.1 and Reading Fluency 78.42 against 78.9. In sub-10 and sub-16 the brain response to each word comes 56 and 40 ms later than in the others, which could be a constant offset of the event codes or a slow response; correcting it or leaving the two out changes no outcome. In the paper, t(60) = -1.57 is printed with p < .002 but has p = .06 one-tailed, the Discussion gives the link between reading and sensitivity to word order violations to hearing readers where the Results and Table 4 give it to deaf readers, and the rejected trials (11.4, 9.3%, and 8.7, 7.8%) imply about 123 and 112 trials per participant where the design has 180. Three questions are put to the paper's authors: how trials with artifact were found and whether the data were re-referenced, how d' was calculated, whether the t-tests were one-tailed and which ANOVA stands behind the Tukey tests, and whether the final-word window was 350 to 550 or 350 to 500 ms.

The author's points on the protocol: it does not say when to choose the adopted reading if the readings may differ; it says the rule for several readings does not apply to claims of absence, but here the paper's own test is underspecified, so every reading was run and one adopted as an assumption; when all readings agree the artifact threshold is still not the paper's, and `assumed` was left off with a deviation recorded; it does not cover blocked claims with a possible stand-in, and the regressions were blocked with a fit on years guessed from the degree shown and labelled as not a test; its examples of a clock check do not fit word-by-word EEG, and the response to each word by thirds of the session and the blinks after the cross that permits them were used; 189 checksums are too many for the notebook's header, so a cell prints them; and the filter history sits at the end of large `.set` files, so byte ranges of the pinned address were read.
E
{ echo '# emmorey-2025, Emmorey et al. 2025'; echo; fold -s -w 79 $TMPDIR/n.txt | sed 's/ *$//'; } > docs/pilot-notes/emmorey-2025-01.md
cat > summaries/emmorey-2025-01.md <<'E'
Most of the paper's main findings held up in this data: semantic violations gave a larger N400 in deaf than in hearing readers, verb agreement violations gave a P600 in hearing readers only, and word order violations gave a P600 in both groups. The direct group comparison of the agreement P600 narrowly missed significance (p = 0.061), most likely because the paper does not describe its artifact rejection. The reported link between a smaller semantic N400 and better reading in hearing readers did not reproduce under any reading of the method. Deaf and hearing readers also differed in sensitivity to agreement errors, where the paper, which gives no d' formula, found no difference. The regressions predicting reading comprehension could not be tested because years of education are not deposited.
E
wc -w summaries/emmorey-2025-01.md docs/pilot-notes/emmorey-2025-01.md; grep -nE '—|–|\brather\b|\*\*' summaries/emmorey-2025-01.md docs/pilot-notes/emmorey-2025-01.md; git status --short; cat docs/pilot-notes/emmorey-2025-01.md
```

```
129 summaries/emmorey-2025-01.md
1198 docs/pilot-notes/emmorey-2025-01.md
1327 total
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
?? docs/pilot-notes/emmorey-2025-01.md
?? scripts
?? summaries/emmorey-2025-01.md
# emmorey-2025, Emmorey et al. 2025

Thirty claims reproduced on the dataset, three partially and eight not
reproduced, and two blocked for missing data. Seventeen outcomes rest on an
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/emmorey-2025-01.md <<'E'
Most of the paper's main findings held up in this data: semantic violations gave a larger N400 in deaf than in hearing readers, agreement violations gave a P600 in hearing readers only, and word order violations gave a P600 in both groups. The direct group comparison of the agreement P600 narrowly missed significance (p = 0.061), most likely because the paper does not describe its artifact rejection. The link between a smaller semantic N400 and better reading in hearing readers did not reproduce under any reading tried. The groups also differed in sensitivity to agreement violations, where the paper, which gives no d' formula, found no difference. The regressions predicting reading comprehension could not be tested because years of education are missing from the dataset.
E
wc -w summaries/emmorey-2025-01.md; git status --short docs summaries; ls -la scripts 2>&1 | head -3
```

```
125 summaries/emmorey-2025-01.md
?? docs/pilot-notes/emmorey-2025-01.md
?? summaries/emmorey-2025-01.md
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 16:02 scripts
```

**Agent**

The summary is still over the 120-word limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/emmorey-2025-01.md <<'E'
Most of the paper's main findings held up in this data: semantic violations gave a larger N400 in deaf than in hearing readers, agreement violations gave a P600 in hearing readers only, and word order violations gave a P600 in both groups. The group difference in the agreement P600 narrowly missed significance (p = 0.061), most likely because the paper does not describe its artifact rejection. The link between a smaller semantic N400 and better reading in hearing readers did not reproduce under any reading tried. The groups also differed in sensitivity to agreement violations, where the paper, which gives no d' formula, found no difference. The regressions predicting reading comprehension could not be tested because the dataset lacks years of education.
E
sed -i "s/The groups also differed in sensitivity to agreement violations, where the paper, which gives no d' formula, found no difference\./Sensitivity to agreement violations differed between the groups, unlike in the paper, which gives no d' formula./" summaries/emmorey-2025-01.md
wc -w summaries/emmorey-2025-01.md; cat summaries/emmorey-2025-01.md
```

```
119 summaries/emmorey-2025-01.md
Most of the paper's main findings held up in this data: semantic violations gave a larger N400 in deaf than in hearing readers, agreement violations gave a P600 in hearing readers only, and word order violations gave a P600 in both groups. The group difference in the agreement P600 narrowly missed significance (p = 0.061), most likely because the paper does not describe its artifact rejection. The link between a smaller semantic N400 and better reading in hearing readers did not reproduce under any reading tried. Sensitivity to agreement violations differed between the groups, unlike in the paper, which gives no d' formula. The regressions predicting reading comprehension could not be tested because the dataset lacks years of education.
```

**Agent**

# emmorey-2025, Emmorey et al. 2025

Thirty claims reproduced on the dataset, three partially and eight not reproduced, and two blocked for missing data. Seventeen outcomes rest on an assumption: ten on the channels searched for artifacts and the reference, five on the d' formula (two of them also on the error term of the Tukey tests) and two on the names of the frontal sites. Both verification rounds agreed with all 43 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.1. The paper, Emmorey, Akers, Martinez, Midgley and Holcomb (Neuropsychologia, 2025, 109171), records EEG while 31 deaf ASL signers and 31 hearing English speakers read sentences word by word and judge their acceptability, and reports that semantic violations give a larger N400 in deaf readers, that verb agreement violations give a P600 in hearing readers only, that word order violations give a P600 in both groups, and that ERP effects go with reading comprehension in hearing readers only. The claims were written from the author manuscript in PubMed Central, without the figure images, so the six prefrontal and frontal sites, named only in Figure 2, are a reading; the paper links no code. Every claim could be tested but the two on the multiple regressions of Tables 6 and 7, which need years of education. The semantic N400 is larger in deaf readers (-1.53 uV against -0.30 uV, p = 0.0070), the word order P600 is 1.39 uV across groups (p = 0.0001), and the final word is more negative after all four violation types, with no group difference. Hearing readers show the agreement P600 (+1.00 uV, p = 0.0119) and deaf readers do not, but the interaction between the groups has p = 0.0610 against .0234 in the paper; the other three named readings give p = 0.0209 to 0.0464. The hearing group's correlation of the semantic N400 with reading comprehension is r = .102 against .374, and no reading or variant makes it significant. Sensitivity to agreement violations differs between the groups (one-tailed p = 0.0471, t = 1.70 against 0.43) and correlates with reading in hearing readers (r = .452, p = 0.0106), where the paper has neither. The artifact threshold of 100 uV on the eye and scalp channels rejects 8.1% of deaf and 8.8% of hearing trials, the reverse of the paper's order (9.3% and 7.8%); 70 uV on the eye channels alone comes closer (9.6% and 7.5%) and would change nine outcomes, four for the better and five for the worse, but the wider set was kept because the paper speaks of artifact including eye movements and blinks. Round 1 found that this mismatch was not mentioned, that the Tukey error term, chosen after the results were tabulated, alone decides `dprime-semantic-double-no-difference` under the adopted d', and that variants were missing for the two late recordings, the frontal sites and a minimum number of trials; in reply these were run, F7 and F8 in place of F3 and F4 changing five outcomes, and the statement that most readings were fixed before any comparison was seen was withdrawn, as no dated record shows it. Round 2 found that the text understated how many variants change two of the absence claims (five and six of the twelve do) and that the summary left out the nine critical-word outcomes that a minimum number of trials changes, which were corrected. The author asked a reader no questions. The author's run took about 30 minutes, and the notebook takes about 90 seconds and streams about 8.6 GB. No notebook run failed; a few of the author's own scripts crashed during development and were fixed.

Years of education are not in the dataset, which gives only the highest degree, and this blocks the two regression claims (major). The paper calls the deposited EEG raw, but the processing history in all 62 .set files shows a band-pass filter of 0.01 to 30 Hz applied before deposit, the JSON sidecars give another pass band, .1-30Hz, and the unfiltered recording is not available (major). The ASL-SRT scores of the deaf group have a mean of 13.67 (SD 3.61) in 30 participants where the paper's Table 1 gives 23.6 (SD 5.3), and the column has no description, so which version or scoring it holds cannot be told (major). The other findings on the data are minor. The events JSON file is empty, seven columns of participants.tsv have an empty description, among them all scores, the Group codes 1 and 2 are not explained, the channels files give no type or unit, and the README describes a keyboard and a headset where the paper has a gamepad. Of 136580 events, 188 have codes defined nowhere in the dataset, eighteen sentences have no usable response code, sub-14 and sub-50 each lack a final-word code and sub-35 lacks one sentence. The dataset holds the 62 participants analysed and does not mention the four excluded, and the original file names mark four deaf participants with the letter N that all hearing participants have. Two deaf-group means differ slightly from Table 1, PPVT 197.81 against 198.1 and Reading Fluency 78.42 against 78.9. In sub-10 and sub-16 the brain response to each word comes 56 and 40 ms later than in the others, which could be a constant offset of the event codes or a slow response; correcting it or leaving the two out changes no outcome. In the paper, t(60) = -1.57 is printed with p < .002 but has p = .06 one-tailed, the Discussion gives the link between reading and sensitivity to word order violations to hearing readers where the Results and Table 4 give it to deaf readers, and the rejected trials (11.4, 9.3%, and 8.7, 7.8%) imply about 123 and 112 trials per participant where the design has 180. Three questions are put to the paper's authors: how trials with artifact were found and whether the data were re-referenced, how d' was calculated, whether the t-tests were one-tailed and which ANOVA stands behind the Tukey tests, and whether the final-word window was 350 to 550 or 350 to 500 ms.

The author's points on the protocol: it does not say when to choose the adopted reading if the readings may differ; it says the rule for several readings does not apply to claims of absence, but here the paper's own test is underspecified, so every reading was run and one adopted as an assumption; when all readings agree the artifact threshold is still not the paper's, and `assumed` was left off with a deviation recorded; it does not cover blocked claims with a possible stand-in, and the regressions were blocked with a fit on years guessed from the degree shown and labelled as not a test; its examples of a clock check do not fit word-by-word EEG, and the response to each word by thirds of the session and the blinks after the cross that permits them were used; 189 checksums are too many for the notebook's header, so a cell prints them; and the filter history sits at the end of large `.set` files, so byte ranges of the pinned address were read.

---

Most of the paper's main findings held up in this data: semantic violations gave a larger N400 in deaf than in hearing readers, agreement violations gave a P600 in hearing readers only, and word order violations gave a P600 in both groups. The group difference in the agreement P600 narrowly missed significance (p = 0.061), most likely because the paper does not describe its artifact rejection. The link between a smaller semantic N400 and better reading in hearing readers did not reproduce under any reading tried. Sensitivity to agreement violations differed between the groups, unlike in the paper, which gives no d' formula. The regressions predicting reading comprehension could not be tested because the dataset lacks years of education.

## End of run

13 turns, 1 minutes, $1.33 at API prices, result: success.
