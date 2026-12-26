# huszar-2026 · recorder · run 51902545923

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py huszar-2026; ls -la transcripts/huszar-2026 summaries | head -40; wc attempts/huszar-2026-01.yaml claims/huszar-2026.yaml transcripts/huszar-2026/*report.md; grep -n -B3 -A25 '001880' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/huszar-2026.yaml
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/b4uiw8052.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
[... 17 more lines not kept]
```

```
<persisted-output>
Output too large (73KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/bv5o18z2o.txt

Preview (first 2KB):
# Claims for Huszar, Kirsanov et al. (2026), Neuron, "Developmentally defined subcircuits in the
# hippocampus support spatial learning", doi:10.1016/j.neuron.2026.07.023; its data are in
# DANDI:001880.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did not look at the
# dandiset's data or files; only its title and description on the archive were read ("Simultaneous
# electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward
# association task").
#
# Text read. The full text in PubMed Central (PMC13573635, JATS XML flattened), stored as the
# version of record; its own notice says it is the accepted, unedited manuscript. It holds the
# Summary, Results, Discussion, STAR Methods, the legends of Figures 1 to 8 and the key resources
# table. NOT READ, because not supplied: the supplement (Figures S1 to S8 and their legends; only
# their titles are in the text) and any image of the main figures (no PDF). The main findings rest
# on the main text and Methods. The claims whose id starts with "figs" rest on the Results
# sentences that cite the supplementary panels; their numbers, tests and panel-level choices are
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/huszar-2026-01.yaml
```

```
<persisted-output>
Output too large (106.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/b3gqlawyr.txt

Preview (first 2KB):
schema_version: 3
id: huszar-2026-01
datasets:
- archive: dandi
  id: 001880
  version: 0.261007.1849
  doi: 10.48324/dandi.001880/0.261007.1849
  relation: primary
- archive: dandi
  id: '000552'
  version: 0.261113.1035
  doi: 10.48324/dandi.000552/0.261113.1035
  relation: reuses
paper: doi:10.1016/j.neuron.2026.07.023
date: '2026-12-25'
entry: huszar-2026
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/huszar-2026/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/bfg7nlejf.txt

Preview (first 2KB):
=== transcripts/huszar-2026/author-report.md
The `huszar-2026` attempt is finished: the entry is locked and checked, all three notebooks ran cleanly, and the record and handover are written. Of 57 claims, 27 are reproduced, 8 partially reproduced, 12 not reproduced and 10 blocked. Nothing is committed.

After the full run I edited only text: one misquoted interval (figs4k) and notes on seed sensitivity. Every code cell still matches the executed copies, but the next `run` will execute everything again (about 100 minutes).

## 1. Outcomes

Claims marked * change outcome across the five seeds; the table gives the outcome under each claim's own seed.

| Claim | Outcome |
|---|---|
| cell-counts | reproduced |
| light-responsive-counts | partial (CA1 379 against 330, CA3 276 against 277) |
| fig1d-sbd-correlation-behavior | reproduced |
| figs1gh-sbd-correlation-spwr | reproduced |
| figs1gh-spwr-correlation-unchanged | reproduced |
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/b4uiw8052.txt",
 "allow_large": true
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	== docs/pilot-notes/adams-2017-01.md
7	# adams-2017, Adams et al. 2017
8	
9	Three claims reproduced on the dataset and seven not reproduced; the four
10	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
11	`with_inputs`) are counted apart, with one reproduced and three not
12	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
13	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
14	`table3-analysis-subset`, that a PD participant with an empty Impact field
15	counts as Mild, and `individual-features-unreliable` and
16	`under-400-words-sufficient`, on the readings and cleaning used where the
17	criterion fixes only the evaluation scheme. The first verification round
18	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
19	the record had not reproduced; the author took it. The second round agreed
20	with all 15, and nothing was proposed after it, so there was no third round.
[... 578 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/bfg7nlejf.txt",
 "allow_large": true
}
```

```
1	=== transcripts/huszar-2026/author-report.md
2	The `huszar-2026` attempt is finished: the entry is locked and checked, all three notebooks ran cleanly, and the record and handover are written. Of 57 claims, 27 are reproduced, 8 partially reproduced, 12 not reproduced and 10 blocked. Nothing is committed.
3	
4	After the full run I edited only text: one misquoted interval (figs4k) and notes on seed sensitivity. Every code cell still matches the executed copies, but the next `run` will execute everything again (about 100 minutes).
5	
6	## 1. Outcomes
7	
8	Claims marked * change outcome across the five seeds; the table gives the outcome under each claim's own seed.
9	
10	| Claim | Outcome |
11	|---|---|
12	| cell-counts | reproduced |
13	| light-responsive-counts | partial (CA1 379 against 330, CA3 276 against 277) |
14	| fig1d-sbd-correlation-behavior | reproduced |
15	| figs1gh-sbd-correlation-spwr | reproduced |
16	| figs1gh-spwr-correlation-unchanged | reproduced |
17	| figs1ij-robust-sample-firing | partial (15 of 18 comparisons) |
18	| trials-per-session | reproduced |
19	| fig2c-learning-curve | partial (4 of 6 comparisons) |
20	| fig2d-memory-retrieval | reproduced |
[... 441 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/b3gqlawyr.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: huszar-2026-01
3	datasets:
4	- archive: dandi
5	  id: 001880
6	  version: 0.261007.1849
7	  doi: 10.48324/dandi.001880/0.261007.1849
8	  relation: primary
9	- archive: dandi
10	  id: '000552'
11	  version: 0.261113.1035
12	  doi: 10.48324/dandi.000552/0.261113.1035
13	  relation: reuses
14	paper: doi:10.1016/j.neuron.2026.07.023
15	date: '2026-12-25'
16	entry: huszar-2026
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 1775 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6cd228c-59ce-44d8-bfb8-606ad772be8c/tool-results/bv5o18z2o.txt",
 "allow_large": true
}
```

```
1	# Claims for Huszar, Kirsanov et al. (2026), Neuron, "Developmentally defined subcircuits in the
2	# hippocampus support spatial learning", doi:10.1016/j.neuron.2026.07.023; its data are in
3	# DANDI:001880.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did not look at the
6	# dandiset's data or files; only its title and description on the archive were read ("Simultaneous
7	# electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward
8	# association task").
9	#
10	# Text read. The full text in PubMed Central (PMC13573635, JATS XML flattened), stored as the
11	# version of record; its own notice says it is the accepted, unedited manuscript. It holds the
12	# Summary, Results, Discussion, STAR Methods, the legends of Figures 1 to 8 and the key resources
13	# table. NOT READ, because not supplied: the supplement (Figures S1 to S8 and their legends; only
14	# their titles are in the text) and any image of the main figures (no PDF). The main findings rest
15	# on the main text and Methods. The claims whose id starts with "figs" rest on the Results
16	# sentences that cite the supplementary panels; their numbers, tests and panel-level choices are
17	# not known here, and each such claim says so. The significance marks and effect sizes printed
18	# only inside the main panels are not known either.
19	#
20	# Code read. github.com/rhuszar/optotag_ca1ca3, commit 4417252309eb1a858834fd1bebf4cbe5f4266f9e
[... 1146 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/huszar-2026-01.md <<'E'
# huszar-2026, Huszar et al. 2026

Twenty-five claims reproduced on the dataset, seven partially, 13 not
reproduced and ten blocked, all ten for missing data; the two claims on the
spatial alternation recordings of Huszar et al. (2022) (`data: elsewhere`),
read from their NWB copy, DANDI:000552, are counted apart, both reproduced.
Fifteen outcomes rest on an assumption and six change with the random seed. The
first verification round agreed with all 57 outcomes but found that the
decoders used an active set of 1000 points where MATLAB takes 2000; with that
corrected `fig6c-ca1-not-ca3` moved from partially reproduced to not reproduced
under the claim's seed, though the other four seeds still give partially
reproduced. The second round agreed with all 57, and nothing was proposed after
it, so there was no third round. It pins version 0.261007.1849, the only
published version. The paper, Huszar, Kirsanov et al., "Developmentally defined
subcircuits in the hippocampus support spatial learning" (Neuron, 2026),
records CA1 and CA3 in eight mice over 42 sessions of a place-reward task and
reports that pyramidal cells of the same birthdate (SBD) are more correlated
than pairs of different birthdate (DBD), that contrastive PCA of sharp
wave-ripples before and after learning finds a new subspace that grows with
learning, is strongest near rewards and predicts memory retrieval, and that SBD
cells coordinate their contributions to decoding position from it and converge
on interneurons it modulates, PV cells among them. The claims were written from
the accepted manuscript without its supplement or an image of its figures, so
24 claims rest on Results sentences about panels nobody has read. The SBD
correlations reproduce in behavior and in ripples, and so do the growth of the
new subspace (0.196 [0.142, 0.251]), its return in Probe 2, its strength near
rewards and the lower error of its decoder there. `fig3a-new-old-subspaces` is
partial: 11 or 14 sessions have fewer than five components against the paper's
6, and the two subspaces are separate only under the code's rule, by
construction. Expression in Probe 2 does not predict retrieval (R2 0.005
against 0.11), and the two previous-day claims fail on 13 pairs of days, which
may be too few. None of the four main claims of Figure 6 reproduces, and the
result depends on the baseline of the importance weights: with each cell's
minimum, as in the paper's code, the SBD minus DBD difference of Figure 6A is
-0.0026 [-0.0053, 0.00001], and with numerical zero it is 0.0046 [0.0021,
0.0073] and reproduces under all five seeds, but the old decoder then shows a
difference too, where the paper finds none. The connection test as the Methods
give it links 16.9% of all pairs and gives SBD input to 69.4% of CA1 and 74.4%
of CA3 interneurons against 38.4% and 47.5%; the cause was not found, and the
convergence and in-degree claims inherit it. The seven claims on PV and SST
cells and the three on latency classes are blocked. Round 1 also found that the
non-overlap in Figure 3A could not fail, that the unchanged ripple correlations
rest on an unpaired test (p = 0.11, against 0.028 paired) and that light sources
were wrongly matched to cells; in reply the text was corrected, all 219
labelled cells in sessions with pulses got a latency, and a fourth notebook
repeated 20 claims with speed computed from the positions. Round 2 found
sentences the outputs did not support, among them that the lag of the stored
speed explains none of the failures, which were corrected: with speed from the
positions `fig7b-interneuron-modulation` would reproduce under all five seeds,
and it was kept as not reproduced because the claims file names the stored
speed. Three questions went to a reader in `questions/huszar-2026.yaml`: the
percentile of `figs7d-convergence-coordination`, which would reproduce with the
percentile taken over all pairs with an index, the word "only" in
`fig5c-new-decoder-near-reward`, and the paper's second data address. The three
notebooks took 42, 46 and 11 minutes at first, and the four about 102 minutes at
the end. No final run failed; one test of the repository's site build failed
during the first revision, with or without the author's changes, and was left
alone.

In session 2_221102 the ripple times are 3.34 s late against the spikes
(critical): at the stored times all units together fire at 304 to 363 Hz, as at
other times, and with the ripples moved 3.34 s earlier at 1255 to 1484 Hz, so an
analysis of ripples in this session measures activity outside them. The stored
speed lags the position by half a second in all 42 sessions, which applies
running thresholds to the wrong moments, and the files do not say how it was
computed (major). The units have no PV or SST label, no waveform and no quality
measure, so the paper's Figure 8 cannot be tested (major). 14 of the 35 sessions
with light-response labels have no light pulses, so the labels and latency
classes cannot be checked there (major). The labels mark 379 CA1 pyramidal cells
where the paper counts 330 (CA3 276 against 277) and are also set on 798
interneurons, the flag for a long-latency response is in 8 sessions only, and
how the labels were made is not described (major). The names of the light
sources leave out shanks of the CA3 units in 17 of the 21 sessions with pulses;
the genotype is "Wild type" in every file, for the Tbr2-CreER x Ai32 mouse too;
session 6_230307 gives a rat strain and another sex than the same mouse's other
sessions; the electrode locations are "unknown"; and the 23 further sessions of
the consecutive-day analysis are not in the dandiset (all minor). In
DANDI:000552, 22 of the 64 sessions used list no home cage period beside the
maze (minor). The paper's second data address, a lab server, redirected on
2026-12-25 to a general page that does not list this dataset. The paper's
Methods and code differ on the baseline of the importance weights and on the
rule for a significant contrastive component, and its text gives 1644
interneurons in one place and 1630 in another. Five questions are put to the
paper's authors: which running bouts enter the distance to reward, which part of
the recording enters the connection test and whether its result was screened
further, which bins enter the interneuron model, what the forward arm of a trial
is in this task, and which samples enter the importance-weight correlations.

The author's points on the protocol: it gives no seed rule for steps that
several claims share, and one claim's five seeds were used for each shared step;
the claims file points to Zenodo for the alternation task (46 GB, about 1.35
MB/s), and the NWB copy was used and recorded as a second dataset; any edit to an
entry invalidates its run, even when only conclusions change, and the code cells
were compared instead; some criteria define only full reproduction, and the
general definition of partial was used for `light-responsive-counts`; "adopt one
reading" and "reproduced under either" can conflict, and each claim's own
criterion was followed; 24 claims rest on supplementary panels nobody has read,
and they were tested as the criteria say; there is no clear place for sessions
the paper used but did not deposit, which were recorded as a finding; and absence
claims judged on hundreds of thousands of pairs fail on tiny effects
(`figs5b-components-not-place-tuned`), where the criterion's outcome was kept and
the effect sizes given.
E
cat > summaries/huszar-2026-01.md <<'E'
The paper's findings on learning mostly hold up in this data, but its link between neurons born together and reward coding does not. Same-birthdate pyramidal cells are more correlated than other pairs, and the "new" activity patterns of post-learning sharp wave-ripples grow with learning, strengthen near rewards and return in the later probe. These patterns did not predict memory retrieval across sessions (R2 0.005 against 0.11). Same-birthdate cells did not coordinate more in decoding position, a result that depends on a baseline the paper's Methods and code define differently. Their convergence on interneurons held only in part, as the connection test found far more connections than the paper, and the PV and SST findings could not be tested because the dataset lacks those labels.
E
wc -w summaries/huszar-2026-01.md; awk 'length>80' docs/pilot-notes/huszar-2026-01.md
grep -nP '—|–|\brather\b|\*\*' docs/pilot-notes/huszar-2026-01.md summaries/huszar-2026-01.md
grep -c '^  assumed: true' attempts/huszar-2026-01.yaml; grep -c '^  seed_sensitive: true' attempts/huszar-2026-01.yaml; grep -c '^- id: figs' claims/huszar-2026.yaml
cat summaries/README.md summaries/allen-2026-01.md; git status --short
```

```
124 summaries/huszar-2026-01.md
MB/s), and the NWB copy was used and recorded as a second dataset; any edit to an
the paper used but did not deposit, which were recorded as a finding; and absence
(`figs5b-components-not-place-tuned`), where the criterion's outcome was kept and
15
6
24
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/huszar-2026-01.md <<'E'
The paper's findings on learning mostly hold up in this data, but its link between neurons born together and reward coding does not. Same-birthdate pyramidal cells are more correlated than other pairs, and the "new" activity patterns of post-learning sharp wave-ripples grow with learning, strengthen near rewards and return in the later probe. These patterns did not predict memory retrieval across sessions (R2 0.005 against 0.11). Same-birthdate cells did not coordinate more in decoding position, a result that depends on a baseline the paper's Methods and code define differently. Their convergence on interneurons held only in part, as the connection test found far more connections than the paper, and the PV and SST findings could not be tested without cell labels.
E
wc -w summaries/huszar-2026-01.md
python - <<'E'
import textwrap
p='docs/pilot-notes/huszar-2026-01.md'
h,*ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n')
E
awk 'length>79' docs/pilot-notes/huszar-2026-01.md; ls -la scripts; git status --short docs summaries; cat docs/pilot-notes/huszar-2026-01.md
```

```
121 summaries/huszar-2026-01.md
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 05:25 scripts
?? docs/pilot-notes/huszar-2026-01.md
?? summaries/huszar-2026-01.md
# huszar-2026, Huszar et al. 2026

Twenty-five claims reproduced on the dataset, seven partially, 13 not
reproduced and ten blocked, all ten for missing data; the two claims on the
spatial alternation recordings of Huszar et al. (2022) (`data: elsewhere`),
read from their NWB copy, DANDI:000552, are counted apart, both reproduced.
Fifteen outcomes rest on an assumption and six change with the random seed. The
first verification round agreed with all 57 outcomes but found that the
decoders used an active set of 1000 points where MATLAB takes 2000; with that
corrected `fig6c-ca1-not-ca3` moved from partially reproduced to not reproduced
under the claim's seed, though the other four seeds still give partially
reproduced. The second round agreed with all 57, and nothing was proposed after
it, so there was no third round. It pins version 0.261007.1849, the only
published version. The paper, Huszar, Kirsanov et al., "Developmentally defined
subcircuits in the hippocampus support spatial learning" (Neuron, 2026),
records CA1 and CA3 in eight mice over 42 sessions of a place-reward task and
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/ in decoding position, a result that depends on a baseline the/ in decoding position, but this depends on a baseline the/; s/^The paper.s findings on learning mostly hold up/The learning findings mostly hold up/; s/but its link between/but the link between/' summaries/huszar-2026-01.md
wc -w summaries/huszar-2026-01.md; cat summaries/huszar-2026-01.md; git status --short docs summaries
```

```
118 summaries/huszar-2026-01.md
The learning findings mostly hold up in this data, but the link between neurons born together and reward coding does not. Same-birthdate pyramidal cells are more correlated than other pairs, and the "new" activity patterns of post-learning sharp wave-ripples grow with learning, strengthen near rewards and return in the later probe. These patterns did not predict memory retrieval across sessions (R2 0.005 against 0.11). Same-birthdate cells did not coordinate more in decoding position, but this depends on a baseline the paper's Methods and code define differently. Their convergence on interneurons held only in part, as the connection test found far more connections than the paper, and the PV and SST findings could not be tested without cell labels.
?? docs/pilot-notes/huszar-2026-01.md
?? summaries/huszar-2026-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/huszar-2026-01.md` and `summaries/huszar-2026-01.md`. Nothing else was changed or committed.

# huszar-2026, Huszar et al. 2026

Twenty-five claims reproduced on the dataset, seven partially, 13 not reproduced and ten blocked, all ten for missing data; the two claims on the spatial alternation recordings of Huszar et al. (2022) (`data: elsewhere`), read from their NWB copy, DANDI:000552, are counted apart, both reproduced. Fifteen outcomes rest on an assumption and six change with the random seed. The first verification round agreed with all 57 outcomes but found that the decoders used an active set of 1000 points where MATLAB takes 2000; with that corrected `fig6c-ca1-not-ca3` moved from partially reproduced to not reproduced under the claim's seed, though the other four seeds still give partially reproduced. The second round agreed with all 57, and nothing was proposed after it, so there was no third round. It pins version 0.261007.1849, the only published version. The paper, Huszar, Kirsanov et al., "Developmentally defined subcircuits in the hippocampus support spatial learning" (Neuron, 2026), records CA1 and CA3 in eight mice over 42 sessions of a place-reward task and reports that pyramidal cells of the same birthdate (SBD) are more correlated than pairs of different birthdate (DBD), that contrastive PCA of sharp wave-ripples before and after learning finds a new subspace that grows with learning, is strongest near rewards and predicts memory retrieval, and that SBD cells coordinate their contributions to decoding position from it and converge on interneurons it modulates, PV cells among them. The claims were written from the accepted manuscript without its supplement or an image of its figures, so 24 claims rest on Results sentences about panels nobody has read. The SBD correlations reproduce in behavior and in ripples, and so do the growth of the new subspace (0.196 [0.142, 0.251]), its return in Probe 2, its strength near rewards and the lower error of its decoder there. `fig3a-new-old-subspaces` is partial: 11 or 14 sessions have fewer than five components against the paper's 6, and the two subspaces are separate only under the code's rule, by construction. Expression in Probe 2 does not predict retrieval (R2 0.005 against 0.11), and the two previous-day claims fail on 13 pairs of days, which may be too few. None of the four main claims of Figure 6 reproduces, and the result depends on the baseline of the importance weights: with each cell's minimum, as in the paper's code, the SBD minus DBD difference of Figure 6A is -0.0026 [-0.0053, 0.00001], and with numerical zero it is 0.0046 [0.0021, 0.0073] and reproduces under all five seeds, but the old decoder then shows a difference too, where the paper finds none. The connection test as the Methods give it links 16.9% of all pairs and gives SBD input to 69.4% of CA1 and 74.4% of CA3 interneurons against 38.4% and 47.5%; the cause was not found, and the convergence and in-degree claims inherit it. The seven claims on PV and SST cells and the three on latency classes are blocked. Round 1 also found that the non-overlap in Figure 3A could not fail, that the unchanged ripple correlations rest on an unpaired test (p = 0.11, against 0.028 paired) and that light sources were wrongly matched to cells; in reply the text was corrected, all 219 labelled cells in sessions with pulses got a latency, and a fourth notebook repeated 20 claims with speed computed from the positions. Round 2 found sentences the outputs did not support, among them that the lag of the stored speed explains none of the failures, which were corrected: with speed from the positions `fig7b-interneuron-modulation` would reproduce under all five seeds, and it was kept as not reproduced because the claims file names the stored speed. Three questions went to a reader in `questions/huszar-2026.yaml`: the percentile of `figs7d-convergence-coordination`, which would reproduce with the percentile taken over all pairs with an index, the word "only" in `fig5c-new-decoder-near-reward`, and the paper's second data address. The three notebooks took 42, 46 and 11 minutes at first, and the four about 102 minutes at the end. No final run failed; one test of the repository's site build failed during the first revision, with or without the author's changes, and was left alone.

In session 2_221102 the ripple times are 3.34 s late against the spikes (critical): at the stored times all units together fire at 304 to 363 Hz, as at other times, and with the ripples moved 3.34 s earlier at 1255 to 1484 Hz, so an analysis of ripples in this session measures activity outside them. The stored speed lags the position by half a second in all 42 sessions, which applies running thresholds to the wrong moments, and the files do not say how it was computed (major). The units have no PV or SST label, no waveform and no quality measure, so the paper's Figure 8 cannot be tested (major). 14 of the 35 sessions with light-response labels have no light pulses, so the labels and latency classes cannot be checked there (major). The labels mark 379 CA1 pyramidal cells where the paper counts 330 (CA3 276 against 277) and are also set on 798 interneurons, the flag for a long-latency response is in 8 sessions only, and how the labels were made is not described (major). The names of the light sources leave out shanks of the CA3 units in 17 of the 21 sessions with pulses; the genotype is "Wild type" in every file, for the Tbr2-CreER x Ai32 mouse too; session 6_230307 gives a rat strain and another sex than the same mouse's other sessions; the electrode locations are "unknown"; and the 23 further sessions of the consecutive-day analysis are not in the dandiset (all minor). In DANDI:000552, 22 of the 64 sessions used list no home cage period beside the maze (minor). The paper's second data address, a lab server, redirected on 2026-12-25 to a general page that does not list this dataset. The paper's Methods and code differ on the baseline of the importance weights and on the rule for a significant contrastive component, and its text gives 1644 interneurons in one place and 1630 in another. Five questions are put to the paper's authors: which running bouts enter the distance to reward, which part of the recording enters the connection test and whether its result was screened further, which bins enter the interneuron model, what the forward arm of a trial is in this task, and which samples enter the importance-weight correlations.

The author's points on the protocol: it gives no seed rule for steps that several claims share, and one claim's five seeds were used for each shared step; the claims file points to Zenodo for the alternation task (46 GB, about 1.35 MB/s), and the NWB copy was used and recorded as a second dataset; any edit to an entry invalidates its run, even when only conclusions change, and the code cells were compared instead; some criteria define only full reproduction, and the general definition of partial was used for `light-responsive-counts`; "adopt one reading" and "reproduced under either" can conflict, and each claim's own criterion was followed; 24 claims rest on supplementary panels nobody has read, and they were tested as the criteria say; there is no clear place for sessions the paper used but did not deposit, which were recorded as a finding; and absence claims judged on hundreds of thousands of pairs fail on tiny effects (`figs5b-components-not-place-tuned`), where the criterion's outcome was kept and the effect sizes given.

Summary:

The learning findings mostly hold up in this data, but the link between neurons born together and reward coding does not. Same-birthdate pyramidal cells are more correlated than other pairs, and the "new" activity patterns of post-learning sharp wave-ripples grow with learning, strengthen near rewards and return in the later probe. These patterns did not predict memory retrieval across sessions (R2 0.005 against 0.11). Same-birthdate cells did not coordinate more in decoding position, but this depends on a baseline the paper's Methods and code define differently. Their convergence on interneurons held only in part, as the connection test found far more connections than the paper, and the PV and SST findings could not be tested without cell labels.

## End of run

12 turns, 1 minutes, $1.37 at API prices, result: success.
