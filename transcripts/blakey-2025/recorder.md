# blakey-2025 · recorder · run 50754541540

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py blakey-2025; ls transcripts/blakey-2025/; cat attempts/blakey-2025-01.yaml; cat claims/blakey-2025.yaml
```

```
<persisted-output>
Output too large (82KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7da4bbb8-b4d4-41e6-83d2-113700e4be35/tool-results/bt78e2bpw.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [OSF:qr6ne](https://osf.io/qr6ne/) | [Blakey et al. 2025](https://doi.org/10.1111/cdev.70020) | 21 | 0 | 0 | 1 | [`blakey-2025`](entries/blakey-2025) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do cat docs/pilot-notes/$f.md; echo ----; done; cat attempts/blakey-2025-01.yaml
```

```
<persisted-output>
Output too large (78KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7da4bbb8-b4d4-41e6-83d2-113700e4be35/tool-results/b8a5ayu2h.txt

Preview (first 2KB):
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7da4bbb8-b4d4-41e6-83d2-113700e4be35/tool-results/b8a5ayu2h.txt"
}
```

```
1	# adams-2017, Adams et al. 2017
2	
3	Three claims reproduced on the dataset and seven not reproduced; the four
4	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
5	`with_inputs`) are counted apart, with one reproduced and three not
6	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
7	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
8	`table3-analysis-subset`, that a PD participant with an empty Impact field
9	counts as Mild, and `individual-features-unreliable` and
10	`under-400-words-sufficient`, on the readings and cleaning used where the
11	criterion fixes only the evaluation scheme. The first verification round
12	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
13	the record had not reproduced; the author took it. The second round agreed
14	with all 15, and nothing was proposed after it, so there was no third round.
15	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
16	detection of early Parkinson's Disease using multiple characteristics of
17	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
18	time and latency features from keystrokes that 217 people with and without
19	PD logged at home with the Tappy app, passes them through LDA and an
20	ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 841 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7da4bbb8-b4d4-41e6-83d2-113700e4be35/tool-results/b8a5ayu2h.txt",
 "offset": 861
}
```

```
861	- kind: metadata_insufficient
862	  statement: The data dictionary names the informant roles "Reliable A", "Reliable B" and "Unreliable"
863	    without saying that "Reliable A" is the paper's Demonstrator and "Reliable B" its Reliable informant;
864	    the trial structure shows it.
865	  severity: minor
866	- kind: other
867	  about: data
868	  statement: Two choice latencies are near zero (pn023 C7B 0.001 s, pn024 S10B 0.005 s), giving
869	    log latencies of -6.9 and -5.3 against a median of 1.57; they are in the latency models as the
870	    script keeps them.
871	  severity: minor
872	- kind: selection_undocumented
873	  about: paper
874	  statement: The analysis script starts from data objects stored in its R workspace (ared, first_exposures,
875	    ared.c1, aredt) and does not build them, so which trials enter the first-trial and latency models
876	    is not shown in the code. The workspace holds them, and they are the trials rebuilt here from
877	    the trial table; the script's comments give 548 and 549 rows for the first-trial data, while
878	    the objects hold 561, so the comments are out of date.
879	- kind: other
880	  about: paper
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims/blakey-2025.yaml | head -c 15000; echo; grep -n -i -B2 -A15 'qr6ne' targets/dandisets.json
```

```
# Claims for Blakey, Rafetseder, Melis, Veit & Viranyi (2025), Child Development,
# doi:10.1111/cdev.70020, tested on OSF:qr6ne.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, from Europe PMC (PMC12598444, JATS), with its
# Supporting Information (Data S1, cdev70020-sup-0001-supinfo.docx: supplementary methods, Tables
# S1 to S7, legends of Figures S1 to S6), both in paper/10.1111-cdev.70020.txt. Figures 1 and 2
# are drawings of the setup; Figures 3 and 4 and S2 to S6 are model predictions whose values are
# printed only in the code.
#
# Code read: the paper's analysis script on OSF:qr6ne, Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R
# (OSF file z9wth, modified 2025-03-05, sha256 9ddc9a76bb886987148dbb21eb7f0504351e0828e1dbb05634896ad832dc2e29).
# OSF has no commits; the file is pinned by its hash. It fits every model of the paper (lme4 glmer
# and lmerTest lmer, bobyqa, 2e5 evaluations), prints their outputs as comments, and draws the
# figures. It starts from the deposited workspace ARED_analysis_kids_dogs_pigs_MODELS_OSF.RData:
# the data objects ared (included subjects, Demonstration trials with the Reliable and Unreliable
# informants), first_exposures (first trial with each informant in each action), ared.c1 (the
# latency data) and aredt (Transfer trials) are built before the script and are not made in it.
# It calls helper functions of R. Mundry (fe.re.tab, drop1p, glmm.model.stab, boot.glmm.pred) that
[... 259 more lines not kept]
```

**Agent**

Gathered the attempt record and claims; now checking the target entry and the reports.

**Agent calls Bash**

```bash
cd  grep -n -i -A12 'blakey\|qr6ne' targets/dandisets.json | head -40; wc -w transcripts/blakey-2025/*-report.md
```

```
659 transcripts/blakey-2025/author-report.md
  664 transcripts/blakey-2025/author-revise-1-report.md
  476 transcripts/blakey-2025/author-revise-2-report.md
  375 transcripts/blakey-2025/claims-check-report.md
  607 transcripts/blakey-2025/claims-report.md
 1197 transcripts/blakey-2025/verifier-1-report.md
 1093 transcripts/blakey-2025/verifier-2-report.md
 5071 total
```

**Agent calls Bash**

```bash
cd  cd transcripts/blakey-2025; for f in author-report.md author-revise-1-report.md author-revise-2-report.md; do echo "=== $f"; cat $f; done
```

```
=== author-report.md
I tested 21 of the 22 claims: 20 reproduced and 1 was partially reproduced. The inter-rater reliability claim is blocked because the data aren't in the project. The entry passes `tools/entry.py check`, ran cleanly from a fresh environment (18.4 min) and the handover is built. Nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| sample-inclusion, follow-full-null, follow-no-informant-effect, follow-species-action-interaction, follow-decline-per-species, follow-decline-species-contrasts, follow-dogs-pigs-level, follow-sound-chance | reproduced |
| first-follow-full-null, first-follow-no-informant-effect, first-follow-action-decline, first-follow-species | reproduced |
| latency-full-null, latency-peeking, peeking-counts, first-latency-full-null, first-latency-no-informant-effect | reproduced |
| transfer-no-preference, transfer-reliable-rate | reproduced |
| sample-demographics | reproduced; dog and pig ages are not in the data, so they could not be tested |
| first-latency-species | partially reproduced: estimates and F are within tolerance, but children against pigs gives p = 0.040, where the criterion needs p ≥ 0.05 (paper 0.052) |
| coding-reliability | blocked, `data_missing` |

**(2) Dataset, assumptions and questions**
- **Why I wrote my own model fitting:** R can't go in the locked environment, so `mixed.py` reimplements, in JAX, the lme4, lmerTest and Kenward-Roger calculations the paper's script uses.
  - The data are rebuilt from the trial table, because the script starts from objects saved in its R workspace (`.RData`), which Python can't parse.
  - Ten of the 14 model log-likelihoods the script prints match within 0.01.
- **latency-full-null:**
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -E '^- id:|^  source:' claims/blakey-2025.yaml; sed -n 1,400p transcripts/blakey-2025/verifier-1-report.md | head -80; grep -n -i 'abstract' -A3 paper/10.1111-cdev.70020.txt 2>/dev/null | head; ls paper 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  head -c 2500 transcripts/blakey-2025/claims-check-report.md; echo; echo ====; head -c 2500 transcripts/blakey-2025/claims-report.md; echo ===; sed -n 1,30p transcripts/blakey-2025/verifier-2-report.md | tail -15
```

```
The checker passes both before and after my edits: `claims/blakey-2025.yaml: 22 claims, 22 quotes, 37 statistical values, 0 problems`. I made four corrections, and the file is ready for an attempt.

To check what the criteria say about the code, I downloaded the analysis script from OSF (code only, no data). Its sha256 matches the hash pinned in the file's header. The model names, random effects, row counts (548 and 549), printed post hoc outputs, the REML F tests, the coding of the preferred informant in the Transfer tasks and the 343/689 counts all match the criteria. The Table S3A coefficients also give the full-model slopes (-1.215, -0.297, -0.269), which supports reading `follow-decline-per-species` from the full model.

**Changes, by claim**
- **`follow-sound-chance`**: the source said Discussion paragraphs 3 and 4. The sentences it quotes are in paragraphs 4 and 5, so I changed the source to match.
- **`coding-reliability`**: the statement said agreement on the Transfer measures was "very good". The supplement says it was moderate for the Begging approach in pigs (kappa .597). The statement now says it ranged from moderate to excellent, and the quote includes that sentence.
- **`follow-species-action-interaction`**: the criterion required p < 0.01, which the paper never uses. I changed it to p < 0.05, the paper's significance level.
- **`sample-inclusion`**: the criterion said the counts were "computed from the trials where the flag is not usable", which is backwards. It now says the counts come from the inclusion flag, or from the first four crouching trials with the Demonstrator where the flag cannot be used.

**Still open** (recorded under `checks`)
- The paper contradicts itself on rater agreement. The Methods say it was very good or excellent for every variable, but the supplement gives moderate for the Begging approach in pigs. The claim follows the supplement.
- The script does not say which trials form the peeking counts or the latency data (`ared.c1`
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for l in 291 311 385 407 458 482 501 586 639 665 695; do sed -n "${l},$((l+4))p" claims/blakey-2025.yaml; done
```

```
- id: follow-dogs-pigs-level
  statement: Dogs and pigs differed in their average estimated probability to follow the
    evidence, 90.9% in dogs and 57.6% in pigs.
  source: Results, Demonstration Phase, Evidence Following, paragraph 1
  quote: However, dogs and pigs differed considerably in their average estimated probability to
- id: follow-sound-chance
  statement: By the sound action children and pigs no longer followed the evidence above
    chance, while dogs still followed it in over 75% of sound trials.
  source: Discussion, paragraphs 4 and 5; Figure 3
  quote: If subjects had generalized to such an undermining defeater, we would expect them to stop
- id: first-follow-action-decline
  statement: In the first trials evidence following decreased significantly over actions.
  source: Results, Demonstration Phase, Evidence Following, First Trials, paragraph 1; Figure 4A;
    Table S4C
  quote: there was a significant decrease of evidence following over actions ( b = −0.44, SE =
- id: first-follow-species
  statement: In the first trials evidence following differed between species; dogs followed
    more than children, and both more than pigs.
  source: Results, Demonstration Phase, Evidence Following, First Trials, paragraph 1; Figure 4B
  quote: a significant main effect of species ( χ 2 (2) = 16.67, p < 0.001; Figure 4B ). Post hoc
[... 35 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/blakey-2025-01.md",
 "content": "# blakey-2025, Blakey et al. 2025\n\nTwenty-one claims reproduced and one blocked, `coding-reliability`, for\nmissing data. One outcome, `first-latency-species`, rests on an assumption:\nthat action is coded 1, 2, 3 in the first-trial latency models, as in the\nworkspace's hes1.data and the script's stored fits, though the script's line\n1276 recodes it to -1, 0, 1. The first verification round agreed with all 22\noutcomes, then with `first-latency-species` partially reproduced, and found\nthat `mixed.kenward_roger` gave Kenward-Roger results that changed with the\nscale of sigma2; in reply the function was fixed and checked on synthetic\ndata under five seeds, passed the ML fit's covariance as V0 as emmeans does,\nand with the stored fits' coding of action the children against pigs contrast\ngave t(5.07) = -3.21, p = 0.052, the paper's, which moved the claim to\nreproduced (assumed); under the script's recoding it gives p = 0.043 and\nwould fail. The second round agreed with all 22, and nothing was proposed\nafter it, so there was no third round. It pins the OSF version of\n2025-08-01T17:03:07.136834. The paper, Blakey, Rafetseder, Melis, Veit and\nViranyi (Child Development, doi:10.1111/cdev.70020), tests 36 children aged\n25 to 36 months, 39 companion dogs and 21 Kune Kune pigs who see a Reliable\nand an Unreliable informant indicate a reward by crouching, lifting and sound\nactions, and reports that evidence following did not differ between the\ninformants, that it declined across actions, more steeply in children than\nin dogs and pigs, that dogs followed more than pigs (90.9% against 57.6%),\nthat by the sound action children and pigs were at chance while dogs still\nfollowed in over 75% of trials, similar results in the first trials, that\npeeking lengthened choice latencies, and no preference for the Reliable\ninformant in the Transfer tasks. The claims were written from the version of\nrecord and its Supporting Information, with the analysis script on OSF,\npinned by its hash, read for method details. R cannot be installed in the\nregistry's locked environment, so the GLMMs and LMMs were fitted with\n`mixed.py`, which minimises lme4's deviances in JAX, and the model data were\nrebuilt from the trial table, as the script starts from objects of its R\nworkspace that it does not build. The inclusion counts (36, 39 and 21\nincluded, 7, 15 and 14 not meeting the criterion) reproduce exactly, and the\nevidence following models give chi2(11) = 59.72 for all trials and 33.44 for\n561 first trials, with the log-likelihoods the script prints. The slopes over\naction are -1.215 in children, -0.297 in dogs and -0.269 in pigs, and the\nestimated probabilities to follow are 0.909 in dogs and 0.576 in pigs.\n`latency-full-null` gives chi2(11) = 17.50, p = 0.094, 1.98 below the paper's\n19.48 and just outside the tolerance of 1.95, as the script's null stopped\nshort of its minimum; the criterion decides on p. The dog and pig mean ages of\n`sample-demographics` could not be tested, and the inter-rater kappas and\nICCs of `coding-reliability` are blocked. Round 1 also found that the\nfirst-trial latency null stopped short (chi2 38.87), that the REML fits of the\nreduced models disagreed with the script in places, and that the workspace\nwas not read; in reply `rdata.py` was written to read it, which showed its\nmodel data hold the trials rebuilt here and its null.hes2 stopped short, and\nthe coding of action and restarts from variance parameters at 0 gave the\npaper's chi2(11) = 36.898 and every first-trial latency F test. Round 2 found\nsentences the outputs did not support, among them that the fixed-effect\nestimates equal those the script prints, when only log-likelihoods had been\ncompared; a cell now compares them with the stored fit full.cue2.wpc (within\n0.0001, SEs within 0.015). The notebook ran in 18.4 min at first and about 23\nmin at the end. Parsing the workspace with `rdata` and `pyreadr` failed in\nthe first run, and lmerTest's Type III F tests for terms inside interactions\nwere not implemented, so the species and species x action F tests of the\nall-trial latency model were not computed. The OSF API returned intermittent\n500 errors, and retries were added.\n\nThe inter-rater reliability codings (three raters for every child, two for 12\ndogs and 10 pigs) are not deposited; the table holds one coding per trial, and\nthe workspace's 196 objects hold none either, so the agreement the paper\nreports cannot be checked (minor). The age columns (age_y, age_m, age_d) are\nempty for all 54 dogs and 35 pigs, though the paper reports their ages, and\nthe R workspace's tables lack them too (minor). In 4 of the 284 first\nUnreliable trials of the included subjects (C9U of dog1, dog18 and dog53, L7U\nof dog18) the reward was on the indicated side and misleading.indicator is\n\"not misleading\", while the paper says the Unreliable informant's first trial\nin each action always misled, and one other Unreliable trial (pn053, C14U) is\nlabelled misleading though its reward side equals its action side (minor).\ntransfer.approach.1, .2 and .3 hold \"Left \" and \"Right \" with a trailing space\n(549 values), so a comparison with \"Left\" fails without an error (minor). The\ndata dictionary names the roles \"Reliable A\", \"Reliable B\" and \"Unreliable\"\nwithout saying that \"Reliable A\" is the paper's Demonstrator (minor); two\nchoice latencies are near zero (pn023 C7B 0.001 s, pn024 S10B 0.005 s), which\nthe script keeps (minor); and the workspace holds two tables of a\nquestionnaire the paper does not use and the project does not describe\n(minor). On the paper's side, the script recodes action in the first-trial\nlatency data to -1, 0, 1 while the stored fits whose outputs the paper reports\nwere made with 1, 2, 3, and run as written it gives chi2(11) = 38.87 and p =\n0.043 for children against pigs; the script's null model for latency over all\ntrials stopped below its maximum, which makes the reported chi2(11) = 19.48, p\n= 0.053, a chi2(11) = 17.50, p = 0.094, with the same conclusion; the script\ndoes not build the data objects it starts from, and its comments give 548 and\n549 rows for the first-trial data where the objects hold 561; and the Results\ngive the species effect on first-trial latency as chi2(2) = 35.90, which Table\nS6C and the script give as a Satterthwaite F. One question is put to the\npaper's authors: whether the first-trial latency models were fitted with\naction coded 1, 2, 3, as the stored objects show, and whether that coding is\nintended.\n\nThe author's points on the protocol: it assumes the paper's software can run,\nand reimplementing R and lme4 is not covered; its seed rules do not address\nfitting mixed models from several fixed starting points, and no seeds were\nset; it does not say how to treat an expected value that is off because the\npaper's own fit did not converge, and the criterion's p value was followed; it\nhas no rule for model data the deposited code builds only in a binary R\nworkspace, and the data were rebuilt from the CSV and checked against the\nprinted log-likelihoods; and its file-reading guidance does not anticipate the\nintermittent 500 errors of the OSF API, for which retries were added.\n"
}
```

```
File created successfully at: docs/pilot-notes/blakey-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent**

The notes are written. Now the summary.

**Agent calls Write**

```json
{
 "file_path": "summaries/blakey-2025-01.md",
 "content": "The paper's main findings held up in this data, with the authors' mixed models refitted in Python because R could not be installed. Children, dogs and pigs followed the Reliable and the Unreliable informant alike, and their evidence following declined across the three actions, more steeply in children than in dogs or pigs, in all trials and in first trials. Dogs followed more than pigs, by the sound action only dogs still followed above chance, and the Transfer tasks showed no preference for the Reliable informant. Of the minor claims, the first-trial choice latency contrasts match only under the action coding of the authors' stored fits, and inter-rater agreement could not be tested because the second raters' codings are not deposited.\n"
}
```

```
File created successfully at: summaries/blakey-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='summaries/blakey-2025-01.md'
s=open(p).read()
s=s.replace("more steeply in children than in dogs or pigs, in all trials and in first trials.","more steeply in children than in dogs or pigs, and the first trials showed a decline too.")
open(p,'w').write(s)
print(len(s.split()))
E
git status --short
```

```
122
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
?? docs/pilot-notes/blakey-2025-01.md
?? scripts
?? summaries/blakey-2025-01.md
```

**Agent**

Too long (122 words); trimming.

**Agent calls Write**

```json
{
 "file_path": "summaries/blakey-2025-01.md",
 "content": "The paper's main findings held up in this data, with the authors' mixed models refitted in Python because R could not be installed. Children, dogs and pigs followed the Reliable and the Unreliable informant alike, and their evidence following declined across the three actions, more steeply in children than in dogs or pigs, and in first trials too. Dogs followed more than pigs, by the sound action only dogs still followed above chance, and the Transfer tasks showed no preference for the Reliable informant. Of the minor claims, the first-trial latency contrasts match only under the action coding of the authors' stored fits, and inter-rater agreement could not be tested, as the second raters' codings are not deposited.\n"
}
```

```
The file summaries/blakey-2025-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/blakey-2025-01.md; grep -c -E '—|rather|\*\*' summaries/blakey-2025-01.md docs/pilot-notes/blakey-2025-01.md
```

```
118 summaries/blakey-2025-01.md
summaries/blakey-2025-01.md:0
docs/pilot-notes/blakey-2025-01.md:0
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='summaries/blakey-2025-01.md'
s=open(p).read()
s=s.replace("across the three actions, more steeply in children than in dogs or pigs, and in first trials too.","across the three actions, more steeply in children than in dogs or pigs; first trials showed the decline too.")
s=s.replace("across the three actions","across the actions")
open(p,'w').write(s)
E
wc -w summaries/blakey-2025-01.md; cat summaries/blakey-2025-01.md
```

```
118 summaries/blakey-2025-01.md
The paper's main findings held up in this data, with the authors' mixed models refitted in Python because R could not be installed. Children, dogs and pigs followed the Reliable and the Unreliable informant alike, and their evidence following declined across the actions, more steeply in children than in dogs or pigs; first trials showed the decline too. Dogs followed more than pigs, by the sound action only dogs still followed above chance, and the Transfer tasks showed no preference for the Reliable informant. Of the minor claims, the first-trial latency contrasts match only under the action coding of the authors' stored fits, and inter-rater agreement could not be tested, as the second raters' codings are not deposited.
```

**Agent**

I've written `docs/pilot-notes/blakey-2025-01.md` and `summaries/blakey-2025-01.md`. Nothing else was changed or committed.

`targets/dandisets.json` has no entry for OSF:qr6ne, so there was no `catalystneuro` field to read. The dataset-findings paragraph therefore does not open with the CatalystNeuro sentence.

The checkout also has untracked files at the repository root that I didn't create (`.bashrc`, `.profile`, `.idea`, `.mcp.json`, `scripts` and others). The attempt's author noted them too. I left them alone, but make sure the workflow doesn't commit them.

---

# blakey-2025, Blakey et al. 2025

Twenty-one claims reproduced and one blocked, `coding-reliability`, for
missing data. One outcome, `first-latency-species`, rests on an assumption:
that action is coded 1, 2, 3 in the first-trial latency models, as in the
workspace's hes1.data and the script's stored fits, though the script's line
1276 recodes it to -1, 0, 1. The first verification round agreed with all 22
outcomes, then with `first-latency-species` partially reproduced, and found
that `mixed.kenward_roger` gave Kenward-Roger results that changed with the
scale of sigma2; in reply the function was fixed and checked on synthetic
data under five seeds, passed the ML fit's covariance as V0 as emmeans does,
and with the stored fits' coding of action the children against pigs contrast
gave t(5.07) = -3.21, p = 0.052, the paper's, which moved the claim to
reproduced (assumed); under the script's recoding it gives p = 0.043 and
would fail. The second round agreed with all 22, and nothing was proposed
after it, so there was no third round. It pins the OSF version of
2025-08-01T17:03:07.136834. The paper, Blakey, Rafetseder, Melis, Veit and
Viranyi (Child Development, doi:10.1111/cdev.70020), tests 36 children aged
25 to 36 months, 39 companion dogs and 21 Kune Kune pigs who see a Reliable
and an Unreliable informant indicate a reward by crouching, lifting and sound
actions, and reports that evidence following did not differ between the
informants, that it declined across actions, more steeply in children than
in dogs and pigs, that dogs followed more than pigs (90.9% against 57.6%),
that by the sound action children and pigs were at chance while dogs still
followed in over 75% of trials, similar results in the first trials, that
peeking lengthened choice latencies, and no preference for the Reliable
informant in the Transfer tasks. The claims were written from the version of
record and its Supporting Information, with the analysis script on OSF,
pinned by its hash, read for method details. R cannot be installed in the
registry's locked environment, so the GLMMs and LMMs were fitted with
`mixed.py`, which minimises lme4's deviances in JAX, and the model data were
rebuilt from the trial table, as the script starts from objects of its R
workspace that it does not build. The inclusion counts (36, 39 and 21
included, 7, 15 and 14 not meeting the criterion) reproduce exactly, and the
evidence following models give chi2(11) = 59.72 for all trials and 33.44 for
561 first trials, with the log-likelihoods the script prints. The slopes over
action are -1.215 in children, -0.297 in dogs and -0.269 in pigs, and the
estimated probabilities to follow are 0.909 in dogs and 0.576 in pigs.
`latency-full-null` gives chi2(11) = 17.50, p = 0.094, 1.98 below the paper's
19.48 and just outside the tolerance of 1.95, as the script's null stopped
short of its minimum; the criterion decides on p. The dog and pig mean ages of
`sample-demographics` could not be tested, and the inter-rater kappas and
ICCs of `coding-reliability` are blocked. Round 1 also found that the
first-trial latency null stopped short (chi2 38.87), that the REML fits of the
reduced models disagreed with the script in places, and that the workspace
was not read; in reply `rdata.py` was written to read it, which showed its
model data hold the trials rebuilt here and its null.hes2 stopped short, and
the coding of action and restarts from variance parameters at 0 gave the
paper's chi2(11) = 36.898 and every first-trial latency F test. Round 2 found
sentences the outputs did not support, among them that the fixed-effect
estimates equal those the script prints, when only log-likelihoods had been
compared; a cell now compares them with the stored fit full.cue2.wpc (within
0.0001, SEs within 0.015). The notebook ran in 18.4 min at first and about 23
min at the end. Parsing the workspace with `rdata` and `pyreadr` failed in
the first run, and lmerTest's Type III F tests for terms inside interactions
were not implemented, so the species and species x action F tests of the
all-trial latency model were not computed. The OSF API returned intermittent
500 errors, and retries were added.

The inter-rater reliability codings (three raters for every child, two for 12
dogs and 10 pigs) are not deposited; the table holds one coding per trial, and
the workspace's 196 objects hold none either, so the agreement the paper
reports cannot be checked (minor). The age columns (age_y, age_m, age_d) are
empty for all 54 dogs and 35 pigs, though the paper reports their ages, and
the R workspace's tables lack them too (minor). In 4 of the 284 first
Unreliable trials of the included subjects (C9U of dog1, dog18 and dog53, L7U
of dog18) the reward was on the indicated side and misleading.indicator is
"not misleading", while the paper says the Unreliable informant's first trial
in each action always misled, and one other Unreliable trial (pn053, C14U) is
labelled misleading though its reward side equals its action side (minor).
transfer.approach.1, .2 and .3 hold "Left " and "Right " with a trailing space
(549 values), so a comparison with "Left" fails without an error (minor). The
data dictionary names the roles "Reliable A", "Reliable B" and "Unreliable"
without saying that "Reliable A" is the paper's Demonstrator (minor); two
choice latencies are near zero (pn023 C7B 0.001 s, pn024 S10B 0.005 s), which
the script keeps (minor); and the workspace holds two tables of a
questionnaire the paper does not use and the project does not describe
(minor). On the paper's side, the script recodes action in the first-trial
latency data to -1, 0, 1 while the stored fits whose outputs the paper reports
were made with 1, 2, 3, and run as written it gives chi2(11) = 38.87 and p =
0.043 for children against pigs; the script's null model for latency over all
trials stopped below its maximum, which makes the reported chi2(11) = 19.48, p
= 0.053, a chi2(11) = 17.50, p = 0.094, with the same conclusion; the script
does not build the data objects it starts from, and its comments give 548 and
549 rows for the first-trial data where the objects hold 561; and the Results
give the species effect on first-trial latency as chi2(2) = 35.90, which Table
S6C and the script give as a Satterthwaite F. One question is put to the
paper's authors: whether the first-trial latency models were fitted with
action coded 1, 2, 3, as the stored objects show, and whether that coding is
intended.

The author's points on the protocol: it assumes the paper's software can run,
and reimplementing R and lme4 is not covered; its seed rules do not address
fitting mixed models from several fixed starting points, and no seeds were
set; it does not say how to treat an expected value that is off because the
paper's own fit did not converge, and the criterion's p value was followed; it
has no rule for model data the deposited code builds only in a binary R
workspace, and the data were rebuilt from the CSV and checked against the
printed log-likelihoods; and its file-reading guidance does not anticipate the
intermittent 500 errors of the OSF API, for which retries were added.

---

The paper's main findings held up in this data, with the authors' mixed models refitted in Python because R could not be installed. Children, dogs and pigs followed the Reliable and the Unreliable informant alike, and their evidence following declined across the actions, more steeply in children than in dogs or pigs; first trials showed the decline too. Dogs followed more than pigs, by the sound action only dogs still followed above chance, and the Transfer tasks showed no preference for the Reliable informant. Of the minor claims, the first-trial latency contrasts match only under the action coding of the authors' stored fits, and inter-rater agreement could not be tested, as the second raters' codings are not deposited.

## End of run

17 turns, 2 minutes, $0.99 at API prices, result: success.
