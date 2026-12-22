# timme-2016-criticality · recorder · run 48050765799

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py timme-2016-criticality; ls transcripts/timme-2016-criticality/; grep -n -B2 -A12 'hc-8' targets/dandisets.json
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:hc-8](http://crcns.org/data-sets/hc/hc-8) | [Timme et al. 2016](https://doi.org/10.3389/fphys.2016.00425) | 13 (+1) | 3 | 9 | 2 | [`timme-2016-criticality`](entries/timme-2016-criticality) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
head -5 README.md | cat; grep -n -i 'hc-8\|hc8\|timme' targets/dandisets.json | head; for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30a018af-7949-4a64-950c-6edf76ec352c/tool-results/bnhjb6avn.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'Missing\|Inconclusive\|Partial\|Reproduc' README.md | head -5; cat attempts/timme-2016-criticality-01.yaml; cat claims/timme-2016-criticality.yaml
```

```
<persisted-output>
Output too large (91.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30a018af-7949-4a64-950c-6edf76ec352c/tool-results/bzlihqt4r.txt

Preview (first 2KB):
5:Agents, and people, try to reproduce the key findings of papers from the open
21:with the methods available to it. **A "not reproduced" or "partially
22:reproduced" outcome is not a finding that the paper is wrong.** It can come
schema_version: 3
id: timme-2016-criticality-01
datasets:
- archive: crcns
  id: hc-8
  version: unversioned
  doi: 10.6080/K0PC308P
  relation: primary
paper: doi:10.3389/fphys.2016.00425
date: 2026-11-09
entry: timme-2016-criticality
provenance:
  kind: agent
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30a018af-7949-4a64-950c-6edf76ec352c/tool-results/bnhjb6avn.txt"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	=== docs/pilot-notes/adams-2017-01.md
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
[... 516 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/timme-2016-criticality-01.yaml
```

```
<persisted-output>
Output too large (52.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30a018af-7949-4a64-950c-6edf76ec352c/tool-results/br2day237.txt

Preview (first 2KB):
schema_version: 3
id: timme-2016-criticality-01
datasets:
- archive: crcns
  id: hc-8
  version: unversioned
  doi: 10.6080/K0PC308P
  relation: primary
paper: doi:10.3389/fphys.2016.00425
date: 2026-11-09
entry: timme-2016-criticality
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30a018af-7949-4a64-950c-6edf76ec352c/tool-results/br2day237.txt"
}
```

```
1	schema_version: 3
2	id: timme-2016-criticality-01
3	datasets:
4	- archive: crcns
5	  id: hc-8
6	  version: unversioned
7	  doi: 10.6080/K0PC308P
8	  relation: primary
9	paper: doi:10.3389/fphys.2016.00425
10	date: 2026-11-09
11	entry: timme-2016-criticality
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-13
20	  runner:
[... 839 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^| Dataset\|^|---' README.md | head -3; grep -n -i 'with_inputs\|(+' README.md | head -5; cat claims/timme-2016-criticality.yaml | head -150
```

```
# Claims for Timme, Marshall, Bennett, Ripp, Lautzenhiser & Beggs (2016), Front. Physiol. 7:425,
# "Criticality Maximizes Complexity in Neural Tissue", doi:10.3389/fphys.2016.00425, on CRCNS data
# set hc-8 (doi:10.6080/K0PC308P).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PMC5037237, open access) as supplied under paper/ (Europe PMC
# JATS XML flattened): Methods 2.1 to 2.11, Results 3.1 to 3.3, Discussion, figure legends of
# Figures 1 to 12 and Table 1, and the supplement (Data_Sheet_1.PDF, supplementary Figures S1 to S9
# with their text). The supplied text drops the display equations; Equations 1 to 14 were read from
# the MathML of the PMC XML (eutils efetch, PMC5037237): Eq. 9 integration, Eq. 10
# C_N(X) = (1/N) sum over k = 2..N of [((k-1)/(N-1)) I(X_1^N) - <I(X_j^k)>_j], Eq. 11
# B_basic = <A(t+1)/A(t)>_t, Eq. 12 A(t+k) = r_k A(t), Eq. 13 r_k ~ B_new^k, Eq. 14
# chi = var(A(t)/N_neurons). No PDF of the main article is supplied, so values printed only inside
# the figures were not read: the mean and standard deviation of each exponent in Figure 8, the
# branching ratio histograms of Figure 9, the significance stars of Figures 10 and 11, the list of
# excluded recordings in Figure 2B, and the axes of Figures 7 and 12. Claims on those figures rest on
# the Results and the legends and carry no expected values from the figures.
#
# Code. The paper cites the NCC MATLAB toolbox (Marshall et al., 2016) and "Timme N. M. (2016).
[... 130 more lines not kept]
```

**Agent**

Reading the reports and the README table columns next.

**Agent calls Bash**

```bash
grep -n 'Reproduced\|reproduced |' README.md | head -5; wc -w transcripts/timme-2016-criticality/*-report.md; cat transcripts/timme-2016-criticality/author-report.md
```

```
164 transcripts/timme-2016-criticality/answer-report.md
  371 transcripts/timme-2016-criticality/author-answers-report.md
  905 transcripts/timme-2016-criticality/author-report.md
  604 transcripts/timme-2016-criticality/author-revise-1-report.md
  668 transcripts/timme-2016-criticality/author-revise-2-report.md
  299 transcripts/timme-2016-criticality/author-revise-3-report.md
  464 transcripts/timme-2016-criticality/claims-check-report.md
  660 transcripts/timme-2016-criticality/claims-report.md
 1784 transcripts/timme-2016-criticality/verifier-1-report.md
  967 transcripts/timme-2016-criticality/verifier-2-report.md
  501 transcripts/timme-2016-criticality/verifier-3-report.md
 7387 total
I've finished the author run (protocol steps 1 to 6) for CRCNS hc-8 and Timme et al. 2016. The entry is `entries/crcns-hc-8-timme-2016/` (three notebooks, helpers `hc8.py` and `models.py`) and the record is `attempts/crcns-hc-8-timme-2016-01.yaml`. `entry.py check` reports 0 errors and the handover is built. Nothing is committed.

The analyses use a Python port of the paper's NCC MATLAB toolbox. I downloaded it from the author's website; its sha256 matches the one in the claims file, and it is listed under `inputs`. The data set is pinned as `unversioned`, with the MD5 of `Data.zip` from `checksums.md5`. CRCNS data sets have no versions and the bucket holds only this one copy.

**1. Outcomes** (29 claims: 12 reproduced, 4 partially reproduced, 8 not reproduced, 5 blocked)

| claim | outcome |
|---|---|
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n 'data:' claims/timme-2016-criticality.yaml; grep -n -i 'counted apart\|in brackets\|(+1)\|parenthes' README.md docs/*.md 2>/dev/null | head; grep -n '^| ' README.md | head -2; ls questions/ | grep timme; cat questions/timme-2016-criticality.yaml 2>/dev/null | head -80
```

```
52:# the rebinned data: jitter with a normal SD of 1, 10 or 100 bins keeping spike counts, wrap,
318:  data: with_inputs
docs/pilot-notes.md:257:link claims of step 6). They now say `kind: link` and are counted apart:
docs/protocol.md:247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
timme-2016-criticality.yaml
timme-2016.yaml
questions:
- claim: fig5f-network-state-poisson-keeps-complexity
  asked: 2026-11-10
  question: >-
    The criterion counts the complexity as preserved when it differs from the original by less
    than 5%, which it calls the residue of the random subset draws. With complexity.m as the paper
    uses it (correction and cut), the draws themselves differ by far more: on the same network
    states, repeated draws differ from their own mean by up to 0.675 (models.ipynb). Should the
    bound be set from the estimator's own spread, or the test made on the complexity without the
    cut?
  passage: >-
    "Note that the complexity was largely unaffected by Poisson randomization of the network
    states" (Results 3.1, paragraph 1, Figure 5F); Methods 2.9 describe the correction and the cut.
  why: >-
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/timme-2016-criticality; for f in answer-report author-answers-report author-revise-1-report author-revise-2-report author-revise-3-report; do echo "=== $f"; cat $f.md; done
```

```
=== answer-report
There are no questions to answer for CRCNS:hc-8, so I changed nothing.

- `questions/crcns-hc-8.yaml` doesn't exist. It isn't in the working tree, on `origin/attempt/crcns-hc-8`, or on `main`.
- The author's report (`transcripts/crcns-hc-8/author-report.md:48`) says "No questions to a reader."
- The attempt file does contain four "Question for the authors" entries (`attempts/crcns-hc-8-timme-2016-01.yaml:322-342`). They are recorded as `methods_unavailable` findings and are addressed to the paper's authors, not to a reader. None of them says the claims file misreads the paper. They ask about:
  - how avalanches were counted for Figure 2E;
  - which recordings were excluded for too few avalanches, and with what threshold;
  - how often the complexity cut applied, and whether randomized data were cut the same way;
  - the p_trans grid of Figure 7.

I didn't create a questions file, didn't edit `claims/crcns-hc-8/`, and didn't need to run the quote check. Nothing was committed. If one of those four was meant for a reader, it would need to be filed in `questions/crcns-hc-8.yaml` first.
=== author-answers-report
There were no answered questions, so no claim changed and none needed re-running. All 29 outcomes are the same as before. I locked, checked and ran the entry, then built the handover.

**Why there was nothing to answer**
- `questions/crcns-hc-8.yaml` doesn't exist. The answer run (`transcripts/crcns-hc-8/answer-report.md`) found no questions for a reader and changed nothing.
- The claims file is the same as when the author run used it.
- The four open points in `attempts/crcns-hc-8-timme-2016-01.yaml` are questions for the paper's authors, recorded as `methods_unavailable`. They don't say the claims file misreads the paper, so no reader could amend a claim. They cover:
  - how avalanches were counted for Figure 2E;
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/timme-2016-criticality; head -c 5000 verifier-1-report.md; echo; echo =====; head -c 3500 verifier-2-report.md; echo =====; head -c 2000 verifier-3-report.md
```

```
**Verifier report, round 1: Timme et al. (2016), CRCNS hc-8**

The claims file has 28 claims. The notebooks test 22, mark 5 as blocked (fig7ab, fig7a, figs2, fig7d, fig8-exponents-match-literature), and on review I judge one of those blocked claims, fig7ab, to be testable.

### A. Outcomes

| claim id | outcome | reason |
|---|---|---|
| fig3-chain-model-complexity | reproduced | Complexity is 0 at c = 0 and c = 1 and 0.431 bits at c = 0.8. Integration is 0, 5.84 and 11 bits for c = 0, 0.8, 1 (models.ipynb cell 4). |
| fig5d-bethe-small-avalanches | reproduced (fragile) | The size fit is accepted (p 0.338), but only over sizes 4 to 12. Corrected complexity is 0.00637 > 0. The same network states gave 0.00001 in cell 10, so "above zero" is within the estimator's noise (B1). |
| fig5e-shuffle-removes-complexity | reproduced (unreliable) | Size distribution identical; shuffled/original complexity ratio is 0.003 (cell 8). The original value is itself at noise level (B1). With the no-cut variant the complexity is also removed (−0.050 vs 0.271). |
| fig5f-network-state-poisson-keeps-complexity | not_reproduced (unreliable) | Relative change in complexity is 0.998 against a criterion of < 0.05; the size distribution did change (cell 10). The network states are the same before and after, so the miss comes from the estimator's noise (B1). The no-cut (0.049) and raw (0.020) variants pass. |
| fig6-cb-distribution-curvature | partially_reproduced | Durations pass all three parts (−1.23 at 0.2, +1.39 at 0.3, smallest at 0.25). Sizes fail: +0.087 ± 0.51 at 0.2, and the smallest magnitude is at 0.2/0.21 (cell 12). |
| fig7ab-cb-complexity-susceptibility-peak | not_reproduced (notebook: blocked, too_large) | The susceptibility half was computed by the criterion's method. It rises monotonically to the edge of the range (0.3) under both readings and has no interior peak (cell 16), so the claim fails whatever the complexity shows. The complexity half is untested. |
| fig7a-complexity
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c '"crcns' targets/dandisets.json; grep -n -i 'crcns' targets/dandisets.json | head -3; grep -n 'hc-8\|hc8' targets/*.json | head
```

```
0
targets/crcns.json:786:   "id": "hc-8",
targets/crcns.json:788:   "url": "http://crcns.org/data-sets/hc/hc-8",
```

**Agent calls Bash**

```bash
sed -n 780,800p targets/crcns.json
```

```
"preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "hc-8",
   "name": "Spontaneous spiking activity of thousands of neurons in rat hippocampal dissociated cultures.",
   "url": "http://crcns.org/data-sets/hc/hc-8",
   "doi": "10.6080/K0PC308P",
   "published_version": null,
   "asset_count": 4,
   "size_gb": 0.89,
   "data_standards": [
    "compressed archives"
   ],
   "species": [
    "Norway rat"
   ],
   "approaches": [
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 800,830p targets/crcns.json | grep -n -A3 catalystneuro
```

```
12:   "catalystneuro": []
13-  },
14-  {
15-   "id": "ac-4",
```

**Agent**

Nothing in the record is a blocker. The dataset's `catalystneuro` field is empty; it is in `targets/crcns.json`, not `targets/dandisets.json`. Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/timme-2016-criticality-01.md",
 "content": "# timme-2016-criticality, Timme et al. 2016\n\nThirteen claims reproduced on the dataset, three partially, nine not\nreproduced and two blocked, both as too large to run; the claim that also uses\nthe exponents of Mazzoni et al. (2007) and Friedman et al. (2012)\n(`with_inputs`), `fig8-exponents-match-literature`, is counted apart and was\nreproduced. No outcome rests on an assumption. The first verification round\nagreed with 26 of the 28 outcomes and gave `fig7ab-cb-complexity-susceptibility-peak`\nas not reproduced where the record had blocked it as too large, since its\nsusceptibility half fails whatever the complexity shows, and\n`fig10a-complexity-randomization` as not reproduced where the record had\npartially reproduced; the author took both, moved `fig7d-cb-branching-ratio-near-1`\nfrom blocked to not reproduced with fig7ab, and moved\n`fig12a-swap-preserves-complexity` from not reproduced to reproduced after the\nrerun with 100 subsets per size. The second round agreed with all 28, with\ncaveats on four. After it the author proposed `fig8-exponents-match-literature`\nas reproduced, where it had been blocked because the reference values had not\nbeen retrieved, and a third round reviewed that one claim and agreed. The\ndataset is pinned as `unversioned`, with the MD5 of `Data.zip`, as CRCNS data\nsets have no versions. The paper, Timme, Marshall, Bennett, Ripp, Lautzenhiser\nand Beggs, \"Criticality Maximizes Complexity in Neural Tissue\" (Front. Physiol.\n7:425), analyses 435 recordings of spontaneous spiking in dissociated rat\nhippocampal cultures (39,529 neurons) and three models (a chain model, a Bethe\nlattice and a cortical branching model), and reports neuronal avalanches with\npower-law sizes and durations, exponents that satisfy the scaling relation, a\nbranching ratio near 1, and a complexity that randomizations lower and that\npeaks near the critical point in the model. The claims were written from the\nversion of record and its supplement, with the display equations read from the\nPMC MathML; values printed only inside the figures were not read. The analysis\nscripts are not published, and the analyses use a Python port of the NCC MATLAB\ntoolbox the paper cites, listed under `inputs`. The counts, the 6.67 ms median\nnetwork ISI, the sub-sampling exponents (tau 2.106 and alpha 2.730 against 2.491\nand 2.928 for the full system), the exponent relation, the branching ratio\n(median B_new 0.973), the fit ranges and the susceptibility under randomization\nreproduce, the last only under N var(A/N) with Benjamini-Hochberg. The median\nnumber of avalanches per recording is 83289 against about 10,000, and only 43\nof 435 recordings lie within half a decade of 10^4. The curvature and exponent\nclaims under randomization are partial, failing under 1-bin and 10-bin jitter.\nMost complexity claims fail on one step of the toolbox, the cut at the first\npeak of the integration curve, which keeps a median of 10 of 90 subset sizes in\nthe real data and 74 in shuffled data; shuffling raises complexity by a\nrelative change of 77.7, against the paper, and without the cut the results\nagree with the paper. Complexity was computed on 40 of the 435 recordings to\nfit the 60 min notebook limit, and the correlations of Figures S8 and S9 (r\n0.902 against 0.23, and 0.060 and -0.107 against 0.296 and 0.197) are not\nreproduced. On 200 recordings swapping still leaves complexity unchanged\n(uncorrected p 0.933), but Pearson r falls to 0.658, below the 0.7 reading of\nstrong correlation. The chain model, the Bethe lattice small avalanches and\nshuffling in the lattice reproduce; in the cortical branching model the\nsusceptibility rises at every step to p_trans 0.3 with no interior maximum,\nthe curvature peaks at 0.25, and the complexity of the sub-sampled models and\nthe recording-length analysis were not computed. Round 1 found that 10 subsets\nper size made the cut complexity noisy and that fig7ab could be judged on its\nsusceptibility; in reply complexity was redone with 100 subsets per size on 40\nrecordings in place of 10 on 180. Round 2 found that the claims file sets\nunworkable tests for fig5f, figs8 and figs9, cites a claim id that does not\nexist and defines no partial outcome for fig10c, which went to a reader as five\nquestions, that the jitter did not move one spike at a time as the toolbox\ndoes, which was ported and changed no outcome, and sentences the outputs did\nnot support, which were corrected; it also asked for port fidelity, and the\ntoolbox's `cbmodel.m` and uncorrected `complexity.m`, run in GNU Octave outside\nthe notebooks, agreed with the port, while the cut could not be run there. The\nfirst full runs took 46, 32 and 12 min, and about 47 minutes were lost to a\ndevelopment cell that ran 44.9 min on 4 recordings. The final four notebooks\ntake about 2 h 20 min, longer than one foreground command, so they were run in\nseparate calls and there is no single clean-run stamp; in the third revision a\ndetached full run was killed when its launching command returned, which lost\nan hour.\n\nThe counts match the paper exactly, and no recording is deposited twice. In 47\nof the 435 files, 64 spike times are later than `data.nbins`, which the data\ndescription defines as the length of the recording in bins. Six files hold 21\nrepeated spike times within one neuron. `data.wave_ClusParams.ref` is 30 in\nevery file (1.5 ms at the stored 20000 Hz), the detector dead time, while\nMethods 2.2 say the dead time was removed, and within-neuron intervals as short\nas 0.05 ms occur, so the stored parameter does not describe the sorting that\nproduced the spikes. Four questions are put to the paper's authors: how\navalanches were counted for Figure 2E, which recordings were excluded for too\nfew avalanches and with what threshold, how often the complexity cut applied\nand whether randomized data were cut the same way, and what p_trans grid was\nused for Figure 7.\n\nThe author's points on the protocol: it does not say how to classify claims\nthat are pure simulations, which were tested with `data: dataset` and said to\nsay nothing about the dataset; it allows `too_large` only where the\ncomputation stopped a claim, and claims depending on one blocked for cost were\ngiven `too_large` with the dependency named; it does not say how to block an\noutside input that is public but was not retrieved in time, for which `other`\nwas used; it does not say how to add result cells written after the full run\nwithout re-executing; running in the foreground with a 60 min notebook limit\nforced three notebooks; and its clock check does not fit a dataset with a\nsingle spike-time stream.\n"
}
```

```
File created successfully at: docs/pilot-notes/timme-2016-criticality-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/timme-2016-criticality-01.md",
 "content": "In this data the paper's criticality findings largely hold up: the cultures' avalanche exponents satisfy the scaling relation and move toward published values under sub-sampling, and the branching ratio sits just below 1. The finding that randomizing the data lowers complexity does not: shuffling neurons raised complexity in all 40 recordings tested, most likely because of the toolbox's cut of the integration curve, without which the results agree with the paper. That complexity peaks at criticality could not be tested in the cortical branching model, as the computation was too large to run, and the model's susceptibility showed no peak near the critical point. The avalanche count per recording and the supplementary complexity correlations did not match either.\n"
}
```

```
File created successfully at: summaries/timme-2016-criticality-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/timme-2016-criticality-01.md; grep -c '—\|rather' summaries/timme-2016-criticality-01.md docs/pilot-notes/timme-2016-criticality-01.md; git status --short
```

```
118 summaries/timme-2016-criticality-01.md
summaries/timme-2016-criticality-01.md:0
docs/pilot-notes/timme-2016-criticality-01.md:0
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
?? docs/pilot-notes/timme-2016-criticality-01.md
?? scripts
?? summaries/timme-2016-criticality-01.md
```

**Agent**

I wrote both files and changed nothing else. The untracked dotfiles at the repository root were already there; the author's reports mention them too. The hc-8 dataset is listed in `targets/crcns.json`, not in `targets/dandisets.json`. Its `catalystneuro` field there is empty, so the notes have no CatalystNeuro sentence.

# timme-2016-criticality, Timme et al. 2016

Thirteen claims reproduced on the dataset, three partially, nine not reproduced and two blocked, both as too large to run; the claim that also uses the exponents of Mazzoni et al. (2007) and Friedman et al. (2012) (`with_inputs`), `fig8-exponents-match-literature`, is counted apart and was reproduced. No outcome rests on an assumption. The first verification round agreed with 26 of the 28 outcomes and gave `fig7ab-cb-complexity-susceptibility-peak` as not reproduced where the record had blocked it as too large, since its susceptibility half fails whatever the complexity shows, and `fig10a-complexity-randomization` as not reproduced where the record had partially reproduced; the author took both, moved `fig7d-cb-branching-ratio-near-1` from blocked to not reproduced with fig7ab, and moved `fig12a-swap-preserves-complexity` from not reproduced to reproduced after the rerun with 100 subsets per size. The second round agreed with all 28, with caveats on four. After it the author proposed `fig8-exponents-match-literature` as reproduced, where it had been blocked because the reference values had not been retrieved, and a third round reviewed that one claim and agreed. The dataset is pinned as `unversioned`, with the MD5 of `Data.zip`, as CRCNS data sets have no versions. The paper, Timme, Marshall, Bennett, Ripp, Lautzenhiser and Beggs, "Criticality Maximizes Complexity in Neural Tissue" (Front. Physiol. 7:425), analyses 435 recordings of spontaneous spiking in dissociated rat hippocampal cultures (39,529 neurons) and three models (a chain model, a Bethe lattice and a cortical branching model), and reports neuronal avalanches with power-law sizes and durations, exponents that satisfy the scaling relation, a branching ratio near 1, and a complexity that randomizations lower and that peaks near the critical point in the model. The claims were written from the version of record and its supplement, with the display equations read from the PMC MathML; values printed only inside the figures were not read. The analysis scripts are not published, and the analyses use a Python port of the NCC MATLAB toolbox the paper cites, listed under `inputs`. The counts, the 6.67 ms median network ISI, the sub-sampling exponents (tau 2.106 and alpha 2.730 against 2.491 and 2.928 for the full system), the exponent relation, the branching ratio (median B_new 0.973), the fit ranges and the susceptibility under randomization reproduce, the last only under N var(A/N) with Benjamini-Hochberg. The median number of avalanches per recording is 83289 against about 10,000, and only 43 of 435 recordings lie within half a decade of 10^4. The curvature and exponent claims under randomization are partial, failing under 1-bin and 10-bin jitter. Most complexity claims fail on one step of the toolbox, the cut at the first peak of the integration curve, which keeps a median of 10 of 90 subset sizes in the real data and 74 in shuffled data; shuffling raises complexity by a relative change of 77.7, against the paper, and without the cut the results agree with the paper. Complexity was computed on 40 of the 435 recordings to fit the 60 min notebook limit, and the correlations of Figures S8 and S9 (r 0.902 against 0.23, and 0.060 and -0.107 against 0.296 and 0.197) are not reproduced. On 200 recordings swapping still leaves complexity unchanged (uncorrected p 0.933), but Pearson r falls to 0.658, below the 0.7 reading of strong correlation. The chain model, the Bethe lattice small avalanches and shuffling in the lattice reproduce; in the cortical branching model the susceptibility rises at every step to p_trans 0.3 with no interior maximum, the curvature peaks at 0.25, and the complexity of the sub-sampled models and the recording-length analysis were not computed. Round 1 found that 10 subsets per size made the cut complexity noisy and that fig7ab could be judged on its susceptibility; in reply complexity was redone with 100 subsets per size on 40 recordings in place of 10 on 180. Round 2 found that the claims file sets unworkable tests for fig5f, figs8 and figs9, cites a claim id that does not exist and defines no partial outcome for fig10c, which went to a reader as five questions, that the jitter did not move one spike at a time as the toolbox does, which was ported and changed no outcome, and sentences the outputs did not support, which were corrected; it also asked for port fidelity, and the toolbox's `cbmodel.m` and uncorrected `complexity.m`, run in GNU Octave outside the notebooks, agreed with the port, while the cut could not be run there. The first full runs took 46, 32 and 12 min, and about 47 minutes were lost to a development cell that ran 44.9 min on 4 recordings. The final four notebooks take about 2 h 20 min, longer than one foreground command, so they were run in separate calls and there is no single clean-run stamp; in the third revision a detached full run was killed when its launching command returned, which lost an hour.

The counts match the paper exactly, and no recording is deposited twice. In 47 of the 435 files, 64 spike times are later than `data.nbins`, which the data description defines as the length of the recording in bins. Six files hold 21 repeated spike times within one neuron. `data.wave_ClusParams.ref` is 30 in every file (1.5 ms at the stored 20000 Hz), the detector dead time, while Methods 2.2 say the dead time was removed, and within-neuron intervals as short as 0.05 ms occur, so the stored parameter does not describe the sorting that produced the spikes. Four questions are put to the paper's authors: how avalanches were counted for Figure 2E, which recordings were excluded for too few avalanches and with what threshold, how often the complexity cut applied and whether randomized data were cut the same way, and what p_trans grid was used for Figure 7.

The author's points on the protocol: it does not say how to classify claims that are pure simulations, which were tested with `data: dataset` and said to say nothing about the dataset; it allows `too_large` only where the computation stopped a claim, and claims depending on one blocked for cost were given `too_large` with the dependency named; it does not say how to block an outside input that is public but was not retrieved in time, for which `other` was used; it does not say how to add result cells written after the full run without re-executing; running in the foreground with a 60 min notebook limit forced three notebooks; and its clock check does not fit a dataset with a single spike-time stream.

---

In this data the paper's criticality findings largely hold up: the cultures' avalanche exponents satisfy the scaling relation and move toward published values under sub-sampling, and the branching ratio sits just below 1. The finding that randomizing the data lowers complexity does not: shuffling neurons raised complexity in all 40 recordings tested, most likely because of the toolbox's cut of the integration curve, without which the results agree with the paper. That complexity peaks at criticality could not be tested in the cortical branching model, as the computation was too large to run, and the model's susceptibility showed no peak near the critical point. The avalanche count per recording and the supplementary complexity correlations did not match either.

## End of run

18 turns, 2 minutes, $1.02 at API prices, result: success.
